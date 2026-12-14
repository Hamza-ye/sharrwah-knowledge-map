# Tests the role rule of method/domain_merge.py (studies/class-model/domain/roles.tsv; DR-domain-design.md, section 3,
# "established"): a holder counts toward established only within its role, WooCommerce on a platform-operated service's
# row only where its evidence is WooPayments'. Rows are made up in a temporary domain folder holding a copy of the
# committed roles.tsv; their evidence entries copy keys as the domain's files write them. Also check_domain.description()
# on a cited value whose title is an object keyed by language. MUST FAIL marks a test that breaks the rule.
# Run: python3 -I method/test_domain_roles.py
import os, shutil, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import domain_merge as M
import check_domain as C

failures = []


def check(name, got, want):
    if got != want:
        failures.append(f"{name}: got {got!r}, want {want!r}")


S = "stated in a complete list"
SH = "shopify Order.totalPriceSet <- observed-sh@0000000000000000000000000000000000000000:structures/shopify/admin-graphql-schema/2026-10/items.jsonl /1 sha256:00"
# a WooCommerce core code key, a WooPayments REST answer, a WooPayments onboarding structure, a woocommerce.com page
CORE = ("woocommerce WC_REST_Orders_Controller::get_item_schema total <- woocommerce-11.2.1:includes/rest-api/Controllers/"
        "Version2/class-wc-rest-orders-v2-controller.php L1320 sha256:b6f774b184ea8fc96ac6efc5694d1f27c3fb722fd54129c1bac509d9c577e6fc")
REST = ("woocommerce GET belfast-portal-fruit-sell.trycloudflare.com?rest_route=/wc/v3/payments/deposits/overview-all "
        "$.balance.available[].amount <- other-product-class@0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4:woocommerce/raw/runs/"
        "20261029T090147Z-wpcom-connect-en/answers/belfast-portal-fruit-sell.trycloudflare.com/index.php/"
        "cc31d8f513e094f514a20597697560c11d9549a979d3a889758e89e77f1f4a73.json /balance/available/0/amount "
        "sha256:5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9")
REST_GATEWAYS = REST.replace("rest_route=/wc/v3/payments/deposits/overview-all", "rest_route=/wc/v3/payment_gateways/cod")
ONBOARDING = ("woocommerce payment_methods <- other-product-class@0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4:woocommerce/"
              "structures/woopayments-onboarding/items.jsonl /0 --in /steps/0 "
              "sha256:f2b3ca9161cd357828522e282baa6f559cdba25db96ab8dc0a89212e148ac381")
PLUGIN = "woocommerce WC_Payments_Account::get_balance <- woocommerce-payments-9.9.0:includes/class-wc-payments-account.php L10 sha256:00"
DOC = ("woocommerce WooPayments charges a currency conversion fee <- sharrwah-knowledge-map@5eab5b172bbeb5e7038891eea3d863ae"
       "9d184801:evidence/product-class/runs/20261010T235357Z-q1-woocommerce-sources/items/060-woocommerce.com/text.txt L39 "
       "sha256:fedb9d3afa185300924b619cffb7d7d55b8d3e8e07db54e08b3d49a0325177b7")
STRIPE_DOC = ("woocommerce Stripe <- sharrwah-knowledge-map@5eab5b172bbeb5e7038891eea3d863ae9d184801:evidence/product-class/"
              "runs/20261010T235357Z-q1-woocommerce-sources/items/041-woocommerce.com/text.txt L129 "
              "sha256:814cae4b961322a519bc91d8bf480e0befc5518fdac3b137a065f36c20c94d76")


def row(f="fields", rid="DRF-ORD-1", record="DR-ORD-1", woo=CORE, **kv):
    """Shopify and WooCommerce hold it, one declared-meaning group, meanings same: established wherever both count."""
    r = {h: "" for h in M.COLUMNS[f]}
    for p in M.PLATFORMS:
        r[p] = "- | not held"
    r.update(id=rid, scope="general", shopify=f"Order.totalPriceSet | {S}", basis="declared meaning: shopify, woocommerce",
             meanings="same", evidence=f"{SH} ;; {woo}")
    r["woocommerce"] = f"{woo.split(' <- ')[0][len('woocommerce '):]} | {S}"
    if f == "records":
        r.update(hub=rid.split("-")[1], record="a record")
    else:
        r["record"] = record
    r.update(kv)
    return r


