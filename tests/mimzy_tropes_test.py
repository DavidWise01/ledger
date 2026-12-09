import sys
from playwright.sync_api import sync_playwright
res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1500,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+sys.argv[1]); pg.wait_for_function("window.tropes && window.tropes.state==='lit'",timeout=30000)
    chk('v0+2 still intact: bond LIT, Porphyra = H111',pg.evaluate("friends.verdict==='lit' && friends.hP===friends.HEAD"))
    chk('12 tropes in the table',pg.locator('#ttab tr.tr').count()==12)
    chk('v0+3 ELI5 substantial',len(pg.inner_text('#v03 .eli5'))>900)
    s0=pg.evaluate("tropes.stamps"); chk('clean: no DEAD except the physics flag (#2)',[i for i,s in enumerate(s0) if s=='DEAD']==[1])
    chk('page states the film character is not drawn','is not drawn on this page' in pg.inner_text('#v03'))
    pg.click('#spill'); pg.wait_for_function("tropes.state==='dead'",timeout=20000)
    s1=pg.evaluate("tropes.stamps"); chk('KNOWN-BAD spill: tropes 3, 4, 10 go DEAD',[i+1 for i,s in enumerate(s1) if s=='DEAD']==[2,3,4,10])
    pg.locator('#v03 .w5').screenshot(path='shot_v03.png')
    pg.click('#clean'); pg.wait_for_function("tropes.state==='lit'",timeout=20000)
    chk('clean sample: back to LIT',pg.evaluate("tropes.stamps")==s0)
    pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(200)
    chk('phone width: no overflow',pg.evaluate("document.documentElement.scrollWidth<=392"))
    chk('no page errors',not errs); [print('   ',e) for e in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
