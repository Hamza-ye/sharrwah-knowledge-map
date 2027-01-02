"""The model's documents, written from its tables and from nothing else (studies/class-model/briefs/DR-needs-design.md,
section 8; "D n" below is its section n).

Usage: python3 -I method/needs_views.py write|verify --dir <folder> [--model <the domain's folder>]
  write    writes views/: capability-<id>.md for each line of design/capabilities.tsv, requirements.md, domain.md,
           dictionary.md, context-map.md, fit.md (what Shopify meets), check-again.md (what rests on each row) and key.md
           (how to read the others); a generated capability page no line asks for any more is removed
  verify   writes nothing; names each view that differs from what the tables give, is missing, or is no view of theirs

Every link a view shows is read from links.tsv, never worked out here, so a table changed since `needs_model.py compute`
shows only what was computed. Each view says it is generated, links key.md, says once how many of its links are not yet
reviewed, marks wherever it is shown what rests on a link that changed since its verdict, gives each source at its commit,
and ends with its known issues as questions. The same tables give the same bytes. Exits 0 when all is well, 1 on a problem,
2 on wrong usage.
"""
import argparse
import collections
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import domain_keys as K  # noqa: E402
import domain_merge as M  # noqa: E402
import link_paths as L  # noqa: E402
import needs_model as N  # noqa: E402

GENERATED = ("This document is generated from the model's tables. A change is made in the tables, never here: the next "
             "build writes it again.")
QUESTIONS = "Known issues, as questions"
NO_QUESTION = "No question is open in this document."
KEY_TITLE = "How to read these pages"
# An item's mark, wherever the item is shown; and the mark of the link itself, where what it rests on is listed
CHANGED = " **(rests on a link that changed since its verdict)**"
INVALID = " **(rests on a link judged invalid)**"
LINK_CHANGED = " **(this link changed since its verdict)**"
LINK_INVALID = " **(this link was judged invalid)**"
PLATFORM = {"shopify": "Shopify", "salla": "Salla", "zid": "Zid", "woocommerce": "WooCommerce", "bigcommerce": "BigCommerce"}
ABSENT = "absent from its complete list"
HELD = {"stated in a complete list": "stated (in a complete list)", "stated on a page": "stated (on a page)",
        "seen in an instance": "stated (seen in an instance)",
        "observed in a delivery or a run": "stated (observed in a delivery or a run)"}
# D 3: what the lookup is known to miss is printed beside every fit that isn't full
LOOKUP_SOURCE = ("https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/"
                 "studies/class-model/briefs/DR-domain-design.md?plain=1#L308")
LOOKUP_MISSES = ("What the lookup is known to miss: asked in the model's words, it found the item in the first 10 results for "
                 "2 of 20 held-out rows; in Shopify's words, 16 of the 18 misses came in the first 20, an upper bound "
                 f"([the design, section 15]({LOOKUP_SOURCE})).")
# The content headings of ISO/IEC/IEEE 29148's StRS, in its order (studies/class-model/standards-catalog.md, line 242)
STRS = ["Stakeholder purpose", "Scope", "Overview", "Stakeholders", "Business environment", "Mission", "Goals and objectives",
        "Business model", "Information environment", "System processes", "Operational policies and rules", "Constraints",
        "Modes and states", "Operational quality", "User requirements", "Operational concept", "Operational scenarios",
        "Other detailed concepts", "Project constraints"]
ENTRIES_UNDER = "User requirements"            # where the needs' entries stand
ITEM_LENGTH = 160                              # an item's text in a link is cut after this many characters


# --- writing Markdown ------------------------------------------------------------------------------------------------

def md(text):
    return text.replace("<", "&lt;")


def said(need):
    """A need's statement without the braces that mark its terms: its terms are listed beside it."""
    return md(re.sub(r"[{}]", "", need["need"]))


def table(head, rows):
    line = lambda xs: "| " + " | ".join(x.replace("|", "\\|") for x in xs) + " |"  # noqa: E731
    return [line(head), "|" + " --- |" * len(head), *map(line, rows)] if rows else []


def without_note(name):
    """A row's name without its bracketed note, for a table, a diagram or a list (D 8)."""
    out, depth = [], 0
    for c in name:
        depth += c == "("
        out.append("" if depth else c)
        depth -= c == ")" and depth > 0
    short = re.sub(r"\s+([,;:.]|$)", r"\1", re.sub(r"\s+", " ", "".join(out))).strip()
    return short if short and not depth else name


def joined(names):
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def label(text):
    """A text in a Mermaid diagram's quoted string."""
    return re.sub(r"\s+", " ", text.replace('"', "'").replace("#", "").replace(";", ",")).strip()


def address(key):
    """A source's web address (D 10): the file at its key's commit, at its line where the key names one; a key of the
    WooCommerce release, in WooCommerce's public repository at its tag. "" for a key in no citation form."""
    k = K.parse_key(key)
    if not k:
        return ""
    first, last = "", ""
    m = K.LINES.match(k["loc"]) or re.match(r"L(\d+)()(?=:C\d+-C\d+$)", k["loc"])
    if m:
        first, last = m[1], m[2] or ""
    elif k["path"].endswith(".jsonl") and k["repo"] != "observed-sh" and re.match(r"/\d+(/|$)", k["loc"]):
        first = str(int(k["loc"][1:].split("/")[0]) + 1)      # a JSON Lines pointer starts with the line, from 0
    if k["repo"] == "woocommerce-11.2.1":
        return L.WOO + L.quote(k["path"]) + (f"#L{first}" + (f"-L{last}" if last else "") if first else "")
    return L.Linker(None).at(k["repo"], k["commit"], k["path"], first, last)


def source(name, key):
    """An item of a source, linked to its address."""
    text = re.sub(r"\s+", " ", name.replace("`", "'")).strip()
    text = text if len(text) <= ITEM_LENGTH else text[:ITEM_LENGTH - 1] + "…"
    return f"[`{text}`]({address(key)})" if address(key) else f"`{text}`"


# --- a view ----------------------------------------------------------------------------------------------------------

