# foucault pendulum · fallen pegs counted on the finished floor, their direction from the chalk line; the latitude from 15.0411°/h × sin φ
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/foucault-pendulum-pegs.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1851));pg.wait_for_function('window.foucault',timeout=120000);m=pg.evaluate('window.foucault');print('   ',m)
    chk('the fallen pegs give the latitude within 2°, turning clockwise',m['ok'])
    ok=[];kb=[]
    for k in range(1,41):
        pg.goto(U(k));pg.wait_for_function('window.foucault',timeout=120000);ok.append(pg.evaluate('window.foucault.ok'));kb.append(pg.evaluate('(knownBadNorth().caught && knownBadWay().caught)'))
    chk(f'40 more nights, every floor knows where it is ({sum(ok)}/40)',all(ok))
    chk(f'KNOWN-BAD: pegs knocked 20° too far north, and a swing turning the wrong way, are each caught ({sum(kb)}/40)',all(kb))
    pg.goto(U(1851));pg.wait_for_function('window.foucault',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1851));pg.wait_for_function('window.foucault',timeout=120000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBadNorth()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.foucault.seed!==1851',timeout=120000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
