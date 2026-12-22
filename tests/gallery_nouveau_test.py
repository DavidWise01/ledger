# Picture 114 (v0+56): the art nouveau poster's reader measures seven column heights on a flat panel and turns them back
# into the core-4-to-5 step: the two gap-18.5 readings differ by more than 0.4, gap 18 is high and 18.25 low.
# KNOWN-BAD: the second 18.5 column cut down to the first's height (DEAD).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1200,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/nouveau-the-fork.html{q}'); pg.wait_for_function('window.fork',timeout=60000); return pg
    pg=page('?seed=56'); o=pg.evaluate('window.fork'); chk(f"steps {o['steps']}",'LIT' in o['verdict'] and all(abs(a-b)<0.01 for a,b in zip(o['steps'],[0.777,0.790,0.286,0.296,0.776,0.357,0.308])))
    chk('the seed changes only ornament',[page(f'?seed={s}').evaluate('window.fork.steps') for s in (1,2)]==[o['steps']]*2)
    pg.evaluate("{p.fillStyle='#f4ecdc';p.fillRect(900,0,60,240-Math.round(.3*260));readFork()}")
    chk('KNOWN-BAD: the second 18.5 column cut down to the first is caught (DEAD)','DEAD' in pg.evaluate('window.fork.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
