# Picture 133 (sundial): six brass studs read their values within 0.002 (16.2 + distance/2000) on fresh days.
# KNOWN-BAD: radius 24's stud set level with radius 25's is caught.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; pg=b.new_page(viewport={'width':1100,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/sundial-the-short-hour.html'); pg.wait_for_function('window.dialRead',timeout=120000)
    for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 4):
        if k: pg.click('#re')
        o=pg.evaluate('window.dialRead'); chk(f"day {k+1}: {o['readings']}",'LIT' in o['verdict'])
    pg.evaluate("{const P=window.dialData,keep=P[1].v;P[1].v=P[2].v;document.getElementById('re').click();P[1].v=keep;readDial()}")
    chk('KNOWN-BAD: the radius-24 stud set level with radius 25 is caught (DEAD)','DEAD' in pg.evaluate('window.dialRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
