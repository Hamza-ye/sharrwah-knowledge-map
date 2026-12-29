"""The model's needs, their fit and their links: computes them, checks them, and answers what a change reaches
(studies/class-model/briefs/DR-needs-design.md; "D n" below is its section n).

Usage: python3 -I method/needs_model.py <command> --dir <folder> [--model <the domain's folder>]
  compute [--also <folder>]        writes the computed columns of needs.tsv and refreshes links.tsv, keeping each verdict
                                   whose two versions are unchanged, and lists each link that is gone (D 7, D 10)
  check [--only N1,N2] [--also <folder>]
                                   the checks of D 9; each ends with `<check> tested <n>: pass`, `fail` or `not tested`
  suspects <file>                  for each item the file says is changed: the links that change marks, against the file's
  verdict <child> <parent> <rule> <valid or invalid> --by <who>
                                   records a reader's verdict on one link; a key is named as links.tsv names it
  impact <id>                      every item a change of this one reaches, with its paths
  rank                             the candidate decisions, by what they reach (D 7, D 10)
  blind <file> [--also <folder>]   writes the second reader's file, which shows none of the first reader's answers
  kappa <file> [--also <folder>]   the two readers' layers: the table, Cohen's kappa, its interval, each folder's agreement

--dir holds tables/, design/, views/ and review/ (D 10); --model is the folder of the domain's tables, read and never
written, with the capability map in merged/capabilities.tsv beside it. --also is a sample/: needs.tsv, rows.tsv and
searches.tsv of other records, to which only N2 to N5 apply.

Exits 0 when all is well, 1 on a problem, 2 on wrong usage; `check` exits 3 where nothing fails and a check asked for has
nothing to test. A problem is one line: `<file> <id>: <check>: <what is wrong>`. The views are method/needs_views.py's.
"""
import argparse
import collections
import copy
import datetime
import glob
import hashlib
import json
import os
import random
import re
import subprocess
import sys
import tempfile
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_domain as C  # noqa: E402
import domain_keys as K  # noqa: E402
import domain_merge as M  # noqa: E402
import quote_check as Q  # noqa: E402

SHOPIFY, OTHERS = M.PLATFORMS[0], M.PLATFORMS[1:]
COMPUTED = ["scope", "status", "unmet_status"]
SAMPLE = {
    "needs": ["id", "kind", "record", "capability", "need", "why", "reason", *M.PLATFORMS, "unmet", "unmet_kind",
              "unmet_met_by", "variability", "variability_reason", "alternative_to", "evidence", *COMPUTED],
    "rows": ["id", "need", "target", "move_of"],
    "searches": ["need", "route", "phrasings", "read", "found"],
}
TABLES = {
    **SAMPLE,
    "moves": ["event", "platform", "from_state", "to_state", "basis", "question"],
    "terms": ["id", "context", "term", "definition", "synonyms", "source"],
    "links": ["child", "child_version", "parent", "parent_version", "rule", "standing", "by", "date"],
}
DESIGN = {
    "capabilities": ["capability", "name"],
    "contexts": ["context", "name", "records", "basis", "reason"],
    "context_map": ["id", "context_a", "context_b", "pattern", "fields", "reason"],
    "left_out": ["need", "reason"],
}
SUSPECTS = ["changed", "child", "parent", "rule"]
DEPENDENTS = ["record", "item", "path", "listed"]
READER2 = ["need", "layer", "degree", "unmet", "evidence"]

KINDS = ["need", "outside the class", "no need behind it", "not known"]
OTHER_KIND_FILLS = ["id", "kind", "record", "need", "reason"]              # and nothing else (D 1)
MEETS = ["core", "configuration", "extension it names"]                   # the layers that meet a need, tried in this order
LAYERS = MEETS + ["buildable", "none"]
DEGREES = ["full", "partial", "none", "not read"]
NOT_READ = "- | not read | -"
UNMET_KINDS = ["part", "region"]
VARIABILITY = ["common", "optional, by market", "alternative", "optional, by the merchant"]
NOT_SHOWN = "Not shown:"                      # how a `common` that no source shows begins its reason (D 4)
OUTSIDE_ENDS = ["before creation", "after deletion"]
NOT_STATED = "not stated"
PATTERNS = ["Open-host Service", "Conformist", "Anticorruption Layer", "Shared Kernel", "Partnership",
            "Customer/Supplier Development", "Published Language", "Separate Ways", "Big Ball of Mud"]
RULES = ["of", "evidence", "serves", "fit", "capability", "target", "names", "moves", "uses", "defined by", "placed in",
         "crosses", "affects"]                # a closed list; the child rests on the parent (D 7)
STANDINGS = ["suspect", "valid", "invalid"]
DECISION_STATUS = re.compile(r"proposed|rejected|accepted|deprecated|superseded by (decision-\d+)")
MADR = ["Context and Problem Statement", "Decision Drivers", "Considered Options", "Decision Outcome", "Consequences",
        "Confirmation", "Pros and Cons of the Options", "More Information"]                   # MADR 4.0.0's order
MADR_REQUIRED = ["Context and Problem Statement", "Considered Options", "Decision Outcome", "Pros and Cons of the Options"]
BLIND_SEED = 20261228                         # the order of the second reader's file: the same folder, the same file

NAME_COLUMN = {"records": "record", "fields": "field", "states": "state", "events": "transition", "extensions": "point",
               "settings": "setting", "rules": "rule", "actors": "action"}
# A model row's columns that are not its written words, by what they are: computed by the merge, or the keys it rests on
NOT_ITS_WORDS = {"status", "part", "evidence"}
NAMES_SKIP = NOT_ITS_WORDS | {"id", "hub", "cap_ids"}      # where a row's text names no other row
NEED_ID = re.compile(r"DN-([A-Z]{3})-\d+")
BRACED = re.compile(r"\{([^{}]+)\}")
KEY_IN_TEXT = re.compile(r"[a-z0-9.-]+(?:@[0-9a-f]{7,40})?:\S+ \S+(?: --in \S+)? sha256:[0-9a-f]{64}")
PLATFORM_NAME = {p: re.compile(rf"(?<![A-Za-z]){p}(?![A-Za-z])", re.I) for p in M.PLATFORMS}
COUNTS_PLATFORMS = re.compile(r"\b(?:\d+|two|three|four|five|all|both|every|each|most|many|several|some|few|no|only one|"
                              r"majority)\b(?:\W+\w+){0,4}?\W+platforms?\b", re.I)
# A name written as code: joined words, underscores, or dots between names of two letters or more
CODE_WORD = re.compile(r"\w+(?:\.\w+)*")
JOINED = re.compile(r"[a-z][A-Z]|[A-Z]{2}[a-z]|_|\w{2}\.\w{2}")


class TableError(Exception):
    """A table that can't be read as D gives it."""


# --- small helpers ---------------------------------------------------------------------------------------------------

def ids(cell):
    """The ids of a cell, joined by `, `; `-` names none."""
    return [x.strip() for x in cell.split(",") if x.strip() and x.strip() != "-"]


def values(cell):
    return [x.strip() for x in cell.split(" ;; ") if x.strip()]


def natural(s):
    """A sort key by which DN-ORD-2 comes before DN-ORD-10."""
    return [(0, int(x), "") if x.isdigit() else (1, 0, x) for x in re.split(r"(\d+)", s) if x]


def sha(value):
    return K.json_sha(value)


def version(row, leave_out=()):
    """The sha256 of an item's written columns; an empty one counts for nothing (D 7)."""
    return sha({k: v for k, v in sorted(row.items()) if v and not k.startswith("_") and k not in leave_out})


def read_table(path, columns):
    """A table's rows. An absent or empty file has none; one whose columns aren't D's raises TableError."""
    if not os.path.isfile(path):
        return []
    head, rows = M.read_tsv(path)
    if not head:
        return []
    if head != columns:
        raise TableError(f"{path}: its columns are {head}, not {columns}")
    for n, r in enumerate(rows, start=2):
        if len(r) != len(head):
            raise TableError(f"{path} line {n} ({r[0] if r else ''}): {len(r)} cells, not {len(head)}")
    return [dict(zip(head, r)) for r in rows]


# --- keys ------------------------------------------------------------------------------------------------------------

def key_name(key):
    """A key as a link names it: its repository, path and locator, --in included, without the commit and the sha256."""
    key = re.sub(r" sha256:[0-9a-f]{64}$", "", key.strip())
    return re.sub(r"^([a-z0-9.-]+)@[0-9a-f]{7,40}:", r"\1:", key)


def at_commit(key):
    """Whether a key names a source at a commit; the WooCommerce release is fixed by its checksum."""
    k = K.parse_key(key)
    return bool(k) and k["repo"] in K.REPOS and bool(k["commit"] or k["repo"] == "woocommerce-11.2.1")


@lru_cache(maxsize=None)
def key_value(key):
    """(the value a key resolves to at its commit, None), or (None, why it doesn't resolve)."""
    k = K.parse_key(key)
    if not k:
        return None, "it is in no citation form"
    if not at_commit(key):
        return None, "it names no commit of a repository known here"
    try:
        value, _ = K.located(k)
    except (LookupError, ValueError, TypeError) as e:
        return None, f"it resolves to nothing: {e}"
    if k["sha"] and value_sha(k, value) != k["sha"]:
        return None, f"the value's sha256 is {value_sha(k, value)}, not the key's"
    return value, None


def value_sha(k, value):
    return K.lines_sha(value) if isinstance(value, str) and K.text_value(k) else K.json_sha(value)


def key_version(key):
    """The sha256 a key carries, or that of the value it resolves to; "" where it does neither."""
    k = K.parse_key(key)
    if k and k["sha"]:
        return k["sha"]
    value, why = key_value(key)
    return "" if why else value_sha(k, value)


