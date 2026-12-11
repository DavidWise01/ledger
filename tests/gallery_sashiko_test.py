# sashiko hitomezashi · thread or gap at every grid segment on the finished pixels; every line alternates; the bits read back equal the bits sewn
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/sashiko-hitomezashi.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1921));pg.wait_for_function('window.sashiko',timeout=60000);m=pg.evaluate('window.sashiko');print('   ',m)
    chk('the shelf cloth: 1300 segments, no slips, every line\'s bit read back as sewn',m['ok'])
    ok=[];kb=[]
    for k in range(1,16):
        pg.goto(U(k));pg.wait_for_function('window.sashiko',timeout=60000);ok.append(pg.evaluate('window.sashiko.ok'));kb.append(pg.evaluate('knownBadFlip().caught'))
    chk(f'15 more cloths, every one sewn as written ({sum(ok)}/15)',all(ok))
    chk(f'KNOWN-BAD: one stitch sewn where a gap should be is caught ({sum(kb)}/15)',all(kb))
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
