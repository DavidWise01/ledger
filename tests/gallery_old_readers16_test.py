# Three more older pages read their own finished pixels (v0+58), each with a KNOWN-BAD:
# mola (the hem stitched from edge to edge as a running stitch), silkscreen (the glide path's late slope under 0.6 of its
# early slope), beadloom (the fine belt carries 17 crests; the coarse belt a slow wave of 2 to 4).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig):
        pg=b.new_page(viewport={'width':1500,'height':1100}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html'); pg.wait_for_function('window.'+sig,timeout=120000); return pg
    for k in range(3):
        pg=page('mola-the-pattern-in-the-hem','hemRead'); o=pg.evaluate('window.hemRead'); chk(f"mola load {k+1}: span {o['span']}, {o['stitches']} stitches, {o['yellow_share']}",'LIT' in o['verdict']); pg.close()
    pg=page('mola-the-pattern-in-the-hem','hemRead')
    pg.evaluate("{const g=window.molaCtx;g.fillStyle='#111';g.fillRect(700,936,700,30);readHem()}")
    chk('KNOWN-BAD mola: half the hem left unstitched is caught (DEAD)','DEAD' in pg.evaluate('window.hemRead.verdict')); pg.close()
    for k in range(8):
        pg=page('silkscreen-land-gently','glideRead'); o=pg.evaluate('window.glideRead'); chk(f"silkscreen load {k+1}: slope early {o['early_slope']}, late {o['late_slope']}",'LIT' in o['verdict']); pg.close()
    pg=page('silkscreen-land-gently','glideRead')
    pg.evaluate("{const g=window.silkCtx,I=window.silkI[1];g.fillStyle='#f5eedc';g.fillRect(320,300,130,250);g.globalCompositeOperation='multiply';g.strokeStyle=I;g.lineWidth=5;g.beginPath();g.moveTo(330,370);g.lineTo(430,545);g.stroke();g.globalCompositeOperation='source-over';readGlide()}")
    chk('KNOWN-BAD silkscreen: a path that dives steeply at the end is caught (DEAD)','DEAD' in pg.evaluate('window.glideRead.verdict')); pg.close()
    for k in range(3):
        pg=page('beadloom-the-coarse-loom','loomRead'); o=pg.evaluate('window.loomRead'); chk(f"beadloom load {k+1}: coarse {o['coarse_crests']}, fine {o['fine_crests']} crests",'LIT' in o['verdict']); pg.close()
    pg=page('beadloom-the-coarse-loom','loomRead')
    pg.evaluate("{const g=window.loomCtx;g.fillStyle=PAL[4];const x0=(1400-20*60)/2;for(let k=0;k<20;k++)for(let r=0;r<5;r++)g.fillRect(x0+k*60+2,150+r*60+2,56,56);readLoom()}")
    chk('KNOWN-BAD beadloom: the coarse belt rewoven in one flat colour is caught (DEAD)','DEAD' in pg.evaluate('window.loomRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
