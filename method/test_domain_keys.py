# Tests method/domain_keys.py: check_key() resolves a key by structure (studies/class-model/briefs/DR-domain-design.md,
# section 4, step 7), on fixtures taken from the held sources at the commits the repositories hold, each test naming
# the case. Among them, the case that must fail: a payout field quoted under type Order (inspection-DR.md, DR-6), which
# method/quote_check.py alone passes. With $OBSERVED_SH_PYTHON set (or observed-sh's .venv present), the observed-sh
# keys are also checked by observed-sh's own capture/check.py --cite.
# Run: python3 -I method/test_domain_keys.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import domain_keys as K

failures = []


def check(name, got, want):
    if got != want:
        failures.append(f"{name}: got {got!r}, want {want!r}")


def sh_row(tname):
    """(at, row) of a type in the admin schema's 2026-10 folder, as observed-sh's HEAD holds it."""
    path = "structures/shopify/admin-graphql-schema/2026-10/items.jsonl"
    for r in K.view_index("observed-sh", K.head("observed-sh"), path).values():
        if r.get("name") == tname:
            return r["at"], r
    raise LookupError(tname)


def member(r, name):
    i = next(i for i, f in enumerate(r["fields"]) if f["name"] == name)
    return i, r["fields"][i]


def ok(row, cite=False):
    return K.check_key(row, cite=cite)[0]


