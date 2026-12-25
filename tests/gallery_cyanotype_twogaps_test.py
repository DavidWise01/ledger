# Picture 131 (cyanotype): eight white pebbles read their values within 0.002 (16.2 + height/2000) on fresh sheets.
# KNOWN-BAD: the odd 155 box's new reading set as high as the even box's old one is caught.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; pg=b.new_page(viewport={'width':1100,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/cyanotype-two-gaps.html'); pg.wait_for_function('window.sheetRead',timeout=120000)
    for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 4):
        if k: pg.click('#re')
        o=pg.evaluate('window.sheetRead'); chk(f"sheet {k+1}: {o['readings']}",'LIT' in o['verdict'])
    pg.evaluate("{const P=window.sheetData,keep=P[7].v;P[7].v=P[4].v;document.getElementById('re').click();P[7].v=keep;readSheet()}")
    chk('KNOWN-BAD: the odd 155 new reading set as high as the even 154 old one is caught (DEAD)','DEAD' in pg.evaluate('window.sheetRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
