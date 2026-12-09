import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/knotwork-mailbox.html?seed=42');pg.wait_for_function('window.knotwork')
    k=pg.evaluate('window.knotwork');print('   ',k)
    chk('one cord: gcd(twists, laps) = 1',k['onecord'])
    chk('every crossing strictly over/under alternating (0 out)',k['bad']==0 and k['crossings']>20)
    a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(f'file://{d}/knotwork-mailbox.html?seed=42');pg.wait_for_function('window.knotwork')
    chk('same seed -> identical weave',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path='/tmp/knot.png')
    bads=[]
    for s in range(1,31):
        pg.goto(f'file://{d}/knotwork-mailbox.html?seed={s}');pg.wait_for_function('window.knotwork')
        k=pg.evaluate('window.knotwork');bads.append(k['bad'])
    chk(f'30 seeds: alternation holds on all ({sum(1 for v in bads if v==0)}/30)',all(v==0 for v in bads))
    pg.click('#again');chk('KNOWN-BAD: a new seed -> a different weave',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    kb=pg.evaluate("(()=>{const c=cord(framePath(700,455,7,1500),3,59,28);return [crossings(c).bad,crossings(c,true).bad]})()")
    chk(f'KNOWN-BAD: one crossing flipped -> checker reports it ({kb})',kb==[0,1])
    chk('ELI5 present',len(pg.inner_text('.eli5'))>500)
    chk('no page errors',not errs);[print('   ',e) for e in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
