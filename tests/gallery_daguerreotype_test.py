# Picture 119 (v0+61): the daguerreotype case's reader reads six column heights on a flat panel back into onset radii:
# at 4 cells the two boxes agree within 0.05; resolved (4.8 cells, and tight-6 against wide-5) the tight box sits 0.15+
# higher. KNOWN-BAD: the tight 4.8-cell plate lowered to the wide one (DEAD).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1200,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/daguerreotype-the-box-after-all.html{q}'); pg.wait_for_function('window.plateRead',timeout=60000); return pg
    pg=page('?seed=61'); o=pg.evaluate('window.plateRead'); chk(f"radii {o['radii']}",'LIT' in o['verdict'] and all(abs(a-b)<0.01 for a,b in zip(o['radii'],[16.355,16.587,16.554,16.336,16.386,16.385])))
    chk('the seed changes only ornament',[page(f'?seed={s}').evaluate('window.plateRead.radii') for s in (1,2)]==[o['radii']]*2)
    pg.evaluate("{p.fillStyle='#f4ecdc';p.fillRect(330,0,60,240-Math.round(.186*600));readPlates()}")
    chk('KNOWN-BAD: the tight 4.8-cell plate lowered to the wide one is caught (DEAD)','DEAD' in pg.evaluate('window.plateRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
