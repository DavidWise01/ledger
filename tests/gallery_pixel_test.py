import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'pixel.png')
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/pixel-ice-village.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1983));pg.wait_for_function('window.pixel',timeout=60000);m=pg.evaluate('window.pixel');print('   ',m)
    chk('ice dither read from the finished picture: every block within 1/16 of its intended lightness, 16 colours or fewer',m['ok'] and m['blocks']>100)
    ok=[]
    for k in range(1,25):
        pg.goto(U(k));pg.wait_for_function('window.pixel',timeout=60000);ok.append(pg.evaluate('window.pixel.ok'))
    chk(f'24 more nights: dither holds ({sum(ok)}/24)',all(ok))
    pg.goto(U(1983));pg.wait_for_function('window.pixel',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1983));pg.wait_for_function('window.pixel',timeout=60000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    kb=pg.evaluate('noDither()');print('    known-bad',kb)
    chk(f"KNOWN-BAD: switch the dither off and the ice bands into stripes ({kb['worst']*16:.1f}/16 off)",kb['worst']>.25)
    chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.pixel.seed!==1983',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>600)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
