# rain and neon · the puddle under the sign read against the sign, flipped and upright (rows free to shift 3 px); its brightness against the sign's
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/rain-neon-puddle.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1947));pg.wait_for_function('window.puddle',timeout=60000);m=pg.evaluate('window.puddle');print('   ',m)
    chk('the shelf night: the puddle is the sign flipped (≥ 0.8, beating upright by 0.15) and 0.3–0.65 as bright',m['ok'])
    ok=[];k1=[];k2=[]
    for k in range(1,13):
        pg.goto(U(k));pg.wait_for_function('window.puddle',timeout=60000);ok.append(pg.evaluate('window.puddle.ok'));k1.append(pg.evaluate('knownBadUpright().caught'));k2.append(pg.evaluate('knownBadBright().caught'))
    chk(f'12 more nights, every one a true reflection ({sum(ok)}/12)',all(ok))
    chk(f'KNOWN-BAD: the reflection pasted upright is caught ({sum(k1)}/12)',all(k1))
    chk(f'KNOWN-BAD: a puddle twice as bright as the sign is caught ({sum(k2)}/12)',all(k2))
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
