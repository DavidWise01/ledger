# hanging chain v0+1 · a weight at the middle: one shared-a fit against two separate fits; a and the weight against the plan; unequal pulls caught
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/charcoal-hanging-chain.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1691));pg.wait_for_function('window.chain2',timeout=60000);m=pg.evaluate('window.chain2');print('   ',m)
    chk('one pull: shared fit within 1.3 of separate, a within 5%, the weight within 15%',m['ok'])
    ok=[];kb=[]
    for k in range(1,31):
        pg.goto(U(k));pg.wait_for_function('window.chain2',timeout=60000);ok.append(pg.evaluate('window.chain2.ok'));kb.append(pg.evaluate('knownBadPull().caught'))
    chk(f'30 more weighted chains, every one a single pull ({sum(ok)}/30)',all(ok))
    chk(f'KNOWN-BAD: halves pulling 1.4 × apart are caught ({sum(kb)}/30)',all(kb))
    pg.goto(U(1691));pg.wait_for_function('window.chain2',timeout=60000);a1=pg.evaluate("document.getElementById('c2').toDataURL()")
    pg.evaluate('knownBadPull()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c2').toDataURL()")==a1)
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
