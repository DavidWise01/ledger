# Picture 109 (v0+51): the lantern slide's reader turns four notches on a flat radius scale back into radii and
# checks cores 3 and 6 against the bands sealed before they ran. KNOWN-BAD: the core-6 notch moved below its band (DEAD).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1200,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/lantern-fatter-cores.html{q}'); pg.wait_for_function('window.lantern',timeout=60000); return pg
    pg=page('?seed=51'); o=pg.evaluate('window.lantern'); chk(f"radii {o['radii']}",'LIT' in o['verdict'])
    chk('the seed changes only ornament',[page(f'?seed={s}').evaluate('window.lantern.radii') for s in (1,2)]==[o['radii']]*2)
    pg.evaluate("{const X=v=>80+(v-15)/3.5*1240;p.fillStyle='#dcc493';p.fillRect(Math.round(X(17.665))-2,30,6,60);p.fillStyle='#f3e6c8';p.fillRect(Math.round(X(17.2))-2,30,6,60);p.fillStyle='#000';p.fillRect(Math.round(X(17.25)),38,1,44);readLantern()}")
    chk('KNOWN-BAD: the core-6 notch moved under its sealed band is caught (DEAD)','DEAD' in pg.evaluate('window.lantern.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
