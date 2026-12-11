# split-flap board · the 81 CI tests dealt longest-first into 2–6 lanes; flaps counted and measured on the finished pixels
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/split-flap-four-lanes.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(4));pg.wait_for_function('window.flaps',timeout=60000);m=pg.evaluate('window.flaps');print('   ',m)
    chk('the shelf board: 81 flaps, every lane as dealt, lanes finish within the longest test of each other',m['ok'] and m['total']==81)
    ok=[];kb=[];ns=set()
    for k in range(1,11):
        pg.goto(U(k));pg.wait_for_function('window.flaps',timeout=60000);ok.append(pg.evaluate('window.flaps.ok'));ns.add(pg.evaluate('window.flaps.n'));kb.append(pg.evaluate('knownBadDrop().caught'))
    chk(f'10 more boards ({sorted(ns)} lanes), every one complete ({sum(ok)}/10)',all(ok))
    chk(f'KNOWN-BAD: one flap dropped from the deal is caught ({sum(kb)}/10)',all(kb))
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
