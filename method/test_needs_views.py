"""Tests of method/needs_views.py, written from its design alone, before any code (D: studies/class-model/briefs/
DR-needs-design.md; "D n" below is its section n). Each assertion names the check and the clause of D it tests.

Usage: python3 -I method/test_needs_views.py

The fixture is BASE of method/test_needs_model.py: a small model, its needs, moves and links, in a temporary folder, with
three terms more, whose sources are keys of the WooCommerce release. The
diagrams are parsed by method/mermaid_parse.mjs, with the mermaid package, version 13.0.0, in $MERMAID_DIR (D 10).
What a view says is tested by the ids, names and questions it must hold, never by a wording D doesn't give.
Exits 1 on any failure.
"""
import collections
import glob
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import domain_keys as K  # noqa: E402
import test_needs_model as T  # noqa: E402  (its fixtures, its runner and its check())
from test_needs_model import check, same  # noqa: E402

SCRIPT = os.path.join(HERE, "needs_views.py")
PARSE = os.path.join(HERE, "mermaid_parse.mjs")
PAGE_ORD, PAGE_CAN = "capability-CM-ORD-001.md", "capability-CM-ORD-004.md"
VIEWS = {PAGE_ORD, PAGE_CAN, "requirements.md", "domain.md", "dictionary.md", "context-map.md",
         "fit.md", "check-again.md", "key.md"}       # D 8
STRS = ["stakeholder purpose", "scope", "overview", "stakeholders", "business environment", "mission", "goals and objectives",
        "business model", "information environment", "system processes", "operational policies and rules", "constraints",
        "modes and states", "operational quality", "user requirements", "operational concept", "operational scenarios",
        "other detailed concepts", "project constraints"]     # 29148's StRS headings, as the clause D cites gives them (C-242)
# Terms whose sources are keys of the WooCommerce release: a line, a range, and a line of a file evidence/ holds a copy of (D 10)
WOO = "https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/"
RELEASE = [("DT-4", "visibility", '"Shop and search results": where a buyer finds a product',
            "wc_get_product_visibility_options CatalogVisibility::VISIBLE", "includes/wc-product-functions.php", "L1368",
            "4a5a680266db2657b96ab9c9e2c61fff596e5b0e0c2b69621830d51aab2cc483"),
           ("DT-5", "marketing channel", 'where a store advertises, by its "Name of the marketing channel."',
            "MarketingChannels::get_item_schema name", "src/Admin/API/MarketingChannels.php", "L145-L150",
            "78d8e4fca0b3ed350e4defe374af39adfecc860700c37e471aa5111e1184a692"),
           ("DT-6", "developer", 'who builds the software: "Our developers"', "Our developers", "readme.txt", "L43",
            "06d4f01e25a73abf008eaff1b0d82bc830914e0b51648150481bcb9c2fdd1162")]
TERMS = T.TERMS + [T.term(i, "CTX-1", word, says, f"woocommerce {item} <- woocommerce-11.2.1:{path} {at} sha256:{sha}")
                   for i, word, says, item, path, at, sha in RELEASE]
HEADING = re.compile(r"^(#{1,6} |\*\*)")
GITHUB = re.compile(r"https://github\.com/Hamza-ye/([\w.-]+)/(?:blob|tree)/([^/\s)]+)/([^\s)?#>\"|]+)")


def write(p, **kw):
    return p.run("write", script=SCRIPT, **kw)


def verify(p, **kw):
    return p.run("verify", script=SCRIPT, **kw)


def views(p):
    """{file name: its text} of the views folder."""
    out = {}
    for f in glob.glob(os.path.join(p.dir, "views", "*")):
        with open(f, encoding="utf-8") as fh:
            out[os.path.basename(f)] = fh.read()
    return out


def sections(text):
    """The document cut at each heading (a `#` line, or a line that starts in bold)."""
    out = [[]]
    for ln in text.splitlines():
        if HEADING.match(ln):
            out.append([])
        out[-1].append(ln)
    return ["\n".join(s) for s in out if s]


def closing(text):
    """What the document ends with: its last `#` heading and all under it."""
    cut = [m.start() for m in re.finditer(r"^#{1,6} ", text, re.M)]
    return text[cut[-1]:] if cut else ""


def bare(text):
    """A text without the braces that mark a term: whether a view keeps them is not said."""
    return re.sub(r"[{}]", "", text)


def diagrams(text):
    return re.findall(r"^```mermaid\s*\n(.*?)^```", text, re.M | re.S)


def numbers(line):
    """The numbers a line states, those inside its ids and addresses left out."""
    return re.findall(r"(?<![\w.-])\d+(?![\w-])", re.sub(r"https?://\S+", "", T.ID.sub("", line)))


def test_files(p, v):
    same("D 8, the views", "one capability page a line of design/capabilities.tsv, and the seven documents", set(v), VIEWS)
    for name, text in sorted(v.items()):
        top = " ".join([ln for ln in text.splitlines() if ln.strip()][:6])
        check("D 8, each view", f"{name} begins by saying it is generated", "generated" in top.lower(), repr(top[:300]))
        counts = [ln for ln in text.splitlines() if "not yet reviewed" in ln.lower() and numbers(ln)]
        # key.md also explains what "not yet reviewed" means, and may show a number there
        check("D 7, D 8, a link with no verdict yet", f"{name} says once how many of its links are not yet reviewed",
              len(counts) == 1 or name == "key.md" and counts, repr(counts))
        first = re.split(r"^##+ ", text, maxsplit=1, flags=re.M)[0].splitlines()[:12]
        check("D 8, each view links key.md in its first lines", name, name == "key.md" or any("](key.md" in ln for ln in first), repr(first))
        check("V1, D 8", f"{name} ends with its known issues as questions", bool(re.match(r"#+ .*(question|issue)", closing(text), re.I)),
              repr(closing(text)[:120]))


def test_sources(v):
    """Each source a permalink at its commit; every citation resolves there."""
    for name, text in sorted(v.items()):
        for repo, commit, path in sorted(set(GITHUB.findall(text))):
            ok = re.fullmatch(r"[0-9a-f]{40}", commit) and repo in K.REPOS and subprocess.run(
                ["git", "-C", K.REPOS[repo], "cat-file", "-e", f"{commit}:{K.dec(path)}"], capture_output=True).returncode == 0
            check("V1, D 8, a permalink at its commit", f"{name}: {repo} {commit[:12]} {path}: it resolves at that commit", bool(ok))
    for clause, name, what, key in (
            ("N1, D 9, its origin at a commit", "requirements.md", "the source Shopify's fit rests on", T.KEYS[T.S, "Order.totalPriceSet"]),
            ("D2, D 8, the terms' sources", "dictionary.md", "a term's source at a platform", T.KEYS[T.S, "Customer"]),
            ("D2, D 8, the terms' sources", "dictionary.md", "a term's source that is no platform's", T.CATALOG)):
        k = K.parse_key(key)
        url = f"https://github.com/Hamza-ye/{k['repo']}/blob/{k['commit']}/{k['path']}"
        check(clause, f"{name} links {what}", url in v.get(name, ""), url)
    k = K.parse_key(T.CATALOG)
    url = f"https://github.com/Hamza-ye/{k['repo']}/blob/{k['commit']}/{k['path']}"
    check("V1, D 10, a source's address", "dictionary.md links a key that names a line at that line, L273",
          bool(re.search(re.escape(url) + r"(\?plain=1)?#L273(?![\w-])", v.get("dictionary.md", ""))), url)
    for *_, path, at, _ in RELEASE:
        url = f"{WOO}{path}#{at}"
        check("V1, D 10, a source's address", "dictionary.md links a key of the WooCommerce release at its file and line, at the tag, in "
              "WooCommerce's public repository, a copy held here or not", bool(re.search(re.escape(url) + r"(?![\w-])", v.get("dictionary.md", ""))), url)