def main():
    path = "structures/shopify/admin-graphql-schema/2026-10/items.jsonl"
    p_at, payout = sh_row("ShopifyPaymentsPayout")
    o_at, order = sh_row("Order")
    i, issued = member(payout, "issuedAt")
    payout_key = K.key("observed-sh", path, p_at, inside=f"/fields/{i}", sha=K.json_sha(issued))
    desc = issued["description"]

    # GraphQL
    check("a payout field cited as its own: passes",
          ok({"item": "ShopifyPaymentsPayout.issuedAt", "description": desc, "key": payout_key}), True)
    check("MUST FAIL (DR-6): a payout field quoted under type Order, with the payout's key",
          ok({"item": "Order.issuedAt", "description": desc, "key": payout_key}), False)
    check("MUST FAIL (DR-6): a payout field quoted under type Order, at Order's row and the payout field's place",
          ok({"item": "Order.issuedAt", "description": desc,
              "key": K.key("observed-sh", path, o_at, inside=f"/fields/{i}", sha=K.json_sha(issued))}), False)
    check("MUST FAIL: a description that is not the member's own",
          ok({"item": "ShopifyPaymentsPayout.issuedAt", "description": order["description"], "key": payout_key}), False)
    check("MUST FAIL: a sha256 that is not the value's",
          ok({"item": "ShopifyPaymentsPayout.issuedAt", "description": desc, "key": payout_key[:-64] + "0" * 64}), False)
    check("a type cited whole: passes",
          ok({"item": "Order", "description": order["description"],
              "key": K.key("observed-sh", path, o_at, sha=K.json_sha(order))}), True)
    check("MUST FAIL: a member cited without --in",
          ok({"item": "Order.id", "description": "", "key": K.key("observed-sh", path, o_at, sha=K.json_sha(order))}), False)
    check("MUST FAIL: a key in no citation form", ok({"item": "Order", "key": "observed-sh:Order"}), False)
    check("MUST FAIL: a key naming no commit",
          ok({"item": "Order", "key": f"observed-sh:{path} {o_at}"}), False)

    # OpenAPI: Salla's docs-operations, line 62 (GET /settlements/instant)
    ops = "structures/salla/docs-operations/md-openapi/items.jsonl"
    line = next(n for n, r in enumerate(K.jsonl_rows("observed-sa", K.head("observed-sa"), ops))
                if r["path"] == "/settlements/instant" and r["method"] == "get")
    sett = K.jsonl_rows("observed-sa", K.head("observed-sa"), ops)[line]["document"]["components"]["schemas"]["Settlement"]
    st = sett["properties"]["status"]
    skey = K.key("observed-sa", ops, f"/{line}", inside="/document/components/schemas/Settlement/properties/status",
                 sha=K.json_sha(st))
    check("Salla: Settlement.status cited at its component: passes",
          ok({"item": "GET /settlements/instant Settlement.status", "description": st["description"], "key": skey}), True)
    check("MUST FAIL: Salla: the settlement's status quoted under Transaction",
          ok({"item": "GET /settlements/instant Transaction.status", "description": st["description"], "key": skey}), False)
    check("MUST FAIL: Salla: a method and path the document does not hold",
          ok({"item": "GET /transactions Settlement.status", "description": st["description"], "key": skey}), False)
    j = st["enum"].index("settled")
    ekey = K.key("observed-sa", ops, f"/{line}", inside=f"/document/components/schemas/Settlement/properties/status/enum/{j}",
                 sha=K.json_sha("settled"))
    meaning = next(e["description"] for e in st["x-apidog-enum"] if e["value"] == "settled")
    check("Salla: an enum value with its own meaning: passes",
          ok({"item": "GET /settlements/instant Settlement.status = settled", "description": meaning, "key": ekey}), True)
    check("MUST FAIL: Salla: an enum value cited at another value's place",
          ok({"item": "GET /settlements/instant Settlement.status = pending", "description": meaning, "key": ekey}), False)

    # OpenAPI: Zid's View Order page, held in this repository
    rel = "evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/067-docs.zid.sa/raw.txt"
    ls = open(os.path.join(K.ROOT, rel), encoding="utf-8").read().split("\n")
    a = ls.index("```yaml") + 2
    b = next(n for n in range(a, len(ls)) if ls[n] == "```")
    doc = K.yaml_doc("\n".join(ls[a - 1:b]))
    prop = doc["components"]["schemas"]["DefaultOrderSerializer"]["properties"]["order_status"]
    zkey = K.key("sharrwah-knowledge-map", rel, f"L{a}-L{b}",
                 inside="/components/schemas/DefaultOrderSerializer/properties/order_status", sha=K.json_sha(prop))
    check("Zid: View Order's order_status: passes",
          ok({"item": "GET /v1/managers/store/orders/{order-id}/view DefaultOrderSerializer.order_status", "key": zkey}), True)
    check("MUST FAIL: Zid: order_status quoted under another component",
          ok({"item": "GET /v1/managers/store/orders/{order-id}/view OrderStatus.order_status", "key": zkey}), False)

    # OpenAPI: an operation's own request body and response, outside components/schemas (Zid's provider page, 001)
    rel = "evidence/product-class/runs/20261019T003327Z-proposals-Q7-zid/items/001-docs.zid.sa/raw.txt"
    ls = open(os.path.join(K.ROOT, rel), encoding="utf-8").read().split("\n")
    a = ls.index("```yaml") + 2
    b = next(n for n in range(a, len(ls)) if ls[n] == "```")
    doc = K.yaml_doc("\n".join(ls[a - 1:b]))
    op = "/paths/~1{ProviderUrl}~1payments/post"
    body = lambda inside: K.key("sharrwah-knowledge-map", rel, f"L{a}-L{b}", inside=inside, sha=K.json_sha(K.pointer(doc, inside)))
    req = f"{op}/requestBody/content/application~1json/schema"
    resp = f"{op}/responses/200/content/application~1json/schema"
    amount = K.pointer(doc, req + "/properties/amount")
    check("Zid: a request body's property, by path, method, request and property: passes",
          ok({"item": "POST /{ProviderUrl}/payments request.amount", "description": amount["description"],
              "key": body(req + "/properties/amount")}), True)
    check("Zid: the request body itself: passes",
          ok({"item": "POST /{ProviderUrl}/payments request", "key": body(req)}), True)
    check("Zid: a response's property and its enum value: pass",
          (ok({"item": "POST /{ProviderUrl}/payments response:200.status", "key": body(resp + "/properties/status")}),
           ok({"item": "POST /{ProviderUrl}/payments response:200.status = pending", "key": body(resp + "/properties/status/enum/1")})),
          (True, True))
    check("MUST FAIL: Zid: a request's property cited as the response's",
          ok({"item": "POST /{ProviderUrl}/payments response:200.amount", "key": body(req + "/properties/amount")}), False)
    check("MUST FAIL: Zid: a response's property under another code",
          ok({"item": "POST /{ProviderUrl}/payments response:400.status", "key": body(resp + "/properties/status")}), False)
    check("MUST FAIL: Zid: a request's property under another method",
          ok({"item": "GET /{ProviderUrl}/payments request.amount", "key": body(req + "/properties/amount")}), False)
    check("openapi_pointer reads a request and a response by the document",
          (K.openapi_pointer("request.amount", "/{ProviderUrl}/payments", "post", doc)[0],
           K.openapi_pointer("response:200.status = paid", "/{ProviderUrl}/payments", "post", doc)),
          (req + "/properties/amount", (resp + "/properties/status", "paid")))
    check("openapi_pointer: a response code with a space and a colon, and a property name with a dot",
          K.openapi_pointer("response:x-200:Deprecated Response.a.b.c", "/p", "get",
                            {"paths": {"/p": {"get": {"responses": {"x-200:Deprecated Response": {"content": {"application/json": {
                                "schema": {"properties": {"a.b": {"properties": {"c": {}}}}}}}}}}}}})[0],
          "/paths/~1p/get/responses/x-200:Deprecated Response/content/application~1json/schema/properties/a.b/properties/c")

    # A list's option named by its own scope: Salla's app scopes, `<area>.<option>` (docs-operations' scope names)
    sc = "structures/salla/portal-app-scopes/partner@en/items.jsonl"
    rows_sc = K.jsonl_rows("observed-sa", K.head("observed-sa"), sc)
    n = next(i for i, r_ in enumerate(rows_sc) if r_["slug"] == "orders")
    jw = next(j for j, o in enumerate(rows_sc[n]["options"]) if o["item"] == "read_write")
    okey = K.key("observed-sa", sc, f"/{n}", inside=f"/options/{jw}", sha=K.json_sha(rows_sc[n]["options"][jw]))
    check("Salla: an app scope named by its area and option: passes", ok({"item": "partner@en orders.read_write", "key": okey}), True)
    check("MUST FAIL: Salla: an app scope under another area", ok({"item": "partner@en customers.read_write", "key": okey}), False)
    check("MUST FAIL: Salla: an app scope with another option", ok({"item": "partner@en orders.read", "key": okey}), False)

    # An answer: Salla's store-wallet summary
    ans = "raw/runs/20261008T122729Z-sweep-merchant-menus-ar/responses/1722.json"
    ep = "GET api.salla.dev/admin/v2/store-wallet/wallet/summary"
    v = K.json_file("observed-sa", K.head("observed-sa"), ans)["data"]["store_validation"]["is_store_documented"]
    akey = K.key("observed-sa", ans, "/data/store_validation/is_store_documented", sha=K.json_sha(v))
    check("an answer's value at its pointer: passes",
          ok({"item": f"{ep} $.data.store_validation.is_store_documented", "type": "boolean", "key": akey}), True)
    check("MUST FAIL: an answer's value under another JSON path",
          ok({"item": f"{ep} $.data.total_balance", "type": "boolean", "key": akey}), False)
    check("MUST FAIL: an answer's value under another endpoint",
          ok({"item": f"GET api.salla.dev/admin/v2/transactions $.data.store_validation.is_store_documented",
              "type": "boolean", "key": akey}), False)
    check("MUST FAIL: an answer's value with another type seen",
          ok({"item": f"{ep} $.data.store_validation.is_store_documented", "type": "string", "key": akey}), False)

    # Code: WooCommerce's payment gateway schema
    rel = "includes/rest-api/Controllers/Version3/class-wc-rest-payment-gateways-controller.php"
    src = open(os.path.join(K.REPOS["woocommerce-11.2.1"], rel), encoding="utf-8").read().split("\n")
    span = K.function_span(src, "get_item_schema")
    n = next(i for i, l in enumerate(src, start=1) if "'enabled'" in l and span[0] <= i <= span[1])
    wkey = K.key("woocommerce-11.2.1", rel, f"L{n}", sha=K.lines_sha(src[n - 1]))
    check("Woo: a schema property at its line inside get_item_schema: passes",
          ok({"item": "WC_REST_Payment_Gateways_Controller::get_item_schema enabled", "key": wkey}), True)
    check("MUST FAIL: Woo: another property at that line",
          ok({"item": "WC_REST_Payment_Gateways_Controller::get_item_schema order", "key": wkey}), False)
    first = next(i for i, l in enumerate(src, start=1) if "'enabled'" in l)   # in prepare_item_for_response
    if first < span[0]:
        check("MUST FAIL: Woo: a line outside the function the item names",
              ok({"item": "WC_REST_Payment_Gateways_Controller::get_item_schema enabled",
                  "key": K.key("woocommerce-11.2.1", rel, f"L{first}", sha=K.lines_sha(src[first - 1]))}), False)

    # Round trips
    check("esc and unesc round-trip", K.unesc(K.esc("a\tb\nc\\d")), "a\tb\nc\\d")
    check("a key with a space in its pointer round-trips",
          K.parse_key(K.key("observed-sa", ops, "/1", inside="/document/components/schemas/AvailableCurrencies /type"))["inside"],
          "/document/components/schemas/AvailableCurrencies /type")
    check("json_path spells array indexes as []", K.json_path("/data/0/amount"), "$.data[].amount")
    check("openapi_pointer reads combinators and arrays",
          K.openapi_pointer("C{anyOf:1}.a[].b = x"),
          ("/components/schemas/C/anyOf/1/properties/a/items/properties/b", "x"))

    # The contrast DR-6 found: quote_check.py alone finds the quote anywhere in the introspection record
    import quote_check as Q
    warc = "raw/runs/20260930T002617Z-graphql-introspection/fetch.warc.gz"
    if os.path.isfile(os.path.join(os.environ.get("OBSERVED_SH_ARCHIVE", "/home/user/observed-sh-archive"), warc)):
        S = Q.Sources({"observed-sh": K.REPOS["observed-sh"]})
        check("quote_check.py alone finds the payout field's words under 'type Order' (why the structural check exists)",
              S.check_quote("issuedAt " + desc, f"observed-sh@{K.head('observed-sh')}:{warc}", "1029798 (type Order)")[0],
              "found")
    else:
        print("skipped: quote_check.py's contrast case needs the introspection archive (method/observed_archive.py)")

    # observed-sh's own check of the citation
    py = os.environ.get("OBSERVED_SH_PYTHON") or os.path.join(K.REPOS["observed-sh"], ".venv/bin/python")
    if os.path.exists(py):
        check("check.py --cite: the payout field's key holds",
              K.check_key({"item": "ShopifyPaymentsPayout.issuedAt", "description": desc, "key": payout_key}, cite=True)[0], True)
        k = K.parse_key(K.key("observed-sh", path, o_at, inside=f"/fields/{i}", sha=K.json_sha(issued)))
        check("MUST FAIL: check.py --cite: the payout field's value under Order's row", K.cite_sh(k)[0], False)
    else:
        print(f"skipped: observed-sh's check.py --cite needs its setup (no {py})")

    # the readers the seven records need (13 December)
    tax = "structures/shopify/product-taxonomy/v2026-10/categories/ap.jsonl"
    check("a view file in a folder under its structure's label is a view (its meta.json above names it)",
          (K.view_rows(tax), K.view_rows("structures/shopify/product-taxonomy/v2026-10/no-such.jsonl")), (True, False))
    at, r = next(iter(K.view_index("observed-sh", K.head("observed-sh"), tax).items()))
    k = K.key("observed-sh", tax, at, inside="/full_name", sha=K.json_sha(r["full_name"]))
    check("a view row read as an instance: the path its at and --in spell",
          ok({"item": "v2026-10/categories/ap.jsonl $.verticals[].categories[].full_name", "type": "string", "key": k}), True)
    check("MUST FAIL: the same value named at another path",
          ok({"item": "v2026-10/categories/ap.jsonl $.categories[].full_name", "type": "string", "key": k}), False)
    check("MUST FAIL: the same value named in another vertical's file",
          ok({"item": "v2026-10/categories/aa.jsonl $.verticals[].categories[].full_name", "type": "string", "key": k}), False)
    check("an item with a price in it is no instance", K.source_kind({"repo": "observed-sa", "path": "x", "loc": "/0"},
                                                                      "en-sa Basic at $27 a month"), "list")
    # a file a run lists for two calls (the same bytes answered with and without a trailing slash)
    run = "zid/raw/runs/20261028T160128Z-dashboard-routes-rest-en"
    f = "answers/hermod.zid.sa/v1/managers/store/customers/438d1c0f35825cc606084133b50d53af8cb0a9fdcad4f137f90bc4f0ce3abdad.json"
    doc = K.json_file("other-product-class", K.head("other-product-class"), f"{run}/{f}")
    if True:
        ck = K.key("other-product-class", f"{run}/{f}", "/customers", sha=K.json_sha(doc["customers"]))
        check("an answer the run lists for two calls is either call's",
              [ok({"item": f"GET hermod.zid.sa/v1/managers/store/customers{x} $.customers", "type": "array", "key": ck})
               for x in ("", "/")], [True, True])
        check("MUST FAIL: an answer named for a call the run does not list for it",
              ok({"item": "GET hermod.zid.sa/v1/managers/store/orders $.customers", "type": "array", "key": ck}), False)

    # a type name several schemas share (Cart, CartLine, Operation): the source is the key's, never the name's
    sf = "structures/shopify/storefront-graphql-schema/2026-10/items.jsonl"
    ct = "structures/shopify/functions-graphql-schema/cart_transform/2026-10/items.jsonl"
    def type_key(view, tname):
        r = next(r for r in K.view_index("observed-sh", K.head("observed-sh"), view).values() if r.get("name") == tname)
        return K.key("observed-sh", view, r["at"], sha=K.json_sha(r)), r
    for tname in ("Cart", "CartLine", "Operation"):
        try:
            (ka, ra), (kb, rb) = type_key(sf, tname), type_key(ct, tname)
        except StopIteration:
            (ka, ra), (kb, rb) = type_key(ct, tname), type_key(
                "structures/shopify/functions-graphql-schema/payment_customization/2026-10/items.jsonl", tname)
        check(f"{tname} in two schemas: each key resolves with its own schema's description",
              (ok({"item": tname, "description": ra.get("description") or "", "key": ka}),
               ok({"item": tname, "description": rb.get("description") or "", "key": kb})), (True, True))
        if (ra.get("description") or "") != (rb.get("description") or ""):
            check(f"MUST FAIL: {tname}'s description from the other schema, at this schema's key",
                  ok({"item": tname, "description": ra.get("description") or "", "key": kb}), False)
        check(f"{tname}: the value at the key is the key's schema's own row",
              K.located(K.parse_key(kb))[0].get("description"), rb.get("description"))

    later_fixes()

    if failures:
        print(f"{len(failures)} failed:\n  " + "\n  ".join(failures))
        sys.exit(1)
    print("all domain_keys tests pass")


