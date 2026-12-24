# Three more older pages read their own finished pixels (v0+56), each with a KNOWN-BAD:
# delft (the flour trail starts under the mill and runs 200 px or more along the floor), oscilloscope (the leaning trace gone from
# the end of the sweep and touching the top; the plain one there, near the centre), isometric (the gold flag within 8 px of the middle of the flat top).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig):
        pg=b.new_page(viewport={'width':1500,'height':1100}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html'); pg.wait_for_function('window.'+sig,timeout=120000); return pg
    for k in range(5):
        pg=page('delft-the-floor-seam','flourRead'); o=pg.evaluate('window.flourRead'); chk(f"delft load {k+1}: mill {o['mill_x']}, trail {o['trail']}",'LIT' in o['verdict']); pg.close()
    pg=page('delft-the-floor-seam','flourRead')
    pg.evaluate("{const g=window.delftCtx,{mx,hy}=delftMill();g.fillStyle='#f1f2ef';g.fillRect(mx+15,hy+2,280,12);readFlour()}")
    chk('KNOWN-BAD delft: the flour trail scrubbed off the floor is caught (DEAD)','DEAD' in pg.evaluate('window.flourRead.verdict')); pg.close()
    for k in range(8):
        pg=page('oscilloscope-the-lean','leanRead'); o=pg.evaluate('window.leanRead'); chk(f"oscilloscope load {k+1}: amber at the end {o['amber_right']}, green {o['green_right']} at {o['green_offset']} px"+(f" · diag {o['diag']}" if o.get('diag') else ''),'LIT' in o['verdict']); pg.close()
    pg=page('oscilloscope-the-lean','leanRead')
    pg.evaluate("{const g=window.scopeCtx;g.strokeStyle='rgb(255,214,90)';g.lineWidth=3;g.beginPath();g.moveTo(950,520);g.lineTo(1085,500);g.stroke();readLean()}")
    chk('KNOWN-BAD oscilloscope: an amber trace drawn back across the end of the sweep is caught (DEAD)','DEAD' in pg.evaluate('window.leanRead.verdict'))
    t0=pg.evaluate("{scopeCtx.fillStyle='#000';scopeCtx.fillRect(0,0,1400,1000);const v=window.leanRead.verdict;leanTries=0;readLean();[leanTries,window.leanRead.verdict===v]}")
    chk(f'KNOWN-BAD oscilloscope: a blank read (no trace anywhere) is retried, not scored (tries {t0[0]}, verdict unchanged {t0[1]})',t0[0]==1 and t0[1]); pg.close()
    for k in range(3):
        pg=page('isometric-the-flat-summit','summitFlag'); o=pg.evaluate('window.summitFlag'); chk(f"isometric load {k+1}: pole {o['pole_x']}, top {o['top']}",'LIT' in o['verdict']); pg.close()
    pg=page('isometric-the-flat-summit','summitFlag')
    pg.evaluate("{is_x.fillStyle='#ffd36e';is_x.fillRect(850,300,4,70);readSummit()}")
    chk('KNOWN-BAD isometric: a taller gold flag planted off-centre is caught (DEAD)','DEAD' in pg.evaluate('window.summitFlag.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
