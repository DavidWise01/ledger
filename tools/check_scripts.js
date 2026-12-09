// SCRIPT GATE · run before every commit: every inline <script> in every .html page must parse.
// Catches the slip that has broken a page twice: a `//` comment on a one-line block swallowing the rest of the line.
// A known-bad runs first: that exact slip, in a small script, must be caught, or the gate itself is dead.
// usage: node tools/check_scripts.js            (exit 1 on any page that fails to parse)
//        cp tools/pre-commit .git/hooks/pre-commit   (to run it on every commit)
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process'), os = require('os');
const ROOT = path.join(__dirname, '..'), TMP = fs.mkdtempSync(path.join(os.tmpdir(), 'gate-'));
function parses(src, name) {
  const f = path.join(TMP, name.replace(/[^\w.-]/g, '_') + '.js'); fs.writeFileSync(f, src);
  try { execFileSync(process.execPath, ['--check', f], { stdio: 'pipe' }); return null; }
  catch (e) { return String(e.stderr).split('\n').filter(l => /SyntaxError/.test(l))[0] || 'SyntaxError'; }
}
// KNOWN-BAD: the line that leaned the tune toward the middle, with its comment written as `//` (the real slip).
const good = "function tune(){let s=3;for(let i=0;i<4;i++){s+=1; /* lean back toward the middle */ if(s>6)s--;}return s;}";
const slip = good.replace('/* lean back toward the middle */', '// lean back toward the middle');
if (parses(good, 'kb-good') || !parses(slip, 'kb-slip')) { console.log('  DEAD the gate cannot tell the known-bad from the good line'); process.exit(1); }
console.log('  LIT  known-bad: a `//` comment swallowing the rest of a one-line block is caught');
const pages = []; (function walk(d) { for (const n of fs.readdirSync(d)) { if (n === '.git' || n === 'node_modules') continue; const p = path.join(d, n), s = fs.statSync(p);
  if (s.isDirectory()) walk(p); else if (n.endsWith('.html')) pages.push(p); } })(ROOT);
let bad = 0, n = 0;
for (const p of pages.sort()) {
  const html = fs.readFileSync(p, 'utf8'), re = /<script(?![^>]*\bsrc=)(?![^>]*type=["'](?:application\/json|text\/plain|module)["'])[^>]*>([\s\S]*?)<\/script>/gi; let m, k = 0;
  while ((m = re.exec(html))) { k++; n++; const err = parses(m[1], path.relative(ROOT, p) + '#' + k); if (err) { bad++; console.log(`  DEAD ${path.relative(ROOT, p)} script ${k}: ${err}`); } }
}
console.log(`  ${n - bad}/${n} inline scripts parse across ${pages.length} pages`);
fs.rmSync(TMP, { recursive: true, force: true }); process.exit(bad ? 1 : 0);
