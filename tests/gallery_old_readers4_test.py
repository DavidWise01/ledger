# Three more older pages read their own finished pixels (v0+46), each with a KNOWN-BAD:
# linocut (two inks, red and black, on bare paper), tangram (the seven pieces tile the solved square with no paper
# showing), origami ring (paper all the way round: the ring is closed; a seed added).
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(f,sig,q):
        pg=b.new_page(viewport={'width':1400,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'file://{d}/{f}.html{q}'); pg.wait_for_function('window.'+sig,timeout=60000); return pg
    pg=page('linocut-radio','linoInks','?seed=20261221'); o=pg.evaluate('window.linoInks'); chk(f"linocut: red {o['red']}, black {o['black']}, paper {o['paper']}",'LIT' in o['verdict'])
    pg.evaluate("{const g=document.getElementById('c').getContext('2d'),im=g.getImageData(0,0,1600,1200),D=im.data;for(let i=0;i<D.length;i+=4)if(D[i]>D[i+1]+60&&D[i]>D[i+2]+60){D[i]=238;D[i+1]=228;D[i+2]=206}g.putImageData(im,0,0);readInks()}")
    chk('KNOWN-BAD linocut: lift the red block off and the reader goes DEAD','DEAD' in pg.evaluate('window.linoInks.verdict')); pg.close()
    pg=page('tangram-just-right','tangram','#20261221'); o=pg.evaluate('window.tangram'); chk(f"tangram: {o['pieces_seen']}/7 pieces, paper {o['paper_share']}",'LIT' in o['verdict'])
    pg.evaluate("{const g=document.getElementById('cv').getContext('2d');g.fillStyle='#f2ebd9';g.beginPath();g.moveTo(1130,700);g.lineTo(1290,700);g.lineTo(1210,780);g.closePath();g.fill();readTangram(['#d1453a','#f2a32a','#33809a','#5c9a55','#8c4c8c','#263e6e','#e27272'])}")
    chk('KNOWN-BAD tangram: a missing piece turns the reader DEAD','DEAD' in pg.evaluate('window.tangram.verdict')); pg.close()
    pg=page('origami-ring-of-water','ring','?seed=20261221'); o=pg.evaluate('window.ring'); chk(f"origami: paper on {o['closed_share']} of the ring ({o['units']} units)",'LIT' in o['verdict'])
    pg.evaluate("{const g=ringCtx;g.fillStyle='#f4efe2';for(let k=0;k<30;k++){const[x,y]=ringP(k/360*6.2832,1.2);g.fillRect(x-14,y-14,28,28)}readRing()}")
    chk('KNOWN-BAD origami: cut a gap in the ring and the reader goes DEAD','DEAD' in pg.evaluate('window.ring.verdict')); pg.close()
    a=page('origami-ring-of-water','ring','?seed=20261221').evaluate('window.ring.units'); bb=page('origami-ring-of-water','ring','?seed=20261221').evaluate('window.ring.units'); chk('origami: same seed -> same number of units',a==bb)
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
