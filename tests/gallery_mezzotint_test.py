# Picture 124 (mezzotint): four burnished pillars read 110, 103, 103, 132 (the jitter under four rulers, thousandths, x3 px)
# over the sealed 80, and the fifth place (the unreadable ruler) stays dark, on fresh proofs.
# KNOWN-BAD: one ruler whose jitter fell to 50 (under the seal) is caught.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; pg=b.new_page(viewport={'width':1300,'height':1100}); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/mezzotint-four-rulers.html'); pg.wait_for_function('window.plateRead',timeout=120000)
    for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 4):
        if k: pg.click('#re')
        o=pg.evaluate('window.plateRead'); chk(f"proof {k+1}: {o['values']}",'LIT' in o['verdict'])
    pg.evaluate("{plateCols[1].v=50;document.getElementById('re').click();plateCols[1].v=103}")
    chk('KNOWN-BAD: a ruler with jitter 50 (under the seal) is caught (DEAD)','DEAD' in pg.evaluate('window.plateRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
