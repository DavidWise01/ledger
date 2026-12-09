# H1 fix · riso: read each car's printed outline (in its ink layer) and check it hangs straight below its pin.
# Cars whose outline is overlapped by other shapes in the same ink can't be read cleanly; they're counted as unreadable, not passed.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
SPY="""(()=>{const P=CanvasRenderingContext2D.prototype,gi=P.getImageData;window.__drums=[];P.getImageData=function(...a){const r=gi.apply(this,a);if(a[2]===this.canvas.width&&a[3]===this.canvas.height&&this.canvas!==document.getElementById('c'))__drums.push({w:a[2],h:a[3],d:r.data});return r;};})();"""
READ="""((shift)=>{const g=window.riso.gond,D=__drums;const out=[];
g.forEach((c,i)=>{const L=D[i%2?0:2],W=L.w,d=L.d,px=Math.round(c.px),py=Math.round(c.py),sh=(shift&&i===0)?shift:0;
  const ink=(x,y)=>{x-=sh;return d[(y*W+x)*4]>247;};let mids=[];
  for(let y=py+22;y<=py+48;y++){if(!ink(px+sh,y))continue;let l=px+sh,r=px+sh;while(ink(l-1,y))l--;while(ink(r+1,y))r++;const want=52-12*(y-(py+20))/32;if(Math.abs((r-l+1)-want)<=2.5)mids.push((l+r)/2);}
  const m=mids.length?mids.reduce((a,b)=>a+b,0)/mids.length:NaN;out.push({i,rows:mids.length,dx:m-c.px});});return out;})"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1400,'height':1000});pg.add_init_script(SPY)
    tot=rdb=0;worst=0
    for s in [1908]+list(range(1,21)):
        pg.goto(f'file://{d}/riso-ferris-wheel.html?seed={s}');pg.wait_for_function('window.riso',timeout=60000)
        r=pg.evaluate(READ+'(0)');rd=[q for q in r if q['rows']>=20];tot+=len(r);rdb+=len(rd);worst=max([worst]+[abs(q['dx']) for q in rd])
    print(f'    {rdb}/{tot} cars readable over 21 seeds · worst sideways offset {worst:.2f} px')
    chk('every readable car hangs within 1.5 px of straight below its pin (read from the printed layer)',worst<1.5)
    chk('at least 90% of cars readable (the rest overlap other shapes in their ink)',rdb>=.9*tot)
    pg.goto(f'file://{d}/riso-ferris-wheel.html?seed=1908');pg.wait_for_function('window.riso',timeout=60000)
    k=pg.evaluate(READ+'(6)')[0];print('    known-bad',k)
    chk('KNOWN-BAD: a car painted 6 px sideways is read as swung (> 4 px)',k['rows']>=20 and k['dx']>4)
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
