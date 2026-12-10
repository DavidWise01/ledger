# wayang shadow play · rod shadows on the finished screen; long/short gap ratio against φ; the order balanced; the order read equals the order drawn
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/wayang-golden-shadow.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1200,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1984));pg.wait_for_function('window.shadow',timeout=60000);m=pg.evaluate('window.shadow');print('   ',m)
    chk('the shelf night: 41 shadows, long ÷ short within 0.5% of φ, balanced, and the order read is the order drawn',m['ok'] and m['n']==41 and m['match'])
    ok=[];ka=[];kr=[]
    for k in range(1,11):
        pg.goto(U(k));pg.wait_for_function('window.shadow',timeout=60000);ok.append(pg.evaluate('window.shadow.ok'));ka.append(pg.evaluate('knownBadSlope().caught'));kr.append(pg.evaluate('knownBadShuffle().caught'))
    chk(f'10 more nights, every one a golden shadow ({sum(ok)}/10)',all(ok))
    chk(f'KNOWN-BAD: the line tilted at 3/5 is caught ({sum(ka)}/10)',all(ka))
    chk(f'KNOWN-BAD: the same gaps in shuffled order are caught ({sum(kr)}/10)',all(kr))
    pg.goto(U(1984));pg.wait_for_function('window.shadow',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()");pg.evaluate('knownBadSlope()')
    chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
