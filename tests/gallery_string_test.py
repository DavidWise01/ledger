# string art · the curve nobody drew: thread from nail k to nail 2k; the cardioid's edge read from the finished paint, in px
import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/string-art-cardioid.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1525));pg.wait_for_function('window.art',timeout=60000);m=pg.evaluate('window.art');print('   ',m)
    chk('the edge where the threads crowd in sits on the cardioid (2A+B)/3: median <= 2 px, 95% <= 4 px, found everywhere it was looked for',m['ok'] and m['found']==m['n'])
    ok=[];kb=[]
    for k in range(1,31):
        pg.goto(U(k));pg.wait_for_function('window.art',timeout=60000);ok.append(pg.evaluate('window.art.ok'));kb.append(not pg.evaluate('knownBad3().ok'))
    chk(f'30 more boards: every heart on its cardioid ({sum(ok)}/30)',all(ok))
    chk(f'KNOWN-BAD: wound nail k to nail 3k (a nephroid), every board is caught ({sum(kb)}/30)',all(kb))
    pg.goto(U(1525));pg.wait_for_function('window.art',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1525));pg.wait_for_function('window.art',timeout=60000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBad3()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.art.seed!==1525',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1000)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
