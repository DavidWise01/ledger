# scrimshaw nautilus · spiral crossings along 12 rays on the finished pixels; growth per turn constant and equal to the drawn g
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/scrimshaw-nautilus.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1851));pg.wait_for_function('window.nautilus',timeout=60000);m=pg.evaluate('window.nautilus');print('   ',m)
    chk('the shelf tooth: growth per turn constant (3%) and as drawn (3%)',m['ok'])
    ok=[];kb=[]
    for k in range(1,16):
        pg.goto(U(k));pg.wait_for_function('window.nautilus',timeout=60000);ok.append(pg.evaluate('window.nautilus.ok'));kb.append(pg.evaluate('knownBadRope().caught'))
    chk(f'15 more teeth, every one a growing spiral ({sum(ok)}/15)',all(ok))
    chk(f'KNOWN-BAD: a coiled-rope spiral is caught ({sum(kb)}/15)',all(kb))
    chk('KNOWN-BAD: a shell grown 15% faster than labelled is caught',pg.evaluate('knownBadFast().caught'))
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
