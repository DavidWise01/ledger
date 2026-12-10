# ripple tank · quiet places counted and placed round a circle on the finished ceiling, against the minima of the true amplitude
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/ripple-tank-ceiling.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1801));pg.wait_for_function('window.ripple',timeout=120000);m=pg.evaluate('window.ripple');print('   ',m)
    chk('every quiet place found, each within 8 px of where the two waves cancel',m['ok'] and m['got']>=8)
    ok=[];kb=[]
    for k in range(1,41):
        pg.goto(U(k));pg.wait_for_function('window.ripple',timeout=120000);ok.append(pg.evaluate('window.ripple.ok'));kb.append(pg.evaluate('knownBadSpread().caught'))
    chk(f'40 more tanks, every quiet line in place ({sum(ok)}/40)',all(ok))
    chk(f'KNOWN-BAD: dippers drawn 1.25 × further apart are caught ({sum(kb)}/40)',all(kb))
    pg.goto(U(1801));pg.wait_for_function('window.ripple',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1801));pg.wait_for_function('window.ripple',timeout=120000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBadSpread()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.ripple.seed!==1801',timeout=120000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
