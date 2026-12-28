# Tests method/domain_merge.py and method/check_domain.py (studies/class-model/briefs/DR-domain-design.md, sections 3 and
# 6, and section 4, step 7) on made-up part folders in a temporary domain folder, whose evidence keys cite the held
# sources at the repositories' commits. Each test names the rule; the ones marked MUST FAIL break one.
# The decision links and the decisions they name are a fixture too (decision_root): neither architecture/plan.md nor
# architecture/depends.tsv is read from the working tree.
# Run: python3 -I method/test_domain_check.py
import atexit, os, shutil, sys, tempfile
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


# The decisions a link may name, in a fixture tree of the shapes check_domain.decision_keys reads: founder-decisions.tsv
# (founder:<date> <question>), a subject's register (its ids) and an architecture plan whose first decisions
# (arch:first-<n>) and section 7's rulings (arch:ruling:<heading>) completeness requires. The tree also holds the
# merged capabilities, copied as they are, the one other file the check reads from its root.
FOUNDER_COLUMNS = ["date", "gate", "question", "decision", "basis"]
FOUNDER_ROW = {"date": "2026-10-25", "gate": "G1", "question": "Decision 1: a fixture's question?",
               "decision": "a fixture's decision", "basis": "this test"}
FOUNDER_KEY = f"founder:{FOUNDER_ROW['date']} {FOUNDER_ROW['question']}"
REGISTER_COLUMNS = ["id", "kind", "vp_id", "question", "answer", "drivers", "evidence", "alternatives", "trade_off",
                    "rationale_at", "status", "reopens_when"]
RULINGS = ["A fixture's first ruling", "A fixture's second ruling"]
PLAN = f"""# An architecture plan (a test fixture)

## 3. What comes first

**The decisions that cut across every area come first,** in the fixture's order:
1. the first cross-cutting decision;
2. the second;
3. the third, which the fixture's payout status binds;
4. the fourth.

## 7. What this plan decides

### {RULINGS[0]}

The ruling's text.

### {RULINGS[1]}

The ruling's text.

## Sources
"""
REQUIRED = {f"arch:first-{n}" for n in range(1, 5)} | {f"arch:ruling:{h}" for h in RULINGS}


def write_decisions(root, plan=True):
    """The fixture tree at `root`; with plan False, no architecture/ at all."""
    M.write_tsv(os.path.join(root, "founder-decisions.tsv"), FOUNDER_COLUMNS, [FOUNDER_ROW])
    M.write_tsv(os.path.join(root, "studies", "subjects", "S-02", "register.tsv"), REGISTER_COLUMNS,
                [{"id": "S02-R1", "kind": "driver", "question": "a fixture's register question"}])
    caps = os.path.join("studies", "class-model", "merged", "capabilities.tsv")
    os.makedirs(os.path.dirname(os.path.join(root, caps)), exist_ok=True)
    shutil.copy(os.path.join(M.ROOT, caps), os.path.join(root, caps))
    if plan:
        os.makedirs(os.path.join(root, "architecture"), exist_ok=True)
        open(os.path.join(root, "architecture", "plan.md"), "w", encoding="utf-8").write(PLAN)


_ROOT = []


def decision_root():
    """The fixture tree, with its plan: made once, removed at exit."""
    if not _ROOT:
        _ROOT.append(tempfile.mkdtemp(prefix="decisions-"))
        atexit.register(shutil.rmtree, _ROOT[0], True)
        write_decisions(_ROOT[0])
    return _ROOT[0]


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
    # Salla's settled status by its enum value's own description: the property's own, "The settlement status", only
    # restates its name (tool fix 4), so it is no description
    status_sh, status_sa = sh_key("ShopifyPaymentsPayout", "status"), sa_key("Settlement", "status/enum/2")
    ev = lambda *e: " ;; ".join(f"{p} {i} <- {k}" for p, i, k in e)
    files = {
        "records": [row("records", id="DR-PAY-1", hub="PAY", record="Payout", cap_ids="CM-PAY-002",
                        shopify="ShopifyPaymentsPayout | stated in a complete list",
                        salla="GET /settlements/instant Settlement | stated in a complete list", basis="role: shopify, salla", meanings="same",
                        evidence=ev(("shopify", "ShopifyPaymentsPayout", payout),
                                    ("salla", "GET /settlements/instant Settlement", settle)))],
        "fields": [
            row("fields", id="DRF-PAY-1", record="DR-PAY-1", field="status", kind="state",
                shopify="ShopifyPaymentsPayout.status | stated in a complete list",
                salla="GET /settlements/instant Settlement.status = settled | stated in a complete list", basis="declared meaning: shopify, salla",
                meanings="same",
                evidence=ev(("shopify", "ShopifyPaymentsPayout.status", status_sh),
                            ("salla", "GET /settlements/instant Settlement.status = settled", status_sa))),
            row("fields", id="DRF-PAY-2", record="DR-PAY-1", field="the payout itself", kind="relation",
                shopify="ShopifyPaymentsPayout | stated in a complete list",
                salla="GET /settlements/instant Settlement | stated in a complete list", basis="role: shopify, salla", meanings="same",
                evidence=ev(("shopify", "ShopifyPaymentsPayout", payout), ("salla", "GET /settlements/instant Settlement", settle))),
            row("fields", id="DRF-PAY-3", record="DR-PAY-1", field="payout threshold", kind="money", closes_by="capture"),
        ],
    }
    write_part(domain, "DR-PAY-1", files)
    # the decision links, outside the domain's folder (architecture/depends.tsv): never a part's file. One row for each
    # decision the fixture tree's plan requires, and a founder row's link, as the trace's keys were
    files["depends"] = [{"decision_key": k, "domain_id": "DRF-PAY-1" if k == "arch:first-3" else "none",
                         "rests_as": "binds" if k == "arch:first-3" else ""}
                        for k in sorted(C.decision_keys(decision_root())[1])]
    files["depends"].append({"decision_key": FOUNDER_KEY, "domain_id": "DR-PAY-1", "rests_as": "reads"})
    write_depends(domain, files["depends"])
    open(os.path.join(domain, "parts", "DR-PAY-1", "notes.md"), "w").write(
        "# Notes\n\nThe payout threshold, DRF-PAY-3, is open until a capture.\n\nDRF-PAY-1 is held by two platforms.\n")
    return files


def depends_path(domain):
    """The test's architecture/depends.tsv, in the temporary folder but outside what the merge reads (parts/)."""
    return os.path.join(domain, "architecture", "depends.tsv")


def write_depends(domain, rows):
    M.write_tsv(depends_path(domain), M.DEPENDS_COLUMNS, rows)


def merge_written(domain):
    """The merge, its files written into the domain unless it refuses; returns its problems."""
    out, mp = M.merge(domain)
    if not mp:
        for f in M.FILES:
            M.write_tsv(os.path.join(domain, f + ".tsv"), M.merged_head(f), out[f])
    return mp


def whole(domain, **kw):
    """(problems, notes) of the whole domain's check: its links read from the test's file, its decisions from the
    fixture tree."""
    return C.check(domain, **{"root": decision_root(), "depends": depends_path(domain), **kw})


def run(domain, **kw):
    mp = merge_written(domain)
    problems, notes = whole(domain, **kw)
    return mp, problems


ZID_070 = "evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/070-docs.zid.sa/raw.txt"
ZID_067 = "evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/067-docs.zid.sa/raw.txt"


def zid_key(path, a, b=None, inside=None):
    data = K.show("sharrwah-knowledge-map", K.head("sharrwah-knowledge-map"), path)
    ls = K.text_lines(data)
    if inside is None:
        return K.key("sharrwah-knowledge-map", path, f"L{a}", sha=K.lines_sha(ls[a - 1]))
    v = K.pointer(K.yaml_doc("\n".join(ls[a - 1:b])), inside)
    return K.key("sharrwah-knowledge-map", path, f"L{a}-L{b}", inside=inside, sha=K.json_sha(v))


