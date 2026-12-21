# neon sign: the reader turns each tube's crossing of the bar (read from the pixels) back into a time; the four must be in
# order and the first within 2% of the sealed tick (1140.74). Same seed -> same sign. KNOWN-BAD: swapping two races'
# tubes must turn the reader DEAD.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    u=f'file://{d}/neon-four-passes.html?seed=20261221'
    pg.goto(u); pg.wait_for_function('window.neon'); o=pg.evaluate('window.neon'); a=pg.evaluate("document.getElementById('cv').toDataURL()")
    chk('crossings read from the sign: '+', '.join(f'{g} {v}' for g,v in o['passes'].items()),'LIT' in o['verdict'])
    chk('the 17.5 tube is read within 3 steps of the measured 1135.6',abs(o['passes']['17.5']-1135.6)<3)
    pg.goto(u); pg.wait_for_function('window.neon'); chk('same seed -> identical sign',pg.evaluate("document.getElementById('cv').toDataURL()")==a)
    pg.evaluate("[NEON['18'],NEON['20']]=[NEON['20'],NEON['18']];ne_draw()"); chk('KNOWN-BAD: two races swapped turns the reader DEAD','DEAD' in pg.evaluate('window.neon.verdict'))
    pg.goto(u); pg.wait_for_function('window.neon'); pg.click('#again'); chk('a new seed -> a different wall',pg.evaluate("document.getElementById('cv').toDataURL()")!=a)
    chk('the story and ELI5 are there',len(pg.inner_text('.eli'))>600)
    pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(150); chk('phone width: no overflow',pg.evaluate("document.documentElement.scrollWidth<=392"))
    chk('no page errors',not errs); b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
