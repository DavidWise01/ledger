# kintsugi v0+1 · wandering cracks: pieces counted between the gold = 1 + cracks + crossings; a self-crossing curl and a short crack caught
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/kintsugi-mended-bowl.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1600));pg.wait_for_function('window.kintsugi2',timeout=60000);m=pg.evaluate('window.kintsugi2');print('   ',m)
    chk('the shelf bowl, wandering cracks: pieces = 1 + cracks + crossings',m['ok'])
    ok=[];kc=[];ks=[]
    for k in range(1,13):
        pg.goto(U(k));pg.wait_for_function('window.kintsugi2',timeout=60000);ok.append(pg.evaluate('window.kintsugi2.ok'));kc.append(pg.evaluate('knownBadCurl().caught'));ks.append(pg.evaluate('knownBadShort2().caught'))
    chk(f'12 more bowls, every piece there ({sum(ok)}/12)',all(ok))
    chk(f'KNOWN-BAD: a crack that curls and crosses itself is caught ({sum(kc)}/12)',all(kc))
    chk(f'KNOWN-BAD: a wandering crack stopping short is caught ({sum(ks)}/12)',all(ks))
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
