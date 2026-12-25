# Three more older pages read their own finished pixels (v0+62), each with a KNOWN-BAD:
# botanical (rootstock 1.6x as wide as the scion, brown only below the union, green only above, every petal above it),
# collage (the left sheet carries each of the right sheet's own mistakes forward, within 5 px), gouache narrows (the two
# fine maps agree within 1 px; the old map at least twice as wide).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig):
        pg=b.new_page(viewport={'width':1500,'height':1300}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html'); pg.wait_for_function('window.'+sig,timeout=120000); return pg
    for k in range(6):
        pg=page('botanical-the-graft','graftRead'); o=pg.evaluate('window.graftRead'); chk(f"botanical load {k+1}: root {o['root_width']}, scion {o['scion_width']}, lowest petal {o['flowers_lowest']} / union {o['union_y']}",'LIT' in o['verdict']); pg.close()
    pg=page('botanical-the-graft','graftRead')
    pg.evaluate("{const g=window.botCtx,{ux,uy}=botStem();g.fillStyle='hsl(345,65%,70%)';g.beginPath();g.arc(ux+40,uy+120,20,0,7);g.fill();readGraft()}")
    chk('KNOWN-BAD botanical: a flower blooming from the rootstock is caught (DEAD)','DEAD' in pg.evaluate('window.graftRead.verdict')); pg.close()
    for k in range(6):
        pg=page('collage-pinned-to-the-sheet','sheetRead'); o=pg.evaluate('window.sheetRead'); chk(f"collage load {k+1}: own {o['own_mistakes']}, carried {o['carried_steps']}",'LIT' in o['verdict']); pg.close()
    # v0+74: the copy only shows when the right sheet has a mistake over 5 px to carry; a tearing with every own mistake under 5 (the
    # weekly sweep caught one: own [1, 1, 3]) makes the copy indistinguishable from the claim, so the known-bad waits for a tearing that has one
    for _ in range(12):
        pg=page('collage-pinned-to-the-sheet','sheetRead'); own=pg.evaluate('window.sheetRead.own_mistakes')
        if any(v is not None and abs(v)>5 for v in own): break
        pg.close()
    pg.evaluate("{cg_x.drawImage(cg_cv,730,70,610,840,60,70,610,840);readSheet(['#3b2c6b','#6b3f8f','#c2476b','#ef7a4a','#f6b35a','#fbd98a'])}")
    chk('KNOWN-BAD collage: the left sheet glued to the pencil lines like the right is caught (DEAD)','DEAD' in pg.evaluate('window.sheetRead.verdict')); pg.close()
    pg=page('gouache-the-narrows','mapRead'); o=pg.evaluate('window.mapRead'); chk(f"gouache narrows: left {o['left']}, right {o['right']}",'LIT' in o['verdict'])
    pg.evaluate("{const g=window.narrowsCtx;g.strokeStyle='hsl(205,65%,42%)';g.lineWidth=18;g.beginPath();g.moveTo(680,958);g.lineTo(680,1112);g.stroke();readMaps()}")
    chk('KNOWN-BAD gouache narrows: one fine map redrawn with a fat pen is caught (DEAD)','DEAD' in pg.evaluate('window.mapRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
