# Three more older pages read their own finished pixels (v0+66), each with a KNOWN-BAD:
# op-art (90%+ of near-sheet squares sit on rings at equal proper distance), art deco finer (notch period halves arch by
# arch), repousse (one dancer, template-matched at four places, turned 104 / a long turn / back near the second).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];N=int(sys.argv[2]) if len(sys.argv)>2 else 5
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig):
        pg=b.new_page(viewport={'width':1500,'height':1300}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html'); pg.wait_for_function('window.'+sig,timeout=120000); return pg
    for k in range(N):
        pg=page('op-art-einstein-rosen','bridgeRead'); o=pg.evaluate('window.bridgeRead'); chk(f"op-art load {k+1}: {o['matching']} of {o['squares']} ({o['frac']})",'LIT' in o['verdict']); pg.close()
    pg=page('op-art-einstein-rosen','bridgeRead')
    pg.evaluate("{rOfEll=L=>1+L*1.6;draw()}"); print('   known-bad op-art frac',pg.evaluate('window.bridgeRead.frac'))
    chk('KNOWN-BAD op-art: rings drawn equally spaced in plain radius are caught (DEAD)','DEAD' in pg.evaluate('window.bridgeRead.verdict')); pg.close()
    for k in range(N):
        pg=page('art-deco-finer','decoRead'); o=pg.evaluate('window.decoRead'); chk(f"art deco load {k+1}: notch widths {o['notch_widths']}, ratios {o['ratios']}",'LIT' in o['verdict']); pg.close()
    pg=page('art-deco-finer','decoRead')
    pg.evaluate("{const g=decoCtx,{cx,NAVY}=decoGeo,w=decoRead.notch_widths[0];g.fillStyle=NAVY;g.fillRect(cx-320,1160,w,20);g.fillRect(cx-290,1160,w,20);g.fillRect(cx-262,1160,w,20);readDeco()}")
    chk('KNOWN-BAD art deco: the middle arch cut as coarse as the outer one is caught (DEAD)','DEAD' in pg.evaluate('window.decoRead.verdict')); pg.close()
    for k in range(N):
        pg=page('repousse-the-four-step-dance','danceRead'); o=pg.evaluate('window.danceRead'); chk(f"repousse load {k+1}: angles {o['angles']}, turns {o['turns_from_first']} (drawn {[round(a) for a in pg.evaluate('danceAngles')]})",'LIT' in o['verdict']); pg.close()
    pg=page('repousse-the-four-step-dance','danceRead')
    pg.evaluate("{const g=danceCtx,W=660,H=840,px=W/2+180,py=H/2+20,t=document.createElement('canvas');t.width=t.height=240;t.getContext('2d').drawImage(g.canvas,px-120,py-120,240,240,0,0,240,240);g.save();g.translate(px,py);g.rotate(Math.PI/2);g.drawImage(t,-120,-120);g.restore();readDance()}")
    chk('KNOWN-BAD repousse: the second dancer turned a further 90 degrees is caught (DEAD)','DEAD' in pg.evaluate('window.danceRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
