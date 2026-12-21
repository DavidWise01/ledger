# Three more older pages read their own finished pixels (v0+47), each with a KNOWN-BAD:
# watercolour (four blooms, each with its deep drop inside the pale wash and off its centre; cool above, warm below),
# quilt (48 centres the one red, none crossing a border; a pulled thread counted as a crossing, not a break),
# sashiko (every visible stitch measured against three grains +- half a grain; the aunt's knot must fail).
# The sashiko reader finds the page's own story wrong: the right hand's spread (9%) puts ~6% of stitches outside half a
# grain by the generator's own numbers, so its verdict is AMBER, and this test holds it to that, not to the story.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig,q=''):
        pg=b.new_page(viewport={'width':1400,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html{q}'); pg.wait_for_function('window.'+sig,timeout=90000); return pg
    pg=page('watercolour-two-washes','washes'); o=pg.evaluate('window.washes'); chk(f"watercolour: drop offsets {[q['offset'] for q in o['quarters']]} px, axis {o['axis']}",'LIT' in o['verdict'])
    pg.evaluate("{const g=document.getElementById('c').getContext('2d');g.globalCompositeOperation='source-over';g.fillStyle='#f4f1ea';g.fillRect(604,412,596,408);readWashes()}")
    chk('KNOWN-BAD watercolour: wash out one bloom and the reader goes DEAD','DEAD' in pg.evaluate('window.washes.verdict')); pg.close()
    pg=page('quilt-the-pulled-thread','quilt'); o=pg.evaluate('window.quilt'); chk(f"quilt: {o['red_centres']}/{o['of']} red centres, {o['border_other']} other border px",'LIT' in o['verdict'] and o['thread_crossings']==0)
    pg.click('#pull'); o=pg.evaluate('window.quilt'); chk(f"quilt: a pulled thread is a crossing, tied off, not a break ({o['thread_crossings']} crossing)",'LIT' in o['verdict'] and o['thread_crossings']==1)
    pg.evaluate("{g.fillStyle='#a8323a';g.fillRect(220,170,40,20);readQuilt()}")
    chk('KNOWN-BAD quilt: centre cloth laid across a border turns the reader DEAD','DEAD' in pg.evaluate('window.quilt.verdict'))
    pg.click('#sew'); pg.evaluate("{g.fillStyle='#2050a0';g.fillRect(BS+40,BS+40,40,40);readQuilt()}")
    chk('KNOWN-BAD quilt: one centre dyed blue turns the reader DEAD','DEAD' in pg.evaluate('window.quilt.verdict')); pg.close()
    pg=page('sashiko-two-hands','stitches','#20261221'); o=pg.evaluate('window.stitches')
    chk(f"sashiko: left {o['left']['n']} stitches at {o['left']['mean_grains']} grains, right {o['right']['n']} at {o['right']['mean_grains']}",o['left']['n']>150 and o['right']['n']>150 and abs(o['right']['mean_grains']-3)<.1)
    chk(f"sashiko: the knot reads {o['knot_grains']} grains and is caught",abs(o['knot_grains']-3)>.5)
    chk(f"sashiko: the reader reports what the generator implies, not the story: right hand {o['right']['fail']} outside (expect 3-15%), left {o['left']['fail']} (expect under 3%)",0.03*o['right']['n']<=o['right']['fail']<=0.15*o['right']['n'] and o['left']['fail']<=0.03*o['left']['n'] and 'AMBER' in o['verdict'])
    pg.evaluate("{c.fillStyle='#1b2650';c.fillRect(46,901,548,68);readStitches()}")
    chk('KNOWN-BAD sashiko: unpick the knot and the measure can no longer show it catches one (DEAD)','DEAD' in pg.evaluate('window.stitches.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
