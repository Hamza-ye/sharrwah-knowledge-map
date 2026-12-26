"""The access layer to observed-sh: an extract generated from its registry, its exclusions and coverage check, a lookup
that returns pointers and quoted lines, the newer-capture check, and the fidelity check of the extract's keys
(studies/class-model/briefs/DR-access.md).

Usage: python3 -I method/sh_access.py build [--only STRUCTURE ...] [--no-index]
       python3 -I method/sh_access.py coverage [--excluded FILE] [--files FILE]
       python3 -I method/sh_access.py lookup QUESTION [--top N] [--json] [--no-widen] [--exclude-id ID ...]
       python3 -I method/sh_access.py tree [en|ar] [URL_PREFIX] | tree --check
       python3 -I method/sh_access.py newer [--registry FILE] [--dir DOMAIN_DIR]
       python3 -I method/sh_access.py fidelity [--sample N] [--seed S] [--part PART]
       python3 -I method/sh_access.py recall [--set development] [--no-widen] [--write FILE]
       python3 -I method/sh_access.py --self-test           runs method/test_sh_access.py

Everything is read from observed-sh's git objects at the pinned commit (COMMIT below), never from its working tree, so
a build gives the same bytes on any clone that holds the commit. observed-sh is read only.

build    reads observed-sh's registry (`index/structures.tsv`) at the commit and extracts every folder it lists, the
         default ones and the 17 older captures (each item carries the registry's `default`), plus the journeys and
         interactions: `index/runs.tsv`, `index/run-notes.tsv`, `index/structure-notes.tsv`, `index/visits.tsv`, each
         run's `actions.jsonl` and each step's `steps/NNN.text.txt`. It writes, under studies/class-model/access/:
           extract/<part>.jsonl  one item a line (not committed: regenerated; its counts and sha256 are committed);
           extract-parts.tsv     each part: items, bytes, sha256;
           extract-files.tsv     each file read: its folder, how it was read, its items;
           shopify-excluded.tsv  each registry entry or file left out, with its reason;
           help-manual-tree-<locale>.tsv  the Help Center's manual tree in Shopify's own order (from each page's menu);
           lookup.sqlite         the lookup's index (not committed: regenerated from the extract).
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
           meta.json       left out: the capture's provenance, not Shopify's words;
           bytes that are not UTF-8 text (protobuf, PDF, images): left out, listed.
         An item: {"key", "structure", "folder", "default", "file", "form", "unit", "trail", "value"}. `value` is
         Shopify's bytes as the file holds them (a row or member as JSON, lines as text); every other field is the
         tool's (extract.meta.json states each). `trail` holds, for a member, the name, title, label or handle its
         row and containers state on the way to it, and for a Markdown section its headings: Shopify's words, placed
         by the tool, for finding.
coverage exits 1 when a default registry folder, or a file in one, is neither extracted nor listed as left out.
lookup   prints pointers (structure, key) with quoted lines, ranked: at most --top groups (default 10, at most 50),
         three pointers a group, three lines a pointer, a line cut at 300 characters (marked "…"). It narrows nothing:
         every pointer names a file an agent can open whole. The ranking (lookup()'s docstring): each term alone by
         BM25 over the index (an item's own words, and the words that place it: its trail, keys, path, the manual
         tree's titles), summed, times the share of the question's terms the item holds; the widened terms count half.
         Items are listed by the page they are a form of (an address), else by their place in their structure; the
         same words at several places are listed once, at the latest capture, the other places beside it; an older
         capture's key at the same place is listed beside a default folder's item.
         A question's words are widened only from a general source it names in its output: the domain's records' own
         pairings of a domain item with Shopify's cells (studies/class-model/domain/*.tsv; class Pairs), as words
         (a domain word's Shopify words, by their counts) and as places (the places the best matching rows cite are
         raised). --exclude-id leaves a domain row's own pairing out (the recall run uses it on the row it asks about).
         The ranking's constants can be set for a measurement, never for a run that is reported as the lookup's:
         SH_ACCESS_SPREAD (0.85), SH_ACCESS_COORD (1), SH_ACCESS_PLACE (1), SH_ACCESS_AGG (1), SH_ACCESS_DEPTH (all).
tree     prints the Help Center's manual tree, or the part under URL_PREFIX, each node with its key; --check counts
         where the pages' menus disagree on an order (none at the commit).
newer    DR-domain-design.md, section 6: for each observed-sh folder a domain row cites, the registry's `default`;
         lists each row whose folder it says is superseded ("no: <newer folder>"), with its key and what the newer
         folder holds at the same place (the same value, changed, not there), and feeds the keys to
         method/domain_impact.py. Run alone, it writes studies/class-model/access/newer-captures.tsv.
fidelity reads every item's key back at the commit (check_item: domain_keys.located, the sha256, check_key on a schema
         type or member, check_list on a quote of the item). --sample N checks a seeded sample.
recall   runs the known-answer rows of one set (studies/class-model/access/known-answers.tsv; the held-out rows only
         with SH_ACCESS_HELD_OUT=yes, for the independent inspection) and scores them at 10 and 20, at the path and at
         the path and type; --write FILE records each row, and each miss's cause by rule (cause()).
"""
import csv, hashlib, io, json, math, os, random, re, sqlite3, subprocess, sys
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
FIELDS = ["key", "structure", "folder", "default", "file", "form", "unit", "trail", "value"]


