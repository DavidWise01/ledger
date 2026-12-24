# v0+68: find canvas paths long enough for CI's renderer to draw short (the oscilloscope's 10000-point trace and the
# knotwork's whole-cord ribbon each did, under blur or wide strokes). Loads every gallery page with the 2D context's
# path calls counted (moveTo/lineTo/curves add points; beginPath starts a new path), waits for it to settle, and
# reports each page's longest stroked or filled path. usage: python tools/long_paths.py [gallery_dir] [threshold]
import sys, os, json
from playwright.sync_api import sync_playwright
D=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'gallery'); T=int(sys.argv[2]) if len(sys.argv)>2 else 5000
INIT="""(()=>{const P=CanvasRenderingContext2D.prototype;let n=0;window.__lp={max:0,blurMax:0,count:0};
 const wrap=(m,add)=>{const o=P[m];P[m]=function(...a){n+=add;return o.apply(this,a)}};
 const ob=P.beginPath;P.beginPath=function(...a){n=0;return ob.apply(this,a)};
 ['moveTo','lineTo','quadraticCurveTo','bezierCurveTo','arcTo'].forEach(m=>wrap(m,1));wrap('arc',1);wrap('ellipse',1);
 for(const m of ['stroke','fill']){const o=P[m];P[m]=function(...a){if(!a.length||!(a[0] instanceof Path2D)){__lp.max=Math.max(__lp.max,n);if(this.shadowBlur>0||(this.filter&&this.filter!=='none'))__lp.blurMax=Math.max(__lp.blurMax,n);if(n>=%d)__lp.count++}return o.apply(this,a)}}})();"""%T
out={}
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={'width':1500,'height':1300}); ctx.add_init_script(INIT)
    for f in sorted(x for x in os.listdir(D) if x.endswith('.html') and x!='index.html'):
        pg=ctx.new_page()
        try: pg.goto(f'file://{D}/{f}',timeout=30000); pg.wait_for_timeout(2500); out[f]=pg.evaluate('window.__lp')
        except Exception as e: out[f]={'error':str(e)[:80]}
        pg.close()
    b.close()
long={f:v for f,v in out.items() if v.get('max',0)>=T}
print(f'{len(out)} pages scanned; longest paths of {T}+ points on {len(long)}:')
for f,v in sorted(long.items(),key=lambda kv:-kv[1]['max']): print(f"  {v['max']:>7} points (under blur/filter {v['blurMax']:>6}, {v['count']} such paths)  {f}")
json.dump(out,open('/tmp/long_paths.json','w'))
