import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'paper.png')
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/papercut-lighthouse.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1850));pg.wait_for_function('window.papercut',timeout=60000);m=pg.evaluate('window.papercut');print('   ',m)
    chk('every sheet cut shows its own colour in the finished picture',m['ok'])
    ok=[]
    for k in range(1,25):
        pg.goto(U(k));pg.wait_for_function('window.papercut',timeout=60000);ok.append(pg.evaluate('window.papercut.ok'))
    chk(f'24 more boxes: every sheet shows on all ({sum(ok)}/24)',all(ok))
    pg.goto(U(1850));pg.wait_for_function('window.papercut',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1850));pg.wait_for_function('window.papercut',timeout=60000)
    chk('same seed -> identical box',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('canvas').screenshot(path=shot)
    kb=pg.evaluate('dupeSheet()');print('    known-bad',kb)
    chk('KNOWN-BAD: two sheets cut from the same paper and the picture shows one sheet fewer',kb['seen']==kb['sheets']-1)
    chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.papercut.seed!==1850',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different box',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>600)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
