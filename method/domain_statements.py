"""Step 4 of the domain's records: the model's own statements that name a record's identifiers exactly.

Usage: python3 -I method/domain_statements.py RECORD --part-name PART [--caps CM-..;..] [--all-platforms] [--out DIR]
  e.g. python3 -I method/domain_statements.py money --part-name PAY
  Reads studies/class-model/domain/select/RECORD.tsv (the record's selection; method/domain_extract.py reads the same
  file) and studies/class-model/merged/evidence.tsv, resolves each evidence row's key to its statement through
  method/class_slice.py (the concern map's statements and placed entries, the landed subjects' statements, the held
  pass's entries), and writes studies/class-model/domain/select/RECORD-PART-statements.tsv: every evidence row whose
  statement text names one of the record's identifiers of the same platform exactly (case as the platform writes it, bounded so
  that an identifier inside a longer word or path is no match), with cap_id, platform, key, the identifier matched and
  the statement's text (rule a). An identifier that is also an ordinary English word (STOPLIST: Order, Market, …)
  matches only in code form: in backquotes, or as a field, path or topic. Then, for Salla and Zid only, every evidence
  row of the record's capabilities (rule b: the regional witnesses, whose identifiers rarely appear in statements).
  `selected_by` says which rule. `cite_key` is the statement's own citation in its repository's form, which
  domain_keys.check_key reads (an agent cites the statement by it), translated from the concern map's citation or the
  held pass's entry, a line counted from 1 there becoming the JSON Lines pointer's line from 0, and a text's line counted
  as sed counts it (a held entry counted by splitlines(), which also breaks at a lone carriage return: sed_lines); a
  statement that runs over several lines of a text is cited by the run of lines that holds it whole (L<n>-L<m>), also
  where its first citation names only its first line (whole_run: S02-ZD-020, L146 to L150); a statement in a file of one
  line (a minified script or JSON answer: Zid's plan features, its app market's categories) by the characters of its
  own item, the innermost object around its quote (L1:C<a>-C<b>), where the quote is on the line once; an inventory
  entry cited by its list's statement at a held page's lines by the page's own item for it (its table row, else its one
  heading, field or row of that name: a BigCommerce webhook topic at its topic's row); a WooCommerce setting cited by
  one line by its array's lines (id, title, description), inside its function (domain_keys.woo_setting_lines), and any
  other release line that opens a group (a feature flag's or a webhook topic's keyed array, a call) by the group's lines
  (domain_keys.woo_opened_lines), so that the name and description it renders are in them; a translation key written
  without its parents by the one place that holds it; a row of Salla's settings center, which holds only translation
  keys, by each entry its statement renders of its own, where that entry's text is (settings_labels): a translation key
  in the settings translations (en, then ar), else the row's member, else the member of its node in its section's
  answer (a plan gate's plans), the keys joined by ` ;; `, one per entry; never its section's title but for the
  section's own row (`/markets` holds just "Markets"). `cite_note` says
  why a statement has none (a web page, a commit the clone lacks). Each part writes its own files,
  select/RECORD-PART-statements.tsv and select/RECORD-PART-misses.tsv (inspection-DRB.md DRB-1). The misses: for each of
  the part's capabilities and each platform, its evidence rows, how many were selected and how many not (rule c; design, section 9: "with the misses
  counted"), and prints the counts. The rules (a) to (c) are the coordinator's of 13 December.
The part's capabilities (record_caps): --caps; else its rows of select/RECORD-parts.tsv (the coordinator's split).
--out DIR writes the two files into DIR instead of select/ (a scratch run).

--all-platforms adds rule (b'), the coordinator's rule of 13 December, PENDING THE FOUNDER'S GO and not the default:
rule (a) matches identifiers, and BigCommerce has none, WooCommerce's are PHP names statements rarely carry, and
Shopify's help-centre statements name few types, so money's run took 0 of BigCommerce's evidence rows, 4 of
WooCommerce's and 5 of Shopify's concern-map statements. Rule (b') adds, beside (a) and (b): for BigCommerce and
WooCommerce, every evidence row of the part's capabilities; for Shopify, every concern-map and landed-subject statement
of them (keys `SH-C-…/…` and `S0<n>-SH-…`), while Shopify's held-pass entries (`SH-E-…`, `SH-I-…`) stay identifier-only.
Its rows read `selected_by` `all platforms (b')`. Without the switch nothing changes.
The design is studies/class-model/briefs/DR-domain-design.md, section 4, step 4.

The identifiers come from the selection's rows (a row that names part of an answer or a page by path, `<source>
within <path> except <path>`, by its source: domain_extract.split_ident), each reader its own (IDENTIFIER): a GraphQL type's name; an OpenAPI
operation's path; an answered endpoint's path (a WordPress answer's rest_route); a Zid page's operation path, read from
its OpenAPI document (the page named by its full path, `<run>/items/<page>`, or by its short name only where one held
page has it); a delivery's topic, or a `topic` row's (one named topic of a held list); a WooCommerce controller's class
or a table's name. A selection row that names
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
    import domain_extract as E
    for r in sel_rows:
        # a row naming part of an answer or a page by path (`<source> within <path> except <path>`) names its source
        p, reader, ident = r["platform"], r["reader"], E.split_ident(r["identifier"])[0]
        got = None
        if reader == "gql":
            t = ident.rsplit(":", 1)[-1]
            got = t if t != "*" else None
        elif reader == "openapi" and p == "salla":
            got = ident.split(" ", 1)[1]
        elif reader == "openapi" and p == "zid":
            if zid is None:
                pages = list(E.zid_pages())
                # by full path, `<run>/items/<page>` (two runs hold pages of the same short name: 012-docs.zid.sa is
                # Business in one, money in another); a short name only where one page has it
                zid = {rel.split(E.EVID + "/", 1)[1].rsplit("/raw.txt", 1)[0]: rel for rel, *_ in pages}
                short = collections.defaultdict(list)
                for full, rel in zid.items():
                    short[full.split("/items/", 1)[1]].append(rel)
                zid.update({k: v[0] for k, v in short.items() if len(v) == 1 and k not in zid})
                zid_doc = {rel: doc for rel, a, b, doc in pages}
            rel = zid.get(ident)
            if rel:
                for path in zid_doc[rel].get("paths") or {}:
                    ids[p].add(path.rstrip("/") or path)
                continue
        elif reader == "answer":
            ep = ident.split(" ", 2)[-1] if ident.startswith("* ") else ident.split(" ", 1)[1]
            m = re.search(r"\?rest_route=(.+)$", ep)
            got = m.group(1) if m else "/" + ep.split("/", 1)[1] if "/" in ep else None
        elif reader in ("delivery", "schema", "table", "topic"):
            got = ident                   # a topic row: one named topic of a held list, no delivery held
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


B_PRIME = "all platforms (b')"
ALL_PLATFORMS = ("bigcommerce", "woocommerce")         # rule (b'): every evidence row of the part's capabilities
SH_STATEMENT = re.compile(r"^(?:SH-C-|S0\d-SH-)")      # rule (b'): Shopify's concern-map and landed-subject statements


def all_platforms(evidence, caps, chosen, resolve):
    """Rule (b'), behind --all-platforms (the coordinator's rule of 13 December, pending the founder's go): every
    BigCommerce and WooCommerce evidence row of the part's capabilities, and every Shopify concern-map or landed-subject
    statement of them (SH-C-…, S0<n>-SH-…), that (a) and (b) did not select; Shopify's held-pass entries are left out."""
    have = {(x["cap_id"], x["key"]) for x in chosen}
    out = []
    for r in evidence:
        p = r["platform"]
        if r["cap_id"] not in caps or (r["cap_id"], r["key"]) in have:
            continue
        if p in ALL_PLATFORMS or (p == "shopify" and SH_STATEMENT.match(r["key"])):
            have.add((r["cap_id"], r["key"]))
            st = resolve.get(p, {}).get(r["key"]) or {}
            out.append({"cap_id": r["cap_id"], "platform": p, "key": r["key"], "identifier": "",
                        "selected_by": B_PRIME, "statement": " ".join((st.get("statement") or "").split())})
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
    """(the part's capabilities, where they come from): --caps; else the part's rows of select/RECORD-parts.tsv
    (--part-name; the coordinator's split, inspection-DRB.md DRB-2); else the cap_ids of the records.tsv in --part's
    folder; else --areas. Nothing else: the capabilities are never guessed from the matches."""
    if "--caps" in argv:
        return set(S.ids(argv[argv.index("--caps") + 1])), "--caps"
    if "--part-name" in argv:
        name = argv[argv.index("--part-name") + 1]
        fp = os.path.join(SELECT, f"{record}-parts.tsv")
        caps = {r["cap_id"] for r in S.rows(fp) if r["part"] == name}
        if not caps:
            sys.exit(f"select/{record}-parts.tsv names no capability for part {name}")
        return caps, f"select/{record}-parts.tsv, part {name}"
    if "--part" in argv:
        folder = argv[argv.index("--part") + 1]
        caps = {c for r in S.rows(os.path.join(folder, "records.tsv")) for c in S.ids(r.get("cap_ids", ""))}
        if not caps:
            sys.exit(f"{folder}/records.tsv gives no cap_ids: write records.tsv first, or pass --areas")
        return caps, f"the part's records.tsv ({os.path.relpath(folder, ROOT)})"
    if "--areas" in argv:
        areas = set(S.ids(argv[argv.index("--areas") + 1]))
        return {r["cap_id"] for r in S.rows(CAPS) if r["area"] in areas}, f"--areas {' '.join(sorted(areas))}"
    sys.exit("name the part's capabilities: --part-name P (select/<record>-parts.tsv), --part FOLDER, --areas or --caps")


# --- a statement's citation, in a form domain_keys.check_key reads (inspection-DRB.md DRB-5) -------------------------

_cites = {}


def citations(platform):
    """{cite_id: (source, locator)}: the concern map's citations, the landed subjects' and the held pass's entries."""
    if platform not in _cites:
        d = {r["cite_id"]: (r["source"], r["locator"], r.get("quote", ""))
             for r in S.rows(os.path.join(S.CMAP, "platforms", platform, "citations.tsv"))}
        for cid, r in S.subject_citations(platform).items():
            d.setdefault(cid, (r.get("source", ""), r.get("locator", ""), r.get("quote", "")))
        _cites[platform] = d
    return _cites[platform]


_pages = {}


def quote_lines(lines, quote, width=40):
    """((first, last) lines, from 1, that hold the quote, or None, why): the one line that holds it, whitespace
    collapsed; else the one shortest run of consecutive lines (up to `width`) whose text, joined, holds it, so that a
    statement that runs over several lines is cited whole (L<n>-L<m>)."""
    q = " ".join((quote or "").split())
    if not q:
        return None, "the citation has no quote"
    norm = [" ".join(l.split()) for l in lines]
    hits = [i for i, l in enumerate(norm, start=1) if q in l]
    if len(hits) == 1:
        return (hits[0], hits[0]), ""
    if hits:
        return None, f"the quote is on {len(hits)} lines of the file, not one"
    first = q.split(" ", 1)[0]
    runs = []
    for i in range(len(norm)):
        if not norm[i] or first[:8] not in norm[i] and not any(norm[i].endswith(first[:k]) for k in range(1, min(len(first), 8) + 1)):
            continue
        acc = ""
        for j in range(i, min(len(norm), i + width)):
            if norm[j]:
                acc = (acc + " " + norm[j]).strip()
            if q in acc:
                runs.append((i + 1, j + 1))
                break
    runs = [r for r in runs if not any(o != r and r[0] <= o[0] and o[1] <= r[1] for o in runs)]
    if len(runs) == 1:
        return runs[0], ""
    return None, ("the quote is on no line or run of lines of the file" if not runs else
                  f"the quote is on {len(runs)} runs of lines of the file, not one")


MD_LINK = re.compile(r"!?\[([^\]]*)\]\([^)\s]*(?:\s+\"[^\"]*\")?\)")


def md_text(line):
    """A Markdown line read as its rendered text: a link as its text, inline code without its backquotes, bold and
    italic without their marks (a lone asterisk, as in a topic's `store/channel/*/…`, stays)."""
    line = MD_LINK.sub(r"\1", line).replace("`", "")
    line = re.sub(r"\*\*([^*]+)\*\*", r"\1", line)
    return re.sub(r"(?<![\w*/])\*([^*\s/][^*]*?)\*(?![\w*/])", r"\1", line)

SPLITLINES = re.compile("[\r\x0b\x0c\x1c\x1d\x1e\x85\u2028\u2029]")


def sed_lines(data, a, b, quote=""):
    """(a, b): lines a to b of a text file, from 1, as sed counts them (by "\\n" alone, domain_keys.text_lines). A held
    entry counted a file's lines as Python's splitlines() does, which also breaks at a lone carriage return and other
    separators (WooCommerce's options.tsv, whose values hold 37 of them: its line 427 is sed's 390); where the file holds
    such a separator, and the quote holds the cells of the line so counted but not of sed's line, the lines are sed's
    lines that hold it."""
    import domain_keys as K
    text = data.decode("utf-8", "replace")
    if not SPLITLINES.search(text.replace("\r\n", "\n")):
        return a, b
    q = " ".join((quote or "").split())
    def holds(line):
        cells = [" ".join(c.split()) for c in line.split("\t") if c.strip()]
        return bool(cells) and all(c in q for c in cells)
    sed, spl = K.text_lines(data), text.splitlines()
    if not q or a > len(spl) or (a <= len(sed) and holds(sed[a - 1])) or not holds(spl[a - 1]):
        return a, b
    starts, at = [], 0
    for piece in text.splitlines(keepends=True):
        starts.append(at)
        at += len(piece)
    to_sed = lambda n: text.count("\n", 0, starts[n - 1]) + 1
    return to_sed(a), to_sed(min(b, len(spl)))


def line_key(repo, rel, data, a, b, commit=None):
    import domain_keys as K
    text = "\n".join(K.text_lines(data)[a - 1:b])
    return K.key(repo, rel, f"L{a}" + (f"-L{b}" if b != a else ""), sha=K.lines_sha(text), commit=commit)


def enclosing_object(text, a, b):
    """(s, e), from 0, end excluded: the innermost `{…}` of a script or JSON text that holds text[a:b] whole, its
    braces matched outside quoted strings; or None where none does."""
    stack, spans, quote, i = [], [], None, 0
    while i < len(text):
        ch = text[i]
        if quote:
            if ch == "\\":
                i += 2
                continue
            if ch == quote:
                quote = None
        elif ch in "\"'`":
            quote = ch
        elif ch == "{":
            stack.append(i)
        elif ch == "}" and stack:
            s_ = stack.pop()
            if s_ <= a and b <= i + 1:
                spans.append((s_, i + 1))
                break                  # the first to close around the quote is the innermost
        i += 1
    return spans[0] if spans else None


def one_line_item(lines, q):
    """(a, b), characters from 1, both included: in a file of one line (a minified script or JSON answer, many items on
    one line), the item that holds the quote: the innermost object around its one occurrence, else the quote itself.
    None where the file is not one line, or the quote is not on it exactly once."""
    if len(lines) != 1 or not q:
        return None
    line = lines[0]
    at = line.find(q)
    if at < 0 or line.find(q, at + 1) >= 0:
        return None
    obj = enclosing_object(line, at, at + len(q))
    s_, e = obj if obj else (at, at + len(q))
    return s_ + 1, e


def page_capture(url, quote):
    """(key, note) of a web page this repository captured (evidence/product-class/runs/*/manifest.tsv): the line of its
    text that holds the quote, or the run of lines a quote over several lines takes (L<n>-L<m>), else the one line
    that holds its first 60 characters, at the commit that last changed the capture (domain_keys.key)."""
    import domain_keys as K
    if not _pages:
        for mf in sorted(__import__("glob").glob(os.path.join(ROOT, "evidence/product-class/runs/*/manifest.tsv"))):
            for r in S.rows(mf):
                if r.get("result") == "captured":
                    _pages.setdefault(r["url"].split("#")[0].rstrip("/"), []).append(os.path.join(os.path.dirname(mf), r["dir"]))
    u = url.split("#")[0].rstrip("/")
    dirs = _pages.get(u) or _pages.get(u[:-3] if u.endswith(".md") else u + ".md") or []
    q = " ".join((quote or "").split())
    if not dirs or not q:
        return "", "a web page this repository holds no capture of" if not dirs else "the citation has no quote"
    for needle in (q, q[:60]):
        for d in dirs:
            for name in ("text.txt", "raw.txt", "raw.md", "expanded.txt"):
                fp = os.path.join(d, name)
                if not os.path.isfile(fp):
                    continue
                data = open(fp, "rb").read()
                lines = K.text_lines(data)
                if needle is q:
                    span, _ = quote_lines(lines, q)
                else:
                    hits = [i for i, l in enumerate(lines, start=1) if needle in " ".join(l.split())]
                    span = (hits[0], hits[0]) if len(hits) == 1 else None
                if span:
                    chars = one_line_item(lines, q) if needle is q else None
                    if chars:              # one line holding many items (DR-ORD: Zid's plan features): its own item
                        rel = os.path.relpath(fp, ROOT)
                        return K.key("sharrwah-knowledge-map", rel, f"L1:C{chars[0]}-C{chars[1]}",
                                     sha=K.lines_sha(lines[0][chars[0] - 1:chars[1]])), ""
                    return line_key("sharrwah-knowledge-map", os.path.relpath(fp, ROOT), data, *span), ""
    # a Markdown page (BigCommerce's docs): the quote is the rendered text, so a link's target, `[text](/path)`, inline
    # code's backquotes or emphasis marks sit between its words on the line (inv-cus review, 14 December). The lines are found with the links read as their text;
    # the key cites them as held, and the note says so: the agent cites a phrase that stands verbatim on them.
    for d in dirs:
        for name in ("text.txt", "raw.txt", "raw.md", "expanded.txt"):
            fp = os.path.join(d, name)
            if not os.path.isfile(fp):
                continue
            data = open(fp, "rb").read()
            lines = K.text_lines(data)
            bare_links = [md_text(l) for l in lines]
            if bare_links == lines:
                continue
            span, _ = quote_lines(bare_links, q)
            if span:
                return line_key("sharrwah-knowledge-map", os.path.relpath(fp, ROOT), data, *span), (
                    "the quote is on these lines with the page's Markdown read as its text (links, inline code, emphasis): "
                    "cite a phrase of it that stands verbatim on them")
    # why (DRC-19): the quote's words joined without the whitespace the page puts between its elements (a quote taken
    # from an element's textContent, "StarterFree forever"), which no line holds verbatim; or words no capture holds
    flat = "".join(q.split())
    for d in dirs:
        for name in ("text.txt", "raw.txt", "raw.md", "expanded.txt"):
            fp = os.path.join(d, name)
            if os.path.isfile(fp) and flat and flat in "".join(open(fp, encoding="utf-8", errors="replace").read().split()):
                return "", (f"the quote is on no line verbatim: its words are in {os.path.relpath(fp, ROOT)} only with the "
                            f"whitespace between the page's elements removed (the quote joins them), so no key is written")
    bare = lambda t: "".join(t.replace("\u0640", "").split())       # the kashida (tatweel), U+0640, set aside
    for d in dirs:
        for name in ("text.txt", "raw.txt", "raw.md", "expanded.txt"):
            fp = os.path.join(d, name)
            if os.path.isfile(fp) and flat and bare(q) in bare(open(fp, encoding="utf-8", errors="replace").read()):
                return "", (f"the quote is not verbatim: its words are in {os.path.relpath(fp, ROOT)} only with the "
                            f"kashida (U+0640) and whitespace set aside (the quote drops the page's kashida), so no key is "
                            f"written")
    return "", (f"the quote is on no line, nor one run of lines, of the page's {len(dirs)} capture(s), even with "
                f"whitespace removed: its words are not held there (taken from a page state this repository did not "
                f"capture)")


# --- Salla's settings center: its rows hold translation keys; each label is cited in the translations it names -------

SETTINGS_CENTER = re.compile(r"^structures/salla/settings-center/[^/]+/items\.jsonl$")
SETTINGS_TRANSLATIONS = "structures/salla/dashboard-translations/{lang}/settings.json"


def top_segments(text):
    """[(name, value)] of a held entry's statement `name: value; name: value`, split only at its top level (a `;` inside
    `[…]` or `{…}` is the nested value's own)."""
    out, depth, cur = [], 0, ""
    for ch in text or "":
        depth += (ch in "[{") - (ch in "]}")
        if ch == ";" and depth == 0:
            out.append(cur)
            cur = ""
            continue
        cur += ch
    out.append(cur)
    segs = []
    for x in out:
        m = re.match(r"^\s*([\w@.-]+): (.*)$", x, re.S)
        if m:
            segs.append((m.group(1), m.group(2).strip()))
    return segs


def section_nodes(doc):
    """[(pointer segments, node)]: a settings section's s: nodes in document order (held_entries.settings_nodes' order,
    the order the structure's items list them in)."""
    seq = []
    def walk(o, at):
        if isinstance(o, dict):
            if isinstance(o.get("_"), str) and o["_"].startswith("s:"):
                seq.append((at, o))
            for kk, v in o.items():
                walk(v, at + (kk,))
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, at + (str(i),))
    walk(doc, ())
    return seq