def main():
    tmp = tempfile.mkdtemp()
    try:
        d = os.path.join(tmp, "domain")
        os.makedirs(d)
        shutil.copy(os.path.join(M.DOMAIN, M.ROLES), d)
        roles, problems = M.read_roles(d)
        check("the committed roles.tsv reads with no problem", problems, [])
        st = lambda r: M.compute_status(r, roles)

        # the four the brief names
        check("Shopify and WooCommerce, on a commerce-concepts row (DR-ORD-1): established", st(row()), "established")
        sto = row(rid="DRF-STO-3", record="DR-STO-1")
        check("MUST FAIL: the same pair on an STO row: not established", st(sto), "open")
        check("MUST FAIL: ... and the change is reported, with the holder not counted", M.role_change(sto, roles),
              ("established", "open", ["woocommerce"]))
        pay3 = row(rid="DRF-PAY-9", record="DR-PAY-3", woo=REST)
        check("WooCommerce with a WooPayments REST key on DR-PAY-3: established with Shopify", st(pay3), "established")
        check("... and the role rule changes nothing there", M.role_change(pay3, roles), None)
        ext = row(rid="DRF-EXT-9", record="DR-EXT-9")
        check("an uncovered record of a hub no role lists (DR-EXT-9): every holder counts, unchanged", st(ext), "established")
        check("... and no change is reported", (M.role_of(ext, roles), M.role_change(ext, roles)), (None, None))

        # the exception, entry by entry
        check("a WooPayments onboarding structure (woopayments-*) meets the exception",
              st(row(rid="DRF-PAY-9", record="DR-PAY-3", woo=ONBOARDING)), "established")
        check("a key into the WooPayments plugin's code meets the exception",
              st(row(rid="DRF-PAY-9", record="DR-PAY-3", woo=PLUGIN)), "established")
        check("MUST FAIL: WooCommerce core's code on DR-PAY-3 is not WooPayments", st(row(rid="DRF-PAY-9", record="DR-PAY-3")), "open")
        check("a WooPayments documentation page (woocommerce.com/document/woopayments/…, by its fetch.json) counts",
              st(row(rid="DRF-PAY-9", record="DR-PAY-3", woo=DOC)), "established")
        check("MUST FAIL: a woocommerce.com page that is not WooPayments' (/document/stripe/) does not count",
              st(row(rid="DRF-PAY-9", record="DR-PAY-3", woo=STRIPE_DOC)), "open")
        check("MUST FAIL: the row's text naming WooPayments does not make a page WooPayments'",
              st(row(rid="DRF-PAY-9", record="DR-PAY-3", woo=STRIPE_DOC.replace("woocommerce ", "woocommerce WooPayments ", 1))),
              "open")
        mixed_doc = row(rid="DRF-PAY-9", record="DR-PAY-3", woo=DOC)
        mixed_doc["evidence"] += " ;; " + STRIPE_DOC
        check("MUST FAIL: a WooPayments page beside a page that is not: every entry must be WooPayments'", st(mixed_doc), "open")
        check("MUST FAIL: another REST route (/wc/v3/payment_gateways) is not WooPayments'",
              st(row(rid="DRF-PAY-9", record="DR-PAY-3", woo=REST_GATEWAYS)), "open")
        mixed = row(rid="DRF-PAY-9", record="DR-PAY-3", woo=REST)
        mixed["evidence"] += " ;; " + CORE
        check("MUST FAIL: one WooPayments entry beside a core one: every WooCommerce entry must be WooPayments'",
              st(mixed), "open")

        # which role a row has
        check("a listed record wins over its hub: DR-PAY-1 is commerce concepts", M.role_of(row(rid="DRF-PAY-2", record="DR-PAY-1"),
              roles)["role"], "commerce concepts")
        check("a record row's role is its own id's: DR-STO-1", st(row(f="records", rid="DR-STO-1")), "open")
        check("a record row listed by id: DR-PAY-5 is commerce concepts", st(row(f="records", rid="DR-PAY-5")), "established")
        check("a hub listed for the service role: CFG", st(row(rid="DRT-CFG-1", record="DR-CFG-1", f="settings")), "open")

        # what stays the same
        reg = row(rid="DRF-STO-3", record="DR-STO-1", basis="declared meaning: shopify, salla, woocommerce",
                  salla=f"x | {S}", evidence=f"{SH} ;; salla x <- k ;; {CORE}")
        check("WooCommerce not counted, Shopify and Salla still two: established", st(reg), "established")
        check("varies still reads a holder outside its role", st(row(rid="DRF-STO-3", record="DR-STO-1", meanings="differ")),
              "varies")
        three = row(rid="DRF-STO-3", record="DR-STO-1", basis="declared meaning: shopify, woocommerce, bigcommerce",
                    bigcommerce=f"y | {S}", evidence=f"{SH} ;; bigcommerce y <- k ;; {CORE}")
        check("Shopify and BigCommerce, both witnesses, carry it on an STO row", st(three), "established")
        check("the established check (check_domain.established_ok) applies the roles too",
              (C.established_ok(sto, roles), C.established_ok(sto), C.established_ok(three, roles)), (False, True, True))
        check("no roles given: every holder counts, as before", M.compute_status(sto), "established")
        check("a domain folder with no roles.tsv has no roles", M.read_roles(tmp), ([], []))

        # a malformed roles.tsv is a problem
        bad = os.path.join(tmp, "bad")
        os.makedirs(bad)
        with open(os.path.join(bad, M.ROLES), "w") as fh:
            fh.write("# a comment\nrole\tapplies_to\twitnesses\texcept\nA\tSTO;XYZ\tshopify;amazon\t\nB\tSTO\tshopify\tsalla, where\n")
        _, bp = M.read_roles(bad)
        check("MUST FAIL: an unknown hub, an unknown witness, a hub in two roles, an exception with no test",
              [any(t in p for p in bp) for t in ("'XYZ'", "'amazon'", "STO is in two roles", "its exception names 'salla'")],
              [True] * 4)

        # through the merge and the check: the changed row is printed and noted
        M.write_tsv(os.path.join(d, "parts", "DR-STO-1", "fields.tsv"), M.COLUMNS["fields"], [sto])
        M.write_tsv(os.path.join(d, "parts", "DR-ORD-1", "fields.tsv"), M.COLUMNS["fields"], [row()])
        changes = []
        out, _ = M.merge(d, role_changes=changes)
        check("the merge computes the role rule's status", {r["id"]: r["status"] for r in out["fields"]},
              {"DRF-STO-3": "open", "DRF-ORD-1": "established"})
        check("the merge lists the changed row", M.role_lines(changes),
              ["DRF-STO-3\testablished -> open\tnot counted: woocommerce (role: how a platform-operated service runs stores)"])
        problems, notes = C.check(d, only=["DR-STO-1"], merged_files=False)
        check("the check's NOTE lists it too", [n for n in notes if n.startswith(M.ROLES + ": DRF-")],
              [M.ROLES + ": " + M.role_lines(changes)[0]])
        check("MUST FAIL: a row the rule leaves open needs closes_by, and the problem says why it is open",
              any("DRF-STO-3" in p and "closes_by" in p and "open by the role rule" in p for p in problems), True)
        _, notes = C.check(d, only=["DR-ORD-1"], merged_files=False)
        check("a part the rule doesn't change has no such NOTE", [n for n in notes if n.startswith(M.ROLES)], [])
    finally:
        shutil.rmtree(tmp)
    object_titles()
    for f in failures:
        print("FAIL\t" + f)
    print(f"{len(failures)} failure(s)")
    sys.exit(1 if failures else 0)


