# marquetry Penrose table · wood patches between the stringing; each patch's corner angle from its pixel spread; sin(fat)/sin(thin) against φ; spread within each shape; count read = count laid
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/marquetry-penrose-table.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1974));pg.wait_for_function('window.marquetry',timeout=60000);m=pg.evaluate('window.marquetry');print('   ',m)
    chk('the shelf table: every piece found, φ within 0.5%, each shape within 0.7° spread',m['ok'] and m['n']==m['drawn'])
    ok=[];ka=[];kr=[]
    for k in range(1,11):
        pg.goto(U(k));pg.wait_for_function('window.marquetry',timeout=60000);ok.append(pg.evaluate('window.marquetry.ok'));ka.append(pg.evaluate('knownBad85().caught'));kr.append(pg.evaluate('knownBad40().caught'))
    chk(f'10 more tables, every one closed round ({sum(ok)}/10)',all(ok))
    chk(f'KNOWN-BAD: directions turned by 8/5 are caught ({sum(ka)}/10)',all(ka))
    chk(f'KNOWN-BAD: thin tiles cut at 40° are caught ({sum(kr)}/10)',all(kr))
    pg.goto(U(1974));pg.wait_for_function('window.marquetry',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()");pg.evaluate('knownBad85()')
    chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
