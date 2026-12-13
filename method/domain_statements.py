"""Step 4 of the domain's records: the model's own statements that name a record's identifiers exactly.

Usage: python3 -I method/domain_statements.py RECORD [--part PART_FOLDER] [--caps CM-..;..] [--areas PAY;ORD]
  Reads studies/class-model/domain/select/RECORD.tsv (the record's selection; method/domain_extract.py reads the same
  file) and studies/class-model/merged/evidence.tsv, resolves each evidence row's key to its statement through
  method/class_slice.py (the concern map's statements and placed entries, the landed subjects' statements, the held
  pass's entries), and writes studies/class-model/domain/select/RECORD-statements.tsv: every evidence row whose statement
  text names one of the record's identifiers of the same platform exactly (case as the platform writes it, bounded so
  that an identifier inside a longer word or path is no match), with cap_id, platform, key, the identifier matched and
  the statement's text (rule a). An identifier that is also an ordinary English word (STOPLIST: Order, Market, …)
  matches only in code form: in backquotes, or as a field, path or topic. Then, for Salla and Zid only, every evidence
  row of the record's capabilities (rule b: the regional witnesses, whose identifiers rarely appear in statements).
  `selected_by` says which rule. Also writes RECORD-misses.tsv: for each of the record's capabilities and each
  platform, its evidence rows, how many were selected and how many not (rule c; design, section 9: "with the misses
  counted"), and prints the counts. The rules (a) to (c) are the coordinator's of 13 December.
The record's capabilities (record_caps): --caps; else the cap_ids of records.tsv in --part's folder (an agent runs it on
its own record once it has written records.tsv) or in parts/RECORD/; else of the merged records.tsv; else --areas
(every capability of those areas); else, as it says, the capabilities rule (a)'s rows belong to.
The design is studies/class-model/briefs/DR-domain-design.md, section 4, step 4.

The identifiers come from the selection's rows, each reader its own (IDENTIFIER): a GraphQL type's name; an OpenAPI
operation's path; an answered endpoint's path (a WordPress answer's rest_route); a Zid page's operation path, read from
its OpenAPI document; a delivery's topic; a WooCommerce controller's class or a table's name. A selection row that names
no identifier of the platform (a list, a capture's structure, `all`) gives none, and is listed.
"""
import collections, csv, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import class_slice as S

ROOT = S.ROOT
SELECT = os.path.join(ROOT, "studies/class-model/domain/select")
EVIDENCE = os.path.join(S.MODEL, "merged/evidence.tsv")
CAPS = os.path.join(S.MODEL, "merged/capabilities.tsv")
csv.field_size_limit(10**9)


def identifiers(sel_rows):
    """({platform: {identifier}}, [(platform, reader, identifier) that give none])."""
    ids, none = collections.defaultdict(set), []
    zid = None
    for r in sel_rows:
        p, reader, ident = r["platform"], r["reader"], r["identifier"]
        got = None
        if reader == "gql":
            t = ident.rsplit(":", 1)[-1]
            got = t if t != "*" else None
        elif reader == "openapi" and p == "salla":
            got = ident.split(" ", 1)[1]
        elif reader == "openapi" and p == "zid":
            if zid is None:
                import domain_extract as E
                zid = {rel.split("/items/")[1].split("/")[0]: rel for rel, *_ in E.zid_pages()}
                zid_doc = {rel: doc for rel, a, b, doc in E.zid_pages()}
            rel = zid.get(ident) or next((v for k, v in zid.items() if ident.endswith(k) and ident.split("/items/")[0] in v), None)
            if rel:
                for path in zid_doc[rel].get("paths") or {}:
                    ids[p].add(path.rstrip("/") or path)
                continue
        elif reader == "answer":
            ep = ident.split(" ", 2)[-1] if ident.startswith("* ") else ident.split(" ", 1)[1]
            m = re.search(r"\?rest_route=(.+)$", ep)
            got = m.group(1) if m else "/" + ep.split("/", 1)[1] if "/" in ep else None
        elif reader in ("delivery", "schema", "table"):
            got = ident
        if got:
            ids[p].add(got.rstrip("/") if got.startswith("/") and len(got) > 1 else got)
        else:
            none.append((p, reader, ident))
    return ids, none


