# H1 fix · marbling: each drop of paint keeps its area, read from the finished paper.
# The bobber is three last drops (red, white, a dark stem) laid on the same centre, so each earlier drop is pushed into a ring.
# A ring made by an area-preserving drop still holds exactly pi*r^2 of paint. The test records the radii as the page drops them
# (drop is a page global), then measures the red and white rings' inner and outer edges along 180 rays (half-coverage crossing, sub-pixel), median area.
# (Counting pixels lost the half-covered edge pixels, ~6% short: second version, retired.)
# Paint is judged in pixels of edge error, not percent of area: a 0.2 px slip is 2-3% of a small ring's area.
# (Why not the comb: a shear carries paint across the picture's frame, so a framed window can't conserve it. First version, retired.)
import sys,math
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
RUN="""(bad)=>{if(!window.__drop)window.__drop=drop;window.__radii={};window.__ctr=null;
drop=function(c,r,col){if(col==='#c42f2a'||col==='#f6f1e6'){__radii[col]=r;__ctr=c;}
  if(bad&&col==='#f6f1e6'){shapes.forEach(s=>{s.pts=s.pts.map(p=>{const dx=p[0]-c[0],dy=p[1]-c[1],dd=Math.hypot(dx,dy)||1e-9,k=(dd+r)/dd;return[c[0]+dx*k,c[1]+dy*k];});});
    const n=Math.max(24,Math.round(2*Math.PI*r/6)),pts=[];for(let i=0;i<n;i++){const t=i/n*2*Math.PI;pts.push([c[0]+r*Math.cos(t),c[1]+r*Math.sin(t)]);}shapes.push({pts,col});return;}
  return __drop(c,r,col);};
draw();const cv=document.getElementById('c'),W=cv.width,D=cv.getContext('2d').getImageData(0,0,W,cv.height).data;
const smp=(x,y)=>{const x0=Math.floor(x),y0=Math.floor(y),fx=x-x0,fy=y-y0,g=(a,b,ch)=>D[(b*W+a)*4+ch];return[0,1,2].map(ch=>g(x0,y0,ch)*(1-fx)*(1-fy)+g(x0+1,y0,ch)*fx*(1-fy)+g(x0,y0+1,ch)*(1-fx)*fy+g(x0+1,y0+1,ch)*fx*fy);};
const dist=(a,b)=>Math.abs(a[0]-b[0])+Math.abs(a[1]-b[1])+Math.abs(a[2]-b[2]);
function ring(ref){const out=[],[cx,cy]=__ctr;
  for(let a=0;a<360;a+=2){const t=a*Math.PI/180,col=[];for(let k=0;k<=400;k++){const r=k*.25;col.push(smp(cx+Math.cos(t)*r,cy+Math.sin(t)*r));}
    const core=col.map(c=>dist(c,ref)<25);let i0=core.indexOf(true);if(i0<0)continue;let i1=i0;while(i1+1<core.length&&core[i1+1])i1++;
    const edge=(from,to,step)=>{const nb=col[Math.max(0,Math.min(400,to))],half=dist(ref,nb)/2;for(let k=from;k!==to;k+=step){const d0=dist(col[k],ref),d1=dist(col[k+step],ref);if(d0<=half&&d1>half)return(k+step*(half-d0)/(d1-d0))*.25;}return null;};
    const rin=i0<=2?0:edge(i0,i0-12,-1),rout=edge(i1,i1+12,1);if(rin===null||rout===null)continue;out.push(Math.PI*(rout*rout-rin*rin));}
  out.sort((a,b)=>a-b);return{area:out[Math.floor(out.length/2)],rays:out.length};}
const R1=ring([196,47,42]),R2=ring([246,241,230]);
const shoe=col=>{const sh=shapes.filter(x=>x.col===col).pop();let a=0;const p=sh.pts;for(let i=0;i<p.length;i++){const q=p[(i+1)%p.length];a+=p[i][0]*q[1]-q[0]*p[i][1];}return Math.abs(a)/2;};
const Pr=shoe('#c42f2a'),Pw=shoe('#f6f1e6'),Pd=shoe('#1c1a1a');return{radii:__radii,red:R1,white:R2,polyRing:{red:Pr-Pw,white:Pw-Pd}};}"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1400,'height':1000});errs=[];kb=[];mods=[]
    for s in [623]+list(range(1,12)):
        pg.goto(f'file://{d}/marbling-bobber.html?seed={s}');pg.wait_for_function('window.ebru',timeout=60000)
        r=pg.evaluate(RUN,False)
        rw=math.sqrt(r['polyRing']['white']/math.pi+25);rr_=math.sqrt(r['polyRing']['red']/math.pi+rw*rw)
        e=[abs(r['red']['area']-r['polyRing']['red'])/(2*math.pi*(rr_+rw)),abs(r['white']['area']-r['polyRing']['white'])/(2*math.pi*(rw+5))]   # area gap spread over both edges = edge error in px
        m=[abs(r['polyRing']['red']/(math.pi*r['radii']['#c42f2a']**2)-1),abs(r['polyRing']['white']/(math.pi*r['radii']['#f6f1e6']**2)-1)];errs.append(max(e));mods.append(max(m))
        q=pg.evaluate(RUN,True);kb.append(abs(q['red']['area']/(math.pi*q['radii']['#c42f2a']**2)-1))
        print(f"    seed {s}: red ring {r['red']['area']:.0f} vs pi r^2 {math.pi*r['radii']['#c42f2a']**2:.0f} ({r['red']['rays']} rays) · white {r['white']['area']:.0f} vs {math.pi*r['radii']['#f6f1e6']**2:.0f} · paint vs drawn edge error {max(e):.2f} px · drawn vs pi r^2 {max(m)*100:.2f}% · known-bad red {kb[-1]*100:.1f}%")
    chk(f'PAINT: the red and white rings measured on the canvas sit where the page drew them (worst edge error {max(errs):.2f} px, bar 0.3 px)',max(errs)<.3)
    chk(f'AREA: those drawn rings hold pi r^2 of their drops, less only the polygon corners (worst {max(mods)*100:.2f}%, bar 2%)',max(mods)<.02)
    chk(f'KNOWN-BAD: a drop that pushes paint out WITHOUT keeping area makes the red ring grow (least {min(kb)*100:.0f}%)',min(kb)>.15)
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
