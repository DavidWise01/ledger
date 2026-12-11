# neon sign v0+1 · the dead letter read from the white-hot pixels, not taken from the plan; the dead letter re-lit is caught
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/neon-arcade-sign.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1200,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    ok=[];kb=[]
    for k in [1979]+list(range(1,12)):
        pg.goto(U(k));pg.wait_for_function('window.neon2',timeout=60000);ok.append(pg.evaluate('window.neon2.ok'));kb.append(pg.evaluate('knownBadRelit().caught'))
    chk(f'12 signs: exactly one letter dark on the pixels, and it is the one meant to be out ({sum(ok)}/12)',all(ok))
    chk(f'KNOWN-BAD: the dead letter lit up again is caught ({sum(kb)}/12)',all(kb))
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