SETTINGS_FRAME = {"section", "kind", "parent", "position", "if", "else"}   # where a row sits, not what it states


def settings_labels(repo, commit, path, row_value, quote, n=None):
    """(key, note) for a settings-center row, which holds only translation keys (observed-sa's REGISTER: every label and
    description key resolves in the settings translations): each entry the statement renders, in its order, cited where
    its own text is: a translation key it names (its label, description, the words it shows, a control's name) in
    dashboard-translations/en and /ar settings.json; else the row's own member (`items.jsonl /<n-1> --in /<name>`: an
    id, an action, a flag); else the member of the row's node in its section's answer (`<section with ~>.json`, the
    node the row lists: a plan gate's plans, a sub-page's href), all at the citation's commit and joined by ` ;; `. The
    section's title is cited only for the section's own row, or for a row that renders nothing of its own (a section
    title is not an item's text: `/markets` holds just "Markets"). Its row's place (kind, parent) is not cited."""
    import domain_keys as K
    langs = {}
    for lang in ("en", "ar"):
        tp = SETTINGS_TRANSLATIONS.format(lang=lang)
        try:
            langs[lang] = (tp, K.json_file(repo, commit, tp))
        except Exception:  # noqa: BLE001 - a translations file the commit lacks: that language is not cited
            continue
    if not langs:
        return "", "the settings translations are not held at the citation's commit"
    row = row_value if isinstance(row_value, dict) else {}

    def tkeys(names):
        out = []
        for tkey in names:
            for lang, (tp, doc) in langs.items():
                if isinstance(doc, dict) and isinstance(doc.get(tkey), str):
                    out.append(K.key(repo, tp, K.ptr(tkey), sha=K.json_sha(doc[tkey]), commit=commit))
        return out

    node, node_at, sec_path = None, None, None
    sec = row.get("section")
    if isinstance(sec, str) and n:
        sec_path = os.path.dirname(path) + "/" + sec.replace("/", "~") + ".json"
        try:
            rows_ = K.jsonl_rows(repo, commit, path)
            i = sum(1 for r in rows_[:n - 1] if isinstance(r, dict) and r.get("section") == sec)
            seq = section_nodes(K.json_file(repo, commit, sec_path))
            if i < len(seq) and seq[i][1].get("_") == row.get("kind"):
                node_at, node = seq[i]
        except Exception:  # noqa: BLE001 - no answer for the section at the commit: its members are not cited
            node = None
    segs = top_segments(quote) if quote else []
    if not segs:      # no statement to read: every key the row names, as before
        named = [x for x in row.values() if isinstance(x, str)] + re.findall(r"\[([^\[\]\s]+)\]", quote or "")
        keys = list(dict.fromkeys(tkeys(list(dict.fromkeys(named)))))
        return (" ;; ".join(keys), "") if keys else ("", "the settings-center row names no key of the settings translations")
    own, title = [], []
    for name, value in segs:
        found = tkeys(list(dict.fromkeys(re.findall(r"\[([^\[\]\s]+)\]", value))))
        if name == "section":
            title = found
            if row.get("kind") == "s:section":
                own += found
            continue
        if name in SETTINGS_FRAME:
            continue
        if found:
            own += found
        elif name in row and not isinstance(row[name], dict):
            own.append(K.key(repo, path, f"/{n - 1}", inside=K.ptr(name), sha=K.json_sha(row[name]), commit=commit))
        elif node is not None and name in node and not isinstance(node[name], dict):
            own.append(K.key(repo, sec_path, K.ptr(*node_at, name), sha=K.json_sha(node[name]), commit=commit))
    keys = list(dict.fromkeys(own or title))
    if not keys:
        return "", "the settings-center row names no key of the settings translations"
    return " ;; ".join(keys), ""


