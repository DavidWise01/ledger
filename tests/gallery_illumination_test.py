# Picture 115 (v0+57): the illuminated leaf's reader reads twelve column heights on a flat panel back into the
# core-4-to-5 step by two rulers: the first-row ruler jumps over 0.4 between neighbouring gaps, the fitted ruler never
# over 0.2. KNOWN-BAD: a cliff put into the fitted ruler's columns (DEAD).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1200,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/illumination-the-ruler-not-the-river.html{q}'); pg.wait_for_function('window.ruler',timeout=60000); return pg
    pg=page('?seed=57'); o=pg.evaluate('window.ruler'); exp=[0.777,0.790,0.286,0.296,0.357,0.308,0.742,0.691,0.625,0.527,0.528,0.365]
    chk(f"steps {o['steps']}",'LIT' in o['verdict'] and all(abs(a-b)<0.01 for a,b in zip(o['steps'],exp)))
    chk('the seed changes only ornament',[page(f'?seed={s}').evaluate('window.ruler.steps') for s in (1,2)]==[o['steps']]*2)
    pg.evaluate("{p.fillStyle='#f4ecdc';p.fillRect(60+8*120,0,50,280-Math.round(.25*300));readRuler()}")
    chk('KNOWN-BAD: a cliff cut into the fitted ruler is caught (DEAD)','DEAD' in pg.evaluate('window.ruler.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
