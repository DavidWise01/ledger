# Picture 108 (v0+50): the patent-style sheet's reader turns each notch on three flat scales back into a radius and
# counts how many sit inside the sealed band: gaps 5 of 6, viscosity 3 of 3, core size 1 of 2.
# KNOWN-BADs: the gap-23 notch moved into the band (DEAD); a viscosity notch scraped off (DEAD).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1100,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/patent-the-radius-rule.html{q}'); pg.wait_for_function('window.patent',timeout=60000); return pg
    pg=page('?seed=50'); o=pg.evaluate('window.patent'); chk(f"gap {o['gap']['inside']}/6, viscosity {o['viscosity']['inside']}/3, core {o['core']['inside']}/2",'LIT' in o['verdict'])
    chk('the seed changes only ornament',[page(f'?seed={s}').evaluate('[window.patent.gap,window.patent.viscosity,window.patent.core]') for s in (1,2)]==[[o['gap'],o['viscosity'],o['core']]]*2)
    pg.evaluate("{const X=v=>80+(v-15.4)/2.2*1040;p.fillStyle='#ddd';p.fillRect(Math.round(X(17.371))-2,30,6,40);p.fillStyle='#000';p.fillRect(Math.round(X(16.8)),32,1,36);readPatent()}")
    chk('KNOWN-BAD: the gap-23 notch moved inside the band is caught (DEAD)','DEAD' in pg.evaluate('window.patent.verdict'))
    pg=page('?seed=50'); pg.evaluate("{const X=v=>80+(v-15.4)/2.2*1040;p.fillStyle='#ddd';p.fillRect(Math.round(X(16.213)),120,2,40);readPatent()}")
    chk('KNOWN-BAD: a viscosity notch scraped off is caught (DEAD)','DEAD' in pg.evaluate('window.patent.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
