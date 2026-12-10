# tree rings v0+1 · cross-dating: the core's ring pattern slid along the stump's gives its felling year; a core drawn a year out is caught
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/tree-rings-stump.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1976));pg.wait_for_function('window.rings2',timeout=60000);m=pg.evaluate('window.rings2');print('   ',m)
    chk('the core cross-dates to its labelled felling year',m['ok'] and m['r']>0.6)
    ok=[];kb=[]
    for k in range(1,41):
        pg.goto(U(k));pg.wait_for_function('window.rings2',timeout=60000);ok.append(pg.evaluate('window.rings2.ok'));kb.append(pg.evaluate('knownBadDate().caught'))
    chk(f'40 more stumps and cores, every felling year from the pattern ({sum(ok)}/40)',all(ok))
    chk(f'KNOWN-BAD: a core drawn a year out from its label is caught ({sum(kb)}/40)',all(kb))
    pg.goto(U(1976));pg.wait_for_function('window.rings2',timeout=60000);a1=pg.evaluate("document.getElementById('c2').toDataURL()")
    pg.evaluate('knownBadDate()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c2').toDataURL()")==a1)
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