def test_requirements(v):
    text = v.get("requirements.md", "")
    secs = sections(text)
    for n in T.base_pilot()["needs"]:
        if n["kind"] != "need":
            continue
        check("N1, D 8, one entry a need", f"{n['id']}'s statement is there", n["id"] in text and bare(n["need"]) in bare(text))
        layer, degree = [x.strip() for x in n["shopify"].split("|")[:2]]
        for what, want in (("parent capability", n["capability"]), ("fit's layer", layer), ("fit's degree", degree),
                           ("variability", n["variability"])):
            check("N1, D 8, one entry a need", f"{n['id']}'s {what} is beside its id", any(n["id"] in s and want in s for s in secs), want)
    low = text.lower()
    same("N1, D 8, StRS's content headings", "each of the rest is kept", [h for h in STRS if h not in low], [])
    check("N1, D 8, StRS's content headings", "the rest say \"not in this extract\"", "not in this extract" in low)


def test_domain(p, v):
    text = v.get("domain.md", "")
    found = diagrams(text)
    er = [d for d in found if re.search(r"^\s*erDiagram", d, re.M)]
    st = [d for d in found if re.search(r"^\s*stateDiagram", d, re.M)]
    check("D1, D 8, domain.md", "it holds the entity diagram and the state diagram, as Mermaid text", bool(er) and bool(st))
    names = {r["id"]: r["state"] for r in p.rows["states"]}
    for rid in ("DRS-ORD-1", "DRS-ORD-4"):
        check("D1, D 8, the state diagram", f"it draws the state {names[rid]!r} ({rid})", any(names[rid] in d for d in st))
    check("D1, D 5", "a state row that is itself a move is not drawn as a state",
          bool(st) and not any(re.search(r"open\s*(→|->|to)\s*cancelled|DRS.ORD.3", d) for d in st))
    for e in ("DRE-ORD-1", "DRE-ORD-2", "DRE-ORD-3"):
        check("D1, D 8, the moves", f"{e} is listed", e in text)
    secs = sections(text)
    for n in T.base_pilot()["needs"]:
        if n["kind"] == "need":
            check("N5, D 8, the needs by variability", f"{n['id']} under `{n['variability']}`",
                  any(n["id"] in s and n["variability"] in s for s in secs))


def test_pages(v):
    page, small = v.get(PAGE_ORD, ""), v.get(PAGE_CAN, "")
    for name, text, title in ((PAGE_ORD, page, "Keep and follow the store's orders"), (PAGE_CAN, small, "Cancel an order")):
        check("C1, D 8", f"{name} gives the capability's name, as an ability", title in text)
        heads = [w for s in sections(text) for w in ("People", "Processes", "Information") if w in s.splitlines()[0]]
        same("C2, D 8", f"{name} has the three headings", heads, ["People", "Processes", "Information"])
    check("C1, D 8, its place in the map", "the page of CM-ORD-004 names its parent, CM-ORD-001", "CM-ORD-001" in small)
    for s in sections(small):
        for head, ids in (("People", {"DRA-ORD-1"}), ("Processes", {"DRS-ORD-2", "DRE-ORD-2"}), ("Information", {"DR-ORD-1"})):
            if head in s.splitlines()[0]:
                check("C2, D 8", f"{head} is filled from ids", ids <= set(T.ID.findall(s)), repr(s[:300]))
    own, apart = {"DN-ORD-1", "DN-ORD-3", "DN-ORD-6"}, {"DN-ORD-2", "DN-ORD-4"}
    sets = [set(T.ID.findall(s)) for s in sections(page)]
    check("C1, D 8, its needs", "the needs that name CM-ORD-001 are listed together, the others not among them",
          any(own <= x and not x & apart for x in sets), repr(sets))
    check("C1, D 8, the record's needs under other capabilities", "they are listed apart", any(apart <= x and not x & own for x in sets), repr(sets))
    check("C1, D 8, the other records that serve it", "the payment transaction, which has no need yet, is listed", "DR-PAY-1" in page)


def test_dictionary(v):
    text = v.get("dictionary.md", "")
    for t in TERMS:
        check("D2, D 8, the dictionary", f"{t['term']!r} and its definition are there", t["term"] in text and t["definition"] in text)
        for x in filter(None, t["synonyms"].split(" ;; ")):
            platform, word = x.split(": ")
            check("D2, D 8, synonyms by platform", f"{t['term']!r}: {word!r} beside {platform}",
                  any(word in s and platform in s.lower() for s in sections(text)))


def test_context_map(v):
    text = v.get("context-map.md", "")
    for what, x in (("a context", "Orders"), ("the other", "Customers"), ("the crossing's pattern", "Customer/Supplier Development"),
                    ("the field that crosses", "DRF-ORD-2")):
        check("D3, D 8, context-map.md", f"{what}: {x}", x in text)


def test_questions(v):
    """D 6: each of these raises a question, and the questions close the document they concern."""
    end = "\n".join(closing(t) for t in v.values())
    check("D2, D 6", "a row whose meanings differ raises one: DRF-ORD-1", "DRF-ORD-1" in end)
    check("D1, D 6", "a `not stated` end raises its question", "from which states can an order be deleted?" in closing(v.get("domain.md", "")))
    check("D1, D 6", "a `none:` target raises one: DRF-ORD-5", "DRF-ORD-5" in end)
    for n in T.base_pilot()["needs"]:
        if T.NOT_READ in n.values():
            check("N3, D 6", f"an unread cell raises one: {n['id']}", n["id"] in end)


def test_diagrams(p, v):
    """Every diagram parses by mermaid 13.0.0; and one that nothing parsed is no pass."""
    d = T.tmp()
    files = []
    for name, text in sorted(v.items()):
        for n, x in enumerate(diagrams(text)):
            files.append(os.path.join(d, f"{name}.{n}.mmd"))
            with open(files[-1], "w", encoding="utf-8") as f:
                f.write(x)
    r = subprocess.run(["node", PARSE, *files], capture_output=True, text=True, timeout=120)
    check("V1, D 8", "every diagram parses, a state's name with a bracket and a colon in it among them", bool(files) and r.returncode == 0,
          (r.stdout + r.stderr)[-500:])
    r = p.run("check", "--only", "V1", env={"MERMAID_DIR": T.tmp()})
    check("V1, D 10", "MUST FAIL: without the mermaid package", r.code == 1 and r.last == {"V1": "fail"}, r.tail())


