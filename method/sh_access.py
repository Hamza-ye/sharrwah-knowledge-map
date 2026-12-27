"""The access layer to observed-sh: an extract generated from its registry, its exclusions and coverage check, a lookup
that returns pointers and quoted lines, the newer-capture check, and the fidelity check of the extract's keys
(studies/class-model/briefs/DR-access.md; corrected after its inspection, DR-access-fix.md).

Usage: python3 -I method/sh_access.py build [--only STRUCTURE ...] [--no-index]
       python3 -I method/sh_access.py coverage [--excluded FILE] [--files FILE]
       python3 -I method/sh_access.py lookup QUESTION [--top N] [--json | --brief] [--all FILE]
       python3 -I method/sh_access.py tree [en|ar] [URL_PREFIX] [--titles] | tree --check
       python3 -I method/sh_access.py newer [--registry FILE] [--dir DOMAIN_DIR] [--key KEY]
       python3 -I method/sh_access.py fidelity [--sample N] [--seed S] [--part PART]
       python3 -I method/sh_access.py recall [--set development|held-out] [--write FILE]
       python3 -I method/sh_access.py --self-test           runs method/test_sh_access.py

Everything is read from observed-sh's git objects at the pinned commit (COMMIT below), never from its working tree, so
a build gives the same bytes on any clone that holds the commit. observed-sh is read only.

build    reads observed-sh's registry (`index/structures.tsv`) at the commit and extracts every folder it lists, the
         default ones and the 17 older captures (each item carries the registry's `default`), plus the journeys and
         interactions: `index/runs.tsv`, `index/run-notes.tsv`, `index/structure-notes.tsv`, `index/visits.tsv`, each
         run's `actions.jsonl` and each step's `steps/NNN.text.txt`. It writes, under studies/class-model/access/:
           extract/<part>.jsonl  one item a line (not committed: regenerated; its counts and sha256 are committed);
           extract-parts.tsv     each part: items, bytes, sha256;
           extract-files.tsv     each file read: its folder, its form, how it was read, its items;
           shopify-excluded.tsv  each registry entry, file or part of a file left out, with its reason;
           help-manual-tree-<locale>.tsv  the Help Center's manual trees, each menu apart, in its own order;
           lookup.sqlite         the lookup's index (not committed: regenerated from the extract);
           same-value-places.tsv every place the index folds into another holding the same value (not committed).
         How a file is read (the tool's rules, by the file's own kind, never by its content's meaning):
           a .jsonl file   one item a row, keyed by its `at` where the folder's meta.json `view.rows` names the file
                           (observed-sh READING, "How to cite"), else by its line from 0; a row whose compact JSON is
                           over SPLIT bytes is held as its members instead (`--in` a pointer, Shopify's own keys and
                           order), a member over SPLIT split again, down to a value that is not a container;
           a .json file    a JSON document: as its lines (L1-L<n>) when it is SPLIT bytes or less on few lines, else
                           as its members by pointer, split the same way; one that does not parse is read as text;
           a Markdown file as its sections: a heading (#..######, outside fenced code) and the lines up to the next,
                           a section longer than CHUNK lines cut at a blank line; keyed L<a>-L<b>;
           other text      chunks of at most CHUNK lines, cut at a blank line where one falls (else at 2*CHUNK);
           a source copy   (`source.*`, `source/`) in a folder whose views read it: left out, its units are the
                           views' rows (listed in shopify-excluded.tsv); in a folder with no view, read as above;
           meta.json       its fields `title` and `caption` (META_TEXT), where it holds them: observed-sh's
                           capture/fidelity.py reads meta.json's fields outside its META_OWN as stating what a source
                           states; the rest left out (META_OWN: the capture's own words), each other field outside
                           META_OWN named in shopify-excluded.tsv, to be read in the file;
           bytes that are not UTF-8 text (protobuf, PDF, images): left out, listed.
         An item: {"key", "structure", "folder", "default", "file", "form", "unit", "origin", "trail", "value"}.
         `value` holds the file's bytes at the key (a row or member as JSON, lines as text); `origin` says whose
         words they are, in observed-sh's own words (platform, capture, rule, agent), as observed-sh states it for
         the file (Origins; extract.meta.json): "platform", or a word with the fields of each other word
         ("platform; capture: run, started"). Every other field is the tool's (extract.meta.json states each).
coverage exits 1 when a default registry folder, or a file in one, is neither extracted nor listed as left out.
lookup   prints pointers (structure, key) with their origin and quoted lines, ranked: at most --top groups (default
         10, at most 50), three pointers a group, three lines a pointer, a line cut at 300 characters (marked "…").
         It prints the words it dropped from the question, the files in a group that hold matching items no pointer
         names, how many matching items lie beyond the groups shown, and --all FILE writes every matching item,
         ranked, to FILE. --brief prints one line a group, its first pointer's key and first quoted line cut at
         200 characters, for a batch of questions; quote from the file at the key. The ranking (lookup()'s docstring): each term alone by BM25 over the index (an item's own
         words, and the words that place it: its trail, keys, path, the manual tree's titles), summed, times the
         share of the question's terms the item holds. Items are listed by the page they are a form of (an
         address), else by their place (their file, and a row's locator), never by a position across folders.
         Places of a structure holding the same value under the same names (byte for byte, the capture's `at`
         aside) are indexed once, a default folder's first, then the latest capture's, and every other place is
         listed in same-value-places.tsv, at the lines the pointer names. An older capture's item (a folder whose
         registry `default` is "no: <newer folder>") is its own pointer, marked with that default; nothing pairs it
         with another item (newer --key KEY finds its newer capture by identity).
         The ranking's constants can be set for a measurement, never for a run that is reported as the lookup's:
         SH_ACCESS_SPREAD (0.85), SH_ACCESS_COORD (1), SH_ACCESS_AGG (1), SH_ACCESS_DEPTH (all).
tree     prints the Help Center's manual trees, or the part under URL_PREFIX, each menu apart, each node with its key;
         --check counts where the pages' menus disagree on an order (none at the commit).
newer    DR-domain-design.md, section 6: for each observed-sh folder a domain row cites, the registry's `default`;
         lists each row whose folder it says is superseded ("no: <newer folder>"), with its key, and finds the cited
         item in the newer folder, read at the registry's commit, by what Shopify states about it (judge()): same,
         moved, changed, not there, or unjudged with its cause; then feeds the keys to method/domain_impact.py. Run
         alone, it writes studies/class-model/access/newer-captures.tsv. --key KEY judges one key.
fidelity reads every item's key back at the commit (check_item: domain_keys.located, the sha256, check_key on a schema
         type or member, check_list on a quote of the item). --sample N checks a seeded sample.
recall   runs the known-answer rows of one set (studies/class-model/access/known-answers.tsv; the held-out rows with
         SH_ACCESS_HELD_OUT=yes: the inspection ran them, so they are no longer blind) and scores them at 10 and 20,
         at the path and at the path and type: a hit is a pointer whose own path is expected (and, for a schema, whose
         type is one the row's evidence names, by name); --write FILE records each row, and each miss's cause by rule
         (cause()).
"""
import ast, csv, hashlib, io, json, os, random, re, sqlite3, subprocess, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import domain_keys as K  # noqa: E402
import runs_corpus  # noqa: E402

csv.field_size_limit(10**9)
COMMIT = "b22c71ed1065dea228b12ab9a43aa02d9eabaae6"
SH = K.REPOS["observed-sh"]
ACCESS = os.path.join(ROOT, "studies/class-model/access")
SPLIT = 4096          # bytes of compact JSON above which a row is held as its members
CHUNK = 60            # lines in a text item, at most (cut at a blank line; 2*CHUNK where none falls)
NAMEKEYS = ("name", "title", "label", "handle", "heading", "text", "key", "id")
REGISTRY = "index/structures.tsv"
RUN_TABLES = ["index/runs.tsv", "index/run-notes.tsv", "index/structure-notes.tsv", "index/visits.tsv"]
FIELDS = ["key", "structure", "folder", "default", "file", "form", "unit", "origin", "trail", "value"]
META_TEXT = ("title", "caption")     # meta.json's fields where it quotes a page's own words
PLACES = "same-value-places.tsv"


def paths(access=None):
    a = access or ACCESS
    return {"extract": os.path.join(a, "extract"), "parts": os.path.join(a, "extract-parts.tsv"),
            "files": os.path.join(a, "extract-files.tsv"), "excluded": os.path.join(a, "shopify-excluded.tsv"),
            "db": os.path.join(a, "lookup.sqlite"), "meta": os.path.join(a, "extract.meta.json"),
            "places": os.path.join(a, PLACES),
            "tree": lambda loc: os.path.join(a, f"help-manual-tree-{loc}.tsv")}


# --- reading observed-sh at the commit -------------------------------------------------------------------------------

def git(*args):
    p = subprocess.run(["git", "-C", SH, *args], capture_output=True)
    if p.returncode:
        raise SystemExit(f"git {' '.join(args)}: {p.stderr.decode()[:300]}")
    return p.stdout


def tree(commit, *prefixes):
    """[(path, blob id, size)] of the files under the prefixes at the commit, in git's order."""
    out = []
    raw = git("ls-tree", "-r", "-l", "-z", commit, "--", *prefixes)
    for rec in raw.split(b"\0"):
        if not rec:
            continue
        meta, _, path = rec.partition(b"\t")
        mode, kind, oid, size = meta.split()
        if kind == b"blob":
            out.append((path.decode("utf-8"), oid.decode(), int(size)))
    return out


def show(commit, path):
    return git("show", f"{commit}:{path}")


def read_tsv_bytes(data):
    rows = list(csv.reader(io.StringIO(data.decode("utf-8")), delimiter="\t", quoting=csv.QUOTE_NONE))
    head = rows[0]
    return [dict(zip(head, r)) for r in rows[1:]]


def registry(commit=COMMIT, data=None):
    return read_tsv_bytes(data if data is not None else show(commit, REGISTRY))


def meta_own(commit=COMMIT):
    """observed-sh's capture/fidelity.py META_OWN at the commit: the meta.json fields in the capture's own words. Its
    docstring: the others "state what a source states"."""
    src = show(commit, "capture/fidelity.py").decode("utf-8")
    m = re.search(r"^META_OWN = (\{.*?\})", src, re.S | re.M)
    return set(ast.literal_eval(m.group(1)))


# --- whose words an item holds ---------------------------------------------------------------------------------------

ORIGINS = ("platform", "capture", "rule", "agent")   # observed-sh's origin words (READING, "Contracts")


def compose(pairs, main=None):
    """An item's origin from its fields' (field, origin): the one word where every field has it; else the word of the
    contract's `*` (main) or of most fields, then each other word with its fields ("platform; capture: run"); where
    no word holds most fields, each word with its fields."""
    by = {}
    for f, o in pairs:
        by.setdefault(o, []).append(f)
    if not by:
        return main or ""
    if len(by) == 1:
        return next(iter(by))
    n = sum(len(v) for v in by.values())
    if main not in by:
        main = next((o for o, fs in by.items() if 2 * len(fs) > n), None)
    rank = lambda o: (ORIGINS.index(o) if o in ORIGINS else len(ORIGINS), o)  # noqa: E731
    rest = [f"{o}: {', '.join(by[o])}" for o in sorted(by, key=rank) if o != main]
    return "; ".join(([main] if main else []) + rest)


