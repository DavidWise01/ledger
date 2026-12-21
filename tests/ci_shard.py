#!/usr/bin/env python3
"""Deal the browser tests in tests/ci_steps.txt into N shards and run one.

  python tests/ci_shard.py run K N    run shard K of N (0-based); every test runs even if one fails; exit 1 if any failed
  python tests/ci_shard.py check N    every test is in exactly one shard, no shard empty; plus a KNOWN-BAD: a dealer that drops a test is caught
  python tests/ci_shard.py plan N     print each shard's tests and expected seconds
  python tests/ci_shard.py refresh F...  replace listed times with real ones from shard time files (tests/out/ci_times_K.tsv)

Dealing: heaviest test first, each to the shard with the least expected time so far (greedy longest-processing-time).
Ties break on shard number, so every runner computes the same deal from the same file."""
import json, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))

def steps(path=os.path.join(HERE, 'ci_steps.txt')):
    out = []
    for ln in open(path):
        ln = ln.rstrip('\n')
        if not ln.strip() or ln.startswith('#'): continue
        s, cmd = ln.split('\t', 1)
        out.append((float(s), cmd))
    return out

def deal(st, n):
    load, shards = [0.0] * n, [[] for _ in range(n)]
    for i, (s, cmd) in sorted(enumerate(st), key=lambda t: (-t[1][0], t[0])):
        k = min(range(n), key=lambda j: (load[j], j))
        shards[k].append((i, s, cmd)); load[k] += s
    return [[(s, c) for i, s, c in sorted(sh)] for sh in shards], load   # within a shard, keep the file's order

def refresh(st, got):
    """Real times replace listed ones; a test with no real time keeps its listed time and is NAMED, never silently zeroed."""
    new = [(got.get(c, s), c) for s, c in st]
    return new, [c for _, c in st if c not in got]

HASHF = os.path.join(HERE, 'test_hashes.json')
def file_hashes():
    import hashlib
    return {f: hashlib.sha256(open(os.path.join(HERE, f), 'rb').read()).hexdigest()[:16] for f in sorted(os.listdir(HERE)) if f.endswith('_test.py')}
def hash_diff(now, stored):
    # a test file whose bytes differ from the recorded ones, or one that is new or gone, is NAMED: a replaced file can no
    # longer pass just because its name is still listed. Re-record on purpose with `python tests/ci_shard.py hashes`,
    # and the diff of tests/test_hashes.json then shows which tests a change touched.
    return sorted(f for f in set(now) | set(stored) if now.get(f) != stored.get(f))

def check(st, shards):
    seen = [c for sh in shards for _, c in sh]
    return sorted(seen) == sorted(c for _, c in st) and len(seen) == len(set(seen)) and all(shards)