def test_rebuild(p, v):
    """`write` gives the same bytes from the same tables; `verify` fails where a view differs, and writes nothing."""
    before = T.tree(p.dir)
    r = verify(p)
    same("V1, D 8, verify", f"the views as written: exit 0 ({r.tail() if r.code else ''})", r.code, 0)
    same("V1, D 8, verify", "it writes nothing", T.tree(p.dir), before)
    q = p.copy()
    r = write(q)
    same("V1, D 8", f"written again, from a copy in another folder: byte for byte the same ({r.tail() if r.code else ''})", views(q), v)
    for name in sorted(VIEWS):
        f = os.path.join(q.dir, "views", name)
        if not os.path.isfile(f):
            continue
        with open(f, "a", encoding="utf-8") as fh:
            fh.write("\n")
        r = verify(q)
        check("V1, D 8, verify", f"MUST FAIL: one line added to {name}: exit 1, and the view is named", r.code == 1 and name in r.out, r.tail())
        with open(f, "w", encoding="utf-8") as fh:
            fh.write(v[name])
    r = p.run("check", "--only", "V1")
    check("V1, D 9", "the views as written: must pass", r.code == 0 and r.last == {"V1": "pass"}, r.tail())
    os.remove(os.path.join(q.dir, "views", "requirements.md"))
    same("V1, D 8, verify", "MUST FAIL: a view that is missing", verify(q).code, 1)
    r = q.run("check", "--only", "V1")
    check("V1, D 9", "MUST FAIL: the check, with a view missing", r.code == 1 and r.last == {"V1": "fail"}, r.tail())
    q = p.copy()
    q.edit("moves", "DRE-ORD-3", question="who may delete an order?")
    same("V1, D 8, verify", "MUST FAIL: a table changed since the views were written", verify(q).code, 1)
    q = p.copy()
    q.edit_model("DRF-ORD-1", evidence=T.entry(T.S, "Order.totalPriceSet").replace("b22c71ed1065", "000000000000"))
    q.run("compute")
    write(q)
    check("V1, D 9", "MUST FAIL: a citation that doesn't resolve at its commit", q.run("check", "--only", "V1").last.get("V1") == "fail")
    q = p.copy()
    shutil.rmtree(os.path.join(q.dir, "views"))
    T.not_tested(q, "V1", "V1, D 10", "views/ is absent")
    q = p.copy()                                 # the whole folder rebuilt, one document without its questions
    f = os.path.join(q.dir, "views", "dictionary.md")
    if closing(v.get("dictionary.md", "")):
        with open(f, "w", encoding="utf-8") as fh:
            fh.write(v["dictionary.md"].replace(closing(v["dictionary.md"]), ""))
        check("V1, D 9", "MUST FAIL: a document that doesn't end in its questions",
              q.run("check", "--only", "V1").last.get("V1") == "fail")


def test_marks(p):
    """D 7, D 8: what rests on a link that changed since its verdict is marked, apart from a link never reviewed."""
    link = ("DN-ORD-1", T.TOTAL, "fit")
    texts = {}
    for state, kv in (("valid", {}), ("changed", {"standing": "suspect", "parent_version": "0" * 64}),
                      ("not reviewed", {"standing": "suspect", "by": "", "date": ""})):
        q = p.copy()
        T.all_valid(q)
        q.edit("links", lambda x: (x["child"], x["parent"], x["rule"]) == link, **kv)
        r = write(q)
        texts[state] = views(q).get("requirements.md", "") if r.code == 0 else ""
    check("D 8, marks", "requirements.md is written with a link valid, changed, and not reviewed", all(texts.values()))
    check("D 8, marks what rests on a link that changed since its verdict", "DN-ORD-1's Shopify link: the text differs from the valid one's",
          texts["changed"] != texts["valid"])
    check("D 7, not yet reviewed, apart from one that changed", "the two read differently", texts["changed"] != texts["not reviewed"])
    line = [ln for ln in texts["not reviewed"].splitlines() if "not yet reviewed" in ln.lower() and numbers(ln)]
    check("D 8, how many of its links are not yet reviewed", "one is, so the count is 1", len(line) == 1 and "1" in numbers(line[0]), repr(line))


SHAPES = {"DRF-ORD-2": 'Shopify: "one customer", or none; Salla: one (DR-CUS-1)', "DRF-ORD-5": "one channel, a list on the oldest orders",
          "DRF-PAY-1": "one order for each transaction"}


def test_shapes():
    """D 8, domain.md: each relation with what its `shape` says beside it."""
    m = T.base_model()
    for r in m["fields"]:
        r["shape"] = SHAPES.get(r["id"], r["shape"])
    p = T.Pilot(m)
    p.run("compute")
    r = write(p)
    text = views(p).get("domain.md", "")
    for rid, shape in SHAPES.items():
        check("D1, D 8, the entity diagram", f"{rid}'s shape is beside it, whole, on one line with its id: {shape}" +
              (", though no record holds what it points to" if rid == "DRF-ORD-5" else ""),
              any(rid in ln and shape in ln for ln in text.splitlines()), r.tail())
    check("D1, D 8, the entity diagram", "no sentence says that the model states no cardinality", bool(text) and not re.search(
        r"\bno cardinalit|model (?:does not|doesn't) (?:state|give|hold|say)[^.\n]*cardinalit", text, re.I),
          repr([ln for ln in text.splitlines() if "cardinalit" in ln.lower()]))
    r = p.run("check", "--only", "V1")
    check("V1, D 8", "the shapes shown, a quote, a colon and a semicolon in one, and every diagram still parses",
          all(s in text for s in SHAPES.values()) and r.last == {"V1": "pass"}, r.tail())


def other_records(text):
    """The `DR-` ids under the heading that lists the other records, those under a heading of its own among them."""
    m = re.search(r"^(#+) [^\n]*other records[^\n]*\n(.*?)(?=^(?!\1#)#+ |\Z)", text, re.M | re.S | re.I)
    return records_in(m[2]) if m else None


def records_in(text):
    return {i for i in T.ID.findall(text) if i.startswith("DR-")}