class View:
    """One document being written: its lines, the links it shows, the keys it cites, its questions."""

    def __init__(self, p, title):
        self.p, self.title, self.lines, self.links, self.keys, self.questions = p, title, [], {}, [], []
        self.by_child, self.by_parent = collections.defaultdict(list), collections.defaultdict(list)
        self.marked = collections.defaultdict(list)           # an item's links that changed, or were judged invalid
        for x in p.links:
            self.by_child[x["child"], x["rule"]].append(x)
            self.by_parent[x["parent"], x["rule"]].append(x)
            if N.changed_since(x) or x["standing"] == "invalid":
                self.marked[x["child"]].append(x)

    def add(self, *lines):
        self.lines += lines

    def heading(self, level, text):
        self.add("", "#" * level + " " + text, "")

    def ask(self, question):
        if question not in self.questions:
            self.questions.append(question)

    # the links: read from links.tsv, and each one shown is remembered
    def show(self, x):
        """Shows a link: its own mark, where it changed since its verdict or was judged invalid."""
        self.links[N.link_id(x)] = x
        if x["standing"] == "invalid":
            self.ask(f"{x['child']}: {x['by']} judged its link to {x['parent']} ({x['rule']}) invalid. What should it rest on?")
        return LINK_CHANGED if N.changed_since(x) else LINK_INVALID if x["standing"] == "invalid" else ""

    def mark(self, item):
        """An item's mark, which stands wherever it is shown."""
        of_link = {LINK_CHANGED: CHANGED, LINK_INVALID: INVALID}
        return "".join(dict.fromkeys(of_link[self.show(x)] for x in self.marked.get(item, [])))

    def id(self, item):
        return item + self.mark(item)

    def row(self, rid, full=False):
        """A row by its id and name: in full where the row itself is described, else without its bracketed note."""
        model = self.p.model
        if rid not in model.rows:
            return self.id(rid)
        name = model.words(rid)
        return f"{rid}, {md(name if full else without_note(name))}{self.mark(rid)}"

    def parents(self, child, rule):
        """[(a parent, its link's mark)]."""
        return [(x["parent"], self.show(x)) for x in sorted(self.by_child[child, rule], key=lambda x: N.natural(x["parent"]))]

    def children(self, parent, rule):
        """The items that rest on a parent by one rule; what marks such a link marks the child."""
        found = sorted(self.by_parent[parent, rule], key=lambda x: N.natural(x["child"]))
        for x in found:
            self.show(x)
        return [x["child"] for x in found]

    def cited(self, child, rule, entries, absent=()):
        """The sources a child rests on by one rule, each linked at its commit: [(platform, text)]. `entries` are the
        (platform, item, key) its tables cite: where a link's name finds its commit; `absent`, those among them that show an
        absence, {entry: what was looked for}."""
        out = []
        for name, mark in self.parents(child, rule):
            cited = list(dict.fromkeys(e for e in entries if N.key_name(e[2]) == name))
            for platform, item, key in cited:
                self.keys.append(key)
                entry, text = (platform, item, key), source(item, key)
                out.append((platform, (f"{ABSENT}: no `{absent[entry]}` in {text}" if entry in absent else text) + mark))
            if not cited:
                self.ask(f"{child}: its link to {name} is no longer in its evidence. Have the links been computed since it changed?")
        return out

    @property
    def text(self):
        waiting = sum(map(N.unreviewed, self.links.values()))
        key = ("This page is [the key](key.md) to the others." if self.title == KEY_TITLE else
               f"New to these pages? [{KEY_TITLE}](key.md) explains each id, word and mark.")
        head = [f"# {self.title}", "", GENERATED, "", key, "",
                f"Of the {len(self.links)} links it shows, {waiting} {'is' if waiting == 1 else 'are'} not yet reviewed."]
        end = ["", f"## {QUESTIONS}", "", *([f"- {q}" for q in self.questions] or [NO_QUESTION])]
        return re.sub(r"\n{3,}", "\n\n", "\n".join(head + self.lines + end)) + "\n"


# --- what several views show -----------------------------------------------------------------------------------------

def from_item(item, mark):
    """A link's mark where the page shows only the link's parent: it says whose link it is."""
    return mark.replace("this link", f"the link from {item}")


def by_platform(sources):
    """{platform: [the text of each of its sources]}."""
    out = collections.defaultdict(list)
    for platform, text in sources:
        out[platform].append(text)
    return out


def platform_lines(v, rid, only=None):
    """What a row's sources show (D 8): each platform once, with its items and how the model holds them, and the key of an
    absence as that of the list; then whether the platforms mean one thing by it, and an event's delivery terms."""
    model, out, not_held = v.p.model, [], []
    shown = by_platform(v.cited(rid, "evidence", model.entries(rid)))
    for q in M.PLATFORMS:
        if only and q not in only:
            continue
        written = model.rows[rid].get(q, "")
        value, how = M.cell(written) or ("", "not held")
        sources = "; ".join(shown.get(q, []))
        if how == M.ABSENT:
            out.append(f"{PLATFORM[q]}, {ABSENT}: " + (f"no `{value}` in {sources}" if sources else "the row names no list"))
        elif how == "not held":
            not_held.append(PLATFORM[q])
        else:
            through = f"; {M.realized(written)}" if M.realized(written) else ""
            out.append(f"{PLATFORM[q]}, {HELD[how]}{through}: " + (sources or source(value, "")))
    if not_held:                              # beside the platforms that hold it, or first where the page asks of a few
        out.insert(0 if only else len(out), f"{joined(not_held)}: not held")
    if model.rows[rid]["meanings"] in ("differ", "conflict"):
        out.append(f"The platforms' meanings `{model.rows[rid]['meanings']}`")
    if model.rows[rid].get("delivery_terms"):
        out.append(f"Delivery terms: {md(model.rows[rid]['delivery_terms'])}")
    return out


def cap_text(p, cap):
    return f"{cap}, {md(p.model.caps[cap]['capability'])}" if cap in p.model.caps else cap


def cell_text(v, cell):
    if cell["degree"] == "not read":
        return "not read"
    return f"{cell['layer']}, {cell['degree']}" + (f", by {', '.join(map(v.id, cell['rows']))}" if cell["rows"] else "") + \
        (" (its rows were joined by role alone)" if cell["by_role"] else "")


def fit_sources(v, n):
    """Shopify's sources of a need's fit, each linked; that of a row Shopify lacks is the list that shows the absence."""
    model, entries = v.p.model, N.fit_entries(v.p.model, n)
    rows = [i for i in N.cells(n)[N.SHOPIFY]["rows"] if i in model.rows]
    lacking = {e: M.cell(model.rows[i][N.SHOPIFY])[0] for i in rows if model.how(i, N.SHOPIFY) == M.ABSENT
               for e in model.entries(i, N.SHOPIFY)}
    for e in M.evidence_entries(n["evidence"]) + [e for i in rows if model.how(i, N.SHOPIFY) != M.ABSENT
                                                  for e in model.entries(i, N.SHOPIFY)]:
        lacking.pop(e, None)                  # cited for what it shows too
    return [text for _, text in v.cited(n["id"], "fit", entries, lacking)]


def fit_lines(v, n):
    """A need's fit, Shopify first; what is unmet and who meets it; and what the lookup misses, beside a fit not full."""
    cell_of = N.cells(n)
    shown = fit_sources(v, n)
    out = [f"- Shopify: {cell_text(v, cell_of[N.SHOPIFY])}" + (f"; its sources: {'; '.join(shown)}" if shown else ""),
           f"- Status: {n['status'] or 'not computed'}"]
    if n["unmet"]:
        out.append(f"- Unmet ({n['unmet_kind']}): {md(n['unmet'])}. Its status: {n['unmet_status'] or 'not computed'}")
        named, left, _ = N.read_met_by(n["unmet_met_by"])
        out += [f"  - {PLATFORM[q]} meets {md(part) or 'it'}, by {', '.join(map(v.id, rows)) or 'its own evidence'}" for q, rows, part in named]
        out += [f"  - Left: {md(left)}"] if left else []
    if not N.in_full(n):
        out.append(f"- {LOOKUP_MISSES}")
    out += [f"- {PLATFORM[q]}: {cell_text(v, cell_of[q])}" for q in N.OTHERS]
    return out


