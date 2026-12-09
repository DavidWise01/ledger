import sys
from playwright.sync_api import sync_playwright
from PIL import Image
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    # chalkboard: same seed must give the same board; the math must match Node
    pg.goto(f'file://{d}/chalkboard-grain-truck.html?seed=20261209');pg.wait_for_function('window.board')
    bd=pg.evaluate('window.board');a1=pg.evaluate("document.getElementById('c').toDataURL()")
    chk('chalkboard math: V/1.2445 x lb/bu matches Node',abs(bd['bu']-bd['V']/1.2445)<1e-9 and abs(bd['lb']-bd['bu']*(56 if bd['grain']=='corn' else 60))<1e-6)
    pg.goto(f'file://{d}/chalkboard-grain-truck.html?seed=20261209');pg.wait_for_function('window.board')
    chk('same seed -> identical board, pixel for pixel',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path='/tmp/chalk.png')
    pg.click('#again');chk('KNOWN-BAD: a new seed -> a different board',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('chalkboard ELI5 present',len(pg.inner_text('.eli5'))>400)
    pg.goto(f'file://{d}/sampler-icehouse.html?seed=7');pg.wait_for_function('window.sampler')
    s1=pg.evaluate("document.getElementById('c').toDataURL()");st=pg.evaluate('window.sampler.stitches')
    pg.goto(f'file://{d}/sampler-icehouse.html?seed=7');pg.wait_for_function('window.sampler')
    chk('sampler: same seed -> identical cloth',pg.evaluate("document.getElementById('c').toDataURL()")==s1)
    chk(f'sampler stitch count plausible ({st})',2300<st<3300)
    pg.locator('canvas').screenshot(path='/tmp/sampler.png')
    pg.click('#again');chk('KNOWN-BAD: a new seed -> a different cloth',pg.evaluate("document.getElementById('c').toDataURL()")!=s1)
    pg.set_viewport_size({'width':390,'height':844});pg.wait_for_timeout(150)
    chk('phone width: no overflow',pg.evaluate("document.documentElement.scrollWidth<=392"))
    chk('no page errors',not errs);[print('   ',e) for e in errs]
    b.close()
for n in ['chalk','sampler']:
    im=Image.open(f'/tmp/{n}.png').convert('RGB');im.save(f'/tmp/{n}.jpg',quality=92,subsampling=0)
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