def later_fixes():
    """The fixes after the store, app-installation and markets parts (14 December)."""
    # 4. a release file that is not code (readme.txt, WC-S-0596) is read by line, as text
    readme = "woocommerce-11.2.1:readme.txt L43 sha256:06d4f01e25a73abf008eaff1b0d82bc830914e0b51648150481bcb9c2fdd1162"
    check("4: WC-S-0596's phrase resolves at readme.txt's line", ok({"item": "Our developers", "key": readme}), True)
    check("4: readme.txt is read as text, not code", K.source_kind(K.parse_key(readme), "Our developers"), "release text")
    check("4: MUST FAIL: a phrase the line does not hold", ok({"item": "Our developers vet nothing", "key": readme}), False)
    check("4: MUST FAIL: a release text's line with another file's sha256",
          ok({"item": "Our developers", "key": readme.replace("06d4f01e", "16d4f01e")}), False)
    php = "woocommerce-11.2.1:includes/class-wc-webhook.php L1035"
    check("4: a PHP file of the release is still code", K.source_kind(K.parse_key(php), "x"), "code")
    # 5. a JSON statement's compact text, quoted from the statement (SH-S-7142), against the value written with spaces
    router = ("observed-sh@e4984072995bf730a98292a1903de1a49390229a:structures/shopify/admin-router/items.jsonl /786 "
              "sha256:44e7b2674b6ec6cd6121b41fcc53c173b91d80748d7b6eac0b321e097f50a047")
    check("5: SH-S-7142's compact phrase resolves, whitespace normalised",
          ok({"item": '"section":"Notifications","path":"webhooks/*","title":{"value":"Webhooks"}', "key": router}), True)
    check("5: MUST FAIL: a compact phrase the value does not hold",
          ok({"item": '"section":"Orders","path":"webhooks/*"', "key": router}), False)
    check("5: MUST FAIL: whitespace inside a text value still counts (a plain string is not JSON)",
          K.check_list("Notifi cations", "Notifications")[0], False)
    # a map's member named by its key (Zid's feature flags: the member holds only its value)
    flag = ("other-product-class@0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4:zid/raw/runs/20261028T144855Z-dashboard-routes-en/"
            "answers/hermod.zid.sa/v1/managers/store/feature-flags/"
            "e8462761738b04a05ac4dbb23d72d6a03fea65af48b988875daf38dcd85d2482.json /feature_flags/pv2_subscription_cn_jitter "
            "sha256:fcbcf165908dd18a9e49f7ff27810176db8e9f63b4352213741664245224f8aa")
    check("a flag cited at its member, by its own name", ok({"item": "pv2_subscription_cn_jitter", "key": flag}), True)
    check("MUST FAIL: another flag's name at that member", ok({"item": "pv2_subscription", "key": flag}), False)


if __name__ == "__main__":
    main()
