# survey map of the rear-core hill: the reader must decode the same contour band the data gives at the peak and a
# lower one on the far plain; same seed -> same map; KNOWN-BAD: flattening the data must turn the reader DEAD.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    u=f'file://{d}/topo-the-rear-core-hill.html?seed=20261220'
    pg.goto(u); pg.wait_for_function('window.topo'); o=pg.evaluate('window.topo'); a=pg.evaluate("document.getElementById('cv').toDataURL()")
    chk(f"peak band {o['peak_band']} = data's {o['expected_peak_band']}, above the plain's {o['plain_band']}",o['peak_band']==o['expected_peak_band'] and o['peak_band']>o['plain_band'])
    pg.goto(u); pg.wait_for_function('window.topo'); chk('same seed -> identical map',pg.evaluate("document.getElementById('cv').toDataURL()")==a)
    pg.evaluate("for(const k in DATA)DATA[k]=DATA[k].map(()=>1);tp_draw()"); chk('KNOWN-BAD: flat data turns the reader DEAD','DEAD' in pg.inner_text('#rd'))
    pg.goto(u); pg.wait_for_function('window.topo'); pg.click('#again'); chk('a new seed -> different ink',pg.evaluate("document.getElementById('cv').toDataURL()")!=a)
    chk('the story and ELI5 are there',len(pg.inner_text('.eli'))>600)
    pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(150); chk('phone width: no overflow',pg.evaluate("document.documentElement.scrollWidth<=392"))
    chk('no page errors',not errs); b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
