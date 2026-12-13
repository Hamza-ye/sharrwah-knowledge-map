"""Merge the domain's records, written as one part folder per record, and compute each row's status.

Usage: python3 -I method/domain_merge.py [--template] [--dir DOMAIN_DIR]
  (default)   reads studies/class-model/domain/parts/<record>/*.tsv (every folder but _template) and writes
              studies/class-model/domain/<file>.tsv for the ten files below, each row with its computed `status` (the
              first eight files) and its `part`. Prints problems; writes nothing and exits 1 if there is one.
  --template  writes the header-only part files into studies/class-model/domain/parts/_template/.
  --dir       another domain folder (for tests).
The design is studies/class-model/briefs/DR-domain-design.md, section 3; method/check_domain.py checks the result.

A part folder is named by its record's id (DR-<hub>-<n>, the hub one of HUBS); one agent may write several. Agents write its files with exactly the template's columns,
and never `status`: the merge computes it. A part's rows are its own record's: each row's `record` is the folder's id
(in records.tsv, the row's `id` is), and each `depends.tsv` row names one of the part's own ids or `none`. Ids are unique
across all parts, so no part writes or edits another's rows.

The columns. Every row of the first eight files ends with the shared columns:
  shopify, salla, zid, woocommerce, bigcommerce   one cell per platform: `<the platform's own value> | <how held>`
  basis          the alignment basis, `;`-separated, from BASES
  meanings       the agent's reading of the holders' meanings: same, differ or conflict
  scope          `general`, or `market:<name>` for a market's
  vp_id          the subject's variation point that lands on the row, where one does
  binding_time   with a vp_id: build, market setup or store setting (architecture/plan.md, "binding time")
  closes_by      what would close an open row: capture, law, market practice or Sharrwah's decision
  settled_when   when it is settled, in words
  evidence       ` ;; `-separated entries `<platform> <item> <- <key>`: the item as the platform's extract or source
                 names it, and its key (method/domain_keys.py)

The status (design, section 3, with the coordinator's rulings of 13 December), computed by compute_status() from the
cells, the basis and `meanings`, the first rule that holds:
  disputed      meanings `conflict`;
  varies        meanings `differ`, or one platform holds the item and another is absent from its complete list;
  inferred      the only basis is `role`;
  established   two or more platforms hold it (any how held but `not held` and `absent from a complete list at its
                commit`), a basis from standard, link or declared meaning, meanings `same`, and Salla or Zid among the
                holders wherever either holds it;
  absent        no platform holds it, and one or more is absent from its complete list: known, so no closes_by;
  open          otherwise (check_domain.py requires its closes_by).
`meanings` (`same`, `differ` or `conflict`) is the agent's reading, required wherever two or more platforms hold the
item, and refused where fewer than two hold it; meaning comes only from it and the basis, never from how a cell is held.
A malformed cell gives undecided:cells.

The merge writes only when every part passes method/check_domain.py on its own (`check_domain.py --part <folder>`):
a status the merge computes (a row with no basis is computed open) never lands unless the check has passed its part.
"""
import collections, csv, os, re, sys

csv.field_size_limit(10**9)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOMAIN = os.path.join(ROOT, "studies/class-model/domain")

PLATFORMS = ["shopify", "salla", "zid", "woocommerce", "bigcommerce"]
HOW_HELD = ["stated in a complete list", "stated on a page", "seen in an instance", "observed in a delivery or a run",
            "absent from a complete list at its commit", "not held"]
PRESENT = {"stated in a complete list", "stated on a page", "seen in an instance", "observed in a delivery or a run"}
ABSENT = "absent from a complete list at its commit"
ALIGNING = {"standard", "link", "declared meaning"}
MEANINGS = ["same", "differ", "conflict"]
HUBS = {"PAY": "money", "ORD": "the order", "CAT": "products and variants", "INV": "inventory and locations",
        "CUS": "customers", "STO": "the store, its owner and staff", "EXT": "the event and extension contract",
        "MKS": "the market-parameter mechanism", "CFG": "configuration and plan limits"}
