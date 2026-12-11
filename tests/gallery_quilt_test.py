# patchwork Pythagoras · fabric pixels classed by hue on the finished picture; red + green against blue within 1%
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/quilt-pythagoras.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1927));pg.wait_for_function('window.quilt',timeout=60000);m=pg.evaluate('window.quilt');print('   ',m)
    chk('the shelf quilt: red + green = blue within 1%',m['ok'])
    ok=[];kb=[]
    for k in range(1,16):
        pg.goto(U(k));pg.wait_for_function('window.quilt',timeout=60000);ok.append(pg.evaluate('window.quilt.ok'));kb.append(pg.evaluate('knownBad95().caught'))
    chk(f'15 more quilts, every one a² + b² = c² ({sum(ok)}/15)',all(ok))
    chk(f'KNOWN-BAD: a corner sewn at 95° is caught ({sum(kb)}/15)',all(kb))
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
