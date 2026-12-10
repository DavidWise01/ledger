# zellige · the courtyard stars: every whole star, turned an eighth round, must match itself on the finished pixels (worst 45° wedge, grey levels)
import sys,os
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/zellige-courtyard-stars.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1354));pg.wait_for_function('window.zellige',timeout=60000);m=pg.evaluate('window.zellige');print('   ',m)
    chk('every whole star turns into itself: worst 45-degree wedge under the bar of 10 grey levels',m['ok'] and m['n']>=4)
    ok=[];kb=[]
    for k in range(1,31):
        pg.goto(U(k));pg.wait_for_function('window.zellige',timeout=60000);ok.append(pg.evaluate('window.zellige.ok'));r=pg.evaluate('knownBadChip()');kb.append(r['wrong']==[r['chipped']])
    chk(f'30 more floors, every star symmetric ({sum(ok)}/30)',all(ok))
    chk(f'KNOWN-BAD: one star cut with a point short is caught, and only that star ({sum(kb)}/30)',all(kb))
    pg.goto(U(1354));pg.wait_for_function('window.zellige',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1354));pg.wait_for_function('window.zellige',timeout=60000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBadChip()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.zellige.seed!==1354',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1000)
    chk('story present',len(pg.inner_text('.story'))>800)
    pg.goto(U(1354));pg.wait_for_function('window.zellige2',timeout=60000);z=pg.evaluate('window.zellige2');print('    v0+1',z)
    chk('v0+1 every star points the floor\'s way: furthest tip within 1.5 px of the shared heading',z['ok'])
    okz=[];kb22=[];kb4=[]
    for k in range(1,21):
        pg.goto(U(k));pg.wait_for_function('window.zellige2',timeout=60000);okz.append(pg.evaluate('window.zellige2.ok'))
        a=pg.evaluate('knownBadTurn(22.5)');c=pg.evaluate('knownBadTurn(4)')
        kb22.append(a['wrong']==[a['turned']] and a['selfSymmetricStill']);kb4.append(c['wrong']==[c['turned']] and c['selfSymmetricStill'])
    chk(f'v0+1 20 more floors, every heading shared ({sum(okz)}/20)',all(okz))
    chk(f'KNOWN-BAD: a star turned 22.5 deg passes the eighth-turn check (blind spot shown) and is caught by heading, only that star ({sum(kb22)}/20)',all(kb22))
    chk(f'KNOWN-BAD: a star turned only 4 deg, same ({sum(kb4)}/20)',all(kb4))
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
