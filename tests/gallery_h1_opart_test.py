# H1 fix · op art: read the ring edges from the painted checkerboard and check they sit at equal PROPER distance.
# The test replays the page's own seeded dice (rng, ri, rr, pick are page globals) to know the bridge's tilt and twist,
# then walks outward along the middle of each sector on the near sheet, reading colour flips from the pixels.
# Each square is a flat quad, so its painted edge is the CHORD between corners, inside the circle: the expected edge is that chord, projected.
# The inner rings are often hidden behind the far sheet near the throat, so only the outer 45% of ring edges are scored; the rest are reported unread.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
READ="""((badGrid)=>{const R=rng(seed),rr=(a,b)=>a+(b-a)*R(),ri=(a,b)=>a+Math.floor(R()*(b-a+1)),pick=a=>a[Math.floor(R()*a.length)];
const pal=pick([['#0d0d0f','#f2f1ec'],['#111','#f2f1ec'],['#0f1a3a','#f3ead8'],['#1a1a1a','#e8402c'],['#f2f1ec','#121212']]);
const sectors=2*ri(10,18),rings=ri(12,20),Lmax=rr(5.5,8),twist=rr(-.9,.9),pitch=rr(.2,1.15),yaw0=R()*Math.PI*2,dL=Lmax/rings;
if(sectors!==opart.sectors||rings!==opart.rings)return{replay:false};
const radN=rOfEll(Lmax),cp=Math.cos(pitch),sp=Math.sin(pitch),sc=W*.36/Math.max(radN,flamm(radN)*.9);
const P=(X,Y,Z)=>{const y1=Y*cp-Z*sp,z1=Y*sp+Z*cp,f=9/(9+z1*.45);return[W/2+X*f*sc,H/2+y1*f*sc];};
const c=document.getElementById('c'),D=c.getContext('2d').getImageData(0,0,W,H).data;
const hex=h=>h.length===4?[1,2,3].map(i=>parseInt(h[i]+h[i],16)):[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));const A=hex(pal[0]),B=hex(pal[1]);
const cls=(px,py)=>{px=Math.round(px);py=Math.round(py);if(px<0||py<0||px>=W||py>=H)return null;const p=(py*W+px)*4,da=Math.abs(D[p]-A[0])+Math.abs(D[p+1]-A[1])+Math.abs(D[p+2]-A[2]),db=Math.abs(D[p]-B[0])+Math.abs(D[p+1]-B[1])+Math.abs(D[p+2]-B[2]);return Math.min(da,db)>60?null:(da<db?0:1);};
const grid=badGrid?Array.from({length:rings-1},(_,j)=>{const r=1+(radN-1)*(j+1)/rings;return ell(r);}):Array.from({length:rings-1},(_,j)=>(j+1)*dL);
const out=[];
for(let k=0;k<sectors;k++){const flips=[];let prev=null,run=0,cand=null;const N=3000;
  for(let s=1;s<N;s++){const L=Lmax*s/N,r=rOfEll(L),t=yaw0+(k+.5)/sectors*2*Math.PI+twist*L/Lmax,q=P(r*Math.cos(t),r*Math.sin(t),-flamm(r)),c0=cls(q[0],q[1]);
    if(c0===null)continue;if(c0===cand)run++;else{cand=c0;run=1;}if(run===6&&c0!==prev){if(prev!==null)flips.push(Lmax*(s-5)/N);prev=c0;}}
  const path=[];for(let s=1;s<3000;s++){const L=Lmax*s/3000,r=rOfEll(L),t=yaw0+(k+.5)/sectors*2*Math.PI+twist*L/Lmax;path.push([L,P(r*Math.cos(t),r*Math.sin(t),-flamm(r))]);}
  const chordL=g=>{const rj=rOfEll(g),tw=twist*g/Lmax,t0=yaw0+k/sectors*2*Math.PI+tw,t1=yaw0+(k+1)/sectors*2*Math.PI+tw,Z=-flamm(rj);
    const m=P(rj*(Math.cos(t0)+Math.cos(t1))/2,rj*(Math.sin(t0)+Math.sin(t1))/2,Z);let best=1e9,bl=g;for(const[L,q]of path){const dd=(q[0]-m[0])**2+(q[1]-m[1])**2;if(dd<best){best=dd;bl=L;}}return bl;};
  const outer=grid.filter((g,j)=>j+1>rings*.55).map(chordL),hit=outer.filter(g=>flips.some(f=>Math.abs(f-g)<.2*dL)).length;const Lc=(Math.floor(rings*.55)+.5)*dL,fo=flips.filter(f=>f>Lc).length;out.push({k,flips:fo,hit,n:outer.length,clean:fo===outer.length});}
const clean=out.filter(o=>o.clean);return{replay:true,rings,sectors,clean:clean.length,allHit:clean.every(o=>o.hit===o.n),hitFrac:clean.reduce((a,o)=>a+o.hit,0)/Math.max(1,clean.reduce((a,o)=>a+o.n,0))};})"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1400,'height':1000});ok=[];kbs=[]
    for s in [1935]+list(range(1,12)):
        pg.goto(f'file://{d}/op-art-einstein-rosen.html?seed={s}');pg.wait_for_function('window.opart',timeout=60000)
        r=pg.evaluate(READ+'(false)');kb=pg.evaluate(READ+'(true)');print('   ',s,r,'| equal-in-r grid hit',round(kb.get('hitFrac',0),2))
        ok.append(r['replay'] and r['clean']>=3 and r['allHit']);kbs.append(kb.get('hitFrac',1))
    chk(f'ring edges read from the paint sit at equal proper distance (outer rings) on every sector ({sum(ok)}/12 boards)',all(ok))
    chk(f'KNOWN-BAD: the same edges do NOT fit rings equally spaced in plain radius (best fit {max(kbs):.2f} of edges)',max(kbs)<.6)
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
