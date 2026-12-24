# Three of the last four pages without a reader now read their own finished pixels (v0+67), each with a KNOWN-BAD.
# (Fumage got no reader: see readers.json.)
# knotwork (over/under read at every crossing from the ink outlines, alternating along the cord), riso (every car hangs
# within 5 px of straight below its pin), rubber stamp (no ink on the table, the edge stamp cut at the edge, the inner one
# inside the thumb line).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];N=int(sys.argv[2]) if len(sys.argv)>2 else 4
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig):
        pg=b.new_page(viewport={'width':1600,'height':1300}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html'); pg.wait_for_function('window.'+sig,timeout=120000); return pg
    for k in range(N):
        pg=page('knotwork-mailbox','weaveRead'); o=pg.evaluate('window.weaveRead'); chk(f"knotwork load {k+1}: {o['crossings']} crossings, one-over {o['one_over']}, alternating {o['alternating']}",'LIT' in o['verdict']); pg.close()
    pg=page('knotwork-mailbox','weaveRead')
    pg.evaluate("{const {c,X}=knotModel,n=c.length,span=Math.ceil(17*1.3/Math.hypot(c[1][0]-c[0][0],c[1][1]-c[0][1]));X.passes.filter(p=>!p.over).slice(0,Math.ceil(X.passes.length*0.2)).forEach(p=>ribbon(c,p.idx-span,p.idx+span+1,17,11,'#1c140e','#c9a24a',false));readWeave()}")
    chk('KNOWN-BAD knotwork: two-fifths of the under passes redrawn on top are caught (DEAD)','DEAD' in pg.evaluate('window.weaveRead.verdict')); pg.close()
    for k in range(N):
        pg=page('riso-ferris-wheel','carsRead'); o=pg.evaluate('window.carsRead'); chk(f"riso load {k+1}: {o['cars']} cars, offsets {o['offsets_px']}",'LIT' in o['verdict']); pg.close()
    pg=page('riso-ferris-wheel','carsRead')
    pg.evaluate("{const m=riso,gd=m.gond[1],o=m.offsets[0],x0=Math.round(gd.gx+o[0]-30),y0=Math.round(gd.gy+o[1]-16),t=document.createElement('canvas');t.width=60;t.height=36;t.getContext('2d').drawImage(risoCtx.canvas,x0,y0,60,36,0,0,60,36);risoCtx.fillStyle='rgb(246,240,227)';risoCtx.fillRect(x0,y0,60,36);risoCtx.drawImage(t,x0+12,y0);readCars()}")
    chk('KNOWN-BAD riso: one car slid 12 px off its pin is caught (DEAD)','DEAD' in pg.evaluate('window.carsRead.verdict')); pg.close()
    for k in range(N):
        pg=page('rubber-stamp-a-thumb-from-the-edge','stampRead'); o=pg.evaluate('window.stampRead'); chk(f"rubber stamp load {k+1}: table {o['ink_on_table']}, edge reach {o['edge_stamp_reach']}, inner {o['upper_span']}",'LIT' in o['verdict']); pg.close()
    pg=page('rubber-stamp-a-thumb-from-the-edge','stampRead')
    pg.evaluate("{stampCtx.fillStyle='#7a1f2b';stampCtx.fillRect(1010,1100,60,40);readStamps()}")
    chk('KNOWN-BAD rubber stamp: ink landed on the table is caught (DEAD)','DEAD' in pg.evaluate('window.stampRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
