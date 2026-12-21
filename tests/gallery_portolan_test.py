# portolan chart: the reader finds where each route's ink ends on the canvas. Route 18 must reach within 1.5 leagues of
# the shore, 19 within 2.5, and 20 must end far out (over 8) and furthest right. Same seed -> same chart.
# KNOWN-BAD: drawing route 20 down to the shore (the false "they met" reading) must turn the reader DEAD.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    u=f'file://{d}/portolan-into-the-fog.html?seed=20261221'
    pg.goto(u); pg.wait_for_function('window.fog'); o=pg.evaluate('window.fog'); a=pg.evaluate("document.getElementById('cv').toDataURL()")
    chk('route ends read from pixels: '+', '.join(f"{g} {v['lg']}" for g,v in o['ends'].items()),'LIT' in o['verdict'])
    pg.goto(u); pg.wait_for_function('window.fog'); chk('same seed -> identical chart',pg.evaluate("document.getElementById('cv').toDataURL()")==a)
    pg.evaluate("LANES['20'].push([1650,0.2,0.4]);pt_draw()"); chk('KNOWN-BAD: route 20 drawn to the shore turns the reader DEAD','DEAD' in pg.evaluate('window.fog.verdict'))
    pg.goto(u); pg.wait_for_function('window.fog'); pg.click('#again'); chk('a new seed -> different rhumb lines',pg.evaluate("document.getElementById('cv').toDataURL()")!=a)
    chk('the story and ELI5 are there',len(pg.inner_text('.eli'))>600)
    pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(150); chk('phone width: no overflow',pg.evaluate("document.documentElement.scrollWidth<=392"))
    chk('no page errors',not errs); b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
