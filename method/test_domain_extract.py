# Tests method/domain_extract.py (studies/class-model/briefs/DR-domain-design.md, section 4, steps 1 and 2): its readers
# on small made-up fixtures (an OpenAPI document, an answer, a PHP controller), its counts against the sources' own
# (the design names Shopify's meta.json types, docs-operations' 285 and definitions' 409), and that every key it writes
# for the held sources resolves by structure (domain_keys.check_key). Each test names what it checks.
# Run: python3 -I method/test_domain_extract.py
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import domain_extract as E
import domain_keys as K

failures = []


def check(name, got, want):
    if got != want:
        failures.append(f"{name}: got {got!r}, want {want!r}")


OPENAPI = {
    "paths": {"/things/{id}": {"get": {"summary": "Get a thing", "security": [{"oauth": ["things.read"]}]},
                               "post": {"summary": "Pay for a thing",
                                        "requestBody": {"content": {"application/json": {"schema": {
                                            "type": "object", "title": "PayDto", "description": "What to pay",
                                            "properties": {"amount": {"type": "integer", "description": "In halalas"},
                                                           "card": {"type": "object", "properties": {"brand": {"type": "string"}}}}}}}},
                                        "responses": {"200": {"content": {"application/json": {"schema": {
                                            "type": "object", "properties": {"status": {"type": "string", "enum": ["paid", "pending"]},
                                                                             "owner": {"$ref": "#/components/schemas/Owner"}}}}}},
                                                      "x-401:Unauthorized": {"content": {"application/json": {"schema": {
                                                          "type": "object", "properties": {"message.text": {"type": "string"}}}}}}}}}},
    "components": {"schemas": {
        "Thing": {"type": "object", "properties": {
            "status": {"type": "string", "description": "Its status", "enum": ["new", "done"],
                       "x-apidog-enum": [{"value": "new", "description": "just made"}, {"value": "done", "description": "finished"}]},
            "amount": {"type": "number", "description": "How much"},
            "lines": {"type": "array", "items": {"type": "object", "properties": {"sku": {"type": "string"}}}},
            "owner": {"$ref": "#/components/schemas/Owner"},
            "place": {"anyOf": [{"type": "null"}, {"type": "object", "properties": {"city": {"type": "string"}}}]}}},
        "Owner": {"type": "object", "properties": {"name": {"type": "string"}}}}},
}

PHP_FIXTURE = """<?php
class Fixture_Parent_Controller {
	public function get_item_schema() {
		$schema = array(
			'title'      => 'thing',
			'properties' => array(
				'id'     => array(
					'description' => __( 'Unique identifier.', 'woocommerce' ),
					'type'        => 'integer',
				),
				'status' => array(
					'description' => __( 'Status.', 'woocommerce' ),
					'type'        => 'string',
					'enum'        => array( 'pending', 'paid' ),
				),
				'gone'   => array( 'type' => 'string' ),
			),
		);
		return $schema;
	}
}
"""


