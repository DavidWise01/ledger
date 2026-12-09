import sys
from playwright.sync_api import sync_playwright
res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1700,'height':1100}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+sys.argv[1]); pg.wait_for_function("window.porphyra && window.porphyra.name",timeout=30000)
    H=pg.evaluate("porphyra.HEAD")
    chk('true name == kernel H111',pg.evaluate("porphyra.name")==H)
    chk('verdict LIT',pg.evaluate("porphyra.verdict")=='lit')
    chk('ELI5 substantial (>1000 chars)',len(pg.inner_text('#eli5'))>1000)
    chk('ask "who owns what I make" -> an Ownership article (phase 2)',pg.evaluate("porphyra.ask('who owns what I make')").startswith('2.'))
    chk('KNOWN-BAD ask "zzqx" -> falls back to 1.3',pg.evaluate("porphyra.ask('zzqx')")=='1.3')
    chk('purple #800080 point has no dominant wavelength',pg.evaluate("(()=>{const r=porphyra.describe([0.3209,0.1542]);return !r.dom && Math.abs(r.comp.l-549.1)<0.5})()"))
    chk('KNOWN-BAD: red point DOES have one (611 nm)',pg.evaluate("Math.abs(porphyra.describe([0.6401,0.33]).dom.l-611)<0.5"))
    chk('W3 readout says non-spectral at t=0.5','non-spectral' in pg.inner_text('#mixro'))
    pg.screenshot(path='shot_full.png',full_page=True)
    pg.fill('#k','30'); pg.dispatch_event('#k','input'); pg.click('#badBtn')
    pg.wait_for_function("porphyra.verdict==='dead'",timeout=20000)
    chk('KNOWN-BAD tamper at 4.8 -> DEAD, name changed',pg.evaluate("porphyra.name")!=H)
    pg.wait_for_timeout(300); pg.locator('.w5').screenshot(path='shot_fig_dead.png')
    pg.click('#resetBtn'); pg.wait_for_function("porphyra.verdict==='lit'")
    chk('restore -> LIT',pg.evaluate("porphyra.name")==H)
    pg.set_viewport_size({'width':390,'height':844}); pg.wait_for_timeout(200)
    chk('phone width: no horizontal overflow',pg.evaluate("document.documentElement.scrollWidth<=392"))
    chk('no page errors',not errs); [print('   ',e) for e in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
