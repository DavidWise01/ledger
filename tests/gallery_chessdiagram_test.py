# Picture 126 (chess problem diagram): eight pieces read their onset values within 0.002 ((height)/2400 + 16.2), white
# on even boxes and black on odd, every white 0.08+ above every black, on fresh settings.
# KNOWN-BAD: an odd box's piece set as high as the even ones is caught.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; pg=b.new_page(viewport={'width':1100,'height':1200}); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/chessdiagram-white-on-even.html'); pg.wait_for_function('window.boardRead2',timeout=120000)
    for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 4):
        if k: pg.click('#re')
        o=pg.evaluate('window.boardRead2'); chk(f"setting {k+1}: {o['readings']} {o['colours']}",'LIT' in o['verdict'])
    pg.evaluate("{boardPieces[4].v=16.385;document.getElementById('re').click();boardPieces[4].v=16.266}")
    chk('KNOWN-BAD: an odd box set as high as the even ones is caught (DEAD)','DEAD' in pg.evaluate('window.boardRead2.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
