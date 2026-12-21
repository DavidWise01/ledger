# Picture 106 (v0+48): the poster's reader finds, in each gap's flat chart, the first column where the smooth ruler's
# line reaches the dashed "twice" line; the data say about 0.52 of the pass time for gaps 16, 17.5 and 19.
# KNOWN-BADs: erase the rising part of one line (DEAD); the seed changes only ornament.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1100,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/constructivist-one-ruler.html{q}'); pg.wait_for_function('window.oneRuler',timeout=60000); return pg
    pg=page('?seed=48'); o=pg.evaluate('window.oneRuler'); chk(f"onset shares {o['onset_share']}",'LIT' in o['verdict'])
    chk('the seed changes only ornament',[page(f'?seed={s}').evaluate('window.oneRuler.onset_share') for s in (1,2)]==[o['onset_share']]*2)
    pg.evaluate("{p.fillStyle='#f3ead6';p.fillRect(355+100,22,190,134);readRuler()}")
    chk('KNOWN-BAD: erase gap 17.5\'s line above "twice" and the reader goes DEAD','DEAD' in pg.evaluate('window.oneRuler.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
