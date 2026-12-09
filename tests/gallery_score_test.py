import sys,os,tempfile
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[];shot=os.path.join(tempfile.gettempdir(),'score.png')
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/score-copyists-air.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1843));pg.wait_for_function('window.score',timeout=60000);m=pg.evaluate('window.score');print('   ',m)
    chk('every one of 64 notes read from the finished page sits exactly on its step of the staff',m['ok'] and m['n']==64)
    ok=[]
    for k in range(1,25):
        pg.goto(U(k));pg.wait_for_function('window.score',timeout=60000);ok.append(pg.evaluate('window.score.ok'))
    chk(f'24 more airs: every note in place ({sum(ok)}/24)',all(ok))
    pg.goto(U(1843));pg.wait_for_function('window.score',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1843));pg.wait_for_function('window.score',timeout=60000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.locator('#c').screenshot(path=shot)
    kb=pg.evaluate('wrongNote(20)');print('    known-bad',kb['right'],kb['wrong'])
    chk('KNOWN-BAD: note 21 engraved a step too high is caught, and only note 21',kb['wrong']==[20])
    chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.score.seed!==1843',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>600)
    chk('story present',len(pg.inner_text('.story'))>800)
    pg.goto(U(1843));pg.wait_for_function('window.score2',timeout=60000);s2=pg.evaluate('window.score2');print('    v0+1',{k:v for k,v in s2.items() if k not in('lines','nums')})
    chk('v0+1 the Engine Hymns air: 42/42 notes, heights and sharps, read back to their cards\' line counts',s2['ok'] and s2['n']==42 and s2['sharps']>0)
    eng=b.new_page();eng.goto('file://'+os.path.join(d,'..','engine','index.html'));eng.wait_for_function('window.engine3',timeout=60000)
    el=eng.evaluate('C.map(k=>parseInt(k.slice(6,11).join(""),2))');en=eng.evaluate('C.map(k=>parseInt(k.slice(0,6).join(""),2))');eng.close()
    chk('v0+1 the same tune: the score\'s cards match the Engine Hymns page card for card',el==s2['lines'] and en==s2['nums'])
    k2=pg.evaluate('sharpKB(17)');print('    known-bad',k2['right'],k2['wrong'])
    chk('KNOWN-BAD: card 18 engraved a semitone sharp is caught from its sharp sign, and only card 18',k2['wrong']==[18])
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>800)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
