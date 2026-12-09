import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'seal.png')
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/cylinder-seal-river-road.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1200,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(2350));pg.wait_for_function('window.seal',timeout=60000)
    s=pg.evaluate('window.seal');print('   ',s)
    chk('the repeat measured in the clay pixels equals the carved circumference (±1 px)',abs(s['lag']-s['P'])<=1)
    chk('the repeat is strong (correlation > 0.9)',s['peak']>.9)
    ok=[]
    for k in range(1,13):
        pg.goto(U(k));pg.wait_for_function('window.seal',timeout=60000);v=pg.evaluate('window.seal');ok.append(v['ok'] and v['peak']>.9)
    chk(f'12 more seals: stride read back right on all ({sum(ok)}/12)',all(ok))
    pg.goto(U(2350));pg.wait_for_function('window.seal',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(2350));pg.wait_for_function('window.seal',timeout=60000)
    chk('same seed -> identical clay',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    h=pg.evaluate('handDrawn()');print('    known-bad',h)
    chk(f"KNOWN-BAD: five hand-drawn copies instead of one rolled seal -> no strong repeat at the circumference ({h['atP']})",h['atP']<.7)
    chk('restored after the known-bad: same clay as before',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.seal.seed!==2350',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different seal',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>600)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