def paths(access=None):
    a = access or ACCESS
    return {"extract": os.path.join(a, "extract"), "parts": os.path.join(a, "extract-parts.tsv"),
            "files": os.path.join(a, "extract-files.tsv"), "excluded": os.path.join(a, "shopify-excluded.tsv"),
            "db": os.path.join(a, "lookup.sqlite"), "meta": os.path.join(a, "extract.meta.json"),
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


def read_jsonl(out, part, base, path, data, view, form):
    """Items of a JSON Lines file; returns their count."""
    n = 0
    for i, line in enumerate(K.text_lines(data)):
        if not line.strip():
            continue
        row = json.loads(line)
        if view and isinstance(row, dict) and row.get("at") == "":
            # a view row whose `at` is empty (its source's root): a locator domain_keys cannot write, and the line
            # pointer /<i> may be another row's `at`; held as its line of text, L<i+1> (READING, "How to cite")
            out.item(part, dict(base, key=key_of(out.commit, path, f"L{i + 1}", None, line, True), file=path,
                                form=form, unit="lines", trail=[], value=line))
            n += 1
            continue
        loc = row["at"] if view and isinstance(row, dict) and isinstance(row.get("at"), str) else f"/{i}"
        if isinstance(row, (dict, list)) and len(dumps(row).encode("utf-8")) > SPLIT:
            for p, v, t in members(row, "", []):
                out.item(part, dict(base, key=key_of(out.commit, path, loc, p, v, False), file=path, form=form,
                                    unit="member", trail=t, value=v))
                n += 1
        else:
            out.item(part, dict(base, key=key_of(out.commit, path, loc, None, row, False), file=path, form=form,
                                unit="row", trail=[], value=row))
            n += 1
    return n


def read_text(out, part, base, path, data, form):
    lines = K.text_lines(data)
    md = path.lower().endswith((".md", ".markdown"))
    n = 0
    for a, b, t in text_chunks(lines, md):
        v = "\n".join(lines[a - 1:b])
        out.item(part, dict(base, key=key_of(out.commit, path, loc_lines(a, b), None, v, True), file=path, form=form,
                            unit="lines", trail=t, value=v))
        n += 1
    return n


def read_json(out, part, base, path, data, form):
    try:
        doc = json.loads(data.decode("utf-8"))
    except ValueError:
        return read_text(out, part, base, path, data, form), "text (does not parse as JSON)"
    lines = K.text_lines(data)
    if len(data) <= SPLIT and len(lines) <= 2 * CHUNK or not isinstance(doc, (dict, list)) or not doc:
        return read_text(out, part, base, path, data, form), "text (a JSON document of SPLIT bytes or less)"
    n = 0
    for p, v, t in members(doc, "", []):
        if p == "" or not p:
            continue
        out.item(part, dict(base, key=K.key("observed-sh", path, p, None, K.json_sha(v), commit=out.commit),
                            file=path, form=form, unit="member", trail=t, value=v))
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
        base = {"structure": r["structure"], "folder": f, "default": r["default"]}
        part = part_of(r["structure"])
        got = 0
        for path, oid, size in fl:
            rel, data = path[len(f) + 1:], datas[oid]
            if rel == "meta.json":
                out.excluded.append((path, "file", r["structure"], r["default"],
                                     "the capture's provenance (meta.json): its source, build, view and contract, "
                                     "not Shopify's words"))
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
            if rel.endswith(".jsonl"):
                n, how = read_jsonl(out, part, base, path, data, rel in vrows, form), \
                    "rows by at" if rel in vrows else "rows by line"
            elif rel.endswith(".json"):
                n, how = read_json(out, part, base, path, data, form)
            else:
                n, how = read_text(out, part, base, path, data, form), \
                    "Markdown sections" if rel.lower().endswith((".md", ".markdown")) else "text chunks"
            out.files.append((path, f, r["structure"], r["default"], form, how, n))
            got += n
        if got == 0 and r["default"] == "yes":
            out.excluded.append((f, "folder", r["structure"], r["default"],
                                 "no file of the folder holds text the extract reads (each file is listed above "
                                 "with its reason)"))
    return reg


def build_runs(out, commit):
    """The journeys and interactions: the run tables, each run's actions.jsonl and each step's text.txt."""
    base = {"structure": "", "folder": "", "default": ""}
    wanted = [(p, o, s) for p, o, s in tree(commit, *RUN_TABLES)]
    for p, o, s in wanted:
        data = dict(runs_corpus.blobs(SH, [o]))[o]
        lines, n = K.text_lines(data), 0
        for i, l in enumerate(lines[1:], start=2):
            if l.strip():
                out.item("runs/index-tables", dict(base, key=key_of(commit, p, f"L{i}", None, l, True), file=p,
                                                   form="index-table", unit="lines", trail=[], value=l))
                n += 1
        out.files.append((p, "", "", "", "index-table", "lines (the header is line 1)", n))
    runs = tree(commit, "raw/runs")
    acts = [(p, o) for p, o, _ in runs if re.match(r"^raw/runs/[^/]+/actions\.jsonl$", p)]
    for (p, o), (_, data) in zip(acts, runs_corpus.blobs(SH, [o for _, o in acts])):
        n = read_jsonl(out, "runs/actions", base, p, data, False, "run-record")
        out.files.append((p, "", "", "", "run-record", "rows by line", n))
    steps = [(p, o) for p, o, _ in runs if re.match(r"^raw/runs/[^/]+/steps/[^/]+\.text\.txt$", p)]
    for (p, o), (_, data) in zip(steps, runs_corpus.blobs(SH, [o for _, o in steps])):
        n = read_text(out, "runs/step-texts", base, p, data, "step-text") if is_text(data) else 0
        out.files.append((p, "", "", "", "step-text", "text chunks", n))


# --- the Help Center's manual tree ---------------------------------------------------------------------------------

HELP = "structures/shopify/help-center/help.shopify.com@en-ar"


def manual_tree(commit, locale):
    """[(depth, title, url, has_children, key, md)] in Shopify's order: each page's `menu` (its loader data) states the
    top of the manual and the children of each node on the way to the page; the tree is their union, each node's
    children in the order the menus state them, each node keyed at the first row (registry order) whose menu holds
    it."""
    path = f"{HELP}/routes-{locale}.jsonl"
    data = show(commit, path)
    lists, first = defaultdict(list), {}
    for line in K.text_lines(data):
        r = json.loads(line)
        menu = r.get("menu")
        if not isinstance(menu, list):
            continue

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

    def merged(seqs):
        """The children's order every menu states (each menu lists a node's children, some menus fewer of them): a
        child before another wherever a menu lists both so; the menus never disagree (sh_access.py tree --check)."""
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
    children = {p: merged(q) for p, q in lists.items() if p is not None}
    roots = merged(lists[None])
    md = {p for p, _, _ in tree(commit, f"{HELP}/md")}
    out, done = [], set()

    def emit(u, depth):
        if u in done:
            return
        done.add(u)
        at, p, nd = first[u]
        small = {k: nd[k] for k in nd if k != "children"}
        sha = K.json_sha(nd)
        k = K.key("observed-sh", path, at, p, sha, commit=commit)
        mdp = f"{HELP}/md{u}.md"
        out.append((depth, nd.get("title", ""), u, str(nd.get("hasChildren", "")), k, mdp if mdp in md else ""))
        for c in children.get(u, []):
            emit(c, depth + 1)
    for u in roots:
        emit(u, 0)
    return out


def tree_check(commit=COMMIT):
    """Whether the pages' menus agree on each node's children's order: the pairs two menus list in opposite order
    (0 where they agree), and the parents whose menus list different children (some list fewer)."""
    bad = 0
    for loc in ("en", "ar"):
        lists = defaultdict(list)
        for line in K.text_lines(show(commit, f"{HELP}/routes-{loc}.jsonl")):
            r = json.loads(line)

            def walk(nodes, parent):
                lists[parent].append([nd.get("url") for nd in nodes])
                for nd in nodes:
                    if isinstance(nd.get("children"), list):
                        walk(nd["children"], nd.get("url"))
            if isinstance(r.get("menu"), list):
                walk(r["menu"], None)
        opposite, differ = 0, 0
        for p, seqs in lists.items():
            pairs = set()
            for q in seqs:
                pairs |= {(q[a], q[b]) for a in range(len(q)) for b in range(a + 1, len(q))}
            opposite += sum(1 for a, b in pairs if (b, a) in pairs) // 1
            differ += len({tuple(q) for q in seqs}) > 1
        print(f"{loc}: {len(lists)} parents in the menus; {differ} whose menus list different children; "
              f"{opposite} pair(s) of children listed in opposite order")
        bad += opposite
    return 1 if bad else 0


def write_tree(access, commit):
    for loc in ("en", "ar"):
        rows = manual_tree(commit, loc)
        with open(paths(access)["tree"](loc), "w", encoding="utf-8", newline="") as f:
            f.write("depth\ttitle\turl\thas_children\tkey\tmd\n")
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
                                           "file (another file of the folder), source (a source copy in a folder "
                                           "with no view), index-table, run-record (actions.jsonl), step-text"},
        "unit": {"origin": "rule", "rule": "row, member (of a row or document over split_bytes), lines (a text "
                                           "file's lines, or a view row whose `at` is empty, held as its line)"},
        "trail": {"origin": "rule", "rule": "a member's: the name, title, label, handle, heading, text, key or id its "
                                            "row and containers state on the way to it; a Markdown section's: its "
                                            "headings. Shopify's words, placed by the tool, for finding"},
        "value": {"origin": "platform", "at": "the key's locator: the row or member as the file holds it (a view "
                                              "row keeps its `at`, the capture's), or the lines"},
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
CLASS = {"shopify", "salla", "zid", "woocommerce", "bigcommerce"}   # the reference class's names: in every source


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
    """The group a lookup lists an item in: the page it is a form of (address_of), else its place in its structure
    (the file's path within its folder, and a row's locator), so that the same place in another folder of the
    structure (another version, build or capture) is listed with it."""
    adr = address_of(file, loc)
    if adr:
        return adr
    rel = file[len(folder) + 1:] if folder else file
    return f"{structure} {rel}" + ("" if lines else f" {loc}")


