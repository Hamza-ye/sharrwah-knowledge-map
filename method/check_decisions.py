"""Check that decisions-in-force.tsv accounts for every founder row, so no agent follows the chain by hand.

Usage: python3 -I method/check_decisions.py [--self-test]

decisions-in-force.tsv is the status accounting of founder-decisions.tsv (PLAN.md, section 9, configuration management).
Each founder row has exactly one entry, by its position and date. Its standing is one of `in force`, `in part`,
`superseded` or `spent`. A `superseded` or `in part` entry names in `by` the later rows that hold over it. Each named
row exists, comes after it, and is itself in force or in part. Prints each problem, and exits 1 if there is any.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STANDINGS = {"in force", "in part", "superseded", "spent"}


def rows(path):
    lines = [l for l in open(path, encoding="utf-8").read().split("\n") if l.strip()]
    head = lines[0].split("\t")
    return [dict(zip(head, l.split("\t"))) for l in lines[1:]]


def check(founder, status):
    problems = []
    if len(status) != len(founder):
        problems.append(f"{len(founder)} founder rows, {len(status)} entries")
    by_row = {}
    for s in status:
        if s["row"] in by_row:
            problems.append(f"row {s['row']} has two entries")
        by_row[s["row"]] = s
    for i, f in enumerate(founder, 1):
        s = by_row.get(str(i))
        if s is None:
            problems.append(f"row {i} ({f['date']}, {f['question'][:50]}) has no entry")
            continue
        if s["date"] != f["date"]:
            problems.append(f"row {i}: entry dated {s['date']}, founder row dated {f['date']}")
        if s["standing"] not in STANDINGS:
            problems.append(f"row {i}: standing {s['standing']!r} is not one of {sorted(STANDINGS)}")
        named = [x.strip() for x in s.get("by", "").split(";") if x.strip()]
        if s["standing"] in ("superseded", "in part") and not named:
            problems.append(f"row {i}: {s['standing']} names no later row in by")
        for n in named:
            if not n.isdigit() or int(n) <= i or int(n) > len(founder):
                problems.append(f"row {i}: by {n!r} is not a later row")
            elif by_row.get(n, {}).get("standing") not in ("in force", "in part"):
                problems.append(f"row {i}: by row {n} is not itself in force")
    return problems


def self_test():
    f = [{"date": "d1", "question": "q1"}, {"date": "d2", "question": "q2"}]
    good = [{"row": "1", "date": "d1", "standing": "superseded", "by": "2"},
            {"row": "2", "date": "d2", "standing": "in force", "by": ""}]
    cases = [
        ("passes", good, False),
        ("MUST FAIL: a row with no entry", good[:1], True),
        ("MUST FAIL: superseded by an earlier row", [dict(good[0], by="1"), good[1]], True),
        ("MUST FAIL: superseded by a superseded row", [good[0], dict(good[1], standing="superseded", by="")], True),
        ("MUST FAIL: superseded naming no row", [dict(good[0], by=""), good[1]], True),
        ("MUST FAIL: wrong date", [dict(good[0], date="dx"), good[1]], True),
    ]
    fails = [name for name, st, must in cases if bool(check(f, st)) != must]
    for name in fails:
        print("SELF-TEST FAIL\t" + name)
    print(f"self-test: {len(cases) - len(fails)} of {len(cases)} pass")
    return 1 if fails else 0


def main(argv):
    if "--self-test" in argv:
        return self_test()
    problems = check(rows(os.path.join(ROOT, "founder-decisions.tsv")), rows(os.path.join(ROOT, "decisions-in-force.tsv")))
    for p in problems:
        print(p)
    print(f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
