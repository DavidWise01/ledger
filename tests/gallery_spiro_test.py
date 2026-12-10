# spirograph · the kitchen table: each pen's petal count and reach, read from the finished pixels, must match its gear teeth
import sys,os
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/spirograph-kitchen-table.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1965));pg.wait_for_function('window.spiro',timeout=120000);m=pg.evaluate('window.spiro');print('   ',m)
    chk('every pen: petals = ring/gcd(ring, wheel), reach within 2.5 px of (R - r + d) tooth-lengths',m['ok'])
    ok=[];kb=[]
    for k in range(1,31):
        pg.goto(U(k));pg.wait_for_function('window.spiro',timeout=120000);ok.append(pg.evaluate('window.spiro.ok'));kb.append(pg.evaluate('knownBadTooth().wrong')==['blue'])
    chk(f'30 more afternoons, every flower what its gears say ({sum(ok)}/30)',all(ok))
    chk(f'KNOWN-BAD: the blue wheel one tooth bigger is caught, and only blue ({sum(kb)}/30)',all(kb))
    pg.goto(U(1965));pg.wait_for_function('window.spiro',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1965));pg.wait_for_function('window.spiro',timeout=120000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBadTooth()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.spiro.seed!==1965',timeout=120000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    pg.goto(U(1965));pg.wait_for_function('window.spiro2',timeout=120000);s2=pg.evaluate('window.spiro2');print('    v0+1',s2)
    chk('v0+1 the outside wheel (one trip round a fixed gear): petals = R/r and reach within 2.5 px of (R + r + d)',s2['ok'])
    ok2=[];kb2=[]
    for k in range(1,21):
        pg.goto(U(k));pg.wait_for_function('window.spiro2',timeout=120000);ok2.append(pg.evaluate('window.spiro2.ok'));kb2.append(pg.evaluate('knownBadTooth2().caught'))
    chk(f'v0+1 20 more outside flowers ({sum(ok2)}/20)',all(ok2))
    chk(f'KNOWN-BAD: the outside wheel one tooth bigger is caught ({sum(kb2)}/20)',all(kb2))
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
