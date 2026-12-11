# spray stencil · light card pixels joined into pieces on the finished picture: exactly one; the middles held = the capitals' own middles
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/stencil-bridges.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1923));pg.wait_for_function('window.stencil',timeout=60000);m=pg.evaluate('window.stencil');print('   ',m)
    chk('the shelf stencil: one piece of card, 3 middles held (P, O, D)',m['ok'] and m['held']==3)
    ok=[];kb=[]
    for k in range(1,16):
        pg.goto(U(k));pg.wait_for_function('window.stencil',timeout=60000);ok.append(pg.evaluate('window.stencil.ok'));kb.append(pg.evaluate('knownBadNoBridge().caught'))
    chk(f'15 more words, nothing falls out and every middle accounted for ({sum(ok)}/15)',all(ok))
    chk(f'KNOWN-BAD: a letter with a middle cut without its bridge is caught ({sum(k is True for k in kb)}/15)',all(k is True for k in kb))
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