def quote_in(quote, value):
    """Whether a value, a text or a JSON value, holds a quote, by quote_check.py's own comparison."""
    texts = [value] if isinstance(value, str) else list(K._strings(value)) + [json.dumps(value, ensure_ascii=False)]
    wanted = Q.variants(quote)
    return any(q and q in t for text in texts for (_, q), (_, t) in zip(wanted, Q.variants(text)))


# --- what is read ----------------------------------------------------------------------------------------------------

class Model:
    """The domain's tables, where they stand, and the capability map beside them. A quality row is no mechanism (D 10)."""

    def __init__(self, folder):
        self.rows, self.qualities = {}, []
        for f in M.ITEM_FILES:
            for r in read_table(os.path.join(folder, f + ".tsv"), M.merged_head(f)):
                if f == "qualities":
                    self.qualities.append(r)
                else:
                    r["_file"] = f
                    self.rows[r["id"]] = r
        path = os.path.join(os.path.dirname(os.path.abspath(folder)), "merged", "capabilities.tsv")
        head, rows = M.read_tsv(path) if os.path.isfile(path) else ([], [])
        self.caps = {r["cap_id"]: r for r in (dict(zip(head, x)) for x in rows)}

    def file(self, rid):
        return self.rows[rid]["_file"] if rid in self.rows else None

    def record(self, rid):
        """The record a row belongs to: itself for a record."""
        r = self.rows[rid]
        return rid if r["_file"] == "records" else r["record"]

    def of_record(self, record):
        return [i for i in self.rows if self.record(i) == record]

    def words(self, rid):
        """A row's name, in the model's words."""
        r = self.rows[rid]
        return (f"{r['actor']}: " if r["_file"] == "actors" else "") + r[NAME_COLUMN[r["_file"]]]

    def how(self, rid, platform):
        """How a platform holds a row (domain_merge.HOW_HELD), or None."""
        c = M.cell(self.rows[rid].get(platform, ""))
        return c[1] if c else None

    def entries(self, rid, platform=None):
        """[(platform, item, key)] of a row's evidence, one platform's or every one's."""
        return [e for e in M.evidence_entries(self.rows[rid]["evidence"]) if platform in (None, e[0])]

    def beneath(self, cap):
        """Every capability beneath one in the map."""
        out, todo = [], [cap]
        while todo:
            at = todo.pop(0)
            new = [c for c, r in self.caps.items() if r["parent"] == at and c not in out and c != cap]
            out += new
            todo += new
        return out


class Folder:
    """needs.tsv, rows.tsv and searches.tsv of one folder: the pilot's own, or a sample's."""

    def __init__(self, path, label=""):
        self.path, self.label = path, label
        self.lines, self.rows, self.searches = (read_table(self.file(t), SAMPLE[t]) for t in SAMPLE)

    def file(self, table):
        return os.path.join(self.path, table + ".tsv")

    def called(self, table):
        """A table's name in a problem line."""
        return f"{self.label}{table}.tsv"

    @property
    def needs(self):
        return [n for n in self.lines if n["kind"] == "need"]

    def under(self, need):
        """The ids of the rows under a line of needs.tsv."""
        return [r["id"] for r in self.rows if r["need"] == need]

    def searched(self, need):
        return any(s["need"] == need for s in self.searches)


class Decision:
    """A decision record: its front matter, its headings, its text."""

    def __init__(self, path):
        with open(path, encoding="utf-8", newline="") as f:
            self.text = f.read()
        self.id = os.path.basename(path)[:-len(".md")]

    @property
    def meta(self):
        import yaml
        m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", self.text, re.S)
        try:
            got = yaml.safe_load(m[1]) if m else None
        except yaml.YAMLError:
            got = None
        return got if isinstance(got, dict) else {}

    @property
    def affects(self):
        got = self.meta.get("affects")
        return [str(x).strip() for x in got] if isinstance(got, list) else []

    def sections(self):
        """[(level, heading, the text under it up to the next heading)], a fenced block's lines read as text."""
        out, fence = [], False
        for line in self.text.splitlines():
            fence = fence != line.lstrip().startswith("```")
            m = None if fence else re.match(r"(#{1,6})\s+(.*?)\s*#*$", line)
            if m:
                out.append([len(m[1]), m[2], ""])
            elif out:
                out[-1][2] += line + "\n"
        return [tuple(s) for s in out]


class Pilot:
    """The pilot's folder and the model it reads."""

    def __init__(self, folder, model):
        self.dir, self.model = folder, Model(model)
        self.own = Folder(os.path.join(folder, "tables"))
        tables = {t: read_table(os.path.join(folder, "tables", t + ".tsv"), TABLES[t]) for t in ("moves", "terms", "links")}
        self.moves, self.terms, self.links = tables["moves"], tables["terms"], tables["links"]
        design = {t: read_table(os.path.join(folder, "design", t + ".tsv"), DESIGN[t]) for t in DESIGN}
        self.pages, self.contexts = design["capabilities"], design["contexts"]
        self.context_map, self.left_out = design["context_map"], design["left_out"]
        self.decisions = [Decision(f) for f in sorted(glob.glob(os.path.join(folder, "design", "decision-*.md")), key=natural)]

    def review(self, name, columns):
        """(the lines of a file of review/, whether it is there)."""
        path = os.path.join(self.dir, "review", name + ".tsv")
        return read_table(path, columns), os.path.isfile(path)

    def need(self, nid):
        return next((n for n in self.own.lines if n["id"] == nid), None)

    def records(self):
        """The records restated here: those a line of needs.tsv is for."""
        return list(dict.fromkeys(n["record"] for n in self.own.lines if n["record"]))

    def in_reach(self):
        """The model's rows that rows.tsv names."""
        return [r for r in self.own.rows if r["id"] in self.model.rows]

    def relations(self):
        """[(field, the records it points to)] of each line of rows.tsv with a target the model holds."""
        out = []
        for r in self.in_reach():
            if not r["target"].startswith("none:"):
                out.append((r["id"], [t for t in ids(r["target"]) if self.model.file(t) == "records"]))
        return [(f, ts) for f, ts in out if ts]

    def reached_records(self):
        """The records restated, and those a relation joins to them."""
        out = [r for r in self.records() if r in self.model.rows]
        for f, targets in self.relations():
            out += [self.model.record(f), *targets]
        return list(dict.fromkeys(out))

    def contexts_of(self, record):
        return [c["context"] for c in self.contexts if record in ids(c["records"])]

    def terms_of(self, need, word):
        """The entries a braced term of a need resolves to: those of its record's context (D 10)."""
        where = self.contexts_of(need["record"])
        return [t for t in self.terms if t["context"] in where and t["term"].casefold() == word.strip().casefold()]


# --- the fit ---------------------------------------------------------------------------------------------------------

def read_cell(v, platform):
    """A platform's cell, `<layer> | <degree> | <row ids>`, and another platform's ` | by role`: {layer, degree, rows,
    by_role, errors}. The errors are its form's; what the model's rows say of it is check_n3's."""
    cell = {"layer": "", "degree": "", "rows": [], "by_role": False, "errors": []}
    bad = cell["errors"].append
    if v == NOT_READ:
        cell.update(layer="-", degree="not read")
        if platform == SHOPIFY:
            bad(f"`{NOT_READ}` is refused for Shopify")
        return cell
    parts = [x.strip() for x in v.split(" | ")]
    if platform != SHOPIFY and len(parts) == 4 and parts[3] == "by role":
        cell["by_role"] = True
        parts = parts[:3]
    cell.update(zip(("layer", "degree"), parts))
    if len(parts) != 3:
        bad(f"{platform}'s cell {v!r} is not `<layer> | <degree> | <row ids>`"
            + ("" if platform == SHOPIFY else ", with ` | by role` after it where its rows were joined by role alone"))
        return cell
    cell["rows"] = ids(parts[2])
    layer, degree = cell["layer"], cell["degree"]
    if layer not in LAYERS:
        bad(f"{platform}'s layer {layer!r} is not one of {LAYERS}")
    if degree not in DEGREES:
        bad(f"{platform}'s degree {degree!r} is not one of {DEGREES}")
    elif degree == "not read":
        bad(f"{platform}'s cell {v!r}: one not read is `{NOT_READ}`")
    elif layer in ("buildable", "none") and degree != "none":
        bad(f"{platform}'s layer {layer} is always degree none, not {degree}")
    elif layer in MEETS and degree == "none":
        bad(f"{platform}'s cell says {layer} meets it, and to no degree: a layer holds where it meets the need, or part of it")
    if not parts[2]:
        bad(f"{platform}'s cell names no row: `-` where only the need's own evidence shows it")
    return cell


def cells(need):
    return {p: read_cell(need[p], p) for p in M.PLATFORMS}


def meets(cell):
    return cell["layer"] in MEETS and cell["degree"] in ("full", "partial")


def read_met_by(v):
    """unmet_met_by: ([(platform, row ids, which part or "")], what is left or "", [what is wrong with its form])."""
    named, left, errors = [], "", []
    entries = values(v)
    for i, e in enumerate(entries):
        if e.startswith("left:"):
            left = e[len("left:"):].strip()
            if i != len(entries) - 1 or not left:
                errors.append("unmet_met_by's `left: <what>` is its last entry, and says what is left")
            continue
        m = re.fullmatch(r"(\S+): (.+?)(?: \| part: (.+))?", e)
        if not m or m[1] not in OTHERS or "|" in m[2]:
            errors.append(f"unmet_met_by's entry {e!r} is not `<platform>: <row ids>`, with ` | part: <which>` where it "
                          f"meets only some; a platform is one of {OTHERS}")
            continue
        if m[1] in [x[0] for x in named]:
            errors.append(f"unmet_met_by names {m[1]} twice")
        named.append((m[1], ids(m[2]), m[3] or ""))
    return named, left, errors


