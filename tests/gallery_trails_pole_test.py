# star trails v0+1 · the pole found on the photograph (gradient lines through every trail), the exposure measured about it; a sky turning elsewhere
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/star-trails-cabin.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1967));pg.wait_for_function('window.trails2',timeout=120000);m=pg.evaluate('window.trails2');print('   ',m)
    chk('the pole found within 3 px, and the exposure about it within 3%',m['ok'])
    ok=[];kb=[]
    for k in range(1,41):
        pg.goto(U(k));pg.wait_for_function('window.trails2',timeout=120000);ok.append(pg.evaluate('window.trails2.ok'));kb.append(pg.evaluate('knownBadPole().caught'))
    chk(f'40 more nights, north and the exposure out of the picture alone ({sum(ok)}/40)',all(ok))
    chk(f'KNOWN-BAD: a sky turning about a point 30 px off is caught ({sum(kb)}/40)',all(kb))
    pg.goto(U(1967));pg.wait_for_function('window.trails2',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.evaluate('knownBadPole()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
