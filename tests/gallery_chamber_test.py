# bubble chamber · one event: each outgoing track's radius and curl, fitted to its bubbles on the finished film, against r = K p / B and its charge
import sys,os
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/bubble-chamber-event.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1955));pg.wait_for_function('window.chamber',timeout=120000);m=pg.evaluate('window.chamber');print('   ',m)
    chk('every track: radius within 3% of p/(qB) and curling the way its charge says',m['ok'] and m['n']>=3)
    ok=[];kf=[];kd=[]
    for k in range(1,31):
        pg.goto(U(k));pg.wait_for_function('window.chamber',timeout=120000);ok.append(pg.evaluate('window.chamber.ok'))
        a=pg.evaluate('knownBadFlip()');c=pg.evaluate('knownBadDouble()');kf.append(a['wrong']==[a['name']]);kd.append(c['wrong']==[c['name']])
    chk(f'30 more frames, every track its log line ({sum(ok)}/30)',all(ok))
    chk(f'KNOWN-BAD: one track with its charge flipped is caught, and only that track ({sum(kf)}/30)',all(kf))
    chk(f'KNOWN-BAD: one track with its momentum doubled is caught, and only that track ({sum(kd)}/30)',all(kd))
    pg.goto(U(1955));pg.wait_for_function('window.chamber',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1955));pg.wait_for_function('window.chamber',timeout=120000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBadFlip()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.chamber.seed!==1955',timeout=120000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
