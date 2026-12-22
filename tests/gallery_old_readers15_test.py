# Three more older pages read their own finished pixels (v0+57), each with a KNOWN-BAD:
# makie (the carp's red sits above every bridge post and between the two bridges), petroglyph (the staff within 12 px of
# the bowl's lowest point), tapa (the carved-minus-rest darkness gap grows with every rubbing, third at least twice first).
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
        pg=page('makie-under-two-bridges','carpRead'); o=pg.evaluate('window.carpRead'); chk(f"makie load {k+1}: carp {o['carp']}, bridges {o['bridges']}",'LIT' in o['verdict']); pg.close()
    pg=page('makie-under-two-bridges','carpRead')
    pg.evaluate("{const g=window.lidCtx,[x,y]=carpRead.carp;g.fillStyle='#050202';g.fillRect(x-230,y-150,460,300);g.fillStyle='#bf1f14';g.fillRect(100,300,70,70);readCarp()}")
    chk('KNOWN-BAD makie: the carp moved off before the first bridge is caught (DEAD)','DEAD' in pg.evaluate('window.carpRead.verdict')); pg.close()
    for k in range(4):
        pg=page('petroglyph-measure-the-basin','staffRead'); o=pg.evaluate('window.staffRead'); chk(f"petroglyph load {k+1}: staff {o['staff_x']}, bottom {o['bottom_x']}",'LIT' in o['verdict']); pg.close()
    pg=page('petroglyph-measure-the-basin','staffRead')
    pg.evaluate("{const g=window.rockCtx,x=staffRead.staff_x;g.fillStyle='#3d1f14';g.fillRect(x-8,380,16,390);g.fillStyle='rgb(219,179,133)';g.fillRect(860,390,6,370);readStaff()}")
    chk('KNOWN-BAD petroglyph: the staff re-pecked off the bottom is caught (DEAD)','DEAD' in pg.evaluate('window.staffRead.verdict')); pg.close()
    for k in range(3):
        pg=page('tapa-three-rubbings','rubRead'); o=pg.evaluate('window.rubRead'); chk(f"tapa load {k+1}: gaps {o['gaps']}",'LIT' in o['verdict']); pg.close()
    pg=page('tapa-three-rubbings','rubRead')
    pg.evaluate("{tp_x.putImageData(tp_x.getImageData(50,80,1300,260),50,680);readRub()}")
    chk('KNOWN-BAD tapa: the third rubbing replaced by the first is caught (DEAD)','DEAD' in pg.evaluate('window.rubRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
