"""Which record the pilot carries (studies/class-model/briefs/PL-pilot.md, section 2), and the counts the brief quotes.
A script of the pilot's own: it goes when the pilot is closed.

Usage: python3 -I method/pilot_select.py            the conditions, the records that meet them, and the choice
       python3 -I method/pilot_select.py --measures the record's own counts against the medians of all records
       python3 -I method/pilot_select.py --f1       findings.tsv F-1: relation fields whose `shape` names a target record
       python3 -I method/pilot_select.py --layers   the 25 rows of other records the layer reading adds (section 5)
       python3 -I method/pilot_select.py --sheet FILE   the first reader's rows, the record's and those 25, in one mixed
                                                    order, without the labels that would tell the answer

Reads only the domain's tables, merged/capabilities.tsv and upward-pull-suspects.tsv. Only --sheet writes, to FILE.

A record is eligible when each check of briefs/PL-acceptance.md section 1 that needs a kind of row would have one
(CONDITIONS), and none of its rows rests on a suspect source, a condition of the brief's own.
Among the eligible, the choice is the one nearest the medians of all records: the mean, over MEASURES, of the distance
from the median divided by the interquartile range (the full range where that is 0). Four narrower sets of measures and
two other scales are printed beside it, so a reader sees how far the choice rests on this one.
The conditions were first written after a look at the ranking, and corrected on the inspection (inspection-PL.md, PL-12).
"""
import csv, hashlib, os, re, statistics as st, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = os.path.join(ROOT, "studies/class-model/domain")
CAPABILITIES = os.path.join(ROOT, "studies/class-model/merged/capabilities.tsv")
SUSPECTS = os.path.join(ROOT, "studies/class-model/upward-pull-suspects.tsv")
TABLES = ["fields", "states", "events", "extensions", "settings", "rules", "actors"]
PLATFORMS = ["shopify", "salla", "zid", "woocommerce", "bigcommerce"]

# A reading, made by the brief's author from the events' and states' own text: the events that report a move into or out
# of a state the same record holds as a row. Read only for the records that meet every other condition.
MOVES = {
    "DR-CAT-1": ["DRE-CAT-3", "DRE-CAT-4", "DRE-CAT-5"],
    "DR-CUS-1": ["DRE-CUS-4", "DRE-CUS-5", "DRE-CUS-12"],
    "DR-EXT-4": ["DRE-EXT-21"],
    "DR-EXT-5": ["DRE-EXT-24", "DRE-EXT-27"],
    "DR-INV-1": ["DRE-INV-4", "DRE-INV-5"],
    "DR-INV-2": ["DRE-INV-9", "DRE-INV-10"],
    "DR-INV-3": ["DRE-INV-12", "DRE-INV-13", "DRE-INV-14", "DRE-INV-18"],
    "DR-MKT-1": ["DRE-MKT-3", "DRE-MKT-4"],
    "DR-ORD-1": ["DRE-ORD-3", "DRE-ORD-4"],
    "DR-ORD-3": ["DRE-ORD-21", "DRE-ORD-24"],
    "DR-ORD-4": ["DRE-ORD-503", "DRE-ORD-504", "DRE-ORD-506", "DRE-ORD-507", "DRE-ORD-508"],
    "DR-ORD-5": ["DRE-ORD-527"],
    "DR-ORD-6": ["DRE-ORD-532", "DRE-ORD-533", "DRE-ORD-534", "DRE-ORD-535", "DRE-ORD-537"],
}
CONDITIONS = [
    ("a relation field", lambda m: m["relations"] >= 1),
    ("two states or more", lambda m: m["states"] >= 2),
    ("an event", lambda m: m["events"] >= 1),
    ("an actor row", lambda m: m["actors"] >= 1),
    ("a capability with a parent in the map", lambda m: m["parented"] >= 1),
    ("a row whose meanings differ or conflict", lambda m: m["differ"] >= 1),
    ("a row Shopify is not shown to hold", lambda m: m["shopify_not_held"] >= 1),
    ("no suspect row (the brief's own)", lambda m: m["suspects"] == 0),
]
# Rows the design gives as examples of a layer (briefs/DR-needs-design.md, section 3): never in the sample.
EXAMPLES = {"DRF-ORD-1", "DRT-ORD-1", "DRT-CUS-19", "DRF-ORD-532"}
MEASURES = TABLES + ["relations", "differ", "shopify_share", "others_share", "capabilities", "qualities"]
OTHER_SETS = {
    "the seven tables": TABLES,
    "the tables and what is held": TABLES + ["shopify_share", "others_share"],
    "the tables, what is held, capabilities": TABLES + ["shopify_share", "others_share", "capabilities"],
    "rows, what is held, capabilities": ["rows", "shopify_share", "others_share", "capabilities"],
}


