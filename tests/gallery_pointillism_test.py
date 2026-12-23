# Picture 122 (pointillism): the two red posts read 385 and 389 px (the reference h109 and its quarter-cell move h140,
# x1000 above 16) and differ by under 20; the blue mark (h137, 488) stands 80+ px higher, on fresh paintings.
# KNOWN-BAD: the moved post painted 60 px taller (a reference that moved) is caught.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; pg=b.new_page(viewport={'width':1300,'height':1100}); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/pointillism-the-benchmark-held.html'); pg.wait_for_function('window.benchRead',timeout=120000)
    for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 5):
        if k: pg.click('#re')
        o=pg.evaluate('window.benchRead'); chk(f"painting {k+1}: heights {o['heights']}",'LIT' in o['verdict'])
    pg.evaluate("{benchPosts[1].h=449;document.getElementById('re').click();benchPosts[1].h=389}")
    chk('KNOWN-BAD: the moved reference painted 60 px taller is caught (DEAD)','DEAD' in pg.evaluate('window.benchRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
