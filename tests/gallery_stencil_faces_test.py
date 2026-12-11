# stencil v0+1 · the same word cut in three more typefaces: one piece, the same middles held, a missing bridge caught in each; each face really drawn
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/stencil-bridges.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    ok=[];real=[]
    for k in [1923]+list(range(1,10)):
        pg.goto(U(k));pg.wait_for_function('window.stencil2',timeout=60000);m=pg.evaluate('window.stencil2');ok.append(m['ok']);real.append(all(r['real'] for r in m['rows']))
    chk(f'10 words in three more typefaces: one piece, same middles, a missing bridge caught in each ({sum(ok)}/10)',all(ok))
    chk('all three typefaces really drawn (not a fallback)',all(real))
    chk('a typeface that is not installed is detected as missing',not pg.evaluate('''(()=>{const g=document.createElement('canvas').getContext('2d'),m=fb=>{g.font=`bold 40px "No Such Face", ${fb}`;return g.measureText('BOARDQ').width};return Math.abs(m('monospace')-m('serif'))<.01})()'''))
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