def leaf_pointers(doc, segs, at=()):
    """Every pointer in a JSON document whose last segments are `segs` (a translation key written without its parents)."""
    if isinstance(doc, dict):
        for k, v in doc.items():
            here = at + (k,)
            if len(here) >= len(segs) and list(here[-len(segs):]) == segs:
                yield here
            yield from leaf_pointers(v, segs, here)


def translate(source, locator, quote=""):
    """(key, note): a citation `<repo>@<commit>:<path>` with a locator `line N` (from 1, as the held entries and the
    concern map count), `lines N-M`, `pointer /p`, `line N pointer /p`, or `<namespace>:<key> (<language>)` (a locale
    row of a JSON Lines file whose rows state those three), as a key in its repository's form:
    a JSON Lines file's line N is /N-1 (from 0), or the row's `at` in an observed-sh view; a JSON file is its pointer;
    any other file is L<N>. A web page, or a locator of another form, gives no key, with the reason."""
    import domain_keys as K
    if re.match(r"^https?://", source or ""):
        return page_capture(source, quote)
    m = re.match(r"^([a-z0-9.-]+)(?:@([0-9a-f]{6,40}))?:(\S+)$", source or "")
    if not m or m.group(1) not in K.REPOS:
        return "", "not a repository citation"
    repo, commit, path = m.groups()
    if repo != "woocommerce-11.2.1":
        if not commit:
            return "", "the citation names no commit"
        full = __import__("subprocess").run(["git", "-C", K.REPOS[repo], "rev-parse", "--verify", "-q", commit + "^{commit}"],
                                            capture_output=True, text=True).stdout.strip()
        if not full:
            return "", f"commit {commit} is not in the clone of {repo}"
        commit = full
    ln = re.search(r"\blines? (\d+)(?:\s*-\s*(\d+))?", locator or "")
    pm = re.search(r"\bpointer (/[^\s+]*)", locator or "")
    pointer = pm.group(1) if pm else None
    tries = []
    tk = re.match(r'^key "([^"]+)"', (locator or "").strip())
    if path.endswith(".jsonl") and ln:
        n = int(ln.group(1))
        lines = K.text_lines(K.show(repo, commit, path) or b"")
        if repo == "observed-sh" and K.view_rows(path) and n <= len(lines) and '"at"' in lines[n - 1]:
            at = __import__("json").loads(lines[n - 1]).get("at")    # "at" may be only inside the row's values
            if at is not None:
                tries.append((at, pointer))
        tries.append((f"/{n - 1}", pointer))       # line N, counted from 1, is the JSON Lines pointer's N-1
        if repo == "observed-sa" and SETTINGS_CENTER.match(path) and not pointer and n <= len(lines):
            return settings_labels(repo, commit, path, __import__("json").loads(lines[n - 1]), quote, n)
    elif path.endswith(".jsonl") and re.fullmatch(r"[\w-]+:\S+ \([\w-]+\)", (locator or "").strip()):
        # a locale row named `<namespace>:<key> (<language>)` (Zid's dashboard-locales): the one row with those three
        ns_key, lang = locator.strip()[:-1].split(" (")
        ns, key_ = ns_key.split(":", 1)
        rows_ = K.jsonl_rows(repo, commit, path) if K.show(repo, commit, path) else []
        hit = [i for i, r in enumerate(rows_) if isinstance(r, dict) and r.get("namespace") == ns and r.get("key") == key_
               and r.get("language") == lang]
        if len(hit) != 1:
            return "", f"{len(hit)} rows of {path} are {ns}:{key_} in {lang}, not one"
        tries.append((f"/{hit[0]}", None))
    elif path.endswith(".json") and pointer:
        tries += [(pointer, None), ("/data" + pointer, None)]   # a held entry's pointer is inside the answer's data
    elif path.endswith(".json") and (tk or re.fullmatch(r"[\w.#/-]+", (locator or "").strip())):
        keyp = tk.group(1) if tk else locator.strip()   # a translation's key: flat, nested by its dots, or a leaf
        tries += [(K.ptr(keyp), None), (K.ptr(*keyp.split(".")), None)]
        try:
            doc = K.json_file(repo, commit, path)
            for segs in ([keyp], keyp.split(".")):
                found = list(leaf_pointers(doc, segs))
                if len(found) == 1:               # written without its parents, and only one place has it
                    tries.append((K.ptr(*found[0]), None))
        except Exception:  # noqa: BLE001 - the tries above name why nothing resolves
            pass
    elif ln and not path.endswith((".json", ".jsonl")):
        span = None
        data = K.show(repo, commit, path)
        a, b = int(ln.group(1)), int(ln.group(2) or ln.group(1))
        if data:
            a, b = sed_lines(data, a, b, quote)
        if repo == "woocommerce-11.2.1" and path.endswith(".php") and a == b and data:
            # a setting cited by one line: its whole array, in its function; else the group the line opens (a
            # feature's or a topic's keyed array, a call), so that its name and description are in the lines cited
            span = K.woo_setting_lines(data, a) or K.woo_opened_lines(data, a)
        tries.append((f"L{span[0]}-L{span[1]}", None) if span else (f"L{a}" + (f"-L{b}" if b != a else ""), None))
    elif locator and not path.endswith((".json", ".jsonl")):
        lines = K.text_lines(K.show(repo, commit, path) or b"")
        hits = [i for i, l in enumerate(lines, start=1) if locator.strip() in l]
        if len(hits) == 1:                         # a quoted locator: the one line that holds it
            tries.append((f"L{hits[0]}", None))
        else:                                      # else the line, or the run of lines, that holds the quote itself,
            span, why = quote_lines(lines, quote)   # or the quote's first line under the locator's first line (a
            q = " ".join((quote or "").split())     # page that repeats a block holds it twice, the same words)
            qhits = [i for i, l in enumerate(lines, start=1) if q and q in " ".join(l.split())]
            under = [x for x in qhits if hits and x >= hits[0]]
            if not span and under:
                span = (under[0], under[0])
            if not span:
                return "", f"the locator's text is on {len(hits)} lines of the file, not one, and {why}"
            tries.append((f"L{span[0]}" + (f"-L{span[1]}" if span[1] != span[0] else ""), None))
    else:
        return "", f"a locator this form doesn't read: {locator!r}"
    why = ""
    for loc, inside in tries:
        try:
            k = K.parse_key(K.key(repo, path, loc, inside=inside, commit=commit))
            try:
                value, _ = K.located(k)
            except (KeyError, IndexError, TypeError):
                if not inside:
                    raise
                # a pointer written with a key's own "/" unescaped (the held pass's editions entries: a key
                # `routes/($locale).editions.winter2026`): the same place, its segments rejoined where the value has
                # such a key, then written in RFC 6901's form
                whole, _ = K.located(dict(k, inside=None))
                fixed = escaped_pointer(whole, inside)
                if fixed is None:
                    raise
                k = K.parse_key(K.key(repo, path, loc, inside=fixed, commit=commit))
                value, _ = K.located(k)
            break
        except Exception as e:  # noqa: BLE001 - the next form, else the reason is the note
            why = f"does not resolve: {type(e).__name__} {e}"[:160]
    else:
        return "", why
    sha = K.lines_sha(value) if isinstance(value, str) and K.text_value(k) else K.json_sha(value)
    return K.key(repo, k["path"], k["loc"], inside=k["inside"], sha=sha, commit=commit), ""


