# Three more older pages read their own finished pixels (v0+65), each with a KNOWN-BAD:
# etched (seven reeds over a rod cut in seven palms), chalkboard (three dots on the curve, each further one lower; the
# smallest result boxed), atomic textile (the glass reading lands 20+ hairs from the printed centre, up and right).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];N=int(sys.argv[2]) if len(sys.argv)>2 else 6
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig):
        pg=b.new_page(viewport={'width':1500,'height':1300}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html'); pg.wait_for_function('window.'+sig,timeout=120000); return pg
    for k in range(N):
        pg=page('etched-seven-reeds','reedRead'); o=pg.evaluate('window.reedRead'); chk(f"etched load {k+1}: {o['reeds']} reeds, {o['palms']} palms {o['palm_widths']}",'LIT' in o['verdict']); pg.close()
    pg=page('etched-seven-reeds','reedRead')
    pg.evaluate("{reedCtx.fillStyle='#222';reedCtx.fillRect(298,958,5,44);readReeds()}")
    chk('KNOWN-BAD etched: one palm cut in two is caught (DEAD)','DEAD' in pg.evaluate('window.reedRead.verdict')); pg.close()
    # v0+71 reverse control: a lone empty column inside a palm (what one CI load read as an eighth cut) must NOT cut it
    pg=page('etched-seven-reeds','reedRead'); pg.evaluate("{reedCtx.fillStyle='#222';reedCtx.fillRect(330,958,1,44);readReeds()}")
    o=pg.evaluate('window.reedRead'); chk(f"REVERSE CONTROL etched: a 1-px empty column inside a palm is not a cut ({o['palms']} palms)",'LIT' in o['verdict']); pg.close()
    for k in range(N):
        pg=page('chalkboard-park-further','boardRead'); o=pg.evaluate('window.boardRead'); chk(f"chalkboard load {k+1}: dots {o['dots']}, on curve {o['on_curve']}, rows {o['text_rows']}, box {o['box_rows']}",'LIT' in o['verdict']); pg.close()
    pg=page('chalkboard-park-further','boardRead')
    pg.evaluate("{const x=boardCtx;x.fillStyle='rgba(250,153,178,.8)';x.beginPath();x.arc(700,420,8,0,7);x.fill();readBoard()}")
    chk('KNOWN-BAD chalkboard: a fourth dot far off the curve, high up, is caught (DEAD)','DEAD' in pg.evaluate('window.boardRead.verdict')); pg.close()
    for k in range(N):
        pg=page('atomic-textile-the-reading-glass','glassRead'); o=pg.evaluate('window.glassRead'); chk(f"atomic textile load {k+1}: printed {o['printed']}, read {o['read']}, {o['hairs']} hairs",'LIT' in o['verdict']); pg.close()
    pg=page('atomic-textile-the-reading-glass','glassRead')
    pg.evaluate("{const m=glassModel,x=glassCtx;x.fillStyle=getComputedStyle(document.body).backgroundColor;x.save();x.beginPath();x.arc(m.rx,m.ry,26,0,7);x.clip();x.fillStyle='#eee';x.fillRect(0,0,1200,1500);x.restore();x.strokeStyle='#1d1d1d';x.lineWidth=2.5;x.beginPath();x.arc(m.cx+8,m.cy,16,0,7);x.stroke();readGlass()}")
    chk('KNOWN-BAD atomic textile: the reading moved onto the centre (2 hairs off) is caught (DEAD)','DEAD' in pg.evaluate('window.glassRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