def unmet_status(need, cell_of):
    named, left, _ = read_met_by(need["unmet_met_by"])
    if named:
        return "misfit in part" if left else "misfit"
    if any(cell_of[p]["layer"] != "none" for p in OTHERS):
        return "unread"                       # nobody has shown that this platform lacks the part
    return "candidate gap"


def fit_status(need, searched):
    """(status, unmet_status), the first rule of D 3 that applies; ("", "") where Shopify's cell can't be read."""
    cell_of = cells(need)
    layer, degree = cell_of[SHOPIFY]["layer"], cell_of[SHOPIFY]["degree"]
    if layer not in LAYERS or degree not in ("full", "partial", "none"):
        return "", ""
    if degree == "full":
        return ("fitted" if layer in MEETS else ""), ""
    unmet = unmet_status(need, cell_of)
    if not searched:
        return "unread", unmet
    return ("fitted in part" if meets(cell_of[SHOPIFY]) else unmet), unmet


def in_full(need):
    return read_cell(need[SHOPIFY], SHOPIFY)["degree"] == "full"


def scope(model, rows):
    """`general` if any row is; else every market the rows name, in alphabetical order: `market:AE,SA` (D 4, D 10)."""
    said = [model.rows[r]["scope"] for r in rows if r in model.rows]
    if not said:
        return ""
    if any(not s.startswith("market:") for s in said):
        return "general"
    return "market:" + ",".join(sorted({m for s in said for m in re.split(r"[,;\s]+", s[len("market:"):]) if m}))


def computed(model, folder, line):
    """The computed columns of a line of needs.tsv; a line of another kind has none (D 1)."""
    if line["kind"] != "need":
        return dict.fromkeys(COMPUTED, "")
    status, unmet = fit_status(line, folder.searched(line["id"]))
    return {"scope": scope(model, folder.under(line["id"])), "status": status, "unmet_status": unmet}


def fit_entries(model, need):
    """Shopify's evidence of a need's fit: that of the rows Shopify's cell names, and the need's own (D 10)."""
    out = []
    for r in read_cell(need[SHOPIFY], SHOPIFY)["rows"]:
        if r in model.rows:
            out += model.entries(r, SHOPIFY)
    return out + [e for e in M.evidence_entries(need["evidence"]) if e[0] == SHOPIFY]


# --- the links -------------------------------------------------------------------------------------------------------

@lru_cache(maxsize=None)                      # every row of the model is read for each change `suspects` makes
def ids_in(text):
    """The ids a text names, a range (`DRS-MKS-6 to DRS-MKS-10`) naming those between."""
    out = C.ANY_ID.findall(text)
    for prefix, first, last in C.ID_RANGE.findall(text):
        out += [f"{prefix}-{n}" for n in range(int(first) + 1, int(last))]
    return out


def named_ids(model, rid):
    """The records and rows a row's text names by id."""
    r = model.rows[rid]
    skip = NAMES_SKIP | ({"record"} if r["_file"] != "records" else set())
    out = [i for col, text in r.items() if text and col not in skip and not col.startswith("_") for i in ids_in(text)]
    return [i for i in dict.fromkeys(out) if i != rid and i in model.rows]


def naming(p):
    """[(row, what its text names)] by the rule `names` (D 7). A change to a row can make wrong whatever names it, so a row
    elsewhere in the model that names one in reach is in reach for this rule too, and so on from that row."""
    named, named_by = {i: named_ids(p.model, i) for i in p.model.rows}, collections.defaultdict(list)
    for i, others in named.items():
        for other in others:
            named_by[other].append((i, "names"))
    return [(i, other) for i in reach(named_by, [r["id"] for r in p.in_reach()]) for other in named[i]]


def source_key(source):
    """The key of a term's source, `<platform> <item> <- <key>` or `<source> <- <key>`; "" where it has none."""
    return source.rpartition(" <- ")[2].strip() if " <- " in source else ""


def item_versions(p):
    """{id: version} of every item but the keys: what it states, without the computed columns and the keys (D 7)."""
    # what the pilot's tables state of a row: its target and move_of, and an event's moves, whose order states nothing
    said = {r["id"]: {"target": r["target"], "move_of": r["move_of"]} for r in p.own.rows}
    for m in p.moves:
        said.setdefault(m["event"], {}).setdefault("moves", []).append(version(m))
    for more in said.values():
        more.get("moves", []).sort()
    out = {i: version({**r, **said.get(i, {})}, NOT_ITS_WORDS) for i, r in p.model.rows.items()}
    out.update({n["id"]: version(n, {"evidence", *COMPUTED}) for n in p.own.needs})
    out.update({t["id"]: version(dict(t, source=t["source"].rpartition(" <- ")[0])) for t in p.terms})
    out.update({c["context"]: version(c) for c in p.contexts})
    out.update({x["id"]: version(x) for x in p.context_map})
    out.update({c: version(r, {"part"}) for c, r in p.model.caps.items()})
    out.update({d.id: hashlib.sha256(d.text.encode("utf-8")).hexdigest() for d in p.decisions})
    return out


def current_links(p):
    """{(child, parent, rule): (the child's version, the parent's)}: every link the tables give, by D 7's closed list.
    A link to an id no table holds isn't one: the check that reads that cell names it."""
    held, model = item_versions(p), p.model
    out, keys = {}, collections.defaultdict(set)

    def link(child, parent, rule):
        if child in held and parent in held:
            out[child, parent, rule] = (held[child], held[parent])

    def rests_on(child, key, rule):
        keys[child, key_name(key), rule].add(key_version(key))

    for r in p.in_reach():
        rid = r["id"]
        if model.file(rid) != "records":
            link(rid, model.record(rid), "of")
        for _, _, key in model.entries(rid):
            rests_on(rid, key, "evidence")
        for event in ids(r["move_of"]):
            link(rid, event, "names")
    for rid, other in naming(p):
        link(rid, other, "names")
    for f, targets in p.relations():
        for t in targets:
            link(f, t, "target")
    for n in p.own.needs:
        for rid in p.own.under(n["id"]):
            link(n["id"], rid, "serves")
        link(n["id"], n["capability"], "capability")
        for _, _, key in fit_entries(model, n):
            rests_on(n["id"], key, "fit")
        for platform, _, key in M.evidence_entries(n["evidence"]):
            if platform != SHOPIFY:           # D gives `fit` for Shopify's keys alone: another platform's is evidence
                rests_on(n["id"], key, "evidence")
        for word in BRACED.findall(n["need"]):
            for t in p.terms_of(n, word):
                link(n["id"], t["id"], "uses")
    for m in p.moves:
        for end in ids(m["from_state"]) + ids(m["to_state"]):
            if model.file(end) == "states":
                link(m["event"], end, "moves")
    for t in p.terms:
        if source_key(t["source"]):
            rests_on(t["id"], source_key(t["source"]), "defined by")
    for c in p.contexts:
        for record in ids(c["records"]):
            link(record, c["context"], "placed in")
    for x in p.context_map:
        for f in ids(x["fields"]):
            link(x["id"], f, "crosses")
    for d in p.decisions:
        for i in d.affects:
            link(d.id, i, "affects")
    for (child, parent, rule), versions in keys.items():
        # one key cited twice at two commits that differ: the link rests on both
        out[child, parent, rule] = (held[child], versions.pop() if len(versions) == 1 else sha(sorted(versions)))
    return out


def link_order(link):
    child, parent, rule = link
    return RULES.index(rule), natural(child), natural(parent)


def link_id(x):
    return x["child"], x["parent"], x["rule"]


def refresh(stored, current):
    """links.tsv's lines again (D 7): a verdict stays where both versions are the same; where the parent alone changed,
    the link is suspect and keeps its `by`; where the child changed, or the link wasn't there, it is new."""
    old, out = {link_id(x): x for x in stored}, []
    for link in sorted(current, key=link_order):
        child_version, parent_version = current[link]
        x = dict(zip(("child", "parent", "rule"), link), child_version=child_version, parent_version=parent_version,
                 standing="suspect", by="", date="")
        was = old.get(link)
        if was and was["child_version"] == child_version:
            x.update(by=was["by"], date=was["date"])
            if was["parent_version"] == parent_version:
                x["standing"] = was["standing"]
        out.append(x)
    return out


def children(p):
    """{parent: [(child, rule)]} of links.tsv."""
    out = collections.defaultdict(list)
    for x in p.links:
        out[x["parent"]].append((x["child"], x["rule"]))
    return out


def reach(below, starts):
    """{item: a shortest path to it, from a start}: every item reached from parent to child, the starts among them."""
    paths = {s: [s] for s in starts}
    todo = collections.deque(starts)
    while todo:
        at = todo.popleft()
        for child, _ in sorted(below.get(at, []), key=lambda c: natural(c[0])):
            if child not in paths:
                paths[child] = paths[at] + [child]
                todo.append(child)
    return paths


def all_paths(below, start):
    """{item reached: [path]}: for each link by which it is reached, the shortest path that ends with that link."""
    paths, out = reach(below, [start]), collections.defaultdict(list)
    for parent, path in paths.items():
        for child in dict.fromkeys(c for c, _ in below.get(parent, [])):
            if child not in path:
                out[child].append(path + [child])
    return out


# --- a change made in a shadow copy ----------------------------------------------------------------------------------

def rekeyed(key, name):
    """A key with another sha256, where a link would name it `name`; else the key as it is."""
    if key_name(key) != name:
        return key
    bare, other = re.sub(r" sha256:[0-9a-f]{64}$", "", key), "0" * 64
    return f"{bare} sha256:{other if not key.endswith(other) else '1' * 64}"


