# MEASUREMENT LOCK · every shelf seed must keep giving the same READINGS, not only the same thumbnail.
# For each shelf page at its seed: wait for the page's own signals (window.X = {...}, found by scanning its source, as the smoke test does), keep every
# plain value inside them, and compare with gallery/measurelock.json: numbers within 0.05 + 2%, text and true/false exact, lists the same length.
# Why: on 2026-12-10 the blueprint's gear C was redrawn at a different phase and the 160x112 seed-lock thumbnail moved 0.011%, a hundred times under its
# bar; the page's own mesh reading moved from 0.1 px to over 3 px.
# Known-bad: a copy of the blueprint with gear C rolled the wrong way (the mistake that shipped) must FAIL this lock; the thumbnail lock's verdict on
# the same copy is printed beside it.
# usage: python tests/measurelock_test.py [--write]
import json, os, re, sys, shutil, tempfile, base64
from playwright.sync_api import sync_playwright
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gallery'); LOCK = os.path.join(ROOT, 'measurelock.json')
def signals(src): return sorted(set(n for n in re.findall(r'window\.([A-Za-z_$][\w$]*)\s*=(?!=)', src) if n not in ('location', 'onload', 'onerror')))
GRAB = """n=>{const o={};for(const k of n){const v=window[k];if(v&&typeof v==='object'&&!Array.isArray(v)){try{o[k]=JSON.parse(JSON.stringify(v));}catch(e){}}}return o;}"""
def flat(o, p=''):
    out = {}
    if isinstance(o, dict):
        for k, v in o.items():
            if k != 'seed': out.update(flat(v, f'{p}.{k}' if p else k))
    elif isinstance(o, list):
        out[p + '#len'] = len(o)
        for i, v in enumerate(o): out.update(flat(v, f'{p}[{i}]'))
    else: out[p] = o
    return out
# Per-reading allowances (gallery/measurelock_tol.json, added 2026-12-10): a reading that lives below a pixel moves between machines' antialiasing.
# Each entry names the page, the reading, an absolute allowance and why. Everything else keeps the default.
TOLF = os.path.join(ROOT, 'measurelock_tol.json'); TOL = json.load(open(TOLF)) if os.path.exists(TOLF) else {}
def same(a, b, tol=None):
    if isinstance(a, bool) or isinstance(b, bool) or not isinstance(a, (int, float)) or not isinstance(b, (int, float)): return a == b
    return abs(a - b) <= (tol if tol is not None else 0.05 + 0.02 * max(abs(a), abs(b)))
def readings(pg, path, seed):
    src = open(path).read(); sig = signals(src); pg.goto(f'file://{path}?seed={seed}')
    pg.wait_for_function('n=>n.every(k=>window[k]!==undefined)', arg=sig, timeout=60000)
    return flat(pg.evaluate(GRAB, sig))
def compare(now, ref, key=''):
    t = TOL.get(key, {})
    bad = [k for k in sorted(set(ref) | set(now)) if k not in now or k not in ref or not same(now[k], ref[k], t.get(k, {}).get('abs'))]
    return [f'{k} ({ref.get(k)} -> {now.get(k)})' for k in bad]
shelf = json.load(open(os.path.join(ROOT, 'shelf.json')))
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1400, 'height': 1000})
    if '--write' in sys.argv:
        lock = {f"{e['page']}?seed={e['seed']}": readings(pg, os.path.join(ROOT, e['page']), e['seed']) for e in shelf}
        json.dump(lock, open(LOCK, 'w'), indent=0); print(f'  wrote {len(lock)} pages, {sum(len(v) for v in lock.values())} readings'); sys.exit(0)
    lock = json.load(open(LOCK)); ok = 0; n = 0
    for e in shelf:
        key = f"{e['page']}?seed={e['seed']}"
        if key not in lock: print(f'  DEAD {key}: no readings stored'); continue
        bad = compare(readings(pg, os.path.join(ROOT, e['page']), e['seed']), lock[key], key); n += len(lock[key]); ok += not bad
        print(f"  {'LIT ' if not bad else 'DEAD'} {key:48s} {len(lock[key]):3d} readings" + (f"   moved: {', '.join(bad[:6])}" if bad else ''))
    # known-bad: the blueprint with gear C rolled the wrong way, served from a scratch copy beside the real gallery files
    tmp = tempfile.mkdtemp(); src = open(os.path.join(ROOT, 'blueprint-gear-train.html')).read()
    fixed = "P.ph[2]=a2+Math.PI+u*P.N[1]/P.N[2]-Math.PI/P.N[2];}return P;};"
    assert fixed in src, 'known-bad anchor missing: the correction line changed'
    kb = os.path.join(tmp, 'blueprint-gear-train.html'); open(kb, 'w').write(src.replace(fixed, fixed.replace('+u*P.N[1]', '-u*P.N[1]')))
    bad = compare(readings(pg, kb, 1936), lock['blueprint-gear-train.html?seed=1936'])
    # the thumbnail lock's view of the same copy
    TH = """(()=>{const c=document.getElementById('c'),t=document.createElement('canvas');t.width=160;t.height=112;const g=t.getContext('2d');g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.drawImage(c,0,0,160,112);return Array.from(g.getImageData(0,0,160,112).data).filter((v,i)=>i%4!==3);})()"""
    ref = list(base64.b64decode(json.load(open(os.path.join(ROOT, 'seedlock.json')))['blueprint-gear-train.html?seed=1936'])); th = pg.evaluate(TH)
    moved = 100.0 * sum(1 for i in range(len(th) // 3) if max(abs(th[3*i+k] - ref[3*i+k]) for k in range(3)) > 48) / (len(th) // 3)
    b.close(); shutil.rmtree(tmp)
print(f"  {'LIT ' if bad else 'DEAD'} KNOWN-BAD: the jammed gear train fails the measurement lock (moved: {', '.join(bad[:4])}); the thumbnail lock sees {moved:.3f}% move (its bar is 1%)")
print(f'  {ok}/{len(shelf)} pages give their stored readings · {n} readings compared · known-bad {"caught" if bad else "NOT CAUGHT"}')
sys.exit(0 if ok == len(shelf) and bad else 1)
