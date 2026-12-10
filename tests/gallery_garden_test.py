# raked gravel · the dry garden: groove spacing in open gravel and round every rock, read from the finished pixels, must equal the rake's tines
import sys,os
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/raked-gravel-garden.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(15));pg.wait_for_function('window.garden',timeout=120000);m=pg.evaluate('window.garden');print('   ',m)
    chk('open gravel and every rock\'s rings: spacing within 0.25 px of the rake',m['ok'])
    ok=[];kb=[]
    for k in range(16,46):
        pg.goto(U(k));pg.wait_for_function('window.garden',timeout=120000);ok.append(pg.evaluate('window.garden.ok'));r=pg.evaluate('knownBadWide()');kb.append(r['wrong']==[r['wide']] and r['openOk'])
    chk(f'30 more mornings, one rake everywhere ({sum(ok)}/30)',all(ok))
    chk(f'KNOWN-BAD: one rock raked with a rake 25% wider is caught at that rock only, open gravel untouched ({sum(kb)}/30)',all(kb))
    pg.goto(U(15));pg.wait_for_function('window.garden',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(15));pg.wait_for_function('window.garden',timeout=120000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBadWide()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.garden.seed!==15',timeout=120000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    pg.goto(U(15));pg.wait_for_function('window.garden2',timeout=120000);g2=pg.evaluate('window.garden2');print('    v0+1',g2)
    chk('v0+1 every rock sits in its rings: colour centroid within 4 px of the rings\' best-fit centre',g2['ok'])
    okn=[];kbn=[]
    for k in range(16,36):
        pg.goto(U(k));pg.wait_for_function('window.garden2',timeout=120000);okn.append(pg.evaluate('window.garden2.ok'));r=pg.evaluate('knownBadNudge()');kbn.append(r['wrong']==[r['nudged']])
    chk(f'v0+1 20 more gardens, every rock in its rings ({sum(okn)}/20)',all(okn))
    chk(f'KNOWN-BAD: one rock nudged 7 px after raking is caught, and only that rock ({sum(kbn)}/20)',all(kbn))
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