BASES = ["standard", "link", "declared meaning", "role"]
CLOSES_BY = ["capture", "law", "market practice", "Sharrwah's decision"]
BINDING_TIMES = ["build", "market setup", "store setting"]
STATUSES = ["established", "varies", "inferred", "disputed", "open"]        # the design's five (references.tsv)
ROW_STATUSES = STATUSES + ["absent"]        # a row's, with the coordinator's sixth of 13 December
SHARED = PLATFORMS + ["basis", "meanings", "scope", "vp_id", "binding_time", "closes_by", "settled_when", "evidence"]
OWN = {
    "records": ["id", "hub", "record", "cap_ids"],
    "fields": ["id", "record", "field", "kind", "shape"],
    "states": ["id", "record", "state", "fired_by"],
    "events": ["id", "record", "transition", "delivery_terms"],
    "extensions": ["id", "record", "point", "reads_or_changes", "authority"],
    "settings": ["id", "record", "setting", "setting_scope", "plan_gate"],
    "rules": ["id", "record", "rule", "kind"],
    "actors": ["id", "record", "actor", "action", "authority"],
}
ROW_FILES = list(OWN)
COLUMNS = {f: OWN[f] + SHARED for f in ROW_FILES}
COLUMNS["references"] = ["reference", "axis", "value", "evidence", "status"]
COLUMNS["depends"] = ["decision_key", "domain_id", "rests_as"]
FILES = ROW_FILES + ["references", "depends"]
PREFIX = {"fields": "DRF", "states": "DRS", "events": "DRE", "extensions": "DRX", "settings": "DRT", "rules": "DRR",
          "actors": "DRA"}
RECORD_ID = re.compile(r"^DR-([A-Z]{3})-(\d+)$")
CLOSED = {   # a column's closed list, where the design gives one
    ("fields", "kind"): ["value", "relation", "money", "state"],
    ("settings", "setting_scope"): ["store", "market", "plan"],
    ("rules", "kind"): ["invariant", "policy", "bound", "exception"],
    ("actors", "actor"): ["buyer", "merchant", "staff", "app", "partner", "platform", "outside party"],
    ("depends", "rests_as"): ["binds", "leaves open", "assumes", "reads"],
}
def item_id_re(f):
    return re.compile(rf"^{PREFIX[f]}-([A-Z]{{3}})-(\d+)$")


def cell(v):
    """(value, how held) of a platform cell, or None where it isn't `<value> | <how held>` with a listed how-held."""
    if " | " not in (v or ""):
        return None
    value, how = v.rsplit(" | ", 1)
    return (value.strip(), how.strip()) if how.strip() in HOW_HELD else None


def bases(v):
    return [b.strip() for b in (v or "").split(";") if b.strip()]


def presence(row):
    """({platform: how held} or None for a malformed cell, the platforms that hold it, those absent from a list)."""
    cells = {p: cell(row.get(p, "")) for p in PLATFORMS}
    if any(c is None for c in cells.values()):
        return None, [], []
    how = {p: c[1] for p, c in cells.items()}
    return how, [p for p in PLATFORMS if how[p] in PRESENT], [p for p in PLATFORMS if how[p] == ABSENT]


def compute_status(row):
    """The row's status (design, section 3, with the coordinator's rulings of 13 December), first rule that holds:
    disputed (meanings conflict); varies (meanings differ, or one platform holds it and another is absent from its
    complete list); inferred (the only basis is role); established (two or more hold it, a basis from standard, link
    or declared meaning, meanings same, and Salla or Zid among the holders wherever either holds it); open (otherwise).
    A malformed cell gives undecided:cells, which check_domain.py names."""
    how, holders, absent = presence(row)
    if how is None:
        return "undecided:cells"
    b = set(bases(row.get("basis")))
    meanings = (row.get("meanings") or "").strip()
    if meanings == "conflict":
        return "disputed"
    if meanings == "differ" or (holders and absent):
        return "varies"
    if b == {"role"}:
        return "inferred"
    sz = [p for p in ("salla", "zid") if how[p] != "not held"]
    if len(holders) >= 2 and b & ALIGNING and meanings == "same" and (not sz or any(p in holders for p in sz)):
        return "established"
    if not holders and absent:
        return "absent"                   # known: no platform holds it, and a complete list shows it absent
    return "open"


def read_tsv(path):
    with open(path, encoding="utf-8", newline="") as f:
        r = csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        rows = list(r)
    return (rows[0], rows[1:]) if rows else ([], [])


def write_tsv(path, head, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(head) + "\n")
        for r in rows:
            f.write("\t".join(r.get(h, "") for h in head) + "\n")


def part_dirs(domain, only=None):
    base = os.path.join(domain, "parts")
    if not os.path.isdir(base):
        return []
    return sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d)) and not d.startswith("_")
                  and (only is None or d in only))