def test_other_records():
    """D 8, the capability page: the other records that serve it and aren't restated, by their cap_ids or by a fit of its
    needs; and a heading its needs' rows leave empty names them.
    Question: is "a fit of its needs" Shopify's cell alone? Answer taken: every platform's cell; D 3 calls each one a cell of
    the fit, and lets another platform's name a row elsewhere in the model."""
    m, b = T.base_model(), T.base_pilot()
    for hub, words, caps in (("SHP", "the parcel", "CM-PAY-020"), ("RET", "the return", "CM-PAY-020"), ("INV", "the invoice", "CM-ORD-004"),
                             ("OTH", "the receipt", "CM-PAY-020")):
        m["records"].append(T.row("records", f"DR-{hub}-1", words, cap_ids=caps))
    m["fields"] += [T.row("fields", "DRF-SHP-1", "why the parcel was stopped", [(T.S, "Order.tags")], kind="value"),
                    T.row("fields", "DRF-RET-1", "why it came back", [("salla", T.SA_TOTAL)], kind="value"),
                    T.row("fields", "DRF-OTH-1", "what the receipt says", [("salla", T.SA_TOTAL)], kind="value")]
    for n in b["needs"]:
        if n["id"] == "DN-ORD-4":            # the one need of CM-ORD-004; the customer, named by Zid's cell, is restated
            n.update(shopify="core | partial | DRF-ORD-4, DRF-SHP-1", salla="core | partial | DRF-RET-1", zid="core | partial | DRF-CUS-1")
        if n["id"] == "DN-ORD-1":            # a need of another capability
            n["salla"] = "core | full | DRF-ORD-1, DRF-OTH-1"
    want = {"DR-SHP-1", "DR-RET-1", "DR-INV-1"}
    p = T.Pilot(m, b)
    p.run("compute")
    r = write(p)
    same("C1, D 8, the other records that serve it", "those whose cap_ids hold it (DR-INV-1), and those whose rows Shopify's cell (DR-SHP-1) or "
         f"another platform's (DR-RET-1: a question) names in a fit of its needs; no record restated, and none for another capability's need ({r.tail() if r.code else 'exit 0'})",
         other_records(views(p).get(PAGE_CAN, "")), want)

    p.edit("rows", lambda x: x["id"] in ("DRA-ORD-1", "DRS-ORD-2", "DRS-ORD-3", "DRE-ORD-2"), need="DN-ORD-1")
    p.run("compute")
    write(p)
    page = sections(views(p).get(PAGE_CAN, ""))
    r = p.run("check", "--only", "C2")
    for head in ("People", "Processes"):
        text = next((s for s in page if head in s.splitlines()[0]), "\n").partition("\n")[2]
        check("C2, D 8, a heading left empty", f"{head}: it says so, and names the other records that serve the capability, none beside them",
              bool(re.search(r"\b(no|none|nothing|empty)\b", text, re.I)) and want <= records_in(text)
              and not records_in(text) & {"DR-OTH-1", "DR-PAY-1", "DR-CUS-1"} and r.last == {"C2": "pass"}, repr(text) + "; " + r.tail())
    asked = closing(views(p).get(PAGE_CAN, "")).splitlines()
    no_other = T.Pilot(tables=T.base_pilot())                  # the same rows moved, where no other record serves CM-ORD-004
    no_other.edit("rows", lambda x: x["id"] in ("DRA-ORD-1", "DRS-ORD-2", "DRS-ORD-3", "DRE-ORD-2"), need="DN-ORD-1")
    no_other.run("compute")
    write(no_other)
    alone = closing(views(no_other).get(PAGE_CAN, "")).splitlines()
    for head in ("People", "Processes"):
        check("C2, D 8, a heading left empty, and its closing question", f"{head}: it asks which rows of the other records that serve the "
              "capability, each named, are this capability's", any(head in ln and want <= records_in(ln) and "?" in ln and re.search(r"\bwhich\b", ln, re.I)
                                                                   for ln in asked), repr(asked))
        check("C2, D 8, a heading left empty, and its closing question", f"{head}: where no other record serves it, it asks whether the model "
              "has a hole", any(head in ln and "?" in ln and "hole" in ln for ln in alone), repr(alone))
    check("C2, D 8, a heading left empty, and its closing question", "it asks of a hole only where no other record serves the capability",
          bool(asked) and not any("hole" in ln for ln in asked), repr(asked))


# --- fit.md, check-again.md, key.md; what a source shows; a row's name; the marks (D 8) ---------------------------------

LIST_ITEM = "Order.tags"                        # in RICH, the item whose key shows an absence, and nothing else
GIFT, GIFT_NOTE = "the gift message", "(held in two places)"
SHIPPED, SHIPPED_NOTE, DELIVERY = "an order is shipped", "(one message a parcel)", "sent again until it is answered, in no order"
PLATFORM = {"shopify": "Shopify", "salla": "Salla", "zid": "Zid", "woocommerce": "WooCommerce", "bigcommerce": "BigCommerce"}
ABSENT = re.compile(r"absent from (?:its|a|the) complete list", re.I)
CHANGED = re.compile(r"changed since", re.I)
SALLA_STATUS = "GET /orders/{order_id} OrderDetails.status"
# RICH, by hand: what rests on DRF-ORD-1, nearest first; what lies further is DN-ORD-4, DRF-ORD-23 and DRF-ORD-24
NEAR = {"DN-ORD-1": 1, "DRR-ORD-1": 1, "DN-ORD-3": 2, "DRF-ORD-22": 2}
FURTHER = {"DN-ORD-4", "DRF-ORD-23", "DRF-ORD-24"}


def rich():
    """BASE, with: a row Shopify's complete list shows absent, Salla holds by two items and Zid in an instance, whose
    meanings conflict; an event only Salla sends, with its delivery terms; a chain of rows that name one another, four
    steps long; a second decision; and a record restated with no need, on which nothing rests."""
    m, b = T.base_model(), T.base_pilot()
    gift = T.row("fields", "DRF-ORD-20", f"{GIFT} {GIFT_NOTE}", [("salla", T.SA_TOTAL), ("salla", SALLA_STATUS), ("zid", T.HELD_ZID)],
                 kind="value", meanings="conflict", status="disputed")
    gift.update(shopify=f"{LIST_ITEM} | absent from a complete list at its commit", salla=f"{T.SA_TOTAL} ; {SALLA_STATUS} | {T.LISTED}",
                zid=f"{T.HELD_ZID} | seen in an instance", bigcommerce="the item looked for | absent from a complete list at its commit",
                evidence=gift["evidence"] + " ;; " + T.entry(T.S, LIST_ITEM))
    shipped = T.row("events", "DRE-ORD-20", f"{SHIPPED} {SHIPPED_NOTE}", [("salla", "partner@en order.created")], delivery_terms=DELIVERY)
    m["fields"] += [gift] + [T.row("fields", f"DRF-ORD-{n}", words, [(T.S, "Order.note")], kind="value", shape=f"as {other} has it")
                             for n, words, other in ((22, "the taxes", "DRR-ORD-1"), (23, "the taxes of a part", "DRF-ORD-22"),
                                                     (24, "the taxes given back", "DRF-ORD-22"))]
    m["events"].append(shipped)
    m["records"].append(T.row("records", "DR-SOL-1", "the record that stands alone", [(T.S, "Order")], cap_ids="CM-CUS-001"))
    for r in m["extensions"]:                    # Shopify's cell for DN-ORD-6 names it: its one key shows an absence
        r.update(shopify=f"{LIST_ITEM} | absent from a complete list at its commit", evidence=T.entry(T.S, LIST_ITEM))
    b["needs"].append(T.need("DN-SOL-1", "what stands alone", kind="outside the class", reason="a model the class doesn't have"))
    b["rows"] = [dict(r, need="DN-ORD-3") if r["id"] == "DRR-ORD-1" else r for r in b["rows"]]
    b["rows"] += T.rows_of("DN-ORD-3", "DRF-ORD-20", "DRE-ORD-20") + T.rows_of("DN-ORD-4", "DRF-ORD-22", "DRF-ORD-23", "DRF-ORD-24")
    b["rows"] += T.rows_of("DN-SOL-1", "DR-SOL-1")
    b["decision-2"] = T.decision(affects=("DN-ORD-2",))
    b["terms"] = TERMS
    return T.Pilot(m, b)


def entries(text):
    """{id: its entry}: from the heading (a `#` line) that names it first to the next heading of its level or a higher one.
    The entries' ids, in the document's order."""
    heads, out = [(m.start(), len(m[1]), m[2]) for m in re.finditer(r"^(#{1,6}) (.*)$", text, re.M)], collections.OrderedDict()
    for n, (at, level, words) in enumerate(heads):
        found = T.ID.search(words)
        if found:
            out.setdefault(found[0], text[at:next((a for a, lv, _ in heads[n + 1:] if lv <= level), len(text))])
    return out


def item(text, rid):
    """The first list item, table row or heading that gives a row, with what is indented under it; "" where none does."""
    lines = text.splitlines()
    for n, ln in enumerate(lines):
        if re.search(rf"(?<![\w-]){rid}(?![\w-])", ln):
            deep = len(ln) - len(ln.lstrip())
            end = next((k for k in range(n + 1, len(lines)) if lines[k].strip() and len(lines[k]) - len(lines[k].lstrip()) <= deep), len(lines))
            return "\n".join(lines[n:end])
    return ""