def first_run_fixes():
    import domain_statements as D
    S = "stated in a complete list"

    # 3. Zid's complete lists: each matches only its own files; absence from the webhooks page is judged by that page
    l26 = zid_key(ZID_070, 26)
    check("absence from Zid's webhooks page: a word other pages hold, the page doesn't (MUST NOT be judged by the OpenAPI set)",
          C.check_absent("zid", "refund", l26), [])
    check("MUST FAIL: absence from the webhooks page of a topic it names, by the webhooks page",
          [x for x in C.check_absent("zid", "order.create", l26)], ["the complete list webhooks page names 'order.create': it is not absent"])
    rel67 = K.parse_key(next(r[6] for r in [l.split("\t") for l in open(os.path.join(M.DOMAIN, "extract", "zid.tsv"), encoding="utf-8")]
                             if "067-docs.zid.sa" in r[6]))
    lines67 = K.LINES.match(rel67["loc"])
    k67 = zid_key(ZID_067, int(lines67.group(1)), int(lines67.group(2)), inside="/components/schemas/ResponseEnvelopMessage")
    check("absence from Zid's OpenAPI set: an item no OpenAPI page names", C.check_absent("zid", "dispute", k67), [])
    check("MUST FAIL: absence from the OpenAPI set of a word an OpenAPI page names",
          C.check_absent("zid", "refund", k67), ["the complete list OpenAPI set names 'refund': it is not absent"])
    check("the OpenAPI set's files are its pages holding an OpenAPI document, the webhooks page not among them",
          (C.holds_openapi(K.show("sharrwah-knowledge-map", K.head("sharrwah-knowledge-map"), ZID_067)),
           C.holds_openapi(K.show("sharrwah-knowledge-map", K.head("sharrwah-knowledge-map"), ZID_070))), (True, False))

    # 8. nothing from outside the reference platforms steers the rows
    r = lambda **kv: row("rules", **dict(dict(id="DRR-PAY-1", record="DR-PAY-1", kind="policy", closes_by="capture"), **kv))
    out = lambda x: C.check_outside("rules.tsv DRR-PAY-1", x, "rules")
    for text in ["Sharrwah needs a payout schedule", "the payout is Sharrwah's to decide", "as for Sharrwah.",
                 "payouts in Yemen", "a Yemeni bank", "as the founder ruled", "Decision 1 holds it", "before G2",
                 "at GM", "S-04 lands here", "S01 lands here"]:
        check(f"MUST FAIL: a rule naming {text!r}", bool(out(r(rule=text))), True)
    for text in ["fake-demo-sharrwah ORDER_TRANSACTIONS_CREATE | stated in a complete list",
                 "sharrwah.myshopify.com answers it | seen in an instance", "the capture sharrwah@demo holds it | seen in an instance"]:
        check(f"a store's name or a capture's folder is no subject: {text.split(' |')[0]!r}", out(r(rule="x", shopify=text)), [])
    check("a key naming this repository is no subject",
          out(r(rule="x", evidence="shopify a <- sharrwah-knowledge-map@abc1234:x.txt L1")), [])
    check("MUST FAIL (DRC-15): closes_by naming Sharrwah's decision fails the steering check",
          bool(out(r(rule="x", closes_by="Sharrwah's decision"))), True)
    check("MUST FAIL (DRC-15): Sharrwah's decision is no closes_by value",
          ("Sharrwah's decision" in M.CLOSES_BY, M.CLOSES_BY), (False, ["capture", "law"]))
    check("closes_by capture passes the steering check", out(r(rule="x", closes_by="capture")), [])
    check("MUST FAIL: settled_when naming Sharrwah", bool(out(r(rule="x", settled_when="when Sharrwah picks"))), True)
    check("an evidence item in a platform's cell is the platform's words (a list's country)",
          out(r(rule="x", salla="countries Yemen | stated in a complete list", evidence="salla countries Yemen <- k")), [])
    check("MUST FAIL: a platform's cell naming the founder beyond its item",
          bool(out(r(rule="x", salla="countries | stated in a complete list, as the founder wants", evidence="salla countries <- k"))), True)
    check("the word list is written in the script", [w for w, _ in C.OUTSIDE][:3],
          ["Sharrwah as a subject", "Yemen", "the founder"])

    # 1, 2 and 9, on the fixture's part folder
    with tempfile.TemporaryDirectory() as d:
        files = fixture(d)
        status_sh = files["fields"][0]["evidence"].split(" ;; ")[0]
        cod_key, why = D.translate("observed-sa@145f137:structures/salla/dashboard-translations/en/settings.json",
                                   'key "shipping/shipping.cod" (settings centre section, items.jsonl line 746)')
        check("a translation's key written in its locator resolves (7)", (bool(cod_key), why), (True, ""))
        cod = row("fields", id="DRF-PAY-4", record="DR-PAY-1", field="cash on delivery", kind="value",
                  shopify="ShopifyPaymentsPayout.status | stated in a complete list", salla="Cash on delivery | stated on a page",
                  basis="declared meaning: shopify, salla", meanings="same",
                  evidence=f"{status_sh} ;; salla Cash on delivery <- {cod_key}")
        write_part(d, "DR-PAY-1", {"fields": files["fields"] + [cod]})
        mp, problems = run(d)
        check("MUST FAIL: declared meaning on a cited page value no statement names (no description of its own)",
              has(problems, "DRF-PAY-4 (DR-PAY-1): basis declared meaning, but salla Cash on delivery has no description"), True)
        os.makedirs(os.path.join(d, "select"), exist_ok=True)
        with open(os.path.join(d, "select", "money-PAY-statements.tsv"), "w", encoding="utf-8") as fh:
            fh.write("cap_id\tplatform\tkey\tidentifier\tselected_by\tcite_key\tcite_note\tstatement\n")
            fh.write(f"CM-PAY-002\tsalla\tSA-C-116/where/SA-S-1765\t\tregional witness\t{cod_key}\t\t"
                     f"\"shipping/shipping.cod\":\"Cash on delivery\"\n")
        mp, problems = run(d)
        check("1: a statement cited by its cite_key, the item a verbatim phrase of it, carries declared meaning",
              [x for x in problems if "DRF-PAY-4" in x], [])
        check("1: its status is established", next(x["status"] for x in M.merge(d)[0]["fields"] if x["id"] == "DRF-PAY-4"),
              "established")
        write_part(d, "DR-PAY-1", {"fields": files["fields"] + [dict(cod, salla="Cash on delivery only | stated on a page",
                   evidence=f"{status_sh} ;; salla Cash on delivery only <- {cod_key}")]})
        mp, problems = run(d)
        check("MUST FAIL: a phrase the statement's value does not hold", has(problems, "salla Cash on delivery only: its key does not resolve"), True)

        # 2. the basis names its platforms
        for basis, want in [("declared meaning", "does not name its platforms"),
                            ("standard; role", "does not name its platforms"),
                            ("declared meaning: shopify", "the basis names no group for salla"),
                            ("declared meaning: shopify, salla, zid", "names zid, which does not hold the item"),
                            ("declared meaning: shopify, salla; role: salla", "names salla in two groups"),
                            ("declared meaning: shopify, sala", "names 'sala', which is not one of")]:
            write_part(d, "DR-PAY-1", {"fields": [dict(files["fields"][0], basis=basis)] + files["fields"][1:]})
            mp, problems = run(d)
            check(f"MUST FAIL: basis {basis!r}", has(problems, want), True)

        # 9. quoted text in a cell or a rule is found verbatim in a source the row cites
        ok_cell = dict(files["fields"][0], shopify='ShopifyPaymentsPayout.status, "The transfer status of the payout." | ' + S)
        bad_cell = dict(files["fields"][0], shopify='ShopifyPaymentsPayout.status, "settled every Friday" | ' + S)
        rule = row("rules", id="DRR-PAY-1", record="DR-PAY-1", kind="policy", closes_by="capture",
                   rule='a payout has "The transfer status of the payout."', shopify=f"ShopifyPaymentsPayout.status | {S}",
                   evidence=status_sh)
        write_part(d, "DR-PAY-1", {"fields": [ok_cell] + files["fields"][1:], "rules": [rule]})
        mp, problems = run(d)
        check("9: a cell's and a rule's quoted text found at the source cited passes", problems, [])
        write_part(d, "DR-PAY-1", {"fields": [bad_cell] + files["fields"][1:],
                                   "rules": [dict(rule, rule='a payout is "paid out on Fridays only"')]})
        mp, problems = run(d)
        check("MUST FAIL: a cell quoting text its source does not hold",
              has(problems, "shopify's cell quotes 'settled every Friday': the quoted text is not found verbatim"), True)
        check("MUST FAIL: a rule quoting text no cited source holds",
              has(problems, "the rule quotes 'paid out on Fridays only': the quoted text is not found verbatim"), True)
        os.remove(os.path.join(d, "parts", "DR-PAY-1", "rules.tsv"))

        # a range of ids in notes.md names every row between its ends (part 5 of step 6 found the gap)
        with tempfile.TemporaryDirectory() as nt:
            nf = os.path.join(nt, "notes.md")
            st = {"DRS-MKS-6": "open", "DRS-MKS-7": "established", "DRS-MKS-8": "open"}
            open(nf, "w").write("DRS-MKS-6 to DRS-MKS-8 are open.\n")
            check("MUST FAIL: a range called open that holds an established row",
                  has(C.check_notes(nf, st), "says DRS-MKS-7 is open"), True)
            st["DRS-MKS-7"] = "open"
            check("a range called open whose rows are all open: no problem", C.check_notes(nf, st), [])
        # 8, through the check: a row's own text and notes.md
        write_part(d, "DR-PAY-1", {"fields": [dict(files["fields"][0], shape="the shape Sharrwah needs")] + files["fields"][1:]})
        open(os.path.join(d, "parts", "DR-PAY-1", "notes.md"), "w").write("DRF-PAY-3 is open until Yemen's market is read.\n")
        mp, problems = run(d)
        check("MUST FAIL: a row's shape naming Sharrwah, through the check", has(problems, "shape names Sharrwah as a subject"), True)
        check("MUST FAIL: notes.md naming Yemen", has(problems, "notes.md: names Yemen"), True)


