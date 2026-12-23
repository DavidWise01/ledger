# Picture 120 (v0+62): the ascii page's reader reads four column heights on a flat panel back into onset radii: both
# cores sit 0.05-0.12 lower in the wide box and the step between them agrees within 0.03. KNOWN-BAD: core 5 in the wide
# box raised back to the narrow value (the step would have changed) (DEAD).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1200,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/ascii-both-feet-down.html{q}'); pg.wait_for_function('window.feetRead',timeout=60000); return pg
    pg=page('?seed=62'); o=pg.evaluate('window.feetRead'); chk(f"radii {o['radii']}",'LIT' in o['verdict'] and all(abs(a-b)<0.01 for a,b in zip(o['radii'],[16.392,17.083,16.304,17.006])))
    chk('the seed changes only ornament',[page(f'?seed={s}').evaluate('window.feetRead.radii') for s in (1,2)]==[o['radii']]*2)
    pg.evaluate("{p.fillStyle='#000';p.fillRect(1100,240-Math.round(1.183*200),60,Math.round(1.183*200));readFeet()}")
    chk('KNOWN-BAD: core 5 in the wide box raised to its narrow value is caught (DEAD)','DEAD' in pg.evaluate('window.feetRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
