# THE GRAVEYARD INDEX · every tombstone's own LESSON tag must agree with where graveyard/index.html files it, and every stone is filed once.
# Known-bad: the same check on a copy of the grouping with one stone moved to another lesson must fail.
import os, re, sys, glob
from playwright.sync_api import sync_playwright
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'graveyard')
KEY = {'Ask what each pixel actually is': 'pixel', 'Check the output, not the intention': 'output', 'A rule set only sees the rules you wrote': 'rules',
       'True only where it was measured': 'measured', 'A page that will not run looks like a slow page': 'mechanical'}
tags = {}
for f in sorted(glob.glob(os.path.join(ROOT, '[0-9][0-9][0-9].md'))):
    m = re.search(r'^LESSON\s+(\w+)', open(f).read(), re.M); tags[os.path.basename(f)[:3]] = m.group(1) if m else None
def check(groups):
    filed = {}
    for g in groups:
        for s in g['stones']: filed.setdefault(s, []).append(KEY.get(g['lesson']))
    bad = [n for n in tags if len(filed.get(n, [])) != 1 or filed[n][0] != tags[n]]
    return bad + [n for n in filed if n not in tags]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto('file://' + os.path.join(ROOT, 'index.html')); pg.wait_for_function('window.graveyardGroups'); groups = pg.evaluate('window.graveyardGroups'); b.close()
untagged = [n for n, t in tags.items() if not t]
bad = check(groups)
moved = [dict(g, stones=list(g['stones'])) for g in groups]; s = moved[0]['stones'].pop(0); moved[1]['stones'].append(s)
kb = check(moved)
ok = not bad and not untagged and not errs
print(f"  {'LIT ' if ok else 'DEAD'} {len(tags)} tombstones, each tagged with a lesson and filed once under that lesson in the index {bad or ''}{untagged or ''}")
print(f"  {'LIT ' if kb == [s] else 'DEAD'} KNOWN-BAD: stone {s} moved to another lesson in a copy of the grouping is caught ({kb})")
sys.exit(0 if ok and kb == [s] else 1)
