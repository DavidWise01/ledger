# Weekly flake sweep (v0+70): every gallery test runs 3 times on a schedule (.github/workflows/sweep.yml). Each
# shard-pass job saves its log; this reads them all and lists every test that failed in any pass, with how many of the
# 3 passes it failed. A test that fails in some passes and not others is a flake; one that fails in all 3 is broken.
# usage: python tools/sweep_summary.py LOGDIR      (exit 1 if anything failed)
#        python tools/sweep_summary.py --selftest  (KNOWN-BAD: a made-up log with one failure must be reported)
import os, re, sys, glob, tempfile
def read(d):
    fails = {}; jobs = 0
    for f in sorted(glob.glob(os.path.join(d, '**', 'sweep_*.log'), recursive=True)):
        m = re.search(r'sweep_(\d+)_(\d+)\.log$', f)
        if not m: continue
        jobs += 1; shard, p = m.groups(); txt = open(f, errors='replace').read()
        if not re.search(r'^shard \d+/\d+: \d+/\d+ passed', txt, re.M): fails.setdefault(f'(shard {shard} did not finish)', set()).add(p)
        for c in re.findall(r'^  FAILED: (.*)$', txt, re.M): fails.setdefault(c.strip(), set()).add(p)
    return jobs, fails
def report(jobs, fails, passes=3):
    lines = [f'{jobs} shard-pass logs read']
    for c, ps in sorted(fails.items()):
        lines.append(f"  {'BROKEN' if len(ps) >= passes else 'FLAKE '} failed {len(ps)}/{passes} passes ({', '.join(sorted(ps))}): {c}")
    lines.append('nothing failed' if not fails else f'{len(fails)} test(s) failed at least once')
    return '\n'.join(lines)
if __name__ == '__main__':
    if sys.argv[1:] == ['--selftest']:
        d = tempfile.mkdtemp()
        for p in '123':
            for s in '01':
                body = f'::group::x\nshard {s}/2: 4/4 passed\n'
                if s == '1' and p == '2': body = 'shard 1/2: 3/4 passed\n  FAILED: python tests/gallery_riso_test.py "$PWD/gallery"\n'
                if s == '0' and p == '3': body = 'killed\n'
                open(os.path.join(d, f'sweep_{s}_{p}.log'), 'w').write(body)
        j, f = read(d); r = report(j, f)
        ok1 = j == 6 and f.get('python tests/gallery_riso_test.py "$PWD/gallery"') == {'2'}
        ok2 = f.get('(shard 0 did not finish)') == {'3'}
        print(('  LIT ' if ok1 else '  DEAD') + ' KNOWN-BAD: one failure in one pass of six logs is reported as a flake (1/3)')
        print(('  LIT ' if ok2 else '  DEAD') + ' KNOWN-BAD: a log with no summary line (a killed job) is reported, not read as clean')
        print(r); sys.exit(0 if ok1 and ok2 else 1)
    j, f = read(sys.argv[1]); r = report(j, f); print(r)
    if os.environ.get('GITHUB_STEP_SUMMARY'): open(os.environ['GITHUB_STEP_SUMMARY'], 'a').write('## Weekly flake sweep\n```\n' + r + '\n```\n')
    sys.exit(1 if f or j == 0 else 0)
