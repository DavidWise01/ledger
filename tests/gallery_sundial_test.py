# garden sundial · engraved hour lines and the shadow's far edge, read by angle round the line root, against atan(sin φ tan 15°h)
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/sundial-verdigris-garden.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1652));pg.wait_for_function('window.sundial',timeout=120000);m=pg.evaluate('window.sundial');print('   ',m)
    chk('every visible hour line within 0.6° of its town\'s rule, the shadow edge within 1.5° of its hour',m['ok'] and m['lines']>=6)
    ok=[];kb=[]
    for k in range(1,41):
        pg.goto(U(k));pg.wait_for_function('window.sundial',timeout=120000);ok.append(pg.evaluate('window.sundial.ok'));kb.append(pg.evaluate('knownBadLat().caught') and pg.evaluate('knownBadHour().caught'))
    chk(f'40 more afternoons, every line and every shadow in place ({sum(ok)}/40)',all(ok))
    chk(f'KNOWN-BAD: a dial cut 12° too far north, and a shadow an hour late, are each caught ({sum(kb)}/40)',all(kb))
    pg.goto(U(1652));pg.wait_for_function('window.sundial',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1652));pg.wait_for_function('window.sundial',timeout=120000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBadLat()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.sundial.seed!==1652',timeout=120000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
