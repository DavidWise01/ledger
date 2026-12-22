# Three more older pages read their own finished pixels (v0+52), each with a KNOWN-BAD:
# punch card (in both slipped columns, one punch exactly one row below the dashed outline of where it belonged),
# letterpress (the red 1.5 is the tallest type on the pulled sheet), tapestry (the fringe bunches under the cores).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig):
        pg=b.new_page(viewport={'width':1500,'height':1100}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html'); pg.wait_for_function('window.'+sig,timeout=60000); return pg
    for k in range(2):
        pg=page('punch-card-same-slip-two-columns','cardRead'); o=pg.evaluate('window.cardRead'); chk(f"punch card load {k+1}: slips {o['cents']['slip']}, {o['exponent']['slip']}",'LIT' in o['verdict']); pg.close()
    pg=page('punch-card-same-slip-two-columns','cardRead'); pg.evaluate("{const r=2+3+2;punchAt(cents,r);g.fillStyle=g.fillStyle;readCard()}")
    chk('KNOWN-BAD punch card: a second punch two rows down in the cents column is caught (DEAD)','DEAD' in pg.evaluate('window.cardRead.verdict')); pg.close()
    for k in range(2):
        pg=page('letterpress-whose-gap','letterRead'); o=pg.evaluate('window.letterRead'); chk(f"letterpress load {k+1}: red 1.5 at {o['tallest']['height']} px, black max {o['black_tallest']}",'LIT' in o['verdict']); pg.close()
    pg=page('letterpress-whose-gap','letterRead'); bad=pg.evaluate("(()=>{const ctx=window.letterCtx;ctx.font='bold 330px Georgia';ctx.fillStyle=window.letterInks[0];ctx.textAlign='center';ctx.fillText('00',550,1320);readLetter();return window.letterRead.verdict})()")
    chk('KNOWN-BAD letterpress: black type set bigger than the red 1.5 is caught (DEAD)','DEAD' in bad); pg.close()
    for k in range(3):
        pg=page('tapestry-crowded-threads','tapRead'); o=pg.evaluate('window.tapRead'); chk(f"tapestry load {k+1}: spacing {o['spacing_left_core']} / {o['spacing_middle']} / {o['spacing_right_core']} px (crowding {o['crowding']})",'LIT' in o['verdict']); pg.close()
    pg=page('tapestry-crowded-threads','tapRead')
    bad=pg.evaluate("(()=>{const c=document.getElementById('c'),g=c.getContext('2d'),t=window.tapT,y=Math.round(window.tapP(.5,1,t)[1]+12),x0=window.tapP(0,1,t)[0],x1=window.tapP(1,1,t)[0];g.fillStyle='#231b17';g.fillRect(0,y-6,c.width,12);g.fillStyle='rgb(225,210,180)';for(let k=0;k<=48;k++){g.fillRect(Math.round(x0+(x1-x0)*k/48),y-6,2,12)}readFringe(t);return window.tapRead.verdict})()")
    chk('KNOWN-BAD tapestry: an evenly spaced fringe is read as not bunched (DEAD)','DEAD' in bad); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
