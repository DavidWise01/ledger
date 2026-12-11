#!/usr/bin/env python3
"""READER AUDIT · which gallery readers were copied from another page, and what changed in their pixel rules.
For every page, each function whose name starts with `read` is pulled out. Pairs of readers (on different pages, or two readers on one page) whose text is at least
70% alike are listed as likely copies, with the pixel-classification expressions of each side (anything comparing a pixel's channels
or brightness to a number) shown when they differ. A copy whose pixel rule changed is where the kintsugi fault came in (graveyard/039.md).
usage: python3 tools/reader_audit.py  [writes tests/out/reader_audit.txt]"""
import os, re, sys, glob, difflib, itertools
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def readers(src):
    out = []
    for m in re.finditer(r'function (read\w*)\s*\(', src):
        i = src.index('{', m.end()); depth = 0
        for j in range(i, len(src)):
            depth += {'{': 1, '}': -1}.get(src[j], 0)
            if depth == 0: out.append((m.group(1), src[m.start():j + 1])); break
    return out
RULE = re.compile(r'(?:const|let)\s+\w+\s*=\s*[^;]*?(?:d\[q\]|\br\b|\bg\b|\bb\b|lum|v)\s*[<>]=?\s*\d+[^;]*;|[^;{}]*\/3\s*[<>]=?\s*\d+[^;{}]*')
def rules(body): return sorted(set(x.strip() for x in RULE.findall(body)))
pages = sorted(glob.glob(os.path.join(ROOT, 'gallery', '*.html')))
R = [(os.path.basename(p), n, b) for p in pages for n, b in readers(open(p).read())]
lines, pairs = [], []
for (pa, na, ba), (pb, nb, bb) in itertools.combinations(R, 2):
    if pa == pb and na == nb: continue
    ratio = difflib.SequenceMatcher(None, ba, bb, autojunk=False).quick_ratio()
    if ratio < .7: continue
    ratio = difflib.SequenceMatcher(None, ba, bb, autojunk=False).ratio()
    if ratio < .7: continue
    ra, rb = rules(ba), rules(bb); pairs.append((ratio, pa, na, pb, nb, ra != rb))
    lines.append(f'{ratio:.2f}  {pa}:{na}  ~  {pb}:{nb}  pixel rules {"DIFFER" if ra != rb else "same"}')
    if ra != rb:
        for x in ra:
            if x not in rb: lines.append(f'        only in {pa}: {x[:140]}')
        for x in rb:
            if x not in ra: lines.append(f'        only in {pb}: {x[:140]}')
os.makedirs(os.path.join(ROOT, 'tests', 'out'), exist_ok=True)
open(os.path.join(ROOT, 'tests', 'out', 'reader_audit.txt'), 'w').write('\n'.join(lines) + '\n')
known = any(pa == pb == 'kintsugi-mended-bowl.html' and {na, nb} == {'read', 'read2'} and d for _, pa, na, pb, nb, d in pairs)
print(f'  {"LIT " if known else "DEAD"} KNOWN CASE: the kintsugi page\'s read and read2 (the copy whose pixel rule changed, graveyard/039.md) are found and flagged')
print(f'  {len(R)} readers on {len(pages)} gallery pages; {len(pairs)} likely copies (text ≥ 70% alike), {sum(p[5] for p in pairs)} with a changed pixel rule')
blind = [os.path.basename(p) for p in pages if not readers(open(p).read()) and not p.endswith('index.html')]
print(f'  NOT SEEN: {len(blind)} gallery pages have no function named read*, so this audit cannot compare them: ' + ', '.join(blind))
print('\n'.join(lines[:60]))
sys.exit(0 if known else 1)