def captured_order(commit=COMMIT):
    """{folder: rank}: the registry's folders, the latest capture first (its `captured`), then the registry's order. The
    index meets them in this order, so of the places holding the same words the latest capture is the one shown."""
    reg = registry(commit)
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


def build_index(access=None, commit=COMMIT):
    """lookup.sqlite: each default item's words (words_of), the same words of a structure indexed once, at the latest
    capture that holds them (captured_order), the other places listed in `same`; the older captures' items by their
    place (`older`)."""
    p = paths(access)
    if os.path.exists(p["db"]):
        os.remove(p["db"])
    db = sqlite3.connect(p["db"])
    db.executescript("""
        PRAGMA journal_mode=OFF; PRAGMA synchronous=OFF;
        CREATE TABLE items(id INTEGER PRIMARY KEY, part TEXT, off INTEGER, file TEXT, grp TEXT, structure TEXT,
                           folder TEXT, loc TEXT, inside TEXT, sha TEXT);
        CREATE TABLE same(id INTEGER, key TEXT, folder TEXT, rel TEXT, loc TEXT, inside TEXT);
        CREATE TABLE older(folder TEXT, rel TEXT, loc TEXT, inside TEXT, key TEXT);
        CREATE VIRTUAL TABLE fts USING fts5(body, ctx, content='', tokenize='porter unicode61 remove_diacritics 2');
    """)
    titles = tree_titles(access)
    rank = captured_order(commit)
    n = 0
    for part in [r["part"] for r in read_tsv(p["parts"])]:
        fp = os.path.join(p["extract"], part)
        offs, off = [], 0
        with open(fp, "rb") as f:
            for line in f:
                offs.append(off)
                off += len(line)
        with open(fp, "rb") as f:
            folders = []
            for o in offs:
                f.seek(o)
                it = json.loads(f.readline())
                folders.append(it["folder"])
            order = sorted(range(len(offs)), key=lambda i: (rank.get(folders[i], 0), i))
            bi, bf, bo, bs, seen = [], [], [], [], {}
            for i in order:
                f.seek(offs[i])
                it = json.loads(f.readline())
                k = K.parse_key(it["key"])
                rel = it["file"][len(it["folder"]) + 1:]
                if it["default"] not in ("yes", ""):
                    bo.append((it["folder"], rel, k["loc"], k["inside"] or "", it["key"]))
                    continue
                body, ctx = words_of(it, k)
                ctx_t = ctx + " " + " ".join(titles.get(it["file"], []))
                sig = hashlib.sha256((it["structure"] + "\0" + body + "\0" + " ".join(it["trail"])).encode()).digest()
                if sig in seen:
                    bs.append((seen[sig], it["key"], it["folder"], rel, k["loc"], k["inside"] or ""))
                    continue
                n += 1
                seen[sig] = n
                adr = address_of(it["file"], k["loc"])
                grp = adr or (it["file"] if it["unit"] == "lines" else it["file"] + " " + k["loc"])
                bi.append((n, part, offs[i], it["file"], grp, it["structure"], it["folder"], k["loc"],
                           k["inside"] or "", k["sha"]))
                bf.append((n, norm_text(body), norm_text(ctx_t)))
                if len(bi) >= 20000:
                    db.executemany("INSERT INTO items VALUES (?,?,?,?,?,?,?,?,?,?)", bi)
                    db.executemany("INSERT INTO fts(rowid, body, ctx) VALUES (?,?,?)", bf)
                    bi, bf = [], []
            db.executemany("INSERT INTO items VALUES (?,?,?,?,?,?,?,?,?,?)", bi)
            db.executemany("INSERT INTO fts(rowid, body, ctx) VALUES (?,?,?)", bf)
            db.executemany("INSERT INTO older VALUES (?,?,?,?,?)", bo)
            db.executemany("INSERT INTO same VALUES (?,?,?,?,?,?)", bs)
            db.commit()
    db.executescript("CREATE INDEX older_at ON older(rel, loc, inside); CREATE INDEX same_id ON same(id); "
                     "CREATE INDEX items_at ON items(file, loc);")
    db.execute("INSERT INTO fts(fts) VALUES ('optimize')")
    db.commit()
    db.close()
    return n