def main():
    # the status rule, case by case (design, section 3, with the coordinator's rulings of 13 December)
    st = lambda **kv: M.compute_status(row("fields", **kv))
    S, P, I, O = "stated in a complete list", "stated on a page", "seen in an instance", "observed in a delivery or a run"
    A = "absent from a complete list at its commit"
    check("meanings conflict: disputed, whatever else", st(shopify=f"a | {S}", salla=f"b | {S}", basis="standard: shopify, salla",
                                                           meanings="conflict"), "disputed")
    check("meanings differ: varies", st(shopify=f"a | {S}", salla=f"b | {S}", basis="declared meaning: shopify, salla",
                                        meanings="differ"), "varies")
    check("U2: one holds it, another is absent from its list: varies (presence differs), meanings same or not",
          st(shopify=f"a | {S}", zid=f"- | {A}", basis="link: shopify", meanings="same"), "varies")
    check("U5: two hold it, Salla absent from its list: varies",
          st(shopify=f"a | {S}", woocommerce=f"b | {S}", salla=f"- | {A}", basis="link: shopify, woocommerce", meanings="same"), "varies")
    check("role alone: inferred", st(shopify=f"a | {S}", salla=f"b | {S}", basis="role: shopify, salla", meanings="same"), "inferred")
    check("every group role: inferred", st(shopify=f"a | {S}", salla=f"b | {S}", zid=f"c | {S}",
                                          basis="role: shopify, salla; role: zid", meanings="same"), "inferred")
    check("two hold it, Salla among them, a basis other than role, meanings same: established",
          st(shopify=f"a | {S}", salla=f"b | {P}", basis="standard: shopify, salla", meanings="same"), "established")
    check("U1: a cell seen in an instance holds it, as a stated one does",
          st(shopify=f"a | {S}", zid=f"b | {I}", basis="declared meaning: shopify, zid", meanings="same"), "established")
    check("U1: a delivery holds it too", st(shopify=f"a | {O}", salla=f"b | {I}", basis="link: shopify, salla", meanings="same"),
          "established")
    check("a basis per holder group: two own descriptions agree, a third holder seen only in an instance by role: established",
          st(shopify=f"a | {S}", salla=f"b | {S}", zid=f"c | {I}", basis="declared meaning: shopify, salla; role: zid",
             meanings="same"), "established")
    # The Salla-or-Zid guard is removed (briefs/DR-domain-design.md, section 15, 27 December): it had no measure behind
    # it, and held 9 rows at open. This test enforced it until then, and now checks it is gone.
    check("the aligning group holds neither Salla nor Zid, though Salla holds it by role: established (guard removed)",
          st(shopify=f"a | {S}", woocommerce=f"b | {S}", salla=f"c | {S}",
             basis="declared meaning: shopify, woocommerce; role: salla", meanings="same"), "established")
    # How a platform realizes an item it holds another way: a cell's optional third part (section 15).
    E, X, OUT = "elsewhere in its model", "an extension it names", "outside the platform"
    check("a realized cell parses as its value and how held, and gives how it is realized",
          (M.cell(f"Order.taxLines | {S} | {E}"), M.realized(f"Order.taxLines | {S} | {E}")),
          (("Order.taxLines", S), E))
    check("MUST NOT read as realized: a last part that is not one of the kinds (a value holding ' | ')",
          (M.cell(f"a | b | {S}"), M.realized(f"a | b | {S}")), (("a | b", S), None))
    check("MUST NOT parse: a realization with no how held", M.cell(f"a | {E}"), None)
    check("a holder realized elsewhere in its model counts toward established",
          st(shopify=f"a | {S} | {E}", salla=f"b | {S}", basis="declared meaning: shopify, salla", meanings="same"),
          "established")
    check("MUST NOT establish: one of two holders realized through an extension it names",
          st(shopify=f"a | {S} | {X}", salla=f"b | {S}", basis="declared meaning: shopify, salla", meanings="same"), "open")
    check("MUST NOT establish: one of two holders realized outside the platform",
          st(shopify=f"a | {S} | {OUT}", salla=f"b | {S}", basis="declared meaning: shopify, salla", meanings="same"), "open")
    check("MUST FAIL the check: a realized cell that is not held",
          has(C.check_row("fields", row("fields", id="DRF-PAY-1", record="DR-PAY-1", shopify=f"- | not held | {E}"),
                          {"DR-PAY-1"}, None, False), "only a held cell is realized"), True)
    # The undoings the inspection found untested (inspection-DR3.md, DR3-8).
    check("MUST NOT read as realized: any third part that is not one of the four kinds",
          M.realized(f"x | {S} | anything"), None)
    check("a holder realized as computed counts toward established",
          st(shopify=f"a | {S} | computed", salla=f"b | {S}", basis="declared meaning: shopify, salla", meanings="same"),
          "established")
    check("MUST FAIL the check: a realized cell absent from a complete list",
          has(C.check_row("fields", row("fields", id="DRF-PAY-1", record="DR-PAY-1", shopify=f"- | {A} | {E}"),
                          {"DR-PAY-1"}, None, False), "only a held cell is realized"), True)
    check("the check's own condition: a group without Salla or Zid, Salla holding by role, is established",
          C.established_ok(row("fields", shopify=f"a | {S}", woocommerce=f"b | {S}", salla=f"c | {S}",
                                basis="declared meaning: shopify, woocommerce; role: salla", meanings="same")), True)
    check("the role rule's note leaves out a holder realized through an extension (not the role rule's)",
          M.role_change(row("fields", record="DR-PAY-1", shopify=f"a | {S} | {X}", salla=f"b | {S}",
                            basis="declared meaning: shopify, salla", meanings="same"), {}), None)
    # not-held-reads.tsv (DR3-1): what was read before a cell was left "not held".
    with tempfile.TemporaryDirectory() as tmp:
        nh = os.path.join(tmp, "not-held-reads.tsv")
        every = {f: [] for f in M.FILES}
        every["fields"] = [row("fields", id="DRF-PAY-1", record="DR-PAY-1", salla=f"b | {S}"),
                           row("fields", id="DRF-PAY-2", record="DR-PAY-1", shopify=f"a | {S}", salla=f"b | {S}")]
        def write(lines):
            open(nh, "w", encoding="utf-8").write("id\tplatform\tread\n" + "".join("\t".join(l) + "\n" for l in lines))
        HELP = "structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/payments/shopify-payments/payouts/refunds.md"
        write([("DRF-PAY-1", "shopify", HELP)])
        check("a line for a not-held cell, with a place a repository holds: no problem",
              C.check_not_held_reads(nh, every, set()), [])
        write([("DRF-PAY-1", "shopify", "manual/payments ; schema type Payout")])
        check("MUST FAIL: places read that are neither a key nor a path any repository holds",
              has(C.check_not_held_reads(nh, every, set()), "not a key or a path"), True)
        write([("DRF-PAY-1", "shopify", HELP)])
        write([("DRF-PAY-2", "shopify", "manual/payments")])
        check("MUST FAIL: a line for a cell that is held", has(C.check_not_held_reads(nh, every, set()), "not `not held`"), True)
        write([("DRF-PAY-1", "shopify", " ")])
        check("MUST FAIL: a line that names no place read", has(C.check_not_held_reads(nh, every, set()), "no place read"), True)
        write([])
        check("MUST FAIL: a platform whose pass is done, a not-held cell with no line",
              has(C.check_not_held_reads(nh, every, {"shopify"}), "DRF-PAY-1 shopify"), True)
        check("a platform whose pass isn't done needs no line", C.check_not_held_reads(nh, every, set()), [])
        # the run log, checked against the cells (inspection-RS1.md, RS1-9)
        log = os.path.join(tmp, "run.tsv")
        def wlog(lines):
            open(log, "w", encoding="utf-8").write("\t".join(C.RUN_LOG_COLUMNS) + "\n"
                                                   + "".join("\t".join(l) + "\n" for l in lines))
        every["fields"].append(row("fields", id="DRF-PAY-3", record="DR-PAY-1", shopify=f"a | {S} | {E}", salla=f"b | {S}"))
        reads = {("DRF-PAY-1", "shopify")}
        wlog([("DRF-PAY-2", "held as itself", "", "found", "not read", "not read", "tree", "", "n"),
              ("DRF-PAY-3", "held another way", E, "missed", "found", "not read", "schema", "", "n"),
              ("DRF-PAY-1", "not held", "", "missed", "missed", "missed", "none", "", "n")])
        check("a run log that matches its cells: no problem", C.check_run_log(log, every, reads), [])
        wlog([("DRF-PAY-1", "held as itself", "", "found", "not read", "not read", "tree", "", "n")])
        check("MUST FAIL: a run log's outcome its cell doesn't hold", has(C.check_run_log(log, every, reads), "is not what"), True)
        wlog([("DRF-PAY-3", "held another way", "computed", "found", "not read", "not read", "tree", "", "n")])
        check("MUST FAIL: a run log's kind that is not the cell's", has(C.check_run_log(log, every, reads), "is not what"), True)
        wlog([("DRF-PAY-1", "not held", "", "missed", "missed", "missed", "none", "", "n")])
        check("MUST FAIL: a row logged not held with no not-held-reads line",
              has(C.check_run_log(log, every, set()), "not-held-reads.tsv line is missing"), True)
        wlog([("DRF-PAY-2", "held as itself", "", "yes", "not read", "not read", "tree", "", "n")])
        check("MUST FAIL: a route result outside its closed list", has(C.check_run_log(log, every, reads), "tree 'yes'"), True)
        wlog([("DRF-PAY-2", "held as itself", "", "missed", "found", "not read", "tree", "", "n")])
        check("MUST FAIL: found_by that is not the first step that found it",
              has(C.check_run_log(log, every, reads), "not the first step"), True)
        wlog([("DRF-PAY-1", "not held", "", "found", "missed", "missed", "none", "", "n")])
        check("MUST FAIL: logged not held, though a step found it", has(C.check_run_log(log, every, reads), "a step found it"), True)
        every["fields"].append(row("fields", id="DRF-PAY-4", record="DR-PAY-1", shopify=f"a | {S}", woocommerce=f"b | {S}",
                                   basis="declared meaning: shopify, woocommerce", meanings="same"))
        wlog([("DRF-PAY-4", "held, no kind fits", "", "found", "not read", "not read", "tree", "", "n")])
        check("MUST FAIL: held, no kind fits, with Shopify outside a role group of its own",
              has(C.check_run_log(log, every, reads), "role` group of its own"), True)
        # held in another row (part 2 found six): the cell stays not held, and the note names the row that holds it
        wlog([("DRF-PAY-1", "held in another row", "", "found", "not read", "not read", "tree", "", "DRF-PAY-2 holds it")])
        check("a row whose Shopify item another row holds, named in its note: no problem", C.check_run_log(log, every, set()), [])
        wlog([("DRF-PAY-1", "held in another row", "", "found", "not read", "not read", "tree", "", "another row holds it")])
        check("MUST FAIL: held in another row, with no row named",
              has(C.check_run_log(log, every, set()), "names no other row"), True)
        wlog([("DRF-PAY-2", "held in another row", "", "found", "not read", "not read", "tree", "", "DRF-PAY-3 holds it")])
        check("MUST FAIL: held in another row, though its own cell is held", has(C.check_run_log(log, every, set()), "is not what"), True)
        wlog([("DRF-PAY-1", "held in another row", "", "found", "not read", "not read", "tree", "", "DRF-PAY-1 holds it")])
        check("MUST FAIL: held in another row, naming only itself",
              has(C.check_run_log(log, every, set()), "names no other row"), True)
        run7 = os.path.join(tmp, "shopify-not-held-run7.tsv")
        def w7(lines):
            open(run7, "w", encoding="utf-8").write("\t".join(C.RUN_LOG_COLUMNS) + "\n"
                                                    + "".join("\t".join(l) + "\n" for l in lines))
        w7([("DRF-PAY-1", "held in another row", "a broader item", "found", "not read", "not read", "tree", "", "DRF-PAY-2 holds it")])
        check("from part 7, held in another row with its kind: no problem", C.check_run_log(run7, every, set()), [])
        w7([("DRF-PAY-1", "held in another row", "", "found", "not read", "not read", "tree", "", "DRF-PAY-2 holds it")])
        check("MUST FAIL: from part 7, held in another row with no kind",
              has(C.check_run_log(run7, every, set()), "is not one of ['the same item', 'a broader item']"), True)
        w7([("DRF-PAY-1", "held in another row", "computed", "found", "not read", "not read", "tree", "", "DRF-PAY-2 holds it")])
        check("MUST FAIL: held in another row with a realization's kind",
              has(C.check_run_log(run7, every, set()), "is not one of"), True)
        check("MUST FAIL: a file of this repository named as a place read", C.place_exists("method/sh_access.py"), False)
        check("a page this repository's evidence/ captured is a place read",
              C.place_exists("evidence/product-class/runs/20261010T235130Z-q1-salla-sources/items/001-docs.salla.dev/fetch.json"), True)
        check("MUST FAIL: a note of this repository's evidence/ named as a place read",
              C.place_exists("evidence/product-class/to-save-from-browser.md"), False)
        check("MUST FAIL: a folder of this repository's evidence/ named as a place read",
              C.place_exists("evidence/product-class/runs"), False)
        # step 7's log (briefs/DR-run-others-not-held.md): a platform a line, the other platforms' route
        olog = os.path.join(tmp, "others-not-held-run1.tsv")
        def wo(lines):
            open(olog, "w", encoding="utf-8").write("\t".join(C.OTHERS_RUN_LOG_COLUMNS) + "\n"
                                                    + "".join("\t".join(l) + "\n" for l in lines))
        oreads = {("DRF-PAY-2", "woocommerce"), ("DRF-PAY-2", "zid")}
        wo([("DRF-PAY-2", "woocommerce", "not held", "", "missed", "missed", "missed", "none", "", "n"),
            ("DRF-PAY-2", "zid", "not held", "", "missed", "missed", "missed", "none", "", "n")])
        check("step 7: one row, two platforms' lines: no problem", C.check_run_log(olog, every, oreads), [])
        wo([("DRF-PAY-2", "woocommerce", "held in another row", "a broader item", "found", "not read", "not read", "guide", "",
             "DRF-PAY-4 holds it"), ("DRF-PAY-2", "zid", "not held", "", "missed", "missed", "missed", "none", "", "n")])
        check("step 7: a line after a held-in-another-row line is read as step 7's: no crash, no problem",
              C.check_run_log(olog, every, oreads), [])
        wo([("DRF-PAY-2", "woocommerce", "held as itself", "", "found", "not read", "not read", "guide", "", "n")])
        check("MUST FAIL: step 7, an outcome the platform's cell doesn't hold",
              has(C.check_run_log(olog, every, oreads), "is not what its woocommerce cell holds"), True)
        wo([("DRF-PAY-2", "shopify", "not held", "", "missed", "missed", "missed", "none", "", "n")])
        check("MUST FAIL: step 7, a line for Shopify", has(C.check_run_log(olog, every, oreads), "is not one of ['salla'"), True)
        wo([("DRF-PAY-2", "woocommerce", "not held", "", "missed", "missed", "missed", "none", "", "n"),
            ("DRF-PAY-2", "woocommerce", "not held", "", "missed", "missed", "missed", "none", "", "n")])
        check("MUST FAIL: step 7, one row and platform logged twice", has(C.check_run_log(olog, every, oreads), "written twice"), True)
        every["fields"].append(row("fields", id="DRF-PAY-6", record="DR-PAY-1", shopify=f"a | {S}", salla=f"b | {S}"))
        wo([("DRF-PAY-6", "salla", "held as itself", "", "found", "missed", "not read", "guide", "", "n")])
        check("MUST FAIL: step 7, a step after the find read",
              has(C.check_run_log(olog, every, oreads), "after the one that found it"), True)
        wo([("DRF-PAY-6", "salla", "held as itself", "", "found", "not read", "not read", "tree", "", "n")])
        check("MUST FAIL: step 7, Shopify's step named as found_by",
              has(C.check_run_log(olog, every, oreads), "found_by 'tree' is not one of"), True)
        check("MUST FAIL: a folder named as a place read", C.place_exists("structures/shopify"), False)
        # parts 2 on (inspection-RS2.md, RS2-2): the schema is not a step, a step after the find is not read, an
        # absent line found nothing, and no row is logged in two parts
        later = os.path.join(tmp, "shopify-not-held-run2.tsv")
        def wlater(lines):
            open(later, "w", encoding="utf-8").write("\t".join(C.RUN_LOG_COLUMNS) + "\n"
                                                     + "".join("\t".join(l) + "\n" for l in lines))
        wlater([("DRF-PAY-2", "held as itself", "", "found", "not read", "not read", "tree", "", "n")])
        check("a later part's line that stops at the first find: no problem", C.check_run_log(later, every, reads), [])
        wlater([("DRF-PAY-2", "held as itself", "", "found", "found", "not read", "tree", "", "n")])
        check("MUST FAIL: a later part that reads the schema as a step",
              has(C.check_run_log(later, every, reads), "schema is not a step"), True)
        wlater([("DRF-PAY-2", "held as itself", "", "found", "not read", "missed", "tree", "", "n")])
        check("MUST FAIL: a later part that reads a step after the find",
              has(C.check_run_log(later, every, reads), "after the one that found it"), True)
        every["fields"].append(row("fields", id="DRF-PAY-5", record="DR-PAY-1", shopify=f"- | {A}", salla=f"b | {S}"))
        wlater([("DRF-PAY-5", "absent", "", "found", "not read", "not read", "tree", "", "n")])
        check("MUST FAIL: an absent line whose step found it", has(C.check_run_log(later, every, reads), "logged absent"), True)
        seen = {"DRF-PAY-2"}
        wlater([("DRF-PAY-2", "held as itself", "", "found", "not read", "not read", "tree", "", "n")])
        check("MUST FAIL: a row logged in two parts' logs",
              has(C.check_run_log(later, every, reads, seen_ids=seen), "another part's"), True)
    # A held page's own words count as its description (step 6's first part found the gap).
    HC = ("observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/help-center/help.shopify.com@en-ar/md/en/"
          "manual/online-store/setting-up/preferences.md L42")
    hc_item = "hCaptcha helps analyze the behavior of visitors to your online store"
    check("a help-center page's lines that hold the item are its own description",
          bool(C.description(hc_item, HC, {}, {})), True)
    check("MUST NOT describe: a help-center page's lines that don't hold the item",
          C.description("words this page never states", HC, {}, {}), "")
    # Every cell the merged files hold parses as it did before the third part existed.
    def old_cell(v):
        if " | " not in (v or ""):
            return None
        value, how = v.rsplit(" | ", 1)
        return (value.strip(), how.strip()) if how.strip() in M.HOW_HELD else None
    merged, _ = M.merge(M.DOMAIN)
    cells = [r.get(pl, "") for f in M.ROW_FILES for r in merged[f] for pl in M.PLATFORMS]
    plain = [v for v in cells if M.realized(v) is None]      # a realized cell parses by its third part, by design
    check(f"every one of the merged files' {len(plain)} cells with no how realized parses as before",
          [v for v in plain if M.cell(v) != old_cell(v)], [])
    check("every realized cell parses to its value and how held", [v for v in cells if M.realized(v) and M.cell(v) is None], [])
    check("MUST NOT establish: an aligning group of one holder, the rest by role",
          st(shopify=f"a | {S}", salla=f"b | {S}", basis="declared meaning: salla; role: shopify", meanings="same"), "open")
    check("two hold it, neither Salla nor Zid holds it: established (where held)",
          st(shopify=f"a | {S}", woocommerce=f"b | {S}", basis="declared meaning: shopify, woocommerce", meanings="same"), "established")
    check("Salla seen in an instance is in the aligning group: established",
          st(shopify=f"a | {S}", woocommerce=f"b | {S}", salla=f"c | {I}", basis="link: shopify, woocommerce, salla",
             meanings="same"), "established")
    check("MUST NOT establish: meanings not given", st(shopify=f"a | {S}", salla=f"b | {S}", basis="standard: shopify, salla"), "open")
    check("MUST NOT establish: U4, no basis", st(shopify=f"a | {S}", salla=f"b | {S}", meanings="same"), "open")
    check("MUST NOT establish: a basis that names no platforms (the first run's form)",
          st(shopify=f"a | {S}", salla=f"b | {S}", basis="standard; role", meanings="same"), "undecided:basis")
    check("nothing held: open", st(), "open")
    check("one platform holds it, no other: open", st(shopify=f"a | {S}", basis="declared meaning: shopify"), "open")
    check("no holder, one or more absent from a complete list: absent", st(shopify=f"- | {A}", salla=f"- | {A}"), "absent")
    check("absent beside not held: absent", st(zid=f"- | {A}"), "absent")
    check("MUST NOT be absent: a holder beside an absent cell is varies", st(shopify=f"a | {S}", zid=f"- | {A}"), "varies")
    check("the basis's groups", M.basis_groups("declared meaning: shopify, salla; role: zid"),
          [("declared meaning", ["shopify", "salla"]), ("role", ["zid"])])
    check("a malformed cell", st(shopify="a"), "undecided:cells")

    with tempfile.TemporaryDirectory() as d:
        M.write_template(d)
        check("the template holds the domain's files, header only, and no depends.tsv",
              (sorted(os.listdir(os.path.join(d, "parts", "_template"))), "depends.tsv" in os.listdir(os.path.join(d, "parts", "_template"))),
              (sorted(f + ".tsv" for f in M.FILES), False))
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
        problems, _ = whole(d)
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
        bad = dict(files["fields"][0], basis="similar name: shopify, salla")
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
            f.write(f"salla\tmerchant API\tdocs-operations\tGET /settlements/instant Settlement.status = settled\tstring enum\t"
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
        # WooCommerce's topic-to-hook map is no complete list (money's review, 13 December): any action.woocommerce_* or
        # action.wc_* hook is a topic (includes/wc-webhook-functions.php L113), so an absent cell resting on it fails
        wrel = "includes/class-wc-webhook.php"
        wls = K.text_lines(open(os.path.join(K.REPOS["woocommerce-11.2.1"], wrel), "rb").read())
        wa = next(i for i, l in enumerate(wls, start=1) if "'order.created'" in l)
        wkey = K.key("woocommerce-11.2.1", wrel, f"L{wa}", sha=K.lines_sha(wls[wa - 1]))
        write_part(d, "DR-PAY-1", {"fields": files["fields"] + [dict(absent_row, shopify="- | not held",
                   woocommerce="order.paid | absent from a complete list at its commit",
                   evidence=f"woocommerce WC_Webhook::get_default_topic_hooks order.created <- {wkey}")]})
        mp, problems = run(d, complete=True)
        check("MUST FAIL (--complete): an absent cell resting on WooCommerce's topic-to-hook map, no complete list",
              has(problems, f"its key ({wrel}) cites no list of select/complete-lists.tsv for woocommerce"), True)
        check("the topic-to-hook map is not in complete-lists.tsv",
              [L["list"] for L in C.complete_lists() if L["path"] == wrel], [])
        write_part(d, "DR-PAY-1", {"fields": files["fields"]})

        # qualities (inspection-DRB.md DRB-6)
        q = {"id": "DRQ-PAY-1", "record": "DR-PAY-1", "cap_id": "CM-PAY-002", "platform": "salla",
             "quality": "settlement status", "value": "GET /settlements/instant Settlement.status = settled",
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

        # the decision links (architecture/depends.tsv, outside the domain): MUST FAIL: a row removed, so completeness fails
        files = fixture(d)
        write_depends(d, files["depends"][1:])
        mp, problems = run(d, complete=True)
        check("MUST FAIL: a decision link removed from architecture/depends.tsv: completeness fails",
              has(problems, f"{files['depends'][0]['decision_key']} has no row and no stated none (completeness)"), True)
        mp, problems = run(d)
        check("without --complete, the missing row is a note, not a problem", problems, [])
        write_depends(d, files["depends"] + [
            {"decision_key": "founder:2026-13-01 no such question", "domain_id": "DRF-PAY-1", "rests_as": "binds"},
            {"decision_key": "S02-R1", "domain_id": "DRF-PAY-7", "rests_as": "rests"}])
        mp, problems = run(d)
        check("MUST FAIL: a decision key that resolves to nothing", has(problems, "no founder row, register row or architecture decision"), True)
        check("MUST FAIL: a decision link on an id no row holds, and a rests_as off the list",
              (has(problems, "no row has id DRF-PAY-7"), has(problems, "rests_as 'rests'")), (True, True))
        M.write_tsv(depends_path(d), ["decision_key", "domain_id", "rests_as", "part"], [])
        mp, problems = run(d)
        check("MUST FAIL: architecture/depends.tsv with a column of a part's", has(problems, "its columns are not"), True)
        write_depends(d, files["depends"])

        # a platform contradicting itself (inspection-DRC.md DRC-14): conflict on one holder citing two of its keys
        sh_status = [e for e in files["fields"][0]["evidence"].split(" ;; ") if e.startswith("shopify ")][0]
        sh_payout = [e for e in files["records"][0]["evidence"].split(" ;; ") if e.startswith("shopify ")][0]
        selfc = row("fields", id="DRF-PAY-6", record="DR-PAY-1", field="status, stated two ways", kind="state",
                    shopify="ShopifyPaymentsPayout.status | stated in a complete list", meanings="conflict",
                    evidence=f"{sh_status} ;; {sh_payout}")
        for variant, want_ok in [({}, True), ({"evidence": sh_status}, False), ({"meanings": "same"}, False),
                                 ({"meanings": "differ"}, False)]:
            write_part(d, "DR-PAY-1", {"fields": files["fields"] + [dict(selfc, **variant)]})
            mp, problems = run(d)
            label = ("conflict on one holder citing two of its keys passes, and the row is disputed" if want_ok else
                     f"MUST FAIL: {variant} on one holder")
            got = (not has(problems, "where fewer than two platforms hold it"),
                   [r["status"] for r in M.merge(d)[0]["fields"] if r["id"] == "DRF-PAY-6"])
            check(label, got, (want_ok, ["disputed"] if want_ok else got[1]))
        write_part(d, "DR-PAY-1", {"fields": files["fields"]})

        # one platform item is written in one part only (money's review, 13 December): MUST FAIL across two parts
        twin = dict(files["fields"][0], id="DRF-PAY-5", record="DR-PAY-2", field="status again")
        write_part(d, "DR-PAY-2", {"records": [row("records", id="DR-PAY-2", hub="PAY", record="Balance", cap_ids="CM-PAY-002",
                                                   closes_by="capture")], "fields": [twin]})
        _, mp = M.merge(d)
        check("MUST FAIL: the same platform item (platform and key) in fields of two parts",
              [x for x in mp if "is written in 2 parts" in x and "parts/DR-PAY-1/fields.tsv DRF-PAY-1" in x
               and "parts/DR-PAY-2/fields.tsv DRF-PAY-5" in x][:1] != [], True)
        check("MUST FAIL: each of the two parts' own check (--part) names it",
              [has(C.check(d, only=[p_], merged_files=False)[0], "one platform item is written in one part only")
               for p_ in ("DR-PAY-1", "DR-PAY-2")], [True, True])
        ev0 = files["fields"][0]["evidence"]
        sa_ev = [e for e in ev0.split(" ;; ") if e.startswith("salla ")][0]
        other = K.head("observed-sa")
        old_commit = K.parse_key(sa_ev.rsplit(" <- ", 1)[1])["commit"]
        write_part(d, "DR-PAY-2", {"fields": [dict(twin, shopify="- | not held", basis="", meanings="", closes_by="capture",
                                                   salla=twin["salla"], evidence=sa_ev.replace(old_commit, "0" * 40))]})
        _, mp = M.merge(d)
        check("MUST FAIL: the same value cited at another commit (its sha256 alike) is the same item",
              has(mp, "one platform item is written in one part only"), True)
        write_part(d, "DR-PAY-2", {"fields": [], "rules": [row("rules", id="DRR-PAY-1", record="DR-PAY-2", rule="a rule on it",
                                                               kind="policy", salla=twin["salla"], evidence=sa_ev)]})
        _, mp = M.merge(d)
        check("the same key in rows of another kind (a rule beside a field) is no second writing",
              has(mp, "one platform item is written in one part only"), False)
        # a rule (as a quality or a record) cites a statement, which may support rows of two records: a warning only
        rule1 = row("rules", id="DRR-PAY-1", record="DR-PAY-1", rule="a rule on it", kind="policy", salla=twin["salla"],
                    evidence=sa_ev, closes_by="capture")
        write_part(d, "DR-PAY-1", {"rules": [rule1]})
        write_part(d, "DR-PAY-2", {"fields": [], "rules": [dict(rule1, id="DRR-PAY-2", record="DR-PAY-2")]})
        warns = []
        _, mp = M.merge(d, warnings=warns)
        check("a rules repeat across two parts only warns, listing both rows, and the merge writes",
              (has(mp, "is written in 2 parts"), [w for w in warns if "is written in 2 parts" in w
               and "parts/DR-PAY-1/rules.tsv DRR-PAY-1" in w and "parts/DR-PAY-2/rules.tsv DRR-PAY-2" in w][:1] != []),
              (False, True))
        os.remove(os.path.join(d, "parts", "DR-PAY-1", "rules.tsv"))
        write_part(d, "DR-PAY-2", {"rules": []})
        open(os.path.join(d, "parts", "DR-PAY-2", "notes.md"), "w").write(f"Supporting: {sa_ev}\n")
        _, mp = M.merge(d)
        check("a key a notes.md cites is no second writing", has(mp, "one platform item is written in one part only"), False)
        shutil.rmtree(os.path.join(d, "parts", "DR-PAY-2"))

        # MUST FAIL: a decision link written in a part folder is ignored, with a warning, and never merged
        M.write_tsv(os.path.join(d, "parts", "DR-PAY-1", "depends.tsv"), M.DEPENDS_COLUMNS,
                    [{"decision_key": "arch:first-3", "domain_id": "DRF-PAY-1", "rests_as": "binds"}])
        warns = []
        out, mp = M.merge(d, warnings=warns)
        check("MUST FAIL: a part's depends.tsv is not merged: a warning, no problem, nothing of it in the merge",
              (mp, [w for w in warns if "parts/DR-PAY-1/depends.tsv: ignored" in w] != [], "depends" in out), ([], True, False))
        write_depends(d, files["depends"][1:])
        mp, problems = run(d, complete=True)
        check("MUST FAIL: a part's decision link never stands in for architecture/depends.tsv (completeness still fails)",
              has(problems, f"{files['depends'][0]['decision_key']} has no row and no stated none (completeness)"), True)
        check("the whole domain's check notes the part's depends.tsv as ignored",
              any("depends.tsv: ignored" in n for n in whole(d)[1]), True)
        p = __import__("subprocess").run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                          "domain_merge.py"), "--dir", d], capture_output=True, text=True)
        check("domain_merge.py prints the warning, and writes no depends.tsv into the domain",
              ("WARNING\tparts/DR-PAY-1/depends.tsv: ignored" in p.stdout, os.path.exists(os.path.join(d, "depends.tsv"))),
              (True, False))
        os.remove(os.path.join(d, "parts", "DR-PAY-1", "depends.tsv"))
        write_depends(d, files["depends"])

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

    # the fixes after the first record's run (14 December)
    first_run_fixes()

    # EXAMPLE.md's rows pass the check (DRB-4), and the merge runs as a script under -I (DRB-16)
    import subprocess
    ex = M.example_rows()
    with tempfile.TemporaryDirectory() as d:
        for f, rows in ex.items():
            by = {}
            for r in rows:
                folder = r.get("record") if f in M.ITEM_FILES and f != "records" else r.get("id")
                folder = folder or ("DR-PAY-1")
                by.setdefault(folder if f != "references" else "DR-PAY-1", []).append(r)
            for part, rs in by.items():
                write_part(d, part, {f: rs})
        for part in M.part_dirs(d):
            got = C.check(d, only=[part], merged_files=False)[0]
            check(f"EXAMPLE.md's rows of {part} pass check_domain.py --part", got, [])
        st = {r["id"]: r["status"] for f in M.ROW_FILES for r in M.merge(d)[0][f]}
        check("EXAMPLE.md's event names its transition by the platform's own value (N-5)",
              ex["events"][0]["transition"], "OrderTransaction.status: SUCCESS")
        check("EXAMPLE.md's statuses (its state joins by role: both descriptions only repeat the name)",
              (st["DRF-PAY-1"], st["DRS-PAY-1"], st["DRE-EXT-1"], st["DR-PAY-1"]),
              ("established", "inferred", "varies", "inferred"))
        p = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "domain_merge.py"),
                            "--dir", d], capture_output=True, text=True)
        check("python3 -I method/domain_merge.py runs, and merges the example", (p.returncode, "ModuleNotFoundError" in p.stderr,
              os.path.exists(os.path.join(d, "qualities.tsv"))), (0, False, True))
    check("the template holds qualities.tsv and EXAMPLE.md",
          all(os.path.exists(os.path.join(M.DOMAIN, "parts", "_template", x)) for x in ("qualities.tsv", "EXAMPLE.md")), True)
    tdir = os.path.join(M.DOMAIN, "parts", "_template")
    check("MUST FAIL: the template holds no depends.tsv, and EXAMPLE.md shows none",
          (os.path.exists(os.path.join(tdir, "depends.tsv")), "## depends.tsv" in open(os.path.join(tdir, "EXAMPLE.md")).read(),
           "depends" in ex), (False, False, False))
    links_file()
    check("MUST FAIL: the domain's folder holds no merged depends.tsv", os.path.exists(os.path.join(M.DOMAIN, "depends.tsv")), False)
    no_trace()

    code_descriptions()
    instance_descriptions()
    shared_type_names()
    restated_names()
    several_paths()
    later_fixes()

    if failures:
        print(f"{len(failures)} failed:\n  " + "\n  ".join(failures))
        sys.exit(1)
    print("all domain_merge and check_domain tests pass")