def rows_of(path):
    csv.field_size_limit(10 ** 9)
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def held(cell):
    return cell.strip() not in ("", "-") and "not held" not in cell and "absent from" not in cell


def measure():
    records = {r["id"]: r for r in rows_of(f"{DOMAIN}/records.tsv")}
    tables = {t: [r for r in rows_of(f"{DOMAIN}/{t}.tsv") if r.get("status")] for t in TABLES}
    qualities = rows_of(f"{DOMAIN}/qualities.tsv")
    suspects = {r["id"] for r in rows_of(SUSPECTS)}
    parent = {c["cap_id"]: c["parent"].strip() for c in rows_of(CAPABILITIES)}
    out = {}
    for i, rec in records.items():
        own = {t: [r for r in tables[t] if r["record"] == i] for t in TABLES}
        every = [r for t in TABLES for r in own[t]]
        n = len(every) or 1
        m = {t: len(own[t]) for t in TABLES}
        m.update(rows=len(every), relations=sum(r["kind"] == "relation" for r in own["fields"]),
                 differ=sum(r["meanings"] in ("differ", "conflict") for r in every),
                 shopify_not_held=sum(not held(r["shopify"]) for r in every),
                 shopify_share=sum(held(r["shopify"]) for r in every) / n,
                 others_share=sum(held(r[p]) for r in every for p in PLATFORMS[1:]) / (4 * n),
                 capabilities=len([c for c in re.split(r"[;,\s]+", rec["cap_ids"]) if c]),
                 parented=sum(bool(parent.get(c)) for c in re.split(r"[;,\s]+", rec["cap_ids"]) if c),
                 qualities=sum(q["record"] == i for q in qualities),
                 suspects=sum(r["id"] in suspects for r in every) + (i in suspects))
        out[i] = m
    return records, tables, out


def order(ms, keys, scale="iqr"):
    """The records, nearest the medians first."""
    dist = {i: 0.0 for i in ms}
    for k in keys:
        v = [m[k] for m in ms.values()]
        med, full = st.median(v), (max(v) - min(v)) or 1
        if scale == "iqr":
            q = st.quantiles(v, n=4); width = (q[2] - q[0]) or full
        else:
            width = st.pstdev(v) or 1 if scale == "sd" else full
        for i in ms:
            dist[i] += abs(ms[i][k] - med) / width / len(keys)
    return sorted(ms, key=lambda i: (dist[i], i))


def stratum(table, row):
    """The kind of Shopify cell a row has today. It spreads the layer sample; it is never shown to a reader."""
    cell, last = row["shopify"], row["shopify"].split(" | ")[-1].strip()
    if last in ("an extension it names", "outside the platform"):
        return "an extension or outside"
    if last in ("elsewhere in its model", "computed"):
        return "held another way"
    if not held(cell):
        return "not shown to be held" if any(held(row[p]) for p in PLATFORMS[1:]) else None
    return "a setting" if table == "settings" else "held as itself"


def layer_sample(tables, record, each=5, seed="PL-pilot"):
    """`each` rows of every stratum, from records other than the pilot's: the lowest sha256 of seed and id."""
    left_out = EXAMPLES | {r["id"] for r in rows_of(SUSPECTS)}
    strata = {}
    for t in TABLES:
        for r in tables[t]:
            s = stratum(t, r)
            if r["record"] != record and s and r["id"] not in left_out:
                strata.setdefault(s, []).append(r["id"])
    key = lambda i: hashlib.sha256(f"{seed} {i}".encode()).hexdigest()
    return {s: (len(ids), sorted(ids, key=key)[:each]) for s, ids in sorted(strata.items())}


SHEET = ["id", "record", "kind_of_row", "item", "other_columns"] + PLATFORMS + ["basis", "meanings", "scope", "evidence"]
ITEM = {"fields": "field", "states": "state", "events": "transition", "extensions": "point", "settings": "setting",
        "rules": "rule", "actors": "action", "records": "record"}


