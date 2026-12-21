# batik: the reader finds the front knot and the ridge from tile medians of the dyed pixels; the ridge must run from well
# behind the knot to past it. Same seed -> same cloth. KNOWN-BAD: dye over the ridge's front end (a ridge that stops
# short of the knot) must turn the reader DEAD.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    u=f'file://{d}/batik-the-ridge-goes-through.html?seed=20261221'
    pg.goto(u); pg.wait_for_function('window.ridge'); o=pg.evaluate('window.ridge'); a=pg.evaluate("document.getElementById('cv').toDataURL()")
    chk(f"knot at {o['knot_z']}, ridge {o['ridge_tail']} to {o['ridge_head']}",'LIT' in o['verdict'])
    pg.goto(u); pg.wait_for_function('window.ridge'); chk('same seed -> identical cloth',pg.evaluate("document.getElementById('cv').toDataURL()")==a)
    pg.evaluate("for(const row of RIDGE)for(let j=40;j<100;j++)if(row[j]<60)row[j]=0;bt_draw()"); chk('KNOWN-BAD: a ridge that stops short turns the reader DEAD','DEAD' in pg.evaluate('window.ridge.verdict'))
    pg.goto(u); pg.wait_for_function('window.ridge'); pg.click('#again'); chk('a new seed -> different cracks',pg.evaluate("document.getElementById('cv').toDataURL()")!=a)
    chk('the story and ELI5 are there',len(pg.inner_text('.eli'))>600)
    pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(150); chk('phone width: no overflow',pg.evaluate("document.documentElement.scrollWidth<=392"))
    chk('no page errors',not errs); b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