def escaped_pointer(doc, p):
    """The RFC 6901 pointer of the one place `p` names in doc where its segments were written without escaping a key's
    own "/": at each step the longest run of segments that is a key of the object there (an index into a list), or None
    where none, or more than one way, is."""
    import domain_keys as K
    segs = p.split("/")[1:]
    out, node, i = [], doc, 0
    while i < len(segs):
        if isinstance(node, list):
            if not segs[i].isdigit() or int(segs[i]) >= len(node):
                return None
            out.append(segs[i])
            node, i = node[int(segs[i])], i + 1
            continue
        if not isinstance(node, dict):
            return None
        hit = [j for j in range(len(segs), i, -1) if "/".join(segs[i:j]).replace("~1", "/").replace("~0", "~") in node]
        if not hit:
            return None
        key = "/".join(segs[i:hit[0]]).replace("~1", "/").replace("~0", "~")
        out.append(key)
        node, i = node[key], hit[0]
    return K.ptr(*out)


def cite_key(platform, st, text=None):
    """(key, note): the statement's own citation (its first cite id's, translated), an inventory entry by its own row,
    and a statement whose text runs over several lines of a text by the run of lines that holds it whole (whole_run)."""
    cid = S.first_cite(st.get("cite_ids") or "")
    src = citations(platform).get(cid)
    if not src:
        return "", f"no citation for {cid}"
    k, note = translate(*src)
    if k and st.get("placement") == "inventory":
        k = entry_row(k, st.get("identifier") or "")
    if k:
        k = whole_run(k, text if text is not None else (st.get("statement") or st.get("text") or ""))
    return k, note


