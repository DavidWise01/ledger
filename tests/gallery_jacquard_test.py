import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'jac.png')
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/jacquard-flowers-and-leaves.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1804));pg.wait_for_function('window.jacquard',timeout=60000);m=pg.evaluate('window.jacquard');print('   ',m)
    chk('every crossing read from the finished cloth shows the thread its card lifted (14,400 of 14,400)',m['allRight'] and m['total']==14400)
    ok=[]
    for k in range(1,25):
        pg.goto(U(k));pg.wait_for_function('window.jacquard',timeout=60000);ok.append(pg.evaluate('window.jacquard.allRight'))
    chk(f'24 more cloths: every crossing matches ({sum(ok)}/24)',all(ok))
    pg.goto(U(1804));pg.wait_for_function('window.jacquard',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1804));pg.wait_for_function('window.jacquard',timeout=60000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    kb=pg.evaluate('brokenEnd(60)');print('    known-bad',kb['ok'],kb['badCols'])
    chk('KNOWN-BAD: one broken warp end (column 60) never lifts, and the cloth shows exactly that column wrong',kb['badCols']==[60] and kb['ok']<kb['total'])
    chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.jacquard.seed!==1804',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>600)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
