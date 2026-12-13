# Tests method/domain_merge.py and method/check_domain.py (studies/class-model/briefs/DR-domain-design.md, sections 3 and
# 6, and section 4, step 7) on made-up part folders in a temporary domain folder, whose evidence keys cite the held
# sources at the repositories' commits. Each test names the rule; the ones marked MUST FAIL break one.
# Run: python3 -I method/test_domain_check.py
import os, shutil, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import domain_merge as M
import check_domain as C
import domain_keys as K

failures = []


def check(name, got, want):
    if got != want:
        failures.append(f"{name}: got {got!r}, want {want!r}")


def has(problems, text):
    return any(text in p for p in problems)


ADMIN = "structures/shopify/admin-graphql-schema/2026-10/items.jsonl"


def sh_key(tname, member=None):
    for r in K.view_index("observed-sh", K.head("observed-sh"), ADMIN).values():
        if r.get("name") == tname:
            if not member:
                return K.key("observed-sh", ADMIN, r["at"], sha=K.json_sha(r))
            i = next(i for i, f in enumerate(r["fields"]) if f["name"] == member)
            return K.key("observed-sh", ADMIN, r["at"], inside=f"/fields/{i}", sha=K.json_sha(r["fields"][i]))


def sa_key(comp, prop=None):
    ops = "structures/salla/docs-operations/md-openapi/items.jsonl"
    rows = K.jsonl_rows("observed-sa", K.head("observed-sa"), ops)
    line = next(n for n, r in enumerate(rows) if r["path"] == "/settlements/instant" and r["method"] == "get")
    p = f"/document/components/schemas/{comp}" + (f"/properties/{prop}" if prop else "")
    return K.key("observed-sa", ops, f"/{line}", inside=p, sha=K.json_sha(K.pointer(rows[line], p)))


def row(f, **kv):
    r = {h: "" for h in M.COLUMNS[f]}
    for p in M.PLATFORMS:
        r[p] = "- | not held"
    r["scope"] = "general"
    r.update(kv)
    return r


def write_part(domain, part, files):
    for f, rows in files.items():
        M.write_tsv(os.path.join(domain, "parts", part, f + ".tsv"), M.COLUMNS[f], rows)


def fixture(domain):
    payout = sh_key("ShopifyPaymentsPayout")
    settle = sa_key("Settlement")
    status_sh, status_sa = sh_key("ShopifyPaymentsPayout", "status"), sa_key("Settlement", "status")
    ev = lambda *e: " ;; ".join(f"{p} {i} <- {k}" for p, i, k in e)
    files = {
        "records": [row("records", id="DR-PAY-1", hub="PAY", record="Payout", cap_ids="CM-PAY-002",
                        shopify="ShopifyPaymentsPayout | stated in a complete list",
                        salla="GET /settlements/instant Settlement | stated in a complete list", basis="role", meanings="same",
                        evidence=ev(("shopify", "ShopifyPaymentsPayout", payout),
                                    ("salla", "GET /settlements/instant Settlement", settle)))],
        "fields": [
            row("fields", id="DRF-PAY-1", record="DR-PAY-1", field="status", kind="state",
                shopify="ShopifyPaymentsPayout.status | stated in a complete list",
                salla="GET /settlements/instant Settlement.status | stated in a complete list", basis="declared meaning",
                meanings="same",
                evidence=ev(("shopify", "ShopifyPaymentsPayout.status", status_sh),
                            ("salla", "GET /settlements/instant Settlement.status", status_sa))),
            row("fields", id="DRF-PAY-2", record="DR-PAY-1", field="the payout itself", kind="relation",
                shopify="ShopifyPaymentsPayout | stated in a complete list",
                salla="GET /settlements/instant Settlement | stated in a complete list", basis="role", meanings="same",
                evidence=ev(("shopify", "ShopifyPaymentsPayout", payout), ("salla", "GET /settlements/instant Settlement", settle))),
            row("fields", id="DRF-PAY-3", record="DR-PAY-1", field="payout threshold", kind="money", closes_by="capture"),
        ],
        "depends": [{"decision_key": k, "domain_id": "DRF-PAY-1" if k == "arch:first-3" else "none",
                     "rests_as": "binds" if k == "arch:first-3" else ""}
                    for k in sorted(C.decision_keys()[1])],
    }
    write_part(domain, "DR-PAY-1", files)
    open(os.path.join(domain, "parts", "DR-PAY-1", "notes.md"), "w").write(
        "# Notes\n\nThe payout threshold, DRF-PAY-3, is open until a capture.\n\nDRF-PAY-1 is held by two platforms.\n")
    return files


