"""Tests of method/needs_views.py, written from its design alone, before any code (D: studies/class-model/briefs/
DR-needs-design.md; "D n" below is its section n). Each assertion names the check and the clause of D it tests.

Usage: python3 -I method/test_needs_views.py

The fixture is BASE of method/test_needs_model.py: a small model, its needs, moves and links, in a temporary folder, with
three terms more, whose sources are keys of the WooCommerce release. The
diagrams are parsed by method/mermaid_parse.mjs, with the mermaid package, version 13.0.0, in $MERMAID_DIR (D 10).
What a view says is tested by the ids, names and questions it must hold, never by a wording D doesn't give.
Exits 1 on any failure.
"""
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
VIEWS = {PAGE_ORD, PAGE_CAN, "requirements.md", "domain.md", "dictionary.md", "context-map.md"}       # D 8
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
    same("D 8, the views", "one capability page a line of design/capabilities.tsv, and the four documents", set(v), VIEWS)
    for name, text in sorted(v.items()):
        top = " ".join([ln for ln in text.splitlines() if ln.strip()][:6])
        check("D 8, each view", f"{name} begins by saying it is generated", "generated" in top.lower(), repr(top[:300]))
        counts = [ln for ln in text.splitlines() if "not yet reviewed" in ln.lower() and numbers(ln)]
        same("D 7, D 8, a link with no verdict yet", f"{name} says once how many of its links are not yet reviewed", len(counts), 1)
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
    if T.failures:
        print(f"{len(T.failures)} failed:\n  " + "\n  ".join(T.failures))
        sys.exit(1)
    print("all needs_views tests pass")


if __name__ == "__main__":
    main()