def change(p, item):
    """Change one item of a (shadow) pilot: its own words, or a key's value wherever it is cited. False: no such item."""
    mark = " (changed)"
    if item in p.model.rows:
        r = p.model.rows[item]
        r[NAME_COLUMN[r["_file"]]] += mark
        return True
    for lines, id_col, col in ((p.own.needs, "id", "need"), (p.terms, "id", "definition"), (p.contexts, "context", "reason"),
                               (p.context_map, "id", "reason"), (p.model.caps.values(), "cap_id", "capability")):
        for x in lines:
            if x[id_col] == item:
                x[col] += mark
                return True
    for d in p.decisions:
        if d.id == item:
            d.text += mark + "\n"
            return True
    name, changed = key_name(item), False
    for x in [*p.model.rows.values(), *p.own.needs]:
        entries = [(a, b, rekeyed(k, name)) for a, b, k in M.evidence_entries(x["evidence"])]
        if any(key_name(k) == name for _, _, k in entries):
            x["evidence"], changed = " ;; ".join(f"{a} {b} <- {k}" for a, b, k in entries), True
    for t in p.terms:
        key = source_key(t["source"])
        if key and key_name(key) == name:
            t["source"], changed = f"{t['source'].rpartition(' <- ')[0]} <- {rekeyed(key, name)}", True
    return changed


def marked_by(p, item):
    """The links a change of one item marks, in a shadow copy whose links all start valid; None: no such item."""
    shadow = copy.deepcopy(p)
    start = refresh([], current_links(shadow))
    for x in start:
        x.update(standing="valid", by="a reader")
    if not change(shadow, item):
        return None
    return {link_id(x) for x in refresh(start, current_links(shadow)) if x["standing"] == "suspect" and x["by"]}


def compare_suspects(p, lines, report):
    """Each changed item's marked links against those the lines expect."""
    expected = collections.defaultdict(set)
    for x in lines:
        link = (key_name(x["child"]), key_name(x["parent"]), x["rule"])
        expected[x["changed"]] |= {link} if any(link) else set()
    for changed, want in expected.items():
        report.n += 1
        got = marked_by(p, changed)
        if got is None:
            report.bad("suspects.tsv", changed or "-", "no table holds this item")
            continue
        for link in sorted(got - want):
            report.bad("suspects.tsv", changed, f"its change marks {arrow(link)}, which the file doesn't expect")
        for link in sorted(want - got):
            report.bad("suspects.tsv", changed, f"the file expects {arrow(link)} marked, and its change doesn't mark it")


def arrow(link):
    return f"{link[0]} -> {link[1]} ({link[2]})"


# --- the checks ------------------------------------------------------------------------------------------------------

class Report:
    """One check's result: how many it tested, its problems, and what it reports."""

    def __init__(self, check):
        self.check, self.n, self.problems, self.notes, self.untested = check, 0, [], [], False

    def bad(self, file, item, what):
        self.problems.append(f"{file} {item}: {self.check}: {what}")

    def note(self, text):
        self.notes.append(text)

    @property
    def result(self):
        return "fail" if self.problems else "not tested" if self.untested or not self.n else "pass"


def check_c1(p, folders, r):
    """The capability pages: each capability, and its parent, in the map; a page for each one D 2 asks for."""
    listed = [x["capability"] for x in p.pages]
    for x in p.pages:
        r.n += 1
        cap, where = x["capability"], "capabilities.tsv"
        if listed.count(cap) > 1:
            r.bad(where, cap, "it has two lines")
        if not x["name"].strip():
            r.bad(where, cap, "it has no name, as an ability")
        if cap not in p.model.caps:
            r.bad(where, cap, "the capability map doesn't hold it")
            continue
        parent = p.model.caps[cap]["parent"]
        if parent and parent not in p.model.caps:
            r.bad(where, cap, f"its parent {parent} is not in the capability map")
        for below in p.model.beneath(cap):
            if below not in listed and any(n["capability"] == below for n in p.own.needs):
                r.bad(where, below, f"a need names it and it is beneath {cap}, so it has a page to write, and no line")


PAGE_HEADINGS = {"People": ["actors"], "Processes": ["states", "events"], "Information": ["records", "fields"]}
KNOWN_ISSUE = "Known issue:"                  # how a heading nothing fills says so, on a capability page


def check_c2(p, folders, r):
    """The capability pages' three headings, on the pages as written: each filled from ids, or a known issue."""
    folder = os.path.join(p.dir, "views")
    if not os.path.isdir(folder):
        return
    for x in p.pages:
        name = f"capability-{x['capability']}.md"
        path = os.path.join(folder, name)
        r.n += 1
        if not os.path.isfile(path):
            r.bad(f"views/{name}", x["capability"], "the page isn't written")
            continue
        with open(path, encoding="utf-8") as f:
            text = f.read()
        for heading, files in PAGE_HEADINGS.items():
            m = re.search(rf"^## {heading}\n(.*?)(?=^#|\Z)", text, re.M | re.S)
            if not m:
                r.bad(f"views/{name}", x["capability"], f"it has no heading {heading}")
            elif KNOWN_ISSUE not in m[1] and not any(p.model.file(i) in files for i in C.ANY_ID.findall(m[1])):
                r.bad(f"views/{name}", x["capability"], f"{heading} holds no id of {' or '.join(files)}, and no known issue")


def check_n1(p, folders, r):
    """Every row of each record restated is under exactly one line of needs.tsv; each line holds what its kind does."""
    t, model = p.own, p.model
    records = p.records()
    lines = collections.Counter(n["id"] for n in t.lines)
    placed = collections.defaultdict(list)
    for x in t.rows:
        if x["id"] not in model.rows:
            r.bad("rows.tsv", x["id"], "the model holds no such row")
            continue
        if x["need"] and x["need"] not in lines:
            r.bad("rows.tsv", x["id"], f"it is under {x['need']}, which needs.tsv doesn't hold")
        if x["need"] and model.record(x["id"]) not in records:
            r.bad("rows.tsv", x["id"], f"its record {model.record(x['id'])} isn't restated here, so its `need` is empty (D 2)")
        placed[x["id"]].append(x["need"])
    for record in records:
        for i in model.of_record(record):
            r.n += 1
            under = [n for n in placed[i] if n]
            if not under:
                r.bad("rows.tsv", i, "a row of the record under no line of needs.tsv")
            elif len(under) > 1:
                r.bad("rows.tsv", i, f"it is under {len(under)} lines of needs.tsv: {', '.join(under)}")
        kept = sum(q["record"] == record for q in model.qualities)
        r.note(f"{record}: {len(model.of_record(record))} rows; {kept} quality row(s), left out")
    for i, n in lines.items():
        if n > 1:
            r.bad("needs.tsv", i, f"it has {n} lines")
    for n in t.lines:
        r.n += 1
        check_line(p, n, r)
    for kind in KINDS:
        mine = [n["id"] for n in t.lines if n["kind"] == kind]
        r.note(f"{kind}: {len(mine)} line(s), {sum(len(t.under(i)) for i in mine)} row(s)")


def check_line(p, n, r):
    """N1 on one line of needs.tsv."""
    bad, model = (lambda what: r.bad("needs.tsv", n["id"], what)), p.model
    m = NEED_ID.fullmatch(n["id"])
    if not m or [m[1]] != n["record"].split("-")[1:2]:
        bad("its id is not DN-<its record's hub>-<n>")
    if n["kind"] not in KINDS:
        bad(f"its kind {n['kind']!r} is not one of {KINDS}")
        return
    if model.file(n["record"]) != "records":
        bad(f"its record {n['record']!r} is none of the model's")
    if not p.own.under(n["id"]):
        bad("no row is under it")
    for col in (["need", "why", "reason"] if n["kind"] == "need" else ["need", "reason"]):
        if not n[col].strip():
            bad(f"its `{col}` is empty")
    if n["kind"] != "need":
        more = [c for c, v in n.items() if v and c not in OTHER_KIND_FILLS]
        if more:
            bad(f"a line of kind `{n['kind']}` fills {', '.join(OTHER_KIND_FILLS)} and nothing else, not {', '.join(more)}")
        return
    caps = re.split(r"[;,\s]+", model.rows[n["record"]]["cap_ids"]) if model.file(n["record"]) == "records" else []
    if not n["capability"]:
        bad("it names no capability")
    elif n["capability"] not in caps:
        bad(f"its capability {n['capability']} is not one of its record's cap_ids")
    elif n["capability"] not in model.caps:
        bad(f"its capability {n['capability']} is not in the capability map")
    for rid in p.own.under(n["id"]):
        for platform, item, key in model.entries(rid) if rid in model.rows else []:
            if not at_commit(key):
                bad(f"its origin is not at a commit: {rid}'s key of {platform} {item} names none")


def each_need(p, folders, r):
    """(folder, need) of the pilot's needs and the sample's, each counted: what N2 to N5 read."""
    for t in [p.own, *folders]:
        for n in t.needs:
            r.n += 1
            yield t, n


def check_n2(p, folders, r):
    """The needs' wording: no platform's name, and no name of the need's evidence written as code."""
    for t, n in each_need(p, folders, r):
        for platform, pattern in PLATFORM_NAME.items():
            if pattern.search(n["need"]):
                r.bad(t.called("needs"), n["id"], f"it names a platform, {platform}")
        items = [i for _, i, _ in M.evidence_entries(n["evidence"])]
        items += [i for rid in t.under(n["id"]) if rid in p.model.rows for _, i, _ in p.model.entries(rid)]
        for word in dict.fromkeys(CODE_WORD.findall(n["need"])):
            own = re.compile(rf"(?<!\w){re.escape(word)}(?!\w)", re.I)
            if JOINED.search(word) and any(own.search(i) for i in items):
                r.bad(t.called("needs"), n["id"], f"it holds {word!r}, a name of its evidence written as code")


