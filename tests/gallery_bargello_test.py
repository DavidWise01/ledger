# Picture 113 (v0+55): the bargello's reader measures five column heights on a flat panel and turns them back into the
# core-4-to-5 step at gaps 17.5, 18, 18.5, 19, 21: 18 over the sealed line, 18.5 under it, and the 18-to-18.5 drop larger
# than every other change together. KNOWN-BAD: the gap-18.5 column raised to the gap-18 height (DEAD).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1200,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/bargello-the-half-step.html{q}'); pg.wait_for_function('window.bargello',timeout=60000); return pg
    pg=page('?seed=55'); o=pg.evaluate('window.bargello'); chk(f"steps {o['steps']}",'LIT' in o['verdict'] and all(abs(a-b)<0.01 for a,b in zip(o['steps'],[0.777,0.790,0.296,0.357,0.308])))
    chk('the seed changes only ornament',[page(f'?seed={s}').evaluate('window.bargello.steps') for s in (1,2)]==[o['steps']]*2)
    pg.evaluate("{p.fillStyle='#000';p.fillRect(670,240-Math.round(.79*260),60,Math.round(.79*260));readBargello()}")
    chk('KNOWN-BAD: the gap-18.5 column raised to the gap-18 height is caught (DEAD)','DEAD' in pg.evaluate('window.bargello.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