# --- the lookup ------------------------------------------------------------------------------------------------------

DOMAIN_ID = re.compile(r"\bDR[A-Z]?-[A-Z0-9]+-\d+\b")   # the domain's own ids (DRE-STO-1): references, not words


def terms_of(q):
    q = DOMAIN_ID.sub(" ", q)
    raw = [w for w in re.findall(r"[^\W_]+", q) if w.lower() not in CLASS]
    toks = re.findall(r"[^\W_]+", norm_text(" ".join(raw)).lower())
    out = []
    for t in toks:
        if t in STOP or t in CLASS or len(t) < 2 and not t.isdigit():
            continue
        if t not in out:
            out.append(t)
    return out


def stem(t):
    """A light stem, for choosing which lines to quote and for the pairings' counts (the index stems with Porter)."""
    for suf in ("ations", "ation", "ings", "ing", "ies", "ied", "ers", "er", "ed", "es", "s", "ly"):
        if len(t) > len(suf) + 2 and t.endswith(suf):
            return t[:-len(suf)]
    return t


DOMAIN_FILES = ["actors", "events", "extensions", "fields", "records", "rules", "settings", "states"]


def pairings(domain=None):
    """[(id, domain words, Shopify item)] from the domain's records: each row whose Shopify cell names an item (not
    '-', not 'not held'), its own words (its columns before the platform cells) beside the item its Shopify cell
    names. A general source: the records' own pairings of a domain item with Shopify's cells."""
    d = domain or os.path.join(ROOT, "studies/class-model/domain")
    out = []
    for f in DOMAIN_FILES:
        fp = os.path.join(d, f + ".tsv")
        if not os.path.isfile(fp):
            continue
        for r in read_tsv(fp):
            item = r.get("shopify", "").split(" | ")[0].strip()
            if not item or item in ("-", "not held"):
                continue
            head = list(r.keys())
            own = " ".join(r[c] for c in head[2:head.index("shopify")])
            cited = []
            for e in (r.get("evidence") or "").split(" ;; "):
                h, sep, key = e.rpartition(" <- ")
                k = K.parse_key(key.strip()) if sep and h.startswith("shopify ") else None
                if k and k["repo"] == "observed-sh":
                    cited.append(key.strip())
            out.append((r["id"], own, item, cited))
    return out