def need_questions(v, n, others=True):
    """The questions a need raises (D 3, D 6): each unread cell, a search not done, a gap to confirm, what is left."""
    cell_of, nid = N.cells(n), v.id(n["id"])
    unread = [PLATFORM[q] for q in N.OTHERS if cell_of[q]["degree"] == "not read"] if others else []
    if unread:
        v.ask(f"{nid}: how, and at which layer, does each of {joined(unread)} meet it? Not read." if len(unread) > 1 else
              f"{nid}: how, and at which layer, does {unread[0]} meet it? Not read.")
    if n["status"] == "unread" and not v.p.own.searched(n["id"]):
        v.ask(f"{nid}: does Shopify meet what is unmet? No search is recorded.")
    elif n["unmet_status"] == "candidate gap":
        v.ask(f"{nid}: does a second reader's search, in Shopify's words as well as the need's, find what is unmet ({md(n['unmet'])})?")
    left = N.read_met_by(n["unmet_met_by"])[1]
    if left:
        v.ask(f"{nid}: none of the platforms named meets what is left ({md(left)}). Does any?")


def ask_what_differs(v, rows):
    for i in rows:
        v.ask(f"{v.row(i)}: the platforms' meanings {v.p.model.rows[i]['meanings']}. What does each mean by it, and which "
              "meaning does the class take?")


def move_rows(v, events):
    """One table row for each move of these events, its states marked by their links."""
    out = []
    for e in events:
        marks = dict(v.parents(e, "moves"))
        for m in [m for m in v.p.moves if m["event"] == e]:
            ends = [", ".join(v.row(s) + from_item(e, marks.get(s, "")) for s in N.ids(m[c])) for c in ("from_state", "to_state")]
            out.append([v.row(e), PLATFORM.get(m["platform"], m["platform"]), *ends, m["basis"]])
    return out


def is_move(p, rid):
    """What a state row's move_of says, where the row is itself a move (D 5); else ""."""
    return next((r["move_of"] for r in p.own.rows if r["id"] == rid and p.model.file(rid) == "states"), "")


def caps_of(model, record):
    return re.split(r"[;,\s]+", model.rows[record]["cap_ids"])


# --- the documents ---------------------------------------------------------------------------------------------------

def capability_page(p, page):
    cap = page["capability"]
    v, model = View(p, page["name"]), p.model
    below = model.beneath(cap)
    in_the_map(v, cap, below)
    needs = v.children(cap, "capability")
    records = list(dict.fromkeys(p.need(i)["record"] for i in needs if p.need(i))) or \
        [r for r in p.records() if r in model.rows and cap in caps_of(model, r)]

    # a capability holds those beneath it, so its headings are filled from their needs' rows too
    wider = needs + [i for c in below for i in v.children(c, "capability")]
    marks = {i: from_item(n, mark) for n in wider for i, mark in v.parents(n, "serves")}
    # those whose own cap_ids hold it, and those with a row that a fit of its needs names (D 8)
    fits = {model.record(i) for n in filter(None, map(p.need, needs)) for cell in N.cells(n).values() for i in cell["rows"]
            if i in model.rows}
    others = [r for r in model.rows if model.file(r) == "records" and r not in p.records() and (cap in caps_of(model, r) or r in fits)]
    rows = lambda f: sorted((i for i in marks if model.file(i) == f), key=N.natural)  # noqa: E731
    lines = lambda f: [f"- {v.row(i)}{marks[i]}" for i in rows(f)]  # noqa: E731
    moves = table(["Event", "Platform", "From", "To", "Basis"], move_rows(v, rows("events")))
    for heading, missing, text in (
            ("People", "no actor", lines("actors")),
            ("Processes", "no state and no event", lines("states") + lines("events") + (["", *moves] if moves else [])),
            ("Information", "no record", information(v, records))):
        v.heading(2, heading)
        if text:
            v.add(*text)
            continue
        empty, named = f"the rows under its needs hold {missing}.", "; ".join(map(v.row, others))
        v.add(f"{N.KNOWN_ISSUE} {empty} " + (f"The other records that serve it: {named}." if others else
                                             "No other record of the model serves it."))
        # a hole in the model only where no other record could hold them (D 8)
        v.ask(f"{heading}: {empty} " + (f"Which rows of the other records that serve it ({named}) are this capability's?" if others else
                                        "Does the model have a hole here?"))

    v.heading(2, "Its needs, with their fit")
    for n in filter(None, map(p.need, needs)):
        v.heading(3, n["id"])
        v.add(f"- {said(n)}{v.mark(n['id'])}", *fit_lines(v, n))
        need_questions(v, n)
    if not needs:
        v.add("No need names it.")
    v.heading(2, "The needs of the same record under other capabilities")
    apart = [n for n in p.own.needs if n["record"] in records and n["id"] not in needs
             for _ in v.parents(n["id"], "capability")]
    v.add(*[f"- {v.id(n['id'])}: {said(n)} ({n['capability']}; {n['status']})" for n in apart] or ["None."])
    v.heading(2, "The other records that serve it, not restated yet")
    v.add(*[f"- {v.row(r)}" for r in others] or ["None."])
    under = {i for n in needs for i in p.own.under(n)}
    ask_what_differs(v, [i for i in N.differing(p) if i in under])
    return v


def in_the_map(v, cap, below):
    v.heading(2, "Its place in the map")
    v.add(f"- {cap_text(v.p, cap)}")
    caps, above = v.p.model.caps, []
    parent = caps.get(cap, {}).get("parent", "")
    while parent and parent not in [cap, *above]:
        above.append(parent)
        parent = caps.get(parent, {}).get("parent", "")
    v.add(*[f"- {'Above that' if i else 'Its parent'}: {cap_text(v.p, c)}" for i, c in enumerate(above)]
          or ["- The map holds it as a top one"])
    v.add(*[f"- Beneath it: {cap_text(v.p, c)}" for c in below])


def information(v, records):
    """The records and their relations: what each points to, and the fields that point to it."""
    p, out = v.p, []
    for r in records:
        out.append(f"- {v.row(r)}")
        for f, targets in p.relations():
            if p.model.record(f) == r:
                out += [f"  - {v.row(f)}: points to {v.row(t)}{mark}" for t, mark in v.parents(f, "target")]
        for f in v.children(r, "target"):
            if f in p.model.rows and p.model.record(f) != r:
                out.append(f"  - {v.row(f)}: a field of {v.row(p.model.record(f))} that points here")
    return out


def requirements(p):
    v = View(p, "The needs, as requirements")
    v.add("", "The headings are the content headings of a stakeholder requirements specification (ISO/IEC/IEEE 29148).")
    for h in STRS:
        v.heading(2, h)
        if h != ENTRIES_UNDER:
            v.add("Not in this extract.")
            continue
        for n in sorted(p.own.needs, key=lambda n: N.natural(n["id"])):
            requirement(v, n)
        if not p.own.needs:
            v.add("No need is restated.")
    v.heading(2, "What the records' rows hold beside needs")
    for kind in N.KINDS[1:]:
        mine = [n for n in p.own.lines if n["kind"] == kind]
        v.add(f"- {kind[0].upper()}{kind[1:]}: {len(mine)}", *[f"  - {n['id']}: {md(n['need'])}. {md(n['reason'])}" for n in mine])
        if kind == "not known":
            for n in mine:
                v.ask(f"{n['id']}, {md(n['need'])}: {md(n['reason'])}")
    return v


