# Three more older pages read their own finished pixels (v0+59), each with a KNOWN-BAD:
# ikat (the held panel's threads agree within 6 px; after the slip the right panel sits 18 px or more lower), guilloche
# (a hard landing leaves the water lines at least twice as wavy as a soft one), millefiori (the close pair one shade apart).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig):
        pg=b.new_page(viewport={'width':1500,'height':1100}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html'); pg.wait_for_function('window.'+sig,timeout=120000); return pg
    for k in range(4):
        pg=page('ikat-every-thread-in-its-place','ikatRead'); o=pg.evaluate('window.ikatRead'); chk(f"ikat load {k+1}: left {o['left']}, right {o['right']}",'LIT' in o['verdict']); pg.close()
    pg=page('ikat-every-thread-in-its-place','ikatRead')
    pg.evaluate("{const W=1400,img=ik_x.getImageData(720+18*4,0,600-18*4,1000);ik_x.putImageData(img,720+18*4,-26);readIkat()}")
    chk('KNOWN-BAD ikat: the slipped threads put back in line is caught (DEAD)','DEAD' in pg.evaluate('window.ikatRead.verdict')); pg.close()
    pg=page('guilloche-the-soft-landing','plateRead'); o=pg.evaluate('window.plateRead'); chk(f"guilloche: soft {o['soft']}, hard {o['hard']}",'LIT' in o['verdict'])
    pg.evaluate("{window.engraveReal=engrave;engrave=(dy,rip)=>window.engraveReal(dy,0);readPlate()}")
    chk('KNOWN-BAD guilloche: an engraver that never ripples is caught (DEAD)','DEAD' in pg.evaluate('window.plateRead.verdict')); pg.close()
    for k in range(3):
        pg=page('millefiori-the-close-pair-is-innocent','pairRead'); o=pg.evaluate('window.pairRead'); chk(f"millefiori load {k+1}: {o['a']} vs {o['b']}",'LIT' in o['verdict']); pg.close()
    pg=page('millefiori-the-close-pair-is-innocent','pairRead')
    pg.evaluate("{const g=window.millCtx,[a,b]=millPair();g.fillStyle='#c0392b';g.beginPath();g.arc(b[0],b[1],31,0,7);g.fill();readPair()}")
    chk('KNOWN-BAD millefiori: the second cane recoloured to the first red is caught (DEAD)','DEAD' in pg.evaluate('window.pairRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
