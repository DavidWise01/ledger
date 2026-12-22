# Picture 117 (v0+59): the memphis poster's reader reads three column heights on a flat panel back into onset radii:
# the roomy and snug boxes agree within 0.05 and the squeezed prediction stands at least 0.15 above both.
# KNOWN-BAD: the snug box raised to the prediction (DEAD).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1200,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/memphis-not-the-box.html{q}'); pg.wait_for_function('window.boxRead',timeout=60000); return pg
    pg=page('?seed=59'); o=pg.evaluate('window.boxRead'); chk(f"radii {o['radii']}",'LIT' in o['verdict'] and all(abs(a-b)<0.01 for a,b in zip(o['radii'],[16.336,16.355,16.587])))
    chk('the seed changes only ornament',[page(f'?seed={s}').evaluate('window.boxRead.radii') for s in (1,2)]==[o['radii']]*2)
    pg.evaluate("{p.fillStyle='#000';p.fillRect(600,240-Math.round(1.087*200),60,Math.round(1.087*200));readBox()}")
    chk('KNOWN-BAD: the snug box raised to the squeezed prediction is caught (DEAD)','DEAD' in pg.evaluate('window.boxRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