def pattern(ident):
    """An identifier, bounded: no letter, digit or underscore beside it; for a path or a topic, nor `/`, `{`, `.` or
    `-` that would continue it (`/transactions` is not inside `/transactions/{id}` or `/admin/v2/transactions`)."""
    word = r"A-Za-z0-9_"
    if re.search(r"[/.]", ident):
        before, after = word + r"/\-", word + r"/{\-"
        after_dot = r"(?!\.[A-Za-z0-9_])"
    else:
        before, after, after_dot = word, word, ""
    return re.compile(rf"(?<![{before}]){re.escape(ident)}(?![{after}]){after_dot}")


def resolver():
    """{platform: {key: statement row}}, by class_slice's keys; a bare statement id (SH-S-2520) by its key's end."""
    out = {}
    for p in S.PLATFORMS:
        d = {}
        for r in S.citable(p):
            d.setdefault(S.key(r), r)
            tail = S.key(r).rsplit("/", 1)[-1]
            if re.fullmatch(r"[A-Z]{2}-S-\d{4}", tail):
                d.setdefault(tail, r)
        out[p] = d
    return out


# Identifiers that are also ordinary English words: in prose they name the word, not the type, so they match only in
# code form (STOP_FORM). The coordinator's ruling of 13 December, from the run on money, where Order and Market gave 296
# of 332 matches.
STOPLIST = {"Order", "Market", "Payment", "Transaction", "Customer", "Product", "Refund", "Return", "Location", "Shop",
            "Store", "Account", "Balance", "Payout", "Currency", "Fulfillment", "Session", "Checkout", "Collection",
            "Discount", "Invoice", "Settlement", "Wallet", "Deposit", "Tax", "Price", "Money", "Business", "Staff",
            "User", "Theme", "Page", "App", "Cart", "Draft", "Dispute", "Subscription", "Company", "Channel", "Catalog"}
REGIONAL = ("salla", "zid")     # the regional witnesses: every evidence row of the record's capabilities (rule b)


def code_form(text, m):
    """Whether a match stands in code: inside backquotes, or as a field, path or topic (`Order.id`, `/Order/`,
    `gid://shopify/Order/1`, `Shopify::Order`)."""
    a, b = m.start(), m.end()
    if text[:a].count("`") % 2 == 1 and "`" in text[b:]:
        return True
    return bool(re.match(r"\.[A-Za-z_]", text[b:b + 2]) or text[b:b + 1] == "/" or text[a - 1:a] in ("/", ".")
                or text[a - 2:a] == "::")


def matches(ident, pat, text):
    for m in pat.finditer(text):
        if ident not in STOPLIST or code_form(text, m):
            return True
    return False


def select(evidence, ids, resolve):
    """(rows selected by an identifier, unresolved keys): rule (a)."""
    pats = {p: [(i, pattern(i)) for i in sorted(v)] for p, v in ids.items()}
    out, unresolved = [], []
    for r in evidence:
        p = r["platform"]
        st = resolve.get(p, {}).get(r["key"])
        if st is None:
            unresolved.append(r["key"])
            continue
        text = st.get("statement") or ""
        for ident, pat in pats.get(p, []):
            if matches(ident, pat, text):
                out.append({"cap_id": r["cap_id"], "platform": p, "key": r["key"], "identifier": ident,
                            "selected_by": "identifier", "statement": " ".join(text.split())})
    return out, unresolved


def regional(evidence, caps, chosen, resolve):
    """Rule (b): every Salla and Zid evidence row of the record's capabilities that (a) did not select."""
    have = {(x["cap_id"], x["key"]) for x in chosen}
    out = []
    for r in evidence:
        if r["platform"] in REGIONAL and r["cap_id"] in caps and (r["cap_id"], r["key"]) not in have:
            st = resolve.get(r["platform"], {}).get(r["key"]) or {}
            out.append({"cap_id": r["cap_id"], "platform": r["platform"], "key": r["key"], "identifier": "",
                        "selected_by": "regional witness", "statement": " ".join((st.get("statement") or "").split())})
    return out


def misses(evidence, caps, chosen):
    """Rule (c): per capability and platform, the evidence rows, those selected and those not."""
    uniq = {(r["cap_id"], r["key"]): r for r in evidence if r["cap_id"] in caps}     # a row per capability and key
    total = collections.Counter((r["cap_id"], r["platform"]) for r in uniq.values())
    picked = collections.Counter((x["cap_id"], x["platform"]) for x in {(x["cap_id"], x["key"]): x for x in chosen}.values()
                                 if x["cap_id"] in caps)
    return [{"cap_id": c, "platform": p, "evidence_rows": str(n), "selected": str(picked[(c, p)]),
             "not_selected": str(n - picked[(c, p)])} for (c, p), n in sorted(total.items())]


