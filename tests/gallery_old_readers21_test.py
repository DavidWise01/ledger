# Three more older pages read their own finished pixels (v0+63), each with a KNOWN-BAD:
# herbarium (the 9-node vine reaches further than the 40-node plant, 3x the reach a node), papercut folded garden
# (the open cut is its own mirror, under 1% unmatched, with paper straight across the fold), persian (the hill wind
# swings red and blue opposite ways and leaves green and white; the left gate moves only white).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig):
        pg=b.new_page(viewport={'width':1500,'height':1300}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html'); pg.wait_for_function('window.'+sig,timeout=120000); return pg
    N=int(sys.argv[2]) if len(sys.argv)>2 else 6
    for k in range(N):
        pg=page('herbarium-length-not-leaves','herbRead'); o=pg.evaluate('window.herbRead'); chk(f"herbarium load {k+1}: vine {o['river_reach']} ({o['river_per_node']}/node), meadow {o['meadow_reach']} ({o['meadow_per_node']}/node)",'LIT' in o['verdict']); pg.close()
    pg=page('herbarium-length-not-leaves','herbRead')
    pg.evaluate("{const g=window.herbCtx;g.fillStyle='#f2ead6';g.fillRect(460,108,740,540);readHerb()}")
    chk('KNOWN-BAD herbarium: the vine cut short below the meadow plant is caught (DEAD)','DEAD' in pg.evaluate('window.herbRead.verdict')); pg.close()
    for k in range(N):
        pg=page('papercut-the-folded-garden','foldRead'); o=pg.evaluate('window.foldRead'); chk(f"papercut load {k+1}: {o['unmatched_pct']}% of {o['paper_pixels']} unmatched, {o['rows_across_fold']} rows across the fold",'LIT' in o['verdict']); pg.close()
    pg=page('papercut-the-folded-garden','foldRead')
    pg.evaluate("{const g=window.foldCtx;g.fillStyle='#141414';g.beginPath();g.arc(600,520,60,0,7);g.fill();readFold()}")
    chk('KNOWN-BAD papercut: a shape cut on one side only is caught (DEAD)','DEAD' in pg.evaluate('window.foldRead.verdict')); pg.close()
    for k in range(3):
        pg=page('persian-three-birds-and-one','windRead'); o=pg.evaluate('window.windRead'); chk(f"persian load {k+1}: hills {o['hills']}; gate {o['gate']}",'LIT' in o['verdict']); pg.close()
    pg=page('persian-three-birds-and-one','windRead')
    pg.evaluate("{const b0=persianBird();setBird((x,y,col,flip,lift)=>b0(x,y,col,flip,col==='#f6f6f6'?lift+20*Math.sin(t*4)*wind:lift));readWind()}")
    chk('KNOWN-BAD persian: a white bird the hill wind can move is caught (DEAD)','DEAD' in pg.evaluate('window.windRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
