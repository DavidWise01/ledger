# batik sunflower · pale seeds found on the finished cloth; centre from the straight line of squared distance against order; median turn against the golden angle
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/batik-sunflower.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1100}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1618));pg.wait_for_function('window.sunflower',timeout=60000);m=pg.evaluate('window.sunflower');print('   ',m)
    chk('the shelf cloth: all 150 seeds found, the golden angle within 0.25°, centre within 1 px',m['ok'] and m['n']==150 and m['centreErr']<1)
    ok=[];ka=[];kr=[]
    for k in range(1,21):
        pg.goto(U(k));pg.wait_for_function('window.sunflower',timeout=60000);ok.append(pg.evaluate('window.sunflower.ok'));ka.append(pg.evaluate('knownBadAngle().caught'));kr.append(pg.evaluate('knownBadRope().caught'))
    chk(f'20 more cloths, every one a sunflower ({sum(ok)}/20)',all(ok))
    chk(f'KNOWN-BAD: seeds turned 137.0° are caught ({sum(ka)}/20)',all(ka))
    chk(f'KNOWN-BAD: seeds spaced evenly outward are caught ({sum(kr)}/20)',all(kr))
    pg.goto(U(1618));pg.wait_for_function('window.sunflower',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()");pg.evaluate('knownBadAngle()')
    chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
