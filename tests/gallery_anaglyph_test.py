# anaglyph · the evening ferry: each object's red-to-cyan gap read off the finished pixels must equal the depth it was given
import sys,os
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/anaglyph-lake-ferry.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1953));pg.wait_for_function('window.anaglyph',timeout=60000);m=pg.evaluate('window.anaglyph');print('   ',m)
    chk('every probed object (mountains behind, boathouse, ferry, post in front) sits at its depth within 0.5 px',m['ok'] and m['n']>=6)
    chk('depth order on the paint: mountains behind the page, post furthest out',[r for r in m['rows'] if r[0]=='far mountains'][0][2]<0<[r for r in m['rows'] if r[0]=='pier post'][0][2])
    ok=[];kb=[]
    for k in range(1,31):
        pg.goto(U(k));pg.wait_for_function('window.anaglyph',timeout=60000);ok.append(pg.evaluate('window.anaglyph.ok'));kb.append(set(pg.evaluate('knownBadFlip().wrong'))=={'ferry cabin','ferry hull'})
    chk(f'30 more evenings, every gap right ({sum(ok)}/30)',all(ok))
    chk(f'KNOWN-BAD: the ferry drawn with its depth flipped is caught at the ferry and only there ({sum(kb)}/30)',all(kb))
    pg.goto(U(1953));pg.wait_for_function('window.anaglyph',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1953));pg.wait_for_function('window.anaglyph',timeout=60000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBadFlip()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.anaglyph.seed!==1953',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1000)
    chk('story present',len(pg.inner_text('.story'))>800)
    pg.goto(U(1953));pg.wait_for_function('window.anaglyph2',timeout=60000);h=pg.evaluate('window.anaglyph2');print('    v0+1',h)
    chk('v0+1 the near hills probed on their sloping tops: every layer with an edge (5 of 5) at its depth within 0.5 px',h['all'] and h['layers']==5)
    okh=[];kbh=[]
    for k in range(1,21):
        pg.goto(U(k));pg.wait_for_function('window.anaglyph2',timeout=60000);okh.append(pg.evaluate('window.anaglyph2.all'));r=pg.evaluate('knownBadHills()');kbh.append(r['hillsCaught'] and not r['othersWrong'])
    chk(f'v0+1 20 more evenings, hills included ({sum(okh)}/20)',all(okh))
    chk(f'KNOWN-BAD: the hills DRAWN with their depth flipped (the reader still expecting the true depth) are caught, and no other layer is blamed ({sum(kbh)}/20)',all(kbh))
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
