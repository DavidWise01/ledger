# Three more older pages read their own finished pixels (v0+50), each with a KNOWN-BAD:
# mezzotint (exactly one window bright, the one the page lit), chalkboard (the box's chalk outline is width/height in
# the ratio of the length and height written beside it, within 4%), airbrush (exactly one glint, at the brightest point).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig,q=''):
        pg=b.new_page(viewport={'width':1500,'height':1100}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html{q}'); pg.wait_for_function('window.'+sig,timeout=120000); return pg
    for q in ('','?seed=7','?seed=900'):
        pg=page('mezzotint-lit-window','mezzoRead',q); o=pg.evaluate('window.mezzoRead'); chk(f"mezzotint {q or 'default'}: window brightness {o['brightness']}",'LIT' in o['verdict']); pg.close()
    pg=page('mezzotint-lit-window','mezzoRead','?seed=900'); pg.evaluate("{const[wx,wy]=window.mezzo.wins[0];g.fillStyle='#ece5dc';g.fillRect(wx-24,wy-30,48,60);readMezzo()}")
    chk('KNOWN-BAD mezzotint: a second window scraped bright is caught (DEAD)','DEAD' in pg.evaluate('window.mezzoRead.verdict')); pg.close()
    for q in ('?seed=1','?seed=2','?seed=3','?seed=4'):
        pg=page('chalkboard-grain-truck','boardRead',q); o=pg.evaluate('window.boardRead'); chk(f"chalkboard {q}: box {o['ratio']} vs written {o['written']} ({o['err_pct']}%)",'LIT' in o['verdict']); pg.close()
    pg=page('chalkboard-grain-truck','boardRead','?seed=1')
    pg.evaluate("{const{bx0,bx1,by0,by1}=CB;x.fillStyle='#2a3a30';x.fillRect(bx1-10,by0+10,24,by1-by0-20);x.fillStyle='#efe9db';x.fillRect(bx1+50,by0,4,by1-by0);CB={bx0,bx1:bx1+52,by0,by1};readBoard()}")
    chk('KNOWN-BAD chalkboard: the box redrawn 52 px longer than its sum is caught (DEAD)','DEAD' in pg.evaluate('window.boardRead.verdict')); pg.close()
    for k in range(3):
        pg=page('airbrush-chrome-one-glint','glint'); o=pg.evaluate('window.glint'); chk(f"airbrush load {k+1}: {o['verdict'][:70]}",'LIT' in o['verdict']); pg.close()
    pg=page('airbrush-chrome-one-glint','glint'); pg.evaluate("{const[a,b2]=window.glint.brightest;paintSecondGlint(a>300?a-150:a+150,b2+120);readGlint()}")
    chk("KNOWN-BAD airbrush: the apprentice's second glint is caught (DEAD)",'DEAD' in pg.evaluate('window.glint.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