def by_platform(block):
    """{platform: [what the block says of it]}: from its name to the next platform's, and the clause its name stands in."""
    names = list(re.finditer(r"\b(" + "|".join(PLATFORM.values()) + r")\b", block))
    out = collections.defaultdict(list)
    for n, m in enumerate(names):
        own = block[m.start():names[n + 1].start() if n + 1 < len(names) else len(block)]
        start = max(block.rfind(c, 0, m.start()) for c in (";", "\n")) + 1
        clause = re.split(r"[;\n]", block[start:])[0]
        out[m[1]].append((own, clause))
    return out


def test_a_source(where, block, rid, want, all_five):
    """D 8, "A source says what it shows": each platform once, with its items, and how the model holds them.
    want: {platform: (`held`, `absent` or `not held`, its items)}; Zid's is held as seen in an instance, which D doesn't word."""
    clause, got = "D 8, a source says what it shows", by_platform(block)
    for q, (how, items) in want.items():
        said = got.get(q, [])
        if not all_five and (q == "Shopify" or not said and how != "held"):
            continue                             # fit.md is asked for the platforms that hold the row, and may say first that Shopify doesn't
        check(clause, f"{where}, {rid}: {q} stands once", len(said) == 1, repr(block[:900]))
        if len(said) != 1:
            continue
        own, near = said[0]
        check(clause, f"{where}, {rid}: {q} with its items {items}", all(i in own for i in items), repr(own))
        states = {"held": re.compile(r"\bstated\b|\bseen in an instance\b"), "absent": ABSENT, "not held": re.compile(r"\bnot held\b")}
        check(clause, f"{where}, {rid}: {q} is {how}", bool(states[how].search(own) or states[how].search(near)), repr((own, near)))
        check(clause, f"{where}, {rid}: {q} is nothing else", not any(x.search(own) for h, x in states.items() if h != how), repr(own))


HELD_GIFT = {"Shopify": ("absent", [LIST_ITEM]), "Salla": ("held", [T.SA_TOTAL, SALLA_STATUS]), "Zid": ("held", [T.HELD_ZID]),
             "WooCommerce": ("not held", []), "BigCommerce": ("absent", [])}
HELD_SHIPPED = {"Salla": ("held", ["partner@en order.created"]), "Shopify": ("not held", []), "Zid": ("not held", []),
                "WooCommerce": ("not held", []), "BigCommerce": ("not held", [])}


def before_dependents(entry):
    """An entry of check-again.md up to the first thing that rests on the row: where its sources stand."""
    out = entry.splitlines()[:1]
    for ln in entry.splitlines()[1:]:
        if T.ID.search(ln):
            break
        out.append(ln)
    return "\n".join(out)


def test_what_a_source_shows(v):
    requirements_, fits, again = v.get("requirements.md", ""), entries(v.get("fit.md", "")), entries(v.get("check-again.md", ""))
    under = entries(requirements_).get("DN-ORD-3", "")
    for rid, want, words in (("DRF-ORD-20", HELD_GIFT, "conflict"), ("DRE-ORD-20", HELD_SHIPPED, DELIVERY)):
        for where, block, all_five in (("requirements.md", item(under, rid), True), ("check-again.md", before_dependents(again.get(rid, "")), True),
                                       ("fit.md", item(fits.get("DN-ORD-3", ""), rid), False)):
            test_a_source(where, block, rid, want, all_five)
            check("D 8, meanings and delivery terms beside the row", f"{where}, {rid}: {words!r}", words in block, repr(block))
    for where, block in (("requirements.md", item(entries(requirements_).get("DN-ORD-1", ""), "DRF-ORD-1")),
                         ("check-again.md", before_dependents(again.get("DRF-ORD-1", "")))):
        check("D 8, meanings and delivery terms beside the row", f"{where}, DRF-ORD-1: its meanings differ", "differ" in block, repr(block))
    for where, block in (("requirements.md", item(under, "DRE-ORD-1")), ("check-again.md", before_dependents(again.get("DRE-ORD-1", "")))):
        check("D 8, meanings and delivery terms beside the row", f"{where}, DRE-ORD-1, whose meanings are the same: nothing of the kind",
              bool(block) and not re.search(r"\bdiffer|conflict|deliver", block), repr(block))
    seen = collections.Counter()
    for name, text in sorted(v.items()):
        for ln in text.splitlines():
            if f"`{LIST_ITEM}`" in ln:
                seen[name] += 1
                check("D 8, an absence's key is never a source of the thing", f"{name}: the line says it is absent", bool(ABSENT.search(ln)), repr(ln))
    same("D 8, an absence's key is never a source of the thing", "the pages that show one: the fit of DN-ORD-6, whose row Shopify lacks, among them",
         {PAGE_ORD, "requirements.md", "fit.md", "check-again.md"} - set(seen), set())


def test_names(v):
    """A row's name: without its bracketed note in tables, diagrams and lists, in full where the row is described."""
    clause, again = "D 8, a row's name", entries(v.get("check-again.md", ""))
    for rid, words, note in (("DRF-ORD-20", GIFT, GIFT_NOTE), ("DRE-ORD-20", SHIPPED, SHIPPED_NOTE)):
        check(clause, f"check-again.md, {rid}'s own entry: in full", f"{words} {note}" in before_dependents(again.get(rid, "")), repr(again.get(rid, "")[:300]))
        ln = next((x for x in again.get("DR-ORD-1", "").splitlines() if rid in x), "")
        check(clause, f"check-again.md, {rid} in the record's list: without its note", words in ln and note not in ln, repr(ln))
        ln = item(entries(v.get("fit.md", "")).get("DN-ORD-3", ""), rid)
        check(clause, f"fit.md, {rid} in its need's list: without its note", words in ln and note not in ln, repr(ln))
    people = next((s for s in sections(v.get(PAGE_ORD, "")) if "Processes" in s.splitlines()[0]), "")
    check(clause, f"{PAGE_ORD}, Processes: without its note", SHIPPED in people and SHIPPED_NOTE not in people, repr(people))
    for name, text in sorted(v.items()):
        rows = [ln for ln in text.splitlines() if ln.startswith("|")]
        check(clause, f"{name}: no table and no diagram holds a note", not any(x in y for x in (GIFT_NOTE, SHIPPED_NOTE) for y in rows + diagrams(text)))


def test_noted_state():
    """The same, for a state: in the state diagram and the table of moves, where its name is drawn."""
    p = T.Pilot()
    p.edit_model("DRS-ORD-1", state="open (until it is paid)")
    p.edit_model("DRE-ORD-1", transition="an order is placed (by anyone)")
    p.run("compute")
    write(p)
    text = views(p).get("domain.md", "")
    drawn, rows = "\n".join(diagrams(text)), "\n".join(ln for ln in text.splitlines() if ln.startswith("|"))
    check("D 8, a row's name", "domain.md, the state diagram and the moves' table: a state and an event without their notes",
          '"open"' in drawn and "an order is placed" in rows and "DRS-ORD-1, open" in rows.replace("**", "")
          and not re.search(r"until it is paid|by anyone", drawn + rows), drawn + rows)


# --- fit.md