def check_n3(p, folders, r):
    """The fit: the cells' form, what the model's rows say of each, the unmet part, the need's own keys, the status."""
    held = {key_name(k): i for i in p.model.rows for _, _, k in p.model.entries(i)}
    for t, n in each_need(p, folders, r):
        bad = lambda what, n=n, t=t: r.bad(t.called("needs"), n["id"], what)  # noqa: E731
        cell_of = cells(n)
        for platform, cell in cell_of.items():
            for e in cell["errors"]:
                bad(e)
            for i in cell["rows"]:
                if i not in p.model.rows:
                    bad(f"{platform}'s cell names {i}, which the model doesn't hold")
            check_cell(p.model, t, n, platform, cell, bad)
        check_unmet(p.model, n, cell_of, bad)
        check_own_keys(n, held, bad)
        want = computed(p.model, t, n)
        for col in ("status", "unmet_status"):
            if n[col] != want[col]:
                bad(f"its {col} is {n[col]!r}, not the one computed, {want[col]!r}")


def check_cell(model, t, n, platform, cell, bad):
    """A cell against the model: the key a layer that meets the need rests on, and D 3's three rules for the others. A row
    elsewhere may be named where it holds the platform's item: it then answers what the rows under the need leave unread."""
    named = [i for i in cell["rows"] if i in model.rows]
    if cell["layer"] in MEETS:
        shown = [k for i in named if model.how(i, platform) in M.PRESENT for _, _, k in model.entries(i, platform)]
        shown += [k for q, _, k in M.evidence_entries(n["evidence"]) if q == platform]
        if not any(at_commit(k) for k in shown):
            bad(f"{platform}'s layer {cell['layer']} rests on no key of {platform}'s at a commit, in the rows its cell names "
                f"or in the need's evidence")
    if platform == SHOPIFY:
        return
    how = {i: model.how(i, platform) for i in t.under(n["id"]) if i in model.rows}
    elsewhere = [i for i in named if i not in how]
    for i in elsewhere:
        if model.how(i, platform) not in M.PRESENT:
            bad(f"{platform}'s cell names {i}, a row not under the need, which holds no item of {platform}'s")
    if "not held" in how.values() and not M.PRESENT & set(how.values()) and not elsewhere:
        if cell["degree"] != "not read":
            also = ", the rest absent from a complete list" if M.ABSENT in how.values() else ""
            bad(f"{', '.join(i for i, h in how.items() if h == 'not held')} say `not held` for {platform}{also}, so nobody has "
                f"searched: its cell is `{NOT_READ}`, not {n[platform]!r}")
    elif cell["layer"] == "none" and set(how.values()) != {M.ABSENT}:
        others = [i for i, h in how.items() if h != M.ABSENT]
        bad(f"{platform}'s cell is `none`, and only a need whose every row is absent from a complete list has one: "
            f"{', '.join(others) or 'no row'}")
    elif cell["layer"] == "none" and all(model.file(i) in ("events", "extensions") for i in how):
        bad(f"{platform}'s cell is `none`, and every row under the need is an event or an extension point: its absence shows only "
            f"that the platform sends no such message, or has no such hook, so the cell is `{NOT_READ}`")
    if cell["errors"]:
        return
    joined = [M.basis_groups(model.rows[i]["basis"]) or [] for i in named if model.how(i, platform) in M.PRESENT]
    by_role = bool(joined) and all(any(b == "role" and platform in ps for b, ps in g) for g in joined)
    if by_role and not cell["by_role"]:
        bad(f"the rows of {platform}'s cell were joined by role alone, and it doesn't end ` | by role`")
    elif cell["by_role"] and not by_role:
        bad(f"{platform}'s cell ends ` | by role`, and its rows were not joined by role alone")


def check_unmet(model, n, cell_of, bad):
    """What is unmet, and who meets it (D 3, D 10)."""
    if cell_of[SHOPIFY]["degree"] == "full":
        more = [c for c in ("unmet", "unmet_kind", "unmet_met_by") if n[c]]
        if more:
            bad(f"Shopify meets it in full, and {', '.join(more)} is filled")
        return
    if not n["unmet"].strip():
        bad("Shopify doesn't meet it in full, and `unmet` doesn't say what is left")
    if n["unmet_kind"] not in UNMET_KINDS:
        bad(f"its unmet_kind {n['unmet_kind']!r} is not one of {UNMET_KINDS}")
    named, left, errors = read_met_by(n["unmet_met_by"])
    for e in errors:
        bad(e)
    for platform, rows, part in named:
        if not meets(cell_of[platform]):
            bad(f"unmet_met_by names {platform}, whose cell meets nothing: {n[platform]!r}")
        for i in rows:
            if i not in model.rows:
                bad(f"unmet_met_by names {i}, which the model doesn't hold")
        if part == "countries not stated" and not left:
            bad(f"{platform}'s countries are not stated, and no last entry `left:` names those nothing shows it meets")
    for platform in OTHERS:
        if cell_of[platform]["degree"] == "full" and platform not in [x[0] for x in named]:
            bad(f"{platform}'s cell is full, and unmet_met_by doesn't name it")
    if len(named) == 1 and named[0][2] and not left:
        bad(f"{named[0][0]} alone meets a part, and no `left:` says what none meets")
    if left and not named:
        bad("a `left` with no platform beside it")


def check_own_keys(n, held, bad):
    """The need's own evidence: today's form, keys that resolve, and none a row of the model holds."""
    try:
        entries = C.evidence_entries(n["evidence"])
    except ValueError as e:
        bad(str(e))
        return
    for platform, item, key in entries:
        if platform not in M.PLATFORMS:
            bad(f"its evidence names platform {platform!r}")
        if key_name(key) in held:
            bad(f"its evidence holds {item}'s key, which {held[key_name(key)]} already holds: its cell names that row")
        ok, why = K.check_key({"item": item, "key": key})
        if not ok:
            bad(f"its evidence of {platform} {item}: {why}")


def check_n4(p, folders, r):
    """The searches: each fit that isn't full has its line, with its route and three phrasings."""
    for t in [p.own, *folders]:
        known = {n["id"] for n in t.lines}
        for s in t.searches:
            if s["need"] not in known:
                r.bad(t.called("searches"), s["need"] or "-", "needs.tsv holds no such line")
        for n in t.needs:
            if in_full(n):
                continue
            r.n += 1
            mine = [s for s in t.searches if s["need"] == n["id"]]
            if not mine:
                r.bad(t.called("searches"), n["id"], "Shopify doesn't meet it in full, and no line shows the search")
            elif not any(len(set(values(s["phrasings"]))) >= 3 for s in mine):
                r.bad(t.called("searches"), n["id"], "its search has fewer than three phrasings")
            elif not any(s["route"].strip() for s in mine):
                r.bad(t.called("searches"), n["id"], "its search doesn't say its route")


def check_n5(p, folders, r):
    """Variability: a kind from the list, a reason that cites a row and counts no platform; and the scope."""
    not_shown = 0
    known = {n["id"] for t in [p.own, *folders] for n in t.needs}
    for t, n in each_need(p, folders, r):
        bad = lambda what, n=n, t=t: r.bad(t.called("needs"), n["id"], what)  # noqa: E731
        kind, reason = n["variability"], n["variability_reason"]
        if kind not in VARIABILITY:
            bad(f"its variability {kind!r} is not one of {VARIABILITY}")
        want = computed(p.model, t, n)["scope"]
        if n["scope"] != want:
            bad(f"its scope is {n['scope']!r}, not the one computed, {want!r}")
        if kind == "common" and want.startswith("market:"):
            bad(f"a market's need ({want}) is never common")
        cited = C.ANY_ID.findall(reason)
        if not cited:
            bad("its variability_reason cites no row")
        for i in cited:
            if i not in p.model.rows:
                bad(f"its variability_reason cites {i}, which the model doesn't hold")
        listed = [q for q, pattern in PLATFORM_NAME.items() if pattern.search(reason)]
        if COUNTS_PLATFORMS.search(reason) or len(listed) > 1:
            bad("its variability_reason counts or lists platforms: how platforms meet a need is no reason for who needs it")
        others = ids(n["alternative_to"])
        if (kind == "alternative") != bool(others):
            bad("`alternative_to` names the other need exactly where the variability is `alternative`")
        for i in others:
            if i not in known or i == n["id"]:
                bad(f"alternative_to names {i}, which is no other need here")
        if reason.startswith(NOT_SHOWN):
            not_shown += 1
            if kind != "common":
                bad(f"a reason that begins `{NOT_SHOWN}` is a `common` need's")
    if r.n:
        r.note(f"`{NOT_SHOWN}`: {not_shown} need(s) called common that no source shows to be")


def complete(move):
    """Whether both ends of a move are named (D 5)."""
    return bool(move["from_state"] and move["to_state"]) and NOT_STATED not in (move["from_state"], move["to_state"])


def check_d1(p, folders, r):
    """Entities, states and moves: every relation's target, every event's moves or reason, every move's ends."""
    model, records = p.model, p.records()
    moving = {m["event"] for m in p.moves}
    of_id = {x["id"]: x for x in p.in_reach()}
    for i, x in of_id.items():
        f = model.file(i)
        bad = lambda what, i=i: r.bad("rows.tsv", i, what)  # noqa: E731
        if f == "fields" and model.rows[i]["kind"] == "relation":
            r.n += 1
            if not x["target"]:
                bad("a relation with no target: the records it points to, or `none: <the platform's own type>`")
        if x["target"].startswith("none:"):
            if not x["target"][len("none:"):].strip():
                bad("its target says `none:` and not the platform's own type")
        else:
            for t in ids(x["target"]):
                if model.file(t) != "records":
                    bad(f"its target {t} is no record of the model")
        said = x["move_of"]
        if f == "events" and said and not re.fullmatch(r"none: *\S.*", said):
            bad(f"an event's move_of is `none: <reason>`, not {said!r}")
        elif f == "events" and said and i in moving:
            bad("its move_of says it moves no state, and moves.tsv has a move of it")
        elif f == "states" and said and said != "no event" and model.file(said) != "events":
            bad(f"a state's move_of is the event that reports it, or `no event`, not {said!r}")
        elif f not in ("events", "states") and said:
            bad("only an event or a state has a move_of")
    for i in model.rows:
        if model.file(i) == "events" and model.record(i) in records:
            r.n += 1
            if i not in moving and not of_id.get(i, {}).get("move_of"):
                r.bad("rows.tsv", i, "an event with no line in moves.tsv, and no reason in move_of")
    for m in p.moves:
        r.n += 1
        check_move(p, m, of_id, r)
    without = sorted({f"{i} ({q})" for i in moving if model.file(i) == "events" for q in M.PLATFORMS
                      if model.how(i, q) in M.PRESENT and not any((m["event"], m["platform"]) == (i, q) for m in p.moves)}, key=natural)
    if without:
        r.note(f"events with no line for a platform that holds them: {', '.join(without)}")
    done = sum(complete(m) for m in p.moves)
    r.note(f"moves: {len(p.moves)}, {done} complete")
    r.untested = not done


