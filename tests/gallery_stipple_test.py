import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/stipple-canoe.html?seed=28');pg.wait_for_function('window.stipple',timeout=60000)
    s=pg.evaluate('window.stipple');a1=pg.evaluate("document.getElementById('c').toDataURL()")
    chk(f"dot count in range ({s['dots']:,})",40000<s['dots']<110000)
    pg.goto(f'file://{d}/stipple-canoe.html?seed=28');pg.wait_for_function('window.stipple',timeout=60000)
    chk('same seed -> identical dots',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path='/tmp/stip.png')
    pg.click('#again');pg.wait_for_timeout(500);chk('KNOWN-BAD: a new seed -> different dots',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>400)
    chk('no page errors',not errs);[print('   ',e) for e in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
