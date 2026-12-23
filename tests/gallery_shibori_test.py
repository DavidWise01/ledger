# Picture 121 (shibori): the two outermost resist rings read 201 and 209 px (the pushes 0.201 and 0.209, x1000), both
# inside the sealed band 150-250, on fresh dyeings; KNOWN-BAD: a cloth dyed with its rings 40 px too wide is caught.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; pg=b.new_page(viewport={'width':1300,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/shibori-the-tie-moved.html'); pg.wait_for_function('window.shiboriRead',timeout=120000)
    for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 5):
        if k: pg.click('#re')
        o=pg.evaluate('window.shiboriRead'); chk(f"dyeing {k+1}: radii {o['radii']}",'LIT' in o['verdict'])
    pg.evaluate("{shiboriCloths[1].r=249;document.getElementById('re').click();shiboriCloths[1].r=209;readShibori()}")
    chk('KNOWN-BAD: the second cloth dyed 40 px too wide is caught (DEAD)','DEAD' in pg.evaluate('window.shiboriRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