class Origins:
    """The origin of a folder's fields, as observed-sh states it: its meta.json `contract.fields` (each field's origin,
    `*` for the fields it does not name); for a file `view.rows` does not name, READING's rule ("Contracts": the
    capture's own records, its fields of origin capture, a `view.refs` position of origin rule)."""

    def __init__(self, meta):
        c = meta.get("contract") if isinstance(meta.get("contract"), dict) else {}
        f = c.get("fields") if isinstance(c.get("fields"), dict) else {}
        self.named = {k: v["origin"] for k, v in f.items() if isinstance(v, dict) and v.get("origin") and k != "*"}
        star = f.get("*")
        self.star = star.get("origin") if isinstance(star, dict) else None
        view = meta.get("view") if isinstance(meta.get("view"), dict) else {}
        self.refs = set(view.get("refs") or {})
        self.unstated = Counter()

    def field(self, k, records):
        if records:
            if k in self.refs:
                return "rule"
            o = self.named.get(k)
            return o if o in ("capture", "rule", "agent") else "capture"
        o = self.named.get(k) or self.star
        if o is None:                   # a view's field its contract does not name, and no `*`: READING, "Structures"
            self.unstated[k] += 1
            return "platform"
        return o

    def of(self, row, ptr, records):
        """A row's origin (ptr None), or a member's: the origin of the row's field its pointer is under."""
        if not isinstance(row, dict):
            return "capture" if records else (self.star or "platform")
        if ptr:
            return self.field(K.unptr(ptr.split("/")[1]), records)
        return compose([(k, self.field(k, records)) for k in row if k != "at"], "capture" if records else self.star)


ORIGIN_FROM = {
    "view": "its folder's meta.json contract.fields",
    "records": "READING, \"Contracts\": a file view.rows does not name holds the capture's own records (its fields "
               "capture, a view.refs position rule)",
    "rendering": "READING, \"Structures\": a file view.renderings names is ours, the extractor's reading of the source "
                 "(its rule in meta.json view.renderings)",
    "source": "READING, \"Structures\": source.* holds the platform's bytes, verbatim",
    "file": "capture/fidelity.py: files/, md/, content.html/, source/, answers/ are the folder's verbatim copies",
    "meta": "capture/fidelity.py: meta.json's fields outside META_OWN state what a source states",
    "run-record": "READING, \"Runs\": actions.jsonl, the run's record of each step (its intent, target, url, title, "
                  "outcome)",
    "step-text": "READING, \"Runs\": steps/NNN.text.txt, the text the page visibly showed after the step (a field's "
                 "value in brackets, as the page held it)",
}
VERBATIM = {"files", "md", "content.html", "source", "answers"}


def origin_from(file, form):
    """Where an item's origin is read, by its file's form (extract.meta.json, fields.origin.by_form)."""
    if form == "index-table":
        return f"{sidecar(file)} schema.fields"
    return ORIGIN_FROM.get(form, "")


# --- items -----------------------------------------------------------------------------------------------------------

def dumps(v):
    return json.dumps(v, ensure_ascii=False, separators=(",", ":"))


def name_of(v):
    if isinstance(v, dict):
        for k in NAMEKEYS:
            x = v.get(k)
            if isinstance(x, str) and x.strip():
                return x[:200]
    return None


def members(value, ptr, trail):
    """(pointer, value, trail) of a container's members, each over SPLIT split again, in Shopify's order."""
    here = name_of(value)
    t = trail + ([here] if here else [])
    pairs = value.items() if isinstance(value, dict) else enumerate(value)
    for k, v in pairs:
        if ptr == "" and k == "at":
            continue
        p = ptr + "/" + str(k).replace("~", "~0").replace("/", "~1")
        if isinstance(v, (dict, list)) and v and len(dumps(v).encode("utf-8")) > SPLIT:
            yield from members(v, p, t)
        else:
            yield p, v, t


def text_chunks(lines, markdown):
    """[(first, last, trail)] line spans (from 1) of a text file's items."""
    spans, heads = [], []
    if markdown:
        starts, fence = [], False
        for i, l in enumerate(lines):
            if re.match(r"^\s*(```|~~~)", l):
                fence = not fence
            elif not fence and K.PAGE_HEADING.match(l):
                starts.append(i)
        if not starts or starts[0] != 0:
            starts = [0] + starts
        bounds = list(zip(starts, starts[1:] + [len(lines)]))
    else:
        bounds = [(0, len(lines))]
    trail = {}
    for a, b in bounds:
        m = K.PAGE_HEADING.match(lines[a]) if markdown and a < len(lines) else None
        if m:
            level = len(m.group(1))
            trail = {k: v for k, v in trail.items() if k < level}
            trail[level] = m.group(2)[:200]
            t = [trail[k] for k in sorted(trail)]
        else:
            t = [trail[k] for k in sorted(trail)]
        i = a
        while i < b:
            j = min(b, i + CHUNK)
            if j < b:
                cut = next((x for x in range(j, min(b, i + 2 * CHUNK)) if not lines[x].strip()), None)
                j = cut + 1 if cut is not None else min(b, i + 2 * CHUNK)
            spans.append((i, j, t))
            i = j
    out = []
    for i, j, t in spans:
        while i < j and not lines[i].strip():
            i += 1
        while j > i and not lines[j - 1].strip():
            j -= 1
        if i < j:
            out.append((i + 1, j, t))
    return out


def loc_lines(a, b):
    return f"L{a}" if a == b else f"L{a}-L{b}"


def is_text(data):
    if b"\0" in data:
        return False
    try:
        data.decode("utf-8")
        return True
    except UnicodeDecodeError:
        return False


class Out:
    """The extract's parts and its records of what was read and left out."""

    def __init__(self, access, commit):
        self.p, self.commit = paths(access), commit
        os.makedirs(self.p["extract"], exist_ok=True)
        self.handles, self.counts, self.files, self.excluded = {}, Counter(), [], []
        self.unstated = Counter()

    def item(self, part, d):
        h = self.handles.get(part)
        if h is None:
            fp = os.path.join(self.p["extract"], part + ".jsonl")
            os.makedirs(os.path.dirname(fp), exist_ok=True)
            h = self.handles[part] = open(fp, "wb")
        h.write(dumps({f: d[f] for f in FIELDS}).encode("utf-8") + b"\n")
        self.counts[part] += 1

    def close(self):
        for h in self.handles.values():
            h.close()


def key_of(commit, path, loc, inside, value, text):
    sha = K.lines_sha(value) if text else K.json_sha(value)
    return K.key("observed-sh", path, loc, inside, sha, commit=commit)


def read_jsonl(out, part, base, path, data, view, form, origin):
    """Items of a JSON Lines file; returns their count. origin(row, pointer or None) gives an item's origin."""
    n = 0
    for i, line in enumerate(K.text_lines(data)):
        if not line.strip():
            continue
        row = json.loads(line)
        if view and isinstance(row, dict) and row.get("at") == "":
            # a view row whose `at` is empty (its source's root): a locator domain_keys cannot write, and the line
            # pointer /<i> may be another row's `at`; held as its line of text, L<i+1> (READING, "How to cite")
            out.item(part, dict(base, key=key_of(out.commit, path, f"L{i + 1}", None, line, True), file=path,
                                form=form, unit="lines", origin=origin(row, None), trail=[], value=line))
            n += 1
            continue
        loc = row["at"] if view and isinstance(row, dict) and isinstance(row.get("at"), str) else f"/{i}"
        if isinstance(row, (dict, list)) and len(dumps(row).encode("utf-8")) > SPLIT:
            for p, v, t in members(row, "", []):
                out.item(part, dict(base, key=key_of(out.commit, path, loc, p, v, False), file=path, form=form,
                                    unit="member", origin=origin(row, p), trail=t, value=v))
                n += 1
        else:
            out.item(part, dict(base, key=key_of(out.commit, path, loc, None, row, False), file=path, form=form,
                                unit="row", origin=origin(row, None), trail=[], value=row))
            n += 1
    return n


def read_text(out, part, base, path, data, form, origin):
    lines = K.text_lines(data)
    md = path.lower().endswith((".md", ".markdown"))
    n = 0
    for a, b, t in text_chunks(lines, md):
        v = "\n".join(lines[a - 1:b])
        out.item(part, dict(base, key=key_of(out.commit, path, loc_lines(a, b), None, v, True), file=path, form=form,
                            unit="lines", origin=origin, trail=t, value=v))
        n += 1
    return n


def read_json(out, part, base, path, data, form, origin):
    try:
        doc = json.loads(data.decode("utf-8"))
    except ValueError:
        return read_text(out, part, base, path, data, form, origin), "text (does not parse as JSON)"
    lines = K.text_lines(data)
    if len(data) <= SPLIT and len(lines) <= 2 * CHUNK or not isinstance(doc, (dict, list)) or not doc:
        return read_text(out, part, base, path, data, form, origin), "text (a JSON document of SPLIT bytes or less)"
    n = 0
    for p, v, t in members(doc, "", []):
        if p == "" or not p:
            continue
        out.item(part, dict(base, key=K.key("observed-sh", path, p, None, K.json_sha(v), commit=out.commit),
                            file=path, form=form, unit="member", origin=origin, trail=t, value=v))
        n += 1
    return n, "JSON members by pointer"


def part_of(structure):
    return structure


def folder_of(path, folders):
    parts = path.split("/")
    for i in range(len(parts) - 1, 0, -1):
        f = "/".join(parts[:i])
        if f in folders:
            return f
    return None


