# sumi-e oval cores: the reader must say the rear cores are long along the path and the front ones near round; the same
# seed must give the same picture; KNOWN-BAD: brushing the rear cores round must turn the reader DEAD.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    u=f'file://{d}/sumi-e-oval-cores.html?seed=20261220'
    pg.goto(u); pg.wait_for_function('window.ovalCores'); o=pg.evaluate('window.ovalCores'); a=pg.evaluate("document.getElementById('cv').toDataURL()")
    chk(f"rear cores long along the path ({o['rear_ratio']}), front near round ({o['front_ratio']})",o['rear_ratio']>1.4 and o['front_ratio']<1.3)
    pg.goto(u); pg.wait_for_function('window.ovalCores'); chk('same seed -> identical picture',pg.evaluate("document.getElementById('cv').toDataURL()")==a)
    pg.evaluate("REAR.ax=REAR.az;so_draw()"); chk('KNOWN-BAD: round rear cores turn the reader DEAD','DEAD' in pg.inner_text('#rd'))
    pg.click('#again'); chk('a new seed -> a different picture',pg.evaluate("document.getElementById('cv').toDataURL()")!=a)
    chk('the story and ELI5 are there',len(pg.inner_text('.eli'))>600)
    pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(150); chk('phone width: no overflow',pg.evaluate("document.documentElement.scrollWidth<=392"))
    chk('no page errors',not errs); b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
