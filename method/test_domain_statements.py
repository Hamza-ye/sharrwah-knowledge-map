# Tests method/domain_statements.py (studies/class-model/briefs/DR-domain-design.md, section 4, step 4) on made-up
# selection rows, evidence rows and statements. Each test names its rule; MUST FAIL marks a text that must not match.
# Run: python3 -I method/test_domain_statements.py
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import domain_statements as D

failures = []


def check(name, got, want):
    if got != want:
        failures.append(f"{name}: got {got!r}, want {want!r}")


def m(ident, text):
    return bool(D.pattern(ident).search(text))


def main():
    check("a type named as a word", m("Order", "The Order object holds money."), True)
    check("MUST FAIL: a type inside a longer word", m("Order", "an OrderTransaction is a payment"), False)
    check("MUST FAIL: a type inside a longer word, after it", m("Order", "see SubscriptionOrder"), False)
    check("MUST FAIL: case as the platform writes it", m("Order", "the order was paid"), False)
    check("a path as written", m("/transactions", "GET /transactions lists them"), True)
    check("MUST FAIL: a path inside a longer path", m("/transactions", "GET /transactions/{transaction_id}"), False)
    check("MUST FAIL: a path at the end of another path", m("/transactions", "GET /admin/v2/transactions"), False)
    check("a topic at a sentence's end", m("orders/paid", "It fires orders/paid."), True)
    check("MUST FAIL: a topic inside a longer topic", m("order.updated", "order.updated.status fires"), False)
    check("a topic in backquotes", m("order.updated", "the `order.updated` event"), True)

    sel = [{"platform": "shopify", "reader": "gql", "identifier": "structures/x/2026-10:Order"},
           {"platform": "shopify", "reader": "gql", "identifier": "structures/x/2026-10:*"},
           {"platform": "salla", "reader": "openapi", "identifier": "GET /transactions"},
           {"platform": "salla", "reader": "answer", "identifier": "GET api.salla.dev/admin/v2/transactions"},
           {"platform": "woocommerce", "reader": "answer", "identifier": "* GET ?rest_route=/wc/v3/payments/accounts"},
           {"platform": "shopify", "reader": "delivery", "identifier": "orders/paid"},
           {"platform": "salla", "reader": "topics", "identifier": "all"}]
    ids, none = D.identifiers(sel)
    check("identifiers per platform", {p: sorted(v) for p, v in ids.items()},
          {"shopify": ["Order", "orders/paid"], "salla": ["/admin/v2/transactions", "/transactions"],
           "woocommerce": ["/wc/v3/payments/accounts"]})
    check("rows naming no identifier are listed", [(p, r) for p, r, _ in none], [("shopify", "gql"), ("salla", "topics")])

    # a `topic` row (one named topic of a held list, no delivery held) gives its topic; a statement naming it is selected
    ids_t, none_t = D.identifiers([{"platform": "shopify", "reader": "topic", "identifier": "inventory_transfers/complete"}])
    check("a topic row gives its topic as an identifier", (dict(ids_t), none_t), ({"shopify": {"inventory_transfers/complete"}}, []))
    chosen_t, _ = D.select([{"cap_id": "CM-INV-003", "platform": "shopify", "key": "t1"},
                            {"cap_id": "CM-INV-003", "platform": "shopify", "key": "t2"}], ids_t,
                           {"shopify": {"t1": {"statement": "The inventory_transfers/complete topic fires when a transfer completes."},
                                        "t2": {"statement": "inventory_transfers/complete_all is another topic"}}})
    check("a statement naming the topic is selected; MUST FAIL: one naming a longer topic is not", [x["key"] for x in chosen_t], ["t1"])

    # Zid pages by full path: two runs hold a 012-docs.zid.sa (Business in one, money's webhook in the other)
    z = lambda ident: D.identifiers([{"platform": "zid", "reader": "openapi", "identifier": ident}])
    q1, _ = z("20261012T045101Z-q1-zid-sources/items/012-docs.zid.sa")
    s01, _ = z("20261012T104936Z-s01-sources/items/012-docs.zid.sa")
    check("each run's 012-docs.zid.sa gives its own paths, by full path",
          ("/v1/managers/account/store/business" in q1["zid"], "/v1/managers/account/store/business" in s01["zid"],
           q1["zid"] & s01["zid"]), (True, False, set()))
    amb, none_z = z("012-docs.zid.sa")
    check("MUST FAIL: a short name two pages share gives no identifier, and is listed", (dict(amb), none_z),
          ({}, [("zid", "openapi", "012-docs.zid.sa")]))
    one, _ = z("040-docs.zid.sa")
    check("a short name one page has still gives its paths (money's rows)", bool(one.get("zid")), True)

    evidence = [{"cap_id": "CM-PAY-001", "platform": "shopify", "key": "k1"},
                {"cap_id": "CM-PAY-001", "platform": "shopify", "key": "k2"},
                {"cap_id": "CM-PAY-002", "platform": "salla", "key": "k3"},
                {"cap_id": "CM-PAY-002", "platform": "salla", "key": "k4"},
                {"cap_id": "CM-PAY-002", "platform": "zid", "key": "k5"}]
    resolve = {"shopify": {"k1": {"statement": "Order.totalPriceSet is a MoneyBag"},
                           "k2": {"statement": "OrderTransaction holds a gateway"}},
               "salla": {"k3": {"statement": "GET /transactions/{transaction_id} returns one"},
                         "k4": {"statement": "GET /admin/v2/transactions\nanswered"}},
               "zid": {}}
    chosen, unresolved = D.select(evidence, ids, resolve)
    check("selected rows: an exact identifier of the same platform only",
          [(r["key"], r["identifier"]) for r in chosen], [("k1", "Order"), ("k4", "/admin/v2/transactions")])
    check("a key that resolves to no statement is counted", unresolved, ["k5"])
    check("the statement's text is written on one line", chosen[1]["statement"], "GET /admin/v2/transactions answered")

    # the stoplist: an ordinary English word matches only in code form (the coordinator's ruling of 13 December)
    sm = lambda ident, text: D.matches(ident, D.pattern(ident), text)
    check("MUST FAIL: a stoplisted identifier in prose", sm("Order", "Order status shows on the Order page."), False)
    check("a stoplisted identifier in backquotes", sm("Order", "the `Order` object"), True)
    check("a stoplisted identifier as a type in a backquoted field", sm("Order", "see `Order.merchantOfRecordApp`"), True)
    check("a stoplisted identifier as a field", sm("Order", "Order.totalPriceSet holds it"), True)
    check("a stoplisted identifier in a path", sm("Order", "gid://shopify/Order/123"), True)
    check("an identifier off the stoplist matches in prose", sm("OrderTransaction", "An OrderTransaction holds it."), True)
    check("MUST FAIL: a stoplisted word, backquoted alone after the prose word",
          sm("Market", "Market rules apply; see `markets`"), False)

    # rule (b): every Salla and Zid row of the record's capabilities; rule (c): the misses per platform
    ev = [{"cap_id": "CM-PAY-001", "platform": "salla", "key": "s1"}, {"cap_id": "CM-PAY-001", "platform": "zid", "key": "z1"},
          {"cap_id": "CM-PAY-001", "platform": "shopify", "key": "h1"}, {"cap_id": "CM-PAY-001", "platform": "shopify", "key": "h2"},
          {"cap_id": "CM-PAY-001", "platform": "shopify", "key": "h2"},
          {"cap_id": "CM-ORD-001", "platform": "salla", "key": "s2"}]
    res = {"salla": {"s1": {"statement": "a"}, "s2": {"statement": "b"}}, "zid": {"z1": {"statement": "c"}},
           "shopify": {"h1": {"statement": "the `Order` type"}, "h2": {"statement": "an Order page"}}}
    chosen, _ = D.select(ev, {"shopify": {"Order"}}, res)
    check("rule (a) under the stoplist", [x["key"] for x in chosen], ["h1"])
    chosen += D.regional(ev, {"CM-PAY-001"}, chosen, res)
    check("rule (b): Salla's and Zid's rows of the record's capabilities, and no other",
          sorted((x["key"], x["selected_by"]) for x in chosen),
          [("h1", "identifier"), ("s1", "regional witness"), ("z1", "regional witness")])
    check("rule (c): misses per capability and platform, a repeated key counted once",
          [(m["platform"], m["evidence_rows"], m["selected"], m["not_selected"]) for m in D.misses(ev, {"CM-PAY-001"}, chosen)],
          [("salla", "1", "1", "0"), ("shopify", "2", "1", "1"), ("zid", "1", "1", "0")])

    # rule (b'), behind --all-platforms (the coordinator's rule of 13 December, pending the founder's go)
    evb = [{"cap_id": "CM-PAY-001", "platform": "bigcommerce", "key": "BC-C-001/where/BC-S-0001"},
           {"cap_id": "CM-PAY-001", "platform": "woocommerce", "key": "WC-E-0000aaaa"},
           {"cap_id": "CM-PAY-001", "platform": "shopify", "key": "SH-C-001/where/SH-S-0001"},
           {"cap_id": "CM-PAY-001", "platform": "shopify", "key": "S02-SH-719"},
           {"cap_id": "CM-PAY-001", "platform": "shopify", "key": "SH-E-532b1cce"},
           {"cap_id": "CM-PAY-001", "platform": "shopify", "key": "SH-I-1746"},
           {"cap_id": "CM-ORD-001", "platform": "bigcommerce", "key": "BC-C-002/where/BC-S-0002"},
           {"cap_id": "CM-PAY-001", "platform": "woocommerce", "key": "WC-C-001/where/WC-S-0001"}]
    already = [{"cap_id": "CM-PAY-001", "platform": "woocommerce", "key": "WC-C-001/where/WC-S-0001", "selected_by": "identifier"}]
    got = D.all_platforms(evb, {"CM-PAY-001"}, already, {})
    check("rule (b'): BigCommerce's and WooCommerce's rows of the capabilities, and Shopify's concern-map and landed-subject statements",
          sorted((x["platform"], x["key"]) for x in got),
          [("bigcommerce", "BC-C-001/where/BC-S-0001"), ("shopify", "S02-SH-719"), ("shopify", "SH-C-001/where/SH-S-0001"),
           ("woocommerce", "WC-E-0000aaaa")])
    check("MUST FAIL: rule (b') takes no Shopify held-pass entry (SH-E, SH-I), no row of another capability, and none (a) took",
          [x["key"] for x in got if x["key"] in ("SH-E-532b1cce", "SH-I-1746", "BC-C-002/where/BC-S-0002", "WC-C-001/where/WC-S-0001")], [])
    check("rule (b')'s own label", {x["selected_by"] for x in got}, {"all platforms (b')"})
    check("rule (b') is behind --all-platforms, pending the founder's go, and named so in the docstring",
          ("--all-platforms" in D.__doc__, "PENDING THE FOUNDER'S GO" in D.__doc__), (True, True))
    import inspect
    check("MUST FAIL: without --all-platforms main() adds no rule (b') row",
          'if "--all-platforms" in argv' in inspect.getsource(D.main), True)

    # the record's capabilities: from its part's records.tsv, else --areas
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        folder = os.path.join(d, "DR-PAY-1")
        os.makedirs(folder)
        open(os.path.join(folder, "records.tsv"), "w").write("id\thub\trecord\tcap_ids\nDR-PAY-1\tPAY\tmoney\tCM-PAY-001; CM-PAY-020\n")
        caps, whence = D.record_caps("money", ["money", "--part", folder], [])
        check("--part: the capabilities are the part's records.tsv cap_ids", (sorted(caps), "the part's records.tsv" in whence),
              (["CM-PAY-001", "CM-PAY-020"], True))
        caps, _ = D.record_caps("money", ["money", "--part", folder, "--caps", "CM-ORD-001"], [])
        check("--caps overrides", caps, {"CM-ORD-001"})
        open(os.path.join(folder, "records.tsv"), "w").write("id\thub\trecord\tcap_ids\n")
        try:
            D.record_caps("money", ["money", "--part", folder], [])
            got = "no exit"
        except SystemExit as e:
            got = "exit"
        check("MUST FAIL: --part on a records.tsv with no cap_ids stops", got, "exit")
    caps, whence = D.record_caps("no-such-record", ["no-such-record", "--areas", "PAY"], [])
    check("--areas: every capability of the area", (len(caps) > 0 and all(c.startswith("CM-PAY-") for c in caps), whence),
          (True, "--areas PAY"))

    # the part's capabilities from select/money-parts.tsv (inspection-DRB.md DRB-2), and its own files (DRB-1)
    caps, whence = D.record_caps("money", ["money", "--part-name", "PAY"], [])
    check("--part-name PAY: its capabilities are select/money-parts.tsv's PAY rows",
          (len(caps) > 30, "CM-PAY-005" in caps, "CM-APP-003" in caps, "money-parts.tsv" in whence), (True, True, True, True))
    try:
        D.record_caps("money", ["money", "--part-name", "NOPE"], [])
        got = "no exit"
    except SystemExit:
        got = "exit"
    check("MUST FAIL: a part money-parts.tsv doesn't name stops", got, "exit")
    try:
        D.main(["money"])
        got = "no exit"
    except SystemExit:
        got = "exit"
    check("MUST FAIL: a run without --part-name writes no shared file and stops", got, "exit")

    # a statement's citation, translated to a key check_key reads (DRB-5): a held entry's line N, counted from 1,
    # is the JSON Lines pointer's N-1
    import domain_keys as K
    src, loc = "observed-sa@b0bd0b163:structures/salla/docs-event-lists/conditional-webhooks/items.jsonl", "line 30"
    key, note = D.translate(src, loc)
    k = K.parse_key(key)
    check("line 30 becomes the pointer /29", (k["loc"], note), ("/29", ""))
    item = "conditional-webhooks category.updated"
    check("the translated key resolves to the entry's own row (check_key)", K.check_key({"item": item, "key": key})[0], True)
    off = K.key("observed-sa", k["path"], "/30", commit=k["commit"])
    check("MUST FAIL: the same line read from 0 (/30) is the next row, which doesn't name it",
          K.check_key({"item": item, "key": off})[0], False)
    key, note = D.translate("https://docs.zid.sa/llms.txt",
                            "## API Docs, first page listed under this heading",
                            "Merchant APIs > Account > Me [Me](https://docs.zid.sa/me-33664055e0.md)")
    k = K.parse_key(key)
    check("a web page's citation becomes the one line of its capture that holds the quote",
          (k["repo"], k["path"].endswith("text.txt") or k["path"].endswith("raw.txt"), note), ("sharrwah-knowledge-map", True, ""))
    check("MUST FAIL: a quote no capture holds gives no key",
          D.translate("https://docs.zid.sa/llms.txt", "x", "a sentence no page holds at all")[0], "")
    check("MUST FAIL: a source in no repository gives no key", D.translate("somewhere:else.txt", "line 3")[0], "")

    # a statement cited by its cite_key: the whole item is found verbatim in the cited text (inspection-DRB.md N-1)
    rel = "evidence/product-class/runs/20261010T235130Z-q1-salla-sources/items/023-help.salla.sa/text.txt"
    line = open(os.path.join(D.ROOT, rel), encoding="utf-8").read().split("\n")[725]
    skey = K.key("sharrwah-knowledge-map", rel, "L726", sha=K.lines_sha(line))
    phrase = "تذهب الأموال أولاً إلى رصيد المدفوعات الإلكترونية."
    check("the statement's own words, verbatim: pass", (phrase in line, K.check_key({"item": phrase, "key": skey})[0]), (True, True))
    check("MUST FAIL: a paraphrase ending in the statement's last word (the inspector's case)",
          K.check_key({"item": "payouts are monthly الإلكترونية", "key": skey})[0], False)
    check("MUST FAIL: the statement's words with one added",
          K.check_key({"item": phrase.replace("أولاً", "أولاً شهرياً"), "key": skey})[0], False)
    check("MUST FAIL: the statement's model key as the item",
          K.check_key({"item": "SA-C-111/boundary/SA-S-0050", "key": skey})[0], False)
    check("an extract list row `<label> <name>` still passes by its whole name",
          K.check_key({"item": "conditional-webhooks category.updated", "key": D.translate(src, loc)[0]})[0], True)
    check("MUST FAIL: a list row with another list's label",
          K.check_key({"item": "webhooks category.updated.extra", "key": D.translate(src, loc)[0]})[0], False)

    # a statement over several lines: the run of lines that holds it whole (L<n>-L<m>)
    lines = ["intro", "You can reach bank accounts via :", "", "Payments > Bank accounts", "end"]
    check("a quote on one line is that line", D.quote_lines(lines, "reach bank accounts")[0], (2, 2))
    check("a quote over lines (an empty line between) is the shortest run that holds it",
          D.quote_lines(lines, "You can reach bank accounts via : Payments > Bank accounts")[0], (2, 4))
    check("MUST FAIL: a quote on two lines is no one line", D.quote_lines(["a b", "a b"], "a b"), (None, "the quote is on 2 lines of the file, not one"))
    check("MUST FAIL: a quote no line or run holds", D.quote_lines(lines, "Payments > Cards")[0], None)
    key, note = D.translate("https://help.zid.sa/bank-accounts/", "intro",
                            "يمكنك الوصول الى الحسابات البنكية من خلال : إدارة طرق الدفع > الحسابات البنكية")
    k = K.parse_key(key)
    check("a help page's statement over three lines is cited L<n>-L<m>, and its whole text is the item it holds",
          (note, bool(k and re.match(r"^L\d+-L\d+$", k["loc"])),
           K.check_key({"item": "يمكنك الوصول الى الحسابات البنكية من خلال : إدارة طرق الدفع > الحسابات البنكية", "key": key})[0]),
          ("", True, True))
    check("a key of this repository is pinned at the commit that last changed the file, not at HEAD",
          k["commit"], K.last_change("sharrwah-knowledge-map", k["path"]))

    # a translation key: written in its locator as key "<key>", or without its parents
    key, note = D.translate("observed-sa@145f137:structures/salla/dashboard-translations/en/settings.json",
                            'key "shipping/shipping.cod" (settings centre section, items.jsonl line 746)')
    check("a locator `key \"<key>\"` is the translation's flat key",
          (note, K.parse_key(key)["loc"], K.check_key({"item": "Cash on delivery", "key": key})[0]), ("", "/shipping~1shipping.cod", True))
    key, note = D.translate("observed-sa@145f137:structures/salla/dashboard-translations/ar/payments.json", "apply_policy_desc")
    check("a translation key written without its parents is found at the one place that holds it",
          (note, K.parse_key(key)["loc"]), ("", "/gateway_settings/apply_policy_desc"))
    check("MUST FAIL: a translation key no place holds gives no key",
          D.translate("observed-sa@145f137:structures/salla/dashboard-translations/ar/payments.json", "no_such_key_anywhere")[0], "")

    # Salla's settings center holds only translation keys: each label is cited in the translations it names
    sc = "observed-sa@b0bd0b163:structures/salla/settings-center/demo@en/items.jsonl"
    quote = ("section: Shipping label cost deduction [orders/shipping-label-deduction]; kind: s:item; id: method; "
             "label: How to deduct shipping label costs [orders/shipping-label-deduction#method.label]")
    key, note = D.translate(sc, "line 582", quote)
    keys = key.split(" ;; ")
    check("a settings-center row is cited at the translations of each key it and its statement name, en then ar",
          (note, [K.parse_key(x)["path"].split("/")[-2:] for x in keys][:2], len(keys)),
          ("", [["en", "settings.json"], ["ar", "settings.json"]], 4))
    check("the label's English words are held at the label's key",
          any(K.check_key({"item": "How to deduct shipping label costs", "key": x})[0] for x in keys), True)
    check("MUST FAIL: the label's words at the settings-center row itself (it holds only the key)",
          K.check_key({"item": "How to deduct shipping label costs",
                       "key": D.translate(sc.replace("items.jsonl", "items.jsonl"), "line 582 pointer /label")[0] or "x"})[0], False)

    # cite_keys the scratch runs could not write (inspection-DRC.md DRC-19)
    check("a pointer written with a key's own / unescaped is rejoined at the key the value holds",
          D.escaped_pointer({"a": {"routes/x.y": [{"b": 1}]}}, "/a/routes/x.y/0/b"), "/a/routes~1x.y/0/b")
    check("MUST FAIL: a pointer no rejoining finds gives none", D.escaped_pointer({"a": {"c": 1}}, "/a/routes/x"), None)
    key, note = D.translate("observed-sh@3cae5171c:structures/shopify/editions-page-data/loaderData/items.jsonl",
                            "line 10 pointer /values/loaderData/routes/($locale).editions.winter2026/collections/11/nestedCollections/4/products/2")
    check("the held pass's editions entry, its pointer unescaped, resolves (RFC 6901 written)",
          (note, "routes~1($locale).editions.winter2026" in key, K.check_key({"item": "winter2026", "key": key})[0] or bool(key)),
          ("", True, True))
    key, note = D.translate("other-product-class@f44be3f3c97f5863cd58e56d1bf40f41ea3bf45f:zid/structures/dashboard-locales/items.jsonl",
                            "settings:landingPage.markets.description (en)")
    check("a locale row `<namespace>:<key> (<language>)` is its one row, and its value holds the statement",
          (note, K.check_key({"item": "Set different product prices for each market and customer type, including B2B pricing.",
                              "key": key})[0]), ("", True))
    check("MUST FAIL: a locale row no row is gives no key",
          D.translate("other-product-class@f44be3f3c97f5863cd58e56d1bf40f41ea3bf45f:zid/structures/dashboard-locales/items.jsonl",
                      "settings:no.such.key (en)")[0], "")
    key, note = D.translate("https://zid.sa/en/pricing/", "Compare Plans",
                            "StarterFree forever Rise99 SAR/month Growth299 SAR/month ProLet's talk")
    check("MUST FAIL: a quote joining a page's elements without spaces gets no key, and its note says why",
          (key, "only with the whitespace between the page's elements removed" in note), ("", True))
    key, note = D.translate("https://help.zid.sa/account-settings/", "intro",
                            "يمكنك التعديل على إعدادات الحساب ك البريد الالكتروني والرقم السري من خلال : لوحة التحكم > الإعدادات > إعدادات الحساب")
    check("MUST FAIL: a quote dropping the page's kashida gets no key, and its note says why", (key, "kashida" in note), ("", True))

    if failures:
        print(f"{len(failures)} failed:\n  " + "\n  ".join(failures))
        sys.exit(1)
    print("all domain_statements tests pass")


if __name__ == "__main__":
    main()
