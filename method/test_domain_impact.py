"""Tests of the impact check and of the decision links' completeness (DR-domain-design.md, section 6, "Checks").

Usage: python3 -I method/test_domain_impact.py

1. In a shadow copy of the domain's merged files, one linked item's status is changed: `--compare` must list exactly
   the decisions linked to that item or to its record, as counted from the links themselves.
2. The same for an unlinked item of a linked record: it reaches the decisions linked to its record only.
3. An item linked by no decision, in a record linked by none: the list is empty.
4. The links with the one row of a required decision removed: the completeness check (check_domain.check_depends with
   complete=True) must fail on that decision, and pass on the links as they are.
Exits 1 on any failure.
"""
import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_domain as C  # noqa: E402
import domain_impact as I  # noqa: E402
import domain_merge as M  # noqa: E402


def shadow(changed_id):
    """A temporary copy of the merged files with `changed_id`'s status changed; returns its folder."""
    tmp = tempfile.mkdtemp(prefix="impact-")
    for f in M.ITEM_FILES:
        src = os.path.join(M.DOMAIN, f + ".tsv")
        if os.path.isfile(src):
            shutil.copy(src, tmp)
    for f in M.ITEM_FILES:
        p = os.path.join(tmp, f + ".tsv")
        if not os.path.isfile(p):
            continue
        head, rows = M.read_tsv(p)
        if "status" not in head:
            continue
        s, hit = head.index("status"), False
        for r in rows:
            if r[0] == changed_id:
                r[s] = "open" if r[s] != "open" else "established"
                hit = True
        if hit:
            M.write_tsv(p, head, [dict(zip(head, r)) for r in rows])
    return tmp


def expected(i, every, links):
    """Counted from the links: the decisions linked to the id or to its record."""
    rec = I.record_of(i, every[i])
    return sorted({(L["decision_key"], L["domain_id"]) for L in links if L["domain_id"] in (i, rec)})


def listed(tmp, every, links):
    changed = I.compare(I.items(tmp), every)
    return changed, sorted({(h[1], h[2]) for h in I.dependents(changed, every, links)})


def main():
    fails = []
    every = I.items(M.DOMAIN)
    links = I.read_links(os.path.join(M.ROOT, M.DEPENDS))
    linked = {L["domain_id"] for L in links}
    item_linked = next(i for i in sorted(linked) if i in every and every[i]["_file"] != "records"
                       and "status" in every[i])
    rec_linked = {i for i in linked if i in every and every[i]["_file"] == "records"}
    item_of_linked_record = next(i for i in sorted(every) if every[i]["_file"] not in ("records", "qualities")
                                 and every[i]["record"] in rec_linked and i not in linked)
    unlinked = next(i for i in sorted(every) if every[i]["_file"] not in ("records", "qualities")
                    and i not in linked and every[i]["record"] not in linked)
    for name, i in (("a linked item", item_linked), ("an item of a linked record", item_of_linked_record),
                    ("an unlinked item", unlinked)):
        tmp = shadow(i)
        try:
            changed, got = listed(tmp, every, links)
            want = expected(i, every, links)
            if changed != {i}:
                fails.append(f"{name} ({i}): the comparison found {sorted(changed)}, not only {i}")
            if got != want:
                fails.append(f"{name} ({i}): listed {got}, expected {want}")
            if name == "an unlinked item" and got:
                fails.append(f"{name} ({i}): listed {got}, expected nothing")
            if name != "an unlinked item" and not got:
                fails.append(f"{name} ({i}): listed nothing")
        finally:
            shutil.rmtree(tmp)
    keys, required = C.decision_keys(M.ROOT)
    problems, missing = C.check_depends(links, set(every), M.ROOT, complete=True)
    if problems:
        fails.append(f"the links as they are fail the completeness check: {problems[:3]}")
    counts = {}
    for L in links:
        counts[L["decision_key"]] = counts.get(L["decision_key"], 0) + 1
    single = next((k for k in sorted(required) if counts.get(k) == 1), None)
    if single is None:
        fails.append("no required decision has a single row to remove")
    else:
        fewer = [L for L in links if L["decision_key"] != single]
        problems, missing = C.check_depends(fewer, set(every), M.ROOT, complete=True)
        if single not in missing or not any(single in p for p in problems):
            fails.append(f"removing {single}'s one row did not fail the completeness check")
    for f in fails:
        print("FAIL\t" + f)
    print(f"{len(fails)} failure(s); items tried: {item_linked}, {item_of_linked_record}, {unlinked}; removed: {single}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
