# kintsugi bowl · glazed pieces counted between the gold seams on the finished pixels, against 1 + cracks + crossings
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/kintsugi-mended-bowl.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1600));pg.wait_for_function('window.kintsugi',timeout=60000);m=pg.evaluate('window.kintsugi');print('   ',m)
    chk('the shelf bowl: pieces counted = 1 + cracks + crossings',m['ok'])
    ok=[];kb=[]
    for k in range(1,16):
        pg.goto(U(k));pg.wait_for_function('window.kintsugi',timeout=60000);ok.append(pg.evaluate('window.kintsugi.ok'));kb.append(pg.evaluate('knownBadShort().caught'))
    chk(f'15 more bowls, every piece there ({sum(ok)}/15)',all(ok))
    chk(f'KNOWN-BAD: one crack stopping short of the rim is caught ({sum(kb)}/15)',all(kb))
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
