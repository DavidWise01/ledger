# tangram · seven pieces of one square: each piece's coverage, measured on the finished pixels, over its true area, against the median of the seven
import sys,os
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/tangram-seven-pieces.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(7));pg.wait_for_function('window.tangram',timeout=90000);m=pg.evaluate('window.tangram');print('   ',m)
    chk('every piece is its quarter, eighth or sixteenth of the square: worst within 1.5% of its own size',m['ok'])
    ok=[];kb=[]
    for k in range(8,38):
        pg.goto(U(k));pg.wait_for_function('window.tangram',timeout=90000);ok.append(pg.evaluate('window.tangram.ok'));kb.append(pg.evaluate('knownBadGrow().wrong')==['medium'])
    chk(f'30 more squares, every piece its size ({sum(ok)}/30)',all(ok))
    chk(f'KNOWN-BAD: the medium triangle cut 5% too big each way is caught, and only that piece ({sum(kb)}/30)',all(kb))
    pg.goto(U(7));pg.wait_for_function('window.tangram',timeout=90000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(7));pg.wait_for_function('window.tangram',timeout=90000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBadGrow()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.tangram.seed!==7',timeout=90000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1000)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
