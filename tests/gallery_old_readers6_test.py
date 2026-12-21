# Three more older pages read their own finished pixels (v0+48), each with a KNOWN-BAD:
# sampler (every cell's thread read back, the motto decoded from the stitches by the page's own font),
# dot-matrix (every printed line carries ink in step with its letters, blank lines stay blank, the palest strikes read),
# stipple (in 25 px blocks the inked share rises with the darkness the page asked for: r > 0.9).
# Also: the sashiko page's appended v0+48 note is present and its reader still says AMBER.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig,q=''):
        pg=b.new_page(viewport={'width':1500,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html{q}'); pg.wait_for_function('window.'+sig,timeout=90000); return pg
    for sd in (5,77):
        pg=page('sampler-icehouse','samplerRead',f'?seed={sd}'); o=pg.evaluate('window.samplerRead')
        chk(f"sampler seed {sd}: motto '{o['motto']}', {o['cells_agree']}/{o['of']} cells, {o['stitches_read']} stitches (page says {pg.evaluate('window.sampler.stitches')})",'LIT' in o['verdict'] and o['stitches_read']==pg.evaluate('window.sampler.stitches'))
    pg.evaluate("{x.fillStyle='#ece5d4';const i=Math.floor((GW-61)/2);x.fillRect(M+i*C,M+5*C,C,C);readSampler()}")
    chk('KNOWN-BAD sampler: unpick one stitch of the W and the motto no longer reads (DEAD)','DEAD' in pg.evaluate('window.samplerRead.verdict')); pg.close()
    pg=page('dotmatrix-whats-still-open','printout'); o=pg.evaluate('window.printout'); chk(f"dot-matrix: {o['verdict'][:60]}... ratio {o['ratio_range']}",'LIT' in o['verdict'])
    pg.evaluate("{dm_x.fillStyle='#fbfbf4';dm_x.fillRect(250,76+10*52,900,44);readPrintout()}")
    chk('KNOWN-BAD dot-matrix: lose the first STILL OPEN item line and the reader goes DEAD','DEAD' in pg.evaluate('window.printout.verdict'))
    pg.evaluate("dm_draw()"); pg.evaluate("{dm_x.fillStyle='#222';dm_x.fillRect(400,76+8*52+10,200,10);readPrintout()}")
    chk('KNOWN-BAD dot-matrix: ink on a blank line turns the reader DEAD','DEAD' in pg.evaluate('window.printout.verdict')); pg.close()
    pg=page('stipple-canoe','stippleRead','?seed=5'); o=pg.evaluate('window.stippleRead'); chk(f"stipple: r = {o['r']}, darkest tenth {o['ink_darkest_tenth']} vs palest {o['ink_palest_tenth']}",'LIT' in o['verdict'])
    pg.evaluate("{x.fillStyle='#f4efe2';x.fillRect(OX,OY,W,H);x.fillStyle='#221e28';let s=7;const r=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<60000;i++){x.beginPath();x.arc(OX+r()*W,OY+r()*H,1.1,0,7);x.fill()}readStipple()}")
    chk('KNOWN-BAD stipple: dots scattered evenly, ignoring the tone, turn the reader DEAD','DEAD' in pg.evaluate('window.stippleRead.verdict')); pg.close()
    pg=page('sashiko-two-hands','stitches'); chk('sashiko: the appended v0+48 note is on the page, the reader still says AMBER',pg.evaluate("document.body.innerText.includes('Appended 2026-12-21 (v0+48)')") and 'AMBER' in pg.evaluate('window.stitches.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
