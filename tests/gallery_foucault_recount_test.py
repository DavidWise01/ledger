# foucault pendulum v0+1 · the turn read as the middle of the interval the count allows (φ + n − 1), bar 1.2°; v0 is frozen and its false alarm kept on record
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/foucault-pendulum-pegs.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1851));pg.wait_for_function('window.foucault2',timeout=60000);m=pg.evaluate('window.foucault2');print('   ',m)
    chk('the shelf night: latitude within 1.2°',m['ok'])
    ok=[];kb=[];er=[]
    for k in range(1,31):
        pg.goto(U(k));pg.wait_for_function('window.foucault2',timeout=60000);m=pg.evaluate('window.foucault2');ok.append(m['ok']);er.append(m['err']);kb.append(pg.evaluate('knownBadNorth3().caught'))
    chk(f'30 more nights within 1.2° (worst {max(er):.2f}°)',all(ok))
    chk(f'KNOWN-BAD: pegs knocked for a city only 3° further north are caught ({sum(kb)}/30)',all(kb))
    pg.goto(U(354));pg.wait_for_function('window.foucault2',timeout=60000)
    chk('night 354: frozen v0 still says MISMATCH (its 2.08° false alarm, kept on record) and v0+1 reads it right',(not pg.evaluate('window.foucault.ok')) and pg.evaluate('window.foucault2.ok'))
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
