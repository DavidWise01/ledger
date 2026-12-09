// Independent check of the kernel: Node's own crypto, same chain rule, same records.
// usage: node tests/chain.js articles.txt [kernel_head]   -> prints head; exit 1 on mismatch
'use strict';
const fs = require('fs'), crypto = require('crypto');
const sha = b => crypto.createHash('sha256').update(b).digest();
const text = fs.readFileSync(process.argv[2]);
const s = text.toString('latin1');                 // byte offsets == char offsets
const starts = [];
for (let i = 0; i < s.length; i++)
  if ((i === 0 || s[i - 1] === '\n') && s.startsWith('Article ', i)) starts.push(i);
starts.push(s.length);
let H = Buffer.alloc(32);
for (let k = 0; k + 1 < starts.length; k++)
  H = sha(Buffer.concat([H, sha(text.subarray(starts[k], starts[k + 1]))]));
const head = H.toString('hex');
console.log(`node  ${starts.length - 1} articles  head ${head}`);
if (process.argv[3] && process.argv[3] !== head) { console.log('DEAD node and kernel disagree'); process.exit(1); }
if (process.argv[3]) console.log('LIT  node agrees with the kernel');
