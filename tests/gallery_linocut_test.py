import sys,time
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    t=time.time();pg.goto(f'file://{d}/linocut-radio.html?seed=73');pg.wait_for_function('window.lino',timeout=90000)
    gl=pg.evaluate('window.lino');print('   ',gl,f'{time.time()-t:.1f}s')
    chk('red plate off register by 3-8 px, like a hand pull',3<=gl['offx']<=8 and 3<=gl['offy']<=7)
    a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(f'file://{d}/linocut-radio.html?seed=73');pg.wait_for_function('window.lino',timeout=90000)
    chk('same seed -> identical cuts',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path='/tmp/lino.png')
    pg.click('#again');pg.wait_for_timeout(300);pg.wait_for_function('window.lino.seed!==73',timeout=90000)
    chk('KNOWN-BAD: a new seed -> different cuts',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>500)
    chk('no page errors',not errs);[print('   ',e) for e in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
