import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'ebru.png')
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/marbling-bobber.html?seed=623');pg.wait_for_function('window.ebru',timeout=90000)
    e=pg.evaluate('window.ebru');print('   ',e)
    s=pg.evaluate('selfCheck()');print('   ',{k:round(v,1) for k,v in s.items()})
    chk('a drop keeps the paint\'s area (within 0.1%)',abs(s['afterDrop']/s['square']-1)<1e-3)
    chk('KNOWN-BAD: the wrong drop rule changes the area (>10%)',abs(s['afterWrongRule']/s['square']-1)>.1)
    chk('a comb tine keeps the area too (within 1%)',abs(s['afterTine']/s['square']-1)<1e-2)
    a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(f'file://{d}/marbling-bobber.html?seed=623');pg.wait_for_function('window.ebru',timeout=90000)
    chk('same seed -> identical float',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    pg.click('#again');pg.wait_for_function('window.ebru.seed!==623',timeout=90000)
    chk('KNOWN-BAD: a new seed -> a different float',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>500)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
