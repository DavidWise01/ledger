import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'ships.png')
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/watercolour-two-ships.html?seed=1948');pg.wait_for_function('window.ships',timeout=60000)
    s=pg.evaluate('window.ships');print('   ',s)
    chk('every wave between the hulls fits a whole number of half-waves',s['fit'])
    chk('KNOWN-BAD: a 2.5-half-wave does not end at the hull',pg.evaluate('wrongFit()')>0.5)
    a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(f'file://{d}/watercolour-two-ships.html?seed=1948');pg.wait_for_function('window.ships',timeout=60000)
    chk('same seed -> identical painting',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    pg.click('#again');pg.wait_for_function('window.ships.seed!==1948',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different painting',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>500)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
