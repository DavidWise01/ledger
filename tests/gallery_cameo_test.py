# Picture 116 (v0+58): the cameo's reader reads eight column heights on a flat panel back into fitted onset radii: the
# core line rises from core 3 to 7, core 8 sits under core 7, and the scaled ring's two grids agree within 0.1.
# KNOWN-BAD: core 8 raised above core 7 (DEAD).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1200,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/cameo-the-second-reading.html{q}'); pg.wait_for_function('window.cameo',timeout=60000); return pg
    pg=page('?seed=58'); o=pg.evaluate('window.cameo'); exp=[15.958,16.336,17.078,17.75,17.932,17.883,19.904,19.865]
    chk(f"radii {o['radii']}",'LIT' in o['verdict'] and all(abs(a-b)<0.03 for a,b in zip(o['radii'],exp)))
    chk('the seed changes only ornament',[page(f'?seed={s}').evaluate('window.cameo.radii') for s in (1,2)]==[o['radii']]*2)
    pg.evaluate("{p.fillStyle='#000';p.fillRect(80+5*170,280-Math.round(3.1*50),50,Math.round(3.1*50));readCameo()}")
    chk('KNOWN-BAD: core 8 raised above core 7 is caught (DEAD)','DEAD' in pg.evaluate('window.cameo.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
