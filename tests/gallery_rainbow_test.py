# double rainbow · the four colour edges found on the finished painting; the colour order of each bow and the two tan ratios
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/gouache-double-rainbow.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1637));pg.wait_for_function('window.rainbow',timeout=120000);m=pg.evaluate('window.rainbow');print('   ',m)
    chk('red outside the inner bow, inside the outer, and both ratios within 2%',m['ok'] and m['order'])
    ok=[];kb=[]
    for k in range(1,41):
        pg.goto(U(k));pg.wait_for_function('window.rainbow',timeout=120000);ok.append(pg.evaluate('window.rainbow.ok'));kb.append(pg.evaluate('(knownBadUnreversed().caught && knownBadClose().caught)'))
    chk(f'40 more showers, both bows right ({sum(ok)}/40)',all(ok))
    chk(f'KNOWN-BAD: an outer bow not reversed, and one painted too close, are each caught ({sum(kb)}/40)',all(kb))
    pg.goto(U(1637));pg.wait_for_function('window.rainbow',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1637));pg.wait_for_function('window.rainbow',timeout=120000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBadUnreversed()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.rainbow.seed!==1637',timeout=120000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
