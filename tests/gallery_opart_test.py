import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'opart.png')
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1300,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/op-art-einstein-rosen.html?seed=1935');pg.wait_for_function('window.opart',timeout=60000)
    o=pg.evaluate('window.opart');print('   ',o)
    chk('rings equally spaced in proper distance (error < 1e-9)',o['spacing']<1e-9)
    chk("surface follows Flamm's slope (error < 1e-6)",o['slope']<1e-6)
    chk('KNOWN-BAD: a log-shaped funnel fails the slope check (>10%)',pg.evaluate('fakeSlope()')>.1)
    a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(f'file://{d}/op-art-einstein-rosen.html?seed=1935');pg.wait_for_function('window.opart',timeout=60000)
    chk('same seed -> identical board',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    pg.click('#again');pg.wait_for_function('window.opart.seed!==1935',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different board',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>500)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
