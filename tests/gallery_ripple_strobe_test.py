# ripple tank v0+1 · four frames in time: λ from the strip's repeat, the slide between frames, f = v/λ against the motor; doubled frequency caught
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/ripple-tank-ceiling.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1801));pg.wait_for_function('window.ripple2',timeout=120000);m=pg.evaluate('window.ripple2');print('   ',m)
    chk('wavelength and frequency from the frames, each within 3%',m['ok'])
    ok=[];kb=[]
    for k in range(1,31):
        pg.goto(U(k));pg.wait_for_function('window.ripple2',timeout=120000);ok.append(pg.evaluate('window.ripple2.ok'));kb.append(pg.evaluate('knownBadFast().caught'))
    chk(f'30 more tanks, speed = spacing × frequency ({sum(ok)}/30)',all(ok))
    chk(f'KNOWN-BAD: frames at twice the motor frequency are caught ({sum(kb)}/30)',all(kb))
    pg.goto(U(1801));pg.wait_for_function('window.ripple2',timeout=120000);a1=pg.evaluate("document.getElementById('c2').toDataURL()")
    pg.evaluate('knownBadFast()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c2').toDataURL()")==a1)
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