def number_at(text, layer, degree):
    """The numbers a line, or a cell of a table whose columns are the degrees, gives for one layer and degree."""
    words = {"full": r"\b(?:in )?full\b", "partial": r"\b(?:partial|in part)\b", "none": r"\bnone\b"}[degree]
    out, head = [], []
    for ln in text.splitlines():
        cut = [x.strip(" *`") for x in ln.strip().strip("|").split("|")] if ln.startswith("|") else []
        if cut and not numbers(ln):
            head = head if set(ln) <= set("|-: ") else cut
        elif cut and cut[0].lower() == layer and any(re.fullmatch(words, h, re.I) for h in head[1:]):
            out += [int(c) for h, c in zip(head, cut) if re.fullmatch(words, h, re.I) and c.isdigit()]
        elif re.search(rf"\b{layer}\b", ln, re.I) and re.search(words, re.sub(rf"\b{layer}\b", "", ln, count=1, flags=re.I), re.I):
            out += map(int, numbers(ln))
    return out


def test_fit(v):
    """RICH: what stands in a need's entry."""
    text = v.get("fit.md", "")
    got = entries(text)
    same("D 8, fit.md, those met least first", "RICH, every need and nothing else: one buildable, one in part, the rest in full by core", list(got),
         ["DN-ORD-6", "DN-ORD-4", "DN-CUS-1", "DN-ORD-1", "DN-ORD-2", "DN-ORD-3"])
    for n in T.base_pilot()["needs"]:
        if n["kind"] == "need":
            layer, degree = n["shopify"].split(" | ")[:2]
            x = got.get(n["id"], "")
            check("D 8, fit.md, an entry", f"{n['id']}: its statement, the layer and the degree", bare(n["need"]) in bare(x) and layer in x and degree in x, repr(x[:400]))
    for nid, words in (("DN-ORD-1", "the order's total"), ("DN-ORD-2", "the customer who placed the order"), ("DN-ORD-3", "the order"), ("DN-ORD-4", "why the order was cancelled")):
        check("D 8, fit.md, the rows that meet it, by name", f"{nid}: {words}", words in got.get(nid, ""), repr(got.get(nid, "")[:600]))
    gone = item(got.get("DN-ORD-6", ""), "DRT-ORD-1")
    check("D 8, fit.md, the rows under it that Shopify doesn't hold", "DN-ORD-6: a row no platform holds is named, and none is said to hold it",
          "the hours in which the store takes orders" in gone and not re.search(r"\bstated\b", gone), repr(gone))
    for nid, rid in (("DN-ORD-3", "DRF-ORD-3"), ("DN-ORD-3", "DRR-ORD-1"), ("DN-ORD-4", "DRA-ORD-1")):
        check("D 8, fit.md, the rows under it that Shopify doesn't hold", f"{nid}: {rid}, which Shopify holds and its cell doesn't name, is not there",
              bool(got.get(nid)) and rid not in T.ID.findall(got[nid]), repr(got.get(nid, "")[:900]))
    s = T.search("DN-ORD-4")
    x = got.get("DN-ORD-4", "")
    for what, words in (("route", s["route"]), ("read", s["read"]), ("found", s["found"]), *(("phrasing", w) for w in s["phrasings"].split(" ;; "))):
        check("D 8, fit.md, how Shopify was searched", f"DN-ORD-4: its {what}, {words!r}", words in x, repr(x))
    no_search = re.compile(r"\bno search\b", re.I)
    check("D 8, fit.md, how Shopify was searched", "DN-ORD-4, searched, isn't said to have no search", bool(x) and not no_search.search(x))
    check("D 8, fit.md, how Shopify was searched", "DN-ORD-1, with none recorded, says so", bool(no_search.search(got.get("DN-ORD-1", ""))), repr(got.get("DN-ORD-1", "")))


def test_fit_order():
    """LADDER of method/test_needs_model.py, a need at every layer and degree: the order, the numbers, who meets the rest.
    Question: where do the needs met at no degree by `buildable` stand? Answer taken: after those at layer none, before those met in
    part; the degree comes first, then the layer, core last; then the id."""
    m, b = T.ladder()
    p = T.Pilot(m, b)
    p.run("compute")
    r = write(p)
    text = views(p).get("fit.md", "")
    got = entries(text)
    want = [f"DN-ORD-{n}" for n in (8, 9, 12, 15, 7, 10, 14, 6, 5, 4, 11, 13, 16, 3, 2, 1)]
    same("D 8, fit.md, those met least first", f"none, in part, in full; from no layer to core; then by id ({r.tail() if r.code else 'exit 0'})", list(got), want)
    top = text[:text.find(next(iter(got.values())))] if got else text
    count = collections.Counter(tuple(x.strip() for x in sh.split("|")) for _, sh, *_ in T.LADDER)
    for (layer, degree), n in sorted(count.items()):
        check("D 8, fit.md, the number of needs at each layer and degree", f"before the needs, {layer} | {degree}: {n}", n in number_at(top, layer, degree), repr(top))
    for nid, words in (("DN-ORD-13", ["the rest of case 13", "Salla", "the thing of case 13"]), ("DN-ORD-14", ["Salla", "the first half", "the second half"]),
                       ("DN-ORD-15", ["Salla", "the first half", "Zid", "the second half"])):
        x = got.get(nid, "")
        check("D 8, fit.md, what is unmet and which platform meets it", f"{nid}: {words}", all(w in x for w in words), repr(x))
    for nid, q, half in (("DN-ORD-15", "Salla", "the first half"), ("DN-ORD-15", "Zid", "the second half")):
        check("D 8, fit.md, what is unmet and which platform meets it", f"{nid}: {half} beside {q}",
              any(q in ln and half in ln for ln in got.get(nid, "").splitlines()), repr(got.get(nid, "")))
    for n in sorted(T.UNSEARCHED):
        check("D 8, fit.md, how Shopify was searched", f"{n}, not met in full and with no search recorded, says so",
              bool(re.search(r"\bno search\b", got.get(n, ""), re.I)), repr(got.get(n, "")))


def test_fit_judged(p):
    """Whether a reviewer has judged the fit, read without the marks beside its links."""
    q = p.copy()
    T.all_valid(q)
    new = {"standing": "suspect", "by": "", "date": ""}
    for nid, kv in (("DN-ORD-2", new), ("DN-ORD-3", dict(standing="invalid")), ("DN-CUS-1", dict(standing="suspect", parent_version="0" * 64))):
        first = []                               # one link of each need's fit: the rest stay valid
        q.edit("links", lambda x: (x["child"], x["rule"]) == (nid, "fit") and not first and not first.append(1), **kv)
    write(q)
    got = entries(views(q).get("fit.md", ""))
    clause = "D 8, fit.md, whether a reviewer has judged the fit"
    says = lambda nid: " / ".join(ln for ln in re.sub(r"\*\*\([^()]*\)\*\*", "", got.get(nid, "")).splitlines()   # noqa: E731
                                  if re.search(r"\b(?:valid|invalid|judged|reviewed|unjudged)\b", ln, re.I))
    invalid = re.compile(r"\binvalid\b", re.I)
    waits = re.compile(r"(?:\bnot|n't|\bno|\bnone|\bnobody|\bnever)\b[^.;/]*\b(?:judged|reviewed|verdict)\b|\bunjudged\b", re.I)
    for nid, want in (("DN-ORD-1", "valid"), ("DN-ORD-2", "not judged"), ("DN-ORD-3", "invalid"), ("DN-CUS-1", "not judged")):
        x = says(nid)
        kind = "invalid" if invalid.search(x) else "not judged" if waits.search(x) else "valid" if re.search(r"\bvalid\b", x, re.I) else "nothing"
        ok = kind == want or nid == "DN-CUS-1" and kind == "nothing" and CHANGED.search(got.get(nid, ""))
        check(clause, f"{nid}: {want}" + (" (its one link changed since its verdict)" if nid == "DN-CUS-1" else ""), ok, f"{kind}: {x!r}")
    q = p.copy()                                 # DN-ORD-6, its one link taken away: none is not all
    T.all_valid(q)
    q.write("links", [x for x in q.read("links") if (x["child"], x["rule"]) != ("DN-ORD-6", "fit")])
    write(q)
    x = entries(views(q).get("fit.md", "")).get("DN-ORD-6", "")
    check(clause, "DN-ORD-6, with no fit link: it isn't said that all are valid", bool(x) and not re.search(r"\ball\b[^.;\n]*\bvalid\b", x, re.I), repr(x))


