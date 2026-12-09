import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'ur.png')
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1200,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/sumi-e-moon-over-ur.html?seed=2300');pg.wait_for_function('window.ur',timeout=60000)
    u=pg.evaluate('window.ur');print('   ',u)
    chk('the seal\'s wedges read back as the day',u['readBack']==u['dn'])
    chk('the painted moon matches the base-60 month\'s phase (within 2%)',abs(u['lit']-u['theory'])<.02)
    ok=[];
    for s in range(1,16):
        pg.goto(f'file://{d}/sumi-e-moon-over-ur.html?seed={s}');pg.wait_for_function('window.ur',timeout=60000);v=pg.evaluate('window.ur');ok.append(v['readBack']==v['dn'] and abs(v['lit']-v['theory'])<.02)
    chk(f'15 more nights: seal and phase right on all ({sum(ok)}/15)',all(ok))
    pg.goto(f'file://{d}/sumi-e-moon-over-ur.html?seed=2300');pg.wait_for_function('window.ur',timeout=60000)
    a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(f'file://{d}/sumi-e-moon-over-ur.html?seed=2300');pg.wait_for_function('window.ur',timeout=60000)
    chk('same seed -> identical night',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    er=pg.evaluate('eraseOneWedge()')
    chk(f"KNOWN-BAD: paint over one wedge and the pixel reading drops by one ({u['dn']} -> {er})",er==u['dn']-1 or er==u['dn']-10)
    pg.click('#again');pg.wait_for_function('window.ur.seed!==2300',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different night',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
