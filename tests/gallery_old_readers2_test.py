# Three more older pages now read their own finished pixels (v0+44): terrazzo (the brass layout), papel picado (every hole
# mirrored across the fold, apart from the top dot row and the cut word), charcoal (the hexagon's slivers are shaded).
# Each must be LIT as drawn; each has a KNOWN-BAD that must turn it DEAD; terrazzo and charcoal now take ?seed= and must
# repeat themselves for the same seed.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig,q=''):
        pg=b.new_page(viewport={'width':1400,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html{q}'); pg.wait_for_function('window.'+sig,timeout=90000); return pg
    pg=page('terrazzo-four-grits','terrazzo','?seed=20261221'); t=pg.evaluate('window.terrazzo'); a=pg.evaluate("document.getElementById('c').toDataURL()")
    chk(f"terrazzo: {t['strips_across']} strips crossed, centre line {t['centre_line_cover']}",'LIT' in t['verdict'])
    pg.evaluate("terrazzoCtx.fillStyle='#d4cec4';terrazzoCtx.fillRect(590,300,22,200);readBrass()"); chk('KNOWN-BAD terrazzo: break the centre line and the reader goes DEAD','DEAD' in pg.evaluate('window.terrazzo.verdict')); pg.close()
    pg=page('terrazzo-four-grits','terrazzo','?seed=20261221'); chk('terrazzo: same seed -> same floor',pg.evaluate("document.getElementById('c').toDataURL()")==a); pg.close()
    pg=page('papelpicado-the-holes-are-the-picture','papel'); o=pg.evaluate('window.papel')
    chk('papel picado: every flag mirrors ('+', '.join(str(f['mirror']) for f in o['flags'])+')','LIT' in o['verdict'])
    pg.evaluate("{const g=pp_flags[2].c.getContext('2d');g.globalCompositeOperation='destination-out';g.fillRect(10,60,40,60);readFold()}"); chk('KNOWN-BAD papel picado: an unmirrored cut turns the reader DEAD','DEAD' in pg.evaluate('window.papel.verdict')); pg.close()
    pg=page('charcoal-the-polygons','charcoal','?seed=20261221'); o=pg.evaluate('window.charcoal'); a=pg.evaluate("document.getElementById('c').toDataURL()")
    chk(f"charcoal: slivers {o['slivers']} darker than the centre {o['centre']}",'LIT' in o['verdict'])
    pg.evaluate("charcoalCtx.fillStyle='#e6e1d8';charcoalCtx.fillRect(0,0,1100,900);readSlivers()"); chk('KNOWN-BAD charcoal: wipe the board and the reader goes DEAD','DEAD' in pg.evaluate('window.charcoal.verdict')); pg.close()
    pg=page('charcoal-the-polygons','charcoal','?seed=20261221'); chk('charcoal: same seed -> same drawing',pg.evaluate("document.getElementById('c').toDataURL()")==a); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