def requirement(v, n):
    """One need's entry: statement, parent capability, origin, fit, variability."""
    p = v.p
    v.heading(3, n["id"])
    v.add(f"- Statement: {said(n)}{v.mark(n['id'])}", f"- Why: {md(n['why'])}")
    terms = {t["id"]: t["term"] for t in p.terms}
    used = [f"{terms.get(t, '')} ({v.id(t)}){mark}" for t, mark in v.parents(n["id"], "uses")]
    v.add(*[f"- Its terms: {', '.join(used)}"] if used else [])
    v.add(*[f"- Parent capability: {cap_text(p, c)}{mark}" for c, mark in v.parents(n["id"], "capability")])
    v.add(f"- Why there, and why this fit: {md(n['reason'])}", "- Origin:")
    for i, mark in v.parents(n["id"], "serves"):
        v.add(f"  - {v.row(i, full=True)}{mark}", *(f"    - {x}" for x in (platform_lines(v, i) if i in p.model.rows else [])))
    own = by_platform(v.cited(n["id"], "evidence", M.evidence_entries(n["evidence"])))
    v.add(*["  - The need's own evidence", *(f"    - {PLATFORM.get(q, q)}: {'; '.join(x)}" for q, x in own.items())] if own else [])
    v.add(*fit_lines(v, n))
    v.add(f"- Variability: {n['variability']}, scope {n['scope']}. {md(n['variability_reason'])}"
          + (f" Alternative to: {v.id(n['alternative_to'])}" if n["alternative_to"] else ""))
    need_questions(v, n)


def domain(p):
    v, model = View(p, "The domain: entities, states, moves and variability"), p.model
    records = p.reached_records()
    entities(v, records)
    v.heading(2, "States")
    for r in records:
        states_of(v, r)

    v.heading(2, "Moves")
    rows = move_rows(v, sorted({m["event"] for m in p.moves}, key=N.natural))
    v.add(f"{sum(map(N.complete, p.moves))} of {len(p.moves)} moves are complete: both of their ends are named.", "",
          *table(["Event", "Platform", "From", "To", "Basis"], rows), "")
    still = [x for x in p.in_reach() if model.file(x["id"]) == "events" and x["move_of"]]
    v.add(*[f"- {v.row(x['id'])}: moves no state. {md(x['move_of'].partition(':')[2].strip())}" for x in still])
    for m in p.moves:
        if m["question"]:
            v.ask(f"{v.row(m['event'])} ({PLATFORM.get(m['platform'], m['platform'])}): {md(m['question'])}")

    v.heading(2, "The needs by variability")
    rows, not_shown = [], [n for n in p.own.needs if n["variability_reason"].startswith(N.NOT_SHOWN)]
    for kind in N.VARIABILITY:
        for n in [n for n in p.own.needs if n["variability"] == kind]:
            rows.append([kind + (f" to {v.id(n['alternative_to'])}" if n["alternative_to"] else ""), v.id(n["id"]), said(n), n["scope"],
                         md(n["variability_reason"])])
    v.add(*table(["Variability", "Need", "Statement", "Scope", "Why"], rows) or ["No need is restated."], "",
          f"Needs called common that no source shows to be: {len(not_shown)}.")
    for n in not_shown:
        v.ask(f"{v.id(n['id'])}: which source shows that every store of the class needs it, or that some don't?")
    return v


def entities(v, records):
    """The entity diagram: the records restated and those a relation joins to them, a line for each relation field; and
    beside each relation its `shape`, the only place that says how many."""
    p, model = v.p, v.p.model
    v.heading(2, "Entities")
    drawn = [f'  {r.replace("-", "_")}["{label(without_note(model.words(r)))}"]' for r in records]
    notes, shape = [], lambda i: f". Its shape: {md(model.rows[i].get('shape', '')) or 'not stated'}"
    for f, _ in p.relations():
        for t, mark in v.parents(f, "target"):
            drawn.append(f'  {model.record(f).replace("-", "_")} }}o--o{{ {t.replace("-", "_")} : "{f}: {label(without_note(model.words(f)))}"')
            notes.append(f"- {v.row(f)}: {v.id(model.record(f))} points to {v.row(t)}{mark}{shape(f)}")
    for x in p.in_reach():
        if x["target"].startswith("none:"):
            own = md(x["target"][len("none:"):].strip())
            notes.append(f"- {v.row(x['id'])}: points to {own}, which no record holds{shape(x['id'])}")
            v.ask(f"{v.row(x['id'])}: it points to {own}, which no record holds. Does the model lack a record?")
    if drawn:
        v.add("Each line is a relation field. The diagram has no sign for a number that isn't stated, so the ends of a line say none: "
              "how many there are is in the field's shape, beside each relation below.", "",
              "```mermaid", "erDiagram", *drawn, "```", "", *notes)
    else:
        v.add("No record is restated.")


def states_of(v, record):
    """A record's state diagram: its states, and the moves whose ends are named; a row that is itself a move is no state."""
    p, model = v.p, v.p.model
    placed = {r["id"] for r in p.own.rows}
    mine = [i for i in model.of_record(record) if model.file(i) == "states" and i in placed]
    states, edges = [i for i in mine if not is_move(p, i)], collections.defaultdict(list)
    for m in p.moves:
        if model.file(m["event"]) != "events" or model.record(m["event"]) != record:
            continue
        starts, ends = ([s for s in N.ids(m[c]) if model.file(s) == "states" and not is_move(p, s)] for c in ("from_state", "to_state"))
        states += [s for s in starts + ends if s not in states]
        starts = ["[*]"] if m["from_state"] == N.OUTSIDE_ENDS[0] else starts
        ends = ["[*]"] if m["to_state"] == N.OUTSIDE_ENDS[1] else ends
        for a in starts:
            for b in ends:
                if (a, b) != ("[*]", "[*]"):
                    edges[a, b, m["event"]].append(m["platform"])
    if not mine and not states:
        return
    v.heading(3, v.row(record))
    if states:
        name = lambda s: s.replace("-", "_")  # noqa: E731
        v.add("```mermaid", "stateDiagram-v2", *[f'  state "{label(without_note(model.words(s)))}" as {name(s)}' for s in states],
              *[f"  {name(a)} --> {name(b)} : {e} ({', '.join(qs)})" for (a, b, e), qs in edges.items()], "```", "",
              *[f"- {v.row(s, full=True)}" for s in states])
    for i in mine:
        event = is_move(p, i)
        if event:
            marks = dict(v.parents(i, "names"))
            v.add(f"- {v.row(i, full=True)}: itself a move, " + ("which no event reports" if event == "no event" else
                  f"reported by {v.row(event)}{marks.get(event, '')}"))


def dictionary(p):
    v = View(p, "The terms")
    contexts = {c["context"]: c["name"] for c in p.contexts}
    for t in sorted(p.terms, key=lambda t: (t["term"].casefold(), N.natural(t["id"]))):
        v.heading(2, f"{t['term']} ({t['id']}){v.mark(t['id'])}")
        v.add(f"- Context: {t['context']}, {contexts.get(t['context'], '')}", f"- Definition: {md(t['definition'])}")
        for s in N.values(t["synonyms"]):
            platform, _, word = s.partition(": ")
            v.add(f"- {PLATFORM.get(platform, platform)} calls it: {md(word)}")
        key = N.source_key(t["source"])
        cited = [("", t["source"].rpartition(" <- ")[0], key)] if key else []
        v.add(*[f"- Source: {s}" for _, s in v.cited(t["id"], "defined by", cited)])
        used = v.children(t["id"], "uses")
        v.add(*[f"- Used by: {', '.join(map(v.id, used))}"] if used else [])
    if not p.terms:
        v.add("", "No term is defined.")
    ask_what_differs(v, N.differing(p))
    return v


