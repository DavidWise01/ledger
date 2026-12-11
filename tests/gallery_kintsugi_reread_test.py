# kintsugi v0+2 · the first bowl re-read with the warmth rule; v0's blue-glaze guard shown to be what kept it right
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/kintsugi-mended-bowl.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    ok=[];kb=[]
    for k in [1600]+list(range(1,11)):
        pg.goto(U(k));pg.wait_for_function('window.kintsugi0w',timeout=60000);m=pg.evaluate('window.kintsugi0w');ok.append(m['ok'] and m['old']==m['want']);kb.append(pg.evaluate('knownBadWide().caught'))
    chk(f'11 first bowls: the warmth rule and the first bowl’s own rule both give 1 + cracks + crossings ({sum(ok)}/11)',all(ok))
    chk(f'KNOWN-BAD: without its blue-glaze guard the first rule miscounts wider highlights; with it, it does not ({sum(kb)}/11)',all(kb))
    chk('v0+2 ELI5 present',len(pg.inner_text('#eli5c'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
