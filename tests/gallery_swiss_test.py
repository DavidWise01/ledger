# Picture 123 (Swiss poster): the three red bars read the quarter-cell moves 8, 4, 10 (x1000) and the black bar the gap
# 104, over ten times the largest move, on fresh settings. KNOWN-BAD: a check that moved 60 (an unsteady reading) is caught.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; pg=b.new_page(viewport={'width':1300,'height':1500}); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/swiss-three-checks.html'); pg.wait_for_function('window.checksRead',timeout=120000)
    for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 5):
        if k: pg.click('#re')
        o=pg.evaluate('window.checksRead'); chk(f"setting {k+1}: {o['values']}",'LIT' in o['verdict'])
    pg.evaluate("{checksBars[2].v=60;document.getElementById('re').click();checksBars[2].v=10}")
    chk('KNOWN-BAD: a check that moved 60 is caught (DEAD)','DEAD' in pg.evaluate('window.checksRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
