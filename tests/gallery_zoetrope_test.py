# Picture 105 (v0+47): the zoetrope's reader measures the red patch (the rear core above 80% of its peak) on each flat
# card in pixels and reports the first card twice as long as wide; the maps say t 600 (the sealed guess said t 400).
# KNOWN-BADs: shorten the t 600 card's patch and the first stretched card moves (DEAD); wipe a card blank (DEAD).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(q):
        pg=b.new_page(viewport={'width':1250,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/zoetrope-the-stretch.html{q}'); pg.wait_for_function('window.zoetrope',timeout=60000); return pg
    pg=page('?seed=47'); o=pg.evaluate('window.zoetrope')
    chk(f"zoetrope: first card twice as long as wide is t {o['first_twice']} (sealed guess {o['guess']})",'LIT' in o['verdict'] and o['first_twice']==600)
    chk('zoetrope: the patch grows from 4 to 20 cells while its width stays 4-6',o['cards'][0]['len']==4 and o['cards'][-1]['len']==20 and all(4<=c['wid']<=6 for c in o['cards']))
    seeds=[page(f'?seed={s}').evaluate('window.zoetrope.first_twice') for s in (1,2)]; chk('zoetrope: the seed changes only ornament (same reading for two seeds)',seeds==[600,600])
    pg.evaluate("{const x0=64+6*118-54;sx.fillStyle='#efe2c4';sx.fillRect(x0+26,150,18,80);sx.fillRect(x0+64,150,18,80);readZoetrope()}")
    chk('KNOWN-BAD zoetrope: trim the t 600 patch and the reader goes DEAD','DEAD' in pg.evaluate('window.zoetrope.verdict'))
    pg=page('?seed=47'); pg.evaluate("{sx.fillStyle='#efe2c4';sx.fillRect(64+2*118-54,20,108,200);readZoetrope()}")
    chk('KNOWN-BAD zoetrope: a blank card turns the reader DEAD','DEAD' in pg.evaluate('window.zoetrope.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
