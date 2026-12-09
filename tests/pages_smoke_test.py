# PAGE SMOKE · open every .html page headless and fail on any page error (an exception thrown while the page runs).
# tools/check_scripts.js only proves the scripts parse; this proves they run. A known-bad runs first: a page whose script is valid but
# crashes when it runs (the `C` name clash: a helper named like a global and called on the wrong thing) must be caught.
# usage: python tests/pages_smoke_test.py
import os, sys, glob, tempfile
from playwright.sync_api import sync_playwright
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
KB = """<!DOCTYPE html><html><body><script>const C=[[1,0],[0,1]];
(()=>{const C=(n,k)=>k===0?1:C(n-1,k-1)*n/k; window.cards=C.map(r=>r.join(''));})();   /* parses fine; C.map is not a function at run time */
</script></body></html>"""
def errors(pg, url, wait=2500):
    errs = []; h = lambda e: errs.append(str(e).split('\n')[0]); pg.on('pageerror', h)
    try: pg.goto(url, wait_until='load', timeout=60000); pg.wait_for_timeout(wait)
    except Exception as e: errs.append('load: ' + str(e).split('\n')[0])
    pg.remove_listener('pageerror', h); return errs
pages = sorted(p for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True) if '/node_modules/' not in p)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 1000})
    kbf = os.path.join(tempfile.gettempdir(), 'smoke_kb.html'); open(kbf, 'w').write(KB)
    kb = errors(pg, 'file://' + kbf, 300)
    print(f"  {'LIT ' if kb else 'DEAD'} known-bad: a script that parses but crashes when it runs is caught ({kb[0] if kb else 'NOT CAUGHT'})")
    bad = 0
    for f in pages:
        e = errors(pg, 'file://' + f)
        if e: bad += 1; print(f'  DEAD {os.path.relpath(f, ROOT)}: {e[0]}')
    b.close()
print(f'  {len(pages) - bad}/{len(pages)} pages run with no page error')
sys.exit(0 if kb and not bad else 1)
