# Tests method/domain_extract.py (studies/class-model/briefs/DR-domain-design.md, section 4, steps 1 and 2): its readers
# on small made-up fixtures (an OpenAPI document, an answer, a PHP controller), its counts against the sources' own
# (the design names Shopify's meta.json types, docs-operations' 285 and definitions' 409), and that every key it writes
# for the held sources resolves by structure (domain_keys.check_key). Each test names what it checks.
# Run: python3 -I method/test_domain_extract.py
import collections, os, re, sys, tempfile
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


PAGE_FIXTURE = """> This page is for Developer.

# Things API

GET https://api.example.com/things/{id}

Returns one thing.

## Response

### 200

- `id` (string, optional) — The thing's id.
- `status` (enum, optional) — Its state.
  - Allowed values: `new`, `done`
- `owner` (Owner, optional)
  - `name` (string) — The owner's name.

```json
{"id": "x",
- `hidden` (string) — inside a fenced block
}
```

## <span style="color:red"> States</span>

| Status | Meaning |
| --- | --- |
| `new` | Just made |
| done | Finished |
"""


def seven_records():
    """The readers the selections for the seven records need (`topic`, `page`, `list`, create_roles, the Store API's
    cart routes), and the complete lists they propose."""
    import csv, glob as G
    import check_domain as C
    ok_key = lambda r: K.check_key(dict(zip(E.COLS, r)))

    # a page, on a made-up Markdown page: its headings, fields, tables and operations, nothing from a fenced block
    items = K.page_items(PAGE_FIXTURE.split("\n"))
    by = {" > ".join(x["trail"]): x for x in items}
    check("a page's heading, its paragraph its description and lines",
          (by["Things API"]["a"], by["Things API"]["b"], by["Things API"]["description"]), (3, 3, ""))
    check("a page's operation line", "Things API > GET https://api.example.com/things/{id}" in by, True)
    check("a field under its headings", (by["Things API > Response > 200 > id"]["type"],
                                         by["Things API > Response > 200 > id"]["description"]), ("string, optional", "The thing's id."))
    check("a field's allowed values", by.get("Things API > Response > 200 > status = done", {}).get("type"), "enum value")
    check("a field indented under another is under it", "Things API > Response > 200 > owner > name" in by, True)
    check("a heading's HTML dropped, a table's rows under it, backquotes dropped from a cell",
          (by.get("Things API > States > new", {}).get("description"), by.get("Things API > States > done", {}).get("type")),
          ("Just made", "table row (Status | Meaning)"))
    check("MUST FAIL: nothing from a fenced block is an item", [k for k in by if "hidden" in k], [])
    check("MUST FAIL: a blockquote is no item", [k for k in by if "Developer" in k], [])

    # a held page: BigCommerce's Get Store Information, every key resolves by the page's structure
    rows = E.page_rows("bigcommerce", "rest/admin/management/store-information/v2/get-store-information.md")
    check("a held BigCommerce page gives its items", len(rows) > 60, True)
    check("every item of the held page resolves by structure", [r[3] for r in rows if not ok_key(r)[0]], [])
    plan = next(r for r in rows if r[3].endswith("> Response > 200 > plan_name"))
    tz = next(r for r in rows if r[3].endswith("> Types > Timezone > name"))
    check("MUST FAIL: a field cited under another heading (the store's name under Timezone)",
          ok_key([*plan[:3], plan[3].replace("Response > 200 > plan_name", "Types > Timezone > plan_name"), *plan[4:]])[0], False)
    check("MUST FAIL: a field cited at another field's line", ok_key([*plan[:6], tz[6]])[0], False)
    check("MUST FAIL: a description that is not the field's own", ok_key([*plan[:5], tz[5], plan[6]])[0], False)
    check("MUST FAIL: an item labelled with another page's folder",
          ok_key([*plan[:3], "043-docs.bigcommerce.com" + plan[3][plan[3].index(" "):], *plan[4:]])[0], False)
    zrows = E.page_rows("zid", "https://docs.zid.sa/webhook-health-tracking-2197281m0.md")
    check("a Zid page with no OpenAPI block gives its tables' rows, keyed by line",
          any(r[3].endswith("Health States > broken") and r[6].split(" ")[1] == "L12" for r in zrows), True)
    check("MUST FAIL: a page no run holds gives nothing", E.page_rows("bigcommerce", "rest/no/such/page.md"), [])

    # the selections' rows, by reader
    sel = collections.defaultdict(lambda: collections.defaultdict(list))
    for fp in sorted(G.glob(os.path.join(E.DOMAIN, "select", "*.tsv"))):
        if fp.endswith(("-parts.tsv", "-statements.tsv", "-misses.tsv")) or fp.endswith("complete-lists.tsv"):
            continue
        for r in E.read_select_rows(fp):
            sel[r["platform"]][r["reader"]].append(r)

    # topics: every topic a selection names is an entry of one of its platform's event lists, keyed into that list
    for p in E.PLATFORMS:
        want = {r["identifier"] for r in sel[p].get("topic", [])}
        if want:
            got = E.topic_rows(p, want)
            check(f"{p}: every topic the selections name is an entry of its event lists",
                  sorted(want - {r[3].split(" ", 1)[1].split(" = ", 1)[0] for r in got}), [])
            check(f"{p}: every topic row's key resolves", [r[3] for r in got if not ok_key(r)[0]], [])
    t = E.topic_rows("shopify", {"inventory_transfers/complete"})
    check("inventory_transfers/complete is cli-webhook-topics' entry", [(r[1], r[2]) for r in t],
          [("event list", "shopify/cli-webhook-topics/app-webhook-trigger@2026-10")])
    check("MUST FAIL: a topic no list names gives nothing", E.topic_rows("shopify", {"inventory_transfers/no_such"}), [])

    # lists: every list a selection names is read by its own structure, and its keys resolve
    for p in E.PLATFORMS:
        for r in sel[p].get("list", []):
            got = E.list_rows(p, r["identifier"]) or []
            check(f"{p} list {r['identifier']}: read", len(got) > 0, True)
            sample = got[:3] + got[3::max(1, len(got) // 40)]
            check(f"{p} list {r['identifier']}: its keys resolve by structure",
                  [(x[3], ok_key(x)[1]) for x in sample if not ok_key(x)[0]][:2], [])
    check("MUST FAIL: a list no reader reads", E.list_rows("shopify", "no-such-list/x") or [], [])
    sh = E.list_rows("shopify", "shop-request-details/capture-grow")
    plan_row = next(x for x in sh if x[3].endswith("$.data.shop.plan.name"))
    check("an answer's view row is read by the path its at spells", (plan_row[4], plan_row[5]), ("string", '"professional"'))
    check("MUST FAIL: the plan's name read as another set's path",
          ok_key([*plan_row[:3], plan_row[3].replace("plan.name", "resourceLimits.name"), *plan_row[4:]])[0], False)
    check("MUST FAIL: the plan's name named under another folder's file",
          ok_key([*plan_row[:3], plan_row[3].replace("capture-grow/", "capture-plus/"), *plan_row[4:]])[0], False)
    tax = E.list_rows("shopify", "product-taxonomy/v2026-10")
    check("the taxonomy: its 26 verticals, and each release file's shape",
          (sum(1 for x in tax if x[4] == "vertical"), any(x[3] == "v2026-10/categories/ap.jsonl $.verticals[].categories[].full_name" for x in tax)),
          (26, True))
    pf = E.list_rows("shopify", "plan-feature-set/admin.shopify.com@2026-09-21_2026-10-27")
    check("plan-feature-set: each section and feature once, as first seen (15 sections, 340 features)",
          (sum(1 for x in pf if x[4] == "plan feature section"), sum(1 for x in pf if x[4].startswith("plan feature ("))), (15, 340))

    # WooCommerce: create_roles' roles and capabilities; the Store API's cart routes and their schema classes
    E._done_fn.clear()
    roles = E.literal_function("create_roles", None)
    names = {r[3] for r in roles}
    check("create_roles: its two roles, the shop manager's capabilities, the roles it adds the core capabilities to",
          ({"WC_Install::create_roles customer", "WC_Install::create_roles shop_manager", "WC_Install::create_roles customer.read",
            "WC_Install::create_roles shop_manager.edit_posts", "WC_Install::create_roles administrator"} <= names), True)
    check("create_roles: every key resolves", [r[3] for r in roles if not ok_key(r)[0]], [])
    cap = next(r for r in roles if r[3] == "WC_Install::create_roles shop_manager.edit_posts")
    check("MUST FAIL: a capability create_roles does not grant, at a capability's line",
          ok_key([*cap[:3], "WC_Install::create_roles shop_manager.manage_woocommerce_payments", *cap[4:]])[0], False)
    st = E.store_cart_rows()
    sn = {r[3] for r in st}
    check("the Store API's cart routes and the schema classes they name",
          ({"CartAddItem::get_path_regex /cart/add-item", "CartAddItem::get_args id", "CartAddItem::get_args variation[].attribute",
            "CartSchema::get_properties totals", "CartItemSchema::get_properties quantity", "CartCouponSchema::get_properties code"}
           <= sn), True)
    check("the Store API rows' keys resolve", [r[3] for r in st if not ok_key(r)[0]][:3], [])
    route = next(r for r in st if r[3] == "CartAddItem::get_path_regex /cart/add-item")
    check("MUST FAIL: a route's path cited in another route's file",
          ok_key([*route[:6], next(r for r in st if r[3].startswith("CartRemoveItem::get_path_regex "))[6]])[0], False)

    # every selection row is read: no reader misses an identifier
    unread = []
    light = {"topic", "page", "list", "function", "store-api"}
    for p in E.PLATFORMS:
        E.extract(p, {p: {rd: rs for rd, rs in sel[p].items() if rd in light}}, unread)
    check("every topic, page, list, function and store-api row of the selections is read", unread, [])
    unread = []
    E.extract("shopify", {"shopify": {"list": [{"identifier": "nope/x"}], "bogus": [{"identifier": "y"}]}}, unread)
    check("MUST FAIL: an identifier no reader reads, and a reader the extractor does not know, are reported",
          unread, [("shopify", "list", "nope/x"), ("shopify", "bogus", "y")])

    # complete lists: each proposed list holds text at its commit and matches only its own files
    lists = C.complete_lists()
    names_ = {(L["platform"], L["list"]) for L in lists}
    for want in [("shopify", "storefront schema types"), ("shopify", "customer-account schema types"), ("shopify", "functions schemas"),
                 ("shopify", "cli-webhook-topics"), ("shopify", "admin-assignable-permissions"), ("shopify", "plan-feature-set"),
                 ("shopify", "inventory-adjustment-reasons"), ("salla", "portal-app-scopes"), ("salla", "dashboard-features"),
                 ("salla", "settings-center"), ("salla", "merchant-plans"), ("zid", "store-plan-policies"),
                 ("zid", "dashboard-route-manifest"), ("woocommerce", "literal SQL tables"), ("woocommerce", "core capabilities"),
                 ("woocommerce", "product types"), ("bigcommerce", "plan-comparison"), ("bigcommerce", "settings-list")]:
        check(f"complete-lists.tsv names {want}", want in names_, True)
    check("merchant-plans is complete for one persona only, a reading",
          next((L["bound"], "one persona only" in L["ruling"]) for L in lists if L["list"] == "merchant-plans"),
          ("one persona", True))
    import fnmatch, subprocess
    files_of = {}
    for L in lists:
        repo = L["repository"]
        if repo == "woocommerce-11.2.1":
            fs = [os.path.relpath(f, K.REPOS[repo]) for f in G.glob(os.path.join(K.REPOS[repo], L["path"]))]
        else:
            listed = subprocess.run(["git", "-C", K.REPOS[repo], "ls-tree", "-r", "--name-only", L["commit"]],
                                    capture_output=True, text=True).stdout.split("\n")
            fs = [f for f in listed if fnmatch.fnmatch(f, L["path"])]
        exact = {(x["platform"], x["repository"], x["path"]) for x in lists if not any(ch in x["path"] for ch in C.GLOB)}
        fs = [f for f in fs if C.own_file(L, repo, L["commit"] or None, f, exact)]   # as check_absent takes them
        files_of[(L["platform"], L["list"])] = {(repo, f, L.get("locator", "")) for f in fs}
        check(f"the complete list {L['list']} holds files at its commit", len(fs) > 0, True)
        texts = C.list_texts(repo, L["commit"] or None, L["path"], L.get("locator", ""))
        check(f"the complete list {L['list']} holds text", bool(texts) and all(texts), True)
    for a in lists:
        for b in lists:
            ka, kb = (a["platform"], a["list"]), (b["platform"], b["list"])
            if ka < kb and a["platform"] == b["platform"]:
                check(f"{ka} and {kb} share no file (or are narrowed to distinct lines)", files_of[ka] & files_of[kb], set())
    sf = "structures/shopify/storefront-graphql-schema/2026-10/items.jsonl"
    sf_rows = K.view_index("observed-sh", K.head("observed-sh"), sf)
    admin = {r.get("name") for r in K.view_index("observed-sh", K.head("observed-sh"), "structures/shopify/admin-graphql-schema/2026-10/items.jsonl").values()}
    only_sf = sorted(r["name"] for r in sf_rows.values() if r.get("name") not in admin)[0]
    at, r0 = next(iter(sf_rows.items()))
    sf_key = K.key("observed-sh", sf, at, sha=K.json_sha(r0))
    adm_at, adm0 = next(iter(K.view_index("observed-sh", K.head("observed-sh"), "structures/shopify/admin-graphql-schema/2026-10/items.jsonl").items()))
    adm_key = K.key("observed-sh", "structures/shopify/admin-graphql-schema/2026-10/items.jsonl", adm_at, sha=K.json_sha(adm0))
    check(f"absence of {only_sf} from the admin schema, judged by the admin schema", C.check_absent("shopify", only_sf, adm_key), [])
    check(f"MUST FAIL: absence of {only_sf} from the storefront schema, which names it",
          C.check_absent("shopify", only_sf, sf_key), [f"the complete list storefront schema types names {only_sf!r}: it is not absent"])
    rel = "includes/class-wc-install.php"
    ls = K.text_lines(open(os.path.join(K.REPOS["woocommerce-11.2.1"], rel), "rb").read())
    wk = lambda a, b: K.key("woocommerce-11.2.1", rel, f"L{a}-L{b}", sha=K.lines_sha("\n".join(ls[a - 1:b])))
    check("absence of a table from WC_Install::get_schema", C.check_absent("woocommerce", "woocommerce_no_such_table", wk(1821, 2195)), [])
    check("MUST FAIL: absence of a table get_schema creates",
          C.check_absent("woocommerce", "woocommerce_order_items", wk(1821, 2195)),
          ["the complete list literal SQL tables names 'woocommerce_order_items': it is not absent"])
    check("the capabilities' lines judge a capability, not the tables (each list matches only its own lines)",
          C.check_absent("woocommerce", "woocommerce_order_items", wk(2414, 2452)), [])
    check("MUST FAIL: lines of the file no list names cite no list",
          C.check_absent("woocommerce", "x", wk(1, 10)), [f"its key ({rel}) cites no list of select/complete-lists.tsv for woocommerce"])
    zp = "zid/structures/store-plan-policies/items.jsonl"
    z0 = K.jsonl_rows("other-product-class", K.head("other-product-class"), zp)[0]
    zk = K.key("other-product-class", zp, "/0", sha=K.json_sha(z0))
    check("MUST FAIL: absence from Zid's plan policies of a policy it names",
          C.check_absent("zid", z0["key"], zk), [f"the complete list store-plan-policies names {z0['key']!r}: it is not absent"])
    check("absence from Zid's plan policies", C.check_absent("zid", "no_such_policy_xyz", zk), [])

    # the lists' bounds (inspection-DRC.md DRC-18)
    check("every list states its bound from the closed set",
          [L["list"] for L in lists if not (L["bound"] in ("platform", "per file", "one store", "one persona")
                                           or L["bound"].startswith("surface: "))], [])
    check("every 13 December addition says what it does not list and stays not ruled",
          [L["list"] for L in lists if "proposal of 13 December" in L["ruling"] and
           (not L["what it does not list"] or "not ruled" not in L["ruling"])], [])
    check("WooCommerce's REST controllers are bounded to the REST API, not the Store API",
          ("src/StoreApi" in next(L["what it does not list"] for L in lists if L["list"] == "REST controllers"),
           next(L["bound"] for L in lists if L["list"] == "REST controllers").startswith("surface: ")), (True, True))
    check("Salla's dashboard-features and merchant-plans are bounded to one store and one persona",
          [next(L["bound"] for L in lists if L["list"] == n) for n in ("dashboard-features", "merchant-plans")],
          ["one store", "one persona"])
    import domain_extract as E2
    pages = {rel: open(os.path.join(K.ROOT, rel), encoding="utf-8").read() for rel, *_ in E2.zid_pages()}
    p67 = next(r for r in pages if "/20261012T045101Z-q1-zid-sources/items/067-docs.zid.sa/" in r)
    other = sorted({w for r, t in pages.items() if r != p67 for w in re.findall(r"/v1/managers/[a-z/_-]+", t)}
                   - set(re.findall(r"/v1/managers/[a-z/_-]+", pages[p67])))[0]
    d67 = K.show("sharrwah-knowledge-map", K.head("sharrwah-knowledge-map"), p67)
    k67 = K.key("sharrwah-knowledge-map", p67, "L1", sha=K.lines_sha(K.text_lines(d67)[0]))
    check(f"Zid's OpenAPI set is per file: {other}, which another page documents, is absent from page 067's own document",
          C.check_absent("zid", other, k67), [])
    check("MUST FAIL: a word page 067 itself holds is not absent from it",
          C.check_absent("zid", "refund", k67), ["the complete list OpenAPI set names 'refund': it is not absent"])
    fp_ = "structures/salla/dashboard-features/demo@en/items.jsonl"
    f0 = K.jsonl_rows("observed-sa", K.head("observed-sa"), fp_)[0]
    fk = K.key("observed-sa", fp_, "/0", sha=K.json_sha(f0))
    check("absence from one store's dashboard-features passes without --complete",
          C.check_absent("salla", "no_such_feature_xyz", fk, complete=False), [])
    check("MUST FAIL: with --complete, an absent cell resting on a list bounded to one store is refused",
          any("bounded to one store" in x for x in C.check_absent("salla", "no_such_feature_xyz", fk, complete=True)), True)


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

    seven_records()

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
            rws = [dict(r, item=K.unesc(r["item"]), description=K.unesc(r["description"])) for r in rws]
            bad = [(r["item"], K.check_key(r)[1]) for r in rws[::max(1, len(rws) // 400)] if not K.check_key(r)[0]]
            check(f"{sub}{p}.tsv: a sample of its keys resolve by structure", bad[:3], [])
            check(f"{sub}{p}.tsv: its columns", list(rws[0].keys()) if rws else E.COLS, E.COLS)

    if failures:
        print(f"{len(failures)} failed:\n  " + "\n  ".join(failures))
        sys.exit(1)
    print("all domain_extract tests pass")


if __name__ == "__main__":
    main()
