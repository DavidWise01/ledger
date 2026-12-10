# blueprint · each gear's teeth counted along a ring inside its pitch circle on the finished drawing, edges placed against the plan
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/blueprint-gear-train.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1936));pg.wait_for_function('window.gears',timeout=120000);m=pg.evaluate('window.gears');print('   ',m)
    chk('every gear: its tooth edges counted and each within 2 px of a planned edge',m['ok'])
    ok=[];kb=[]
    for k in range(1,41):
        pg.goto(U(k));pg.wait_for_function('window.gears',timeout=120000);ok.append(pg.evaluate('window.gears.ok'));kb.append(pg.evaluate('knownBadTooth().caught'))
    chk(f'40 more drawings, every gear its teeth ({sum(ok)}/40)',all(ok))
    chk(f'KNOWN-BAD: the middle gear cut with one tooth too many is caught ({sum(kb)}/40)',all(kb))
    pg.goto(U(1936));pg.wait_for_function('window.gears',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1936));pg.wait_for_function('window.gears',timeout=120000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBadTooth()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.gears.seed!==1936',timeout=120000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
