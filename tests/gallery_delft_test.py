# Picture 128 (Delft tiles): six ochre hubs read their onset values within 0.002 (16.24 + height/1200) on fresh paintings,
# and the page reports whether the even box's two single moves add to the double move (the reading, not a claim it must hold).
# KNOWN-BAD: the ring-only tile (R1) painted 0.03 low is caught.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; pg=b.new_page(viewport={'width':1100,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/delft-four-corners.html'); pg.wait_for_function('window.tileRead',timeout=120000)
    for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 4):
        if k: pg.click('#re')
        o=pg.evaluate('window.tileRead'); chk(f"painting {k+1}: {o['readings']} additivity {o['additivity']}",'LIT' in o['verdict'])
    pg.evaluate("{const P=window.tileData,keep=P[2].v;P[2].v=keep-0.03;document.getElementById('re').click();P[2].v=keep;readTiles()}")   # painted low, read against the true value
    chk('KNOWN-BAD: the ring-only tile painted 0.03 low is caught (DEAD)','DEAD' in pg.evaluate('window.tileRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
