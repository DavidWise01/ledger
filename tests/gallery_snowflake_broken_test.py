# snowflake v0+2 · the centre where the arms meet; a broken flake is a KNOWN-GOOD (still ice, still six); five arms still caught
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/snowflake-on-wool.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1885));pg.wait_for_function('window.flake3',timeout=120000);m=pg.evaluate('window.flake3');print('   ',m)
    chk('where the arms meet is within 1.5 px of the centre, and the flake reads six',m['ok'] and m['off']<=1.5)
    ok=[];kg=[];old=[];kb=[]
    for k in range(1,31):
        pg.goto(U(k));pg.wait_for_function('window.flake3',timeout=120000);ok.append(pg.evaluate('window.flake3.ok'));g=pg.evaluate('knownGoodBroken()');kg.append(g['passes']);old.append(g['oldOrder']!=6);kb.append(pg.evaluate('knownBadFive3().caught'))
    chk(f'30 more flakes read six about where their arms meet ({sum(ok)}/30)',all(ok))
    chk(f'KNOWN-GOOD: a flake with one arm snapped still reads six ({sum(kg)}/30)',all(kg))
    chk(f'and the first centre rejected those same broken flakes, which is why this exists ({sum(old)}/30)',all(old))
    chk(f'KNOWN-BAD: a five-armed flake is still caught ({sum(kb)}/30)',all(kb))
    pg.goto(U(1885));pg.wait_for_function('window.flake3',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.evaluate('knownGoodBroken()');pg.evaluate('knownBadFive3()');chk('restored after the known-good and known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    chk('v0+2 ELI5 present',len(pg.inner_text('#eli5c'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
