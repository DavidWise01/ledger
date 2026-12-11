# PAGE SMOKE · open every .html page headless, wait for the page's OWN signals, then press every button; fail on any page error.
# tools/check_scripts.js only proves the scripts parse; this proves they run, late work and button handlers included.
# The signals are the globals each page already publishes (window.art = ..., window.engine5 = ...), found by scanning its source; the test
# waits until every one exists (up to 40 s), so a slow render or audio decode is waited for, not guessed at. Then each visible button is pressed.
# Known-bads run first: (a) a page that throws at 3.5 s and only signals at 4 s (a fixed 2.5 s wait would miss it),
# (b) a page whose button handler throws, (c) a checkbox whose handler throws, (d) the `C` name clash: valid code that crashes as it runs.
# Every visible checkbox is ticked and then unticked, and every slider dragged to its minimum, its maximum and back, so switch- and slider-only
# code paths run too. A fifth known-bad: a slider whose handler throws only near its far end.
# usage: python tests/pages_smoke_test.py
import time, os, re, sys, glob, tempfile
from playwright.sync_api import sync_playwright
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
KB = {'late throw': """<script>setTimeout(()=>{throw new Error('late: the audio decode failed')},3500);setTimeout(()=>{window.done=1},4000);</script>""",
      'button throws': """<button id=b>play</button><script>document.getElementById('b').onclick=()=>{undefinedTune.map(x=>x)};window.ready=1;</script>""",
      'checkbox throws': """<label><input type=checkbox id=s> slip</label><script>document.getElementById('s').onchange=()=>{slipTable.run()};window.ready=1;</script>""",
      'slider throws': """<input type=range id=r min=1 max=42 value=8><script>document.getElementById('r').oninput=e=>{if(+e.target.value>40)storeColumn.draw()};window.ready=1;</script>""",
      'name clash': """<script>const C=[[1,0]];(()=>{const C=(n,k)=>1;window.cards=C.map(r=>r.join(''));})();</script>""",
      # added 2026-12-10: a top-level script declaring a name the browser already owns (window.top) dies at load, and the syntax gate can't see it
      'built-in name': """<script>const top=110,L=260;window.drawn=top+L;</script>""",
      # added 2026-12-11 with the shorter pauses: a click whose handler throws 600 ms later. The 80 ms pause after a click cannot see it;
      # it must still be caught (the page listens for errors until it closes, and the 800 ms tail follows the last action)
      # added 2026-12-11: a visible, enabled button that a full-page overlay keeps from being clicked. A skipped button used to pass silently.
      'covered button': """<button id=b>play</button><div style="position:fixed;inset:0;background:rgba(0,0,0,.01)"></div><script>window.ready=1;</script>""",
      'click, then throw late': """<button id=b>render</button><script>document.getElementById('b').onclick=()=>{setTimeout(()=>{lateFrame.paint()},600)};window.ready=1;</script>"""}
def signals(src): return sorted(set(n for n in re.findall(r'window\.([A-Za-z_$][\w$]*)\s*=(?!=)', src) if n not in ('location', 'onload', 'onerror')))
def run(pg, url, src):
    ticked[0] = ticked[0]; errs = []; h = lambda e: errs.append(str(e).split('\n')[0]); pg.on('pageerror', h); sig = signals(src); pressed = 0; waited = True
    try:
        pg.goto(url, wait_until='load', timeout=60000)
        if sig:
            try: pg.wait_for_function('n=>n.every(k=>window[k]!==undefined)', arg=sig, timeout=40000)
            except Exception: waited = False
        pg.wait_for_timeout(100)
        for b in pg.locator('button:visible:enabled').all():
            try: b.click(timeout=3000); pressed += 1; pg.wait_for_timeout(80)
            except Exception:
                try: b.click(timeout=8000); pressed += 1; pg.wait_for_timeout(80); retried[0] += 1   # a page still busy with the last button: wait for it rather than skip silently
                except Exception: unpressed.append(os.path.basename(url)); errs.append('a visible button could not be pressed: ' + (b.inner_text(timeout=1000) or '?')[:40])
        for c in pg.locator('input[type=checkbox]:visible:enabled').all():                 # tick every switch, then untick it: the slip and short-loop code paths
            try: c.check(timeout=3000); pg.wait_for_timeout(80); c.uncheck(timeout=3000); pg.wait_for_timeout(80); ticked[0] += 1
            except Exception: pass
        for r in pg.locator('input[type=range]:visible:enabled').all():                    # drag every slider to its ends and back: min, max, then where it was
            try:
                r.evaluate("e=>{const v0=e.value;for(const v of [e.min||0,e.max||100,v0]){e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}}")
                pg.wait_for_timeout(80); slid[0] += 1
            except Exception: pass
        pg.wait_for_timeout(800)   # the tail: an error thrown up to 0.8 s after the LAST action is still caught; pauses between actions shortened 2026-12-11 (they were 72% of this test's time), held by the 'click, then throw late' known-bad
    except Exception as e: errs.append('load: ' + str(e).split('\n')[0])
    pg.remove_listener('pageerror', h)
    if not waited: errs.append(f'never signalled: {", ".join(k for k in sig)}')
    return errs, sig, pressed