# --- check-again.md

def distances(p, start):
    """{id: its distance}, from parent to child, over links.tsv."""
    below, out, todo = collections.defaultdict(set), {start: 0}, [start]
    for x in p.read("links"):
        below[x["parent"]].add(x["child"])
    for at in todo:
        for c in below[at]:
            if c not in out:
                out[c] = out[at] + 1
                todo.append(c)
    return out


def dependents(entry):
    """An entry without its sources and its lines on decisions: what rests on the row."""
    body = entry[len(before_dependents(entry)):]
    return "\n".join(ln for ln in body.splitlines() if not re.search(r"\bdecision-\d", ln))


def lines_of(entry, i):
    return [ln for ln in entry.splitlines() if re.search(rf"(?<![\w-]){i}(?![\w-])", ln)]


def first(text, i):
    m = re.search(rf"(?<![\w-]){i}(?![\w-])", text)
    return m.start() if m else -1


def test_check_again(p, v):
    text = v.get("check-again.md", "")
    got, clause = entries(text), "D 8, check-again.md"
    top = text[:text.find(next(iter(got.values())))].lower() if got else text.lower()
    at = [top.find(w) for w in ("source", "nearest", "still right")]
    check(f"{clause}, the rule", "before the first entry: the source first, what rests on the row nearest first, and where to stop", -1 not in at
          and at[0] < at[1], repr(top))
    placed = {r["id"]: r["need"] for r in p.read("rows")}
    needs = {n["id"] for n in p.read("needs") if n["kind"] == "need"}
    want = {i for i, n in placed.items() if n in needs} | {"DR-ORD-1", "DR-CUS-1", "DR-SOL-1"}
    same(clause, "an entry for each row that serves a need, and for each record restated; none for DRF-ORD-6, DRF-PAY-1", set(got), want)
    kinds = re.compile(r"(DN|DR[A-Z]?)-")
    for i, x in got.items():
        far = {c: d for c, d in distances(p, i).items() if d and kinds.match(c)}
        rest = dependents(x)
        near = sorted((c for c, d in far.items() if d <= 2), key=lambda c: first(rest, c))
        missing = [c for c in near if first(rest, c) < 0]
        check(f"{clause}, two steps", f"{i}: every need and row within two steps is there", not missing, repr(missing))
        order = [far[c] for c in near if c not in missing]
        check(f"{clause}, nearest first", f"{i}: those one step away come before those two away", order == sorted(order), repr([(c, far[c]) for c in near]))
    x = got.get("DRF-ORD-1", "")
    rest = dependents(x)
    for c, d in NEAR.items():
        body = "\n".join(ln for ln in x.splitlines()[1:] if "decision-" not in ln)          # the number may stand in a line above
        before = [int(n) for ln in body[:max(first(body, c), 0)].splitlines() for n in numbers(ln)]
        check(f"{clause}, numbered by distance", f"DRF-ORD-1: {c} is numbered {d}", bool(before) and before[-1] == d, repr(rest))
    more = [ln for ln in x.splitlines() if "impact DRF-ORD-1" in ln]
    check(f"{clause}, two steps", "DRF-ORD-1: what lies further is counted, 3, with the command that lists it", any("3" in numbers(ln) for ln in more), repr(more))
    check(f"{clause}, two steps", "DRF-ORD-1: and isn't listed", bool(x) and not FURTHER & set(T.ID.findall(rest)), repr(rest))
    for a, c, words, why in (("DRF-ORD-1", "DN-ORD-1", r"serv", "serves"), ("DRF-ORD-1", "DRR-ORD-1", r"\bnam", "names"), ("DRF-ORD-1", "DRF-ORD-22", r"\bnam", "names"),
                             ("DR-ORD-1", "DRF-PAY-1", r"point|relat", "target")):
        check(f"{clause}, the link in words", f"{a}: {c} by `{why}`", any(re.search(words, ln, re.I) for ln in lines_of(dependents(got.get(a, "")), c)),
              repr(lines_of(got.get(a, ""), c)))
    for c, by in (("DN-ORD-3", "DRR-ORD-1"), ("DRF-ORD-22", "DRR-ORD-1")):
        check(f"{clause}, the link that leads there", f"DRF-ORD-1: {c}, two steps away, by {by}", any(by in ln for ln in lines_of(rest, c)), repr(lines_of(rest, c)))
    un_named = re.compile(r"(?:\bnot|n't)\b[^.;]*\bname", re.I)
    for a, c, named in (("DRF-ORD-1", "DN-ORD-1", True), ("DR-CUS-1", "DN-CUS-1", True), ("DRR-ORD-1", "DN-ORD-3", False), ("DRA-ORD-1", "DN-ORD-4", False)):
        said = item(dependents(got.get(a, "")), c)
        check(f"{clause}, a need's fit", f"{a}: {c}'s fit at Shopify " + ("names the row, and is checked with it" if named else "doesn't name the row"),
              bool(re.search(r"\bfit\b", said)) and bool(un_named.search(said)) != named and (not named or "check" in said), repr(said))
    for a, d, path in (("DRF-ORD-1", "decision-1", ["DN-ORD-1"]), ("DRF-ORD-3", "decision-1", []), ("DR-ORD-1", "decision-1", ["DRF-ORD-3"]),
                       ("DR-CUS-1", "decision-2", ["DRF-ORD-2", "DN-ORD-2"]), ("DRF-ORD-1", "decision-2", None), ("DRF-ORD-2", "decision-1", None),
                       ("DR-SOL-1", "decision-1", None), ("DR-SOL-1", "decision-2", None)):
        found = lines_of(got.get(a, ""), d)
        ln = found[0] if len(found) == 1 else ""
        not_reached = bool(re.search(r"(?:\bnot|n't|\bnever|\bno)\b[^.;]*\breach|\bunreached", ln, re.I))
        if path is None:
            check(f"{clause}, each decision", f"{a}: {d} isn't reached", not_reached, repr(found))
        else:
            check(f"{clause}, each decision", f"{a}: {d} is reached, by its shortest path {' > '.join([a, *path, d])}", bool(ln) and not not_reached
                  and [i for i in dict.fromkeys(T.ID.findall(ln)) if i not in (a, d)] == path, repr(found))
    alone = got.get("DR-SOL-1", "")
    check(f"{clause}, nothing rests on it", "DR-SOL-1: it says so, and lists nothing", any(re.search(r"\b(?:nothing|no|none)\b", ln, re.I) for ln in alone.splitlines()[1:] if "decision-" not in ln)
          and not [i for i in T.ID.findall(alone) if i not in ("DR-SOL-1", "decision-1", "decision-2")], repr(alone))


# --- the marks, and key.md