def context_map(p):
    v = View(p, "The context map")
    names = {c["context"]: f"{c['name']} ({c['context']})" for c in p.contexts}
    v.heading(2, "Contexts")
    for c in p.contexts:
        v.heading(3, names[c["context"]])
        v.add(f"- {'Its boundary was tested' if c['basis'] == 'tested' else 'Its boundary is a reading'}: {md(c['reason'])}")
        v.add(*[f"- {v.row(r)}" for r in v.children(c["context"], "placed in")])
        if c["basis"] == "reading":
            v.ask(f"{names[c['context']]}: its records were placed by a reading of their rows' words. Do their terms, once defined, "
                  "bear it out?")
    if not p.contexts:
        v.add("No context is drawn.")
    v.heading(2, "Crossings")
    for x in p.context_map:
        v.heading(3, f"{x['id']}: {x['pattern']}{v.mark(x['id'])}")
        v.add(f"- From {names.get(x['context_a'], x['context_a'])} to {names.get(x['context_b'], x['context_b'])}", f"- Why: {md(x['reason'])}")
        v.add(*[f"- Crosses by {v.row(f)}{mark}" for f, mark in v.parents(x["id"], "crosses")])
    if not p.context_map:
        v.add("No boundary was found that a relation crosses.")
    return v


# --- what Shopify meets: fit.md ------------------------------------------------------------------------------------

# The layers and degrees of D 3 in plain words, for fit.md and key.md
LAYER_MEANS = {
    "core": "the platform does it for every store as it comes",
    "configuration": "it is met once the merchant or staff set, switch on or build something in the platform's own admin",
    "extension it names": "an app meets it, the platform's own or a partner's, that the platform's pages name for this",
    "buildable": "nothing meets it, but the platform has a place where someone could connect an app written for it",
    "none": "nothing meets it, and no place to connect an app for it was found"}
PLACES = [("none", "none"), ("none", "buildable")] + [(d, x) for d in ("partial", "full") for x in reversed(N.MEETS)]
IN_WORDS = {"full": "in full", "partial": "in part"}
NO_ONE_MEETS = {"candidate gap": "each other platform was found to lack it, so it may be a gap no platform fills",
                "unread": "not every other platform has been read for it, so nobody can say that none does"}


def place_heading(degree, layer):
    if degree in IN_WORDS:
        return f"Met {IN_WORDS[degree]}, by `{layer}`"
    return {"buildable": "Not met, but someone could build it: `buildable`", "none": "Not met, and nothing found to build it on: `none`"}.get(
        layer, "Not read")


def fit_page(p):
    v, of_place = View(p, "What Shopify meets"), collections.defaultdict(list)
    for n in sorted(p.own.needs, key=lambda n: N.natural(n["id"])):
        cell = N.cells(n)[N.SHOPIFY]
        of_place[cell["degree"], cell["layer"]].append(n)
    v.add("", "A need is what must hold for a merchant or a buyer, whatever the platform. This page says, for each, whether Shopify, "
          "the platform every need is compared with first, meets it, and how.", "",
          "- A **row** under a need is one thing that some platform has for it. Shopify can meet a need without holding a row: by "
          "another row, or by something its own sources show.",
          "- A **search** of Shopify is asked for only where it doesn't meet a need in full, so most entries record none.")
    v.heading(2, "How many needs, at each layer and degree")
    places = PLACES + sorted(set(of_place) - set(PLACES))
    v.add(*table(["Degree: how much is met", "Layer: what meets it", "Needs", "In plain words"],
                 [[d, x, str(len(of_place.get((d, x), []))), LAYER_MEANS.get(x, "nobody has read it")] for d, x in places]), "",
          f"{len(p.own.needs)} needs in all. They follow in the order of the table, those met least first.")
    for d, x in places:
        if of_place.get((d, x)):
            v.heading(2, place_heading(d, x))
        for n in of_place.get((d, x), []):
            fit_entry(v, n)
    return v


def fit_entry(v, n):
    """One need: what meets it at Shopify, what is unmet, the rows Shopify doesn't hold, the search, the reviewer's word."""
    p, model, cell = v.p, v.p.model, N.cells(n)[N.SHOPIFY]
    v.heading(3, f"{n['id']}: {said(n)}{v.mark(n['id'])}")
    how, rows = IN_WORDS.get(cell["degree"]), cell["rows"]
    v.add(f"- Shopify {f'meets it {how}' if how else 'does not meet it'} (layer `{cell['layer']}`, degree `{cell['degree']}`): "
          f"{'for the part that is met, ' if cell['degree'] == 'partial' else ''}{LAYER_MEANS.get(cell['layer'], 'nobody has read it')}")
    shown, fits = fit_sources(v, n), v.by_child[n["id"], "fit"]
    if rows:
        v.add(*[f"- The row{'s' if len(rows) > 1 else ''} that show{'' if len(rows) > 1 else 's'} it:", *(f"  - {v.row(i)}" for i in rows)])
    elif shown:
        v.add("- No row of the model shows it. These sources of Shopify's do:", *(f"  - {text}" for text in shown))
    if n["unmet"]:
        named, left, _ = N.read_met_by(n["unmet_met_by"])
        v.add(f"- What is unmet ({'a part of the need' if n['unmet_kind'] == 'part' else 'in some countries' if n['unmet_kind'] == 'region' else 'its kind is not stated'}"
              f"): {md(n['unmet'])}")
        v.add(*[f"  - {PLATFORM[q]} meets {md(part) or 'it'}, by {'; '.join(map(v.row, ids)) or 'its own evidence'}" for q, ids, part in named])
        v.add(*[f"  - Left, met by none of the platforms named: {md(left)}"] if left else [])
        if not named:
            v.add(f"  - No other platform is shown to meet it: {NO_ONE_MEETS.get(n['unmet_status'], 'its status is not computed')} (`{n['unmet_status']}`)")
    under = [i for i in sorted(p.own.under(n["id"]), key=N.natural) if i in model.rows]
    without = [i for i in under if model.how(i, N.SHOPIFY) not in M.PRESENT]
    if without:
        v.add("- Shopify does not hold the one row under it:" if len(under) == 1 else
              f"- Shopify holds none of the {len(under)} rows under it:" if len(without) == len(under) else
              f"- Of the {len(under)} rows under it, Shopify does not hold {len(without)}:")
        for i in without:
            holders = [q for q in N.OTHERS if model.how(i, q) in M.PRESENT]
            v.add(f"  - {v.row(i)}", *(f"    - {x}" for x in platform_lines(v, i, [N.SHOPIFY, *holders])),
                  *([] if holders else ["    - No platform holds it"]))
    else:
        v.add(("- Shopify holds the one row under it" if len(under) == 1 else f"- Shopify holds all {len(under)} rows under it") if under else "- No row stands under it")
    searches = [x for x in p.own.searches if x["need"] == n["id"]]
    for x in searches:
        phrasings = N.values(x["phrasings"])
        v.add("- How Shopify was searched for it:", f"  - The route: {md(x['route'])}",
              f"  - The {len(phrasings)} phrasings: {'; '.join(f'“{md(w)}”' for w in phrasings)}",
              f"  - What was read: {md(x['read'])}", f"  - What was found: {md(x['found'])}")
    if not searches:
        v.add("- No search of Shopify is recorded for it")
    if not N.in_full(n):
        v.add(f"- {LOOKUP_MISSES}")
    v.add("- " + judged(fits))
    need_questions(v, n, others=False)