class Pairs:
    """Which Shopify words go with a domain word, counted over the domain's pairings: for a domain word w (a light
    stem), the Shopify words s of the rows whose own words hold w, c(w, s) rows of df(w), scored c/df(w) times
    log(N/df(s)). A pairing counts only where it holds in two rows or more, in a quarter of w's rows, and three times
    as often as s holds in all rows (its lift); a Shopify word with a digit (a build's hash, a version) is not one."""

    def __init__(self, domain=None):
        self.rows, self.cited = [], {}
        folders = {r["folder"]: r["structure"] for r in registry()}
        self._keys = {}
        for i, own, item, cited in pairings(domain):
            self._keys[i] = [K.parse_key(c) for c in cited]
            self.cited[i] = [folders.get(folder_of(k["path"], folders)) for k in self._keys[i]
                             if folder_of(k["path"], folders)]
            dw = {stem(t) for t in terms_of(own)}
            named = " ".join(c for c in item.split() if not (re.search(r"\d", c) and re.search(r"[-@]", c)
                                                              or "@" in c))   # a folder's label is the capture's
            sw = {t for t in terms_of(named) if not re.search(r"\d", t)}
            self.rows.append((i, dw, sw, item))
        self.df_w, self.df_s, self.c = Counter(), Counter(), Counter()
        for _, dw, sw, _ in self.rows:
            self.df_w.update(dw)
            self.df_s.update(sw)
            for w in dw:
                for x in sw:
                    self.c[(w, x)] += 1
        self.by_w = defaultdict(set)
        for (w, x) in self.c:
            self.by_w[w].add(x)

    def sources(self, terms, exclude=(), top=10):
        """{structure: share}: where the domain's records found Shopify's evidence for the rows whose own words best
        match the question (BM25 over the rows' words, the best `top` rows, each row's cited structures shared out)."""
        N = len(self.rows)
        avg = sum(len(dw) for _, dw, _, _ in self.rows) / max(1, N)
        qs = {stem(t) for t in terms}
        scored = []
        for i, dw, sw, item in self.rows:
            if i in exclude or not self.cited.get(i):
                continue
            s_ = sum(math.log(1 + (N - self.df_w[t] + 0.5) / (self.df_w[t] + 0.5)) * 2.2 /
                     (1 + 1.2 * (0.25 + 0.75 * len(dw) / avg)) for t in qs if t in dw)
            if s_ > 0:
                scored.append((s_, i))
        scored.sort(key=lambda x: (-x[0], x[1]))
        share, tot = Counter(), 0.0
        for s_, i in scored[:top]:
            c = Counter(self.cited[i])
            for st, n in c.items():
                share[st] += s_ * n / sum(c.values())
            tot += s_
        return {st: v / tot for st, v in share.items()} if tot else {}, [i for _, i in scored[:top]]

    def places(self, terms, exclude=(), top=10, commit=COMMIT):
        """{(file, row locator or ""): share}: the places the best matching rows' Shopify evidence cites (as sources()
        ranks the rows), a place in a folder the registry marks superseded moved to the newer folder's same place."""
        _, best = self.sources(terms, exclude, top)
        if not hasattr(self, "_cites"):
            reg = registry(commit)
            newer_of = {r["folder"]: older_folder(r["default"]) for r in reg if older_folder(r["default"])}
            folders = {r["folder"] for r in reg}
            self._cites = defaultdict(list)
            for i, keys in self._keys.items():
                for k in keys:
                    fo = folder_of(k["path"], folders)
                    path = k["path"]
                    if fo in newer_of:
                        path = newer_of[fo] + path[len(fo):]
                    self._cites[i].append((path, "" if K.LINES.match(k["loc"]) else k["loc"]))
        share = Counter()
        for i in best:
            c = Counter(self._cites.get(i, []))
            for pl, n in c.items():
                share[pl] += n / sum(c.values()) / len(best)
        return dict(share)

    def widen(self, terms, exclude=(), per_term=2):
        ex = [r for r in self.rows if r[0] in exclude]
        N = len(self.rows) - len(ex)
        out, why = [], []
        for t in terms:
            w = stem(t)
            dfw = self.df_w[w] - sum(1 for r in ex if w in r[1])
            if dfw < 2:
                continue
            cands = []
            for x in self.by_w[w]:
                c = self.c[(w, x)] - sum(1 for r in ex if w in r[1] and x in r[2])
                dfs = self.df_s[x] - sum(1 for r in ex if x in r[2])
                if c >= 2 and c / dfw >= 0.25 and (c / dfw) / (dfs / N) >= 3 and stem(x) != w and x not in terms:
                    cands.append((c / dfw * math.log(N / dfs), x, c))
            cands.sort(key=lambda z: (-z[0], z[1]))
            for sc, x, c in cands[:per_term]:
                if x not in out:
                    out.append(x)
                    why.append(f"{t}->{x} ({c} of {dfw} rows)")
        return out, why


