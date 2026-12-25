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
bad=[f for f in sorted(os.listdir(G)) if f.endswith('.html') and lossy(open(os.path.join(G,f)).read())]
chk(f'no gallery page uses a lossy multiply ({", ".join(bad) or "none"})',not bad)
print(f"  {sum(res)} LIT / {len(res)-sum(res)} DEAD"); sys.exit(0 if all(res) else 1)
