# Three older pages now read their own finished pixels (v0+43): wire (the alternating wire stands taller), sand bottles
# (the coarse bottle's sand slumps lower), string art (gold covers more than teal). Each reader must be LIT on the page as
# drawn, and each has a KNOWN-BAD: paint over the evidence and the reader must go DEAD.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig,suffix=''):
        pg=b.new_page(viewport={'width':1400,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html{suffix}'); pg.wait_for_function('window.'+sig,timeout=60000); return pg
    pg=page('wire-one-way-bends','wires'); w=pg.evaluate('window.wires')
    chk(f"wire: alternating {w['alternating_height']}px stands >150px taller than one-way {w['one_way_height']}px",'LIT' in w['verdict'])
    pg.evaluate("ws_x.fillStyle='#e9e4da';ws_x.fillRect(700,80,520,600);readWires()"); chk('KNOWN-BAD wire: erase the tall wire and the reader goes DEAD','DEAD' in pg.evaluate('window.wires.verdict')); pg.close()
    pg=page('sandbottle-finer-sand','sand'); s=pg.evaluate('window.sand')
    chk(f"sand: the coarse bottle's sand starts {s['slump']}px lower",'LIT' in s['verdict'])
    pg.evaluate("sb_x.fillStyle='#2a211b';sb_x.fillRect(960,150,120,200);readSand()"); chk('KNOWN-BAD sand: darken the fine bottle\'s top and the reader goes DEAD','DEAD' in pg.evaluate('window.sand.verdict')); pg.close()
    pg=page('stringart-who-pulled-the-thread','threads','#20261221'); t=pg.evaluate('window.threads')
    chk(f"string art: gold {t['gold']} > 2 x teal {t['teal']}",'LIT' in t['verdict'])
    pg.evaluate("c.fillStyle='rgb(40,200,190)';c.fillRect(320,90,760,760);readThreads(700,470,380)"); chk('KNOWN-BAD string art: paint the board teal and the reader goes DEAD','DEAD' in pg.evaluate('window.threads.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