def links_file():
    """architecture/depends.tsv is the decision links' file, with its columns: the whole domain's check, given no links
    file, reads the one at architecture/depends.tsv under its root, and refuses it with other columns. On the fixture
    tree, its plan's decisions being the ones the links name."""
    check("the decision links' file is architecture/depends.tsv", M.DEPENDS, "architecture/depends.tsv")
    check("the fixture tree's plan yields its first decisions and rulings, and its founder row a key",
          (C.decision_keys(decision_root())[1], FOUNDER_KEY in C.decision_keys(decision_root())[0]), (REQUIRED, True))
    with tempfile.TemporaryDirectory() as tree, tempfile.TemporaryDirectory() as d:
        write_decisions(tree)
        files = fixture(d)
        merge_written(d)
        at = os.path.join(tree, M.DEPENDS)
        M.write_tsv(at, M.DEPENDS_COLUMNS, files["depends"])
        check("the links at architecture/depends.tsv, with its columns, pass every check, completeness included",
              C.check(d, root=tree, complete=True)[0], [])
        M.write_tsv(at, M.DEPENDS_COLUMNS, files["depends"][1:])
        check("MUST FAIL: a row removed from architecture/depends.tsv under the root: completeness fails",
              has(C.check(d, root=tree, complete=True)[0],
                  f"{files['depends'][0]['decision_key']} has no row and no stated none (completeness)"), True)
        M.write_tsv(at, M.DEPENDS_COLUMNS + ["part"], [])
        check("MUST FAIL: architecture/depends.tsv under the root with a column not its own",
              has(C.check(d, root=tree)[0], "its columns are not"), True)


