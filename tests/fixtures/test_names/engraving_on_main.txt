import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'engraving.png')
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
P='engraving-lightning-rod.html'
# H1 rule: read the finished pixels, not only the number the page chose. A spy can skip painting the bolt (lineWidth 2.2).
SPY="(()=>{const P=CanvasRenderingContext2D.prototype,st=P.stroke;P.stroke=function(...a){if(window.__skipBolt&&Math.abs(this.lineWidth-2.2)<1e-6)return;return st.apply(this,a);};})();"
INK="(()=>{const e=engr,g=document.getElementById('c').getContext('2d'),a=e.P[e.P.length-2],b=e.tip;let dark=0;for(let k=1;k<=10;k++){const u=k/11,x=Math.round(a[0]+(b[0]-a[0])*u),y=Math.round(a[1]+(b[1]-a[1])*u);const d=g.getImageData(x-1,y-1,3,3).data;let m=255;for(let i=0;i<d.length;i+=4)m=Math.min(m,(d[i]+d[i+1]+d[i+2])/3);if(m<90)dark++;}return dark;})()"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/{P}?seed=1760');pg.wait_for_function('window.engr',timeout=90000)
    r=pg.evaluate('({hatches:engr.hatches,strikes:engr.strikesRod})');print('   ',r)
    chk('the bolt ends exactly on the rod tip',r['strikes'])
    hits=[]
    for s in range(1,21):
        pg.goto(f'file://{d}/{P}?seed={s}');pg.wait_for_function('window.engr',timeout=90000);hits.append(pg.evaluate('engr.strikesRod'))
    chk(f'20 seeds, 20 storms: the bolt finds the rod on all ({sum(hits)}/20)',all(hits))
    kb=pg.evaluate("(()=>{const e={...engr.end}; e[0]+=40; return Math.hypot(e[0]-engr.tip[0],e[1]-engr.tip[1])<1e-9})()")
    chk('KNOWN-BAD: a bolt ending 40 px off the tip is caught',kb is False)
    chk(f'tone is lines only: plausible stroke count ({r["hatches"]})',1500<r['hatches']<40000)
    pg.goto(f'file://{d}/{P}?seed=1760');pg.wait_for_function('window.engr',timeout=90000)
    a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(f'file://{d}/{P}?seed=1760');pg.wait_for_function('window.engr',timeout=90000)
    chk('same seed -> identical print',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    pg.click('#again');pg.wait_for_function('window.engr.seed!==1760',timeout=90000)
    chk('KNOWN-BAD: a new seed -> a different print',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>500)
    pg.set_viewport_size({'width':390,'height':844});pg.wait_for_timeout(150)
    chk('phone width: no overflow',pg.evaluate("document.documentElement.scrollWidth<=392"))
    for sk,label in ((0,'pixels: ink lies along the bolt’s last stretch into the tip'),(1,'KNOWN-BAD (pixels): the bolt left unpainted while engr still says it strikes')):
        q=b.new_page(viewport={'width':1400,'height':1000}); q.add_init_script(f'window.__skipBolt={sk};'+SPY)
        q.goto(f'file://{d}/{P}?seed=1760'); q.wait_for_function('window.engr',timeout=90000); n=q.evaluate(INK); print('    dark samples',n,'/10')
        chk(label, (n>=9) if not sk else (n<=2 and q.evaluate('engr.strikesRod'))); q.close()
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
