# mezzotint: exactly one window lit on every seed, and the PIXELS agree (H1): mean brightness inside each window.
import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'mezzo.png'); P='mezzotint-lit-window.html'
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
MEAN="(()=>{const g=document.getElementById('c').getContext('2d');return mezzo.wins.map(([x,y])=>{const p=g.getImageData(x-16,y-20,32,40).data;let s=0;for(let i=0;i<p.length;i+=4)s+=(p[i]+p[i+1]+p[i+2])/3;return s/(p.length/4);});})()"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    ok=0
    for s in range(1,21):
        pg.goto(f'file://{d}/{P}?seed={s}'); pg.wait_for_function('window.mezzo',timeout=90000); v=pg.evaluate(MEAN); lit=pg.evaluate('mezzo.lit')
        ok+= [i for i,x in enumerate(v) if x>150]==[lit] and all(x<90 for i,x in enumerate(v) if i!=lit)
    chk(f'20 seeds: the pixels show exactly one bright window, the one the page reports ({ok}/20)', ok==20)
    pg.goto(f'file://{d}/{P}?seed=3'); pg.wait_for_function('window.mezzo',timeout=90000)
    pg.evaluate("(()=>{const g=document.getElementById('c').getContext('2d'); const [x,y]=mezzo.wins[mezzo.lit]; g.fillStyle='#1c1712'; g.fillRect(x-26,y-32,52,64);})()")
    v=pg.evaluate(MEAN); chk('KNOWN-BAD: the lit window inked over while the page still reports it lit is caught', not any(x>150 for x in v))
    pg.goto(f'file://{d}/{P}?seed=3'); pg.wait_for_function('window.mezzo',timeout=90000); a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(f'file://{d}/{P}?seed=3'); pg.wait_for_function('window.mezzo',timeout=90000)
    chk('same seed -> identical print', pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    pg.click('#again'); pg.wait_for_function('window.mezzo.seed!==3',timeout=90000)
    chk('KNOWN-BAD: a new seed -> a different print', pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present', len(pg.inner_text('.eli5'))>500)
    pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(150); chk('phone width: no overflow', pg.evaluate("document.documentElement.scrollWidth<=392"))
    chk('no page errors', not errs); [print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
