# batik: three pale ropes on every seed, and the PIXELS agree (H1): sample along each rope; known-bad dyes over one rope.
import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'batik.png'); P='batik-ring-ropes.html'
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
PALE="(()=>{const g=document.getElementById('c').getContext('2d');return batik.ropeMid.map(([x,y])=>{let pale=0;for(let k=-120;k<=120;k+=24){const p=g.getImageData(x+k,y-6,1,12).data;let m=0;for(let i=0;i<p.length;i+=4)m=Math.max(m,(p[i]+p[i+1]+p[i+2])/3);if(m>170)pale++;}return pale;});})()"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    ok=0
    for s in range(1,21):
        pg.goto(f'file://{d}/{P}?seed={s}'); pg.wait_for_function('window.batik',timeout=90000); v=pg.evaluate(PALE); ok+= all(x>=9 for x in v) and len(v)==3
    chk(f'20 seeds: all three ropes read pale in the pixels along their length ({ok}/20)', ok==20)
    pg.goto(f'file://{d}/{P}?seed=43'); pg.wait_for_function('window.batik',timeout=90000)
    pg.evaluate("(()=>{const g=document.getElementById('c').getContext('2d'); const [x,y]=batik.ropeMid[1]; g.fillStyle='rgb('+batik.dye+')'; g.fillRect(x-200,y-30,400,60);})()")
    v=pg.evaluate(PALE); chk('KNOWN-BAD: the middle rope dyed over while the page still says 3 ropes is caught', not all(x>=9 for x in v) and pg.evaluate('batik.ropes')==3)
    pg.goto(f'file://{d}/{P}?seed=43'); pg.wait_for_function('window.batik',timeout=90000); a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(f'file://{d}/{P}?seed=43'); pg.wait_for_function('window.batik',timeout=90000)
    chk('same seed -> identical cloth', pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    chk(f"crackle present: {pg.evaluate('batik.veins')} dyed cracks", pg.evaluate('batik.veins')>50)
    pg.locator('canvas').screenshot(path=shot)
    pg.click('#again'); pg.wait_for_function('window.batik.seed!==43',timeout=90000)
    chk('KNOWN-BAD: a new seed -> a different cloth', pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present', len(pg.inner_text('.eli5'))>500)
    pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(150); chk('phone width: no overflow', pg.evaluate("document.documentElement.scrollWidth<=392"))
    chk('no page errors', not errs); [print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