def no_trace():
    """The architecture plan and its trace gone from the tree: with no architecture/plan.md and no
    architecture/depends.tsv under its root, the whole domain's check reports no problem from the trace, with
    completeness and without (no links file is no rows; no plan is no decision completeness requires)."""
    with tempfile.TemporaryDirectory() as tree, tempfile.TemporaryDirectory() as d:
        write_decisions(tree, plan=False)
        fixture(d)
        shutil.rmtree(os.path.join(d, "architecture"))      # the fixture's own links file: no links file anywhere
        merge_written(d)
        check("the tree holds no architecture/plan.md and no architecture/depends.tsv",
              [os.path.exists(os.path.join(tree, "architecture", f)) for f in ("plan.md", "depends.tsv")], [False, False])
        keys, required = C.decision_keys(tree)
        check("no plan: no decision completeness requires, and the founder row still a key",
              (required, FOUNDER_KEY in keys), (set(), True))
        check("no links file: no rows, no problem", C.read_depends(os.path.join(tree, M.DEPENDS)), ([], []))
        for complete in (False, True):
            problems, notes = C.check(d, root=tree, complete=complete)
            check(f"no plan and no trace: no problem from the trace (complete={complete})",
                  [p for p in problems if M.DEPENDS in p or "decision" in p], [])
            check(f"no plan and no trace: no problem at all, and no note of decisions without a row (complete={complete})",
                  (problems, [n for n in notes if M.DEPENDS in n]), ([], []))


