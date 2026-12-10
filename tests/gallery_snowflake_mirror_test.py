# snowflake v0+1 · every arm a mirror of itself: the best fold through the found centre; a pinwheel that the spin test cannot see
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/snowflake-on-wool.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1885));pg.wait_for_function('window.flake2',timeout=120000);m=pg.evaluate('window.flake2');print('   ',m)
    chk('the best fold matches its halves (score over 0.9)',m['ok'])
    ok=[];kb=[];silent=[]
    for k in range(1,31):
        pg.goto(U(k));pg.wait_for_function('window.flake2',timeout=120000);ok.append(pg.evaluate('window.flake2.ok'));r=pg.evaluate('knownBadPinwheel()');kb.append(r['caught']);silent.append(r['spinSilent'])
    chk(f'30 more flakes, every one its own mirror ({sum(ok)}/30)',all(ok))
    chk(f'KNOWN-BAD: a pinwheel flake is caught by the mirror ({sum(kb)}/30)',all(kb))
    chk(f'and the spin test stays silent on it, which is why the mirror exists ({sum(silent)}/30)',all(silent))
    pg.goto(U(1885));pg.wait_for_function('window.flake2',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.evaluate('knownBadPinwheel()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
