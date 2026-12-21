# neon sign: exactly one letter is out on every seed, and the PIXELS agree (H1): sample each letter's first tube stroke.
import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'neon.png'); P='neon-arcade-sign.html'
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
SPY="(()=>{const P=CanvasRenderingContext2D.prototype,st=P.stroke;let n=0;P.stroke=function(...a){ if(window.__skipLetter!==undefined&&this.globalCompositeOperation==='lighter'&&this.lineWidth===8){ n++; } return st.apply(this,a); };})();"
# brightness at each letter's first stroke midpoint, max over a 5x5 patch
LIT="(()=>{const g=document.getElementById('c').getContext('2d');return neon.centres.map(([x,y])=>{const d=g.getImageData(Math.round(x)-2,Math.round(y)-2,5,5).data;let m=0;for(let i=0;i<d.length;i+=4)m=Math.max(m,(d[i]+d[i+1]+d[i+2])/3);return m;});})()"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    ok=0; px=0
    for s in range(1,21):
        pg.goto(f'file://{d}/{P}?seed={s}'); pg.wait_for_function('window.neon',timeout=90000); n=pg.evaluate('neon'); v=pg.evaluate(LIT)
        bright=[i for i,x in enumerate(v) if x>200]; dark=[i for i,x in enumerate(v) if x<120]
        ok+= n['lit']==5; px+= (len(bright)==5 and dark==[n['dead']])
    chk(f'20 seeds: the page reports exactly one letter out ({ok}/20)', ok==20)
    chk(f'20 seeds: the pixels show 5 bright letters and the reported one dark ({px}/20)', px==20)
    # KNOWN-BAD (pixels): paint over one lit letter after drawing, the page still claims 5 lit
    pg.goto(f'file://{d}/{P}?seed=1979'); pg.wait_for_function('window.neon',timeout=90000)
    pg.evaluate("(()=>{const g=document.getElementById('c').getContext('2d'); const i=(neon.dead+1)%6; const [x,y]=neon.centres[i]; g.fillStyle='#120c14'; g.fillRect(x-14,y-14,28,28);})()")
    v=pg.evaluate(LIT); n=pg.evaluate('neon'); chk('KNOWN-BAD: a lit letter blacked out in the pixels while the page still says 5 lit is caught', not(len([x for x in v if x>200])==5) and n['lit']==5)
    pg.goto(f'file://{d}/{P}?seed=1979'); pg.wait_for_function('window.neon',timeout=90000); a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(f'file://{d}/{P}?seed=1979'); pg.wait_for_function('window.neon',timeout=90000)
    chk('same seed -> identical night', pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    pg.click('#again'); pg.wait_for_function('window.neon.seed!==1979',timeout=90000)
    chk('KNOWN-BAD: a new seed -> a different night', pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present', len(pg.inner_text('.eli5'))>500)
    pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(150); chk('phone width: no overflow', pg.evaluate("document.documentElement.scrollWidth<=392"))
    chk('no page errors', not errs); [print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