def run(domain, **kw):
    out, mp = M.merge(domain)
    if not mp:
        for f in M.FILES:
            M.write_tsv(os.path.join(domain, f + ".tsv"), M.merged_head(f), out[f])
    problems, notes = C.check(domain, **kw)
    return mp, problems


def main():
    # the status rule, case by case (design, section 3, with the coordinator's rulings of 13 December)
    st = lambda **kv: M.compute_status(row("fields", **kv))
    S, P, I, O = "stated in a complete list", "stated on a page", "seen in an instance", "observed in a delivery or a run"
    A = "absent from a complete list at its commit"
    check("meanings conflict: disputed, whatever else", st(shopify=f"a | {S}", salla=f"b | {S}", basis="standard",
                                                           meanings="conflict"), "disputed")
    check("meanings differ: varies", st(shopify=f"a | {S}", salla=f"b | {S}", basis="declared meaning", meanings="differ"), "varies")
    check("U2: one holds it, another is absent from its list: varies (presence differs), meanings same or not",
          st(shopify=f"a | {S}", zid=f"- | {A}", basis="link", meanings="same"), "varies")
    check("U5: two hold it, Salla absent from its list: varies",
          st(shopify=f"a | {S}", woocommerce=f"b | {S}", salla=f"- | {A}", basis="link", meanings="same"), "varies")
    check("role alone: inferred", st(shopify=f"a | {S}", salla=f"b | {S}", basis="role", meanings="same"), "inferred")
    check("two hold it, Salla among them, a basis other than role, meanings same: established",
          st(shopify=f"a | {S}", salla=f"b | {P}", basis="standard", meanings="same"), "established")
    check("U1: a cell seen in an instance holds it, as a stated one does",
          st(shopify=f"a | {S}", zid=f"b | {I}", basis="declared meaning", meanings="same"), "established")
    check("U1: a delivery holds it too", st(shopify=f"a | {O}", salla=f"b | {I}", basis="link", meanings="same"), "established")
    check("role beside another basis can establish", st(shopify=f"a | {S}", zid=f"b | {S}", basis="role; link",
                                                         meanings="same"), "established")
    check("two hold it, neither Salla nor Zid holds it: established (where held)",
          st(shopify=f"a | {S}", woocommerce=f"b | {S}", basis="declared meaning", meanings="same"), "established")
    check("Salla seen in an instance is among the holders: established",
          st(shopify=f"a | {S}", woocommerce=f"b | {S}", salla=f"c | {I}", basis="link", meanings="same"), "established")
    check("MUST NOT establish: meanings not given", st(shopify=f"a | {S}", salla=f"b | {S}", basis="standard"), "open")
    check("MUST NOT establish: U4, no basis", st(shopify=f"a | {S}", salla=f"b | {S}", meanings="same"), "open")
    check("nothing held: open", st(basis="declared meaning"), "open")
    check("one platform holds it, no other: open", st(shopify=f"a | {S}", basis="declared meaning"), "open")
    check("no holder, one or more absent from a complete list: absent", st(shopify=f"- | {A}", salla=f"- | {A}"), "absent")
    check("absent beside not held: absent", st(zid=f"- | {A}"), "absent")
    check("MUST NOT be absent: a holder beside an absent cell is varies", st(shopify=f"a | {S}", zid=f"- | {A}"), "varies")
    check("a malformed cell", st(shopify="a"), "undecided:cells")

    with tempfile.TemporaryDirectory() as d:
        M.write_template(d)
        check("the template holds the ten files, header only",
              sorted(os.listdir(os.path.join(d, "parts", "_template"))), sorted(f + ".tsv" for f in M.FILES))
        check("no template file has a status column but references'",
              [f for f in M.FILES if "status" in M.COLUMNS[f] and f != "references"], [])
        fixture(d)
        mp, problems = run(d, complete=True)
        check("the fixture merges", mp, [])
        check("the fixture passes every check, completeness included", problems, [])
        out, _ = M.merge(d)
        check("the merge computes each row's status",
              [(r["id"], r["status"]) for r in out["fields"]],
              [("DRF-PAY-1", "established"), ("DRF-PAY-2", "inferred"), ("DRF-PAY-3", "open")])

        # MUST FAIL: a role-based row claimed established, by hand in the merged file
        fp = os.path.join(d, "fields.tsv")
        good = open(fp, encoding="utf-8").read()
        open(fp, "w", encoding="utf-8").write(good.replace("\tinferred\tDR-PAY-1", "\testablished\tDR-PAY-1"))
        problems, _ = C.check(d)
        check("MUST FAIL: a role-based row claimed established in the merged file",
              (has(problems, "only basis is role is never established"), has(problems, "not what the parts merge to")), (True, True))
        open(fp, "w", encoding="utf-8").write(good)

        # MUST FAIL: a part that writes its own status
        pf = os.path.join(d, "parts", "DR-PAY-1", "fields.tsv")
        part_good = open(pf, encoding="utf-8").read()
        lines = part_good.split("\n")
        open(pf, "w").write("\n".join([lines[0] + "\tstatus"] + [l + "\testablished" for l in lines[1:] if l]) + "\n")
        _, mp = M.merge(d)
        check("MUST FAIL: a part file that writes status", has(mp, "status is computed by the merge"), True)
        open(pf, "w").write(part_good)

        # MUST FAIL: an evidence key under the wrong type (a payout field cited as Order's)
        files = fixture(d)
        bad = dict(files["fields"][0])
        bad["shopify"] = "Order.status | stated in a complete list"
        bad["evidence"] = bad["evidence"].replace("shopify ShopifyPaymentsPayout.status <-", "shopify Order.status <-")
        write_part(d, "DR-PAY-1", {"fields": [bad] + files["fields"][1:]})
        mp, problems = run(d)
        check("MUST FAIL: a payout field's key under type Order", has(problems, "is type ShopifyPaymentsPayout, not Order"), True)

        # MUST FAIL: an evidence item that isn't in its cell
        bad = dict(files["fields"][0])
        bad["shopify"] = "ShopifyPaymentsPayout.net | stated in a complete list"
        write_part(d, "DR-PAY-1", {"fields": [bad] + files["fields"][1:]})
        mp, problems = run(d)
        check("MUST FAIL: an evidence item not in the platform's cell", has(problems, "is not in shopify's cell"), True)

        # MUST FAIL: an open row without closes_by
        bad = dict(files["fields"][2], closes_by="")
        write_part(d, "DR-PAY-1", {"fields": files["fields"][:2] + [bad]})
        mp, problems = run(d)
        check("MUST FAIL: an open row without closes_by", has(problems, "names what would close it"), True)

        # MUST FAIL: a basis off the closed list, and a held cell with no evidence
        bad = dict(files["fields"][0], basis="similar name")
        bad2 = dict(files["fields"][1], evidence=files["fields"][1]["evidence"].split(" ;; ")[0])
        write_part(d, "DR-PAY-1", {"fields": [bad, bad2, files["fields"][2]]})
        mp, problems = run(d)
        check("MUST FAIL: a basis off the closed list", has(problems, "basis 'similar name' is not one of the closed list"), True)
        check("MUST FAIL: a held cell with no evidence entry", has(problems, "with no evidence entry for salla"), True)
        write_part(d, "DR-PAY-1", {"fields": files["fields"]})

        # MUST FAIL: meanings missing, or off its list, and no basis, where two or more hold it
        bad = dict(files["fields"][0], meanings="")
        bad2 = dict(files["fields"][1], meanings="alike", basis="")
        write_part(d, "DR-PAY-1", {"fields": [bad, bad2, files["fields"][2]]})
        mp, problems = run(d)
        check("MUST FAIL: two hold it and no meanings", has(problems, "DRF-PAY-1 (DR-PAY-1): two or more platforms hold it (shopify, salla): meanings"), True)
        check("MUST FAIL: meanings off its list", has(problems, "meanings 'alike' is not one of"), True)
        check("MUST FAIL: U4, two hold it and no basis", has(problems, "DRF-PAY-2 (DR-PAY-1): two or more platforms hold it, and it gives no basis"), True)

        # MUST FAIL: declared meaning on an item with no description of its own (an answer's value)
        ans = "raw/runs/20261008T122729Z-sweep-merchant-menus-ar/responses/1722.json"
        v = K.json_file("observed-sa", K.head("observed-sa"), ans)["data"]["total_balance"]
        akey = K.key("observed-sa", ans, "/data/total_balance", sha=K.json_sha(v))
        item = "GET api.salla.dev/admin/v2/store-wallet/wallet/summary $.data.total_balance"
        bad = dict(files["fields"][0], salla=f"{item} | seen in an instance",
                   evidence=files["fields"][0]["evidence"].split(" ;; ")[0] + f" ;; salla {item} <- {akey}")
        write_part(d, "DR-PAY-1", {"fields": [bad] + files["fields"][1:]})
        mp, problems = run(d)
        check("MUST FAIL: declared meaning, and a holder's item has no description",
              has(problems, "basis declared meaning, but salla"), True)

        # MUST FAIL: a description the extract gives that is not at its source
        write_part(d, "DR-PAY-1", {"fields": files["fields"]})
        sk = files["fields"][0]["evidence"].split(" ;; ")[1].split(" <- ")[1]
        os.makedirs(os.path.join(d, "extract"), exist_ok=True)
        with open(os.path.join(d, "extract", "salla.tsv"), "w", encoding="utf-8") as f:
            f.write("platform\tsurface\tsource\titem\ttype\tdescription\tkey\n")
            f.write(f"salla\tmerchant API\tdocs-operations\tGET /settlements/instant Settlement.status\tstring enum\t"
                    f"The status a payout was settled under, as no page says\t{sk}\n")
        mp, problems = run(d)
        check("MUST FAIL: a declared meaning's description not found at its source (quote_check.py --batch)",
              has(problems, "its description is not found at its source"), True)
        os.remove(os.path.join(d, "extract", "salla.tsv"))
        mp, problems = run(d)
        check("the fixture passes again", problems, [])

        # MUST FAIL: a hub off the list
        write_part(d, "DR-XYZ-1", {"records": [row("records", id="DR-XYZ-1", hub="XYZ", record="x", cap_ids="")]})
        _, mp = M.merge(d)
        check("MUST FAIL: a part folder whose hub is not one of the nine", has(mp, "hub XYZ is not one of"), True)
        shutil.rmtree(os.path.join(d, "parts", "DR-XYZ-1"))

        # the sixth status: an absent row needs no closes_by; meanings with fewer than two holders fails
        payout_ev = files["records"][0]["evidence"].split(" ;; ")[0]      # the type whose complete list of fields lacks it
        absent_row = row("fields", id="DRF-PAY-4", record="DR-PAY-1", field="instant payout fee", kind="money",
                         shopify="ShopifyPaymentsPayout.instantFee | absent from a complete list at its commit",
                         evidence=payout_ev)
        write_part(d, "DR-PAY-1", {"fields": files["fields"] + [absent_row]})
        mp, problems = run(d)
        check("an absent row, known, needs no closes_by", (has(problems, "DRF-PAY-4"), [r["status"] for r in M.merge(d)[0]["fields"]][-1]),
              (False, "absent"))
        write_part(d, "DR-PAY-1", {"fields": files["fields"] + [dict(absent_row, evidence="")]})
        mp, problems = run(d)
        check("MUST FAIL: an absent cell with no evidence of the list",
              has(problems, "is absent from a complete list at its commit with no evidence"), True)
        bad = dict(files["fields"][2], meanings="same")
        write_part(d, "DR-PAY-1", {"fields": files["fields"][:2] + [bad]})
        mp, problems = run(d)
        check("MUST FAIL: meanings where fewer than two platforms hold it",
              has(problems, "meanings 'same' where fewer than two platforms hold it"), True)

        # the gate: a part's own check (--part) must pass before the merge writes anything
        bad = dict(files["fields"][1], basis="")
        write_part(d, "DR-PAY-1", {"fields": [files["fields"][0], bad, files["fields"][2]]})
        for f in M.FILES:
            if os.path.exists(os.path.join(d, f + ".tsv")):
                os.remove(os.path.join(d, f + ".tsv"))
        check("MUST FAIL: the merge refuses to write a part whose check fails (no basis where two hold it)",
              (M.main(["--dir", d]), os.path.exists(os.path.join(d, "fields.tsv"))), (1, False))
        check("check_domain.py --part names the part's problem",
              C.main(["--part", os.path.join(d, "parts", "DR-PAY-1")]), 1)
        write_part(d, "DR-PAY-1", {"fields": files["fields"]})
        check("check_domain.py --part passes a good part, before any merged file exists",
              C.main(["--part", os.path.join(d, "parts", "DR-PAY-1")]), 0)
        check("the merge writes once every part passes", (M.main(["--dir", d]), os.path.exists(os.path.join(d, "fields.tsv"))), (0, True))

        # absence: the key cites a complete list, which must not name the item (inspection-DRB.md DRB-14)
        for cell, want in [("ShopifyPaymentsPayout.net | absent from a complete list at its commit", "it is not absent"),
                           ("- | absent from a complete list at its commit", "names the item looked for")]:
            write_part(d, "DR-PAY-1", {"fields": files["fields"] + [dict(absent_row, shopify=cell)]})
            mp, problems = run(d)
            check(f"MUST FAIL: an absent cell {cell.split(' |')[0]!r}", has(problems, want), True)
        ans = "raw/runs/20261008T122729Z-sweep-merchant-menus-ar/responses/1722.json"
        v = K.json_file("observed-sa", K.head("observed-sa"), ans)["data"]["total_balance"]
        akey = K.key("observed-sa", ans, "/data/total_balance", sha=K.json_sha(v))
        item = "GET api.salla.dev/admin/v2/store-wallet/wallet/summary $.data.total_balance"
        write_part(d, "DR-PAY-1", {"fields": files["fields"] + [dict(absent_row, shopify="- | not held",
                   salla="instant_fee | absent from a complete list at its commit", evidence=f"salla {item} <- {akey}")]})
        mp, problems = run(d)
        check("MUST FAIL: an absent cell citing an answer, which is no complete list",
              has(problems, "cites no list of select/complete-lists.tsv for salla"), True)
        write_part(d, "DR-PAY-1", {"fields": files["fields"]})

        # qualities (inspection-DRB.md DRB-6)
        q = {"id": "DRQ-PAY-1", "record": "DR-PAY-1", "cap_id": "CM-PAY-002", "platform": "salla",
             "quality": "settlement status", "value": "GET /settlements/instant Settlement.status",
             "kind": "attestation", "evidence": files["fields"][0]["evidence"].split(" ;; ")[1]}
        write_part(d, "DR-PAY-1", {"qualities": [q]})
        mp, problems = run(d)
        check("a quality row passes", problems, [])
        for change, want in [({"kind": "fee"}, "kind 'fee' is not one of"),
                             ({"value": "the settlement's state"}, "is not in its value"),
                             ({"platform": "zid"}, "its evidence is salla's, not zid's"),
                             ({"id": "DRQ-ORD-1"}, "is not DRQ-PAY-<n>")]:
            write_part(d, "DR-PAY-1", {"qualities": [dict(q, **change)]})
            mp, problems = run(d)
            check(f"MUST FAIL: a quality with {change}", has(problems + mp, want), True)
        os.remove(os.path.join(d, "parts", "DR-PAY-1", "qualities.tsv"))

        # notes.md read against every part's rows (DRB-8); ids per hub checked across folders by --part (DRB-9)
        write_part(d, "DR-PAY-2", {"records": [row("records", id="DR-PAY-2", hub="PAY", record="Balance", cap_ids="CM-PAY-002")],
                                   "fields": [row("fields", id="DRF-PAY-5", record="DR-PAY-2", field="x", kind="value",
                                                  closes_by="capture")]})
        open(os.path.join(d, "parts", "DR-PAY-1", "notes.md"), "w").write("DRF-PAY-5 is open until a capture.\n")
        check("notes may name another part's open row", C.check(d, only=["DR-PAY-1"], merged_files=False)[0], [])
        open(os.path.join(d, "parts", "DR-PAY-1", "notes.md"), "w").write("DRF-PAY-1 is in DR-PAY-2's sense unknown.\n")
        check("MUST FAIL: notes calling another part's established row unknown",
              has(C.check(d, only=["DR-PAY-1"], merged_files=False)[0], "but its row is established"), True)
        os.remove(os.path.join(d, "parts", "DR-PAY-1", "notes.md"))
        write_part(d, "DR-PAY-2", {"fields": [row("fields", id="DRF-PAY-1", record="DR-PAY-2", field="x", kind="value",
                                                  closes_by="capture")]})
        check("MUST FAIL: --part finds an id another folder of the hub already uses, before the merge",
              has(C.check(d, only=["DR-PAY-1"], merged_files=False)[0], "id DRF-PAY-1 is also in parts/DR-PAY-1"), True)
        shutil.rmtree(os.path.join(d, "parts", "DR-PAY-2"))

        # MUST FAIL: a duplicate id across two parts; a part writing another record's row
        write_part(d, "DR-PAY-2", {
            "records": [row("records", id="DR-PAY-2", hub="PAY", record="Balance", cap_ids="CM-PAY-002")],
            "fields": [row("fields", id="DRF-PAY-1", record="DR-PAY-2", field="dup", kind="value", closes_by="capture"),
                       row("fields", id="DRF-PAY-9", record="DR-PAY-1", field="other's", kind="value", closes_by="capture")]})
        _, mp = M.merge(d)
        check("MUST FAIL: a duplicate id across two parts", has(mp, "id DRF-PAY-1 is also in parts/DR-PAY-1"), True)
        check("MUST FAIL: a part writing another record's row", has(mp, "a part writes only its own record's rows"), True)
        shutil.rmtree(os.path.join(d, "parts", "DR-PAY-2"))

        # MUST FAIL: a depends row removed, so completeness fails
        files = fixture(d)
        write_part(d, "DR-PAY-1", {"depends": files["depends"][1:]})
        mp, problems = run(d, complete=True)
        check("MUST FAIL: a depends row removed: completeness fails",
              has(problems, f"{files['depends'][0]['decision_key']} has no row and no stated none (completeness)"), True)
        mp, problems = run(d)
        check("without --complete, the missing row is a note, not a problem", problems, [])
        write_part(d, "DR-PAY-1", {"depends": files["depends"] + [
            {"decision_key": "founder:2026-13-01 no such question", "domain_id": "DRF-PAY-1", "rests_as": "binds"},
            {"decision_key": "S02-R1", "domain_id": "DRF-PAY-7", "rests_as": "rests"}]})
        mp, problems = run(d)
        check("MUST FAIL: a decision key that resolves to nothing", has(problems, "no founder row, register row or architecture decision"), True)
        check("MUST FAIL: a depends row on an id no row holds",
              (has(mp, "rests on DRF-PAY-7, which is not one of the part's own ids"), has(problems, "rests_as 'rests'")), (True, True))
        write_part(d, "DR-PAY-1", {"depends": files["depends"]})

        # MUST FAIL: open items in prose
        nf = os.path.join(d, "parts", "DR-PAY-1", "notes.md")
        for text, want in [("Whether payouts can be held is unclear.", "an open item only in prose"),
                           ("DRF-PAY-1 is still unknown for Zid.", "but its row is established"),
                           ("See DRF-PAY-8 for the threshold.", "names DRF-PAY-8, which no row holds")]:
            open(nf, "w").write(text + "\n")
            mp, problems = run(d)
            check(f"MUST FAIL: prose: {text}", has(problems, want), True)
        open(nf, "w").write("DRF-PAY-3 is open until a capture.\n")
        mp, problems = run(d)
        check("prose naming an open row as open passes", problems, [])

    # EXAMPLE.md's rows pass the check (DRB-4), and the merge runs as a script under -I (DRB-16)
    import subprocess
    ex = M.example_rows()
    with tempfile.TemporaryDirectory() as d:
        for f, rows in ex.items():
            by = {}
            for r in rows:
                folder = r.get("record") if f in M.ITEM_FILES and f != "records" else r.get("id")
                folder = folder or ("DR-PAY-1")
                by.setdefault(folder if f not in ("depends", "references") else "DR-PAY-1", []).append(r)
            for part, rs in by.items():
                write_part(d, part, {f: rs})
        for part in M.part_dirs(d):
            check(f"EXAMPLE.md's rows of {part} pass check_domain.py --part", C.check(d, only=[part], merged_files=False)[0], [])
        st = {r["id"]: r["status"] for f in M.ROW_FILES for r in M.merge(d)[0][f]}
        check("EXAMPLE.md's event names its transition by the platform's own value (N-5)",
              ex["events"][0]["transition"], "OrderTransaction.status: SUCCESS")
        check("EXAMPLE.md's statuses", (st["DRF-PAY-1"], st["DRS-PAY-1"], st["DRE-EXT-1"], st["DR-PAY-1"]),
              ("established", "established", "varies", "inferred"))
        p = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "domain_merge.py"),
                            "--dir", d], capture_output=True, text=True)
        check("python3 -I method/domain_merge.py runs, and merges the example", (p.returncode, "ModuleNotFoundError" in p.stderr,
              os.path.exists(os.path.join(d, "qualities.tsv"))), (0, False, True))
    check("the template holds qualities.tsv and EXAMPLE.md",
          all(os.path.exists(os.path.join(M.DOMAIN, "parts", "_template", x)) for x in ("qualities.tsv", "EXAMPLE.md")), True)

    if failures:
        print(f"{len(failures)} failed:\n  " + "\n  ".join(failures))
        sys.exit(1)
    print("all domain_merge and check_domain tests pass")


if __name__ == "__main__":
    main()
