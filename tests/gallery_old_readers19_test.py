# Three more older pages read their own finished pixels (v0+61), each with a KNOWN-BAD:
# azulejo (one tile stands out 5x from the panel's painting, and a quarter-turn puts it right; the reader leaves the
# puzzle as it found it), cloisonne bell (all three dials at least 70% of the way to their band's end), marquetry gauge
# (eleven dots, the first highest, none higher than the one before).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig):
        pg=b.new_page(viewport={'width':1500,'height':1100}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html'); pg.wait_for_function('window.'+sig,timeout=120000); return pg
    for k in range(4):
        pg=page('azulejo-the-tile-put-back','tileRead'); o=pg.evaluate('window.tileRead'); still=pg.evaluate('rot.filter(v=>v).length')
        chk(f"azulejo load {k+1}: tile {o['worst']} at {o['score']}, next {o['next']}, {o['turns']} turns; puzzle left unsolved ({still} wrong)",'LIT' in o['verdict'] and still==1); pg.close()
    pg=page('azulejo-the-tile-put-back','tileRead')
    pg.evaluate("{rot.fill(0);draw();readTile()}")
    chk('KNOWN-BAD azulejo: a wall with every tile already true (nothing put back wrong) is caught (DEAD)','DEAD' in pg.evaluate('window.tileRead.verdict')); pg.close()
    for k in range(4):
        pg=page('cloisonne-the-bell-tuned-for-one-room','dialRead'); o=pg.evaluate('window.dialRead'); chk(f"cloisonne load {k+1}: shares {[x['share'] for x in o['dials']]}",'LIT' in o['verdict']); pg.close()
    pg=page('cloisonne-the-bell-tuned-for-one-room','dialRead')
    pg.evaluate("{const g=window.bellCtx,k=dialRead.dials[1];g.fillStyle='#ede0bd';g.fillRect(k.knob-16,540,32,34);g.fillStyle='rgb(230,190,76)';g.beginPath();g.arc(700,557,12,0,7);g.fill();readDials()}")
    chk('KNOWN-BAD cloisonne: the middle dial set back to the middle is caught (DEAD)','DEAD' in pg.evaluate('window.dialRead.verdict')); pg.close()
    pg=page('marquetry-inlaid-gauge','dotRead'); o=pg.evaluate('window.dotRead'); chk(f"marquetry: {o['dots']} dots, y {o['ys'][0]} to {o['ys'][-1]}",'LIT' in o['verdict'])
    pg.evaluate("{const g=window.marqCtx,H=820;g.fillStyle='#f0e8d8';g.beginPath();g.arc(700,H-180,9,0,7);g.fill();readDots()}")
    chk('KNOWN-BAD marquetry: a twelfth dot set high in the middle is caught (DEAD)','DEAD' in pg.evaluate('window.dotRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
