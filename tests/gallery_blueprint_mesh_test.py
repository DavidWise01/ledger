# blueprint v0+1 · do the gears mesh? each gear's phase from its tooth edges; tooth into gap at each contact; a wrong roll and a half-tooth turn
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/blueprint-gear-train.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1936));pg.wait_for_function('window.gears2',timeout=120000);m=pg.evaluate('window.gears2');print('   ',m)
    chk('A–B and B–C: every tooth within 1.5 px of the middle of a gap',m['ok'])
    ok=[];teeth=[];kf=[];kh=[]
    for k in range(1,41):
        pg.goto(U(k));pg.wait_for_function('window.gears2',timeout=120000);ok.append(pg.evaluate('window.gears2.ok'));teeth.append(pg.evaluate('window.gears.ok'))
        f=pg.evaluate('knownBadFlip()');(kf.append(f['caught']) if f['caught'] is not None else None);kh.append(pg.evaluate('knownBadHalf().caught'))
    chk(f'40 more drawings, every train can turn ({sum(ok)}/40), and every tooth count still holds ({sum(teeth)}/40)',all(ok) and all(teeth))
    chk(f'KNOWN-BAD: gear C rolled the wrong way is caught wherever the two rolls differ ({sum(kf)}/{len(kf)})',all(kf) and len(kf)>=25)
    chk(f'KNOWN-BAD: gear C turned half a tooth is caught ({sum(kh)}/40)',all(kh))
    pg.goto(U(1936));pg.wait_for_function('window.gears2',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.evaluate('knownBadFlip()');pg.evaluate('knownBadHalf()');chk('restored after the known-bads',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
