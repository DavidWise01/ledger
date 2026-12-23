# Three more older pages read their own finished pixels (v0+60), each with a KNOWN-BAD:
# kirigami (six slits a side, inner edges 46 px apart within 3; widths spread 3 px or more), pietra-dura (the crack's
# lowest point 60 px or more below the white stone, climbing 80 px or more), popart (the two pigs mirror each other:
# same area within 3%, centres mirrored within 6 px and level within 6 px).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig):
        pg=b.new_page(viewport={'width':1500,'height':1100}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html'); pg.wait_for_function('window.'+sig,timeout=120000); return pg
    for k in range(6):
        pg=page('kirigami-the-bell-keeper','bellRead'); o=pg.evaluate('window.bellRead'); chk(f"kirigami load {k+1}: width spread {o['spread']}",'LIT' in o['verdict']); pg.close()
    pg=page('kirigami-the-bell-keeper','bellRead')
    pg.evaluate("{const g=window.kiriCtx;g.strokeStyle='#f6f3ec';g.lineWidth=6;g.beginPath();g.arc(700,320,235,-Math.PI*.38,-Math.PI*.05);g.stroke();readBell()}")
    chk('KNOWN-BAD kirigami: a seventh slit cut out of step is caught (DEAD)','DEAD' in pg.evaluate('window.bellRead.verdict')); pg.close()
    for k in range(4):
        pg=page('pietra-dura-the-bedding','crackRead'); o=pg.evaluate('window.crackRead'); chk(f"pietra-dura load {k+1}: stone bottom {o['stone_bottom']}, crack {o['crack_high']}-{o['crack_low']}",'LIT' in o['verdict']); pg.close()
    pg=page('pietra-dura-the-bedding','crackRead')
    pg.evaluate("{const g=window.pdCtx,[x,y]=pdStone();g.fillStyle='#121112';g.fillRect(x-140,y+40,280,200);readCrack()}")
    chk('KNOWN-BAD pietra-dura: a crack that stays inside the stone is caught (DEAD)','DEAD' in pg.evaluate('window.crackRead.verdict')); pg.close()
    pg=page('popart-balanced','pigRead'); o=pg.evaluate('window.pigRead'); chk(f"popart: left {o['left']}, right {o['right']}",'LIT' in o['verdict'])
    pg.evaluate("{const b=window.popBase;b.drawImage(b.canvas,700,500,400,200,700,470,400,200);readPigs()}")
    chk('KNOWN-BAD popart: one pig shifted off level is caught (DEAD)','DEAD' in pg.evaluate('window.pigRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