def later_fixes():
    """The fixes after the store, app-installation and markets parts (14 December)."""
    S, A = "stated in a complete list", "absent from a complete list at its commit"
    # 1. a capability id whose area holds a digit (CM-B2B-003), as merged/capabilities.tsv holds it
    caps = {r["cap_id"] for r in C.rows_of(os.path.join(M.ROOT, "studies/class-model/merged/capabilities.tsv"))}
    check("1: every capability id merged/capabilities.tsv holds matches the check's form",
          sorted(c for c in caps if not C.CAP.match(c)), [])
    rec = row("records", id="DR-STO-9", hub="STO", record="a B2B company", cap_ids="CM-B2B-003; CM-PAY-002")
    check("1: MUST PASS: a record citing CM-B2B-003",
          [x for x in C.check_row("records", rec, {"DR-STO-9"}, caps, False) if "cap_id" in x], [])
    check("1: MUST FAIL: a capability id merged/capabilities.tsv does not hold",
          has(C.check_row("records", dict(rec, cap_ids="CM-B2B-999"), {"DR-STO-9"}, caps, False),
              "cap_id CM-B2B-999 is not a capability"), True)

    # 3. an absence cites a row of a complete list: two parts may cite one row for two absences
    list_key = ("observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:structures/salla/portal-webhook-events/partner@en/"
                "items.jsonl /13 sha256:4e33adbcbd54de3c7602ed0d0f9b053fa320c11b7b6c99874d751eb485d36982")
    ev = lambda: row("events", record="x")
    a = dict(ev(), id="DRE-EXT-1", part="DR-EXT-1", salla=f"transactions | {A}",
             evidence=f"salla partner@en order.created <- {list_key}")
    b = dict(ev(), id="DRE-STO-1", part="DR-STO-1", salla=f"store | {A}",
             evidence=f"salla partner@en order.created <- {list_key}")
    out = {f: [] for f in M.FILES}
    out["events"] = [a, b]
    check("3: MUST PASS: two parts citing one list row for two absences", M.written_twice(out), ([], []))
    out["events"] = [dict(a, salla=f"order.created | {S}"), dict(b, salla=f"order.created | {S}")]
    check("3: MUST FAIL: two parts writing one item as held",
          any("is written in 2 parts" in x for x in M.written_twice(out)[0]), True)
    out["events"] = [dict(a, salla=f"order.created | {S}"), b]
    check("3: one part writing it held, another citing its row for an absence: one writing", M.written_twice(out), ([], []))