def check_move(p, m, of_id, r):
    bad = lambda what: r.bad("moves.tsv", m["event"], f"its move on {m['platform'] or 'no platform'}: {what}")  # noqa: E731
    if p.model.file(m["event"]) != "events":
        bad("the model holds no such event")
    elif p.model.how(m["event"], m["platform"]) not in M.PRESENT:
        bad(f"{m['platform']!r} is no platform that holds this event")
    if m["basis"] not in ("stated", "by rule"):
        bad(f"its basis {m['basis']!r} is neither `stated` nor `by rule`")
    for col in ("from_state", "to_state"):
        end = m[col]
        if end in OUTSIDE_ENDS or end == NOT_STATED:
            continue
        if not ids(end):
            bad(f"its {col} is empty")
        if col == "to_state" and len(ids(end)) > 1:
            bad(f"its to_state names {len(ids(end))} states: each move is one line")
        for s in ids(end):
            if p.model.file(s) != "states":
                bad(f"its {col} {s} is neither a state, an outside end ({', '.join(OUTSIDE_ENDS)}) nor `{NOT_STATED}`")
            elif of_id.get(s, {}).get("move_of"):
                bad(f"its {col} {s} is itself a move, not a state")
    if NOT_STATED in (m["from_state"], m["to_state"]) and not m["question"].strip():
        bad(f"an end is `{NOT_STATED}`, with no question")


def differing(p):
    """The rows of the records restated whose meanings differ or conflict, each of which raises a question (D 6)."""
    records = p.records()
    return [i for i in p.model.rows if p.model.record(i) in records and p.model.rows[i]["meanings"] in ("differ", "conflict")]


def check_d2(p, folders, r):
    """The dictionary: each braced term one entry; each entry's quote at its source; each differing row's question."""
    import needs_views as V
    for n in p.own.needs:
        for word in BRACED.findall(n["need"]):
            r.n += 1
            found = p.terms_of(n, word)
            where = ", ".join(p.contexts_of(n["record"])) or "no context, where its record is"
            if not found:
                r.bad("needs.tsv", n["id"], f"its term {{{word}}} has no entry in {where}")
            elif len(found) > 1:
                r.bad("needs.tsv", n["id"], f"its term {{{word}}} has {len(found)} entries in {where}: "
                                            f"{', '.join(t['id'] for t in found)}")
    seen, contexts = {}, [c["context"] for c in p.contexts]
    for t in p.terms:
        r.n += 1
        bad = lambda what, t=t: r.bad("terms.tsv", t["id"], what)  # noqa: E731
        if not re.fullmatch(r"DT-\d+", t["id"]) or sum(x["id"] == t["id"] for x in p.terms) > 1:
            bad("its id is not DT-<n>, or two terms have it")
        if t["context"] not in contexts:
            bad(f"its context {t['context']!r} is none of contexts.tsv's")
        same = (t["context"], t["term"].casefold())
        if same in seen:
            bad(f"{t['term']!r} has another entry in {t['context']}: {seen[same]}")
        seen.setdefault(same, t["id"])
        for s in values(t["synonyms"]):
            if s.partition(": ")[0] not in M.PLATFORMS or not s.partition(": ")[2].strip():
                bad(f"its synonym {s!r} is not `<platform>: <word>`")
        check_quote(t, bad)
    raised = V.closing_questions(p, "dictionary.md")
    for i in differing(p):
        r.n += 1
        if i not in C.ANY_ID.findall(raised):
            r.bad("views/dictionary.md", i, "its meanings differ, and the document closes with no question on it")


def check_quote(t, bad):
    """A term's definition quotes its source, and the value its key names holds each quote."""
    key = source_key(t["source"])
    if not key:
        bad("its source is not `<platform> <item> <- <key>`, or `<source> <- <key>`")
        return
    quotes = C.quoted_spans(t["definition"])
    if not quotes:
        bad("its definition quotes nothing")
    value, why = key_value(key)
    platform, _, item = t["source"].rpartition(" <- ")[0].partition(" ")
    if not why and platform in M.PLATFORMS:
        ok, why = K.check_key({"item": item, "key": key})
        why = None if ok else why
    if why:
        bad(f"its source's key: {why}")
    for q in quotes if value is not None else []:
        if not quote_in(q, value):
            bad(f"its quote {q!r} is not at its source")


def check_d3(p, folders, r):
    """The context map: each record in one context; each relation that crosses typed, and how many do."""
    model, known = p.model, [c["context"] for c in p.contexts]
    for c in p.contexts:
        r.n += 1
        bad = lambda what, c=c: r.bad("contexts.tsv", c["context"], what)  # noqa: E731
        if not re.fullmatch(r"CTX-\d+", c["context"]) or known.count(c["context"]) > 1:
            bad("its id is not CTX-<n>, or two contexts have it")
        if c["basis"] not in ("tested", "reading"):
            bad(f"its basis {c['basis']!r} is neither `tested` nor `reading`")
        for i in ids(c["records"]):
            if model.file(i) != "records":
                bad(f"it holds {i}, which is no record of the model")
    placed = [i for c in p.contexts for i in ids(c["records"])]
    for i in dict.fromkeys(p.reached_records() + placed):
        r.n += 1
        if len(p.contexts_of(i)) != 1 or placed.count(i) > 1:
            r.bad("contexts.tsv", i, f"a record is in one context, and it is in {', '.join(p.contexts_of(i)) or 'none'}")
    crossing = crossings(p)
    for x in p.context_map:
        r.n += 1
        bad = lambda what, x=x: r.bad("context_map.tsv", x["id"], what)  # noqa: E731
        if not re.fullmatch(r"CX-\d+", x["id"]) or sum(y["id"] == x["id"] for y in p.context_map) > 1:
            bad("its id is not CX-<n>, or two lines have it")
        if x["pattern"] not in PATTERNS:
            bad(f"its pattern {x['pattern']!r} is not one of the nine: {', '.join(PATTERNS)}")
        pair = frozenset((x["context_a"], x["context_b"]))
        if len(pair) != 2 or not pair <= set(known):
            bad(f"it joins {x['context_a']!r} and {x['context_b']!r}, which are not two contexts of contexts.tsv")
        if not ids(x["fields"]):
            bad("it names no field that crosses")
        for f in ids(x["fields"]):
            if (f, pair) not in crossing:
                bad(f"{f} is no relation that crosses between {x['context_a']} and {x['context_b']}")
    for f, pair in crossing:
        lines = [x["id"] for x in p.context_map if f in ids(x["fields"]) and {x["context_a"], x["context_b"]} == pair]
        if len(lines) != 1:
            r.bad("context_map.tsv", f, f"it crosses between {' and '.join(sorted(pair))}, and "
                  + (f"{len(lines)} lines type it: {', '.join(lines)}" if lines else "no line types it"))
    r.note(f"relations that cross from one context to another: {len({f for f, _ in crossing})}")


def crossings(p):
    """[(field, {its record's context, its target's})] of each relation between records of two contexts."""
    out = []
    for f, targets in p.relations():
        for t in targets:
            a, b = p.contexts_of(p.model.record(f)), p.contexts_of(t)
            if a and b and not set(a) & set(b) and (f, frozenset((a[0], b[0]))) not in out:
                out.append((f, frozenset((a[0], b[0]))))
    return out


def check_l1(p, folders, r):
    """The links: both versions stored, links.tsv what the tables give, and no view showing one it doesn't hold; each
    rule's standing."""
    import needs_views as V
    current, stored, broken = current_links(p), {}, collections.defaultdict(list)

    def bad(link, what):
        r.bad("links.tsv", arrow(link), what)
        broken[link[2]].append(f"{link[0]} -> {link[1]}: {what}")
    for x in p.links:
        r.n += 1
        link = link_id(x)
        if x["rule"] not in RULES:
            bad(link, f"its rule is not one of {RULES}")
        elif link in stored:
            bad(link, "it is written twice")
        elif link not in current:
            bad(link, "the tables no longer give it: run compute")
        elif not re.fullmatch(r"[0-9a-f]{64}", x["child_version"]) or not re.fullmatch(r"[0-9a-f]{64}", x["parent_version"]):
            bad(link, "one of its two versions is missing")
        elif (x["child_version"], x["parent_version"]) != current[link]:
            bad(link, "an end changed since it was written: run compute")
        if x["standing"] not in STANDINGS or x["standing"] != "suspect" and not (x["by"] and x["date"]):
            bad(link, f"its standing {x['standing']!r} is not one of {STANDINGS}, or its verdict says not who gave it and when")
        stored[link] = x
    for link in sorted(set(current) - set(stored), key=link_order):
        bad(link, "the tables give it, and links.tsv doesn't record it: run compute")
    for name, what in V.unrecorded(p):
        r.bad(f"views/{name}", what, "the view shows a source no link of links.tsv records")
    for rule in RULES:
        mine = [x for link, x in stored.items() if link[2] == rule]
        judged = [f"{x['child']} -> {x['parent']}: judged invalid by {x['by']}" for x in mine if x["standing"] == "invalid"]
        r.note(f"rule {rule}: {len(mine)} link(s), {sum(x['standing'] == 'valid' for x in mine)} valid, {len(judged)} invalid, "
               f"{sum(changed_since(x) for x in mine)} changed since a verdict, {sum(unreviewed(x) for x in mine)} without one; "
               + (f"{len(broken[rule] + judged)} violation(s):" if broken[rule] + judged else "it holds" if mine else "nothing to hold"))
        r.notes += [f"  {v}" for v in broken[rule] + judged]


