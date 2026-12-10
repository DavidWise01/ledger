# origami · Miura crease pattern: at every interior crossing, read on a ring of the finished pixels: Kawasaki, Maekawa and Big-Little-Big
import sys,os
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/origami-miura-creases.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1100,'height':1000}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1970));pg.wait_for_function('window.origami',timeout=60000);m=pg.evaluate('window.origami');print('   ',m)
    chk('every interior crossing: Kawasaki within 1.5 deg, Maekawa |M-V|=2, Big-Little-Big',m['ok'] and m['mae']==m['n'] and m['blb']==m['n'])
    ok=[];kk=[];km=[];kr=[]
    for k in range(1,31):
        pg.goto(U(k));pg.wait_for_function('window.origami',timeout=60000);ok.append(pg.evaluate('window.origami.ok'))
        a=pg.evaluate('knownBadBend()');c=pg.evaluate('knownBadFlip()');r=pg.evaluate('knownBadRows()')
        kk.append(sorted(a['kawasaki'])==sorted(a['ends']) and not a['maekawa']);km.append(sorted(c['maekawa'])==sorted(c['ends']) and not c['kawasaki'])
        kr.append(r['kawasakiOk'] and r['maekawaOk'] and r['blbFail']==r['n'])
    chk(f'30 more sheets, every crossing folds flat locally ({sum(ok)}/30)',all(ok))
    chk(f'KNOWN-BAD: one zigzag piece bent 6 deg fails Kawasaki at exactly its two ends, Maekawa untouched ({sum(kk)}/30)',all(kk))
    chk(f'KNOWN-BAD: one row piece inked the wrong way fails Maekawa at exactly its two ends, Kawasaki untouched ({sum(km)}/30)',all(km))
    chk(f'KNOWN-BAD: every row one colour (my first draft) passes Kawasaki AND Maekawa and fails Big-Little-Big at every crossing ({sum(kr)}/30)',all(kr))
    pg.goto(U(1970));pg.wait_for_function('window.origami',timeout=60000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.goto(U(1970));pg.wait_for_function('window.origami',timeout=60000)
    chk('same seed -> identical picture',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.evaluate('knownBadRows()');chk('restored after the known-bad',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    pg.click('#again');pg.wait_for_function('window.origami.seed!==1970',timeout=60000)
    chk('KNOWN-BAD: a new seed -> a different picture',pg.evaluate("document.getElementById('c').toDataURL()")!=a1)
    chk('ELI5 present',len(pg.inner_text('.eli5'))>1200)
    chk('story present',len(pg.inner_text('.story'))>800)
    pg.goto(U(1970));pg.wait_for_function('window.origami2',timeout=60000);o2=pg.evaluate('window.origami2');print('    v0+1',o2)
    chk('v0+1 the whole sheet folded by reflections across fitted crease lines: every panel derived two ways agrees within 3 px',o2['ok'])
    okf=[];kbf=[]
    for k in range(1,21):
        pg.goto(U(k));pg.wait_for_function('window.origami2',timeout=60000);okf.append(pg.evaluate('window.origami2.ok'));kbf.append(pg.evaluate('knownBadBendFold().caught'))
    chk(f'v0+1 20 more sheets fold flat as one piece ({sum(okf)}/20)',all(okf))
    chk(f'KNOWN-BAD: one interior zigzag bent 6 deg breaks the folded sheet ({sum(kbf)}/20)',all(kbf))
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>1000)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
