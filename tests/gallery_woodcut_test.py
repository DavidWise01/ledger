# Picture 107 (v0+49): the woodcut's reader finds each run's notch on two flat scales and counts how many fall inside
# each sealed band: the ring scale 6 of 6, the clock scale 4 of 6. KNOWN-BADs: one ring notch moved out of its band
# (DEAD); a notch scraped off (DEAD). The seed changes only the gouge marks.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1200,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/woodcut-the-rings-time.html{q}'); pg.wait_for_function('window.woodcut',timeout=60000); return pg
    pg=page('?seed=49'); o=pg.evaluate('window.woodcut'); chk(f"clock {o['clock']['inside']}/6 inside, ring {o['ring']['inside']}/6 inside",'LIT' in o['verdict'])
    chk('the seed changes only ornament',[page(f'?seed={s}').evaluate('[window.woodcut.clock.values,window.woodcut.ring.values]') for s in (1,2)]==[[o['clock']['values'],o['ring']['values']]]*2)
    pg.evaluate("{const X=v=>80+(v-15)/3*1340;p.fillStyle='#d8c9a8';p.fillRect(Math.round(X(15.939))-3,130,8,40);p.fillStyle='#000';p.fillRect(Math.round(X(15.2))-1,130,3,40);readWoodcut()}")
    chk('KNOWN-BAD: the Re 300 notch moved below the ring band is caught (DEAD)','DEAD' in pg.evaluate('window.woodcut.verdict'))
    pg=page('?seed=49'); pg.evaluate("{const X=v=>80+(v-.40)/.25*1340;p.fillStyle='#d8c9a8';p.fillRect(Math.round(X(.5266)),20,2,40);readWoodcut()}")
    chk('KNOWN-BAD: a clock notch scraped off is caught (DEAD)','DEAD' in pg.evaluate('window.woodcut.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