def main():
    # OpenAPI, on a made-up document
    keyf = lambda p, v: f"fixture {p or '/'}"
    rows = E.openapi_rows("x", "merchant API", "fixture", OPENAPI, keyf)
    items = [r[3] for r in rows]
    check("an operation row, then its scope, then its components", items[:3],
          ["GET /things/{id}", "GET /things/{id} scope:things.read", "GET /things/{id} Thing"])
    for it in ["GET /things/{id} Thing.status = new", "GET /things/{id} Thing.lines[].sku", "GET /things/{id} Thing.owner",
               "GET /things/{id} Thing.place{anyOf:1}.city", "GET /things/{id} Owner.name"]:
        check(f"the item {it} is extracted", it in items, True)
    st = {r[3]: r for r in rows}
    check("an enum value carries its own meaning", st["GET /things/{id} Thing.status = done"][5], "finished")
    check("an enum value is keyed at its place in the enum",
          st["GET /things/{id} Thing.status = done"][6], "fixture /components/schemas/Thing/properties/status/enum/1")
    check("a reference keeps its target as its type", st["GET /things/{id} Thing.owner"][4], "$ref:Owner")
    check("every item's pointer is the one its key gives",
          [r[3] for r in rows if len(r[3].split(" ", 2)) == 3 and "scope:" not in r[3] and " = " not in r[3]
           and not r[3].split(" ", 2)[2].startswith(("request", "response:"))
           and K.openapi_pointer(r[3].split(" ", 2)[2])[0] != r[6][len("fixture "):]], [])
    check("the pointer test reads the component rows", sum(1 for r in rows if len(r[3].split(" ", 2)) == 3
                                                          and "scope:" not in r[3] and " = " not in r[3]) > 8, True)
    # an operation's own request body and responses, outside components/schemas (Zid's provider pages, 012 and 001)
    for it, want in [("POST /things/{id} request", "/paths/~1things~1{id}/post/requestBody/content/application~1json/schema"),
                     ("POST /things/{id} request.amount", "/paths/~1things~1{id}/post/requestBody/content/application~1json/schema/properties/amount"),
                     ("POST /things/{id} request.card.brand", "/paths/~1things~1{id}/post/requestBody/content/application~1json/schema/properties/card/properties/brand"),
                     ("POST /things/{id} response:200.status = pending", "/paths/~1things~1{id}/post/responses/200/content/application~1json/schema/properties/status/enum/1"),
                     ("POST /things/{id} response:200.owner", "/paths/~1things~1{id}/post/responses/200/content/application~1json/schema/properties/owner"),
                     ("POST /things/{id} response:x-401:Unauthorized.message.text", "/paths/~1things~1{id}/post/responses/x-401:Unauthorized/content/application~1json/schema/properties/message.text")]:
        check(f"the inline item {it} is extracted at its pointer", st.get(it, [""] * 7)[6], "fixture " + want)
    check("a request body carries its own description", st["POST /things/{id} request.amount"][5], "In halalas")
    bodies = [r for r in rows if " request" in r[3] or " response:" in r[3]]
    check("every inline item's pointer is the one domain_keys.openapi_pointer reads from the document",
          [r[3] for r in bodies if " = " not in r[3]
           and K.openapi_pointer(r[3].split(" ", 2)[2], "/things/{id}", "post", OPENAPI)[0] != r[6][len("fixture "):]], [])
    sk = [r[3] for r in E.openapi_rows("x", "merchant API", "fixture", OPENAPI, keyf, skeleton=True)]
    check("the skeleton keeps relations and state enums", all(i in sk for i in
          ["GET /things/{id} Thing.owner", "GET /things/{id} Thing.status", "GET /things/{id} Thing.status = done"]), True)
    check("the skeleton leaves out plain values", "GET /things/{id} Thing.amount" in sk, False)

    # An answer, on a made-up document
    seen = set()
    doc = {"data": [{"amount": 5, "currency": "SAR"}, {"amount": 7, "currency": "SAR", "note": None}]}
    rows = E.instance_rows("x", "admin answer", "run", "GET h/p", doc, lambda p, v: f"k {p}", seen, exclude={""})
    check("one row per JSON path, as first seen", [(r[3], r[4], r[5], r[6]) for r in rows], [
        ("GET h/p $.data", "array", '[{"amount":5,"currency":"SAR"},{"amount":7,"currency":"SAR","note":null}]', "k /data"),
        ("GET h/p $.data[]", "object", '{"amount":5,"currency":"SAR"}', "k /data/0"),
        ("GET h/p $.data[].amount", "integer", "5", "k /data/0/amount"),
        ("GET h/p $.data[].currency", "string", '"SAR"', "k /data/0/currency"),
        ("GET h/p $.data[].note", "null", "null", "k /data/1/note")])
    check("a path seen before for the endpoint is not repeated",
          E.instance_rows("x", "admin answer", "run", "GET h/p", doc, lambda p, v: "k", seen, exclude={""}), [])

    # PHP, on a made-up controller
    with tempfile.TemporaryDirectory() as d:
        fp = os.path.join(d, "class-fixture.php")
        open(fp, "w").write(PHP_FIXTURE)
        php = E.PHP(fp)
        i, end = php.function("get_item_schema")
        while not (php.t(i).lower() == "array" and php.t(i + 1) == "("):
            i += 1
        schema, _ = php.value(i)
        check("a literal schema array is read", list(schema["properties"]), ["id", "status", "gone"])
        check("a translated description is its string", schema["properties"]["id"]["description"], "Unique identifier.")
        check("a property's line is its key's line", schema["properties"].lines["status"], 11)
        check("an enum's values keep their lines", (list(schema["properties"]["status"]["enum"]),
                                                    schema["properties"]["status"]["enum"].lines), (["pending", "paid"], [14, 14]))

    # The release's own schemas: inheritance and assignments
    rows = E.woo_schema_rows("WC_REST_Refunds_Controller")
    by = {r[3]: r for r in rows}
    check("Refunds inherits Order_Refunds' assignment of refund_total, keyed in the file that makes it",
          "class-wc-rest-order-refunds-controller.php" in by["WC_REST_Refunds_Controller::get_item_schema line_items[].refund_total"][6], True)
    check("Refunds' own array_merge adds parent_id", "WC_REST_Refunds_Controller::get_item_schema parent_id" in by, True)
    rows = E.woo_schema_rows("WC_REST_Orders_Controller")
    st = [r[3].split(" ", 1)[1] for r in rows if r[3].startswith("wc_get_order_statuses ")]
    check("the orders' status enum is followed to wc_get_order_statuses, its seven literal statuses", len(st), 7)
    check("a status constant is resolved to its value",
          next(r[4] for r in rows if r[3] == "wc_get_order_statuses OrderInternalStatus::PENDING"), "enum value wc-pending")
    cur = E.literal_function("get_woocommerce_currencies", None)
    check("the currency list is read from the file the function includes", (len(cur) > 150, cur[0][2]), (True, "i18n/currencies.php"))

    # --show: one part's own extract rows, from money.tsv's `part` column (inspection-DRB.md DRB-12)
    import subprocess
    def show(part, plat):
        p = subprocess.run([sys.executable, "-I", os.path.join(os.path.dirname(os.path.abspath(__file__)), "domain_extract.py"),
                            "--show", "money", "--part-name", part, "--platform", plat], capture_output=True, text=True)
        return p.returncode, [l.split("\t")[3] for l in p.stdout.splitlines()[1:]]
    rc, items = show("PAY", "shopify")
    check("--show PAY lists the payout's fields, and the app charges and Refund added by DRB-11",
          (rc, "ShopifyPaymentsPayout.issuedAt" in items, "AppSubscription.lineItems" in items, "Refund.totalRefundedSet" in items),
          (0, True, True, True))
    rc, items = show("EXT", "shopify")
    check("--show EXT holds the topics, and none of PAY's payout fields",
          (rc, any(i.startswith("WebhookSubscriptionTopic.") for i in items), any(i.startswith("ShopifyPaymentsPayout.") for i in items)),
          (0, True, False))
    rc, items = show("NOPE", "shopify")
    check("MUST FAIL: --show for a part money.tsv doesn't name", rc, 1)

    # --show only prints: every file under extract/ (and select/) stays byte-identical, whatever the arguments
    import hashlib, shutil, glob as G
    with tempfile.TemporaryDirectory() as d:
        for sub in ("select", "extract"):
            shutil.copytree(os.path.join(E.DOMAIN, sub), os.path.join(d, sub))
        sums = lambda: {os.path.relpath(f, d): hashlib.sha256(open(f, "rb").read()).hexdigest()
                        for f in G.glob(os.path.join(d, "**", "*"), recursive=True) if os.path.isfile(f)}
        before = sums()
        keep, E.DOMAIN = E.DOMAIN, d
        try:
            import io, contextlib
            for argv in (["--show", "money", "--part-name", "PAY", "--platform", "zid"], ["--show=money", "--part-name=OMM"],
                         ["--show", "money", "--part-name", "EXT", "--platform", "salla"]):
                with contextlib.redirect_stdout(io.StringIO()) as buf:
                    rc = E.main(argv)
                check(f"{' '.join(argv)}: prints rows and exits 0", (rc, buf.getvalue().count("\n") > 1), (0, True))
                check(f"{' '.join(argv)}: every file under extract/ and select/ byte-identical", sums(), before)
            for argv, why in ((["--shw", "money", "--part-name", "PAY"], "a misspelt option"),
                              (["--show", "money", "--part", "PAY"], "--part for --part-name"),
                              (["--show", "money"], "--show without --part-name"),
                              (["--part-name", "PAY"], "--part-name without --show"),
                              (["--show", "money", "--part-name", "PAY", "--skeleton"], "--show beside --skeleton"),
                              (["money"], "a stray word")):
                with contextlib.redirect_stderr(io.StringIO()):
                    try:
                        rc = E.main(argv)
                    except SystemExit as e:
                        rc = e.code
                check(f"MUST FAIL: {why}: exit 2", rc, 2)
                check(f"{why}: nothing written", sums(), before)
        finally:
            E.DOMAIN = keep

    # Salla's app scopes, each named by its own scope (its area's slug and its option)
    sc = [r for r in E.salla_scopes() if r[2] == "salla/portal-app-scopes/partner@en"]
    names = [r[3] for r in sc]
    check("each Salla app scope names its area and option (no two alike)", (len(names), len(set(names))), (len(sc), len(sc)))
    check("Salla's orders scopes", [n for n in names if n.startswith("partner@en orders")],
          ["partner@en orders", "partner@en orders.read", "partner@en orders.read_write"])
    check("MUST FAIL: no app scope reads only `partner@en read` or `partner@en read_write`",
          [n for n in names if n in ("partner@en read", "partner@en read_write")], [])
    check("each app scope's key resolves by structure", [r[3] for r in sc if not K.check_key(dict(zip(E.COLS, r)))[0]], [])
    sel = E.read_select_rows(os.path.join(E.DOMAIN, "select", "money.tsv"))
    check("every row of money.tsv names its part", sorted({r["part"] for r in sel}), ["EXT", "OMM", "PAY"])
    check("money.tsv's design references are section 5's current lines or section 2's",
          sorted({x for r in sel for x in __import__("re").findall(r"design:(\d+)", r["named_in"])}),
          ["151", "152", "153", "154", "155", "37", "38", "39", "40", "41"])

    sessions = {"PaymentSession", "CaptureSession", "RefundSession", "VoidSession", "VerificationSession"}
    named = {r["identifier"].rsplit(":", 1)[1] for r in sel if r["reader"] == "gql" and "payments-apps" in r["identifier"]
             and r["part"] == "EXT" and r["named_in"].startswith("reading")}
    check("money.tsv names the payments apps' five session types, EXT, as readings (DRB-11)", sessions <= named, True)
    rc, items = show("EXT", "shopify")
    check("--show EXT holds every session type", sessions <= set(items), True)
    check("money.tsv's market row reads 'what markets state about payments, if anything' (DRB-10)",
          any(r["identifier"].endswith(":Market") and "what markets state about payments, if anything" in r["named_in"]
              for r in sel), True)

    # Counts against the sources' own
    for what, got, want in E.counts():
        check(f"count: {what}", got, want)

    # Every key written resolves by structure
    for sub in ("", "skeleton/"):
        for p in E.PLATFORMS:
            fp = os.path.join(E.DOMAIN, "extract", sub + p + ".tsv")
            if not os.path.isfile(fp):
                failures.append(f"{fp} not written: run domain_extract.py first")
                continue
            import csv
            with open(fp, encoding="utf-8", newline="") as f:
                rws = list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
            bad = [(r["item"], K.check_key(r)[1]) for r in rws[::max(1, len(rws) // 400)] if not K.check_key(r)[0]]
            check(f"{sub}{p}.tsv: a sample of its keys resolve by structure", bad[:3], [])
            check(f"{sub}{p}.tsv: its columns", list(rws[0].keys()) if rws else E.COLS, E.COLS)

    if failures:
        print(f"{len(failures)} failed:\n  " + "\n  ".join(failures))
        sys.exit(1)
    print("all domain_extract tests pass")


if __name__ == "__main__":
    main()
