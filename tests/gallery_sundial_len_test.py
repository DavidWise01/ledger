# garden sundial v0+1 · the shadow's reach against the planned sun, the season solved back from it; a wrong season and a southern dial
import sys
from playwright.sync_api import sync_playwright
d=sys.argv[1];res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
U=lambda s:f'file://{d}/sundial-verdigris-garden.html?seed={s}'
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1000,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U(1652));pg.wait_for_function('window.sundial2',timeout=120000);m=pg.evaluate('window.sundial2');print('   ',m)
    chk('the shadow reaches within 3 px of where the planned sun puts it',m['measurable'] and m['ok'])
    ok=[];dec=[];ks=[];kh=[];meas=0
    for k in range(1,41):
        pg.goto(U(k));pg.wait_for_function('window.sundial2',timeout=120000);r=pg.evaluate('window.sundial2');ok.append(r['ok'])
        if r['measurable']:meas+=1;dec.append(abs(r['decEst']-r['dec'])<=1)
        s=pg.evaluate('knownBadSeason()');(ks.append(s['caught']) if s['caught'] is not None else None);kh.append(pg.evaluate('knownBadSouth().shadowCaught'))
    chk(f'40 more afternoons: every measurable shadow as long as its day ({sum(ok)}/40, {meas} measurable)',all(ok) and meas>=30)
    chk(f'the season solved back from the reach within 1° ({sum(dec)}/{len(dec)})',all(dec))
    chk(f'KNOWN-BAD: a shadow for a date three months off is caught ({sum(ks)}/{len(ks)})',all(ks) and len(ks)>=30)
    chk(f'KNOWN-BAD: a southern dial read as northern is caught by its shadow ({sum(kh)}/40)',all(kh))
    pg.goto(U(1652));pg.wait_for_function('window.sundial2',timeout=120000);a1=pg.evaluate("document.getElementById('c').toDataURL()")
    pg.evaluate('knownBadSeason()');pg.evaluate('knownBadSouth()');chk('restored after the known-bads',pg.evaluate("document.getElementById('c').toDataURL()")==a1)
    chk('v0+1 ELI5 present',len(pg.inner_text('#eli5b'))>600)
    chk('no page errors',not errs);[print('   ',x) for x in errs]
    b.close()
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD");sys.exit(0 if all(res) else 1)
