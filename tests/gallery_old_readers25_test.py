# Two of the last four pages without a reader read their own finished pixels (v0+67), each with a KNOWN-BAD.
# (Fumage got no reader, and riso's was withdrawn in v0+69: see readers.json.)
# knotwork (over/under read at every crossing from the ink outlines, alternating along the cord), rubber stamp (no ink on the table, the edge stamp cut at the edge, the inner one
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
    # v0+75: seed 2574675 (p=3, m=59) once counted a vertex crossing twice (119 for 118), shifting every later pass: it must now read LIT with m(p-1) crossings
    pg=b.new_page(viewport={'width':1600,'height':1300}); pg.on('pageerror',lambda e:errs.append(str(e))); pg.goto(f'file://{d}/knotwork-mailbox.html?seed=2574675'); pg.wait_for_function('window.weaveRead',timeout=120000)
    k_=pg.evaluate('window.knotwork'); chk(f"REGRESSION knotwork seed 2574675: {k_['crossings']} crossings (a (3, 59) cord has 118), {k_['bad']} out of alternation, reader LIT",k_['crossings']==k_['m']*(k_['p']-1) and k_['bad']==0 and 'LIT' in pg.evaluate('window.weaveRead.verdict')); pg.close()
    # v0+69: every other under pass, not the first run of them. Flipping a stretch of neighbouring crossings keeps the cord alternating inside
    # the stretch (1 load in 40 read 0.958 and passed); spread out, the 40 loads read 0.469-0.500.
    pg=page('knotwork-mailbox','weaveRead')
    pg.evaluate("{const {c,X}=knotModel,n=c.length,span=Math.ceil(17*1.3/Math.hypot(c[1][0]-c[0][0],c[1][1]-c[0][1]));X.passes.filter(p=>!p.over).filter((p,i)=>i%2===0).slice(0,Math.ceil(X.passes.length*0.2)).forEach(p=>ribbon(c,p.idx-span,p.idx+span+1,17,11,'#1c140e','#c9a24a',false));readWeave()}")
    chk('KNOWN-BAD knotwork: two-fifths of the under passes redrawn on top are caught (DEAD)','DEAD' in pg.evaluate('window.weaveRead.verdict')); pg.close()
    for k in range(N):
        pg=page('rubber-stamp-a-thumb-from-the-edge','stampRead'); o=pg.evaluate('window.stampRead'); chk(f"rubber stamp load {k+1}: table {o['ink_on_table']}, edge reach {o['edge_stamp_reach']}, inner {o['upper_span']}",'LIT' in o['verdict']); pg.close()
    pg=page('rubber-stamp-a-thumb-from-the-edge','stampRead')
    pg.evaluate("{stampCtx.fillStyle='#7a1f2b';stampCtx.fillRect(1010,1100,60,40);readStamps()}")
    chk('KNOWN-BAD rubber stamp: ink landed on the table is caught (DEAD)','DEAD' in pg.evaluate('window.stampRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
