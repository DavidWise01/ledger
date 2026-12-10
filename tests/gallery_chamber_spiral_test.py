# bubble chamber v0+1 · an electron that loses energy spirals in; a pion beside it doesn't. Radius over each half of each trail, read from the film.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/bubble-chamber-event.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1955));pg.wait_for_function('window.chamber2',timeout=120000);m=pg.evaluate('window.chamber2');print('   ',m)
    chk('the electron winds in as the model says, the pion holds its radius (each within 0.15)',m['ok'])
    ok=[];ke=[];kp=[]
    for k in range(1,31):
        pg.goto(U(k));pg.wait_for_function('window.chamber2',timeout=120000);ok.append(pg.evaluate('window.chamber2.ok'))
        ke.append(pg.evaluate('knownBadNoLoss().caught'));kp.append(pg.evaluate('knownBadPiLoss().caught'))
    chk(f'30 more frames, both tracks behave as their particles ({sum(ok)}/30)',all(ok))
    chk(f'KNOWN-BAD: an electron drawn without losing energy is caught ({sum(ke)}/30)',all(ke))
    chk(f'KNOWN-BAD: a pion drawn losing energy is caught ({sum(kp)}/30)',all(kp))
    pg.goto(U(1955));pg.wait_for_function('window.chamber2',timeout=120000);a1=pg.evaluate("document.getElementById('c2').toDataURL()")
    pg.evaluate('knownBadNoLoss()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c2').toDataURL()")==a1)
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
