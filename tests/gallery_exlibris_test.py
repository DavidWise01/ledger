# Picture 111 (v0+53): the bookplate's reader finds each core's dot on the engraved curve by the dark ring around it,
# turns its height back into a radius, and checks the curve climbs to core 7 and turns down at core 8, outside the sealed
# box. KNOWN-BAD: core 8's dot redrawn inside the box (DEAD).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1000,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/exlibris-the-core-line.html{q}'); pg.wait_for_function('window.exlibris',timeout=60000); return pg
    pg=page('?seed=53'); o=pg.evaluate('window.exlibris'); chk(f"radii read {o['radii']}",'LIT' in o['verdict'] and all(abs(a-b)<0.08 for a,b in zip(o['radii'],[15.977,16.346,17.123,17.665,17.926,17.83])))
    chk('the seed changes only ornament',all(all(abs(a-b)<0.03 for a,b in zip(page(f'?seed={s}').evaluate('window.exlibris.radii'),o['radii'])) for s in (1,2)))
    pg.evaluate("{const x=X(8),y=Y(17.83);c.fillStyle='rgb(244,238,222)';c.fillRect(x-16,y-16,32,32);const y2=Y(18.05);c.fillStyle='#9e211a';c.beginPath();c.arc(x,y2,11,0,7);c.fill();c.strokeStyle='#1f1a17';c.lineWidth=2.5;c.stroke();readPlate()}")
    chk('KNOWN-BAD: core 8 redrawn inside its sealed box is caught (DEAD)','DEAD' in pg.evaluate('window.exlibris.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
