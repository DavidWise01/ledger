# LONG-PATH GATE (v0+68). CI's renderer twice drew a long canvas path only partway when it was stroked under a shadow
# blur (the oscilloscope's 10000-point traces) or as a wide ribbon round a whole cord (the knotwork), and the pages'
# own readers read DEAD. Both are now stroked in pieces. This gate loads every gallery page with its 2D path calls
# counted and FAILS on any path of 5000+ points drawn under a shadow blur or a filter. Long plain paths are listed;
# the spirograph's (6001 points, translucent, multiplied) is known and left whole: in pieces its overlaps would
# darken twice. KNOWN-BAD: the oscilloscope as it stood before v0+67 must fail the gate.
import sys, os, subprocess, json, tempfile
D=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__)); TOOL=os.path.join(HERE,'..','tools','long_paths.py')
KNOWN={'spirograph-kitchen-table.html':'6001-point curves, no blur; translucent under multiply, so pieces would darken their own overlaps'}
res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
def scan(d):
    subprocess.run([sys.executable,TOOL,d,'5000'],check=True,capture_output=True); return json.load(open('/tmp/long_paths.json'))
out=scan(D)
blur=[f for f,v in out.items() if v.get('blurMax',0)>=5000]; plain=[f for f,v in out.items() if v.get('max',0)>=5000 and f not in blur]
chk(f'{len(out)} pages: no path of 5000+ points drawn under blur or a filter {blur or ""}',not blur)
chk(f'long plain paths are only the known ones: {plain}',all(f in KNOWN for f in plain))
kb=tempfile.mkdtemp(); old=open(os.path.join(HERE,'fixtures','oscilloscope-before-v0-67.html')).read()   # kept as a fixture: CI checks out no history
open(os.path.join(kb,'oscilloscope-old.html'),'w').write(old); o=scan(kb)
chk(f"KNOWN-BAD: the oscilloscope before v0+67 fails the gate ({o.get('oscilloscope-old.html',{}).get('blurMax')} points under blur)",o.get('oscilloscope-old.html',{}).get('blurMax',0)>=5000)
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