def woo(path, a, b=None):
    data = K.show("woocommerce-11.2.1", None, path)
    text = "\n".join(K.text_lines(data)[a - 1:b or a])
    return K.key("woocommerce-11.2.1", path, f"L{a}" + (f"-L{b}" if b else ""), sha=K.lines_sha(text))


def code_descriptions():
    """A WooCommerce code item (`<Class::function> <name>`, the form check_key reads) carries declared meaning by its own
    description at its key (DR-ORD's run: WC-S-0599 was accepted only in this form, and then had no description)."""
    gen, acc = "includes/admin/settings/class-wc-settings-general.php", "includes/admin/settings/class-wc-settings-accounts.php"
    phrase = "This is where your business is located. Tax rates and shipping rates will use this address."
    item = f"WC_Settings_General::get_settings_for_default_section {phrase}"
    k599 = woo(gen, 129)
    check("WC-S-0599's item resolves by structure at its line", K.check_key({"item": item, "key": k599})[0], True)
    got = C.description(item, k599, {}, {})
    check("MUST PASS: a code item's label at its key is its own description (WC-S-0599)", got, phrase)
    check("... and quote_check.py finds it at its source",
          C.quote_sources([("w", "woocommerce", [k599], got, "not found")]), [])
    sid = "WC_Settings_Accounts::get_settings_for_default_section woocommerce_trash_pending_orders"
    check("a setting cited by its id: the setting's own words, never the id",
          C.description(sid, woo(acc, 229, 237), {}, {}),
          "Pending orders are unpaid and may have been abandoned by the customer. They will be trashed after the specified duration.")
    check("a code item's extract row at lines that meet the key's",
          C.description(sid, woo(acc, 232), {(sid, woo(acc, 229, 237)): "from the extract"}, {}), "from the extract")
    draft = "src/Blocks/Domain/Services/DraftOrders.php"
    lines = K.text_lines(K.show("woocommerce-11.2.1", None, draft))
    check("a function's docblock, its prose lines before the tags",
          K.docblock(lines, 98), ["Register custom order status for orders created via the API during checkout.",
                                  "Draft order status is used before payment is attempted, during checkout, when a cart is converted to an order."])
    dep = "includes/wc-deprecated-functions.php"
    bad = "woocommerce_get_product_terms fields"
    check("its key resolves (the name quoted in its function)", K.check_key({"item": bad, "key": woo(dep, 909)})[0], True)
    check("MUST FAIL: a code item with no description at its key (an array's key, a docblock of tags only)",
          C.description(bad, woo(dep, 909), {}, {}), "")



def instance_descriptions():
    """An item read as an instance (an answer, a delivery) has no description of its own: the extract's description of
    an answer is the value first seen (domain_extract.py writes domain_keys.example()), never the platform's words. A
    holder of a declared meaning group needs one item described in its own words (DR-domain.md, "The bases": "A holder
    seen only in an instance or a delivery has no description. It goes in a group of its own.")."""
    ans = "raw/runs/20261008T122729Z-sweep-merchant-menus-ar/responses/1722.json"
    v = K.json_file("observed-sa", K.head("observed-sa"), ans)["data"]["total_balance"]
    akey = K.key("observed-sa", ans, "/data/total_balance", sha=K.json_sha(v))
    item = "GET api.salla.dev/admin/v2/store-wallet/wallet/summary $.data.total_balance"
    check("the answer's item is read as an instance", C.is_instance(item, akey), True)
    check("MUST FAIL: an instance's extract row (its example value) is not its description",
          C.description(item, akey, {(item, akey): K.example(v)}, {}), "")
    with tempfile.TemporaryDirectory() as d:
        M.write_template(d)
        files = fixture(d)
        good = files["fields"][0]
        sh_ev, sa_ev = good["evidence"].split(" ;; ")
        # the extract, as domain_extract.py writes an answer's row: its description is the value first seen
        os.makedirs(os.path.join(d, "extract"), exist_ok=True)
        with open(os.path.join(d, "extract", "salla.tsv"), "w", encoding="utf-8") as f:
            f.write("platform\tsurface\tsource\titem\ttype\tdescription\tkey\n")
            f.write(f"salla\tadmin answer\t20261008T122729Z-sweep-merchant-menus-ar\t{item}\t{K.seen_type(v)}\t"
                    f"{K.esc(K.example(v))}\t{akey}\n")
        beside = dict(good, salla=f"GET /settlements/instant Settlement.status = settled; {item} | stated in a complete list",
                      evidence=f"{sh_ev} ;; {sa_ev} ;; salla {item} <- {akey}")
        write_part(d, "DR-PAY-1", {"fields": [beside] + files["fields"][1:]})
        mp, problems = run(d)
        check("MUST PASS: an instance beside an item described in the platform's own words, under declared meaning",
              (mp, problems), ([], []))
        only = dict(good, salla=f"{item} | seen in an instance", evidence=f"{sh_ev} ;; salla {item} <- {akey}")
        write_part(d, "DR-PAY-1", {"fields": [only] + files["fields"][1:]})
        mp, problems = run(d)
        check("MUST FAIL: a holder with only an instance item under declared meaning, its extract row giving the "
              "value seen as a description",
              has(problems, "DRF-PAY-1 (DR-PAY-1): basis declared meaning, but salla is held there only in an instance"),
              True)
        check("... and no description of the value seen is quote-checked as the platform's words",
              has(problems, "its description is not found at its source"), False)
        moved = dict(only, basis="declared meaning: shopify; role: salla", closes_by="capture")   # inferred: open
        write_part(d, "DR-PAY-1", {"fields": [moved] + files["fields"][1:]})
        mp, problems = run(d)
        check("MUST PASS: the instance's holder in a group of its own (role)", (mp, problems), ([], []))