def main():
    mode = sys.argv[1]; args = [] if mode == 'refresh' else [int(a) for a in sys.argv[2:]]
    st = steps()
    if mode == 'plan':
        shards, load = deal(st, args[0])
        for k, sh in enumerate(shards):
            print(f'shard {k}: {len(sh)} tests, {load[k]/60:.1f} min expected'); [print(f'   {s:5.0f}s  {c}') for s, c in sh]
        return 0
    if mode == 'refresh':                                                 # refresh FILE... : real times replace listed times
        got = {}
        for path in sys.argv[2:]:
            for ln in open(path):
                if '\t' in ln: sec, cmd = ln.rstrip('\n').split('\t', 1); got[cmd] = float(sec)
        new, missing = refresh(st, got)
        lines = [ln for ln in open(os.path.join(HERE, 'ci_steps.txt')) if ln.startswith('#')]
        with open(os.path.join(HERE, 'ci_steps.txt'), 'w') as f:
            f.writelines(lines); [f.write(f'{s:.0f}\t{c}\n') for s, c in new]
        print(f'  refreshed {len(st) - len(missing)} of {len(st)} times; kept the listed time for {len(missing)}: {", ".join(missing) or "none"}')
        return 0
    if mode == 'hashes':
        json.dump(file_hashes(), open(HASHF, 'w'), indent=1, sort_keys=True); print(f'  recorded {len(file_hashes())} test files in tests/test_hashes.json'); return 0
    if mode == 'check':
        n = args[0]; shards, load = deal(st, n); good = check(st, shards)
        bad = [sh[:] for sh in shards]; bad[-1] = bad[-1][:-1]            # KNOWN-BAD: a dealer that loses the last test of one shard
        caught = not check(st, bad)
        files = sorted(os.path.relpath(os.path.join(HERE, f), os.path.dirname(HERE)) for f in os.listdir(HERE) if f.endswith('_test.py'))
        listed = lambda fs: [f for f in fs if not any(f in c for _, c in st)]
        orphans = listed(files); caught2 = listed(files + ['tests/gallery_not_listed_test.py']) == orphans + ['tests/gallery_not_listed_test.py']
        print(f'  {"LIT " if not orphans else "DEAD"} every tests/*_test.py file ({len(files)}) is in ci_steps.txt{"" if not orphans else ": MISSING " + ", ".join(orphans)}')
        print(f'  {"LIT " if caught2 else "DEAD"} KNOWN-BAD: a new test file left out of ci_steps.txt is caught')
        good = good and not orphans and caught2
        new, miss = refresh(st, {c: s + 1 for s, c in st[1:]})              # KNOWN-BAD: a times file missing one test
        caught3 = miss == [st[0][1]] and new[0][0] == st[0][0]
        print(f'  {"LIT " if caught3 else "DEAD"} KNOWN-BAD: refresh from a times file missing one test keeps its listed time and names it')
        good = good and caught3
        stored = json.load(open(HASHF)) if os.path.exists(HASHF) else {}; now = file_hashes(); changed = hash_diff(now, stored)
        fake = dict(now); k0 = sorted(fake)[0]; fake[k0] = '0' * 16; caught4 = hash_diff(fake, now) == [k0]   # KNOWN-BAD: one file's bytes replaced
        print(f'  {"LIT " if not changed else "DEAD"} every test file matches its recorded hash ({len(now)}){"" if not changed else ": CHANGED " + ", ".join(changed) + " (if intended: python tests/ci_shard.py hashes)"}')
        print(f'  {"LIT " if caught4 else "DEAD"} KNOWN-BAD: a test file replaced under the same name is caught')
        good = good and not changed and caught4
        print(f'  {"LIT " if good else "DEAD"} {len(st)} tests dealt into {n} shards, each exactly once; expected minutes per shard: {", ".join(f"{l/60:.1f}" for l in load)}')
        print(f'  {"LIT " if caught else "DEAD"} KNOWN-BAD: a deal with one test dropped is caught')
        return 0 if good and caught else 1
    k, n = args; shards, _ = deal(st, n); failed = []; times = []
    for s, cmd in shards[k]:
        t0 = time.time(); print(f'\n::group::{cmd}  (expected {s:.0f}s)', flush=True)
        rc = subprocess.call(cmd, shell=True)
        print(f'::endgroup::\n{"ok  " if rc == 0 else "FAIL"} {time.time()-t0:5.0f}s  {cmd}', flush=True)
        times.append((cmd, time.time() - t0))
        if rc: failed.append(cmd)
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    with open(os.path.join(HERE, 'out', f'ci_times_{k}.tsv'), 'w') as f:   # real seconds, for `refresh` (uploaded as a CI artifact)
        for c, secs in times: f.write(f'{secs:.0f}\t{c}\n')
    print(f'\nshard {k}/{n}: {len(shards[k]) - len(failed)}/{len(shards[k])} passed')
    for c in failed: print('  FAILED:', c)
    return 1 if failed else 0

if __name__ == '__main__': sys.exit(main())
