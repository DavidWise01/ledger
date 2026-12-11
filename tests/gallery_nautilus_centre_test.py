# scrimshaw nautilus v0+1 · the centre found from the pixels (where turn-to-turn ratios are most even); a rope still caught at its best centre
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/scrimshaw-nautilus.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    ok=[];kb=[]
    for k in [1851]+list(range(1,9)):
        pg.goto(U(k));pg.wait_for_function('window.nautilus2',timeout=60000);ok.append(pg.evaluate('window.nautilus2.ok'));kb.append(pg.evaluate('knownBadRope2().caught'))
    chk(f'9 teeth: centre found within 2 px, growth re-read within 3% ({sum(ok)}/9)',all(ok))
    chk(f'KNOWN-BAD: a rope, its best centre searched for, is still caught ({sum(kb)}/9)',all(kb))
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