def judged(fits):
    """Whether a reviewer has judged a fit: its links to Shopify's sources."""
    if not fits:
        return "Not judged by a reviewer: the fit has no link to a source of Shopify's"
    total = f"{len(fits)} link{'s' if len(fits) > 1 else ''} to Shopify's sources"
    by = joined(sorted({x["by"] for x in fits if x["by"]})) if any(x["by"] for x in fits) else ""
    invalid = sum(x["standing"] == "invalid" for x in fits)
    changed, never = sum(map(N.changed_since, fits)), sum(map(N.unreviewed, fits))
    if not invalid + changed + never:
        return f"Judged by reviewer {by}: {'all ' if len(fits) > 1 else ''}its {total} {'are' if len(fits) > 1 else 'is'} valid"
    parts = [f"{k} {what}" for k, what in ((invalid, f"judged invalid by {by}"), (changed, "changed since the reviewer's verdict"),
                                           (never, "not judged by a reviewer")) if k]
    return f"Of its {total}: {joined(parts)}"


# --- what to check again where a row proves wrong: check-again.md ----------------------------------------------------

# Why a child rests on what it rests on, by the link's rule; {} is what it rests on
BECAUSE = {"of": "it is a row of {}", "serves": "served by {}", "names": "its text names {}", "target": "it points to {}",
           "moves": "it reports a move into or out of {}", "uses": "its statement uses {}", "crosses": "{} crosses there",
           "affects": "it weighs {}"}
ONE = {"fields": "field", "states": "state", "events": "event", "extensions": "extension point", "settings": "setting", "rules": "rule",
       "actors": "actor"}
KIND = {"records": "record", "fields": "fields", "states": "states", "events": "events", "extensions": "extension points",
        "settings": "settings", "rules": "rules", "actors": "actors"}
STEPS = 2
HEADING_LENGTH = 100                           # a row's name in a heading is cut after this many characters


def check_again(p):
    v, model = View(p, "What to check again where a row proves wrong"), p.model
    v.heading(2, "The rule")
    v.add("A row is one thing the model says a platform has: a field, a state, a setting. When you find that one may be wrong, work "
          "outwards from it:", "",
          "1. Start at its sources: does each one still say what the row says?",
          "2. Then the row itself: correct it if it is wrong.",
          "3. Then what rests on the row, nearest first: step 1, then step 2.", "",
          "Where you find something still right, stop there: nothing beyond it on that path needs a look.", "",
          "Each entry below follows that order:", "",
          "- In brackets after an id is why that item rests on the row.",
          "- A path, `A > B`, reads: B rests on A.",
          f"- The steps end at {STEPS}. Where more lies further, the entry counts it, and this command lists it: "
          "`python3 -I method/needs_model.py impact <id> --dir <the folder that holds views/>`.",
          *[f"- It says whether [{d.id}](../design/{d.id}.md) is reached{v.mark(d.id)}: “{md(title(d))}”." for d in p.decisions],
          *([] if p.decisions else ["- No decision is recorded yet, so none is named."]))
    below, serving = N.children(p), {x["parent"] for x in p.links if x["rule"] == "serves"}
    for r in [r for r in p.records() if r in model.rows]:
        own = sorted((i for i in model.of_record(r) if i != r), key=N.natural)
        v.heading(2, f"The record {r}")
        again_entry(v, r, below)
        for f in M.ROW_FILES[1:]:
            mine = [i for i in own if i in serving and model.file(i) == f]
            if mine:
                v.heading(2, f"The {KIND[f]} of {r}")
            for i in mine:
                again_entry(v, i, below)
        idle = [i for i in own if i not in serving and any(x["id"] == i for x in p.own.rows)]
        if idle:
            v.heading(2, f"The rows of {r} with no entry here")
            v.add("They serve no need: [requirements.md](requirements.md) says why.", "", *[f"- {v.row(i)}" for i in idle])
    return v


def title(decision):
    return next((heading for level, heading, _ in decision.sections() if level == 1), decision.id)


def again_entry(v, rid, below):
    """One row's entry, or a record's: its sources, what rests on it by step, and whether each decision is reached."""
    p, model = v.p, v.p.model
    this = "this record" if model.file(rid) == "records" else "this row"
    full, short = md(model.words(rid)), md(without_note(model.words(rid)))
    cut = short if len(short) <= HEADING_LENGTH else short[:HEADING_LENGTH].rsplit(" ", 1)[0] + " …"
    v.heading(3, f"{rid}, {cut}{v.mark(rid)}")
    v.add(*[f"- In full: {full}"] if cut != full else [])
    v.add("- First, its sources:", *(f"  - {x}" for x in platform_lines(v, rid)))
    paths = N.reach(below, [rid])
    step = {i: len(path) - 1 for i, path in paths.items()}
    for k in range(1, STEPS + 1):
        at = [i for i in step if step[i] == k and (p.need(i) or i in model.rows or i in {t["id"] for t in p.terms})]
        own = [i for i in at if k == 1 and this == "this record" and i in model.rows and model.record(i) == rid]
        rest = sorted((i for i in at if i not in own), key=lambda i: (p.need(i) is None, N.natural(i)))
        if not at:
            continue
        v.add(f"- Step {k}, {'what rests on it directly' if k == 1 else 'what rests on those'}:")
        if own:
            v.add(f"  - Its own {len(own)} rows. Each that serves a need has an entry of its own below:")
            for f in M.ROW_FILES[1:]:
                mine = [i for i in own if model.file(i) == f]
                v.add(*[f"    - {len(mine)} {(ONE if len(mine) == 1 else KIND)[f]}:", *(f"      - {v.row(i)}" for i in sorted(mine, key=N.natural))] if mine else [])
            v.children(rid, "of")
        v.add(*[f"  - {resting(v, i, rid, this, step, k)}" for i in rest])
    for x in p.context_map:
        if 0 < step.get(x["id"], 0) <= STEPS:
            v.add(f"- The line {v.id(x['id'])} of the [context map](context-map.md) rests on it too: {' > '.join(paths[x['id']])}")
    if len(paths) == 1:
        v.add("- Nothing rests on it")
    further = sum(k > STEPS for k in step.values())
    if further:
        v.add(f"- Further than step {STEPS}: {further} more item{'s' if further > 1 else ''}, listed by `needs_model.py impact {rid}`")
    for d in p.decisions:
        name = f"[{d.id}](../design/{d.id}.md){v.mark(d.id)}"
        v.add(f"- {name} is reached: {' > '.join(paths[d.id])}" if d.id in paths else f"- {name} is not reached")


