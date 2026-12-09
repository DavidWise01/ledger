# H1 fix · appended pixel checks for the three COUNT pages (pages stay frozen; we watch them paint from outside).
# Each page's own check only echoed a number its code chose. Here the canvas calls are recorded as they happen,
# and the finished pixels are read back against them. Each has a known-bad that sabotages the paint but not the number.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
SPY="""(()=>{const P=CanvasRenderingContext2D.prototype,gi=P.getImageData,pi=P.putImageData,arc=P.arc,fill=P.fill,st=P.stroke,mt=P.moveTo,lt=P.lineTo;
window.__gets=[];window.__puts=[];window.__arcs=[];window.__segs=[];window.__skip=window.__skip||0;let lastArc=null,path=[],nInk=0,nSt=0;
P.getImageData=function(...a){const r=gi.apply(this,a);if(this.canvas.width>800&&a[2]===this.canvas.width)__gets.push({w:a[2],h:a[3],d:r.data});return r;};
P.putImageData=function(img,...a){__puts.push(img);return pi.call(this,img,...a);};
P.arc=function(x,y,r,...a){lastArc=[x,y,r];return arc.call(this,x,y,r,...a);};
P.fill=function(...a){if(lastArc&&this.fillStyle==='#221e28'){nInk++;__arcs.push(lastArc);if(__skip&&nInk%__skip===0){lastArc=null;return;}}lastArc=null;return fill.apply(this,a);};
P.moveTo=function(x,y){path=[[x,y]];return mt.call(this,x,y);};P.lineTo=function(x,y){path.push([x,y]);return lt.call(this,x,y);};
let cell=0;P.stroke=function(...a){const lw=this.lineWidth,mine=Math.abs(lw-3.6)<1e-3||Math.abs(lw-5.5)<1e-3||lw===1;if(Math.abs(lw-3.6)<1e-3&&path.length===2)__segs.push(path.slice());const skipMe=__skip&&mine&&cell%__skip===0;if(lw===1&&mine)cell++;if(skipMe)return;return st.apply(this,a);};})();"""
def page(b,name,seed,skip=0):
    pg=b.new_page(viewport={'width':1400,'height':1000});pg.add_init_script(f'window.__skip={skip};'+SPY);pg.goto(f'file://{d}/{name}?seed={seed}');pg.wait_for_timeout(2500);return pg
LINO="""(()=>{const L=window.lino,R=__gets[1],C=__puts[__puts.length-1],W=R.w,H=R.h;let best=[-1,0,0];const sc={};
const isR=(x,y)=>{const p=(y*W+x)*4;return C.data[p]>110&&C.data[p]-C.data[p+1]>70;},inP=(x,y)=>R.d[(y*W+x)*4]>128;
const E=new Uint8Array(W*H),Re=new Uint8Array(W*H);for(let y=2;y<H-2;y++)for(let x=2;x<W-2;x++){const a=isR(x,y);if(a&&(!isR(x+2,y)||!isR(x-2,y)||!isR(x,y+2)||!isR(x,y-2)))E[y*W+x]=1;
  const b=inP(x,y);if(b&&(!inP(x+2,y)||!inP(x-2,y)||!inP(x,y+2)||!inP(x,y-2)))Re[y*W+x]=1;}
for(let dy=0;dy<=12;dy++)for(let dx=0;dx<=12;dx++){let s=0;for(let y=20;y<H-20;y++)for(let x=20;x<W-20;x++){const p=(y*W+x)*4,q=((y-dy)*W+(x-dx))*4;
  if(E[y*W+x]&&Re[(y-dy)*W+(x-dx)])s++;}sc[dx+','+dy]=s;if(s>best[0])best=[s,dx,dy];}
return{claimed:[L.offx,L.offy],read:[best[1],best[2]],peak:best[0],atWrong:sc[(Math.min(12,L.offx+3))+','+L.offy]};})()"""
STIP="""(()=>{const c=document.querySelector('canvas'),x=c.getContext('2d'),D=x.getImageData(0,0,c.width,c.height).data,W=c.width;let dark=0;
for(const[a,b]of __arcs){let m=1e9;const x0=Math.floor(a-.5),y0=Math.floor(b-.5);for(let j=0;j<2;j++)for(let i=0;i<2;i++){const p=((y0+j)*W+x0+i)*4;m=Math.min(m,D[p]+D[p+1]+D[p+2]);}if(m<3*244-120)dark++;}return{claimed:window.stipple.dots,drawn:__arcs.length,dark};})()"""
SAMP="""(()=>{const c=document.querySelector('canvas'),x=c.getContext('2d'),D=x.getImageData(0,0,c.width,c.height).data,W=c.width;let sewn=0,n=0;
for(let k=0;k+1<__segs.length;k+=2){n++;const[[a,b],[e,f]]=__segs[k],cx=Math.round((a+e)/2),cy=Math.round((b+f)/2),p=(cy*W+cx)*4;if(Math.abs(D[p]-236)+Math.abs(D[p+1]-229)+Math.abs(D[p+2]-212)>60)sewn++;}
return{claimed:window.sampler.stitches,cells:n,sewn};})()"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for s in (73,5):
        pg=page(b,'linocut-radio.html',s);r=pg.evaluate(LINO);print('    linocut',s,r);pg.close()
        chk(f'linocut seed {s}: red plate offset read from the printed pixels = the claimed {r["claimed"]}',r['read']==r['claimed'])
        chk(f'KNOWN-BAD linocut seed {s}: a misreported offset (+3 px) scores well below the true one',r['atWrong']<.7*r['peak'])
    pg=page(b,'stipple-canoe.html',28);r=pg.evaluate(STIP);print('    stipple',r);pg.close()
    chk('stipple: every claimed dot was drawn, and ink sits at its centre (≥ 99.5%)',r['claimed']==r['drawn'] and r['dark']>=.995*r['drawn'])
    pg=page(b,'stipple-canoe.html',28,skip=20);r=pg.evaluate(STIP);print('    stipple known-bad',r);pg.close()
    chk('KNOWN-BAD stipple: skip painting every 20th dot; the page still claims them all, the pixels catch it',r['claimed']==r['drawn'] and r['dark']<.98*r['drawn'])
    pg=page(b,'sampler-icehouse.html',7);r=pg.evaluate(SAMP);print('    sampler',r);pg.close()
    chk('sampler: every claimed stitch is sewn, thread at its centre (100%)',r['claimed']==r['cells'] and r['sewn']==r['cells'])
    pg=page(b,'sampler-icehouse.html',7,skip=25);r=pg.evaluate(SAMP);print('    sampler known-bad',r);pg.close()
    chk('KNOWN-BAD sampler: leave every 25th stitch unsewn; the page still claims it, the pixels catch all 108',r['claimed']==r['cells'] and r['cells']-r['sewn']==108)
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
