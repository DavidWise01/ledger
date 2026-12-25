# v0+73: a new picture's test must not take a name an older test already has. Twice (v0+71 gallery_mosaic_test.py,
# v0+72 gallery_engraving_test.py) a new test was written over an older one of the same name; the deal check caught it only
# because ci_steps.txt then listed the name twice. This checks it directly, against origin/main:
#   1. a test file that exists on main and is changed here must still open at least one of the pages it opened on main
#      (a rewrite that opens only other pages is a different test under a reused name);
#   2. tests/ci_steps.txt must not list the same command twice.
# KNOWN-BADS: both real near-misses (main's file against the new picture's test). REVERSE CONTROL: v0+71's real edit to an
# old test (gallery_old_readers23_test.py gained a reverse control) must pass.
import os, re, subprocess, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def pages(src): return set(re.findall(r"([a-z0-9][a-z0-9-]+)\.html",src))|set(re.findall(r"page\('([a-z0-9-]+)'",src))
def reused(old,new): return bool(pages(old)) and not (pages(old)&pages(new))
def dup_steps(txt):
    seen=set(); d=[]
    for l in txt.splitlines():
        if '\t' not in l: continue
        c=l.split('\t',1)[1].strip()
        if c in seen: d.append(c)
        seen.add(c)
    return d
def git(*a): return subprocess.run(['git','-C',ROOT,*a],capture_output=True,text=True)
def at(rev,path): r=git('show',f'{rev}:{path}'); return r.stdout if r.returncode==0 else None
res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
# self-tests from the record
FX=os.path.join(ROOT,'tests','fixtures','test_names'); fx=lambda n:open(os.path.join(FX,n+'.txt')).read()   # copies of the real files (CI clones shallow)
eng_main,eng_new,mos_main,mos_new,prev23,old23=[fx(n) for n in ('engraving_on_main','engraving_new','mosaic_on_main','mosaic_new','old23_before','old23_after')]
if True:
    chk('KNOWN-BAD: v0+72 engraving near-miss (the new picture\'s test written over gallery_engraving_test.py) is caught',reused(eng_main,eng_new))
    chk('KNOWN-BAD: v0+71 mosaic near-miss (written over gallery_mosaic_test.py) is caught',reused(mos_main,mos_new))
chk('REVERSE CONTROL: a real edit to an old test (gallery_old_readers23_test.py, v0+71) passes',not reused(prev23,old23))
chk('KNOWN-BAD: a ci_steps list naming one test twice is caught',dup_steps('3\tpython a.py\n30\tpython a.py\n')==['python a.py'])
# the tree against origin/main
base='origin/main'
if git('rev-parse','--verify',base).returncode==0:
    bad=[]
    for p in sorted(os.listdir(os.path.join(ROOT,'tests'))):
        if not p.endswith('_test.py'): continue
        o=at(base,f'tests/{p}'); n=open(os.path.join(ROOT,'tests',p)).read()
        if o is not None and o!=n and reused(o,n): bad.append(p)
    chk(f'no test file on main was rewritten to open only other pages ({", ".join(bad) or "none"})',not bad)
    d=dup_steps(open(os.path.join(ROOT,'tests','ci_steps.txt')).read()); chk(f'ci_steps.txt names each test once ({", ".join(d) or "no repeats"})',not d)
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
