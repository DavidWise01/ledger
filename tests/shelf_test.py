# every shelf entry must point at a real gallery page with an integer seed; a bad entry must be caught
import json, os, sys
def check(entries, root):
    bad = [e for e in entries if not (isinstance(e.get('seed'), int) and os.path.isfile(os.path.join(root, e.get('page', ''))) and e.get('label'))]
    return bad
root = os.path.join(os.path.dirname(__file__), '..', 'gallery')
shelf = json.load(open(os.path.join(root, 'shelf.json')))
ok = check(shelf, root) == []
kb = check([{'page': 'no-such-page.html', 'seed': 1, 'label': 'x'}, {'page': 'marbling-bobber.html', 'seed': '623', 'label': 'x'}], root)
print(f"  {'LIT ' if ok else 'DEAD'} {len(shelf)} shelf entries, all pointing at real pages with integer seeds")
print(f"  {'LIT ' if len(kb) == 2 else 'DEAD'} KNOWN-BAD: a missing page and a string seed are both caught ({len(kb)}/2)")
sys.exit(0 if ok and len(kb) == 2 else 1)
