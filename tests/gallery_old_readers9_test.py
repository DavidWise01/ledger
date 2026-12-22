# Three more older pages read their own finished pixels (v0+51), each with a KNOWN-BAD:
# watercolour-two-ships (every standing wave between the hulls is where a whole number of half-waves puts it, within
# 1.6 px, at both hulls and its crest), stamps (exactly one of four stamps faces the other way, the fourth),
# star chart (the Lantern's light against the little star's: measured ~11x, so the story's "four times" is AMBER,
# and the appended note saying so is on the page).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig,q=''):
        pg=b.new_page(viewport={'width':1500,'height':1100}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html{q}'); pg.wait_for_function('window.'+sig,timeout=120000); return pg
    for q in ('?seed=1','?seed=2','?seed=3','?seed=4'):
        pg=page('watercolour-two-ships','shipsRead',q); o=pg.evaluate('window.shipsRead'); chk(f"ships {q}: worst miss {max(w['worst'] for w in o['waves'])} px over {len(o['waves'])} waves",'LIT' in o['verdict']); pg.close()
    pg=page('watercolour-two-ships','shipsRead','?seed=1'); pg.evaluate("{window.ships.modes[1].n+=0.5;readShips()}")
    chk('KNOWN-BAD ships: a wave claimed as 1.5 half-waves (not ending at a hull) is caught (DEAD)','DEAD' in pg.evaluate('window.shipsRead.verdict')); pg.close()
    for k in range(2):
        pg=page('stamps-the-echo','stampsRead'); o=pg.evaluate('window.stampsRead'); chk(f"stamps load {k+1}: {o['figure_side']}",'LIT' in o['verdict']); pg.close()
    pg=page('stamps-the-echo','stampsRead'); pg.evaluate("{stamp(X0+SW+GAP,Y0,inks[1],true,-1,0);readStamps()}")
    chk('KNOWN-BAD stamps: a second stamp printed facing the other way is caught (DEAD)','DEAD' in pg.evaluate('window.stampsRead.verdict')); pg.close()
    for q in ('#1','#2'):
        pg=page('starchart-the-brighter-star','starsRead',q); o=pg.evaluate('window.starsRead')
        chk(f"star chart {q}: Lantern {o['ratio']}x the little star; story says 4x, so AMBER",'AMBER' in o['verdict'] and 8<o['ratio']<15)
        chk('star chart: the appended v0+51 note is on the page',pg.evaluate("document.body.innerText.includes('Appended 2026-12-22 (v0+51)')")); pg.close()
    pg=page('starchart-the-brighter-star','starsRead','#1'); pg.evaluate("{const LX=CX+60,LY=CY-40;c.fillStyle='#1a2349';c.beginPath();c.arc(LX,LY,30,0,7);c.fill();readStars()}")
    chk('KNOWN-BAD star chart: the Lantern painted out leaves the little star brighter (DEAD)','DEAD' in pg.evaluate('window.starsRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
