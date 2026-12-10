# chladni plate v0+2 · the bow laid side to side: the columns must object
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/chladni-plate-sand.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    kb=[]
    for k in [1921]+list(range(1,41)):
        pg.goto(U(k));pg.wait_for_function('window.chladni2',timeout=120000);kb.append(pg.evaluate('knownBadBowAcross().caught'))
    chk(f'KNOWN-BAD: the bow laid across the plate is caught by the columns ({sum(kb)}/41)',all(kb))
    pg.goto(U(1921));pg.wait_for_function('window.chladni2',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.evaluate('knownBadBowAcross()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    chk('v0+2 ELI5 present',len(pg.inner_text('#eli5c'))>300)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
