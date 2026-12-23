# Three more older pages read their own finished pixels (v0+64), each with a KNOWN-BAD:
# nomogram (the red ruler lands on the cheapest step count, its dot on the ruler), scrimshaw (all nine sails hauled the
# same way, the low row harder), shadowpuppet (the near lamp's shadows 1.3x the area, the far edges 3x as steep).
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
        pg=page('nomogram-the-best-step','nomoRead'); o=pg.evaluate('window.nomoRead'); chk(f"nomogram load {k+1}: a {o['a']}, N {o['N_read']}, left {o['left_px_off']} px, dot {o['dot_px_off']} px",'LIT' in o['verdict']); pg.close()
    pg=page('nomogram-the-best-step','nomoRead')
    pg.evaluate("{const m=nmModel,N=Math.round(nomoRead.N_read)+1;nm_x.strokeStyle='#b3261e';nm_x.lineWidth=3;nm_x.beginPath();nm_x.moveTo(m.L,m.bot-m.a/(N*N)*m.mX);nm_x.lineTo(m.R,m.bot-N*m.mY);nm_x.stroke();readNomo()}")
    chk('KNOWN-BAD nomogram: a second red ruler at N+1 is caught (DEAD)','DEAD' in pg.evaluate('window.nomoRead.verdict')); pg.close()
    for k in range(N):
        pg=page('scrimshaw-the-sideways-wind','sailRead'); o=pg.evaluate('window.sailRead'); chk(f"scrimshaw load {k+1}: leans {o['leans']}, top row {o['top_row']}, low row {o['low_row']}",'LIT' in o['verdict']); pg.close()
    pg=page('scrimshaw-the-sideways-wind','sailRead')
    pg.evaluate("{const mx=780,t=document.createElement('canvas');t.width=200;t.height=420;t.getContext('2d').drawImage(scrimCtx.canvas,mx-100,200,200,420,0,0,200,420);scrimCtx.save();scrimCtx.translate(mx+100,200);scrimCtx.scale(-1,1);scrimCtx.drawImage(t,0,0);scrimCtx.restore();readSails()}")
    chk('KNOWN-BAD scrimshaw: the middle mast mirrored, its sails hauled the other way, is caught (DEAD)','DEAD' in pg.evaluate('window.sailRead.verdict')); pg.close()
    for k in range(N):
        pg=page('shadowpuppet-the-lamp-moved','lampRead'); o=pg.evaluate('window.lampRead'); chk(f"shadowpuppet load {k+1}: area {o['area_ratio']}x, steepest step far {o['steep_far']} vs near {o['steep_near']} ({o['sharp_ratio']}x)",'LIT' in o['verdict']); pg.close()
    pg=page('shadowpuppet-the-lamp-moved','lampRead')
    pg.evaluate("{puppetCtx.drawImage(puppetCtx.canvas,80,60,1240,420,80,520,1240,420);readLamp()}")
    chk('KNOWN-BAD shadowpuppet: the far scene pasted over the near one is caught (DEAD)','DEAD' in pg.evaluate('window.lampRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
