# Picture 134 (lacquer abacus): seven crimson beads read their values within 0.0005 (16.25 + (x - 170)/10000) on fresh frames.
# KNOWN-BAD: the long radius-24 bead strung where the short even run put it is caught.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; pg=b.new_page(viewport={'width':1100,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/abacus-long-enough.html'); pg.wait_for_function('window.frameRead',timeout=120000)
    for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 4):
        if k: pg.click('#re')
        o=pg.evaluate('window.frameRead'); chk(f"frame {k+1}: {o['readings']}",'LIT' in o['verdict'])
    pg.evaluate("{const P=window.frameData,keep=P[3].v;P[3].v=P[1].v;document.getElementById('re').click();P[3].v=keep;readFrame()}")
    chk('KNOWN-BAD: the long radius-24 bead strung where the short run put it is caught (DEAD)','DEAD' in pg.evaluate('window.frameRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
