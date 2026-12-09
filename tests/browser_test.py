import os, tempfile
import sys, asyncio
from playwright.sync_api import sync_playwright
url='file://'+sys.argv[1]; res=[]
def chk(name,cond): res.append(cond); print(('  LIT  ' if cond else '  DEAD ')+name)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url); pg.wait_for_function("window.ledger && window.ledger.head",timeout=20000)
    head=pg.evaluate("window.ledger.HEAD")
    chk('browser H111 == kernel HEAD', pg.evaluate("window.ledger.head")==head)
    chk('verdict LIT', pg.evaluate("window.ledger.verdict")=='lit')
    chk('ELI5 present and substantial', len(pg.inner_text('#eli5'))>900)
    chk('phase table flags phase 1 only', pg.locator('#phases tr.flag').count()==1)
    chk('duplicate shown: Anti-Enclosure 2.6 and 10.7', '2.6 and 10.7' in pg.inner_text('#dups'))
    pg.screenshot(path=os.path.join(tempfile.gettempdir(),'shot_clean.png'),full_page=False)
    pg.fill('#k','40'); pg.dispatch_event('#k','input'); pg.click('#badBtn')
    pg.wait_for_function("window.ledger.head && window.ledger.verdict==='dead'",timeout=20000)
    chk('KNOWN-BAD: one letter in Article 6.2 -> DEAD', pg.evaluate("window.ledger.head")!=head)
    pg.locator('.panel').first.screenshot(path=os.path.join(tempfile.gettempdir(),'shot_bad.png'))
    pg.click('#resetBtn'); pg.wait_for_function("window.ledger.head && window.ledger.verdict==='lit'",timeout=20000)
    chk('restore -> LIT again', pg.evaluate("window.ledger.head")==head)
    chk('no page errors', not errs); [print('   ',e) for e in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