ticked = [0]; slid = [0]; retried = [0]; unpressed = []
pages = sorted(p for p in glob.glob(os.path.join(ROOT, '**', '*.html'), recursive=True) if '/node_modules/' not in p)
with sync_playwright() as p:
    b = p.chromium.launch(); ok_kb = 0; kb_lines = []
    for name, html in KB.items():
        pg = b.new_page(); f = os.path.join(tempfile.gettempdir(), 'smoke_kb.html'); open(f, 'w').write('<!DOCTYPE html><html><body>' + html + '</body></html>')
        e, _, _ = run(pg, 'file://' + f, html); pg.close(); ok_kb += bool(e); kb_lines.append(f"{'DEAD' if e else 'LIT '} known-bad:{name}" + ('  ' + e[0] if e else ''))
        print(f"  {'LIT ' if e else 'DEAD'} known-bad ({name}) caught: {e[0] if e else 'NOT CAUGHT'}")
    bad = 0; total_sig = 0; total_btn = 0; report = list(kb_lines); secs = []
    for f in pages:
        t0 = time.time(); pg = b.new_page(viewport={'width': 1400, 'height': 1000}); e, sig, n = run(pg, 'file://' + f, open(f).read()); pg.close(); dt = time.time() - t0
        total_sig += len(sig); total_btn += n; secs.append((dt, os.path.relpath(f, ROOT), n))
        report.append(f"{'DEAD' if e else 'LIT '} {os.path.relpath(f, ROOT)}  signals {len(sig)}  buttons {n}  {dt:.1f}s" + ('  ' + ' | '.join(e) if e else ''))
        if e: bad += 1; print(f'  DEAD {os.path.relpath(f, ROOT)}: {e[0]}')
    b.close()
OUT = os.path.join(ROOT, 'tests', 'out'); os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'smoke_report.txt'), 'w').write('\n'.join(report) + '\n')                     # every page, every run: a one-off failure can be read afterwards
rep = open(os.path.join(OUT, 'smoke_report.txt')).read()
rep_ok = all(f'DEAD known-bad:{k}' in rep for k in KB) and rep.count('\n') == len(KB) + len(pages)                # KNOWN-BAD: every broken page must be named DEAD in the saved report
print(f"  {'LIT ' if rep_ok else 'DEAD'} report saved: tests/out/smoke_report.txt names all {len(KB)} known-bad pages DEAD and lists all {len(pages)} pages")
secs.sort(reverse=True); print(f'  time: {sum(t for t, _, _ in secs):.0f}s over {len(secs)} pages; slowest: ' + ', '.join(f'{n} {t:.0f}s ({k} buttons)' for t, n, k in secs[:6]))   # where the smoke test's time goes
print(f'  buttons: {retried[0]} pressed on a second, longer try (the page was still busy); {len(unpressed)} never pressed' + (': ' + ', '.join(unpressed) if unpressed else ''))
print(f'  {len(pages) - bad}/{len(pages)} pages run clean · {total_sig} page signals waited for · {total_btn} buttons pressed · {ticked[0]} checkboxes ticked and unticked · {slid[0]} sliders dragged end to end')
sys.exit(0 if ok_kb == len(KB) and not bad and rep_ok else 1)