def changed_since(x):
    """A link whose parent changed since its verdict keeps its `by` (D 7)."""
    return x["standing"] == "suspect" and bool(x["by"])


def unreviewed(x):
    return x["standing"] == "suspect" and not x["by"]


def check_l2(p, folders, r):
    compare_suspects(p, p.review("suspects", SUSPECTS)[0], r)


def check_i1(p, folders, r):
    """What each record restated reaches, against review/dependents.tsv, the record's own rows left out of both."""
    lines, _ = p.review("dependents", DEPENDENTS)
    if not lines:
        return
    below = children(p)
    for x in lines:
        if x["listed"] not in ("before", "after"):
            r.bad("dependents.tsv", x["item"] or "-", f"its `listed` {x['listed']!r} is neither `before` nor `after`")
    for record in dict.fromkeys(p.records() + [x["record"] for x in lines]):
        if p.model.file(record) != "records":
            r.bad("dependents.tsv", record or "-", "no record of the model")
            continue
        own = set(p.model.of_record(record))
        paths = reach(below, [record])
        got = {i for i in paths if i not in own}
        listed = {x["item"] for x in lines if x["record"] == record} - own
        r.n += len(got | listed)
        r.note(f"{record}: {len(got)} item(s) reached beside {len(own & set(paths) - {record})} row(s) of its own")
        for i in sorted(listed - got, key=natural):
            r.bad("dependents.tsv", i, f"listed for {record}, whose change doesn't reach it")
        for i in sorted(got - listed, key=natural):
            r.bad("dependents.tsv", i, f"{record} reaches it, and it isn't listed: {' > '.join(paths[i])}")
    r.note(f"items listed `after` seeing the set: {sum(x['listed'] == 'after' for x in lines)}")


def check_a1(p, folders, r):
    """Each decision record: a listed status, MADR's sections in order, evidence for each option, ids that resolve."""
    known = {d.id for d in p.decisions}
    for d in p.decisions:
        r.n += 1
        bad = lambda what, d=d: r.bad(f"design/{d.id}.md", d.id, what)  # noqa: E731
        if not re.fullmatch(r"decision-\d+", d.id):
            bad("its file is not named decision-<n>.md")
        meta = d.meta
        for field in ("status", "date", "decision-makers", "affects"):
            if not meta.get(field):
                bad(f"its front matter has no `{field}`")
        m = DECISION_STATUS.fullmatch(str(meta.get("status") or ""))
        if meta.get("status") and not m:
            bad(f"its status {meta['status']!r} is not proposed, rejected, accepted, deprecated or superseded by decision-<n>")
        elif m and m[1] and m[1] not in known:
            bad(f"it is superseded by {m[1]}, which isn't here")
        if meta.get("affects") and not d.affects:
            bad("its `affects` is not a list of ids")
        for i in d.affects:
            if i not in p.model.rows and not p.need(i):
                bad(f"it affects {i}, which is neither a need here nor a row of the model")
        sections = d.sections()
        found = [h for level, h, _ in sections if level in (2, 3) and h in MADR]
        for h in MADR_REQUIRED:
            if h not in found:
                bad(f"it has no section `{h}`")
        if found != sorted(set(found), key=MADR.index):
            bad(f"its sections don't stand once each in MADR's order: {', '.join(found)}")
        check_options(p, sections, bad)


def check_options(p, sections, bad):
    """Each option of Considered Options has its heading under Pros and Cons, and evidence there: an id of the model, or
    a key that resolves."""
    plain = lambda t: re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t).strip(" *_`\"").casefold()  # noqa: E731
    listed = next((text for level, h, text in sections if level == 2 and h == "Considered Options"), "")
    options = re.findall(r"^(?:[-*+]|\d+[.)])\s+(.+?)\s*$", listed, re.M)
    if not options:
        bad("its Considered Options lists none")
    said, inside, at = {}, False, None
    for level, h, text in sections:
        if level <= 2:
            inside = h == "Pros and Cons of the Options"
        elif inside:
            at = plain(h) if level == 3 else at
            said[at] = said.get(at, "") + text
    for o in options:
        text = said.get(plain(o))
        if text is None:
            bad(f"its option {o!r} has no heading under Pros and Cons of the Options")
        elif not any(i in p.model.rows for i in C.ANY_ID.findall(text)) and \
                not any(key_value(k)[1] is None for k in KEY_IN_TEXT.findall(text)):
            bad(f"its option {o!r} has no evidence there: no id of the model, and no key that resolves")


def check_v1(p, folders, r):
    """The views as written: what the tables give, diagrams that parse, citations that resolve, questions at the end."""
    import needs_views as V
    folder = os.path.join(p.dir, "views")
    if not os.path.isdir(folder):
        return
    views = V.build(p)
    for name, what in V.differences(p, views):
        r.bad(f"views/{name}", name, what)
    written = {name: text for name, text in V.on_disk(p).items() if name in views}
    r.n += len(views)
    diagrams = []
    for name, text in written.items():
        if not V.closing(text):
            r.bad(f"views/{name}", name, "the document doesn't end in its questions")
        diagrams += [(name, d) for d in V.diagrams(text)]
    for name, why in parse_diagrams(diagrams):
        r.bad(f"views/{name}", name, why)
    for name, view in views.items():
        for key in view.keys:
            _, why = key_value(key)
            if why:
                r.bad(f"views/{name}", key, f"a citation that doesn't resolve at its commit: {why}")


def parse_diagrams(diagrams):
    """[(view, what is wrong)] of the diagrams, each parsed by the mermaid package (D 10)."""
    if not diagrams:
        return []
    with tempfile.TemporaryDirectory() as folder:
        files = {}
        for n, (name, text) in enumerate(diagrams):
            path = os.path.join(folder, f"{n}.mmd")
            files[path] = name
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        try:
            got = subprocess.run(["node", os.path.join(HERE, "mermaid_parse.mjs"), *files], capture_output=True, text=True)
        except OSError as e:
            return [(diagrams[0][0], f"its diagrams can't be parsed: {e}")]
    said = [(files[path], line) for line in got.stdout.splitlines() for path in [line.partition(": ")[0]] if path in files]
    if got.returncode == 2 or len(said) != len(files):
        return [(diagrams[0][0], f"its diagrams can't be parsed: {(got.stderr or got.stdout).strip()[-300:]}")]
    return [(name, f"a diagram doesn't parse: {line.partition(': ')[2]}") for name, line in said if ": ERROR " in line]


CHECKS = {"C1": check_c1, "C2": check_c2, "N1": check_n1, "N2": check_n2, "N3": check_n3, "N4": check_n4, "N5": check_n5,
          "D1": check_d1, "D2": check_d2, "D3": check_d3, "L1": check_l1, "L2": check_l2, "I1": check_i1, "A1": check_a1,
          "V1": check_v1}


# --- the commands ----------------------------------------------------------------------------------------------------

def compute(p, folders):
    bad = 0
    for t in [p.own, *folders]:
        for n in t.lines:
            n.update(computed(p.model, t, n))
            for e in read_cell(n[SHOPIFY], SHOPIFY)["errors"] if n["kind"] == "need" else []:
                bad += 1
                print(f"{t.called('needs')} {n['id']}: N3: {e}")
        if os.path.isfile(t.file("needs")):
            M.write_tsv(t.file("needs"), SAMPLE["needs"], t.lines)
    current = current_links(p)
    links, gone = refresh(p.links, current), [x for x in p.links if link_id(x) not in current]
    write_links(p, links)
    said = collections.Counter(n["status"] or "no status" for t in [p.own, *folders] for n in t.needs)
    print("needs: " + (", ".join(f"{k} {v}" for k, v in sorted(said.items())) or "none"))
    print(f"links: {len(links)}, {sum(map(changed_since, links))} changed since a verdict, {sum(map(unreviewed, links))} without one")
    for x in gone:                            # it marks nothing, so its child is read again from this list (D 7)
        print(f"gone: {x['child']} {x['rule']} {x['parent']}" + (f", last judged by {x['by']}" if x["by"] else ""))
    print(f"links gone: {len(gone)}")
    return 1 if bad else 0


def write_links(p, links):
    M.write_tsv(os.path.join(p.dir, "tables", "links.tsv"), TABLES["links"], links)


def check(p, folders, only):
    result = {}
    for name in only or CHECKS:
        r = Report(name)
        CHECKS[name](p, folders, r)
        print(*r.notes, *r.problems, f"{name} tested {r.n}: {r.result}", sep="\n")
        result.setdefault(r.result, []).append(name)
    said = "; ".join(f"{k}: {', '.join(result[k])}" for k in ("fail", "not tested") if k in result)
    print(said or "every check asked for passes")
    return 1 if "fail" in result else 3 if "not tested" in result else 0


def suspects(p, path):
    if not os.path.isfile(path):
        raise TableError(f"{path}: no such file")
    r = Report("L2")
    compare_suspects(p, read_table(path, SUSPECTS), r)
    print(*r.problems, f"{r.n} change(s) made, each in a shadow copy: {len(r.problems)} link(s) differ from the file", sep="\n")
    return 1 if r.problems else 0


