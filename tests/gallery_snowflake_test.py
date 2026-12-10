# snowflake · the photograph spun against itself round its own found centre; the largest turn that lands is its order, and it must be six
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/snowflake-on-wool.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1885));pg.wait_for_function('window.flake',timeout=120000);m=pg.evaluate('window.flake');print('   ',m)
    chk('six arms: turned by sixths it lands back (score over 0.9), by fifths it does not',m['ok'] and m['s6']>0.9 and m['s5']<0.3)
    ok=[];kb=[]
    for k in range(1,41):
        pg.goto(U(k));pg.wait_for_function('window.flake',timeout=120000);ok.append(pg.evaluate('window.flake.ok'));kb.append(pg.evaluate('knownBadFive().caught'))
    chk(f'40 more flakes, every one six-armed ({sum(ok)}/40)',all(ok))
    chk(f'KNOWN-BAD: a five-armed flake is caught ({sum(kb)}/40)',all(kb))
    pg.goto(U(1885));pg.wait_for_function('window.flake',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1885));pg.wait_for_function('window.flake',timeout=120000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBadFive()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.flake.seed!==1885',timeout=120000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
