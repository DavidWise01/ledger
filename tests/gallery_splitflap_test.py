# Picture 110 (v0+52): the board's reader turns each row's notch on a flat scale back into a radius and checks it
# against that row's sealed window: Q1, Q2, Q4 inside, Q3 outside. KNOWN-BAD: Q3's notch moved inside its window (DEAD).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1200,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/splitflap-onset-board.html{q}'); pg.wait_for_function('window.splitflap',timeout=60000); return pg
    pg=page('?seed=52'); o=pg.evaluate('window.splitflap'); chk(f"rows {[(r['q'],r['radius'],r['inside']) for r in o['rows']]}",'LIT' in o['verdict'])
    chk('the seed changes only ornament',[page(f'?seed={s}').evaluate('window.splitflap.rows') for s in (1,2)]==[o['rows']]*2)
    pg.evaluate("{const X=u=>80+(u-15)/4*1240,y=40+2*70;p.fillStyle='#f2f2ee';p.fillRect(Math.round(X(17.247))-2,y-16,5,32);p.fillStyle='#000';p.fillRect(Math.round(X(17.7)),y-16,1,32);readBoard2()}")
    chk('KNOWN-BAD: Q3 moved inside its window is caught (DEAD)','DEAD' in pg.evaluate('window.splitflap.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
