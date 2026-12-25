# Picture 130 (copperplate engraving): six sanguine rims read their values within 0.002 (16.1 + radius/400) on fresh proofs.
# KNOWN-BAD: the odd centred-and-split rim drawn as wide as the odd centred one is caught.
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; pg=b.new_page(viewport={'width':1100,'height':1000}); pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(f'file://{d}/engraving-centring.html'); pg.wait_for_function('window.proofRead',timeout=120000)
    for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 4):
        if k: pg.click('#re')
        o=pg.evaluate('window.proofRead'); chk(f"proof {k+1}: {o['readings']}",'LIT' in o['verdict'])
    pg.evaluate("{const P=window.proofData,keep=P[5].v;P[5].v=P[4].v;document.getElementById('re').click();P[5].v=keep;readProof()}")
    chk('KNOWN-BAD: the odd split rim drawn as wide as the odd centred one is caught (DEAD)','DEAD' in pg.evaluate('window.proofRead.verdict'))
    chk('no page errors',not errs); [print('   ',e) for e in errs]; b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