def own_id(f, r):
    return r.get("id") if f in ROW_FILES else None


def merge(domain, only=None):
    """({file: [rows]}, problems), of every part or of the parts named in `only`."""
    problems, out = [], {f: [] for f in FILES}
    owner = {}                              # id -> part
    for part in part_dirs(domain, only):
        if not RECORD_ID.match(part):
            problems.append(f"parts/{part}: a part folder is named by its record's id, DR-<hub>-<n>")
            continue
        hub = RECORD_ID.match(part).group(1)
        if hub not in HUBS:
            problems.append(f"parts/{part}: hub {hub} is not one of {', '.join(HUBS)}")
            continue
        pdir = os.path.join(domain, "parts", part)
        for name in sorted(os.listdir(pdir)):
            if not name.endswith(".tsv"):
                continue
            f = name[:-4]
            where = f"parts/{part}/{name}"
            if f not in COLUMNS:
                problems.append(f"{where}: not one of the domain's files ({', '.join(FILES)})")
                continue
            head, rows = read_tsv(os.path.join(pdir, name))
            if head != COLUMNS[f]:
                problems.append(f"{where}: its columns are not the template's ({'status is computed by the merge' if 'status' in head and f != 'references' else 'see parts/_template/' + name})")
                continue
            for n, vals in enumerate(rows, start=2):
                if len(vals) != len(head):
                    problems.append(f"{where}:{n}: {len(vals)} cells, not {len(head)}")
                    continue
                r = dict(zip(head, vals))
                rid = own_id(f, r)
                if f == "records" and rid != part:
                    problems.append(f"{where}:{n}: records.tsv holds only its part's record ({part}), not {rid}")
                    continue
                if f in ROW_FILES and f != "records":
                    if r["record"] != part:
                        problems.append(f"{where}:{n}: {rid} names record {r['record']}: a part writes only its own record's rows")
                        continue
                    m = item_id_re(f).match(rid or "")
                    if not m or m.group(1) != hub:
                        problems.append(f"{where}:{n}: id {rid!r} is not {PREFIX[f]}-{hub}-<n>")
                        continue
                if rid:
                    if rid in owner:
                        problems.append(f"{where}:{n}: id {rid} is also in parts/{owner[rid]}")
                        continue
                    owner[rid] = part
                if f in ROW_FILES:
                    r["status"] = compute_status(r)
                r["part"] = part
                out[f].append(r)
    ids = {r["id"]: r["part"] for f in ROW_FILES for r in out[f]}
    for r in out["depends"]:
        if r["domain_id"] != "none" and ids.get(r["domain_id"]) != r["part"]:
            problems.append(f"parts/{r['part']}/depends.tsv: {r['decision_key']} rests on {r['domain_id']}, which is not one of the part's own ids")
    seen = collections.Counter((r["reference"], r["axis"]) for r in out["references"])
    for k, n in seen.items():
        if n > 1:
            problems.append(f"references.tsv: {k[0]} on axis {k[1]} is written {n} times across parts")
    return out, problems


def merged_head(f):
    return COLUMNS[f] + (["status"] if f in ROW_FILES else []) + ["part"]


def write_template(domain):
    for f in FILES:
        write_tsv(os.path.join(domain, "parts", "_template", f + ".tsv"), COLUMNS[f], [])


def main(argv):
    domain = argv[argv.index("--dir") + 1] if "--dir" in argv else DOMAIN
    if "--template" in argv:
        write_template(domain)
        print(f"wrote {len(FILES)} header-only files to {os.path.relpath(os.path.join(domain, 'parts', '_template'), ROOT)}")
        return 0
    out, problems = merge(domain)
    import check_domain                   # each part must pass its own check before anything lands
    for part in part_dirs(domain):
        problems += [f"{part}: {p}" for p in check_domain.check(domain, only=[part], merged_files=False)[0]]
    for p in problems:
        print("PROBLEM\t" + p)
    if problems:
        print(f"{len(problems)} problem(s): nothing written (each part passes check_domain.py --part <folder> first)")
        return 1
    for f in FILES:
        write_tsv(os.path.join(domain, f + ".tsv"), merged_head(f), out[f])
    st = collections.Counter(r["status"] for f in ROW_FILES for r in out[f])
    print(f"merged {len(part_dirs(domain))} parts: " + ", ".join(f"{f} {len(out[f])}" for f in FILES))
    print("status: " + (", ".join(f"{k} {v}" for k, v in sorted(st.items())) or "no rows"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
