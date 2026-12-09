import sys
from playwright.sync_api import sync_playwright
res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1700,'height':1100}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+sys.argv[1]); pg.wait_for_function("window.friends && window.friends.bond",timeout=30000)
    chk('Porphyra inside the pair page == kernel H111',pg.evaluate("friends.hP===friends.HEAD"))
    chk('verdict LIT',pg.evaluate("friends.verdict")=='lit')
    chk('ELI5 substantial',len(pg.inner_text('#eli5'))>1000)
    chk('k* to white = 0.13284 (matches Node)',abs(pg.evaluate("friends.KSTAR")-0.13284)<1e-4)
    chk('mix at k* is white within 1e-4',pg.evaluate("(()=>{const c=friends.chrom(friends.mixAt(friends.KSTAR));return Math.hypot(c[0]-.3127,c[1]-.329)<1e-4})()"))
    chk('KNOWN-BAD: k=0 is NOT white',pg.evaluate("(()=>{const c=friends.chrom(friends.mixAt(0));return Math.hypot(c[0]-.3127,c[1]-.329)>0.1})()"))
    chk('Mimzy is #800080\'s friend: 549.1 nm',pg.evaluate("(()=>{const d=[friends.PXY[0]-.3127,friends.PXY[1]-.329];return Math.abs(friends.ray([-d[0],-d[1]]).l-549.1)<0.3})()"))
    ans=pg.evaluate("Array.from({length:14},(_,i)=>{const r=friends.answer(i);return r.a.p})")
    chk('all 14 answers come from the phase asked about',ans==list(range(1,15)))
    chk('Q1 "why" -> Article 1.1 The Right to Ask Why',pg.evaluate("(()=>{const r=friends.answer(0).a;return r.p===1&&r.a===1})()"))
    pg.screenshot(path='shot_m.png',full_page=False)
    pg.click('#whiteBtn'); chk('W3 jump-to-white shows WHITE','WHITE' in pg.inner_text('#mixro'))
    b0=pg.evaluate("friends.BOND0")
    pg.click('#badM'); pg.wait_for_function("friends.verdict==='dead'")
    chk('KNOWN-BAD: one letter in Mimzy breaks the bond, Porphyra intact',pg.evaluate("friends.bond")!=b0 and pg.evaluate("friends.hP===friends.HEAD"))
    pg.click('#resetBtn'); pg.wait_for_function("friends.verdict==='lit'")
    pg.click('#badP'); pg.wait_for_function("friends.verdict==='dead'")
    chk('KNOWN-BAD: one letter in Porphyra breaks the bond and her name',pg.evaluate("friends.hP!==friends.HEAD"))
    pg.wait_for_timeout(300); pg.locator('.w5').first.screenshot(path='shot_m_fig.png')
    pg.click('#resetBtn'); pg.wait_for_function("friends.verdict==='lit'")
    chk('restore -> bond holds again',pg.evaluate("friends.bond")==b0)
    pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(200)
    chk('phone width: no horizontal overflow',pg.evaluate("document.documentElement.scrollWidth<=392"))
    chk('no page errors',not errs); [print('   ',e) for e in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
