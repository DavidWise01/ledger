# Three more older pages read their own finished pixels (v0+55), each with a KNOWN-BAD:
# encaustic (the left summit tops out at least 60 px above the right), gyotaku (the ruler's ends sit within 10 px of the
# ends of the ink), lithophane (one odd panel; the other three match at least 3x more closely than any matches it).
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
        pg=page('encaustic-two-summits','summitRead'); o=pg.evaluate('window.summitRead'); chk(f"encaustic load {k+1}: left top {o['left_top']}, right top {o['right_top']}",'LIT' in o['verdict']); pg.close()
    pg=page('encaustic-two-summits','summitRead')
    pg.evaluate("{const g=window.waxCtx;g.fillStyle='rgb(77,97,115)';g.beginPath();g.moveTo(900,640);g.lineTo(1000,120);g.lineTo(1100,640);g.fill();readSummits()}")
    chk('KNOWN-BAD encaustic: the right peak painted taller is caught (DEAD)','DEAD' in pg.evaluate('window.summitRead.verdict')); pg.close()
    for k in range(3):
        pg=page('gyotaku-the-fish-itself','fishRead'); o=pg.evaluate('window.fishRead'); chk(f"gyotaku load {k+1}: ink {o['ink']}, ruler {o['ruler']}",'LIT' in o['verdict']); pg.close()
    pg=page('gyotaku-the-fish-itself','fishRead')
    pg.evaluate("{const g=window.fishCtx,[cy,Hh,ry]=window.fishArgs,e=window.fishRead.ink[1];g.fillStyle='#14161a';g.fillRect(e+5,cy-10,100,20);readFish(cy,Hh,ry)}")
    chk('KNOWN-BAD gyotaku: a tail inked 100 px past the ruler is caught (DEAD)','DEAD' in pg.evaluate('window.fishRead.verdict')); pg.close()
    for k in range(3):
        pg=page('lithophane-the-odd-mould','mouldRead'); o=pg.evaluate('window.mouldRead'); chk(f"lithophane load {k+1}: odd panel {o['odd_panel']}, within {o['within']}, across {o['across']}",'LIT' in o['verdict']); pg.close()
    pg=page('lithophane-the-odd-mould','mouldRead')
    pg.evaluate("{const L=window.litho;lithoPanel(L.x0+2*(L.pw+L.gap),L.y0,L.pw,L.ph,L.P,true);readMoulds()}")
    chk('KNOWN-BAD lithophane: a second panel cast from the new mould is caught (DEAD)','DEAD' in pg.evaluate('window.mouldRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
