# Three more older pages now read their own finished pixels (v0+45), each with a seed and a KNOWN-BAD:
# marbled (stirring makes no ink: mean colour unchanged), quilling (one core colour on each side), satin (red core left,
# blue right, gold up the middle).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig):
        pg=b.new_page(viewport={'width':1400,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html?seed=20261221'); pg.wait_for_function('window.'+sig,timeout=120000); return pg
    pg=page('marbled-two-stones','marble'); o=pg.evaluate('window.marble'); chk(f"marbled: mean colour shifted {o['max_shift']} levels",'LIT' in o['verdict'])
    pg.evaluate("marbleCtx.fillStyle='rgb(255,0,0)';marbleCtx.fillRect(0,0,240,330);readInk()"); chk('KNOWN-BAD marbled: new ink poured in turns the reader DEAD','DEAD' in pg.evaluate('window.marble.verdict')); pg.close()
    pg=page('quilling-ring-cut-in-half','quill'); o=pg.evaluate('window.quill'); chk(f"quilling: left {o['left']} right {o['right']}",'LIT' in o['verdict'])
    pg.evaluate("quillCtx.drawImage(quillCtx.canvas,500,0,500,660,0,0,500,660);readCoils()"); chk('KNOWN-BAD quilling: the right coil copied onto the left turns the reader DEAD','DEAD' in pg.evaluate('window.quill.verdict')); pg.close()
    pg=page('satin-three-passes','satin'); o=pg.evaluate('window.satin'); chk(f"satin: warm {o['warm']} cool {o['cool']} gold {o['gold_rows']}",'LIT' in o['verdict'])
    pg.evaluate("satinCtx.fillStyle='#e6dcc8';satinCtx.fillRect(440,100,20,700);readSatin()"); chk('KNOWN-BAD satin: unpick the gold line and the reader goes DEAD','DEAD' in pg.evaluate('window.satin.verdict')); pg.close()
    pg=page('satin-three-passes','satin'); a=pg.evaluate('JSON.stringify(window.satin)'); pg.close(); pg=page('satin-three-passes','satin'); chk('satin: same seed -> same reading',pg.evaluate('JSON.stringify(window.satin)')==a); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