def test_marks_everywhere(p):
    """Each link changed since its verdict, one at a time: the mark stands on every page that shows it, beside what rests on it."""
    clean = p.copy()
    T.all_valid(clean)
    write(clean)
    v = views(clean)
    same("D 8, a mark wherever the thing it marks is shown", "every link valid: no page but key.md holds a mark",
         [n for n, text in v.items() if n != "key.md" and CHANGED.search(text)], [])
    at_salla = T.name(T.KEYS["salla", T.SA_TOTAL])
    marked = {}
    for link, where in (
            (("DN-ORD-1", T.TOTAL, "fit"), {"requirements.md": "DN-ORD-1", PAGE_ORD: "DN-ORD-1", "fit.md": "DN-ORD-1"}),
            (("DRF-ORD-20", at_salla, "evidence"), {"requirements.md": "DN-ORD-3", "fit.md": "DN-ORD-3", "check-again.md": "DRF-ORD-20"}),
            (("DN-ORD-1", "CM-ORD-001", "capability"), {"requirements.md": "DN-ORD-1", PAGE_ORD: "DN-ORD-1"}),
            (("DN-ORD-3", "DRF-ORD-20", "serves"), {"requirements.md": "DN-ORD-3", "fit.md": "DN-ORD-3", "check-again.md": "DRF-ORD-20"}),
            (("DRR-ORD-1", "DRF-ORD-1", "names"), {"check-again.md": "DRF-ORD-1"}),
            (("decision-1", "DN-ORD-1", "affects"), {"check-again.md": "DRF-ORD-1"})):
        for state, kv, pattern in (("changed since its verdict", {"standing": "suspect", "parent_version": "0" * 64}, CHANGED),
                                   ("judged invalid", {"standing": "invalid"}, re.compile(r"\binvalid\b", re.I))):
            if state != "changed since its verdict" and link[2] not in ("evidence", "affects"):
                continue
            q = clean.copy()
            q.edit("links", lambda x: (x["child"], x["parent"], x["rule"]) == link, **kv)
            write(q)
            now = views(q)
            marked.update({(link, state, n): text for n, text in now.items()})
            for name, i in where.items():
                check("D 8, a mark wherever the thing it marks is shown", f"{' '.join(link)} {state}: {name}, in the entry of {i}",
                      bool(pattern.search(entries(now.get(name, "")).get(i, ""))) and not pattern.search(entries(v.get(name, "")).get(i, "")),
                      repr(entries(now.get(name, "")).get(i, "")[:700]))
    return [*v.values(), *marked.values()]


PREFIX = {"DN": r"need", "DR": r"record", "DRF": r"field", "DRS": r"state", "DRE": r"event|transition", "DRX": r"extension", "DRT": r"setting",
          "DRR": r"rule", "DRA": r"actor|action", "CM": r"capabilit", "DT": r"term", "CTX": r"context", "CX": r"context map|crossing|boundar",
          "decision": r"decision"}
WORDS = ["core", "configuration", "extension it names", "buildable", "none", "full", "partial", "not read", "unread", "fitted", "fitted in part",
         "misfit", "misfit in part", "candidate gap", "common", "optional, by market", "alternative", "optional, by the merchant"]


def test_key(v, more):
    """`more`: the views written with every kind of mark, beside RICH's own."""
    text = v.get("key.md", "")
    lines = [ln for ln in text.splitlines() if ln.strip()]
    for name in sorted(VIEWS - {"key.md"}):
        got = [ln for ln in lines if f"]({name}" in ln]
        check("D 8, key.md, each page", f"{name}: linked, with the question it answers", any(len(re.findall(r"\w+", ln.replace(name, ""))) > 3 for ln in got), repr(got))
    page = "\n".join(x for n, x in v.items() if n != "key.md") + "\n".join(more)
    shown_ = {a for a in PREFIX if re.search(rf"\b{a}-(?:[A-Z]{{3}}-)?\d", page)}
    same("D 8, key.md, each id's prefix", "RICH's views show every kind of id the model has", set(PREFIX) - shown_, set())
    for a in sorted(shown_):
        check("D 8, key.md, each id's prefix", f"{a}: what it stands for",
              any(re.search(rf"(?<![\w-]){a}(?!\w)", ln) and re.search(PREFIX[a], re.sub(rf"\b{a}-", "", ln), re.I) for ln in lines))
    for w in WORDS:
        check("D 8, key.md, the layers, degrees, statuses and variability", f"{w!r}: a line that says what it means",
              any(re.match(rf"[-*|\s`]*{w}[`*\s]*[:|(.,–—]", ln, re.I) and len(re.findall(r"\w+", ln)) >= len(w.split()) + 4 for ln in lines))
    marks = set(re.findall(r"\*\*\(([^()]*)\)\*\*", page))
    check("D 8, key.md, each mark", "the views hold both marks of a link, as text in bold and brackets", len(marks) >= 2, repr(marks))
    for m in sorted(marks) + ["not yet reviewed", "Known issue", "joined by role", "Not shown"]:
        got = [ln for ln in lines if m.lower() in ln.lower() and not ln.startswith("Of the ") and "#" not in ln[:3]]
        check("D 8, key.md, each mark", f"{m!r}: explained, with what to do on meeting it", any(len(re.findall(r"\w+", ln)) >= len(m.split()) + 4 for ln in got), repr(got))
    check("D 8, key.md", "`R` is one of the pilot's readers", any(re.search(r"(?<![\w-])R(?![\w-])", ln) and re.search(r"\breaders?\b", ln) for ln in lines))


def test_new_views():
    p = rich()
    r = p.run("compute")
    same("D 8, compute", f"RICH is computed ({r.tail() if r.code else ''})", r.code, 0)
    r = write(p)
    same("D 8, write", f"RICH's views are written: exit 0 ({r.tail() if r.code else ''})", r.code, 0)
    v = views(p)
    r = p.run("check", "--only", "V1")
    check("V1, D 9", "RICH's views as written: must pass", r.code == 0 and r.last == {"V1": "pass"}, r.tail())
    test_what_a_source_shows(v)
    test_names(v)
    test_noted_state()
    test_fit(v)
    test_fit_order()
    test_fit_judged(p)
    test_check_again(p, v)
    test_key(v, test_marks_everywhere(p))


def main():
    if not os.path.isfile(SCRIPT) or not os.path.isfile(T.SCRIPT):
        print("method/needs_views.py or method/needs_model.py doesn't exist yet: these tests are written before them (D 8)")
        sys.exit(1)
    p = T.Pilot(tables=dict(T.base_pilot(), terms=TERMS))
    r = p.run("compute")
    same("D 8, compute", f"BASE is computed ({r.tail() if r.code else ''})", r.code, 0)
    r = write(p)
    same("D 8, write", f"BASE's views are written: exit 0 ({r.tail() if r.code else ''})", r.code, 0)
    v = views(p)
    for args in ((), ("frobnicate",)):
        same("D 8, exit codes", f"needs_views.py {' '.join(args) or 'with no command'} is wrong usage: exit 2", p.run(*args, script=SCRIPT).code, 2)
    test_files(p, v)
    test_sources(v)
    test_requirements(v)
    test_domain(p, v)
    test_pages(v)
    test_dictionary(v)
    test_context_map(v)
    test_questions(v)
    test_diagrams(p, v)
    test_rebuild(p, v)
    test_marks(p)
    test_shapes()
    test_other_records()
    test_new_views()
    if T.failures:
        print(f"{len(T.failures)} failed:\n  " + "\n  ".join(T.failures))
        sys.exit(1)
    print("all needs_views tests pass")


if __name__ == "__main__":
    main()