def shared_type_names():
    """A type name several Shopify schemas share (Cart in the Storefront API and in each Function's schema): the
    description is taken at the key's source, never by the name alone."""
    def type_key(view, tname):
        r = next(r for r in K.view_index("observed-sh", K.head("observed-sh"), view).values() if r.get("name") == tname)
        return K.key("observed-sh", view, r["at"], sha=K.json_sha(r)), r
    ka, ra = type_key("structures/shopify/storefront-graphql-schema/2026-10/items.jsonl", "Cart")
    kb, rb = type_key("structures/shopify/functions-graphql-schema/cart_transform/2026-10/items.jsonl", "Cart")
    check("the two schemas' Cart differ", ra["description"] != rb["description"], True)
    check("MUST FAIL: Cart's description is not the other schema's extract row, by the name alone",
          C.description("Cart", kb, {("Cart", ka): ra["description"]}, {}), rb["description"].strip())
    check("Cart's extract row at its own key", C.description("Cart", ka, {("Cart", ka): "the row's"}, {}), "the row's")
    idx = C.extract_index(M.DOMAIN)
    got = tuple((idx.get(("Cart", C.uncommitted(k))) or "").strip() for k in (ka, kb))
    check("the extract holds Cart under both schemas' keys, each its own",
          got, (ra["description"].strip(), rb["description"].strip()))


def restated_names():
    """A description that only restates its item's name is no description (DR-domain.md: "A label that only repeats a
    name is not a description, so that holder goes in a `role` group"; tool fix 4): after normalising case, separators,
    the item's namespace or prefix and the function words, it holds no word beyond the item's own words. Meaning is not
    judged: a description that adds one word passes, in any script."""
    idx = C.extract_index(M.DOMAIN)

    def ext(item):          # the item's key and description, as the domain's extract holds them
        k, d = next((k, d) for (i, k), d in idx.items() if i == item and K.parse_key(k) and K.parse_key(k)["commit"])
        return k, d

    browse, products, active = "demo@en product_browse", "StaffMemberPermission.PRODUCTS", "StaffMember.active"
    corr, branch, status = "capture-plus@adjust-available correction", "demo@en store.branch.activated", "GET /branches Branch.status"
    keys = {i: ext(i) for i in (browse, products, active, corr, branch, status)}
    check("Salla's product_browse is described 'product browse' in the extract", keys[browse][1], "product browse")
    check("Shopify's correction is described 'Correction' in the extract", keys[corr][1], "Correction")
    check("words: case, separators and camelCase normalised, function words dropped",
          (C.words("demo@en product_browse"), C.words("The quantity of the lineItem's SKU_code")),
          (["demo", "en", "product", "browse"], ["quantity", "line", "item", "sku", "code"]))
    check("MUST FAIL: Salla's product_browse described 'product browse' restates its name",
          C.restates_name(browse, keys[browse][0], keys[browse][1]), True)
    check("MUST FAIL: a list item correction described 'Correction' restates its name",
          C.restates_name(corr, keys[corr][0], keys[corr][1]), True)
    check("MUST FAIL: a description made only of the name and its namespace (Customer.defaultEmailAddress)",
          C.restates_name("Customer.defaultEmailAddress", "", "The customer's default email address."), True)
    check("MUST PASS: a description that adds a word (StaffMember.active, 'Whether the staff member is active.')",
          C.restates_name(active, keys[active][0], keys[active][1]), False)
    check("MUST PASS: an Arabic description beside a Latin name is no restatement",
          (C.restates_name(branch, keys[branch][0], keys[branch][1]),
           C.restates_name(browse, keys[browse][0], "تصفح المنتجات")), (False, False))
    k599 = woo("includes/admin/settings/class-wc-settings-general.php", 129)
    phrase = "This is where your business is located. Tax rates and shipping rates will use this address."
    check("MUST PASS: a statement's phrase or a code label, the platform's prose cited as the item itself",
          (C.restates_name(phrase, "", phrase),
           C.restates_name(f"WC_Settings_General::get_settings_for_default_section {phrase}", k599, phrase)), (False, False))
    dk = woo("includes/class-wc-webhook.php", 598)
    check("MUST FAIL: a code item whose description is its own identifier (WC_Webhook::failed_delivery disabled)",
          C.restates_name("WC_Webhook::failed_delivery disabled", dk, C.description("WC_Webhook::failed_delivery disabled", dk, {}, {})),
          True)
    check("MUST FAIL: a statement's phrase that is only an identifier (store/order/created)",
          C.restates_name("store/order/created", "", "store/order/created"), True)

    ev = lambda *e: " ;; ".join(f"{p} {i} <- {keys[i][0]}" for p, i in e)
    S = "stated in a complete list"
    perm = row("actors", id="DRA-STO-900", record="DR-STO-4", actor="staff", action="views products",
               authority="the staff permission named", shopify=f"{products} | {S}", salla=f"{browse} | {S}",
               basis="declared meaning: shopify, salla", meanings="same", evidence=ev(("shopify", products), ("salla", browse)))
    restated = lambda r: [x for x in C.check_row("actors", r, {"DR-STO-4"}, None, False, idx, [], {}) if "restates" in x]
    got = restated(perm)
    check("MUST FAIL: Salla's product_browse alone under declared meaning: the holder has no description",
          (len(got), has(got, "salla's description only restates its item's name"), has(got, "demo@en product_browse 'product browse'"),
           has(got, "shopify")), (1, True, True, False))
    check("MUST PASS: Salla's product_browse in a group of its own (role)",
          restated(dict(perm, basis="declared meaning: shopify; role: salla")), [])
    beside = dict(perm, salla=f"{browse}; {status} | {S}",
                  evidence=ev(("shopify", products), ("salla", browse), ("salla", status)))
    check("MUST PASS: a restated item beside an item the holder describes in its own words", restated(beside), [])
    fld = row("fields", id="DRF-INV-900", record="DR-INV-3", field="the adjustment's reason", kind="state",
              shopify=f"{corr} | {S}", salla=f"{status} | {S}", basis="declared meaning: shopify, salla", meanings="same",
              evidence=ev(("shopify", corr), ("salla", status)))
    got = [x for x in C.check_row("fields", fld, {"DR-INV-3"}, None, False, idx, [], {}) if "restates" in x]
    check("MUST FAIL: a list item correction described 'Correction', alone under declared meaning",
          (len(got), has(got, "shopify's description only restates"), has(got, "correction 'Correction'")), (1, True, True))
    ok = dict(fld, shopify=f"{active} | {S}", evidence=ev(("shopify", active), ("salla", status)))
    check("MUST PASS: 'Whether the staff member is active.' under declared meaning",
          [x for x in C.check_row("fields", ok, {"DR-INV-3"}, None, False, idx, [], {}) if "restates" in x], [])
    ar = dict(fld, salla=f"{branch} | {S}", evidence=ev(("shopify", active), ("salla", branch)), shopify=f"{active} | {S}")
    check("MUST PASS: Salla's Arabic description beside its Latin event name under declared meaning",
          [x for x in C.check_row("fields", ar, {"DR-INV-3"}, None, False, idx, [], {}) if "restates" in x], [])


def several_paths():
    """A complete list's `path` may name several paths joined by " ; " (the sweep of 14 December: WooCommerce's REST
    controllers list widened to the wc/v3 controllers registered from src/). An absence holds only where no path's file
    names the item."""
    first = "includes/rest-api/Controllers/Version3/class-wc-rest-orders-controller.php"
    second = "src/Admin/Features/Fulfillments/OrderFulfillmentsRestController.php"
    L = {"platform": "woocommerce", "list": "REST controllers", "repository": "woocommerce-11.2.1",
         "path": f"{first} ; {second}", "locator": "", "commit": "", "bound": "surface: the WC REST API"}
    key = f"woocommerce-11.2.1:{first} L1 sha256:" + "0" * 64
    check("a list over several paths: an item no path names is absent", C.check_absent("woocommerce", "zzz_not_named", key, [L]), [])
    got = C.check_absent("woocommerce", "fulfillment_id", key, [L])
    check("MUST FAIL: an item only the second path's file names is not absent",
          bool(got) and "names 'fulfillment_id'" in got[0], True)
    one = dict(L, path=first)
    check("the same item against the first path alone is absent (the defect the widening closes)",
          C.check_absent("woocommerce", "fulfillment_id", key, [one]), [])


if __name__ == "__main__":
    main()
