import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];SEED=1878;shot=os.path.join(tempfile.gettempdir(),'chrono.png')
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/chronophoto-the-planned-frame.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(SEED));pg.wait_for_function('window.print_',timeout=60000);m=pg.evaluate('window.print_');print('   ',m)
    chk('every glove found in the finished pixels, each within 6 px of the planned arc',m['ok'])
    ok=[]
    for k in range(1,25):
        pg.goto(U(k));pg.wait_for_function('window.print_',timeout=60000);ok.append(pg.evaluate('window.print_.ok'))
    chk(f'24 more prints: every exposure lands on its arc on all ({sum(ok)}/24)',all(ok))
    pg.goto(U(SEED));pg.wait_for_function('window.print_',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(SEED));pg.wait_for_function('window.print_',timeout=60000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    kb=pg.evaluate('skipExposure()');print('    known-bad',kb)
    chk(f"KNOWN-BAD: one exposure missing from the plate is caught (found {kb['found']} of {kb['want']})",not kb['ok'] and kb['found']==kb['want']-1)
    chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function(f'window.print_.seed!=={SEED}',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>600)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
