# v0+74: no page may build random numbers with a multiply that overflows a double's 53 exact bits. s*1103515245 (s up to
# 2^31) needs ~61 bits; the low bits kept by &0x7fffffff are then garbage, and about 1 seed in 60 gives a stream 4+ standard
# deviations off even. That is what failed the oscilloscope page in CI (v0+67, v0+70, v0+73: misread as partial drawing).
# Checks: (1) no gallery page multiplies a variable by a large LCG constant outside Math.imul (comments excepted);
# (2) the exact form, emulated here, is balanced for the seed that the lossy form ruins.
# KNOWN-BAD: the lossy form on seed 253227654 gives 56% up-kicks over 10000 draws and must be flagged by (2)'s test.
import os, re, sys
G=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'gallery')
BIG=r'(1103515245|1664525|22695477|69069|48271|16807|2147483629)'
def code(src): return '\n'.join(l.split('//')[0] for l in src.splitlines())   # drop // comments (the correction notes quote the old form)
def lossy(src): return bool(re.search(r'[A-Za-z_)\]]\s*\*\s*'+BIG+r'\b',code(src)))
def up(seed,exact,n=10000):
    s=seed; c=0
    for _ in range(n):
        s=((s*1103515245)&0xffffffff if exact else int(float(s)*1103515245.0+12345.0)&0xffffffff)
        if exact: s=(s+12345)&0xffffffff
        s&=0x7fffffff; c+= s/0x7fffffff>=0.5
    return c/n
res=[]
def chk(n,c): res.append(bool(c)); print(('  LIT  ' if c else '  DEAD ')+n)
a,b=up(253227654,False),up(253227654,True)
chk(f'KNOWN-BAD: the lossy form on seed 253227654 is off balance ({a:.4f} up-kicks)',abs(a-0.5)>0.02)
chk(f'the exact form on the same seed is balanced ({b:.4f})',abs(b-0.5)<=0.02)
chk('KNOWN-BAD: the lossy pattern in a page is flagged','x' if lossy("const R=()=>((s=(s*1103515245+12345)&0x7fffffff)/0x7fffffff)") else '')
chk('the exact pattern is not flagged',not lossy("const R=()=>((s=(Math.imul(s,1103515245)+12345)&0x7fffffff)/0x7fffffff)"))
# v0+75: the generator most pages use (mulberry32: function rng(a){... a=a+0x6D2B79F5|0; Math.imul ...}), emulated exactly, must be
# balanced too: over 100 seeds of 10000 draws, no seed more than 4 standard deviations (0.02) off half up. Every rng() body on a
# page must be one of the known forms (whitespace and variable names aside), so a hand-edited copy cannot slip past this check.
M32=0xffffffff
def i32(v): v&=M32; return v-(1<<32) if v&0x80000000 else v
def imul(a,b): return i32((a&M32)*(b&M32))
def mulberry(seed,n):
    a=i32(seed); c=0
    for _ in range(n):
        a=i32(a+0x6D2B79F5); t=imul(a^((a&M32)>>15),1|a); t=i32(t+imul(t^((t&M32)>>7),61|t))^t
        c+=(((t^((t&M32)>>14))&M32)/4294967296)>=0.5
    return c/n
chk('the emulation matches the browser: seed 12345 gives 0.5069 up over 10000 draws (node)',mulberry(12345,10000)==0.5069)
offs=[abs(mulberry(s0*2654435761+17,10000)-0.5) for s0 in range(100)]
chk(f'mulberry32 (emulated exactly) is balanced: worst of 100 seeds {max(offs):.4f} off half (bar 0.02)',max(offs)<=0.02)
lossy_offs=[abs(up(s0*2654435761%2**31+17,False)-0.5) for s0 in range(100)]
chk(f'KNOWN-BAD: the same check on the lossy LCG finds seeds off balance (worst {max(lossy_offs):.4f})',max(lossy_offs)>0.02)
def norm(b): return re.sub(r'\b[a-zA-Z_]\w*\b',lambda m:m.group(0) if m.group(0) in ('function','return','let','Math','imul') else 'v',re.sub(r'\s+','',b))
KNOWN=set()
bodies={}
for f in sorted(os.listdir(G)):
    if not f.endswith('.html'): continue
    for m in re.finditer(r'function rng\([^)]*\)\{.*?4294967296;?\}?\}?|function rng\([^)]*\)\{return\(\)=>\(\(s=\(Math\.imul[^}]*',code(open(os.path.join(G,f)).read())):
        bodies.setdefault(norm(m.group(0))[:160],[]).append(f)
mb=[k for k in bodies if '0x6D2B79F5' in k or '1831565813' in k]; other=[k for k in bodies if k not in mb and 'imul' not in k]
chk(f'every rng() on a page is a known form: {sum(len(bodies[k]) for k in mb)} pages use mulberry32, {sum(len(v) for k,v in bodies.items() if k not in mb)} the exact LCG; unknown forms: {len(other)}',not other)
bad=[f for f in sorted(os.listdir(G)) if f.endswith('.html') and lossy(open(os.path.join(G,f)).read())]
chk(f'no gallery page uses a lossy multiply ({", ".join(bad) or "none"})',not bad)
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