def sheet(records, tables, choice, path, seed="PL-pilot"):
    """The first reader's rows. Left out: `status`, and a cell's third part, which names how the platform realizes the
    item and so nearly names the layer. The order is the sha256 of seed and id, so the sample doesn't stand apart."""
    realized = ("elsewhere in its model", "computed", "an extension it names", "outside the platform")
    drawn = {i for _, ids in layer_sample(tables, choice).values() for i in ids}
    rows = [("records", dict(records[choice], record=choice, item=records[choice]["record"]))]
    rows += [(t, r) for t in TABLES for r in tables[t] if r["record"] == choice or r["id"] in drawn]
    rows.sort(key=lambda x: hashlib.sha256(f"{seed} {x[1]['id']}".encode()).hexdigest())
    skip = set(SHEET) | {"status", "part", "vp_id", "binding_time", "closes_by", "settled_when", "hub"}
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(SHEET) + "\n")
        for t, r in rows:
            out = {c: r.get(c, "") for c in SHEET}
            out.update(kind_of_row=t, item=r.get("item") or r[ITEM[t]])
            out["other_columns"] = "; ".join(f"{k}: {v}" for k, v in r.items() if v and k not in skip and k != ITEM[t])
            for p in PLATFORMS:
                parts = out[p].split(" | ")
                out[p] = " | ".join(parts[:-1] if parts[-1].strip() in realized else parts)
            f.write("\t".join(out[c] for c in SHEET) + "\n")
    print(f"{len(rows)} rows written: {len(rows) - len(drawn)} of {choice}, {len(drawn)} of other records")


def chosen(ms):
    return min((i for i in ms if i in MOVES and all(ok(ms[i]) for _, ok in CONDITIONS)), key=order(ms, MEASURES).index)


def main(argv):
    records, tables, ms = measure()
    if len(argv) == 2 and argv[0] == "--sheet":
        sheet(records, tables, chosen(ms), argv[1])
        return 0
    if argv == ["--f1"]:
        rel = [r for r in tables["fields"] if r["kind"] == "relation"]
        named = [r for r in rel if re.search(r"DR-[A-Z]{3}-[0-9]+", r["shape"])]
        print(f"relation fields: {len(rel)}; naming a target record: {len(named)}; naming none: {len(rel) - len(named)}")
        return 0
    if argv == ["--layers"]:
        choice = chosen(ms)
        for s, (n, ids) in layer_sample(tables, choice).items():
            print(f"{s} ({n} rows): " + ", ".join(ids))
        return 0
    if argv and argv != ["--measures"]:
        print(__doc__); return 2
    print(f"records: {len(ms)}")
    left = list(ms)
    for name, ok in CONDITIONS:
        left = [i for i in left if ok(ms[i])]
        alone = sum(ok(m) for m in ms.values())
        print(f"  {name}: {alone} records meet it; {len(left)} meet it and those above")
    unread = [i for i in left if i not in MOVES]
    left = [i for i in left if i in MOVES]
    print(f"  an event that moves one of its states (a reading): {len(left)} meet all; none among: {', '.join(unread) or '-'}")
    ranked = order(ms, MEASURES)
    print("eligible, nearest the medians first:")
    for i in sorted(left, key=ranked.index):
        print(f"  {i} {records[i]['record']}: {ranked.index(i) + 1} of {len(ms)}, {ms[i]['rows']} rows")
    choice = chosen(ms)
    print(f"choice: {choice}")
    for name, _ in CONDITIONS:
        rest = [i for i in MOVES if all(ok(ms[i]) for n, ok in CONDITIONS if n != name)]
        if min(rest, key=ranked.index) != choice:
            print(f"without the condition '{name}': {min(rest, key=ranked.index)}")
    print("the nearest eligible record by other measures:")
    for name, keys in [("all measures", MEASURES)] + list(OTHER_SETS.items()):
        print(f"  {name}: " + ", ".join(f"{s} {min(left, key=order(ms, keys, s).index)}" for s in ("iqr", "sd", "range")))
    places = [order(ms, k, s).index("DR-ORD-10") + 1 for k in [MEASURES] + list(OTHER_SETS.values()) for s in ("iqr", "sd", "range")]
    print(f"DR-ORD-10: place {min(places)} to {max(places)} of {len(ms)} over the same 15 orders; "
          f"fails: {', '.join(n for n, ok in CONDITIONS if not ok(ms['DR-ORD-10'])) or '-'}")
    if argv:
        print("measure\tmedian\t" + choice + "\tDR-ORD-10")
        for k in ["rows"] + MEASURES + ["shopify_not_held", "parented", "suspects"]:
            print(f"{k}\t{st.median(m[k] for m in ms.values()):.2f}\t{ms[choice][k]:.2f}\t{ms['DR-ORD-10'][k]:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