def object_titles():
    """check_domain.description() on a cited value whose title is an object keyed by language (Salla's help-centre
    articles): its `en`, else its `ar`, else its first string; none, "" and no crash."""
    check("an object title gives its string (en)", C.text_of({"ar": "عنوان", "en": "A title"}), "A title")
    check("... else its ar", C.text_of({"ar": "عنوان", "fr": "Un titre"}), "عنوان")
    check("... else its first string value", C.text_of({"fr": "Un titre", "de": "Ein Titel"}), "Un titre")
    check("MUST FAIL: an object with no string value gives \"\"", C.text_of({"en": None, "ar": {"x": 1}, "n": 3}), "")
    check("MUST FAIL: a list or a number gives \"\"", (C.text_of(["a"]), C.text_of(3), C.text_of(None)), ("", "", ""))
    key = ("observed-sa@b0bd0b16355f5a7de0358db4895f3e77c2e1fc96:structures/salla/portal-help-center-article/partner@en/"
           "items.jsonl /0 --in /articles/11 sha256:b3f6c0b826eb334df0188061aecd45b46b0a234963d187fbe6f7cfc5ac300673")
    try:
        got = C.description("Is the developer obligated to provide technical support for the application?", key, {}, {})
    except Exception as e:  # noqa: BLE001 - the crash this guards against
        got = f"raised {type(e).__name__}: {e}"
    check("Salla's help-centre article SA-E-3ac2f784, its title an object: its English title, no crash", got,
          "Is the developer obligated to provide technical support for the application?")


if __name__ == "__main__":
    main()