def resting(v, item, rid, this, step, k):
    """One item that rests on the entry's row: why, by its links from the step before, and for a need whether its fit at
    Shopify names the row that leads to it."""
    p, because, through = v.p, collections.defaultdict(list), []
    for (child, rule), links in v.by_child.items():
        if child == item:
            for x in links:
                if step.get(x["parent"]) == k - 1:
                    v.show(x)
                    because[rule].append(x["parent"])
                    through.append(x["parent"])
    called = lambda ids: this if ids == [rid] else joined(sorted(ids, key=N.natural))  # noqa: E731
    why = "; ".join(BECAUSE.get(rule, rule + " {}").format(called(because[rule])) for rule in N.RULES if rule in because)
    n = p.need(item)
    if not n:
        term = next((t["term"] for t in p.terms if t["id"] == item), "")
        return f"{v.id(item)} ({why}): {term or md(without_note(p.model.words(item)))}"
    named = [i for i in dict.fromkeys(through) if i in N.cells(n)[N.SHOPIFY]["rows"]]
    fit = f"Its fit at Shopify names {called(named)}: check the fit with it." if named else \
        f"Its fit at Shopify doesn't name {called(list(dict.fromkeys(through)))}."
    return f"{v.id(item)} ({why}): {said(n).rstrip('.')}. {fit}"


# --- how to read the others: key.md ----------------------------------------------------------------------------------

PREFIXES = [("DN-", "a need", "what must hold for a merchant or a buyer, whatever the platform"),
            ("DR-", "a record", "a thing the model keeps facts of, such as an order"),
            ("DRF-", "a field", "one fact a record holds"),
            ("DRS-", "a state", "a condition the record can be in"),
            ("DRE-", "an event", "a change that a platform reports to other systems"),
            ("DRX-", "an extension point", "a place where an app can connect to the platform"),
            ("DRT-", "a setting", "a choice the merchant makes once, and the platform then acts by"),
            ("DRR-", "a rule", "what a platform always does, or never allows"),
            ("DRA-", "an actor", "who does something to the record: a buyer, staff, an app, the platform"),
            ("CM-", "a capability", "something a business must be able to do, from the capability map"),
            ("DT-", "a term", "a word with one agreed meaning, in the dictionary"),
            ("CTX-", "a context", "a group of records within which each word has one meaning"),
            ("CX-", "a crossing", "a line of the context map: two contexts, and the fields that lead from one to the other"),
            ("decision-", "a decision", "a choice about the model's shape, with its options and reasons")]
DEGREE_MEANS = {"full": "the need is met", "partial": "some of it is met; the page says what is not",
                "none": "it is not met; `buildable` and `none` always have this degree",
                "not read": "nobody has looked for it at that platform: it says nothing of what the platform does"}
STATUS_MEANS = {
    "fitted": "Shopify meets the need in full",
    "fitted in part": "Shopify meets some of it, and what is unmet has a status of its own",
    "misfit": "Shopify doesn't meet it, or the unmet part of it, and another platform does",
    "misfit in part": "as a misfit, but the other platforms leave some of it unmet too",
    "candidate gap": "no platform was found to meet it; it may be a gap in every product, once a second reader has searched again",
    "unread": "not known yet: Shopify wasn't searched for it, or some other platform wasn't read for the unmet part"}
VARIABILITY_MEANS = {
    "common": "every store of this class needs it",
    "optional, by market": "stores need it in some countries, because of a rule or a custom there",
    "alternative": "a store has either this need or another one, never both",
    "optional, by the merchant": "some stores run without it, because they leave it off or don't buy it"}
KIND_MEANS = {"outside the class": "the rows belong to a way of doing business this class of stores doesn't have",
              "no need behind it": "the rows exist for the platform's own sake, such as its support arrangements",
              "not known": "the sources don't say what the rows are for; the page gives the question that would settle it"}
PATTERN_MEANS = {
    "Open-host Service": "one side offers the same set of services to everyone who needs it",
    "Conformist": "one side takes the other's words and shapes as they are",
    "Anticorruption Layer": "one side translates what it takes from the other into its own words",
    "Shared Kernel": "both sides share a small part, and change it only together",
    "Partnership": "the two sides plan and succeed or fail together",
    "Customer/Supplier Development": "one side needs something of the other, which takes that need into its plans",
    "Published Language": "both sides exchange facts in a documented common form",
    "Separate Ways": "the two sides have no connection",
    "Big Ball of Mud": "no clear boundary can be found inside it"}
PAGE_ANSWERS = [("fit.md", "What does Shopify meet, by what, and what is missing?"),
                ("check-again.md", "One row turned out wrong: what else must I check, and in what order?"),
                ("requirements.md", "What is each need, why is it there, and which sources show it?"),
                ("domain.md", "Which things does the model describe, how do they relate, and which states do they pass through?"),
                ("dictionary.md", "What does a word mean here, and what does each platform call it?"),
                ("context-map.md", "Where does one word start to mean something else?")]
WORDS = [("stated", "a source shows that the platform has it; the brackets say what kind of source"),
         (ABSENT, "the platform lists everything of this kind, and it isn't in the list; the link opens the list"),
         ("not held", "no source held so far shows it. It may exist: this is not an absence"),
         ("elsewhere in its model", "the platform has it, in another place than the row's"),
         ("computed", "the platform works it out and doesn't store it"),
         ("an extension it names", "an app does it, and not the platform"),
         ("outside the platform", "someone else does it, and not the platform"),
         ("the platforms' meanings `differ`", "the platforms have something of this name, and don't mean quite the same by it"),
         ("the platforms' meanings `conflict`", "they mean things that can't both hold"),
         ("Delivery terms", "when, and to whom, a platform sends the message about the event"),
         ("joined by role alone", "the platforms' items were put in one row because they seem to do the same job; no source says they are the same"),
         ("its shape", "what one value of the field looks like at each platform, and how many there can be"),
         ("scope `general`", "the need isn't tied to a country; `market:` and a country's letters mean that it is"),
         ("a move's basis `stated`", "the platform's own words give the state before and the state after"),
         ("a move's basis `by rule`", "the words say only what it became; the states before it are worked out from the platform's other states"),
         ("not stated", "the source leaves it open"),
         ("a reading", "how someone understood a source or the model, and not a source's own words"),
         ("a word in brackets after a link, such as `(evidence)`", "the kind of link: why the one rests on the other")]


