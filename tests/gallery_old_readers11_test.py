# Three more older pages read their own finished pixels (v0+53), each with a KNOWN-BAD:
# rorschach (the real wear breaks the thin lines, at least 3x the fake's share), sgraffito (each tool's turns counted
# along a ray, the stylus's more and under half as wide), quipu (every cord carries a tag of the kind tied).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig,q=''):
        pg=b.new_page(viewport={'width':1500,'height':1100}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html{q}'); pg.wait_for_function('window.'+sig,timeout=90000); return pg
    for k in range(3):
        pg=page('rorschach-the-thin-lines-drown','cardWear'); o=pg.evaluate('window.cardWear'); chk(f"rorschach load {k+1}: broken {o['broken_left']} fake vs {o['broken_right']} real over {o['thin_points']} points",'LIT' in o['verdict']); pg.close()
    pg=page('rorschach-the-thin-lines-drown','cardWear')
    pg.evaluate("{const thin=tend.filter(t=>t[2]<2.5&&thick[(t[1]|0)*W+(t[0]|0)]<0.9);g.fillStyle='rgb(235,226,205)';thin.forEach(([x,y],i)=>{if(i%2===0){g.beginPath();g.arc(x,y,4.2,0,7);g.fill()}});readCard2()}")
    chk('KNOWN-BAD rorschach: the fake given the same smudges on its thin lines is caught (DEAD)','DEAD' in pg.evaluate('window.cardWear.verdict'))
    t0=pg.evaluate("{g.fillStyle='#000';g.fillRect(0,0,W,H);const v=window.cardWear.verdict;cardTries=0;readCard2(true);[cardTries,window.cardWear.verdict===v]}")
    chk(f'KNOWN-BAD rorschach: a bad read at load (a blacked-out card) is read again, not scored at once (tries {t0[0]}, verdict unchanged {t0[1]})',t0[0]==1 and t0[1]); pg.close()
    for k in range(3):
        pg=page('sgraffito-two-tools','tileRead'); o=pg.evaluate('window.tileRead'); chk(f"sgraffito load {k+1}: blunt {o['blunt']}, stylus {o['stylus']}",'LIT' in o['verdict']); pg.close()
    pg=page('sgraffito-two-tools','tileRead'); pg.evaluate("{const g=window.tileCtx;g.fillStyle='#2a2320';g.fillRect(660,200,400,420);readTile()}")
    chk('KNOWN-BAD sgraffito: the stylus side slipped over again (no turns) is caught (DEAD)','DEAD' in pg.evaluate('window.tileRead.verdict')); pg.close()
    for q in ('#1','#2','#3'):
        pg=page('quipu-every-cord-a-tag','quipuRead',q); o=pg.evaluate('window.quipuRead'); chk(f"quipu {q}: {o['tagged']}/{o['cords']} tagged, {o['ridge']}/{o['walked']}/{o['twice']}/{o['unknown']}",'LIT' in o['verdict']); pg.close()
    pg=page('quipu-every-cord-a-tag','quipuRead','#1'); pg.evaluate("{const i=4,x=120+i*(W-240)/21,y0=170+40*(1-((x-W/2)/(W/2-80))**2)*.5+4;c.fillStyle='#2c2219';c.fillRect(x+2,y0+72,18,16);readQuipu()}")
    chk('KNOWN-BAD quipu: one cord\'s tag cut off is caught (DEAD)','DEAD' in pg.evaluate('window.quipuRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