def verdict(p, link, standing, by):
    current = current_links(p)
    for x in p.links:
        if link_id(x) == link:
            if current.get(link) != (x["child_version"], x["parent_version"]):
                print(f"links.tsv {arrow(link)}: L1: an end changed since the link was written, so a verdict would be on other "
                      f"words: run compute first")
                return 1
            x.update(standing=standing, by=by, date=datetime.datetime.now(datetime.timezone.utc).date().isoformat())
            write_links(p, p.links)
            print(f"{arrow(link)}: {standing}, by {by}")
            return 0
    print(f"links.tsv {arrow(link)}: L1: no such link")
    return 1


def impact(p, item):
    below = children(p)
    if item not in below and item not in item_versions(p) and not p.need(item) and not any(x["child"] == item for x in p.links):
        print(f"links.tsv {item}: I1: no table holds this item")
        return 1
    paths = all_paths(below, item)
    for i in sorted(paths, key=natural):
        for path in paths[i]:
            print(f"{i}\t{' > '.join(path)}")
    print(f"{len(paths)} item(s) reached")
    return 0


def decision_reach(p, below, need):
    """What a decision on a need reaches (D 7): (the records, the capabilities, the needs, [path])."""
    starts = [need["id"]] + [x["parent"] for x in p.links if (x["child"], x["rule"]) == (need["id"], "serves")]
    paths = reach(below, starts)
    for s in starts[1:]:
        paths[s] = [need["id"], s]
    for i, path in paths.items():
        if path[0] != need["id"]:             # a path that starts at a row of the need
            paths[i] = [need["id"], *path]
    records = {need["record"]: [need["id"]]}
    for i, path in paths.items():
        if i in p.model.rows:
            records.setdefault(p.model.record(i), path)
    for x in p.links:                         # a relation also reaches the record it points to, which isn't entered
        if x["rule"] == "target" and x["child"] in paths:
            records.setdefault(x["parent"], paths[x["child"]] + [x["parent"]])
    needs = [i for i in paths if p.need(i)]
    caps = {p.need(i)["capability"] for i in needs} - {""}
    shown = [path for r, path in records.items() if r != need["record"]] + [paths[i] for i in needs if i != need["id"]]
    return len(records), len(caps), len(needs), [list(x) for x in dict.fromkeys(map(tuple, shown))]


def rank(p):
    left = {x["need"] for x in p.left_out}
    not_searched = sorted((n["id"] for n in p.own.needs if not in_full(n) and not p.own.searched(n["id"])), key=natural)
    below, ranked = children(p), []
    for n in p.own.needs:
        differs = any(p.model.rows[i]["meanings"] in ("differ", "conflict") for i in p.own.under(n["id"]) if i in p.model.rows)
        unfit = not in_full(n) and n["id"] not in not_searched
        if n["id"] not in left and (differs or unfit):
            *counts, paths = decision_reach(p, below, n)
            ranked.append((counts, n["id"], paths))
    ranked.sort(key=lambda x: ([-c for c in x[0]], natural(x[1])))
    for i, (counts, nid, paths) in enumerate(ranked):
        print(nid, *counts, sep="\t")
        for path in paths:
            print("  " + " > ".join(path))
        tied = [x[1] for x in ranked if x[0] == counts]
        if len(tied) > 1 and nid == tied[-1]:
            print("tie: " + ", ".join(tied))
    if not_searched:
        print("not searched: " + ", ".join(not_searched))
    return 0


def blind(p, folders, path):
    """The second reader's file: only what the model's rows and the needs' statements say (D 8)."""
    needs = sorted(((n, t) for t in [p.own, *folders] for n in t.needs), key=lambda x: natural(x[0]["id"]))
    random.Random(BLIND_SEED).shuffle(needs)
    out = ["# The needs, for the second reader", "",
           f"Read each need and place it by section 3 of the design. Write one line a need, with the columns "
           f"{', '.join(f'`{c}`' for c in READER2)}, tab-separated. The items below are those the model's rows hold; where "
           "another place shows more, cite its key. The order is drawn by a seed.", ""]
    for n, t in needs:
        out += [f"## {n['id']}", "", f"- The need: {n['need']}", f"- Why: {n['why']}", "- Its rows:"]
        for i in t.under(n["id"]):
            if i not in p.model.rows:
                continue
            out.append(f"  - {i}: {p.model.words(i)}")
            held = p.model.entries(i, SHOPIFY) if p.model.how(i, SHOPIFY) in M.PRESENT else []
            out += [f"    - Shopify's item: {item}; its key: `{key}`" for _, item, key in held] or ["    - it holds no item of Shopify's"]
        out.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print(f"{len(needs)} need(s) written to {path}")
    return 0


def kappa(p, folders, path):
    """The two readers' layers: Cohen's kappa and its 95% interval (Cohen 1960; D 10)."""
    if not os.path.isfile(path):
        raise TableError(f"{path}: no such file")
    name, second, problems = os.path.basename(path), {}, []
    for x in read_table(path, READER2):
        if x["need"] in second:
            problems.append(f"{name} {x['need']}: it has two lines")
        if x["layer"] not in LAYERS:
            problems.append(f"{name} {x['need']}: its layer {x['layer']!r} is not one of {LAYERS}")
        second[x["need"]] = x["layer"]
    calls = {}                                # {folder: [(the first reader's layer, the second's)]}
    first = set()
    for t in [p.own, *folders]:
        where = "the pilot" if t is p.own else t.label.rstrip("/")
        calls[where] = []
        for n in t.needs:
            layer = read_cell(n[SHOPIFY], SHOPIFY)["layer"]
            if n["id"] in first:
                problems.append(f"{t.called('needs')} {n['id']}: two folders, or two lines, hold it")
            if layer not in LAYERS:
                problems.append(f"{t.called('needs')} {n['id']}: its layer {layer!r} is not one of {LAYERS}")
            if n["id"] not in second:
                problems.append(f"{name} {n['id']}: the second reader's file lacks it")
            first.add(n["id"])
            calls[where].append((layer, second.get(n["id"])))
    problems += [f"{name} {i or '-'}: it is no need of the first reader's" for i in second if i not in first]
    if problems:
        print(*problems, sep="\n")
        return 1
    every = [c for cs in calls.values() for c in cs]
    print("the first reader's layers down, the second's across")
    print("", *LAYERS, sep="\t")
    for a in LAYERS:
        print(a, *(sum(c == (a, b) for c in every) for b in LAYERS), sep="\t")
    for where, cs in calls.items():
        if cs:
            agreed = sum(a == b for a, b in cs)
            print(f"agreement in {where}: {agreed / len(cs):.2f} ({agreed} of {len(cs)})")
    n = len(every)
    if len({x for c in every for x in c}) < 2:
        print(f"kappa on {n} needs: not tested, since every call of both readers is one layer")
        return 0
    observed = sum(a == b for a, b in every) / n
    chance = sum(sum(a == x for a, _ in every) * sum(b == x for _, b in every) for x in LAYERS) / n ** 2
    k = (observed - chance) / (1 - chance)
    half = 1.96 * (observed * (1 - observed) / (n * (1 - chance) ** 2)) ** 0.5
    print(f"kappa on {n} needs: {k:.2f}, 95% interval {k - half:.2f} to {k + half:.2f}")
    return 0


# --- the command line ------------------------------------------------------------------------------------------------

def arguments(argv):
    """The arguments; wrong usage exits 2."""
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--dir", required=True)
    common.add_argument("--model", default=M.DOMAIN)
    also = argparse.ArgumentParser(add_help=False)
    also.add_argument("--also", action="append", default=[])
    parser = argparse.ArgumentParser(prog="needs_model.py", usage=__doc__, allow_abbrev=False)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("compute", parents=[common, also])
    commands.add_parser("check", parents=[common, also]).add_argument("--only", type=lambda v: [x.strip() for x in v.split(",")])
    commands.add_parser("suspects", parents=[common]).add_argument("file")
    v = commands.add_parser("verdict", parents=[common])
    v.add_argument("child", type=key_name)
    v.add_argument("parent", type=key_name)
    v.add_argument("rule", choices=RULES)
    v.add_argument("standing", choices=["valid", "invalid"])
    v.add_argument("--by", required=True)
    commands.add_parser("impact", parents=[common]).add_argument("id", type=key_name)
    commands.add_parser("rank", parents=[common])
    commands.add_parser("blind", parents=[common, also]).add_argument("file")
    commands.add_parser("kappa", parents=[common, also]).add_argument("file")
    a = parser.parse_args(argv)
    unknown = [c for c in getattr(a, "only", None) or [] if c not in CHECKS]
    if unknown:
        parser.error(f"--only names {', '.join(unknown) or 'nothing'}: the checks are {', '.join(CHECKS)}")
    if a.command == "verdict" and not a.by.strip():
        parser.error("--by names the reader")
    for folder in [a.dir, a.model, *getattr(a, "also", [])]:
        if not os.path.isdir(folder):
            parser.error(f"no folder {folder}")
    return a


def main(argv):
    a = arguments(argv)
    try:
        p = Pilot(a.dir, a.model)
        folders = [Folder(f, os.path.basename(os.path.abspath(f)) + "/") for f in getattr(a, "also", [])]
        if a.command == "compute":
            return compute(p, folders)
        if a.command == "check":
            return check(p, folders, a.only)
        if a.command == "suspects":
            return suspects(p, a.file)
        if a.command == "verdict":
            return verdict(p, (a.child, a.parent, a.rule), a.standing, a.by)
        if a.command == "impact":
            return impact(p, a.id)
        if a.command == "rank":
            return rank(p)
        if a.command == "blind":
            return blind(p, folders, a.file)
        return kappa(p, folders, a.file)
    except TableError as e:
        print(e)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
