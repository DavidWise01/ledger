# Three more older pages read their own finished pixels (v0+49), each with a KNOWN-BAD:
# batik (three waxed ropes counted down the middle column; both posts mostly wax),
# marbling (the bobber's white and red rings sit where kept paint area puts them, within 1.5 px),
# engraving (inked share falls from the cloud to the near sky to the far sky).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig,q=''):
        pg=b.new_page(viewport={'width':1500,'height':1100}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html{q}'); pg.wait_for_function('window.'+sig,timeout=90000); return pg
    for q in ('','?seed=7','?seed=900'):
        pg=page('batik-ring-ropes','batikRead',q); o=pg.evaluate('window.batikRead'); chk(f"batik {q or 'default'}: {o['ropes_seen']} ropes, posts {o['post_wax']}",'LIT' in o['verdict']); pg.close()
    pg=page('batik-ring-ropes','batikRead')
    pg.evaluate("{const y=window.batik.ropeMid[1][1];g.fillStyle=`rgb(${window.batik.dye})`;g.fillRect(W/2-30,y-30,60,60);readBatik()}")
    chk('KNOWN-BAD batik: dye out the middle rope and only two are counted (DEAD)','DEAD' in pg.evaluate('window.batikRead.verdict')); pg.close()
    for q in ('?seed=1','?seed=2','?seed=3'):
        pg=page('marbling-bobber','marbleRead',q); o=pg.evaluate('window.marbleRead'); chk(f"marbling {q}: white {o['white_out']} vs {o['white_kept_area']}, red {o['red_out']} vs {o['red_kept_area']}",'LIT' in o['verdict']); pg.close()
    pg=page('marbling-bobber','marbleRead','?seed=1')
    pg.evaluate("{x.fillStyle='#f6f1e6';x.beginPath();x.arc(MB.bx,MB.by,MB.rWhite+6,0,7);x.fill();x.fillStyle='#1c1a1a';x.beginPath();x.arc(MB.bx,MB.by,5,0,7);x.fill();readMarbling()}")
    chk('KNOWN-BAD marbling: a white heart 6 px too big (paint that came from nowhere) is caught (DEAD)','DEAD' in pg.evaluate('window.marbleRead.verdict')); pg.close()
    for q in ('','?seed=7','?seed=900'):
        pg=page('engraving-lightning-rod','engrRead',q); o=pg.evaluate('window.engrRead'); chk(f"engraving {q or 'default'}: cloud {o['cloud']}, near {o['near_sky']}, far {o['far_sky']}",'LIT' in o['verdict']); pg.close()
    pg=page('engraving-lightning-rod','engrRead')
    pg.evaluate("{g.fillStyle='#f4ecda';g.fillRect(EG.cx-270,EG.cloudBase+15,540,80);readEngraving()}")
    chk('KNOWN-BAD engraving: burnish the near sky bare and the tone order breaks (DEAD)','DEAD' in pg.evaluate('window.engrRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
