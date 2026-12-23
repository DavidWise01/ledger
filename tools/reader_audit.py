#!/usr/bin/env python3
"""READER AUDIT · which gallery readers were copied from another page, and what changed in their pixel rules.
For every page, each function whose name starts with `read` is pulled out. Pairs of readers (on different pages, or two readers on one page) whose text is at least
70% alike are listed as likely copies, with the pixel-classification expressions of each side (anything comparing a pixel's channels
or brightness to a number) shown when they differ. A copy whose pixel rule changed is where the kintsugi fault came in (graveyard/039.md).
usage: python3 tools/reader_audit.py [--no-cache]  [writes tests/out/reader_audit.txt; caches pair ratios in tests/out/reader_audit_cache.json]"""
import os, re, sys, json, glob, difflib, itertools
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
MAP = json.load(open(os.path.join(ROOT, 'gallery', 'readers.json')))['pages']
def readers(src, names=None):
    out = []
    pat = r'function (read\w*)\s*\(' if names is None else r'(?:function (' + '|'.join(map(re.escape, names)) + r')\s*\(|(?:const|let)\s+(' + '|'.join(map(re.escape, names)) + r')\s*=\s*(?:\([^)]*\)|\w+)\s*=>\s*)'
    if names == []: return out
    for m in re.finditer(pat, src):
        if m.group(0).endswith('=>') or (names and m.group(2)):
            j0 = m.end()
            if src[j0:j0 + 1] != '{':                                  # a one-expression arrow: take up to the end of the statement
                k = src.find(';', j0); out.append((m.group(2), src[m.start():k + 1])); continue
        i = src.index('{', m.end()); depth = 0
        for j in range(i, len(src)):
            depth += {'{': 1, '}': -1}.get(src[j], 0)
            if depth == 0: out.append((m.group(1) or m.group(2), src[m.start():j + 1])); break
    return out
RULE = re.compile(r'(?:const|let)\s+\w+\s*=\s*[^;]*?(?:d\[q\]|\br\b|\bg\b|\bb\b|lum|v)\s*[<>]=?\s*\d+[^;]*;|[^;{}]*\/3\s*[<>]=?\s*\d+[^;{}]*')
def rules(body): return sorted(set(x.strip() for x in RULE.findall(body)))
pages = sorted(glob.glob(os.path.join(ROOT, 'gallery', '*.html')))
R = [(os.path.basename(p), n, b) for p in pages for n, b in readers(open(p).read(), MAP[os.path.basename(p)]['readers'] if os.path.basename(p) in MAP else None)]
lines, pairs = [], []
# v0+61: a cache of pair ratios keyed by the two readers' text hashes (tests/out/, not committed), so only pairs where
# a reader's text changed are compared again. The cache stores numbers only; every verdict below is recomputed.
import hashlib
CF = os.path.join(ROOT, 'tests', 'out', 'reader_audit_cache.json')
try: CACHE = json.load(open(CF)) if '--no-cache' not in sys.argv else {}
except Exception: CACHE = {}
H = {}
def hsh(t):
    if t not in H: H[t] = hashlib.sha1(t.encode()).hexdigest()[:16]
    return H[t]
NEW = {}
def ratio_of(ba, bb):
    k = '|'.join(sorted((hsh(ba), hsh(bb))))
    if k in CACHE: NEW[k] = CACHE[k]; return CACHE[k]
    q = difflib.SequenceMatcher(None, ba, bb, autojunk=False).quick_ratio()
    r = difflib.SequenceMatcher(None, ba, bb, autojunk=False).ratio() if q >= .7 else q
    NEW[k] = round(r, 6); return NEW[k]
for (pa, na, ba), (pb, nb, bb) in itertools.combinations(R, 2):
    if pa == pb and na == nb: continue
    ratio = ratio_of(ba, bb)
    if ratio < .7: continue
    ra, rb = rules(ba), rules(bb); pairs.append((ratio, pa, na, pb, nb, ra != rb))
    lines.append(f'{ratio:.2f}  {pa}:{na}  ~  {pb}:{nb}  pixel rules {"DIFFER" if ra != rb else "same"}')
    if ra != rb:
        for x in ra:
            if x not in rb: lines.append(f'        only in {pa}: {x[:140]}')
        for x in rb:
            if x not in ra: lines.append(f'        only in {pb}: {x[:140]}')
os.makedirs(os.path.join(ROOT, 'tests', 'out'), exist_ok=True)
json.dump(NEW, open(CF, 'w'))
open(os.path.join(ROOT, 'tests', 'out', 'reader_audit.txt'), 'w').write('\n'.join(lines) + '\n')
known = any(pa == pb == 'kintsugi-mended-bowl.html' and {na, nb} == {'read', 'read2'} and d for _, pa, na, pb, nb, d in pairs)
print(f'  {"LIT " if known else "DEAD"} KNOWN CASE: the kintsugi page\'s read and read2 (the copy whose pixel rule changed, graveyard/039.md) are found and flagged')
print(f'  {len(R)} readers on {len(pages)} gallery pages; {len(pairs)} likely copies (text ≥ 70% alike), {sum(p[5] for p in pairs)} with a changed pixel rule')
blind = [os.path.basename(p) for p in pages if os.path.basename(p) not in MAP and not readers(open(p).read()) and not p.endswith('index.html')]
print(f'  NOT SEEN: {len(blind)} gallery pages have no reader the audit can find (no read* function and no entry in gallery/readers.json)' + (': ' + ', '.join(blind) if blind else ''))
fake = 'gallery/new-page-with-a-check-card.html'                                # KNOWN-BAD: a new page whose script has no reader, not in readers.json
fake_blind = fake not in MAP and not readers('<script>function draw(){x.fillRect(0,0,9,9)}</script>')
print(f'  {"LIT " if not blind else "DEAD"} every gallery page has a reader the audit can find, or an entry in gallery/readers.json saying why not')
print(f'  {"LIT " if fake_blind else "DEAD"} KNOWN-BAD: a new page with no reader and no entry would be caught')
known = known and not blind and fake_blind
noread = sorted(k for k, v in MAP.items() if not v['readers'])
stale = [k for k, v in MAP.items() if v.get('note', '').startswith('no getImageData') and 'getImageData' in open(os.path.join(ROOT, 'gallery', k)).read()]
stale += [f'{k}:{n}' for k, v in MAP.items() for n in v['readers'] if not readers(open(os.path.join(ROOT, 'gallery', k)).read(), [n])]
print(f'  {"LIT " if not stale else "DEAD"} gallery/readers.json still true of the pages (named readers exist; pages said to have no getImageData have none)' + (': STALE ' + ', '.join(stale) if stale else ''))
known = known and not stale
print(f'  {len(noread)} gallery pages check themselves WITHOUT reading their own finished pixels (gallery/readers.json): ' + ', '.join(noread))
print('\n'.join(lines[:60]))
sys.exit(0 if known else 1)
