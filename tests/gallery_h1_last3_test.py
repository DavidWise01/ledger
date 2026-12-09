# H1 fix · the last three maths-only pictures, read from the paint.
#  knotwork: at every crossing, along the OVER strand's centreline the paint stays the strand's colour; along the UNDER strand's
#            centreline it hits the over strand's dark borders. (knot and ribbon are page globals: the test re-runs draw with a recorder.)
#  stained glass: every pixel on a boundary between two cartoon shapes must be lead in the finished window (cartoon ids captured as painted).
#  chalkboard (first reader took the cab's wall, 14 px right of the bed, as the bed's end; now the leftmost strong edge): the truck bed's painted edges, measured at the drawing's 26 px per foot, must match the length and height written on the board.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
READ="""(sabotage)=>{if(!window.__knot)window.__knot=knot;let cap=null;knot=function(c,wO,wI,cO,cI){const X=__knot(c,wO,wI,cO,cI);cap={c,wO,wI,cO,cI,X};
  if(sabotage){const byK={};X.passes.forEach(p=>(byK[p.k]=byK[p.k]||[]).push(p));const pp=byK[sabotage-1];const under=pp.find(p=>!p.over);const span=Math.ceil((wO*1.3)/Math.max(1e-6,Math.hypot(c[1][0]-c[0][0],c[1][1]-c[0][1])));ribbon(c,under.idx-span,under.idx+span+1,wO,wI,cO,cI,false);}
  return X;};draw();knot=__knot;
const cv=document.getElementById('c'),W=cv.width,D=cv.getContext('2d').getImageData(0,0,W,cv.height).data,{c,X,cO}=cap,n=c.length;
const ink=[1,3,5].map(i=>parseInt(cO.slice(i,i+2),16));const dark=(px,py)=>{px=Math.round(px);py=Math.round(py);const p=(py*W+px)*4;return Math.abs(D[p]-ink[0])+Math.abs(D[p+1]-ink[1])+Math.abs(D[p+2]-ink[2])<70;};
const byK={};X.passes.forEach(p=>(byK[p.k]=byK[p.k]||[]).push(p));const out=[];
for(const k in byK){const pp=byK[k];if(pp.length!==2)continue;const ov=pp.find(p=>p.over),un=pp.find(p=>!p.over);if(!ov||!un)continue;
  const i=Math.floor(ov.at),t=ov.at-i,a=c[i%n],b=c[(i+1)%n],P=[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t];
  const dir=s=>{const j=Math.floor(s.at),A=c[j%n],B=c[(j+1)%n],L=Math.hypot(B[0]-A[0],B[1]-A[1])||1;return[(B[0]-A[0])/L,(B[1]-A[1])/L];};
  const cnt=v=>{let m=0;for(let s=-13;s<=13;s++)if(dark(P[0]+v[0]*s,P[1]+v[1]*s))m++;return m;};
  out.push({k:+k,over:cnt(dir(ov)),under:cnt(dir(un))});}
const ok=out.filter(o=>o.over<=1&&o.under>=2).length;return{n:out.length,ok,first:out.find(o=>o.k===sabotage-1)||null};}"""
SPY="""(()=>{const P=CanvasRenderingContext2D.prototype,gi=P.getImageData;window.__cart=null;P.getImageData=function(...a){const r=gi.apply(this,a);if(!window.__cart&&this.canvas!==document.getElementById('c')&&a[2]===this.canvas.width)window.__cart=r.data;return r;};})();"""
GLASS="""(shift)=>{const cv=document.getElementById('c'),W=cv.width,H=cv.height,F=cv.getContext('2d').getImageData(0,0,W,H).data,C=__cart;
const valid=new Set();for(let k=1;k<=glass.regions;k++)valid.add(((k*53)&255)*256+((k*97+31)&255));
const key=i=>C[i*4]*256+C[i*4+1];let n=0,lead=0;
for(let py=20;py<H-21;py+=2)for(let px=20;px<W-21;px+=2){const i=py*W+px,a=key(i),b=key(i+1),c=key(i+W);if(!valid.has(a))continue;
  if((valid.has(b)&&b!==a)||(valid.has(c)&&c!==a)){n++;const q=((py+shift)*W+px+shift)*4;if(F[q]+F[q+1]+F[q+2]<150&&F[q+2]>=F[q]-4)lead++;}}
return{n,lead,frac:lead/n};}"""
CHALK="""(claimL)=>{const cv=document.getElementById('c'),W=cv.width,H=cv.height,D=cv.getContext('2d').getImageData(0,0,W,H).data,B=window.board;
const wh=(px,py)=>{const p=(py*W+px)*4;return D[p]>185&&D[p+1]>180&&D[p+2]>165&&Math.abs(D[p]-D[p+2])<45;};
// the truck bed's top and bottom edges: rows where chalk-white runs from x=200 for the bed's length; find them by row density in x 205..(200+L*26-5)
const len=(claimL||B.L)*26,rows=[];for(let py=200;py<H-40;py++){let c=0;for(let px=205;px<200+len-5;px++)if(wh(px,py))c++;rows.push([py,c/(len-10)]);}
const strong=rows.filter(r=>r[1]>.35).map(r=>r[0]);if(!strong.length)return{ok:false};
const groups=[];strong.forEach(y=>{if(!groups.length||y-groups[groups.length-1].at(-1)>4)groups.push([y]);else groups[groups.length-1].push(y);});
const mids=groups.map(g=>g.reduce((a,b)=>a+b,0)/g.length);
// right edge: the column near 200+len with the most white in the bed's height band
const top=mids[0],bot=mids[1];/* the bed's bottom is the next white edge below its top; the one after that is the ground line */const colc=[];let best=0;for(let px=200+len-60;px<200+len+60;px++){let c=0;for(let py=Math.round(top)+6;py<bot-6;py++)if(wh(px,py))c++;colc.push([px,c]);best=Math.max(best,c);}const firstStrong=colc.find(q=>q[1]>=.6*best);let bx=firstStrong[0];const run=colc.filter(q=>q[0]>=bx&&q[0]<bx+8&&q[1]>=.6*best);bx=run.reduce((a,q)=>a+q[0],0)/run.length;  /* the LEFTMOST strong edge: the cab's front wall stands 14 px further right */
return{L:B.L,Hh:B.Hh,heightFt:(bot-top)/26,lengthFt:(bx-200)/26,edges:mids.length};}"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1400,'height':1000});pg.add_init_script(SPY)
    tot=ok=0;kb=[]
    for s in [42,1,2,3,4,5]:
        pg.goto(f'file://{d}/knotwork-mailbox.html?seed={s}');pg.wait_for_function('window.knotwork',timeout=60000)
        r=pg.evaluate(READ,0);tot+=r['n'];ok+=r['ok'];q=pg.evaluate(READ,1);kb.append(q['first'] and not(q['first']['over']<=1 and q['first']['under']>=2))
    print(f'    knotwork: {ok}/{tot} crossings read correctly from the paint over 6 seeds')
    chk('knotwork: every crossing\'s over/under read from the paint matches the weave',ok==tot and tot>300)
    chk('KNOWN-BAD knotwork: one crossing repainted with the under strand on top is caught on all 6 seeds',all(kb))
    fr=[];sh=[]
    for s in [1926,1,2,3,4,5]:
        pg.goto(f'file://{d}/stained-glass-water-tower.html?seed={s}');pg.wait_for_function('window.glass',timeout=60000)
        fr.append(pg.evaluate(GLASS,0)['frac']);sh.append(pg.evaluate(GLASS,25)['frac'])
    print(f'    glass: lead on shape boundaries {min(fr):.3f} (worst of 6) · shifted map {max(sh):.3f} (best of 6)')
    chk('stained glass: every sampled boundary between two shapes is lead in the finished window (6 seeds)',min(fr)>=.99)
    chk('KNOWN-BAD glass: the same boundaries moved 25 px land on lead far less often (< 60%)',max(sh)<.6)
    ch=[];bad=[]
    for s in [20261209,1,2,3,4,5,6,7]:
        pg.goto(f'file://{d}/chalkboard-grain-truck.html?seed={s}');pg.wait_for_function('window.board',timeout=60000)
        r=pg.evaluate(CHALK,0);ch.append(max(abs(r['lengthFt']-r['L']),abs(r['heightFt']-r['Hh'])))
        k2=pg.evaluate(CHALK,r['L']+2);bad.append(abs(k2['lengthFt']-(r['L']+2)))
    print(f'    chalkboard: worst painted-vs-written gap {max(ch):.2f} ft · claim L+2: smallest gap {min(bad):.2f} ft')
    chk('chalkboard: the bed\'s painted length and height match the numbers on the board (within 0.25 ft, 8 seeds)',max(ch)<.25)
    chk('KNOWN-BAD chalkboard: a board that wrote the length 2 ft too long is caught (gap > 1.5 ft)',min(bad)>1.5)
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
