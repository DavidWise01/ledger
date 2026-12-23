# Picture 118 (v0+60): the tarot card's reader reads five column heights on a flat panel back into onset radii: the
# three runs with a wide box or a thin core below 16.4, the two with a tight box and a core of 4.8+ cells above 16.5.
# KNOWN-BAD: the 1.25 (wide box) run raised to the high pair (DEAD).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1200,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/tarot-the-unexplained.html{q}'); pg.wait_for_function('window.lampRead',timeout=60000); return pg
    pg=page('?seed=60'); o=pg.evaluate('window.lampRead'); chk(f"radii {o['radii']}",'LIT' in o['verdict'] and all(abs(a-b)<0.01 for a,b in zip(o['radii'],[16.336,16.355,16.385,16.587,16.554])))
    chk('the seed changes only ornament',[page(f'?seed={s}').evaluate('window.lampRead.radii') for s in (1,2)]==[o['radii']]*2)
    pg.evaluate("{p.fillStyle='#000';p.fillRect(690,240-Math.round(.39*600),60,Math.round(.39*600));readLamps()}")
    chk('KNOWN-BAD: the wide-box 1.25 run raised to the high pair is caught (DEAD)','DEAD' in pg.evaluate('window.lampRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
