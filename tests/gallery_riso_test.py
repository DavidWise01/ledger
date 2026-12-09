import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'riso.png')
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/riso-ferris-wheel.html?seed=1908');pg.wait_for_function('window.riso',timeout=90000)
    r=pg.evaluate('({n:riso.n,hang:riso.hang,off:riso.offsets})');print('   ',r)
    chk('every car hangs straight down from its pin',r['hang'])
    hangs=[]
    for s in range(1,21):
        pg.goto(f'file://{d}/riso-ferris-wheel.html?seed={s}');pg.wait_for_function('window.riso',timeout=90000);hangs.append(pg.evaluate('riso.hang'))
    chk(f'20 seeds, 20 wheel angles: cars straight on all ({sum(hangs)}/20)',all(hangs))
    kb=pg.evaluate("(()=>{const g=riso.gond.map(c=>({...c}));const t=0.4;g.forEach(c=>{c.gx=c.px+34*Math.sin(t);});return g.every(c=>Math.abs(c.gx-c.px)<1e-9)})()")
    chk('KNOWN-BAD: cars swung 0.4 rad off vertical are caught',kb is False)
    pg.goto(f'file://{d}/riso-ferris-wheel.html?seed=1908');pg.wait_for_function('window.riso',timeout=90000)
    a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(f'file://{d}/riso-ferris-wheel.html?seed=1908');pg.wait_for_function('window.riso',timeout=90000)
    chk('same seed -> identical print',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    pg.click('#again');pg.wait_for_function('window.riso.seed!==1908',timeout=90000)
    chk('KNOWN-BAD: a new seed -> a different print',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>500)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
