# isotype chart: the reader counts the figures per row from the pixels; the pull-only rows must be shorter than the
# lattice rows (40-100%, the closest start over 80%) and the lattice rows must shrink with the gap. Same seed -> same
# print. KNOWN-BAD: doubling the pull-only numbers must turn the reader DEAD (this is the claim the first caption made).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    u=f'file://{d}/isotype-the-pull-explains-the-stretch.html?seed=20261221'
    pg.goto(u); pg.wait_for_function('window.iso'); o=pg.evaluate('window.iso'); a=pg.evaluate("document.getElementById('cv').toDataURL()")
    chk('rows read from pixels: '+', '.join(f"{r['gap']} {r['lattice']}/{r['pull']}" for r in o['rows']),'LIT' in o['verdict'])
    chk('the figure counts match the numbers (17 and 14 at gap 8.5)',o['rows'][0]['lattice']==17 and o['rows'][0]['pull']==14)
    pg.goto(u); pg.wait_for_function('window.iso'); chk('same seed -> identical print',pg.evaluate("document.getElementById('cv').toDataURL()")==a)
    pg.evaluate("ROWS.forEach(r=>r[2]=1+2*(r[1]-1));is_draw()"); chk('KNOWN-BAD: pull rows longer than the lattice rows turn the reader DEAD','DEAD' in pg.inner_text('#rd'))
    pg.goto(u); pg.wait_for_function('window.iso'); pg.click('#again'); chk('a new seed -> a different print',pg.evaluate("document.getElementById('cv').toDataURL()")!=a)
    chk('the story and ELI5 are there',len(pg.inner_text('.eli'))>600)
    pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(150); chk('phone width: no overflow',pg.evaluate("document.documentElement.scrollWidth<=392"))
    chk('no page errors',not errs); b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
