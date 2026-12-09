# The Engine Hymns (engine/index.html): the 42 temple hymns as poetical science. v0 cards, Mill, cloth, chain · v0+1 base-60 program, reading loom · v0+2 Bernoulli numbers, the chain as sound.
# usage: python tests/engine_hymns_test.py "$PWD/engine/index.html"
import sys
from playwright.sync_api import sync_playwright
f=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1800,'height':1100});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+f);pg.wait_for_function('window.engine',timeout=30000)
    e=pg.evaluate("({n:engine.n,v:engine.verses,t:engine.total,m:engine.mill(),l:engine.loom()})");print('   ',{k:v for k,v in e.items() if k!='l'},e['l']['right'],e['l']['bad'])
    chk('42 hymns, 42 couplets, 42 leaves in the folio',e['n']==42 and e['v']==42 and pg.locator('.leaf').count()==42)
    chk('the Mill ends at 500, and the last painted bar reads back 500',e['t']==500 and e['m']==500)
    chk('the cloth read back from its pixels: 42/42 cards decode, every one passes parity',e['l']['right']==42 and not e['l']['bad'])
    kb=pg.evaluate("engine.flip()");print('    known-bad',kb['right'],kb['bad'])
    chk('KNOWN-BAD: one hole punched wrong on card 18 is caught by its parity hole, read from the pixels',kb['bad']==[18] and kb['right']==41)
    chk('restored: the cloth reads 42/42 again',pg.evaluate("engine.loom().right")==42)
    chk('every couplet names its god (or says the tablet is broken)',pg.evaluate("""(()=>{const t=[...document.querySelectorAll('.leaf')].map(l=>l.innerText);return t.every((s,i)=>{const g=document.querySelectorAll('#tab tr')[i+1].children[1].innerText;return g==='broken'||s.includes(g.slice(0,4));});})()"""))
    chk('ELI5 present and substantial',len(pg.inner_text('#eli5'))>1400)
    chk('Mad Men ad present, labelled as ornament',pg.locator('.ad .tag').first.inner_text().lower().startswith('ornament'))
    e2=pg.evaluate("(()=>{const r=engine2.ones();return{n:r.n,w:r.w,read:engine2.readAll(),kb:engine2.dropKB()}})()");print('    v0+1',e2)
    chk('v0+1 the base-60 program: 8 carries counted from the paint, wedges read back as 8,20',e2['n']==8 and e2['w']=={'six':8,'one':20})
    chk('v0+1 the reading loom: all 42 cards read back from their lit holes',e2['read']==42)
    chk('KNOWN-BAD: forget the 4th carry and the wedges read 7,20 (440), 7 carries',e2['kb']['n']==7 and e2['kb']['w']=={'six':7,'one':20})
    chk('v0+1 ELI5 substantial',len(pg.inner_text('#eli5b'))>1200)
    e3=pg.evaluate("(async()=>({B:engine3.B(),bad:engine3.wrongB2(),bar:engine3.bbar(),sc:await engine3.score(),kb:await engine3.detuneKB()}))()");print('    v0+2',e3)
    chk('v0+2 Bernoulli B0..B14 exact, and her B7 (today B8) = -1/30',e3['B']==['1','-1/2','1/6','0','-1/30','0','1/42','0','-1/30','0','5/66','0','-691/2730','0','7/6'])
    chk('v0+2 the bar heights read back to the log values within 0.02',e3['bar']<.02)
    chk('KNOWN-BAD: the wrong binomial coefficient gives B2 = 0',e3['bad']=='0')
    chk('v0+2 the page listens to its own sound: 42/42 cards decoded from pitch alone',e3['sc']['right']==42)
    chk('KNOWN-BAD: card 18 a semitone sharp comes back wrong, and only card 18',e3['kb']['wrong']==[18])
    chk('v0+2 ELI5 substantial',len(pg.inner_text('#eli5c'))>1200)
    pass
    pg.set_viewport_size({'width':390,'height':844});pg.wait_for_timeout(300)
    chk('phone width: no overflow',pg.evaluate("document.documentElement.scrollWidth<=392"))
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
