"""The impact check: which of Sharrwah's decisions rest on a changed domain item.

Usage:
  python3 -I method/domain_impact.py ID_OR_KEY [...]        the decisions resting on each domain id or evidence key
  python3 -I method/domain_impact.py --compare OLD_DIR      the items whose status or cells differ between OLD_DIR and
                                                            the domain folder, and the decisions resting on each
Options: --dir DOMAIN_DIR (default: studies/class-model/domain), --depends PATH (default: architecture/depends.tsv).

Traceability runs one way, from a decision to the domain items it rests on (`architecture/depends.tsv`;
`studies/class-model/briefs/DR-domain-design.md`, section 6). So the check reads only the decision links and the
domain's merged files, and writes nothing.

- A domain id is a record (DR-PAY-5) or an item (DRF-PAY-50). A decision resting on a record rests on each of its
  items, so a changed item reaches the decisions linked to it and to its record. A changed record reaches the decisions
  linked to it and to any of its items.
- An evidence key is any text of an item's `evidence` cell, such as a folder or a key: each item citing it is changed.
- `--compare` takes a shadow or earlier copy of the domain folder and treats as changed every item whose status, cells,
  basis or meanings differ, and every item present in one copy only.

Prints one line per (changed id, decision key, the id it rests on, rests_as), then the decisions in all. Exits 0.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import domain_merge as M  # noqa: E402

COMPARED = M.PLATFORMS + ["basis", "meanings", "status"]


def items(domain):
    """{id: row} for every record and item in the domain's merged files."""
    out = {}
    for f in M.ITEM_FILES:
        p = os.path.join(domain, f + ".tsv")
        if not os.path.isfile(p):
            continue
        head, rows = M.read_tsv(p)
        for r in rows:
            d = dict(zip(head, r))
            d["_file"] = f
            out[d["id"]] = d
    return out


def record_of(i, row):
    """The record an id belongs to: itself for a record, its `record` column for an item."""
    return i if row.get("_file") == "records" else row.get("record", "")


def read_links(path):
    """The decision links: no file is no links, as `check_domain.read_depends` has it (the architecture plan and its
    trace left the working tree on 28 December; item 1b re-derives them)."""
    if not os.path.isfile(path):
        return []
    head, rows = M.read_tsv(path)
    if head != M.DEPENDS_COLUMNS:
        raise SystemExit(f"{path}: columns {head} are not {M.DEPENDS_COLUMNS}")
    return [dict(zip(head, r)) for r in rows]


def dependents(changed, every, links):
    """[(changed id, decision key, linked id, rests_as)] for each changed id."""
    by_record = {}
    for i, r in every.items():
        by_record.setdefault(record_of(i, r), set()).add(i)
    out = []
    for c in sorted(changed):
        row = every.get(c, {})
        if row.get("_file") == "records":
            reach = {c} | by_record.get(c, set())
        else:
            reach = {c, record_of(c, row)} if row else {c}
        for L in links:
            if L["domain_id"] in reach:
                out.append((c, L["decision_key"], L["domain_id"], L["rests_as"]))
    return out


def by_key(text, every):
    """The ids whose evidence cell contains `text`."""
    return {i for i, r in every.items() if text in r.get("evidence", "")}


def compare(old, new):
    """The ids whose compared columns differ, or that are in one copy only."""
    changed = set(old) ^ set(new)
    for i in set(old) & set(new):
        if any(old[i].get(c, "") != new[i].get(c, "") for c in COMPARED):
            changed.add(i)
    return changed


def main(argv):
    domain = argv[argv.index("--dir") + 1] if "--dir" in argv else M.DOMAIN
    depends = argv[argv.index("--depends") + 1] if "--depends" in argv else os.path.join(M.ROOT, M.DEPENDS)
    every, links = items(domain), read_links(depends)
    if "--compare" in argv:
        changed = compare(items(argv[argv.index("--compare") + 1]), every)
    else:
        skip = {argv[argv.index(o) + 1] for o in ("--dir", "--depends") if o in argv}
        args = [a for a in argv if not a.startswith("--") and a not in skip]
        changed = set()
        for a in args:
            changed |= {a} if a in every else by_key(a, every)
    hits = dependents(changed, every, links)
    for h in hits:
        print("\t".join(h))
    keys = sorted({h[1] for h in hits})
    print(f"{len(changed)} changed id(s); {len(keys)} decision(s) rest on them" + (": " + "; ".join(keys) if keys else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
