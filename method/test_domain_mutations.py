"""Mutation test of the domain's status and realization rules (briefs/DR-domain-design.md, section 15).

Usage: python3 -I method/test_domain_mutations.py

Undoes one change at a time in place, runs method/test_domain_check.py against it, and restores the file from its
backup, whatever happens. Prints whether the suite catches each undoing. Run on 27 December: all eight caught. Each run
takes the suite's full time (about ten minutes here), so this is run on demand, not in CI. Don't commit while it runs:
the file under test holds a mutant until its run ends."""
import os, shutil, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MU = [
 ("the clause back in establishing_group", "method/domain_merge.py",
  "        if b in ALIGNING and len(set(mine)) >= 2:",
  "        regional = [p for p in ('salla', 'zid') if p in holders]\n        if b in ALIGNING and len(set(mine)) >= 2 and (not regional or any(p in mine for p in regional)):"),
 ("the third part not parsed", "method/domain_merge.py",
  "    if realized(v):\n        v = v.rsplit(\" | \", 1)[0]", "    if False:\n        v = v.rsplit(\" | \", 1)[0]"),
 ("the count rule removed", "method/domain_merge.py",
  "        if realized(row.get(p, \"\")) in NOT_COUNTED_REALIZED:", "        if False:"),
 ("the held check removed", "method/check_domain.py",
  "        elif M.realized(r.get(pl, \"\")) and c[1] not in M.PRESENT:", "        elif False:"),
 ("realized() accepts any third part", "method/domain_merge.py",
  "    return last.strip() if sep and last.strip() in REALIZED else None", "    return last.strip() if sep else None"),
 ("computed left uncounted", "method/domain_merge.py",
  'NOT_COUNTED_REALIZED = {"an extension it names", "outside the platform"}',
  'NOT_COUNTED_REALIZED = {"an extension it names", "outside the platform", "computed"}'),
 ("the held check narrowed to not held", "method/check_domain.py",
  "        elif M.realized(r.get(pl, \"\")) and c[1] not in M.PRESENT:", "        elif M.realized(r.get(pl, \"\")) and c[1] == \"not held\":"),
 ("the clause back in established_ok only", "method/check_domain.py",
  "        if b in M.ALIGNING and len(named) >= 2:",
  "        regional = {p for p in ('salla', 'zid') if p in holders}\n        if b in M.ALIGNING and len(named) >= 2 and (not regional or named & regional):"),
]
for name, rel, old, new in MU:
    path = os.path.join(ROOT, rel); backup = path + ".mutbak"
    text = open(path, encoding="utf-8").read()
    if text.count(old) != 1:
        print(f"{name}: SKIPPED, anchor found {text.count(old)} times", flush=True); continue
    shutil.copy2(path, backup)
    try:
        open(path, "w", encoding="utf-8").write(text.replace(old, new))
        r = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "method/test_domain_check.py")], cwd=ROOT,
                           capture_output=True, text=True, timeout=1500)
        out = r.stdout + r.stderr
        caught = "all domain_merge and check_domain tests pass" not in out
        fails = [l for l in out.splitlines() if l.startswith("FAIL")][:3]
        print(f"{name}: {'CAUGHT' if caught else 'NOT CAUGHT'} (exit {r.returncode}) {fails}", flush=True)
    finally:
        shutil.move(backup, path)
print("done", flush=True)