_PAIRS = None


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
PLACE = float(os.environ.get("SH_ACCESS_PLACE", "1"))   # how much a place the domain's matching rows cite raises it
AGG = tuple(float(x) for x in os.environ.get("SH_ACCESS_AGG", "1").split(","))  # a group's best items' weights
SPREAD = float(os.environ.get("SH_ACCESS_SPREAD", "0.85"))  # each further group of a structure already listed counts this much less


def lookup(question, top=10, widen_terms=True, exclude=(), access=None, depth=3):
    """{question, terms, widened, widened_from, results: [{rank, structure, file, group, pointers, older}]}.
    Each term of the question is ranked alone (BM25 over an item's own words and the words that place it); an item's
    score is the sum over the terms it holds, times the share of the question's terms it holds ((1 + m) / (1 + n));
    the widened terms add half their sum. Items are gathered by the page they are a form of (an address), else by
    their row or file, at most `depth` pointers a group (one per file in a page's group); a group's score counts
    SPREAD less for each group of its structure already listed, so that one structure does not fill the page."""
    global _PAIRS
    top = max(1, min(50, top))
    db = sqlite3.connect(paths(access)["db"])
    terms = terms_of(question)
    extra, why = [], []
    if widen_terms:
        if _PAIRS is None:
            _PAIRS = Pairs()
        extra, why = _PAIRS.widen(terms, exclude)
    of = defaultdict(set)                     # a widened term -> the question's terms it widens
    for w in why:
        t, _, rest = w.partition("->")
        of[rest.split(" ")[0]].add(t)
    # every item holding a term, scored on each term it holds (BM25, the term alone)
    got = {t: dict(db.execute("SELECT rowid, -bm25(fts, 1.0, 1.0) FROM fts WHERE fts MATCH ? ORDER BY "
                              "bm25(fts, 1.0, 1.0) LIMIT ?", (quote_term(t), DEPTH)))
           for t in terms + extra}
    cands = set().union(*got.values()) if got else set()
    boost = {}
    if widen_terms and PLACE:
        for (f, l), sh in _PAIRS.places(terms, exclude).items():
            for (x,) in db.execute("SELECT id FROM items WHERE file=?" + (" AND loc=?" if l else ""),
                                   (f, l) if l else (f,)):
                boost[x] = max(boost.get(x, 0.0), sh)
    n = max(1, len(terms))
    final = {}
    for i in cands:
        sq = sum(got[t].get(i, 0.0) for t in terms)
        se = sum(got[x].get(i, 0.0) for x in extra)
        m = sum(1.0 if i in got[t] else (0.5 if any(i in got[x] for x in extra if t in of[x]) else 0.0)
                for t in terms)
        if sq or se:
            final[i] = (sq + 0.5 * se) * ((1 + m) / (1 + n)) ** COORD * (1 + PLACE * boost.get(i, 0.0))
    ranked = sorted(final, key=lambda i: (-final[i], i))[:6000]
    stems = [stem(t) for t in terms + extra]
    groups, gscore, gstruct, gn, files = {}, {}, {}, {}, defaultdict(set)
    for i in ranked:
        row = db.execute("SELECT part, off, file, grp, structure, folder, loc, inside, sha FROM items WHERE id=?",
                         (i,)).fetchone()
        file = row[2]
        grp = group_of(file, row[5], row[4], row[6], bool(K.LINES.match(row[6])) and not row[7])
        if grp not in groups:
            groups[grp], gscore[grp], gstruct[grp], gn[grp] = [], final[i], row[4], 1
        elif gn[grp] < len(AGG):        # a group's score: its best items, each weighted by AGG
            gscore[grp] += final[i] * AGG[gn[grp]]
            gn[grp] += 1
        if len(groups[grp]) < depth and not (grp.startswith("http") and file in files[grp]):
            groups[grp].append((i, row))
            files[grp].add(file)
    chosen, used, sigs, merged = [], Counter(), {}, defaultdict(list)
    left = sorted(groups, key=lambda g: (-gscore[g], g))
    while left and len(chosen) < top:
        best = max(left[:200], key=lambda g: (gscore[g] * SPREAD ** used[gstruct[g]], -left.index(g)))
        left.remove(best)
        i0, row0 = groups[best][0]
        it0 = read_item(access, row0[0], row0[1])
        sig = " ".join(words_of(it0, K.parse_key(it0["key"]))[0].split())
        if sig in sigs:      # the same words as a group listed already: listed with it
            merged[sigs[sig]].append(it0["key"])
            continue
        sigs[sig] = best
        chosen.append(best)
        used[gstruct[best]] += 1
    results = []
    for r, g in enumerate(chosen, start=1):
        ptrs, older = [], []
        for i, (part, off, file, grp, structure, folder, loc, inside, sha) in groups[g]:
            it = read_item(access, part, off)
            same = db.execute("SELECT key, folder, rel, loc, inside FROM same WHERE id=?", (i,)).fetchall()
            extra_same = merged.get(g, []) if not ptrs else []
            ptrs.append({"key": it["key"], "score": round(final[i], 4), "quotes": quote(it, stems),
                         "same_words_at": (extra_same + [x[0] for x in same])[:10],
                         "same_words_places": len(same) + len(extra_same)})
            places = [(folder, file[len(folder) + 1:], loc, inside, sha)] + \
                     [(x[1], x[2], x[3], x[4], K.parse_key(x[0])["sha"]) for x in same]
            for fo, rel, lo, ins, sh in places:
                for ok, ofold in db.execute("SELECT key, folder FROM older WHERE rel=? AND loc=? AND inside=?",
                                            (rel, lo, ins)):
                    if older_of.get(ofold) == fo:
                        older.append({"key": ok, "value": "the same" if K.parse_key(ok)["sha"] == sh
                                      else "changed"})
        results.append({"rank": r, "structure": gstruct[g], "file": groups[g][0][1][2], "group": g,
                        "pointers": ptrs, "older": older})
    db.close()
    return {"question": question, "terms": terms, "widened": extra, "widened_from": why,
            "raised_places": len(boost), "results": results}


