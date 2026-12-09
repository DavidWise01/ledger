import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'mosaic.png')
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/mosaic-heron.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(79));pg.wait_for_function('window.mosaic',timeout=60000);m=pg.evaluate('window.mosaic');print('   ',m)
    chk('patches fenced by grout, counted on the finished floor = tiles laid',m['ok'] and m['laid']>4000)
    ok=[]
    for k in range(1,25):
        pg.goto(U(k));pg.wait_for_function('window.mosaic',timeout=60000);ok.append(pg.evaluate('window.mosaic.ok'))
    chk(f'24 more floors: every tile counted ({sum(ok)}/24)',all(ok))
    pg.goto(U(79));pg.wait_for_function('window.mosaic',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(79));pg.wait_for_function('window.mosaic',timeout=60000)
    chk('same seed -> identical floor',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    kb=[pg.evaluate(f'fuseOne({k})') for k in (1500,3000,4200)];print('    known-bad',kb)
    chk('KNOWN-BAD: one tile pushed against its neighbour, three places tried: the count drops every time',all(k['counted']<k['laid'] for k in kb))
    chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.mosaic.seed!==79',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different floor',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>600)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
