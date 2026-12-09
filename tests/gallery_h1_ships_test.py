# H1 fix · watercolour: read each standing wave between the hulls from the painted water.
# For every wave line, the darkest pixel in its band gives the painted height at each column; count the lobes and check both ends sit at the hull.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
SPY="""(()=>{const P=CanvasRenderingContext2D.prototype,mt=P.moveTo,lt=P.lineTo,st=P.stroke;window.__waves=[];let cur=null;
const isWave=c=>/rgba\\(30, ?50, ?70/.test(c.strokeStyle);
P.moveTo=function(x,y){cur=[[x,y]];return mt.call(this,x,y);};
P.lineTo=function(x,y){if(cur){if(window.__bad&&__waves.length===0&&isWave(this)){const t=cur.length/80;y=cur[0][1]+5*Math.sin(2.5*Math.PI*t);}cur.push([x,y]);}return lt.call(this,x,y);};
P.stroke=function(...a){if(cur&&cur.length===81&&isWave(this))__waves.push(cur);cur=null;return st.apply(this,a);};})();"""
READ="""(()=>{const c=document.querySelector('canvas'),x=c.getContext('2d'),W=c.width,D=x.getImageData(0,0,W,c.height).data,out=[];
const lum=(px,py)=>{const p=(py*W+px)*4;return D[p]+D[p+1]+D[p+2];};
__waves.forEach((w,j)=>{const y0=w[0][1],xa=Math.ceil(w[0][0])+1,xb=Math.floor(w[w.length-1][0])-1,dev=[];
  for(let px=xa;px<=xb;px++){let best=1e9,by=0;for(let py=Math.round(y0)-9;py<=Math.round(y0)+9;py++){const l=lum(px,py);if(l<best){best=l;by=py;}}dev.push(by-y0);}
  let lobes=0,sign=0,run=0,cand=0;for(const v of dev.slice(2,-2)){const s=v>1.5?1:v<-1.5?-1:0;if(!s)continue;if(s===cand)run++;else{cand=s;run=1;}if(run===3&&s!==sign){lobes++;sign=s;}}
  const end=Math.max(Math.abs(dev[0]),Math.abs(dev[dev.length-1]));out.push({lobes,end});});
return{modes:window.ships.modes.map(m=>m.n),read:out};})()"""
with sync_playwright() as p:
    b=p.chromium.launch();allok=[];
    for s in [1948]+list(range(1,16)):
        pg=b.new_page(viewport={'width':1400,'height':1000});pg.add_init_script(SPY);pg.goto(f'file://{d}/watercolour-two-ships.html?seed={s}');pg.wait_for_function('window.ships',timeout=60000)
        r=pg.evaluate(READ);pg.close()
        ok=len(r['read'])==len(r['modes']) and all(q['lobes']==n and q['end']<=2.2 for q,n in zip(r['read'],r['modes']))
        allok.append(ok)
        if not ok or s==1948:print('   ',s,r)
    chk(f'every wave between the hulls, read from the painted water: lobes = its half-waves, both ends at the hull ({sum(allok)}/16 paintings)',all(allok))
    pg=b.new_page(viewport={'width':1400,'height':1000});pg.add_init_script('window.__bad=1;'+SPY);pg.goto(f'file://{d}/watercolour-two-ships.html?seed=1948');pg.wait_for_function('window.ships',timeout=60000)
    r=pg.evaluate(READ);print('    known-bad',r);pg.close()
    q=r['read'][0]
    chk('KNOWN-BAD: paint the first wave as 2.5 half-waves; the page still says "all fit", the pixels show it hitting the hull mid-swing',q['end']>2)
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