older_of = {}


def load_older(commit=COMMIT):
    for r in registry(commit):
        n = older_folder(r["default"])
        if n:
            older_of[r["folder"]] = n


def print_lookup(res):
    print(f"question: {res['question']}")
    print(f"terms: {' '.join(res['terms'])}")
    if res["widened"]:
        print(f"widened by: {' '.join(res['widened'])} (the domain's pairings with Shopify's cells: "
              f"{'; '.join(res['widened_from'])})")
    for r in res["results"]:
        print(f"{r['rank']}. {r['structure'] or 'runs'}  {r['group']}")
        for p in r["pointers"]:
            print(f"   {p['key']}")
            for loc, l in p["quotes"]:
                print(f"     {loc}: {l}")
            if p["same_words_places"]:
                print(f"     the same words at {p['same_words_places']} other place(s), first "
                      f"{len(p['same_words_at'])}:")
                for x in p["same_words_at"]:
                    print(f"       {x}")
        for o in r["older"]:
            print(f"   older capture ({o['value']}): {o['key']}")


# --- the newer-capture check (DR-domain-design.md, section 6) --------------------------------------------------------

def at_newer(k, fo, n):
    """What the newer folder holds at the cited place (the same file, locator and --in): the same value (its sha256
    is the key's), changed, or not there."""
    try:
        v, _ = K.located(dict(k, path=n + k["path"][len(fo):]))
    except (LookupError, KeyError, IndexError, ValueError, TypeError):
        return "not there"
    if not k["sha"]:
        return "held (the key states no sha256)"
    got = K.lines_sha(v) if isinstance(v, str) and K.text_value(k) else K.json_sha(v)
    return "the same value" if got == k["sha"] else "changed"


def newer(domain=None, reg_data=None, commit=COMMIT, quiet=False):
    """[(id, file, platform item, key, cited folder, newer folder)] of each domain row's observed-sh key whose folder
    the registry marks superseded; then the decisions resting on them (method/domain_impact.py)."""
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
                    out.append((row["id"], f, f"{platform} {item}", key, fo, n, at_newer(k, fo, n)))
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
            if x[6] != "the same value":
                moved |= I.by_key(x[3], every)
        mk = sorted({h[1] for h in I.dependents(moved, every, links)})
        print(f"of them, the keys whose value changed or is not at the same place of the newer folder: "
              f"{len(moved)} id(s), {len(mk)} decision(s) rest on them")
        print("; ".join(f"{v} {k}" for k, v in sorted(Counter(x[6] for x in out).items())) +
              " at the same place of the newer folder")
        print(f"{len(out)} key(s) in {len({x[0] for x in out})} domain row(s) cite a superseded folder; fed to "
              f"domain_impact.py: {len(changed)} changed id(s), {len(keys)} decision(s) rest on them"
              + (": " + "; ".join(keys) if keys else ""))
    return out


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


def expected(row):
    paths_ = [x.strip() for x in row["expected_paths"].split(";") if x.strip()]
    types = sorted({int(t) for t in re.findall(r"types/(\d+)", row["expected_evidence"])})
    return paths_, types


def hit(ptr_keys, exp_paths, exp_types):
    """(path level, type level) for a list of pointer keys: a key whose path is expected; for a schema path, a key
    whose row is one of the expected types too."""
    p1 = p2 = False
    for key in ptr_keys:
        k = K.parse_key(key)
        if k["path"] in exp_paths:
            p1 = True
            if not GQL.search(k["path"]) or not exp_types:
                p2 = True
            else:
                m = re.match(r"^/data/__schema/types/(\d+)$", k["loc"])
                if m and int(m.group(1)) in exp_types:
                    p2 = True
    return p1, p2


def expected_ids(db, ep, et):
    """The index's items at a known answer's expected places: a schema path's expected types (in the folder that
    supersedes the cited one, where the registry names one), another path's items."""
    newer_of = {o: n for o, n in older_of.items()}
    ids = []
    for p in ep:
        fo = next((o for o in newer_of if p.startswith(o + "/")), None)
        f = newer_of[fo] + p[len(fo):] if fo else p
        if GQL.search(p) and et:
            for t in et:
                ids += [i for (i,) in db.execute("SELECT id FROM items WHERE file=? AND loc=?",
                                                 (f, f"/data/__schema/types/{t}"))]
        else:
            ids += [i for (i,) in db.execute("SELECT id FROM items WHERE file=?", (f,))]
    return ids


def cause(db, ids, terms, extra):
    """A miss's cause, by rule: `not in the index` where no item is at the expected place; `a term the lookup does not
    reach` where the expected place's best item holds under half the question's own terms; else `ranked below`: it
    holds half of them or more, and other items rank above it."""
    if not ids:
        return "not in the index", [], []
    best = (-1, [], [])
    for i in ids:
        h = [t for t in terms if db.execute("SELECT 1 FROM fts WHERE fts MATCH ? AND rowid=?", (quote_term(t), i))
             .fetchone()]
        he = [t for t in extra if db.execute("SELECT 1 FROM fts WHERE fts MATCH ? AND rowid=?", (quote_term(t), i))
              .fetchone()]
        if len(h) + 0.5 * len(he) > best[0]:
            best = (len(h) + 0.5 * len(he), h, he)
    why = "a term the lookup does not reach" if len(best[1]) < len(terms) / 2 else "ranked below"
    return why, best[1], best[2]