def key_page(p, views):
    v = View(p, KEY_TITLE)
    v.heading(2, "In short")
    v.add("- The model lists **needs**: what must hold for a merchant or a buyer, whatever the platform.",
          "- Under each need stand its **rows**: what the platforms have for it, one thing a row, each with its sources.",
          "- The **fit** says how far a platform meets the need, and by what. Shopify is always compared first.",
          "- A **link** says that one item rests on another: a row on its source, a need on its row, a decision on a need. A reviewer "
          "judges a link `valid` or `invalid`; that is its verdict.",
          "- If you have only a few minutes, read [What Shopify meets](fit.md).")
    v.heading(2, "Which page answers which question")
    pages = [[f"[{views[name].title}]({name})", asks] for name, asks in PAGE_ANSWERS]
    pages += [[f"[{md(view.title)}]({name})", "For this one ability: who takes part, what happens, what is recorded, and which needs belong to it?"]
              for name, view in views.items() if name.startswith("capability-")]
    v.add(*table(["Page", "The question it answers"], pages))
    v.heading(2, "What an id stands for")
    v.add(*table(["It begins with", "It is", "Which means"], [[f"`{x}`", what, means] for x, what, means in PREFIXES]), "",
          "The three letters in the middle name the area. In the ids of records and their rows: " +
          ", ".join(f"`{k}` {what}" for k, what in M.HUBS.items()) + ".")
    words = lambda means: [f"- `{k}`: {x}" for k, x in means.items()]  # noqa: E731
    v.heading(2, "How far a need is met: the degrees")
    v.add(*words(DEGREE_MEANS))
    v.heading(2, "What meets it: the layers")
    v.add("In the order in which they are tried:", "", *words(LAYER_MEANS))
    v.heading(2, "Where a need stands: the statuses")
    v.add(*words(STATUS_MEANS))
    v.heading(2, "Who needs it: the kinds of variability")
    v.add(*words(VARIABILITY_MEANS))
    v.heading(2, "Rows that state no need")
    v.add(*words(KIND_MEANS))
    v.heading(2, "Words beside a row, a source or a move")
    v.add(*[f"- {k if '`' in k else f'`{k}`'}: {x}" for k, x in WORDS])
    used = [x for x in N.PATTERNS if any(x == y["pattern"] for y in p.context_map)]
    if used:
        v.heading(2, "How two contexts work together: the patterns on the context map")
        v.add(*words({x: PATTERN_MEANS[x] for x in used}))
    v.heading(2, "The marks, and what to do on meeting one")
    marks = [
        (CHANGED.strip(), "Something the item rests on changed after a reviewer judged the link, and nobody has looked again",
         "Don't rely on the item yet. Find its entry, read again what the marked link leads to, and say whether the item still holds"),
        (INVALID.strip(), "A reviewer found that one of the item's links doesn't bear it out",
         "Don't rely on that link. The questions at the end of the page name it, and ask what the item should rest on"),
        (LINK_CHANGED.strip(), "The same as the first mark, at the very link that changed", "This is what to read again"),
        (LINK_INVALID.strip(), "The same as the second mark, at the very link judged", "Don't use this source or row as support"),
        ("not yet reviewed", "Counted at the top of each page: no reviewer has judged these links. Nothing is known to be wrong with them",
         "Take them as one reader's work, and open the source before you build on one"),
        (f"`{N.KNOWN_ISSUE}`", "A heading has nothing under it, and the page says what is missing", "Look for its question at the end of the page"),
        (f"`{N.NOT_SHOWN}`", "The need is called `common`, and no source shows that every store needs it", "Take it as an assumption"),
        ("`[*]` in a state diagram", "Before the thing exists, or after it is deleted", "Read it as the start or the end"),
        (f"“{QUESTIONS}”", "What nobody has settled yet, at the end of every page", "Read it before you rely on the page")]
    v.add(*table(["Mark", "What it means", "What to do"], [list(x) for x in marks]))
    v.heading(2, "Who the letters are")
    v.add("A letter such as `R` is one of the readers of the pilot, the first trial of this model. Each worked apart from the others:", "",
          "- `A`, the first reader, wrote the needs and how each platform meets them.",
          "- `B`, the second reader, judged what Shopify meets a second time, without seeing A's answers.",
          "- `M`, the modeller, wrote the relations, the moves, the terms and the decisions.",
          "- `R`, the reader who reviews, checked the work and judged the links. A verdict on these pages is R's.")
    return v


def build(p):
    """{file name: View} of every view D 8 lists."""
    out = {f"capability-{x['capability']}.md": capability_page(p, x) for x in p.pages}
    out.update({"requirements.md": requirements(p), "domain.md": domain(p), "dictionary.md": dictionary(p),
                "context-map.md": context_map(p), "fit.md": fit_page(p), "check-again.md": check_again(p)})
    out["key.md"] = key_page(p, out)
    return out


# --- the views as written --------------------------------------------------------------------------------------------

def on_disk(p):
    """{file name: its text} of the Markdown files in views/."""
    folder, out = os.path.join(p.dir, "views"), {}
    for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if name.endswith(".md"):
            with open(os.path.join(folder, name), encoding="utf-8", newline="") as f:
                out[name] = f.read()
    return out


def differences(p, views):
    """[(file name, what is wrong)] of the views as written against those the tables give."""
    written, out = on_disk(p), []
    for name, view in views.items():
        if name not in written:
            out.append((name, "the view is missing"))
        elif written[name] != view.text:
            a, b = written[name].split("\n"), view.text.split("\n")
            n = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
            out.append((name, f"it differs from what the tables give, first at line {n + 1}"))
    return out + [(name, "the tables give no such view") for name in written if name not in views]


def diagrams(text):
    return re.findall(r"^```mermaid[ \t]*\n(.*?)^```", text, re.M | re.S)


def closing(text):
    """A document's questions: what stands under its last heading, where that heading is theirs; else ""."""
    last = re.split(r"^#{1,6} ", text, flags=re.M)[-1]
    return last[len(QUESTIONS):].strip() if last.startswith(QUESTIONS + "\n") else ""


def closing_questions(p, name):
    """The questions a document closes with: as written, where views/ holds it, else as the tables give them."""
    written = on_disk(p)
    return closing(written[name] if name in written else build(p)[name].text)


def unrecorded(p):
    """[(file name, address)] of each source a view as written links to that no link of links.tsv rests on."""
    parents = {x["parent"] for x in p.links}
    cited = [k for i in p.model.rows for _, _, k in p.model.entries(i)] + [N.source_key(t["source"]) for t in p.terms]
    cited += [k for n in p.own.needs for _, _, k in M.evidence_entries(n["evidence"])]
    recorded = {LOOKUP_SOURCE} | {address(k) for k in set(cited) if k and N.key_name(k) in parents}
    return [(name, url) for name, text in on_disk(p).items()
            for url in dict.fromkeys(re.findall(r"\]\((https://github\.com/[^()\s]+)\)", text)) if url not in recorded]


# --- the commands ----------------------------------------------------------------------------------------------------

def write(p):
    folder, views = os.path.join(p.dir, "views"), build(p)
    os.makedirs(folder, exist_ok=True)
    for name, text in on_disk(p).items():
        if name not in views and name.startswith("capability-") and GENERATED in text:
            os.remove(os.path.join(folder, name))
            print(f"removed views/{name}: no line of design/capabilities.tsv asks for it")
    for name, view in views.items():
        with open(os.path.join(folder, name), "w", encoding="utf-8", newline="") as f:
            f.write(view.text)
    print(f"{len(views)} views written")
    return 0


def verify(p):
    wrong = differences(p, build(p))
    for name, what in wrong:
        print(f"views/{name} {name}: V1: {what}")
    if not wrong:
        print("every view is what the tables give")
    return 1 if wrong else 0


def main(argv):
    parser = argparse.ArgumentParser(prog="needs_views.py", usage=__doc__, allow_abbrev=False)
    parser.add_argument("command", choices=["write", "verify"])
    parser.add_argument("--dir", required=True)
    parser.add_argument("--model", default=M.DOMAIN)
    a = parser.parse_args(argv)
    for folder in (a.dir, a.model):
        if not os.path.isdir(folder):
            parser.error(f"no folder {folder}")
    try:
        p = N.Pilot(a.dir, a.model)
        return write(p) if a.command == "write" else verify(p)
    except N.TableError as e:
        print(e)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
