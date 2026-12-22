# Three more older pages read their own finished pixels (v0+54), each with a KNOWN-BAD:
# pyrography (the sharp turns are burnt darker than the straight runs), jali (exactly one hole, near the top, lets in
# 1.4x or more the median's sky; every other hole within 12%), kintsugi (gold only where the bowl broke).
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
        pg=page('pyrography-the-steady-hand','pyroRead'); o=pg.evaluate('window.pyroRead'); chk(f"pyrography load {k+1}: turns {o['sharp_brightness']}, straights {o['flat_brightness']}",'LIT' in o['verdict']); pg.close()
    pg=page('pyrography-the-steady-hand','pyroRead')
    pg.evaluate("{g.drawImage(wood,0,0);g.strokeStyle='rgba(45,22,8,.55)';g.lineWidth=3;g.lineCap='round';for(const p of PY){g.beginPath();p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.stroke()}readPyro()}")
    chk('KNOWN-BAD pyrography: every line burnt at one even darkness is caught (DEAD)','DEAD' in pg.evaluate('window.pyroRead.verdict')); pg.close()
    for k in range(5):
        pg=page('jali-every-hole-not-the-average','jaliRead'); o=pg.evaluate('window.jaliRead'); chk(f"jali load {k+1}: wide {o['wide']}, others within {o['others_within']}",'LIT' in o['verdict']); pg.close()
    pg=page('jali-every-hole-not-the-average','jaliRead')
    pg.evaluate("{const h=holes[holes.length-1];g.fillStyle='#e8f0ff';g.beginPath();g.arc(h.cx,h.cy,48,0,7);g.fill();readJali()}")
    chk('KNOWN-BAD jali: a second hole widened at the bottom is caught (DEAD)','DEAD' in pg.evaluate('window.jaliRead.verdict')); pg.close()
    for k in range(3):
        pg=page('kintsugi-the-seam','seamRead'); o=pg.evaluate('window.seamRead'); chk(f"kintsugi load {k+1}: gold {o['gold_inside']} in, {o['gold_outside']} out",'LIT' in o['verdict']); pg.close()
    pg=page('kintsugi-the-seam','seamRead'); pg.evaluate("{const g=window.seamCtx;g.strokeStyle='#f2c450';g.lineWidth=5;for(let k=0;k<12;k++){g.beginPath();g.moveTo(40+k*90,60);g.lineTo(80+k*90,180);g.stroke()}readSeam()}")
    chk('KNOWN-BAD kintsugi: gold laid across the empty background is caught (DEAD)','DEAD' in pg.evaluate('window.seamRead.verdict')); pg.close()
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
