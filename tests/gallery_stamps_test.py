# stamp album · perforations: every edge's gauge, measured from its holes on the finished pixels, must match the catalogue line under its stamp
import sys,os
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/stamp-album-perforations.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1840));pg.wait_for_function('window.stamps',timeout=60000);m=pg.evaluate('window.stamps');print('   ',m['worst'],m['edges'])
    chk('every edge of every stamp: gauge within 0.15 of its catalogue line (compound perforation per edge)',m['ok'])
    ok=[];kb=[]
    for k in range(1,31):
        pg.goto(U(k));pg.wait_for_function('window.stamps',timeout=60000);ok.append(pg.evaluate('window.stamps.ok'));r=pg.evaluate('knownBadEdge()');kb.append(r['wrong']==[f"{r['stamp']}:right"])
    chk(f'30 more album pages, every edge right ({sum(ok)}/30)',all(ok))
    chk(f'KNOWN-BAD: one right edge punched half a gauge finer is caught at that edge only ({sum(kb)}/30)',all(kb))
    pg.goto(U(1840));pg.wait_for_function('window.stamps',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1840));pg.wait_for_function('window.stamps',timeout=60000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBadEdge()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.stamps.seed!==1840',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
