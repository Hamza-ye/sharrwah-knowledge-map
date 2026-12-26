"""Check that no retracted statement returns to a working file (PLAN.md, section 9, configuration management).

Usage: python3 -I method/check_retractions.py [--self-test]

retractions.tsv lists each statement found wrong, the exact text retracted, its replacement and where it was found.
This check reads the files that state the work's current truth and fails when one holds a retracted text, case
ignored. A line may name a retracted text only to explain a correction, and then it names the register's id
(for example "(R-1)") on the same line.

Records are not read: founder-decisions.tsv and founder-messages/, STATE-history.md, PLAN.md's section 11, reviews,
inspections, notes.md files and the register itself hold earlier text on purpose. Prints each hit, and exits 1 if there
is any.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CURRENT = ["CLAUDE.md", "STATE.md", "PLAN.md", "architecture/plan.md", "architecture/variability.md",
           "architecture/fitness-recomputed.md", "reports/GM.md", "reports/GM-veto-list.md",
           "studies/subjects/subjects.tsv", "studies/subjects/register-reread.tsv",
           "studies/class-model/product-gaps.tsv"] + sorted(
    os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "studies/class-model/domain/*.tsv")))


def register(path):
    lines = [l for l in open(path, encoding="utf-8").read().split("\n") if l.strip()]
    head = lines[0].split("\t")
    return [dict(zip(head, l.split("\t"))) for l in lines[1:]]


def text_of(rel, text):
    """The part of a file that states current truth: PLAN.md stops at its section 11, the dated log."""
    if rel == "PLAN.md":
        m = re.search(r"^## 11\.", text, re.M)
        return text[:m.start()] if m else text
    return text


def hits(entries, files):
    """[(file, line number, id)] for each line holding a retracted text without naming its id."""
    out = []
    for rel, text in files:
        for n, line in enumerate(text_of(rel, text).split("\n"), 1):
            low = line.lower()
            for e in entries:
                if e["retracted"].lower() in low and not re.search(r"\b" + re.escape(e["id"]) + r"\b", line):
                    out.append((rel, n, e["id"]))
    return out


def self_test():
    reg = [{"id": "R-1", "retracted": "a wrong rule"}]
    cases = [
        ("passes on clean text", [("STATE.md", "all is right")], False),
        ("MUST FAIL: the retracted text returns", [("STATE.md", "here A Wrong Rule stands")], True),
        ("passes when a correction names the id", [("STATE.md", "the old a wrong rule (R-1) is replaced")], False),
        ("passes in PLAN.md's section 11", [("PLAN.md", "intro\n## 11. Log\na wrong rule")], False),
        ("MUST FAIL: in PLAN.md before section 11", [("PLAN.md", "a wrong rule\n## 11. Log")], True),
    ]
    fails = [name for name, files, must in cases if bool(hits(reg, files)) != must]
    for name in fails:
        print("SELF-TEST FAIL\t" + name)
    print(f"self-test: {len(cases) - len(fails)} of {len(cases)} pass")
    return 1 if fails else 0


def main(argv):
    if "--self-test" in argv:
        return self_test()
    entries = register(os.path.join(ROOT, "retractions.tsv"))
    files = [(rel, open(os.path.join(ROOT, rel), encoding="utf-8").read()) for rel in CURRENT
             if os.path.isfile(os.path.join(ROOT, rel))]
    found = hits(entries, files)
    for rel, n, rid in found:
        print(f"{rel}:{n}: holds the text retracted as {rid}")
    print(f"{len(entries)} retractions, {len(files)} files read, {len(found)} hit(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
