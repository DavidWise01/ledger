# chladni plate · sand heaps counted along chosen scan lines on the finished plate, against the zero crossings of the mode's formula
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/chladni-plate-sand.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1921));pg.wait_for_function('window.chladni',timeout=120000);m=pg.evaluate('window.chladni');print('   ',m)
    chk('every heap on every scan line within 4 px of a still line of the formula',m['ok'] and m['lines']>=4)
    ok=[];kb=[]
    for k in range(1,41):
        pg.goto(U(k));pg.wait_for_function('window.chladni',timeout=120000);ok.append(pg.evaluate('window.chladni.ok'));kb.append(pg.evaluate('knownBadMode().caught'))
    chk(f'40 more plates, every heap where its note says ({sum(ok)}/40)',all(ok))
    chk(f'KNOWN-BAD: sand drawn one mode up is caught ({sum(kb)}/40)',all(kb))
    pg.goto(U(1921));pg.wait_for_function('window.chladni',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1921));pg.wait_for_function('window.chladni',timeout=120000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBadMode()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.chladni.seed!==1921',timeout=120000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
