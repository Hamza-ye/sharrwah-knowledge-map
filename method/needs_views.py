"""The model's documents, written from its tables and from nothing else (studies/class-model/briefs/DR-needs-design.md,
section 8; "D n" below is its section n).

Usage: python3 -I method/needs_views.py write|verify --dir <folder> [--model <the domain's folder>]
  write    writes views/: capability-<id>.md for each line of design/capabilities.tsv, requirements.md, domain.md,
           dictionary.md and context-map.md; a generated capability page no line asks for any more is removed
  verify   writes nothing; names each view that differs from what the tables give, is missing, or is no view of theirs

Every link a view shows is read from links.tsv, never worked out here, so a table changed since `needs_model.py compute`
shows only what was computed. Each view says it is generated, says once how many of its links are not yet reviewed, marks
what rests on a link that changed since its verdict, gives each source at its commit, and ends with its known issues as
questions. The same tables give the same bytes. Exits 0 when all is well, 1 on a problem, 2 on wrong usage.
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
CHANGED = " **(rests on a link that changed since its verdict)**"
INVALID = " **(rests on a link judged invalid)**"
PLATFORM = {"shopify": "Shopify", "salla": "Salla", "zid": "Zid", "woocommerce": "WooCommerce", "bigcommerce": "BigCommerce"}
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
        for x in p.links:
            self.by_child[x["child"], x["rule"]].append(x)
            self.by_parent[x["parent"], x["rule"]].append(x)

    def add(self, *lines):
        self.lines += lines

    def heading(self, level, text):
        self.add("", "#" * level + " " + text, "")

    def ask(self, question):
        if question not in self.questions:
            self.questions.append(question)

    # the links: read from links.tsv, and each one shown is remembered
    def show(self, x):
        """Shows a link: its mark, where it changed since its verdict or was judged invalid."""
        self.links[N.link_id(x)] = x
        if x["standing"] == "invalid":
            self.ask(f"{x['child']}: {x['by']} judged its link to {x['parent']} ({x['rule']}) invalid. What should it rest on?")
        return CHANGED if N.changed_since(x) else INVALID if x["standing"] == "invalid" else ""

    def parents(self, child, rule):
        """[(a parent, its link's mark)]."""
        return [(x["parent"], self.show(x)) for x in sorted(self.by_child[child, rule], key=lambda x: N.natural(x["parent"]))]

    def children(self, parent, rule):
        return [(x["child"], self.show(x)) for x in sorted(self.by_parent[parent, rule], key=lambda x: N.natural(x["child"]))]

    def sources(self, child, rule, entries):
        """The sources a child rests on by one rule, each linked at its commit: [(platform, text)]. `entries` are the
        (platform, item, key) its tables cite: where a link's name finds its commit."""
        out = []
        for name, mark in self.parents(child, rule):
            cited = list(dict.fromkeys(e for e in entries if N.key_name(e[2]) == name))
            for platform, item, key in cited:
                self.keys.append(key)
                out.append((platform, source(item, key) + mark))
            if not cited:
                self.ask(f"{child}: its link to {name} is no longer in its evidence. Have the links been computed since it changed?")
        return out

    @property
    def text(self):
        waiting = sum(map(N.unreviewed, self.links.values()))
        head = [f"# {self.title}", "", GENERATED, "",
                f"Of the {len(self.links)} links it shows, {waiting} {'is' if waiting == 1 else 'are'} not yet reviewed."]
        end = ["", f"## {QUESTIONS}", "", *([f"- {q}" for q in self.questions] or [NO_QUESTION])]
        return re.sub(r"\n{3,}", "\n\n", "\n".join(head + self.lines + end)) + "\n"


# --- what several views show -----------------------------------------------------------------------------------------

def row_text(p, rid):
    return f"{rid}, {md(p.model.words(rid))}" if rid in p.model.rows else rid


def cap_text(p, cap):
    return f"{cap}, {md(p.model.caps[cap]['capability'])}" if cap in p.model.caps else cap


def cell_text(cell):
    if cell["degree"] == "not read":
        return "not read"
    return f"{cell['layer']}, {cell['degree']}" + (f", by {', '.join(cell['rows'])}" if cell["rows"] else "") + \
        (" (its rows were joined by role alone)" if cell["by_role"] else "")


def fit_lines(v, n):
    """A need's fit, Shopify first; what is unmet and who meets it; and what the lookup misses, beside a fit not full."""
    cell_of = N.cells(n)
    shown = [text for _, text in v.sources(n["id"], "fit", N.fit_entries(v.p.model, n))]
    out = [f"- Shopify: {cell_text(cell_of[N.SHOPIFY])}" + (f"; its sources: {'; '.join(shown)}" if shown else ""),
           f"- Status: {n['status'] or 'not computed'}"]
    if n["unmet"]:
        out.append(f"- Unmet ({n['unmet_kind']}): {md(n['unmet'])}. Its status: {n['unmet_status'] or 'not computed'}")
        named, left, _ = N.read_met_by(n["unmet_met_by"])
        out += [f"  - {PLATFORM[q]} meets {md(part) or 'it'}, by {', '.join(rows) or 'its own evidence'}" for q, rows, part in named]
        out += [f"  - Left: {md(left)}"] if left else []
    if not N.in_full(n):
        out.append(f"- {LOOKUP_MISSES}")
    out += [f"- {PLATFORM[q]}: {cell_text(cell_of[q])}" for q in N.OTHERS]
    return out


def need_questions(v, n):
    """The questions a need raises (D 3, D 6): each unread cell, a search not done, a gap to confirm, what is left."""
    cell_of = N.cells(n)
    unread = [PLATFORM[q] for q in N.OTHERS if cell_of[q]["degree"] == "not read"]
    if unread:
        v.ask(f"{n['id']}: how, and at which layer, does each of {joined(unread)} meet it? Not read." if len(unread) > 1 else
              f"{n['id']}: how, and at which layer, does {unread[0]} meet it? Not read.")
    if n["status"] == "unread" and not v.p.own.searched(n["id"]):
        v.ask(f"{n['id']}: does Shopify meet what is unmet? No search is recorded.")
    elif n["unmet_status"] == "candidate gap":
        v.ask(f"{n['id']}: does a second reader's search, in Shopify's words as well as the need's, find what is unmet ({md(n['unmet'])})?")
    left = N.read_met_by(n["unmet_met_by"])[1]
    if left:
        v.ask(f"{n['id']}: none of the platforms named meets what is left ({md(left)}). Does any?")


def ask_what_differs(v, rows):
    for i in rows:
        v.ask(f"{row_text(v.p, i)}: the platforms' meanings {v.p.model.rows[i]['meanings']}. What does each mean by it, and which "
              "meaning does the class take?")


def move_rows(v, events):
    """One table row for each move of these events, its states marked by their links."""
    out = []
    for e in events:
        marks = dict(v.parents(e, "moves"))
        for m in [m for m in v.p.moves if m["event"] == e]:
            ends = [", ".join(row_text(v.p, s) + marks.get(s, "") for s in N.ids(m[c])) for c in ("from_state", "to_state")]
            out.append([row_text(v.p, e), PLATFORM.get(m["platform"], m["platform"]), *ends, m["basis"]])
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
    needs = [i for i, _ in v.children(cap, "capability")]
    records = list(dict.fromkeys(p.need(i)["record"] for i in needs if p.need(i))) or \
        [r for r in p.records() if r in model.rows and cap in caps_of(model, r)]

    # a capability holds those beneath it, so its headings are filled from their needs' rows too
    wider = needs + [i for c in below for i, _ in v.children(c, "capability")]
    marks = {i: mark for n in wider for i, mark in v.parents(n, "serves")}
    # those whose own cap_ids hold it, and those with a row that a fit of its needs names (D 8)
    fits = {model.record(i) for n in filter(None, map(p.need, needs)) for cell in N.cells(n).values() for i in cell["rows"]
            if i in model.rows}
    others = [r for r in model.rows if model.file(r) == "records" and r not in p.records() and (cap in caps_of(model, r) or r in fits)]
    rows = lambda f: sorted((i for i in marks if model.file(i) == f), key=N.natural)  # noqa: E731
    lines = lambda f: [f"- {row_text(p, i)}{marks[i]}" for i in rows(f)]  # noqa: E731
    moves = table(["Event", "Platform", "From", "To", "Basis"], move_rows(v, rows("events")))
    for heading, missing, text in (
            ("People", "no actor", lines("actors")),
            ("Processes", "no state and no event", lines("states") + lines("events") + (["", *moves] if moves else [])),
            ("Information", "no record", information(v, records))):
        v.heading(2, heading)
        if text:
            v.add(*text)
            continue
        empty, named = f"the rows under its needs hold {missing}.", "; ".join(row_text(p, r) for r in others)
        v.add(f"{N.KNOWN_ISSUE} {empty} " + (f"The other records that serve it: {named}." if others else
                                             "No other record of the model serves it."))
        # a hole in the model only where no other record could hold them (D 8)
        v.ask(f"{heading}: {empty} " + (f"Which rows of the other records that serve it ({named}) are this capability's?" if others else
                                        "Does the model have a hole here?"))

    v.heading(2, "Its needs, with their fit")
    for n in filter(None, map(p.need, needs)):
        v.heading(3, n["id"])
        v.add(f"- {said(n)}", *fit_lines(v, n))
        need_questions(v, n)
    if not needs:
        v.add("No need names it.")
    v.heading(2, "The needs of the same record under other capabilities")
    apart = [(n, mark) for n in p.own.needs if n["record"] in records and n["id"] not in needs
             for _, mark in v.parents(n["id"], "capability")]
    v.add(*[f"- {n['id']}: {said(n)} ({n['capability']}; {n['status']}){mark}" for n, mark in apart] or ["None."])
    v.heading(2, "The other records that serve it, not restated yet")
    v.add(*[f"- {row_text(p, r)}" for r in others] or ["None."])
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
        out.append(f"- {row_text(p, r)}")
        for f, targets in p.relations():
            if p.model.record(f) == r:
                out += [f"  - {row_text(p, f)}: points to {row_text(p, t)}{mark}" for t, mark in v.parents(f, "target")]
        for f, mark in v.children(r, "target"):
            if f in p.model.rows and p.model.record(f) != r:
                out.append(f"  - {row_text(p, f)}: a field of {row_text(p, p.model.record(f))} that points here{mark}")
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
    v.add(f"- Statement: {said(n)}", f"- Why: {md(n['why'])}")
    terms = {t["id"]: t["term"] for t in p.terms}
    used = [f"{terms.get(t, '')} ({t}){mark}" for t, mark in v.parents(n["id"], "uses")]
    v.add(*[f"- Its terms: {', '.join(used)}"] if used else [])
    v.add(*[f"- Parent capability: {cap_text(p, c)}{mark}" for c, mark in v.parents(n["id"], "capability")])
    v.add(f"- Why there, and why this fit: {md(n['reason'])}", "- Origin:")
    for i, mark in v.parents(n["id"], "serves"):
        shown = v.sources(i, "evidence", p.model.entries(i)) if i in p.model.rows else []
        v.add(f"  - {row_text(p, i)}{mark}: " + ("; ".join(f"{PLATFORM.get(q, q)} {s}" for q, s in shown) or "it cites no key"))
    own = v.sources(n["id"], "evidence", M.evidence_entries(n["evidence"]))
    v.add(*[f"  - The need's own evidence: {'; '.join(f'{PLATFORM.get(q, q)} {s}' for q, s in own)}"] if own else [])
    v.add(*fit_lines(v, n))
    v.add(f"- Variability: {n['variability']}, scope {n['scope']}. {md(n['variability_reason'])}"
          + (f" Alternative to: {n['alternative_to']}" if n["alternative_to"] else ""))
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
    v.add(*[f"- {row_text(p, x['id'])}: moves no state. {md(x['move_of'].partition(':')[2].strip())}" for x in still])
    for m in p.moves:
        if m["question"]:
            v.ask(f"{row_text(p, m['event'])} ({PLATFORM.get(m['platform'], m['platform'])}): {md(m['question'])}")

    v.heading(2, "The needs by variability")
    rows, not_shown = [], [n for n in p.own.needs if n["variability_reason"].startswith(N.NOT_SHOWN)]
    for kind in N.VARIABILITY:
        for n in [n for n in p.own.needs if n["variability"] == kind]:
            rows.append([kind + (f" to {n['alternative_to']}" if n["alternative_to"] else ""), n["id"], said(n), n["scope"],
                         md(n["variability_reason"])])
    v.add(*table(["Variability", "Need", "Statement", "Scope", "Why"], rows) or ["No need is restated."], "",
          f"Needs called common that no source shows to be: {len(not_shown)}.")
    for n in not_shown:
        v.ask(f"{n['id']}: which source shows that every store of the class needs it, or that some don't?")
    return v


def entities(v, records):
    """The entity diagram: the records restated and those a relation joins to them, a line for each relation field; and
    beside each relation its `shape`, the only place that says how many."""
    p, model = v.p, v.p.model
    v.heading(2, "Entities")
    drawn = [f'  {r.replace("-", "_")}["{label(model.words(r))}"]' for r in records]
    notes, shape = [], lambda i: f". Its shape: {md(model.rows[i].get('shape', '')) or 'not stated'}"
    for f, _ in p.relations():
        for t, mark in v.parents(f, "target"):
            drawn.append(f'  {model.record(f).replace("-", "_")} }}o--o{{ {t.replace("-", "_")} : "{f}: {label(model.words(f))}"')
            notes.append(f"- {row_text(p, f)}: {model.record(f)} points to {row_text(p, t)}{mark}{shape(f)}")
    for x in p.in_reach():
        if x["target"].startswith("none:"):
            own = md(x["target"][len("none:"):].strip())
            notes.append(f"- {row_text(p, x['id'])}: points to {own}, which no record holds{shape(x['id'])}")
            v.ask(f"{row_text(p, x['id'])}: it points to {own}, which no record holds. Does the model lack a record?")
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
    v.heading(3, row_text(p, record))
    if states:
        name = lambda s: s.replace("-", "_")  # noqa: E731
        v.add("```mermaid", "stateDiagram-v2", *[f'  state "{label(model.words(s))}" as {name(s)}' for s in states],
              *[f"  {name(a)} --> {name(b)} : {e} ({', '.join(qs)})" for (a, b, e), qs in edges.items()], "```", "",
              *[f"- {row_text(p, s)}" for s in states])
    for i in mine:
        event = is_move(p, i)
        if event:
            marks = dict(v.parents(i, "names"))
            v.add(f"- {row_text(p, i)}: itself a move, " + ("which no event reports" if event == "no event" else
                  f"reported by {row_text(p, event)}{marks.get(event, '')}"))


def dictionary(p):
    v = View(p, "The terms")
    contexts = {c["context"]: c["name"] for c in p.contexts}
    for t in sorted(p.terms, key=lambda t: (t["term"].casefold(), N.natural(t["id"]))):
        v.heading(2, f"{t['term']} ({t['id']})")
        v.add(f"- Context: {t['context']}, {contexts.get(t['context'], '')}", f"- Definition: {md(t['definition'])}")
        for s in N.values(t["synonyms"]):
            platform, _, word = s.partition(": ")
            v.add(f"- {PLATFORM.get(platform, platform)} calls it: {md(word)}")
        key = N.source_key(t["source"])
        cited = [("", t["source"].rpartition(" <- ")[0], key)] if key else []
        v.add(*[f"- Source: {s}" for _, s in v.sources(t["id"], "defined by", cited)])
        used = v.children(t["id"], "uses")
        v.add(*[f"- Used by: {', '.join(i + mark for i, mark in used)}"] if used else [])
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
        v.add(*[f"- {row_text(p, r)}{mark}" for r, mark in v.children(c["context"], "placed in")])
        if c["basis"] == "reading":
            v.ask(f"{names[c['context']]}: its records were placed by a reading of their rows' words. Do their terms, once defined, "
                  "bear it out?")
    if not p.contexts:
        v.add("No context is drawn.")
    v.heading(2, "Crossings")
    for x in p.context_map:
        v.heading(3, f"{x['id']}: {x['pattern']}")
        v.add(f"- From {names.get(x['context_a'], x['context_a'])} to {names.get(x['context_b'], x['context_b'])}", f"- Why: {md(x['reason'])}")
        v.add(*[f"- Crosses by {row_text(p, f)}{mark}" for f, mark in v.parents(x["id"], "crosses")])
    if not p.context_map:
        v.add("No boundary was found that a relation crosses.")
    return v


def build(p):
    """{file name: View} of every view D 8 lists."""
    out = {f"capability-{x['capability']}.md": capability_page(p, x) for x in p.pages}
    out.update({"requirements.md": requirements(p), "domain.md": domain(p), "dictionary.md": dictionary(p),
                "context-map.md": context_map(p)})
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