def whole_run(key, text):
    """A key of lines of a text (L<n>[-L<m>], no --in) whose value does not hold the statement's text whole, where the
    text runs on over the lines after (S02-ZD-020: its first citation's line, L146, holds its first line only; the
    statement joins L146 to L150): the one run of lines (quote_lines) that holds the text and begins within the cited
    lines. Else the key as it is."""
    import domain_keys as K
    k = K.parse_key(key)
    q = " ".join((text or "").split())
    m = K.LINES.match(k["loc"]) if k else None
    if not m or k["inside"] or not q:
        return key
    a, b = int(m.group(1)), int(m.group(2) or m.group(1))
    data = K.show(k["repo"], k["commit"], k["path"])
    if data is None:
        return key
    lines = K.text_lines(data)
    if q in " ".join(" ".join(lines[a - 1:b]).split()):
        return key
    span, _ = quote_lines(lines, q)
    if not span or not (a <= span[0] <= b) or span[1] <= b:
        return key
    return line_key(k["repo"], k["path"], data, span[0], span[1], commit=k["commit"])


def entry_row(key, entry):
    """An inventory entry (one entry of a list Q1 read, cited by its list's statement): where that statement's key is
    a held page's lines, the page's own item for the entry (domain_keys.page_items), by its name: the one table row
    whose first cell is the entry (a webhook topic's row in the topics' table), else the one heading, field or row
    that is. Else the list's key, as before."""
    import domain_keys as K
    k = K.parse_key(key)
    if not k or not K.PAGE_PATH.match(k["path"]) or not K.LINES.match(k["loc"]) or k["inside"] or not entry.strip():
        return key
    data = K.show(k["repo"], k["commit"], k["path"])
    if data is None:
        return key
    lines = K.text_lines(data)
    name = K.page_norm(entry)
    hits = [x for x in K.page_items(lines) if x["trail"] and x["trail"][-1] == name]
    rows_ = [x for x in hits if x["type"].startswith("table row")]
    one = rows_ if len(rows_) == 1 else hits if len(hits) == 1 else []
    if not one:
        return key
    return line_key(k["repo"], k["path"], data, one[0]["a"], one[0]["b"], commit=k["commit"])


