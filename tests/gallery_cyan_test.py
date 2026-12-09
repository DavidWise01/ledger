import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'cyan.png')
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/cyanotype-fern.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1200,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1843));pg.wait_for_function('window.cyan',timeout=60000);c=pg.evaluate('window.cyan');print('   ',c)
    chk('paper speed fitted from the painted test strip matches the one used (< 5%)',c['err']<.05)
    chk('every step darker, every gain smaller (read from pixels)',c['mono'] and c['slows'])
    ok=[]
    for k in range(1,13):
        pg.goto(U(k));pg.wait_for_function('window.cyan',timeout=60000);ok.append(pg.evaluate('window.cyan.ok'))
    chk(f'12 more prints: strip reads back right on all ({sum(ok)}/12)',all(ok))
    pg.goto(U(1843));pg.wait_for_function('window.cyan',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1843));pg.wait_for_function('window.cyan',timeout=60000)
    chk('same seed -> identical print',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    kb=pg.evaluate('linearStrip()');print('    known-bad',kb)
    chk(f"KNOWN-BAD: a straight-line darkening is caught (tau off {kb['err']*100:.0f}%, residual {kb['res']})",kb['err']>.15 and kb['res']>.1)
    chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.cyan.seed!==1843',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different print',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>600)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