def build_registry(out, commit, only=None, reg_data=None):
    reg = registry(commit, reg_data)
    own = meta_own(commit)
    folders = {r["folder"]: r for r in reg}
    files = defaultdict(list)
    for path, oid, size in tree(commit, "structures"):
        f = folder_of(path, folders)
        if f:
            files[f].append((path, oid, size))
    for r in reg:
        if only and r["structure"] not in only:
            continue
        f = r["folder"]
        fl = files.get(f, [])
        datas = dict(runs_corpus.blobs(SH, [oid for _, oid, _ in fl]))
        meta = next((json.loads(datas[o]) for p, o, _ in fl if p == f + "/meta.json"), {})
        view = meta.get("view") or {}
        vrows, rend = set(view.get("rows") or {}), set(view.get("renderings") or {})
        has_view = bool(vrows)
        orig = Origins(meta)
        base = {"structure": r["structure"], "folder": f, "default": r["default"]}
        part = part_of(r["structure"])
        got = 0
        for path, oid, size in fl:
            rel, data = path[len(f) + 1:], datas[oid]
            if rel == "meta.json":
                text = [k for k in META_TEXT if isinstance(meta.get(k), str) and meta[k].strip()]
                others = [k for k in meta if k not in own and k not in text]
                rest = ("; its fields " + ", ".join(others) + " are outside META_OWN, which capture/fidelity.py "
                        "reads as stating what a source states: not extracted, read them in this file") if others else ""
                for k in text:
                    out.item(part, dict(base, key=K.key("observed-sh", path, K.ptr(k), None, K.json_sha(meta[k]),
                                                        commit=out.commit), file=path, form="meta", unit="member",
                                        origin="platform", trail=[], value=meta[k]))
                if text:
                    out.files.append((path, f, r["structure"], r["default"], "meta", "its fields " + ", ".join(text),
                                      len(text)))
                    got += len(text)
                    out.excluded.append((path, "fields", r["structure"], r["default"],
                                         "meta.json but its fields " + ", ".join(text) + ": the folder's provenance and "
                                         "description, in the capture's own words (capture/fidelity.py META_OWN: "
                                         "source, build, view, contract, counts, …)" + rest))
                else:
                    out.excluded.append((path, "file", r["structure"], r["default"],
                                         "the folder's provenance and description, in the capture's own words "
                                         "(capture/fidelity.py META_OWN: source, build, view, contract, counts, …)"
                                         + rest))
                continue
            source = bool(re.match(r"^source(\.|/|$)", rel))
            if source and has_view:
                out.excluded.append((path, "file", r["structure"], r["default"],
                                     "a source copy its folder's views read: its units are the views' rows "
                                     "(meta.json view.rows; what they leave out, view.omits)"))
                continue
            if not is_text(data):
                out.excluded.append((path, "file", r["structure"], r["default"],
                                     "bytes that are not UTF-8 text (" + (os.path.splitext(rel)[1] or "no extension")
                                     + "); " + ("its folder's views hold their reading" if has_view or
                                                any(p.endswith(".jsonl") for p, _, _ in fl)
                                                else "no text form of it is held in the folder")))
                continue
            form = "rendering" if rel in rend else ("source" if source else
                                                    ("view" if rel in vrows else
                                                     ("records" if rel.endswith(".jsonl") else "file")))
            if form in ("view", "records"):
                records = form == "records"
                fn = (lambda rec: lambda row, p: orig.of(row, p, rec))(records)
                fixed = "capture" if records else (orig.star or "platform")
            else:
                fixed = {"rendering": "rule", "source": "platform", "file": "platform"}[form]
                fn = (lambda o: lambda row, p: o)(fixed)
            if form == "file" and rel.split("/")[0] not in VERBATIM:
                out.unstated[f"{path} (a file outside the verbatim copies)"] += 1
            if rel.endswith(".jsonl"):
                n, how = read_jsonl(out, part, base, path, data, rel in vrows, form, fn), \
                    "rows by at" if rel in vrows else "rows by line"
            elif rel.endswith(".json"):
                n, how = read_json(out, part, base, path, data, form, fixed)
            else:
                n, how = read_text(out, part, base, path, data, form, fixed), \
                    "Markdown sections" if rel.lower().endswith((".md", ".markdown")) else "text chunks"
            out.files.append((path, f, r["structure"], r["default"], form, how, n))
            got += n
        for k, c in orig.unstated.items():
            out.unstated[f"{f}: field {k} (no contract field, no `*`)"] += c
        if got == 0 and r["default"] == "yes":
            out.excluded.append((f, "folder", r["structure"], r["default"],
                                 "no file of the folder holds text the extract reads (each file is listed above "
                                 "with its reason)"))
    return reg


def sidecar(path):
    return path[:-len(".tsv")] + ".meta.json"


def table_origin(commit, path):
    """A table's line's origin, from its sidecar's columns (`<table>.meta.json` schema.fields)."""
    fields = json.loads(show(commit, sidecar(path)))["schema"]["fields"]
    return compose([(x["name"], x["origin"]) for x in fields])


def build_runs(out, commit):
    """The journeys and interactions: the run tables, each run's actions.jsonl and each step's text.txt."""
    base = {"structure": "", "folder": "", "default": ""}
    wanted = [(p, o, s) for p, o, s in tree(commit, *RUN_TABLES)]
    for p, o, s in wanted:
        data = dict(runs_corpus.blobs(SH, [o]))[o]
        origin = table_origin(commit, p)
        lines, n = K.text_lines(data), 0
        for i, l in enumerate(lines[1:], start=2):
            if l.strip():
                out.item("runs/index-tables", dict(base, key=key_of(commit, p, f"L{i}", None, l, True), file=p,
                                                   form="index-table", unit="lines", origin=origin, trail=[],
                                                   value=l))
                n += 1
        out.files.append((p, "", "", "", "index-table", "lines (the header is line 1)", n))
    runs = tree(commit, "raw/runs")
    acts = [(p, o) for p, o, _ in runs if re.match(r"^raw/runs/[^/]+/actions\.jsonl$", p)]
    for (p, o), (_, data) in zip(acts, runs_corpus.blobs(SH, [o for _, o in acts])):
        n = read_jsonl(out, "runs/actions", base, p, data, False, "run-record", lambda row, ptr: "capture")
        out.files.append((p, "", "", "", "run-record", "rows by line", n))
    steps = [(p, o) for p, o, _ in runs if re.match(r"^raw/runs/[^/]+/steps/[^/]+\.text\.txt$", p)]
    for (p, o), (_, data) in zip(steps, runs_corpus.blobs(SH, [o for _, o in steps])):
        n = read_text(out, "runs/step-texts", base, p, data, "step-text", "platform") if is_text(data) else 0
        out.files.append((p, "", "", "", "step-text", "text chunks", n))


# --- the Help Center's manual trees ----------------------------------------------------------------------------------

HELP = "structures/shopify/help-center/help.shopify.com@en-ar"


def menu_name(urls):
    """A menu's name: the path its top entries' addresses share (their common leading segments)."""
    segs = [u.strip("/").split("/") for u in urls if isinstance(u, str) and u]
    common = []
    for parts in zip(*segs):
        if len(set(parts)) != 1:
            break
        common.append(parts[0])
    return "/" + "/".join(common)


def merged(seqs):
    """The order every list states (each menu lists a node's children, some menus fewer of them): an entry before
    another wherever a list holds both so; the menus never disagree (sh_access.py tree --check)."""
    after, seen = defaultdict(set), []
    for q in seqs:
        for a, b in zip(q, q[1:]):
            after[a].add(b)
        for u in q:
            if u not in seen:
                seen.append(u)
    indeg = Counter(b for a in after for b in after[a])
    out, ready = [], [u for u in seen if not indeg[u]]
    while ready:
        u = ready.pop(0)
        out.append(u)
        for b in sorted(after[u], key=seen.index):
            indeg[b] -= 1
            if not indeg[b]:
                ready.append(b)
                ready.sort(key=seen.index)
    return out + [u for u in seen if u not in out]


def menus_of(data):
    """{menu: (lists, first)} in the order the menus' first pages are in the file (the capture's order: no menu states
    one): for each menu (named by menu_name of its top entries), the lists of each node's children its pages state
    (None for the top), and where each node is first stated (row at, pointer, node)."""
    menus = {}
    for line in K.text_lines(data):
        r = json.loads(line)
        menu = r.get("menu")
        if not isinstance(menu, list):
            continue
        name = menu_name([nd.get("url") for nd in menu])
        lists, first = menus.setdefault(name, (defaultdict(list), {}))

        def walk(nodes, parent, ptr):
            lists[parent].append([nd.get("url") for nd in nodes])
            for i, nd in enumerate(nodes):
                u = nd.get("url")
                p = f"{ptr}/{i}"
                if u not in first:
                    first[u] = (r["at"], p, nd)
                if isinstance(nd.get("children"), list):
                    walk(nd["children"], u, p + "/children")
        walk(menu, None, "/menu")
    return menus


def manual_tree(commit, locale, data=None, md=None):
    """[(menu, depth, title, url, has_children, key, md)]: each page's `menu` (its loader data) states the top of its
    menu and the children of each node on the way to the page. The pages state three menus (the manual, partners,
    affiliates), each held apart, in the order its first page is in routes-<locale>.jsonl; within a menu, each
    node's children in the order its pages' menus state them (merged), each node keyed at the first row whose menu
    holds it."""
    path = f"{HELP}/routes-{locale}.jsonl"
    data = show(commit, path) if data is None else data
    md = {p for p, _, _ in tree(commit, f"{HELP}/md")} if md is None else md
    out = []
    for name, (lists, first) in menus_of(data).items():
        children = {p: merged(q) for p, q in lists.items() if p is not None}
        done = set()

        def emit(u, depth):
            if u in done:
                return
            done.add(u)
            at, p, nd = first[u]
            k = K.key("observed-sh", path, at, p, K.json_sha(nd), commit=commit)
            mdp = f"{HELP}/md{u}.md"
            out.append((name, depth, nd.get("title", ""), u, str(nd.get("hasChildren", "")), k,
                        mdp if mdp in md else ""))
            for c in children.get(u, []):
                emit(c, depth + 1)
        for u in merged(lists[None]):
            emit(u, 0)
    return out


def tree_check(commit=COMMIT):
    """Whether each menu's pages agree on each node's children's order: the pairs two pages list in opposite order (0
    where they agree), and the parents whose pages list different children (some list fewer)."""
    bad = 0
    for loc in ("en", "ar"):
        menus = menus_of(show(commit, f"{HELP}/routes-{loc}.jsonl"))
        opposite, differ, parents = 0, 0, 0
        for name, (lists, _) in menus.items():
            for p, seqs in lists.items():
                parents += 1
                pairs = set()
                for q in seqs:
                    pairs |= {(q[a], q[b]) for a in range(len(q)) for b in range(a + 1, len(q))}
                opposite += sum(1 for a, b in pairs if (b, a) in pairs)
                differ += len({tuple(q) for q in seqs}) > 1
        print(f"{loc}: {len(menus)} menus ({', '.join(menus)}), {parents} parents in them; {differ} whose pages list "
              f"different children; {opposite} pair(s) of children listed in opposite order")
        bad += opposite
    return 1 if bad else 0


def write_tree(access, commit):
    for loc in ("en", "ar"):
        rows = manual_tree(commit, loc)
        with open(paths(access)["tree"](loc), "w", encoding="utf-8", newline="") as f:
            f.write("menu\tdepth\ttitle\turl\thas_children\tkey\tmd\n")
            for r in rows:
                f.write("\t".join(K.esc(x) if isinstance(x, str) else str(x) for x in r) + "\n")


# --- build -----------------------------------------------------------------------------------------------------------