def record_caps(record, argv, chosen):
    """(the record's capabilities, where they come from): --caps; else the cap_ids of the records.tsv in --part's folder,
    or in parts/<record>/; else of the merged records.tsv's row for the record; else --areas; else, stated as such, the
    capabilities rule (a)'s rows belong to."""
    if "--caps" in argv:
        return set(S.ids(argv[argv.index("--caps") + 1])), "--caps"
    domain = os.path.join(ROOT, "studies/class-model/domain")
    folder = argv[argv.index("--part") + 1] if "--part" in argv else os.path.join(domain, "parts", record)
    for rec, label in ((os.path.join(folder, "records.tsv"), "the part's records.tsv"),
                       (os.path.join(domain, "records.tsv"), "the merged records.tsv")):
        rs = S.rows(rec)
        if label.startswith("the merged"):
            rs = [r for r in rs if record in (r.get("record"), r.get("id"))]
        caps = {c for r in rs for c in S.ids(r.get("cap_ids", ""))}
        if caps:
            return caps, f"{label}'s cap_ids ({os.path.relpath(rec, ROOT)})"
    if "--part" in argv:
        sys.exit(f"{folder}/records.tsv gives no cap_ids: write records.tsv first, or pass --areas")
    if "--areas" in argv:
        areas = set(S.ids(argv[argv.index("--areas") + 1]))
        return {r["cap_id"] for r in S.rows(CAPS) if r["area"] in areas}, f"--areas {' '.join(sorted(areas))}"
    return {r["cap_id"] for r in chosen}, "the capabilities rule (a)'s rows belong to (no records.tsv, no --areas)"


def main(argv):
    if not argv or argv[0].startswith("-"):
        sys.exit(__doc__)
    record = argv[0]
    sel = read_select(os.path.join(SELECT, record + ".tsv"))
    ids, none = identifiers(sel)
    evidence = S.rows(EVIDENCE)
    res = resolver()
    chosen, unresolved = select(evidence, ids, res)
    caps, whence = record_caps(record, argv, chosen)
    chosen = chosen + regional(evidence, caps, chosen, res)
    write(os.path.join(SELECT, f"{record}-statements.tsv"),
          ["cap_id", "platform", "key", "identifier", "selected_by", "statement"], chosen)
    miss = misses(evidence, caps, chosen)
    write(os.path.join(SELECT, f"{record}-misses.tsv"), ["cap_id", "platform", "evidence_rows", "selected", "not_selected"], miss)
    rows = [x for x in {(x["cap_id"], x["key"]): x for x in chosen}.values() if x["cap_id"] in caps]
    outside = len({(x["cap_id"], x["key"]) for x in chosen if x["cap_id"] not in caps})
    print("identifiers: " + ", ".join(f"{p} {len(v)}" for p, v in sorted(ids.items())))
    print(f"selection rows naming no identifier: {len(none)} ({'; '.join(f'{p} {r} {i}' for p, r, i in none)})")
    print(f"evidence rows: {len(evidence)}; keys not resolved: {len(unresolved)}")
    print(f"the record's capabilities: {len(caps)}, from {whence}; rows selected by identifier outside them (kept, not counted): {outside}")
    by = collections.Counter((x["platform"], x["selected_by"]) for x in rows)
    tot = collections.Counter(m["platform"] for m in miss for _ in range(int(m["evidence_rows"])))
    for p in S.PLATFORMS:
        sel_p = by[(p, "identifier")] + by[(p, "regional witness")]
        print(f"  {p}: {tot[p]} evidence rows in those capabilities; selected {sel_p} "
              f"(by identifier {by[(p, 'identifier')]}, as regional witness {by[(p, 'regional witness')]}); not selected {tot[p] - sel_p}")
    return 0


def read_select(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t", quoting=csv.QUOTE_NONE))


def write(path, head, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(head) + "\n")
        for r in rows:
            f.write("\t".join(str(r[h]).replace("\t", " ").replace("\n", " ") for h in head) + "\n")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
