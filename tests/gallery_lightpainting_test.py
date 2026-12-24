# Picture 125 (light painting): seven trails read their onset values within 0.002 (16.2 + height/2000) and the even-box
# trails stand 0.08+ above the odd ones, on fresh exposures. KNOWN-BAD: an odd box burning as high as the even ones is caught.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; pg=b.new_page(viewport={'width':1400,'height':1100}); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/lightpainting-even-posts.html'); pg.wait_for_function('window.trailRead',timeout=120000)
    for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 4):
        if k: pg.click('#re')
        o=pg.evaluate('window.trailRead'); chk(f"exposure {k+1}: {o['readings']}",'LIT' in o['verdict'])
    pg.evaluate("{trailData[2].v=16.385;document.getElementById('re').click();trailData[2].v=16.279}")
    chk('KNOWN-BAD: an odd box burning as high as the even ones is caught (DEAD)','DEAD' in pg.evaluate('window.trailRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