def sha_file(fp):
    h, n = hashlib.sha256(), 0
    with open(fp, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
            n += len(b)
    return h.hexdigest(), n


def write_tsv(fp, head, rows):
    with open(fp, "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(head) + "\n")
        for r in rows:
            f.write("\t".join(K.esc(x) if isinstance(x, str) else str(x) for x in r) + "\n")


META = {
    "what": "observed-sh's registry extracted at the pinned commit, one item a line (method/sh_access.py build)",
    "commit": COMMIT,
    "split_bytes": SPLIT, "chunk_lines": CHUNK,
    "fields": {
        "key": {"origin": "rule", "rule": "domain_keys.key(): observed-sh@<commit>:<path> <at or line pointer or "
                                          "L<a>-L<b>> [--in <pointer>] sha256:<hex>, the sha256 of the value (JSON "
                                          "written compactly, or the lines joined by newlines)"},
        "structure": {"origin": "capture", "from": "index/structures.tsv structure (observed-sh's finding aid)"},
        "folder": {"origin": "capture", "from": "index/structures.tsv folder"},
        "default": {"origin": "capture", "from": "index/structures.tsv default"},
        "file": {"origin": "rule", "rule": "the file's path in observed-sh"},
        "form": {"origin": "rule", "rule": "view (a file meta.json view.rows names), rendering (view.renderings: the "
                                           "extractor's reading), records (a .jsonl file view.rows does not name), "
                                           "file (another file of the folder: its verbatim copies), source (a source "
                                           "copy in a folder with no view), meta (meta.json's title or caption), "
                                           "index-table, run-record (actions.jsonl), step-text"},
        "unit": {"origin": "rule", "rule": "row, member (of a row or document over split_bytes; meta.json's field), "
                                           "lines (a text file's lines, or a view row whose `at` is empty, held as its "
                                           "line)"},
        "origin": {"origin": "rule", "rule": "whose words the value holds, in observed-sh's origin words (platform, "
                                             "capture, rule, agent: READING, \"Contracts\"), as observed-sh states it "
                                             "for the item's file, by its form (by_form). One "
                                             "word where all the item's fields have it; else the word of the "
                                             "contract's `*` or of most fields, then each other word with its fields "
                                             "(\"platform; capture: run, started\"); else each word with its fields. "
                                             "A row's `at` is always the capture's (where the row was read), and is "
                                             "left out of a row's origin",
                   "by_form": {
                       "view": "each field's origin in its folder's meta.json contract.fields (a field it does not "
                               "name: its `*`; neither: platform, READING \"Structures\": a view row is what its `at` "
                               "points to in the source, as the source states it); a member: the origin of the row's "
                               "field it is under",
                       "records": "capture, a view.refs field rule, a field contract.fields names capture, rule or "
                                  "agent as it says (READING, \"Contracts\": a file view.rows does not name holds the "
                                  "capture's own records)",
                       "rendering": "rule (READING, \"Structures\": ours, the extractor's reading of the source, its "
                                    "rule in view.renderings)",
                       "source": "platform (READING, \"Structures\": source.* the platform's bytes, verbatim)",
                       "file": "platform (capture/fidelity.py: files/, md/, content.html/, source/, answers/ are the "
                               "folder's verbatim copies)",
                       "meta": "platform (capture/fidelity.py: meta.json's fields outside META_OWN state what a source "
                               "states)",
                       "index-table": "its columns' origins in the table's sidecar, index/<table>.meta.json "
                                      "schema.fields",
                       "run-record": "capture (READING, \"Runs\": actions.jsonl, the run's record of each step)",
                       "step-text": "platform (READING, \"Runs\": the text the page visibly showed after the step; a "
                                    "field's value in brackets is what the field held, which the capture may have "
                                    "typed)"}},
        "trail": {"origin": "rule", "rule": "a member's: the name, title, label, handle, heading, text, key or id its "
                                            "row and containers state on the way to it; a Markdown section's: its "
                                            "headings. The file's words, placed by the tool, for finding"},
        "value": {"origin": "as the item's `origin` states",
                  "at": "the key's locator: the row or member as the file holds it (a view row keeps its `at`, the "
                        "capture's), or the lines"},
    },
}


def build(access=None, commit=COMMIT, only=None, index=True):
    p = paths(access)
    out = Out(access, commit)
    if not only and os.path.isdir(p["extract"]):
        import shutil
        shutil.rmtree(p["extract"])
        os.makedirs(p["extract"])
    build_registry(out, commit, only)
    if not only:
        build_runs(out, commit)
    out.close()
    parts = []
    for part in sorted(out.counts):
        sha, n = sha_file(os.path.join(p["extract"], part + ".jsonl"))
        parts.append((part + ".jsonl", out.counts[part], n, sha))
    for k, c in sorted(out.unstated.items()):
        print(f"origin not stated by observed-sh, set by form: {k}: {c} item(s)")
    if only:
        for r in parts:
            print("\t".join(map(str, r)))
        return parts
    write_tsv(p["parts"], ["part", "items", "bytes", "sha256"], parts)
    write_tsv(p["files"], ["file", "folder", "structure", "default", "form", "read_as", "items"], out.files)
    write_tsv(p["excluded"], ["entry", "scope", "structure", "default", "reason"], out.excluded)
    with open(p["meta"], "w", encoding="utf-8") as f:
        json.dump(META, f, ensure_ascii=False, indent=1)
        f.write("\n")
    write_tree(access, commit)
    if index:
        build_index(access)
    return parts


# --- coverage --------------------------------------------------------------------------------------------------------

def read_tsv(fp):
    with open(fp, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def coverage(access=None, commit=COMMIT, excluded=None, files=None, quiet=False):
    """(problems, counts): every default registry folder, and every file in one, is extracted or listed out."""
    p = paths(access)
    reg = registry(commit)
    ex = read_tsv(excluded or p["excluded"])
    got = read_tsv(files or p["files"])
    ex_folder = {r["entry"]: r["reason"] for r in ex if r["scope"] == "folder"}
    ex_file = {r["entry"]: r["reason"] for r in ex if r["scope"] == "file"}
    items_by_folder, file_items = Counter(), {}
    for r in got:
        items_by_folder[r["folder"]] += int(r["items"])
        file_items[r["file"]] = int(r["items"])
    folders = {r["folder"]: r for r in reg}
    in_folder = defaultdict(list)
    for path, _, _ in tree(commit, "structures"):
        f = folder_of(path, folders)
        if f:
            in_folder[f].append(path)
    problems, counts = [], Counter()
    for r in reg:
        if r["default"] != "yes":
            continue
        f = r["folder"]
        if items_by_folder[f] > 0:
            counts["extracted"] += 1
        elif f in ex_folder:
            counts["excluded: " + ex_folder[f][:60]] += 1
        else:
            problems.append(f"{f}: a default registry folder neither extracted nor listed out")
        for path in in_folder[f]:
            if path in file_items:
                counts["files read"] += 1
            elif path in ex_file:
                counts["files left out"] += 1
            elif f in ex_folder:
                counts["files in a folder left out"] += 1
            else:
                problems.append(f"{path}: a file of a default folder neither read nor listed out")
    if not quiet:
        for x in problems:
            print("FAIL", x)
        for k, v in sorted(counts.items()):
            print(f"{v}\t{k}")
        print(f"{sum(1 for r in reg if r['default'] == 'yes')} default registry rows; {len(problems)} problem(s)")
    return problems, counts


# --- the lookup's index ----------------------------------------------------------------------------------------------

STOP = set("""a about above after again against all am an and any are as at be because been before being below between
both but by can could did do does doing down during each few for from further had has have having he her here hers
herself him himself his how i if in into is it its itself just me more most my myself no nor not now of off on once
only or other our ours ourselves out over own same she should so some such than that the their theirs them themselves
then there these they this those through to too under until up very was we were what when where which while who whom
why will with would you your yours yourself yourselves s t""".split())   # the Snowball English stop words, cut down
CLASS = {"shopify", "salla", "zid", "woocommerce", "bigcommerce"}   # the reference class's names: dropped by the
#                                                                     tool's rule, and printed as dropped


def norm_text(s):
    """The text the index reads: identifiers cut where their case or underscores change (availableForSale, SHOP_UPDATE),
    Markdown's escapes dropped. The quoted lines are always the value's own."""
    s = re.sub(r"\\([\\`*_{}\[\]()#+.!|-])", r"\1", s)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", s)
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1 \2", s)
    return s.replace("_", " ")


def leaves(v, ptr="", row=True):
    """(pointer, string) for every string a JSON value holds, in its order (a row's `at`, the capture's, left out)."""
    if isinstance(v, dict):
        for k, x in v.items():
            if row and ptr == "" and k == "at":
                continue
            yield from leaves(x, ptr + "/" + str(k).replace("~", "~0").replace("/", "~1"), row)
    elif isinstance(v, list):
        for i, x in enumerate(v):
            yield from leaves(x, f"{ptr}/{i}", row)
    elif isinstance(v, str):
        yield ptr, v


def keys_of(v, top=True):
    if isinstance(v, dict):
        for k, x in v.items():
            if not (top and k == "at"):
                yield str(k)
            yield from keys_of(x, False)
    elif isinstance(v, list):
        for x in v:
            yield from keys_of(x, False)


def quotable(item):
    """(locator, text) of an item's quotable lines: a text item's lines (L<n>), a JSON item's strings (its key's
    --in, then the string's own pointer)."""
    k = K.parse_key(item["key"])
    if item["unit"] == "lines":
        m = K.LINES.match(k["loc"])
        a = int(m.group(1))
        return [(f"L{a + i}", l) for i, l in enumerate(item["value"].split("\n")) if l.strip()]
    base = k["inside"] or ""
    out = []
    for p, s in leaves(item["value"], "", item["unit"] == "row"):
        for j, l in enumerate(s.split("\n")):
            if l.strip():
                out.append((base + p, l))
    return out


def older_folder(default):
    return default[4:].strip() if default.startswith("no:") else None


def tree_titles(access=None):
    """{md path: [titles of the node's ancestors and itself]} from the manual trees (Shopify's navigation)."""
    out = {}
    for loc in ("en", "ar"):
        fp = paths(access)["tree"](loc)
        if not os.path.isfile(fp):
            continue
        stack = []
        for r in read_tsv(fp):
            d = int(r["depth"])
            stack = stack[:d] + [K.unesc(r["title"])]
            if r["md"]:
                out[r["md"]] = list(stack)
    return out


HELP_MD = re.compile(r"^structures/shopify/help-center/[^/]+/md/(.+)\.md$")
ADDRESS = re.compile(r"^(https?://[^#|\s]+)")


def address_of(file, loc):
    """The address an item is a form of, where it states one: a view row whose `at` begins with the address it was
    read from (the Help Center's routes, links and notes), a Help Center page's Markdown form (its file is the .md
    answer for the address, help-center meta.json `source`). The lookup lists a page's forms together (READING, "A
    published page": read both forms of an address where both are held)."""
    m = HELP_MD.match(file)
    if m:
        return "https://help.shopify.com/" + m.group(1)
    m = ADDRESS.match(loc or "")
    return re.sub(r"\.md$", "", m.group(1)) if m else None


def group_of(file, folder, structure, loc, lines):
    """The group a lookup lists an item in: the page it is a form of (address_of), else its place: its file, and a
    row's locator. Never a position across folders: the same locator in another folder (another version, build or
    capture) can hold another item (a schema's types by index), so it is another group."""
    adr = address_of(file, loc)
    if adr:
        return adr
    return file + ("" if lines else f" {loc}")


def captured_order(commit=COMMIT, reg=None):
    """{folder: rank}: the registry's folders, the latest capture first (its `captured`), then the registry's order."""
    reg = registry(commit) if reg is None else reg
    pos = {r["folder"]: i for i, r in enumerate(reg)}
    order = sorted(reg, key=lambda r: (r.get("captured", ""), -pos[r["folder"]]), reverse=True)
    return {r["folder"]: i for i, r in enumerate(order)}


def words_of(it, k):
    """(body, ctx): an item's own words (its strings, or its lines), and the words that place it (its trail, the
    manual tree's titles for a Help Center page, its keys, its path within its structure, a row's `at`)."""
    v = it["value"]
    if isinstance(v, str):
        body, keys = v, []
    else:
        body = " ".join([x for _, x in leaves(v, "", it["unit"] == "row")] +
                        ([] if isinstance(v, (dict, list)) else [dumps(v)]))
        keys = list(keys_of(v, it["unit"] == "row"))
    rel = it["file"][len(it["folder"]) + 1:] if it["folder"] else it["file"]
    where = " ".join([it["structure"].split("/")[-1], os.path.basename(it["folder"]), rel] +
                     ([] if K.LINES.match(k["loc"]) else [k["loc"]]))
    return body, " ".join(it["trail"] + keys + [re.sub(r"[/@._#|~-]+", " ", where)])


def bare(it):
    """The item's value without the capture's `at` (a whole view row's): the bytes two places must share to fold."""
    v = it["value"]
    if it["unit"] == "row" and isinstance(v, dict) and "at" in v:
        v = {k: x for k, x in v.items() if k != "at"}
    return dumps(v)


def member_key(k):
    """A member's own key: the last segment of its pointer that is not a list index (`/fields/3` is fields, `/id` id)."""
    p = k["inside"] if k["inside"] is not None else (k["loc"] if k["loc"].startswith("/") else "")
    return next((K.unptr(s) for s in reversed(p.split("/")[1:]) if not s.isdigit()), "")


def same_value(it, k):
    """The signature of the places the index folds into one: the same structure, unit, origin and trail, a member's
    own key (member_key), and the same value byte for byte (bare())."""
    return hashlib.sha256("\0".join([it["structure"], it["unit"], it["origin"], "\x1f".join(it["trail"]),
                                     member_key(k) if it["unit"] == "member" else "", bare(it)])
                          .encode("utf-8")).digest()


def is_current(default):
    return default in ("yes", "")


def build_index(access=None, commit=COMMIT, reg=None):
    """lookup.sqlite: each item's words (words_of), every folder's, an older capture's marked by its `default`. The
    places of a structure holding the same value under the same names (same_value) are indexed once: at a default folder before an older
    capture, then the latest capture (captured_order); every other place is a line of same-value-places.tsv (shown
    key, place key, the place's default), the lines of each shown item together, and `places` names them."""
    p = paths(access)
    for fp in (p["db"], p["places"]):
        if os.path.exists(fp):
            os.remove(fp)
    db = sqlite3.connect(p["db"])
    db.executescript("""
        PRAGMA journal_mode=OFF; PRAGMA synchronous=OFF;
        CREATE TABLE items(id INTEGER PRIMARY KEY, part TEXT, off INTEGER, file TEXT, structure TEXT, folder TEXT,
                           loc TEXT, inside TEXT, sha TEXT, origin TEXT, deflt TEXT, unit TEXT);
        CREATE TABLE places(id INTEGER PRIMARY KEY, n INTEGER, first INTEGER, last INTEGER);
        CREATE TABLE folded(file TEXT, loc TEXT, inside TEXT, id INTEGER);
        CREATE TABLE files(file TEXT PRIMARY KEY, origin_from TEXT);
        CREATE VIRTUAL TABLE fts USING fts5(body, ctx, content='', tokenize='porter unicode61 remove_diacritics 2');
    """)
    db.executemany("INSERT OR REPLACE INTO files VALUES (?,?)",
                   [(r["file"], origin_from(r["file"], r["form"])) for r in read_tsv(p["files"])])
    titles = tree_titles(access)
    rank = captured_order(commit, reg)
    n, line = 0, 1
    pf = open(p["places"], "w", encoding="utf-8", newline="")
    pf.write("shown\tkey\tdefault\n")
    for part in [r["part"] for r in read_tsv(p["parts"])]:
        fp = os.path.join(p["extract"], part)
        offs, off = [], 0
        with open(fp, "rb") as f:
            for ln in f:
                offs.append(off)
                off += len(ln)
        with open(fp, "rb") as f:
            sort_keys = []
            for i, o in enumerate(offs):
                f.seek(o)
                it = json.loads(f.readline())
                sort_keys.append((not is_current(it["default"]), rank.get(it["folder"], -1), i))
            order = [x[2] for x in sorted(sort_keys)]
            del sort_keys
            bi, bf, bd, seen, folded = [], [], [], {}, defaultdict(list)
            for i in order:
                f.seek(offs[i])
                it = json.loads(f.readline())
                k = K.parse_key(it["key"])
                sig = same_value(it, k)
                if sig in seen:
                    folded[seen[sig][0]].append((it["key"], it["default"]))
                    bd.append((it["file"], k["loc"], k["inside"] or "", seen[sig][0]))
                    continue

                body, ctx = words_of(it, k)
                ctx_t = ctx + " " + " ".join(titles.get(it["file"], []))
                n += 1
                seen[sig] = (n, offs[i])
                bi.append((n, part, offs[i], it["file"], it["structure"], it["folder"], k["loc"], k["inside"] or "",
                           k["sha"], it["origin"], it["default"], it["unit"]))
                bf.append((n, norm_text(body), norm_text(ctx_t)))
                if len(bi) >= 20000:
                    db.executemany("INSERT INTO items VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", bi)
                    db.executemany("INSERT INTO fts(rowid, body, ctx) VALUES (?,?,?)", bf)
                    db.executemany("INSERT INTO folded VALUES (?,?,?,?)", bd)
                    bi, bf, bd = [], [], []
            db.executemany("INSERT INTO items VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", bi)
            db.executemany("INSERT INTO fts(rowid, body, ctx) VALUES (?,?,?)", bf)
            db.executemany("INSERT INTO folded VALUES (?,?,?,?)", bd)
            shown_off = {v[0]: v[1] for v in seen.values() if v[0] in folded}
            del seen
            rows = []
            for sid in sorted(folded):
                pl = folded[sid]
                f.seek(shown_off[sid])
                shown = json.loads(f.readline())["key"]
                rows.append((sid, len(pl), line + 1, line + len(pl)))
                for key, d in pl:
                    pf.write(f"{shown}\t{key}\t{K.esc(d)}\n")
                line += len(pl)
            db.executemany("INSERT INTO places VALUES (?,?,?,?)", rows)
            db.commit()
    pf.close()
    db.executescript("CREATE INDEX items_at ON items(file, loc); CREATE INDEX folded_at ON folded(file, loc);")
    db.execute("INSERT INTO fts(fts) VALUES ('optimize')")
    db.commit()
    db.close()
    return n


# --- the lookup ------------------------------------------------------------------------------------------------------

DOMAIN_ID = re.compile(r"\bDR[A-Z]?-[A-Z0-9]+-\d+\b")   # the domain's own ids (DRE-STO-1): references, not words


def terms_of(q):
    """(terms, dropped): the question's words the index is asked for, and each word left out, with the tool's reason
    (a domain record's id, a reference platform's name, a stop word, one letter)."""
    dropped = [(m, "a domain record's id") for m in DOMAIN_ID.findall(q)]
    q = DOMAIN_ID.sub(" ", q)
    raw = []
    for w in re.findall(r"[^\W_]+", q):
        if w.lower() in CLASS:
            dropped.append((w, "a reference platform's name"))
        else:
            raw.append(w)
    toks = re.findall(r"[^\W_]+", norm_text(" ".join(raw)).lower())
    out = []
    for t in toks:
        why = ("a stop word" if t in STOP else "a reference platform's name" if t in CLASS else
               "one letter" if len(t) < 2 and not t.isdigit() else None)
        if why:
            if (t, why) not in dropped:
                dropped.append((t, why))
        elif t not in out:
            out.append(t)
    return out, dropped


def stem(t):
    """A light stem, for choosing which lines to quote (the index stems with Porter)."""
    for suf in ("ations", "ation", "ings", "ing", "ies", "ied", "ers", "er", "ed", "es", "s", "ly"):
        if len(t) > len(suf) + 2 and t.endswith(suf):
            return t[:-len(suf)]
    return t


def quote_term(t):
    return '"' + t.replace('"', '""') + '"'


def read_item(access, part, off, cache={}):
    fp = os.path.join(paths(access)["extract"], part)
    h = cache.get(fp)
    if h is None:
        h = cache[fp] = open(fp, "rb")
    h.seek(off)
    return json.loads(h.readline())


def quote(item, stems, most=3, width=300):
    """The item's lines that hold the most of the question's terms (each stem counted once), verbatim, cut at width."""
    best = []
    q = quotable(item)
    for i, (loc, l) in enumerate(q):
        toks = set(stem(t) for t in re.findall(r"[^\W_]+", norm_text(l).lower()))
        hit = sum(1 for s in stems if s in toks)
        if hit:
            best.append((-hit, i, loc, l))
    if not best:
        best = [(0, 0, q[0][0], q[0][1])] if q else []
    best.sort()
    return [(loc, l if len(l) <= width else l[:width] + "…") for _, _, loc, l in best[:most]]


DEPTH = int(os.environ.get("SH_ACCESS_DEPTH", "100000000"))   # how many of a term's best items count for it
COORD = float(os.environ.get("SH_ACCESS_COORD", "1"))   # the power of the share of the question's terms an item holds
AGG = tuple(float(x) for x in os.environ.get("SH_ACCESS_AGG", "1").split(","))  # a group's best items' weights
SPREAD = float(os.environ.get("SH_ACCESS_SPREAD", "0.85"))  # each further group of a structure already listed counts this much less
POOL = 6000           # the best matching items the groups are formed from; every match is in --all


def key_from(file, loc, inside, sha):
    return K.key("observed-sh", file, loc, inside or None, sha, commit=COMMIT)


def lookup(question, top=10, access=None, depth=3, all_to=None):
    """{question, terms, dropped, matches, pooled, groups, listed, results: [{rank, structure, file, group, pointers,
    unlisted}]}. Each term of the question is ranked alone (BM25 over an item's own words and the words that place
    it); an item's score is the sum over the terms it holds, times the share of the question's terms it holds
    ((1 + m) / (1 + n)). The best POOL items are gathered by the page they are a form of (an address), else by their
    row or file, at most `depth` pointers a group (one per file in a page's group); a group's score counts SPREAD less
    for each group of its structure already listed, so that one structure does not fill the page. What the bounds
    leave out stays reachable: each group names the files holding its matching items no pointer names
    (`unlisted`), the totals say how many items match, and all_to (--all) writes every match, ranked."""
    top = max(1, min(50, top))
    db = sqlite3.connect(paths(access)["db"])
    terms, dropped = terms_of(question)
    got = {t: dict(db.execute("SELECT rowid, -bm25(fts, 1.0, 1.0) FROM fts WHERE fts MATCH ? ORDER BY "
                              "bm25(fts, 1.0, 1.0) LIMIT ?", (quote_term(t), DEPTH)))
           for t in terms}
    cands = set().union(*got.values()) if got else set()
    n = max(1, len(terms))
    final = {}
    for i in cands:
        s = sum(got[t].get(i, 0.0) for t in terms)
        m = sum(1 for t in terms if i in got[t])
        if s:
            final[i] = s * ((1 + m) / (1 + n)) ** COORD
    ranked = sorted(final, key=lambda i: (-final[i], i))
    stems = [stem(t) for t in terms]
    groups, gscore, gstruct, gn, files, gall = {}, {}, {}, {}, defaultdict(set), defaultdict(Counter)
    for i in ranked[:POOL]:
        row = db.execute("SELECT part, off, file, structure, folder, loc, inside, sha, origin, deflt FROM items "
                         "WHERE id=?", (i,)).fetchone()
        file = row[2]
        grp = group_of(file, row[4], row[3], row[5], bool(K.LINES.match(row[5])) and not row[6])
        if grp not in groups:
            groups[grp], gscore[grp], gstruct[grp], gn[grp] = [], final[i], row[3], 1
        elif gn[grp] < len(AGG):        # a group's score: its best items, each weighted by AGG
            gscore[grp] += final[i] * AGG[gn[grp]]
            gn[grp] += 1
        gall[grp][file] += 1
        if len(groups[grp]) < depth and not (grp.startswith("http") and file in files[grp]):
            groups[grp].append((i, row))
            files[grp].add(file)
    chosen, used = [], Counter()
    left = sorted(groups, key=lambda g: (-gscore[g], g))
    while left and len(chosen) < top:
        best = max(left[:200], key=lambda g: (gscore[g] * SPREAD ** used[gstruct[g]], -left.index(g)))
        left.remove(best)
        chosen.append(best)
        used[gstruct[best]] += 1
    results, listed = [], 0
    for r, g in enumerate(chosen, start=1):
        ptrs, named = [], Counter()
        for i, (part, off, file, structure, folder, loc, inside, sha, origin, deflt) in groups[g]:
            it = read_item(access, part, off)
            pl = db.execute("SELECT n, first, last FROM places WHERE id=?", (i,)).fetchone()
            of = db.execute("SELECT origin_from FROM files WHERE file=?", (file,)).fetchone()
            ptrs.append({"key": it["key"], "score": round(final[i], 4), "origin": origin,
                         "origin_from": of[0] if of else "", "default": deflt, "quotes": quote(it, stems),
                         "same_value_places": pl[0] if pl else 0,
                         "same_value_at": f"{PLACES} L{pl[1]}-L{pl[2]}" if pl else ""})
            named[file] += 1
        listed += len(ptrs)
        unlisted = [(f, c - named[f]) for f, c in gall[g].items() if c > named[f]]
        results.append({"rank": r, "structure": gstruct[g], "file": groups[g][0][1][2], "group": g,
                        "pointers": ptrs, "unlisted": unlisted})
    if all_to:
        with open(all_to, "w", encoding="utf-8", newline="") as f:
            f.write("rank\tscore\tgroup\tkey\torigin\tdefault\n")
            for j in range(0, len(ranked), 900):
                ids = ranked[j:j + 900]
                rows = {x[0]: x[1:] for x in db.execute(
                    "SELECT id, file, structure, folder, loc, inside, sha, origin, deflt FROM items WHERE id IN (" +
                    ",".join("?" * len(ids)) + ")", ids)}
                for k, i in enumerate(ids, start=j + 1):
                    file, structure, folder, loc, inside, sha, origin, deflt = rows[i]
                    grp = group_of(file, folder, structure, loc, bool(K.LINES.match(loc)) and not inside)
                    f.write("\t".join([str(k), f"{final[i]:.4f}", K.esc(grp), key_from(file, loc, inside, sha),
                                       K.esc(origin), K.esc(deflt)]) + "\n")
    db.close()
    return {"question": question, "terms": terms, "dropped": dropped, "matches": len(final),
            "pooled": min(len(ranked), POOL), "groups": len(groups), "listed": listed, "results": results}


def print_lookup(res, all_to=None, brief=False):
    print(f"question: {res['question']}")
    if brief:      # one line a group, for a batch: its first pointer's key and first quoted line
        for r in res["results"]:
            p = r["pointers"][0]
            q = p["quotes"][0][1] if p["quotes"] else ""
            more = len(r["pointers"]) - 1
            print(f"{r['rank']}. {p['key']}" + ("  (an older capture)" if not is_current(p["default"]) else "")
                  + f"  | {q[:200]}" + ("…" if len(q) > 200 else "") + (f"  (+{more} in the group)" if more else ""))
        print(f"{res['matches']} item(s) hold a term; {len(res['results'])} group(s) shown")
        return
    print(f"terms: {' '.join(res['terms'])}")
    if res["dropped"]:
        print("dropped from the question: " + ", ".join(f"{w} ({why})" for w, why in res["dropped"]))
    for r in res["results"]:
        print(f"{r['rank']}. {r['structure'] or '(no structure: ' + r['file'] + ')'}  {r['group']}")
        for p in r["pointers"]:
            print(f"   {p['key']}")
            print(f"     origin: {p['origin']}" + (f" ({p['origin_from']})" if p["origin_from"] else ""))
            if not is_current(p["default"]):
                print(f"     an older capture: the registry's default for its folder is \"{p['default']}\"")
            for loc, l in p["quotes"]:
                print(f"     {loc or 'value'}: {l}")
            if p["same_value_places"]:
                print(f"     the same value at {p['same_value_places']} other place(s), each listed at "
                      f"{p['same_value_at']}")
        if r["unlisted"]:
            print("   matching items no pointer above names: " +
                  "; ".join(f"{c} in {f}" for f, c in r["unlisted"]))
    beyond = res["matches"] - res["listed"]
    print(f"{res['matches']} item(s) hold a term; the {res['pooled']} best are gathered into {res['groups']} group(s), "
          f"{len(res['results'])} shown; {beyond} matching item(s) are not listed as pointers here: --top (up to 50) "
          f"shows more groups, " + (f"and every match, ranked, is in {all_to}" if all_to else
                                    "--all FILE writes every match, ranked"))


# --- the newer-capture check (DR-domain-design.md, section 6) --------------------------------------------------------

ROUTER = re.compile(r"^structures/shopify/admin-router(-versions/[^/]+)?/items\.jsonl$")
_ROWS = {}


def rows_at(commit, path):
    """([(at or None, line pointer, row)], {at: row}) of a JSON Lines file at the commit, or None where the commit holds
    no such file: a view's rows (domain_keys.view_rows) by their `at`, every row by its line among the file's rows
    (domain_keys.located's pointer, from 0)."""
    key = (commit, path)
    if key not in _ROWS:
        data = K.show("observed-sh", commit, path)
        if data is None:
            _ROWS[key] = None
        else:
            view, out, by = K.view_rows(path), [], {}
            for line in K.text_lines(data):
                if not line.strip():
                    continue
                r = json.loads(line)
                at = r.get("at") if view and isinstance(r, dict) and isinstance(r.get("at"), str) else None
                out.append((at, f"/{len(out)}", r))
                if at is not None:
                    by.setdefault(at, r)
            _ROWS[key] = (out, by)
    return _ROWS[key]


def own_id(v, keys=("name", "id")):
    if isinstance(v, dict):
        for k in keys:
            x = v.get(k)
            if isinstance(x, str) and x:
                return k, x
    return None


def steps_of(v, ptr):
    """(steps, None): the place `ptr` names inside v by what it states, each list element by its own name (or id),
    each object member by its key; (None, cause) where an element on the way states neither."""
    steps = []
    for seg in (ptr or "").split("/")[1:]:
        seg = K.unptr(seg)
        if isinstance(v, list):
            el = v[int(seg)]
            ident = own_id(el)
            if not ident:
                return None, f"element {seg} of a list on the way states no name or id"
            steps.append(("in", ident[0], ident[1]))
            v = el
        else:
            steps.append(("key", seg))
            v = v[seg]
    return steps, None


def follow(v, steps):
    """(pointer, value, None) of the steps inside v; (None, None, (outcome, cause)) where they lead nowhere (not
    there) or to more than one element (unjudged)."""
    ptr = ""
    for st in steps:
        if st[0] == "key":
            if not isinstance(v, dict) or st[1] not in v:
                return None, None, ("not there", f"no member {st[1]}")
            ptr += K.ptr(st[1])
            v = v[st[1]]
            continue
        hits = [i for i, el in enumerate(v) if isinstance(el, dict) and el.get(st[1]) == st[2]] \
            if isinstance(v, list) else []
        if not hits:
            return None, None, ("not there", f"no element whose {st[1]} is {st[2]}")
        if len(hits) > 1:
            return None, None, ("unjudged", f"{len(hits)} elements whose {st[1]} is {st[2]}")
        ptr += f"/{hits[0]}"
        v = v[hits[0]]
    return ptr, v, None


def objects(v, ptr=""):
    """(pointer, object) of every object inside v, v first."""
    if isinstance(v, dict):
        yield ptr, v
        for k, x in v.items():
            yield from objects(x, ptr + K.ptr(k))
    elif isinstance(v, list):
        for i, x in enumerate(v):
            yield from objects(x, f"{ptr}/{i}")


_ROUTES = {}


def routes_at(commit, path):
    """{(key, value): [(at, line pointer, pointer in the row, route)]}: every route of a router build (any object with
    an `id`, else a `path`, at any depth of its rows), by that id or path."""
    key = (commit, path)
    if key not in _ROUTES:
        idx = defaultdict(list)
        for at, line, row in rows_at(commit, path)[0]:
            for p, o in objects(row):
                ident = own_id(o, ("id", "path"))
                if ident:
                    idx[ident].append((at, line, p, o))
        _ROUTES[key] = idx
    return _ROUTES[key]


def cited(k):
    """(row, pointer inside it, whole view row) of what a key cites, read at the key's own commit: the JSON Lines row (by
    its `at`, else by its line) or the JSON document, and the pointer from it to the cited value; None for a text
    item. A whole view row (by its `at`) is compared without its `at`."""
    if K.LINES.match(k["loc"]) or K.CHARS.match(k["loc"]):
        return None
    inside = k["inside"] or ""
    if k["path"].endswith(".jsonl"):
        got = rows_at(k["commit"], k["path"])
        if got is None:
            raise LookupError(f"no file {k['path']} at {k['commit']}")
        rows, by = got
        if k["loc"] in by:
            return by[k["loc"]], inside, not inside
        m = re.match(r"^/(\d+)(/.*)?$", k["loc"])
        if not m or int(m.group(1)) >= len(rows):
            raise LookupError(f"no row has at {k['loc']}")
        rest = (m.group(2) or "") + inside
        return rows[int(m.group(1))][2], rest, False        # a row by its line is compared whole, `at` and all
    doc = K.json_file("observed-sh", k["commit"], k["path"])
    return doc, k["loc"] + inside, False


def identity(path, row, inner):
    """((how, steps), None), what Shopify states about the cited item, to find it by: a route's id (else its path), then
    the members' names or keys below it; a schema type's name, then its member's name (a field, an enum value, an
    input field, an argument); a view row's own name or id, then its members'; a JSON document's members from its
    root. (None, cause) where nothing on the way identifies it."""
    if ROUTER.match(path):
        on_way, v, p = [(row, "")], row, ""
        for seg in inner.split("/")[1:]:
            s = K.unptr(seg)
            v = v[int(s)] if isinstance(v, list) else v[s]
            p += "/" + seg
            on_way.append((v, p))
        for v, p in reversed(on_way):
            ident = own_id(v, ("id", "path"))
            if ident:
                steps, why = steps_of(v, inner[len(p):])
                return (("route",) + ident, steps) if steps is not None else None, why
        return None, "no route on the way to the cited place states an id or a path"
    if row is None:
        return None, "no row"
    if isinstance(row, (dict, list)) and not path.endswith(".jsonl"):
        steps, why = steps_of(row, inner)
        return (("doc",), steps) if steps is not None else None, why
    ident = own_id(row, ("name",) if GQL.search(path) else ("name", "id"))
    if not ident:
        return None, "the row states no " + ("name" if GQL.search(path) else "name or id") + " of its own"
    steps, why = steps_of(row, inner)
    return (("row",) + ident, steps) if steps is not None else None, why


def differ(a, b):
    """What differs between two values: the members whose values differ (a list of named elements counted by name),
    the members only one holds."""
    if not (isinstance(a, dict) and isinstance(b, dict)):
        return "the value differs"
    out = []
    diff = [k for k in a if k in b and dumps(a[k]) != dumps(b[k])]
    for k in diff:
        x, y = a[k], b[k]
        if isinstance(x, list) and isinstance(y, list) and all(own_id(e) for e in x + y):
            nx = {own_id(e)[1]: dumps(e) for e in x}
            ny = {own_id(e)[1]: dumps(e) for e in y}
            add = [m for m in ny if m not in nx]
            gone = [m for m in nx if m not in ny]
            ch = [m for m in nx if m in ny and nx[m] != ny[m]]
            moved = [own_id(e)[1] for e in x if own_id(e)[1] in ny] != [own_id(e)[1] for e in y if own_id(e)[1] in nx]
            bits = [f"{len(add)} added" if add else "", f"{len(gone)} removed" if gone else "",
                    f"{len(ch)} changed ({', '.join(ch[:5])}{', …' if len(ch) > 5 else ''})" if ch else "",
                    "in another order" if moved and not (add or gone or ch) else ""]
            out.append(f"{k} (by name: {', '.join(b_ for b_ in bits if b_) or 'the same members'})")
        else:
            out.append(k)
    s = ["differs: " + "; ".join(out)] if out else []
    only_a, only_b = [k for k in a if k not in b], [k for k in b if k not in a]
    if only_a:
        s.append("only in the cited: " + ", ".join(only_a))
    if only_b:
        s.append("only in the newer: " + ", ".join(only_b))
    return "; ".join(s) or "the value differs"


def judge(k, fo, n, commit=COMMIT):
    """(outcome, newer key, detail): the cited item, read at the key's own commit, found in the newer folder, read at the
    registry's commit, by identity(): same (the item holds the same value, at the same place), moved (the same value,
    at another place), changed (the item's value differs), not there (no item with that identity in the newer folder),
    or unjudged (nothing identifies the item, or several items do), with its cause. A whole view row's value is
    compared without its `at` (the capture's)."""
    path = n + k["path"][len(fo):]
    try:
        c = cited(k)
    except (LookupError, KeyError, IndexError, ValueError, TypeError) as e:
        return "unjudged", "", f"the key does not resolve at its own commit: {e}"
    if c is None:
        return "unjudged", "", "a text item (lines): its lines state no name or id to find it by"
    row, inner, whole = c
    try:
        value = K.pointer(row, inner)
    except (KeyError, IndexError, ValueError, TypeError) as e:
        return "unjudged", "", f"the key does not resolve at its own commit: {type(e).__name__} {e}"
    if k["sha"] and K.json_sha(value) != k["sha"]:
        return "unjudged", "", "the key's sha256 is not its value's at its own commit"
    if not path.endswith(".jsonl"):
        try:
            doc = K.json_file("observed-sh", commit, path)
        except (TypeError, ValueError):
            return "not there", "", f"the newer folder holds no file {path[len(n) + 1:]}"
    elif rows_at(commit, path) is None:
        return "not there", "", f"the newer folder holds no file {path[len(n) + 1:]}"
    ident, why = identity(k["path"], row, inner)
    if ident is None:
        return "unjudged", "", why
    (how, steps) = ident
    if how[0] == "route":
        hits = routes_at(commit, path).get((how[1], how[2]), [])
        if not hits:
            return "not there", "", f"no route whose {how[1]} is {how[2]} in the newer build"
        if len(hits) > 1:
            return "unjudged", "", f"{len(hits)} routes whose {how[1]} is {how[2]} in the newer build"
        at, line, p0, obj = hits[0]
        p, v, bad = follow(obj, steps)
        nrow_at, inside = at, p0 + (p or "")
        new_whole = at is not None and not inside           # a whole view row: its `at` is the capture's
        if at is None:
            nrow_at, inside = line + inside, ""
    elif how[0] == "row":
        rows, _ = rows_at(commit, path)
        hits = [(at, line, r) for at, line, r in rows if isinstance(r, dict) and r.get(how[1]) == how[2]]
        if not hits:
            return "not there", "", f"no row whose {how[1]} is {how[2]} in the newer folder"
        if len(hits) > 1:
            return "unjudged", "", f"{len(hits)} rows whose {how[1]} is {how[2]} in the newer folder"
        at, line, r = hits[0]
        p, v, bad = follow(r, steps)
        nrow_at, inside = (at, p) if at is not None else (line + (p or ""), "")
        new_whole = at is not None and not p
    else:
        p, v, bad = follow(doc, steps)
        nrow_at, inside, new_whole = p, "", False
    if bad:
        return bad[0], "", bad[1] + (f" (in the route whose {how[1]} is {how[2]})" if how[0] == "route" else
                                     f" (in the row whose {how[1]} is {how[2]})" if how[0] == "row" else "")
    nkey = K.key("observed-sh", path, nrow_at, inside or None, K.json_sha(v), commit=commit)
    a = {x: y for x, y in value.items() if x != "at"} if whole and isinstance(value, dict) else value
    b = {x: y for x, y in v.items() if x != "at"} if new_whole and isinstance(v, dict) else v
    if dumps(a) == dumps(b):
        same_place = nrow_at == k["loc"] and (inside or None) == k["inside"]
        return ("same", nkey, "") if same_place else ("moved", nkey, "the same value at another place")
    return "changed", nkey, differ(a, b)


def newer(domain=None, reg_data=None, commit=COMMIT, quiet=False):
    """[(id, file, platform item, key, cited folder, newer folder, outcome, newer key, detail)] of each domain row's
    observed-sh key whose folder the registry marks superseded (judge()); then the decisions resting on them
    (method/domain_impact.py)."""
    import domain_impact as I
    import domain_merge as M
    d = domain or M.DOMAIN
    reg = registry(commit, reg_data)
    folders = {r["folder"]: r["default"] for r in reg}
    out = []
    for f in M.ITEM_FILES:
        fp = os.path.join(d, f + ".tsv")
        if not os.path.isfile(fp):
            continue
        head, rows = M.read_tsv(fp)
        for r in rows:
            row = dict(zip(head, r))
            for platform, item, key in M.evidence_entries(row.get("evidence")):
                k = K.parse_key(key)
                if not k or k["repo"] != "observed-sh":
                    continue
                fo = folder_of(k["path"], folders)
                n = older_folder(folders.get(fo, "")) if fo else None
                if n:
                    out.append((row["id"], f, f"{platform} {item}", key, fo, n, *judge(k, fo, n, commit)))
    if not quiet:
        for x in out:
            print("\t".join(x))
        every = I.items(d)
        links = I.read_links(os.path.join(M.ROOT, M.DEPENDS))
        changed = set()
        for x in out:
            changed |= I.by_key(x[3], every)
        hits = I.dependents(changed, every, links)
        keys = sorted({h[1] for h in hits})
        moved = set()
        for x in out:
            if x[6] not in ("same", "moved"):
                moved |= I.by_key(x[3], every)
        mk = sorted({h[1] for h in I.dependents(moved, every, links)})
        print(f"of them, the keys whose item changed, is not there or is unjudged in the newer folder: {len(moved)} "
              f"id(s), {len(mk)} decision(s) rest on them")
        print("outcomes in the newer folder: " + "; ".join(f"{v} {k}" for k, v in sorted(Counter(x[6] for x in out)
                                                                                        .items())))
        print(f"{len(out)} key(s) in {len({x[0] for x in out})} domain row(s) cite a superseded folder; fed to "
              f"domain_impact.py: {len(changed)} cited id(s), whatever their outcome, {len(keys)} decision(s) rest on them"
              + (": " + "; ".join(keys) if keys else ""))
    return out


def newer_key(key, commit=COMMIT):
    """judge() of one key: (cited folder, newer folder or None, outcome, newer key, detail)."""
    k = K.parse_key(key)
    folders = {r["folder"]: r["default"] for r in registry(commit)}
    fo = folder_of(k["path"], folders) if k else None
    n = older_folder(folders.get(fo, "")) if fo else None
    if not n:
        return fo, None, "not superseded", "", f"the registry's default for {fo} is \"{folders.get(fo)}\""
    return (fo, n) + judge(k, fo, n, commit)


# --- fidelity --------------------------------------------------------------------------------------------------------

GQL = re.compile(r"structures/shopify/[a-z-]*graphql-schema/.*items\.jsonl$")
GQL_MEMBER = re.compile(r"^/(fields|inputFields|enumValues)/\d+$")


def check_item(it, rng=None):
    """(ok, why, quote): the item's key read back at the commit: the value at its locator (domain_keys.located), its
    sha256 the key's, a schema type or member checked by structure (domain_keys.check_key: the row is the type the
    item names, the member at --in the member it names, the description its own), and a quote of the item (one of its
    lines, chosen by `rng`) found verbatim in the value (domain_keys.check_list, the check check_key makes of a list or
    a statement; called directly, since a quote can look like another kind of item, a price "$" an instance's path). An
    item with no text (an empty string) is checked by its sha256 alone."""
    k = K.parse_key(it["key"])
    if not k:
        return False, "the key is not in a citation form domain_keys reads", ""
    q = quotable(it)
    quote_text = (rng.choice(q)[1] if rng else q[0][1]) if q else ""
    try:
        value, _ = K.located(k)
    except Exception as e:      # a key that resolves to nothing (any reason: a file, a row, a pointer, a YAML block)
        return False, f"the locator resolves to nothing: {type(e).__name__} {e}", quote_text
    got = K.lines_sha(value) if isinstance(value, str) and K.text_value(k) else K.json_sha(value)
    if got != k["sha"]:
        return False, f"the value's sha256 is {got}, not the key's", quote_text
    if GQL.search(it["file"]) and isinstance(it["value"], dict) and (
            it["unit"] == "row" or k["inside"] and GQL_MEMBER.match(k["inside"])):
        if it["unit"] == "row":
            row = {"item": it["value"].get("name", ""), "key": it["key"]}
        else:
            typ = K.located(dict(k, inside=None))[0].get("name")
            row = {"item": f"{typ}.{it['value'].get('name')}", "key": it["key"],
                   "description": K.esc(it["value"].get("description") or "")}
        ok, why = K.check_key(row)
        if not ok:
            return False, f"check_key: {why}", quote_text
    if not quote_text:
        return True, "ok (no text: its sha256 at its key)", quote_text
    ok, why = K.check_list(quote_text, value, k)
    return ok, why, quote_text


def fidelity(access=None, sample=None, seed=20261226, part=None, quiet=False):
    p = paths(access)
    parts = [r["part"] for r in read_tsv(p["parts"])]
    if part:
        parts = [x for x in parts if x == part or x == part + ".jsonl"]
    total = sum(int(r["items"]) for r in read_tsv(p["parts"]) if r["part"] in parts)
    rng = random.Random(seed)
    chosen = None
    if sample and sample < total:
        chosen = set(rng.sample(range(total), sample))
    n, bad, checked, fails = 0, 0, 0, []
    for pt in parts:
        with open(os.path.join(p["extract"], pt), "rb") as f:
            for line in f:
                if chosen is None or n in chosen:
                    it = json.loads(line)
                    ok, why, qt = check_item(it, rng)
                    checked += 1
                    if not ok:
                        bad += 1
                        fails.append((it["key"], why, qt[:120]))
                        if not quiet:
                            print(f"FAIL\t{it['key']}\t{why}\t{qt[:120]!r}")
                n += 1
    if not quiet:
        print(f"{checked} item(s) checked{' (a sample, seed ' + str(seed) + ')' if chosen is not None else ''} of "
              f"{total}; {bad} failed; rate {(checked - bad) / max(1, checked):.6f}")
    return checked, bad, fails


# --- recall against the known answers --------------------------------------------------------------------------------

KNOWN = os.path.join(ACCESS, "known-answers.tsv")
GQL_PATH = re.compile(r"(structures/[^\s:]*graphql-schema/\S*?items\.jsonl)")


def type_name(path, loc):
    got = rows_at(COMMIT, path)
    row = got[1].get(loc) if got else None
    return row.get("name") if isinstance(row, dict) else None


def expected(row):
    """(paths, type names): the row's expected paths, and the schema types its expected evidence names (`types/<n>` of
    the schema file it cites), each by its name at the commit."""
    paths_ = [x.strip() for x in row["expected_paths"].split(";") if x.strip()]
    ev = row["expected_evidence"]
    m = GQL_PATH.search(ev)
    names = set()
    if m:
        for t in re.findall(r"types/(\d+)", ev):
            nm = type_name(m.group(1), f"/data/__schema/types/{t}")
            if nm:
                names.add(nm)
    return paths_, names


def hit(ptr_keys, exp_paths, exp_names):
    """(path level, type level) for a list of pointer keys: a key whose own path is expected; for a schema path, a key
    whose row is one of the expected types too, by name."""
    p1 = p2 = False
    for key in ptr_keys:
        k = K.parse_key(key)
        if k["path"] in exp_paths:
            p1 = True
            if not GQL.search(k["path"]) or not exp_names:
                p2 = True
            elif re.match(r"^/data/__schema/types/\d+$", k["loc"]) and type_name(k["path"], k["loc"]) in exp_names:
                p2 = True
    return p1, p2


def expected_ids(db, ep, names):
    """The index's items at a known answer's expected places (a schema path's expected types, by name; another path's
    items), and the items that hold the value of an expected place the index folded into them."""
    ids = []
    for p in ep:
        if GQL.search(p) and names:
            got = rows_at(COMMIT, p)
            locs = [at for at, r in (got[1].items() if got else []) if isinstance(r, dict) and r.get("name") in names]
            for loc in locs:
                for q in ("SELECT id FROM items WHERE file=? AND loc=?", "SELECT id FROM folded WHERE file=? AND loc=?"):
                    ids += [i for (i,) in db.execute(q, (p, loc))]
        else:
            for q in ("SELECT id FROM items WHERE file=?", "SELECT id FROM folded WHERE file=?"):
                ids += [i for (i,) in db.execute(q, (p,))]
    return sorted(set(ids))


def cause(db, ids, terms):
    """A miss's cause, by rule: `not in the index` where no item is at the expected place; `a term the lookup does not
    reach` where the expected place's best item holds under half the question's terms; else `ranked below`: it holds
    half of them or more, and other items rank above it."""
    if not ids:
        return "not in the index", []
    best = (-1, [])
    for i in ids:
        h = [t for t in terms if db.execute("SELECT 1 FROM fts WHERE fts MATCH ? AND rowid=?", (quote_term(t), i))
             .fetchone()]
        if len(h) > best[0]:
            best = (len(h), h)
    why = "a term the lookup does not reach" if len(best[1]) < len(terms) / 2 else "ranked below"
    return why, best[1]


def recall(which="development", access=None, quiet=False, top=20, write=None):
    rows = [r for r in read_tsv(KNOWN) if r["set"] == which]
    if which != "development" and os.environ.get("SH_ACCESS_HELD_OUT") != "yes":
        raise SystemExit("the held-out rows were kept for the independent inspection, which ran them (they are no "
                         "longer blind): set SH_ACCESS_HELD_OUT=yes to run them")
    out, rows_out = [], []
    for r in rows:
        res = lookup(r["query"], top=top, access=access)
        ep, names = expected(r)
        score = {}
        for n in (10, 20):
            score[n] = hit([p["key"] for x in res["results"][:n] for p in x["pointers"]], ep, names)
        first = next((x["rank"] for x in res["results"] if hit([p["key"] for p in x["pointers"]], ep, names)[1]), None)
        out.append((r["id"], score, first, res))
        if write:
            deep = lookup(r["query"], top=50, access=access)
            f50 = next((x["rank"] for x in deep["results"] if hit([p["key"] for p in x["pointers"]], ep, names)[1]),
                       None)
            db = sqlite3.connect(paths(access)["db"])
            why, held = ("hit", []) if score[10][1] else cause(db, expected_ids(db, ep, names), res["terms"])
            db.close()
            rows_out.append([r["id"], r["query"], *(str(score[n][lv]).lower() for n in (10, 20) for lv in (0, 1)),
                             str(f50 or ""), " ".join(res["terms"]), " ".join(w for w, _ in res["dropped"]), why,
                             " ".join(held)])
        if not quiet:
            print(f"{r['id']}\t@10 path {score[10][0]} type {score[10][1]}\t@20 path {score[20][0]} type "
                  f"{score[20][1]}\tfirst {first}")
    if not quiet:
        for n in (10, 20):
            for lvl, name in ((0, "path"), (1, "path and type")):
                a = sum(1 for _, s, _, _ in out if s[n][lvl])
                print(f"recall@{n} {name}: {a}/{len(out)}")
    if write:
        head = ["id", "query"] + [f"at{n}_{lvl}" for n in (10, 20) for lvl in ("path", "type")] + \
            ["first_type_hit_in_50", "terms", "dropped", "cause", "expected_holds"]
        write_tsv(write, head, rows_out)
    return out


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]
    if "-h" in rest or "--help" in rest:      # a command's own --help is usage, never a question
        print(__doc__)
        return 0

    def opt(name, default=None, many=False):
        if name not in rest:
            return default
        i = rest.index(name)
        if many:
            vals = []
            for x in rest[i + 1:]:
                if x.startswith("--"):
                    break
                vals.append(x)
            return vals
        return rest[i + 1]
    if cmd == "--self-test":
        return subprocess.run([sys.executable, "-I", os.path.join(HERE, "test_sh_access.py")]).returncode
    if cmd == "build":
        build(only=opt("--only", many=True), index="--no-index" not in rest)
        return coverage()[0] and 1 or 0 if not opt("--only", many=True) else 0
    if cmd == "coverage":
        return 1 if coverage(excluded=opt("--excluded"), files=opt("--files"))[0] else 0
    if cmd == "lookup":
        q = rest[0]
        res = lookup(q, top=int(opt("--top", 10)), all_to=opt("--all"))
        if "--json" in rest:
            print(json.dumps(res, ensure_ascii=False, indent=1))
        else:
            print_lookup(res, opt("--all"), brief="--brief" in rest)
        return 0
    if cmd == "tree" and "--check" in rest:
        return tree_check()
    if cmd == "tree":
        loc = rest[0] if rest and rest[0] in ("en", "ar") else "en"
        pre = next((x for x in rest if x not in ("en", "ar") and not x.startswith("--")), "")
        menu = None
        for r in read_tsv(paths()["tree"](loc)):
            if K.unesc(r["url"]).startswith(pre or "/"):
                if r["menu"] != menu:
                    menu = r["menu"]
                    print(f"menu {menu}")
                print(f"{'  ' * int(r['depth'])}{K.unesc(r['title'])}  {r['url']}  {r['md'] or '-'}"
                      + ("" if "--titles" in rest else f"  {r['key']}"))      # --titles: no key, for an area
        return 0
    if cmd == "newer":
        if opt("--key"):
            print("\t".join(x or "" for x in newer_key(opt("--key"))))
            return 0
        reg = opt("--registry")
        out = newer(domain=opt("--dir"), reg_data=open(reg, "rb").read() if reg else None)
        if not reg and not opt("--dir"):
            write_tsv(os.path.join(ACCESS, "newer-captures.tsv"),
                      ["id", "file", "item", "key", "cited_folder", "newer_folder", "outcome", "newer_key", "detail"],
                      out)
        return 0
    if cmd == "fidelity":
        s = opt("--sample")
        checked, bad, _ = fidelity(sample=int(s) if s else None, seed=int(opt("--seed", 20261226)), part=opt("--part"))
        return 1 if bad else 0
    if cmd == "recall":
        recall(opt("--set", "development"), write=opt("--write"))
        return 0
    print(__doc__)
    return 64


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
