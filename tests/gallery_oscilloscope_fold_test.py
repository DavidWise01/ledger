# oscilloscope v0+2 · the first folded phase found by coarse scan + step back equals the full scan's, and the known-bad is still caught
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/oscilloscope-two-forks.html?seed={s}'
FULL='''(()=>{for(let k=0;k<2000;k++){const T=touches(PL.a,PL.b,k/2000*Math.PI,PL.Ax,PL.Ay);if(T.top.length!==PL.b||T.right.length!==PL.a)return k;}return null})()'''
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    same=[];kb=[]
    for k in [6,7,10,13,19]+list(range(1,6)):
        pg.goto(U(k));pg.wait_for_function('window.scope2',timeout=60000);same.append(pg.evaluate(FULL)==pg.evaluate('firstFolded()'));kb.append(pg.evaluate('knownBadFold().caught'))
    chk(f'10 fork pairs: the fast search finds the same first folded phase as the full one ({sum(same)}/10)',all(same))
    chk(f'the folded-phase known-bad is still caught ({sum(bool(x) for x in kb)}/10)',all(kb))
    chk('v0+2 ELI5 present',len(pg.inner_text('#eli5c'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
