"""Step 3 of the domain migration (briefs/DR-domain-design.md, section 15): re-cite, at the newer capture, every key
that newer-captures.tsv finds holding the same value (same) or the same value at another place (moved). Keys whose
value changed are left for the agents' re-read (step 6). Edits the part files in place; prints what it did.

Usage: python3 -I method/migrate_newer_captures.py, then method/domain_merge.py. Run on 27 December: 995 of 995 keys re-cited
(947 same, 48 moved); 108 changed keys in 95 rows left for step 6."""
import csv, glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEWER = os.path.join(ROOT, "studies/class-model/access/newer-captures.tsv")
PARTS = os.path.join(ROOT, "studies/class-model/domain/parts")
todo = {}
for x in csv.DictReader(open(NEWER, encoding="utf-8"), delimiter="\t"):
    if x["outcome"] in ("same", "moved"):
        todo.setdefault((x["file"], x["id"]), []).append((x["key"], x["newer_key"]))
done, missing = 0, []
for path in sorted(glob.glob(os.path.join(PARTS, "*", "*.tsv"))):
    f = os.path.basename(path)[:-4]
    lines = open(path, encoding="utf-8").read().split("\n")
    head = lines[0].split("\t")
    if "id" not in head:
        continue
    ii, changed = head.index("id"), False
    for k, l in enumerate(lines[1:], 1):
        if not l:
            continue
        cols = l.split("\t")
        for old, new in todo.get((f, cols[ii]), []):
            n = sum(c.count(old) for c in cols)
            if n == 0:
                missing.append((f, cols[ii], old)); continue
            cols = [c.replace(old, new) for c in cols]
            done += 1; changed = True
        lines[k] = "\t".join(cols)
    if changed:
        open(path, "w", encoding="utf-8").write("\n".join(lines))
want = sum(len(v) for v in todo.values())
print(f"re-cited {done} of {want} keys; not found in their row: {len(missing)}")
for m in missing[:10]:
    print("MISSING", *m)
