# sashiko v0+1 · the two-colour theorem: squares dyed along one path; every edge on the finished pixels agrees (stitch: differ, gap: match)
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/sashiko-hitomezashi.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    ok=[];kb=[]
    for k in [1921]+list(range(1,13)):
        pg.goto(U(k));pg.wait_for_function('window.sashiko2',timeout=60000);m=pg.evaluate('window.sashiko2');ok.append(m['ok'] and m['edges']==1200);kb.append(pg.evaluate('knownBadDye().caught'))
    chk(f'13 cloths: all 1200 edges agree with the two indigos ({sum(ok)}/13)',all(ok))
    chk(f'KNOWN-BAD: one square dyed the wrong indigo is caught ({sum(kb)}/13)',all(kb))
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