def main(argv):
    if not argv or argv[0].startswith("-"):
        sys.exit(__doc__)
    record = argv[0]
    if "--part-name" not in argv:
        sys.exit("--part-name P is required: each part writes its own files (inspection-DRB.md DRB-1)")
    name = argv[argv.index("--part-name") + 1]
    sel = [r for r in read_select(os.path.join(SELECT, record + ".tsv")) if r.get("part") == name]
    ids, none = identifiers(sel)
    evidence = S.rows(EVIDENCE)
    res = resolver()
    chosen, unresolved = select(evidence, ids, res)
    caps, whence = record_caps(record, argv, chosen)
    chosen = chosen + regional(evidence, caps, chosen, res)
    if "--all-platforms" in argv:        # rule (b'): pending the founder's go, never the default
        chosen = chosen + all_platforms(evidence, caps, chosen, res)
    notes = collections.Counter()
    for x in chosen:
        st = res.get(x["platform"], {}).get(x["key"]) or {}
        x["cite_key"], x["cite_note"] = cite_key(x["platform"], st, x.get("statement"))
        notes[(x["platform"], x["cite_note"].split(":")[0] if x["cite_note"] else "ok")] += 1
    outdir = argv[argv.index("--out") + 1] if "--out" in argv else SELECT
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, f"{record}-{name}-statements.tsv")
    write(out, ["cap_id", "platform", "key", "identifier", "selected_by", "cite_key", "cite_note", "statement"], chosen)
    miss = misses(evidence, caps, chosen)
    write(os.path.join(outdir, f"{record}-{name}-misses.tsv"),
          ["cap_id", "platform", "evidence_rows", "selected", "not_selected"], miss)
    rows = [x for x in {(x["cap_id"], x["key"]): x for x in chosen}.values() if x["cap_id"] in caps]
    outside = len({(x["cap_id"], x["key"]) for x in chosen if x["cap_id"] not in caps})
    print(f"part {name}: wrote {os.path.relpath(out, ROOT)} and its -misses.tsv")
    print("identifiers: " + ", ".join(f"{p} {len(v)}" for p, v in sorted(ids.items())))
    print(f"selection rows naming no identifier: {len(none)} ({'; '.join(f'{p} {r} {i}' for p, r, i in none)})")
    print(f"evidence rows: {len(evidence)}; keys not resolved: {len(unresolved)}")
    print(f"the part's capabilities: {len(caps)}, from {whence}; rows selected by identifier outside them (kept, not counted): {outside}")
    by = collections.Counter((x["platform"], x["selected_by"]) for x in rows)
    tot = collections.Counter(m["platform"] for m in miss for _ in range(int(m["evidence_rows"])))
    for p in S.PLATFORMS:
        sel_p = by[(p, "identifier")] + by[(p, "regional witness")] + by[(p, B_PRIME)]
        print(f"  {p}: {tot[p]} evidence rows in those capabilities; selected {sel_p} "
              f"(by identifier {by[(p, 'identifier')]}, as regional witness {by[(p, 'regional witness')]}"
              + (f", by rule (b') {by[(p, B_PRIME)]}" if "--all-platforms" in argv else "")
              + f"); not selected {tot[p] - sel_p}")
    print("cite_key: " + ", ".join(f"{p} {n_}: {n}" for (p, n_), n in sorted(notes.items())))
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
