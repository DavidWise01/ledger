# Picture 112 (v0+54): the fresco's reader measures four column heights on a flat panel and turns them back into the
# core-4-to-5 step at gaps 17.5, 18, 19, 21: the gap-18 step stands above its sealed frame and the 18-to-19 drop is
# larger than the other changes together. KNOWN-BAD: the gap-18 column cut down inside its frame (DEAD).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1200,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/fresco-the-step-cliff.html{q}'); pg.wait_for_function('window.fresco',timeout=60000); return pg
    pg=page('?seed=54'); o=pg.evaluate('window.fresco'); chk(f"steps {o['steps']}",'LIT' in o['verdict'] and all(abs(a-b)<0.01 for a,b in zip(o['steps'],[0.777,0.790,0.357,0.308])))
    chk('the seed changes only ornament',[page(f'?seed={s}').evaluate('window.fresco.steps') for s in (1,2)]==[o['steps']]*2)
    pg.evaluate("{p.fillStyle='#f4ecdc';p.fillRect(520,0,60,240-Math.round(.6*260));readFresco()}")
    chk('KNOWN-BAD: the gap-18 column cut down inside its frame is caught (DEAD)','DEAD' in pg.evaluate('window.fresco.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
