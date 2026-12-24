# Picture 127 (stained glass): nine jewels read their onset values within 0.002 ((height)/2400 + 16.2), each in its
# stated colour (amber: axis on a node; blue: axis between nodes; violet: analyser on the axis), every amber 0.08+
# above every blue, on fresh leadings.
# KNOWN-BAD: the shifted even box (lancet 8, blue) set as high as the amber ones is caught.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; pg=b.new_page(viewport={'width':1100,'height':1300}); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/stainedglass-half-a-pane.html'); pg.wait_for_function('window.paneRead',timeout=120000)
    for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 4):
        if k: pg.click('#re')
        o=pg.evaluate('window.paneRead'); chk(f"leading {k+1}: {o['readings']} {o['colours']}",'LIT' in o['verdict'])
    pg.evaluate("{paneJewels[7].v=16.385;document.getElementById('re').click();paneJewels[7].v=16.295}")
    chk('KNOWN-BAD: the shifted box set as high as the even ones is caught (DEAD)','DEAD' in pg.evaluate('window.paneRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
