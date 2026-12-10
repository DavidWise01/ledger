# oscilloscope v0+1 · four frames of a detuned pair; the touches placed per frame; the detuning solved back; a doubled roll and a folded phase
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/oscilloscope-two-forks.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1965));pg.wait_for_function('window.scope2',timeout=120000);m=pg.evaluate('window.scope2');print('   ',m)
    chk('four frames on the rolling figure, the detuning solved back within 10%',m['ok'])
    ok=[];kr=[];kf=[]
    for k in range(1,31):
        pg.goto(U(k));pg.wait_for_function('window.scope2',timeout=120000);ok.append(pg.evaluate('window.scope2.ok'));kr.append(pg.evaluate('knownBadRoll().caught'));kf.append(pg.evaluate('knownBadFold().caught')==True)
    chk(f'30 more pairs of forks, every roll the detuning it claims ({sum(ok)}/30)',all(ok))
    chk(f'KNOWN-BAD: frames rolled twice as fast are caught ({sum(kr)}/30)',all(kr))
    chk(f'KNOWN-BAD: the main figure at a folded phase is caught ({sum(kf)}/30)',all(kf))
    pg.goto(U(1965));pg.wait_for_function('window.scope2',timeout=120000);a1=pg.evaluate("document.getElementById('c2').toDataURL()");a0=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.evaluate('knownBadRoll()');pg.evaluate('knownBadFold()')
    chk('restored after the known-bads',pg.evaluate("document.getElementById('c2').toDataURL()")==a1 and pg.evaluate("document.getElementById('c').toDataURL()")==a0)
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
