#!/bin/sh
# Every check here has a known-bad twin that must fail. Silence is not a pass.
# usage: tests/run.sh <kernel> <claimed> <head>
K=$1; CLAIMED=$2; HEAD=$3; pass=0; fail=0
ok(){ pass=$((pass+1)); echo "  LIT  $1"; }
bad(){ fail=$((fail+1)); echo "  DEAD $1"; }

out=$($K articles.txt "$CLAIMED" "$HEAD") && ok "kernel head matches HEAD" || bad "kernel head vs HEAD"
echo "$out" | grep -q '^c     111 articles (claimed 112)' && ok "111 articles counted, 112 claimed" || bad "article count"
echo "$out" | grep -q '^phases 14' && ok "14 phases" || bad "phase count"
echo "$out" | grep -q '^phase  1  7 articles   <- not 8' && ok "phase 1 is the short one (7)" || bad "phase 1 short"
echo "$out" | grep -q '^dup   The Anti-Enclosure Principle  (#13, #78)' && ok "duplicate: Anti-Enclosure, 2.6 and 10.7" || bad "duplicate title"
echo "$out" | grep -q '^D     2 ' && ok "integrity debt D = 2" || bad "debt"
node tests/chain.js articles.txt "$HEAD" >/dev/null && ok "Node crypto agrees with the C kernel" || bad "node cross-check"

# known-bads: each must make noise
sed 's/question purpose/question purpos3/' articles.txt > tests/tampered.txt
cmp -s articles.txt tests/tampered.txt && bad "control did not alter the text" || true
$K tests/tampered.txt "$CLAIMED" "$HEAD" >/dev/null && bad "KNOWN-BAD: one-byte tamper went unnoticed" || ok "KNOWN-BAD: one changed byte in Article 1.1 -> head differs"
node tests/chain.js tests/tampered.txt "$HEAD" >/dev/null && bad "KNOWN-BAD: node missed the tamper" || ok "KNOWN-BAD: node also sees the tamper"
$K articles.txt 111 | grep -q '^D     1 ' && ok "KNOWN-BAD flipped: claim 111 -> debt drops to 1" || bad "debt does not respond to the claim"
echo "  $pass LIT / $fail DEAD"
[ "$fail" -eq 0 ]