def recall(which="development", access=None, quiet=False, widen_terms=True, top=20, write=None):
    load_older()
    rows = [r for r in read_tsv(KNOWN) if r["set"] == which]
    if which != "development" and os.environ.get("SH_ACCESS_HELD_OUT") != "yes":
        raise SystemExit("the held-out rows are for the independent inspection: set SH_ACCESS_HELD_OUT=yes to run them")
    out, rows_out = [], []
    for r in rows:
        res = lookup(r["query"], top=top, widen_terms=widen_terms, exclude=(r["id"],), access=access)
        ep, et = expected(r)
        score = {}
        for n in (10, 20):
            keys_primary = [p["key"] for x in res["results"][:n] for p in x["pointers"]] + \
                [y for x in res["results"][:n] for p in x["pointers"] for y in p["same_words_at"]]
            keys_all = keys_primary + [o["key"] for x in res["results"][:n] for o in x["older"]]
            score[n] = (hit(keys_primary, ep, et), hit(keys_all, ep, et))
        first = next((x["rank"] for x in res["results"] if hit(
            [p["key"] for p in x["pointers"]] + [y for p in x["pointers"] for y in p["same_words_at"]] +
            [o["key"] for o in x["older"]], ep, et)[1]), None)
        out.append((r["id"], score, first, res))
        if write:
            deep = lookup(r["query"], top=50, widen_terms=widen_terms, exclude=(r["id"],), access=access)
            f50 = next((x["rank"] for x in deep["results"] if hit(
                [p["key"] for p in x["pointers"]] + [y for p in x["pointers"] for y in p["same_words_at"]] +
                [o["key"] for o in x["older"]], ep, et)[1]), None)
            db = sqlite3.connect(paths(access)["db"])
            why, held, held_e = ("hit", [], []) if score[10][1][1] else cause(db, expected_ids(db, ep, et),
                                                                              res["terms"], res["widened"])
            db.close()
            rows_out.append([r["id"], r["query"], *(str(score[n][lv][j]).lower() for n in (10, 20) for lv in (1, 0)
                                                    for j in (0, 1)),
                             str(f50 or ""), " ".join(res["terms"]), " ".join(res["widened"]), why,
                             " ".join(held), " ".join(held_e)])
        if not quiet:
            print(f"{r['id']}\t@10 path {score[10][1][0]} type {score[10][1][1]} (default folder only: "
                  f"{score[10][0][0]}/{score[10][0][1]})\t@20 path {score[20][1][0]} type {score[20][1][1]}\t"
                  f"first {first}")
    if not quiet:
        for n in (10, 20):
            for lvl, name in ((0, "path"), (1, "path and type")):
                a = sum(1 for _, s, _, _ in out if s[n][1][lvl])
                b = sum(1 for _, s, _, _ in out if s[n][0][lvl])
                print(f"recall@{n} {name}: {a}/{len(out)} (pointers into default folders only: {b}/{len(out)})")
    if write:
        head = ["id", "query"] + [f"at{n}_{lv}_{lvl}" for n in (10, 20) for lv in ("with_older", "default_only")
                                  for lvl in ("path", "type")] + \
            ["first_type_hit_in_50", "terms", "widened", "cause", "expected_holds", "expected_holds_widened"]
        write_tsv(write, head, rows_out)
    return out


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]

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
        load_older()
        q = rest[0]
        res = lookup(q, top=int(opt("--top", 10)), widen_terms="--no-widen" not in rest,
                     exclude=tuple(opt("--exclude-id", [], many=True)))
        if "--json" in rest:
            print(json.dumps(res, ensure_ascii=False, indent=1))
        else:
            print_lookup(res)
        return 0
    if cmd == "tree" and "--check" in rest:
        return tree_check()
    if cmd == "tree":
        loc = rest[0] if rest and rest[0] in ("en", "ar") else "en"
        pre = next((x for x in rest if x not in ("en", "ar")), "")
        for r in read_tsv(paths()["tree"](loc)):
            if K.unesc(r["url"]).startswith(pre or "/"):
                print(f"{'  ' * int(r['depth'])}{K.unesc(r['title'])}  {r['url']}  {r['md'] or '-'}  {r['key']}")
        return 0
    if cmd == "newer":
        reg = opt("--registry")
        out = newer(domain=opt("--dir"), reg_data=open(reg, "rb").read() if reg else None)
        if not reg and not opt("--dir"):
            write_tsv(os.path.join(ACCESS, "newer-captures.tsv"),
                      ["id", "file", "item", "key", "cited_folder", "newer_folder", "at_the_newer_folder"], out)
        return 0
    if cmd == "fidelity":
        s = opt("--sample")
        checked, bad, _ = fidelity(sample=int(s) if s else None, seed=int(opt("--seed", 20261226)), part=opt("--part"))
        return 1 if bad else 0
    if cmd == "recall":
        recall(opt("--set", "development"), widen_terms="--no-widen" not in rest, write=opt("--write"))
        return 0
    print(__doc__)
    return 64


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
