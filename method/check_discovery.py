"""Checks studies/class-model/discovery.tsv, where the coordinator routes what discovery finds (PLAN.md, section 3,
"what the domain's reading covers, and when"; the founder, 14 December 2026).

Usage: python3 -I method/check_discovery.py [--model DIR]
  The rule it enforces: every capability of the model (merged/capabilities.tsv) is either read in a part of the domain's
  records (named in a domain/select/*-parts.tsv) or covered by one row of discovery.tsv, so that no capability leaves a
  part without a row that says when it is read. Also:
  - the columns, and ids SC-<n>, unique;
  - `when` and `status` from their closed lists;
  - each `covers` entry a capability id the model holds, or `area:<CODE>`, an area the model holds; an area entry covers
    the area's capabilities that are in no part and that no row names by id;
  - no capability covered by two rows (by id, or by area in two rows).
  Prints each problem and a count; exits 1 if there is one.
"""
import csv, glob, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
COLUMNS = ["id", "candidate", "surfaced_by", "held_by", "could_change", "when", "status", "notes", "covers"]
WHEN = {"before GM", "after GM", "on the model's path", "application engineering"}
STATUS = {"being read", "read", "routed", "folded into the order hub", "folded into the money hub",
          "folded into their hubs"}
CAP = re.compile(r"^CM-[A-Z][A-Z0-9]{2}-\d{3}$")


def read_tsv(path):
    with open(path, encoding="utf-8", newline="") as f:
        lines = [l for l in f if not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t", quoting=csv.QUOTE_NONE))


def check(model):
    problems = []
    caps = {r["cap_id"]: r["area"] for r in read_tsv(os.path.join(model, "merged", "capabilities.tsv"))}
    areas = set(caps.values())
    in_parts = set()
    for f in sorted(glob.glob(os.path.join(model, "domain", "select", "*-parts.tsv"))):
        for r in read_tsv(f):
            if r.get("cap_id"):
                in_parts.add(r["cap_id"])
                if r["cap_id"] not in caps:
                    problems.append(f"{os.path.relpath(f, ROOT)}: {r['cap_id']} is not a capability of the model")
    path = os.path.join(model, "discovery.tsv")
    with open(path, encoding="utf-8", newline="") as f:
        header = f.readline().rstrip("\n").split("\t")
    if header != COLUMNS:
        return problems + [f"discovery.tsv: columns {header}, not {COLUMNS}"]
    rows = read_tsv(path)
    seen, by_id, by_area = set(), {}, {}
    for n, r in enumerate(rows, start=2):
        w = f"discovery.tsv:{n} {r['id']}"
        if not re.match(r"^SC-\d+$", r["id"] or ""):
            problems.append(f"{w}: id is not SC-<n>")
        if r["id"] in seen:
            problems.append(f"{w}: id written twice")
        seen.add(r["id"])
        for col in COLUMNS[:5]:
            if not (r.get(col) or "").strip():
                problems.append(f"{w}: `{col}` is empty")
        if r.get("when") not in WHEN:
            problems.append(f"{w}: `when` {r.get('when')!r} is not one of {sorted(WHEN)}")
        if r.get("status") not in STATUS:
            problems.append(f"{w}: `status` {r.get('status')!r} is not one of {sorted(STATUS)}")
        for e in [x.strip() for x in (r.get("covers") or "").split(";") if x.strip()]:
            if e.startswith("area:"):
                a = e[5:]
                if a not in areas:
                    problems.append(f"{w}: covers {e}, an area the model doesn't hold")
                elif a in by_area:
                    problems.append(f"{w}: covers {e}, which {by_area[a]} covers too")
                else:
                    by_area[a] = r["id"]
            elif CAP.match(e):
                if e not in caps:
                    problems.append(f"{w}: covers {e}, a capability the model doesn't hold")
                elif e in by_id:
                    problems.append(f"{w}: covers {e}, which {by_id[e]} covers too")
                else:
                    by_id[e] = r["id"]
            else:
                problems.append(f"{w}: covers {e!r}, neither a capability id nor area:<CODE>")
    unrouted = sorted(c for c in caps if c not in in_parts and c not in by_id and caps[c] not in by_area)
    for c in unrouted:
        problems.append(f"{c} (area {caps[c]}): in no part of the domain's records and in no row of discovery.tsv")
    return problems, len(caps), len(in_parts & set(caps)), len(rows)


def main(argv):
    model = argv[argv.index("--model") + 1] if "--model" in argv else os.path.join(ROOT, "studies", "class-model")
    out = check(model)
    if isinstance(out, list):
        problems = out
        print("\n".join(problems))
        print(f"{len(problems)} problem(s)")
        return 1
    problems, ncaps, nparts, nrows = out
    for p in problems:
        print(p)
    print(f"{ncaps} capabilities: {nparts} read in a part, the rest routed by {nrows} rows; {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
