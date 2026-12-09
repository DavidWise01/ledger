import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'deco.png')
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/deco-lake-limited.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1934));pg.wait_for_function('window.deco',timeout=60000);c=pg.evaluate('window.deco');print('   ',c)
    chk('stripe edges counted on the finished poster = edges the painted wedges should show',c['ok'] and c['seen']>1000)
    ok=[]
    for k in range(1,25):
        pg.goto(U(k));pg.wait_for_function('window.deco',timeout=60000);ok.append(pg.evaluate('window.deco.ok'))
    chk(f'24 more posters: every sunburst counts true ({sum(ok)}/24)',all(ok))
    pg.goto(U(1934));pg.wait_for_function('window.deco',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1934));pg.wait_for_function('window.deco',timeout=60000)
    chk('same seed -> identical poster',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    kb=pg.evaluate('dropOne()');print('    known-bad',kb)
    chk(f"KNOWN-BAD: paint one wedge its neighbour's colour and the eye counts two edges fewer ({kb['changes']} vs {kb['expect']})",kb['changes']==kb['expect']-2)
    chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.deco.seed!==1934',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different poster',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>600)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
