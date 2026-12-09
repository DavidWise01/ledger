# H1 fix · riso, from the FINAL print (not the ink layer): un-mix the three inks per pixel, smooth the grain over 5x5,
# then read each car's outline and check it hangs straight below its pin. Grain costs some precision, so the bar is 2 px, not 1.5.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
INKSETS=[[[255,72,176],[0,120,191],[255,232,0]],[[255,108,47],[0,169,92],[118,91,167]],[[241,80,96],[61,85,136],[255,183,0]]]
READ="""((args)=>{const[INKSETS,shift]=args;const c=document.getElementById('c'),x=c.getContext('2d'),W=c.width,H=c.height,D=x.getImageData(0,0,W,H).data,paper=[246,240,227],R=window.riso;
// un-mix the print: log(pixel/paper) = sum_k m_k log(ink_k/255); solve the 3x3 system per pixel, for each candidate ink set, keep the set that un-mixes cleanest
function solver(I){const M=[0,1,2].map(ch=>[0,1,2].map(k=>Math.log(Math.max(1,I[k][ch])/255)));const det=m=>m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]);
  const d0=det(M);return v=>[0,1,2].map(k=>{const m=M.map((row,i)=>row.map((e,j)=>j===k?v[i]:e));return det(m)/d0;});}
let best=null;for(const I of INKSETS){const S=solver(I);let err=0;for(let i=0;i<4000;i++){const p=((i*7919)%(W*H))*4;const v=[0,1,2].map(ch=>Math.log(Math.max(1,D[p+ch])/paper[ch]));const m=S(v);err+=m.reduce((a,u)=>a+Math.min(Math.abs(u),Math.abs(u-1)),0);}if(!best||err<best.err)best={I,S,err};}
const S=best.S;const mask=[new Uint8Array(W*H),new Uint8Array(W*H),new Uint8Array(W*H)];
for(let i=0;i<W*H;i++){const p=i*4;const v=[0,1,2].map(ch=>Math.log(Math.max(1,D[p+ch])/paper[ch]));const m=S(v);for(let k=0;k<3;k++)mask[k][i]=m[k]>.5?1:0;}
// grain-tolerant: density over a 5x5 box
function dens(k){const m=mask[k],o=new Float32Array(W*H);for(let y=2;y<H-2;y++)for(let x0=2;x0<W-2;x0++){let s=0;for(let dy=-2;dy<=2;dy++)for(let dx=-2;dx<=2;dx++)s+=m[(y+dy)*W+x0+dx];o[y*W+x0]=s/25;}return o;}
const DA=dens(0),DC=dens(2),out=[];
R.gond.forEach((g,i)=>{const k=i%2?0:2,Dk=k?DC:DA,[ox,oy]=R.offsets[k],sh=(shift&&i===0)?shift:0;const px=Math.round(g.px+ox),py=Math.round(g.py+oy);
  const ink=(xx,yy)=>{xx-=sh;return Dk[yy*W+xx]>.72;};const mids=[];
  for(let y=py+22;y<=py+48;y++){if(!ink(px+sh,y))continue;let l=px+sh,r=px+sh;while(ink(l-1,y))l--;while(ink(r+1,y))r++;const want=52-12*(y-(py+20))/32;if(Math.abs((r-l+1)-want)<=3.5)mids.push((l+r)/2);}
  out.push({rows:mids.length,dx:mids.length?mids.reduce((a,b)=>a+b,0)/mids.length-(g.px+ox):NaN});});
return out;})"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1400,'height':1000});tot=rd=0;worst=0
    for s in [1908]+list(range(1,11)):
        pg.goto(f'file://{d}/riso-ferris-wheel.html?seed={s}');pg.wait_for_function('window.riso',timeout=60000)
        r=pg.evaluate(READ,[INKSETS,0]);ok=[q for q in r if q['rows']>=18];tot+=len(r);rd+=len(ok);worst=max([worst]+[abs(q['dx']) for q in ok])
    print(f'    {rd}/{tot} cars readable in the final print over 11 seeds · worst offset {worst:.2f} px')
    chk('every readable car in the final print hangs within 2 px of straight below its pin',worst<2)
    chk('at least 90% of cars readable through the grain',rd>=.9*tot)
    pg.goto(f'file://{d}/riso-ferris-wheel.html?seed=1908');pg.wait_for_function('window.riso',timeout=60000)
    k=pg.evaluate(READ,[INKSETS,6])[0];print('    known-bad',k)
    chk('KNOWN-BAD: a car printed 6 px sideways reads as swung (> 4 px)',k['rows']>=18 and k['dx']>4)
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
