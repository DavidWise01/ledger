# Picture 132 (pochoir): nine vermilion flags read their values within 0.002 (16.2 + height/2200) on fresh pulls.
# KNOWN-BAD: the new reading's x-and-y flag stencilled as low as the old reading's is caught.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; pg=b.new_page(viewport={'width':1100,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/pochoir-held-still.html'); pg.wait_for_function('window.plateRead',timeout=120000)
    for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 4):
        if k: pg.click('#re')
        o=pg.evaluate('window.plateRead'); chk(f"plate {k+1}: {o['readings']}",'LIT' in o['verdict'])
    pg.evaluate("{const P=window.plateData,keep=P[5].v;P[5].v=P[2].v;document.getElementById('re').click();P[5].v=keep;readPlate()}")
    chk('KNOWN-BAD: the new x-and-y flag stencilled as low as the old one is caught (DEAD)','DEAD' in pg.evaluate('window.plateRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
