# SEED LOCK · every shelf seed must keep drawing the same picture.
# Each picture is shrunk to 160x112; the lock fails if more than TOL% of its pixels clearly changed. A small tolerance absorbs font smoothing
# differences between machines, while any real change (re-cut glass, moved horizon) lands far outside it.
# Known-bad: the neighbouring seed (seed+1) must FAIL the lock for every entry.
# usage: python tests/seedlock_test.py [--write]
import json, os, sys, base64
from playwright.sync_api import sync_playwright
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gallery')
LOCK = os.path.join(ROOT, 'seedlock.json'); TOL = 1.0
# Per-page bars (gallery/seedlock_tol.json, added 2026-12-09): a page whose neighbour seed differs by little (a dark sky with small stars)
# gets a tighter bar, a third of its neighbour gap, never below 0.4% (GitHub's machine drifts riso by 0.73%; every other page 0.00).
TOLS = json.load(open(os.path.join(ROOT, 'seedlock_tol.json'))) if os.path.exists(os.path.join(ROOT, 'seedlock_tol.json')) else {}
THUMB = """(()=>{const c=document.getElementById('c'),t=document.createElement('canvas');t.width=160;t.height=112;const g=t.getContext('2d');
g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.drawImage(c,0,0,160,112);return Array.from(g.getImageData(0,0,160,112).data).filter((v,i)=>i%4!==3);})()"""
def thumb(pg, page, seed):
    pg.goto(f'file://{ROOT}/{page}?seed={seed}')
    pg.wait_for_function("document.getElementById('perma') && document.getElementById('perma').href.includes('seed=')", timeout=120000)
    return pg.evaluate(THUMB)
def dist(a, b):
    # share of thumbnail pixels (in %) where some channel moved by more than 48 levels
    n = len(a) // 3
    return 100.0 * sum(1 for i in range(n) if max(abs(a[3*i+k] - b[3*i+k]) for k in range(3)) > 48) / n
shelf = json.load(open(os.path.join(ROOT, 'shelf.json')))
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 1000})
    if '--write' in sys.argv:
        lock = {f"{e['page']}?seed={e['seed']}": base64.b64encode(bytes(thumb(pg, e['page'], e['seed']))).decode() for e in shelf}
        json.dump(lock, open(LOCK, 'w')); print(f'  wrote {len(lock)} locks'); sys.exit(0)
    lock = {k: list(base64.b64decode(v)) for k, v in json.load(open(LOCK)).items()}; ok = 0; kb = 0; worst = 0; closest = 1e9
    for e in shelf:
        key = f"{e['page']}?seed={e['seed']}"
        if key not in lock: print(f'  DEAD {key}: no lock stored'); continue
        d0 = dist(thumb(pg, e['page'], e['seed']), lock[key]); d1 = dist(thumb(pg, e['page'], e['seed'] + 1), lock[key])
        worst = max(worst, d0); closest = min(closest, d1)
        T = TOLS.get(key, TOL); ok += d0 <= T; kb += d1 > T
        print(f"  {'LIT ' if d0 <= T else 'DEAD'} {key:48s} drift {d0:5.2f} / bar {T:.2f}   neighbour seed {d1:6.2f} {'(caught)' if d1 > T else '(NOT CAUGHT)'}")
    b.close()
print(f'  {ok}/{len(shelf)} seeds hold their picture · {kb}/{len(shelf)} neighbour seeds caught · bars per page (default {TOL}) · worst drift {worst:.2f} · closest neighbour {closest:.2f}')
sys.exit(0 if ok == len(shelf) and kb == len(shelf) else 1)
