"""Evidence keys for the domain's records: how a key is written, and check_key(), which resolves a key by structure.

Usage: python3 -I method/domain_keys.py FILE.tsv [--cite] [--limit N]
  Checks the key of every row of an extract or a domain file with the columns item, type, description and key
  (studies/class-model/briefs/DR-domain-design.md, sections 3 and 4, step 7). Prints each failure and a count.
  --cite also runs observed-sh's own `capture/check.py --cite` on each observed-sh key (slow: about 5 s a key); its
  Python is $OBSERVED_SH_PYTHON, else observed-sh's .venv/bin/python (observed-sh README, "Getting it").

A key names where a value is held, in its repository's citation form (PLAN.md, section 6, Evidence):
  observed-sh  observed-sh@<commit>:<path> <at> [--in <pointer>] sha256:<hex>
               the view row's `at`, a place inside it with --in, and the sha256 of the value written compactly
               (observed-sh docs/READING.md, "How to cite"); checked by observed-sh's `capture/check.py --cite`.
  others       <repo>@<commit>:<path> <locator> [--in <pointer>] [sha256:<hex>]
               commit-pinned, as each repository's guide gives it (other-product-class README, "Citing":
               <repo>@<commit>:<path>[:<line>]): the locator is a JSON pointer into a JSON file, a pointer whose first
               segment is the line (from 0) into a JSON Lines file, or L<n>[-L<m>] into a text file; --in a place inside
               the value at the locator (a YAML block's parsed document, a row's member). A text file of one line (a
               minified script or JSON answer, which holds many items on its one line) is cited by a run of its
               characters, L1:C<a>-C<b> (from 1, both included, counted in characters), the sha256 of those characters.
  woocommerce  woocommerce-11.2.1:<path> L<n>[-L<m>] sha256:<hex>
               the release 11.2.1, fixed by the checksum of each file in evidence/product-class/woocommerce-11.2.1/
               files.tsv; the sha256 is of the cited lines joined by newlines.
Inside a locator or a pointer, a space is written %20, a "%" %25 and a tab %09 (RFC 6901's URI fragment form, for those
three only), so that a key is one cell.

check_key(row) resolves the key by structure, not by searching the source: the value at the locator must be the item
the row names (DR-6 of studies/class-model/inspection-DR.md: a payout field quoted under type Order must fail):
  GraphQL (a schema view): the row at `at` is the type the item names, the member at --in has the item's member name,
           and the description, where the row gives one, is the member's own; an enum's value cited at the enum's row
           (no --in) is one of its values;
  OpenAPI: the document holds the item's method and path, and --in is the component and properties the item names, or
           the operation's own request body (`request`) or response (`response:<code>`) and the properties it names; an
           enum value (`<item> = <value>`) at its place in the enum, or at its property, whose enum must hold it;
  an answer or a delivery: the pointer resolves, the JSON path it spells is the item's, the type seen is the row's (an
           options map's `object (<n> entries)`, its count the map's), and the file is the one its run lists for the
           item's endpoint or topic; an observed-sh view row or answer copy read as an instance (`<label>/<file>
           $.path`): the path is spelled from the row's `at` (its place in its source) and --in, and the key's file is
           the one the item names;
  a page:  (a held page's raw.txt or text.txt, item `<folder> <trail>`) the page's own structure (page_items: its
           headings, field bullets, table rows and operation lines) states, at the key's lines, an item with that trail,
           and the description, where the row gives one, is that item's own;
  code:    (a PHP file of the release) the file's sha256 is the release's, and the lines hold the item's last name, quoted, inside the function the
           item names (an enum's value cited at its property's lines: after its `'enum'`); code_description() gives
           such an item's own description at its key (a setting's desc_tip, desc or title where the name is its id, the
           name where the lines hold it as a string value, else the function's docblock), which check_domain.py's
           declared meaning reads;
  release text: a file of the release that is not PHP (readme.txt), read by its lines as text: the file's sha256 is the
           release's, and the whole item is verbatim in the cited lines, as for a statement;
  a list or a statement: the whole item verbatim in the cited value (a JSON value also as its compact text, the
           whitespace around its punctuation normalised on both sides: a statement quoting a row compactly), or, for
           an extract list row `<label> <name>` whose label is its list's folder, the whole name; a member of a map by
           its own name, the pointer's last segment (Zid's feature flags: the member holds only its value).
"""
import csv, hashlib, json, os, re, subprocess, sys
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPOS = {
    "observed-sh": os.environ.get("OBSERVED_SH", "/home/user/observed-sh"),
    "observed-sa": os.environ.get("OBSERVED_SA", "/home/user/observed-sa"),
    "other-product-class": os.environ.get("OTHER_PRODUCT_CLASS", "/home/user/other-product-class"),
    "sharrwah-knowledge-map": ROOT,
    "woocommerce-11.2.1": os.environ.get("WOO_RELEASE", "/home/user/woocommerce-release/11.2.1/woocommerce"),
}
WOO_SUMS = os.path.join(ROOT, "evidence/product-class/woocommerce-11.2.1/files.tsv")
csv.field_size_limit(10**9)


# --- writing -------------------------------------------------------------------------------------------------------

def json_sha(v):
    """observed-sh's capture/fidelity.py json_sha: the value written compactly, keys in their order, UTF-8."""
    return hashlib.sha256(json.dumps(v, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()


def lines_sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def enc(s):
    return s.replace("%", "%25").replace(" ", "%20").replace("\t", "%09")


def dec(s):
    return s.replace("%20", " ").replace("%09", "\t").replace("%25", "%")


def ptr(*parts):
    """A JSON pointer (RFC 6901) from its segments."""
    return "".join("/" + str(p).replace("~", "~0").replace("/", "~1") for p in parts)


def unptr(seg):
    """A JSON pointer's segment (as parse_key gives it) as the key it names: RFC 6901's ~1 and ~0."""
    return seg.replace("~1", "/").replace("~0", "~")


def pointer(doc, p):
    if p in ("", None):
        return doc
    for seg in p.split("/")[1:]:
        seg = seg.replace("~1", "/").replace("~0", "~")
        doc = doc[int(seg)] if isinstance(doc, list) else doc[seg]
    return doc


@lru_cache(maxsize=None)
def head(repo):
    if repo == "woocommerce-11.2.1":
        return None
    return subprocess.run(["git", "-C", REPOS[repo], "rev-parse", "HEAD"], capture_output=True, text=True,
                          check=True).stdout.strip()


@lru_cache(maxsize=None)
def last_change(repo, path):
    """The commit that last changed a file, from HEAD: a key of this repository is pinned there, so that a later commit
    (this repository moves with every change to the work) does not re-pin a key whose file is unchanged. A file the
    history does not hold, or one changed in the working tree, is pinned at HEAD."""
    r = REPOS[repo]
    dirty = subprocess.run(["git", "-C", r, "status", "--porcelain", "--", path], capture_output=True, text=True).stdout
    c = subprocess.run(["git", "-C", r, "log", "-1", "--format=%H", "HEAD", "--", path], capture_output=True,
                       text=True).stdout.strip()
    return c if c and not dirty.strip() else head(repo)


def key(repo, path, locator, inside=None, sha=None, commit=None):
    if repo == "woocommerce-11.2.1":
        k = f"{repo}:{path} {enc(locator)}"
    else:
        if not commit:
            commit = last_change(repo, path) if repo == "sharrwah-knowledge-map" else head(repo)
        k = f"{repo}@{commit}:{path} {enc(locator)}"
    if inside:
        k += f" --in {enc(inside)}"
    if sha:
        k += f" sha256:{sha}"
    return k


KEY = re.compile(r"^(?P<repo>[a-z0-9.-]+)(?:@(?P<commit>[0-9a-f]{7,40}))?:(?P<path>\S+) (?P<loc>\S+)"
                 r"(?: --in (?P<inside>\S+))?(?: sha256:(?P<sha>[0-9a-f]{64}))?$")


def parse_key(k):
    m = KEY.match(k or "")
    if not m:
        return None
    d = m.groupdict()
    d["loc"] = dec(d["loc"])
    d["inside"] = dec(d["inside"]) if d["inside"] else None
    return d


# --- escaping of cells -----------------------------------------------------------------------------------------------

def esc(s):
    """A cell's text with backslash, tab and line breaks escaped (\\\\, \\t, \\n, \\r), so a TSV row is one line."""
    return str(s).replace("\\", "\\\\").replace("\t", "\\t").replace("\n", "\\n").replace("\r", "\\r")


def unesc(s):
    return re.sub(r"\\(.)", lambda m: {"t": "\t", "n": "\n", "r": "\r"}.get(m.group(1), m.group(1)), s)


# --- reading at a commit ---------------------------------------------------------------------------------------------

@lru_cache(maxsize=64)
def show(repo, commit, path):
    if repo == "woocommerce-11.2.1":
        fp = os.path.join(REPOS[repo], path)
        return open(fp, "rb").read() if os.path.isfile(fp) else None
    p = subprocess.run(["git", "-C", REPOS[repo], "show", f"{commit}:{path}"], capture_output=True)
    return p.stdout if p.returncode == 0 else None


@lru_cache(maxsize=None)
def woo_sums():
    with open(WOO_SUMS, encoding="utf-8", newline="") as f:
        return {r["path"]: r["sha256"] for r in csv.DictReader(f, delimiter="\t")}


def text_lines(data):
    """Lines as sed counts them (observed-sh READING, "How to cite")."""
    t = data.decode("utf-8", "replace")
    ls = t.split("\n")
    if ls and ls[-1] == "":
        ls.pop()
    return ls


LINES = re.compile(r"^L(\d+)(?:-L(\d+))?$")
CHARS = re.compile(r"^L(\d+):C(\d+)-C(\d+)$")      # characters a to b (from 1, both included) of line n


def text_value(k):
    """Whether the key's value is text read by lines or characters (its sha256 is of that text)."""
    return bool(LINES.match(k["loc"]) or CHARS.match(k["loc"])) and k["inside"] is None


def located(k):
    """(the value at the key's locator, then at --in; the whole file's bytes) or raises LookupError."""
    data = show(k["repo"], k["commit"], k["path"])
    if data is None:
        raise LookupError(f"no file {k['path']} at {k['commit'] or 'the release'}")
    loc, m = k["loc"], LINES.match(k["loc"])
    c = CHARS.match(loc)
    if c:
        n, a, b = (int(x) for x in c.groups())
        ls = text_lines(data)
        if n > len(ls) or n < 1 or a < 1 or b < a or b > len(ls[n - 1]):
            raise LookupError(f"line {n} has no characters {a} to {b}")
        if k["inside"] is not None:
            raise LookupError("a run of characters takes no --in")
        return ls[n - 1][a - 1:b], data
    if m:
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        ls = text_lines(data)
        if b > len(ls) or a < 1:
            raise LookupError(f"the file has {len(ls)} lines")
        value = "\n".join(ls[a - 1:b])
        if k["inside"] is not None:
            value = pointer(yaml_doc(value), k["inside"])
        return value, data
    if k["path"].endswith(".jsonl"):
        if k["repo"] == "observed-sh" and view_rows(k["path"]):
            value = view_index(k["repo"], k["commit"], k["path"]).get(loc)
            if value is None and re.match(r"^/\d+(/|$)", loc):   # rows held before the view had `at`: by line, from 0
                first, _, rest = loc[1:].partition("/")
                value = pointer(jsonl_rows(k["repo"], k["commit"], k["path"])[int(first)], "/" + rest if rest else "")
            if value is None:
                raise LookupError(f"no row has at {loc}")
        else:
            first, _, rest = loc[1:].partition("/")
            value = pointer(jsonl_rows(k["repo"], k["commit"], k["path"])[int(first)], "/" + rest if rest else "")
    else:
        value = pointer(json_file(k["repo"], k["commit"], k["path"]), loc)
    if k["inside"] is not None:
        value = pointer(value, k["inside"])
    return value, data


@lru_cache(maxsize=32)
def view_index(repo, commit, path):
    """A view's rows by their `at`, as the commit holds them (each row as loaded: its `at` kept)."""
    out = {}
    for l in text_lines(show(repo, commit, path)):
        if l.strip():
            r = json.loads(l)
            out.setdefault(r.get("at"), r)
    return out


@lru_cache(maxsize=32)
def jsonl_rows(repo, commit, path):
    return [json.loads(l) for l in text_lines(show(repo, commit, path)) if l.strip()]


@lru_cache(maxsize=256)
def json_file(repo, commit, path):
    return json.loads(show(repo, commit, path))


@lru_cache(maxsize=4096)
def view_rows(path):
    """Whether an observed-sh .jsonl file is a view (its rows are cited by their `at`): the meta.json of its folder, or
    of a folder above it within its structure (product-taxonomy's categories/<vertical>.jsonl), names it under
    view.rows by its path from there. A structure held in one folder with no label (structures/shopify/admin-router)
    is its own folder."""
    folder = os.path.dirname(path)
    while folder.count("/") >= 2:                      # structures/<platform>/<structure>[/<label>], at the highest
        meta = os.path.join(REPOS["observed-sh"], folder, "meta.json")
        if os.path.isfile(meta):
            rows = (json.load(open(meta, encoding="utf-8")).get("view") or {}).get("rows") or {}
            return os.path.relpath(path, folder) in rows
        folder = os.path.dirname(folder)
    return False


@lru_cache(maxsize=64)
def yaml_doc(text):
    """The OpenAPI document of a Markdown page's ```yaml block, its lines given (the fences excluded)."""
    import yaml
    return yaml.safe_load(text)


# --- the structure an item names -------------------------------------------------------------------------------------

def gql_item(item):
    """'Type' or 'Type.member'."""
    t, _, m = item.partition(".")
    return t, m


OPENAPI_ITEM = re.compile(r"^(?P<method>GET|POST|PUT|PATCH|DELETE|HEAD|OPTIONS) (?P<path>\S+)(?: (?P<rest>.+))?$")


COMB = r"\{(?:allOf|oneOf|anyOf):\d+\}"


BODY = re.compile(r"^(?P<which>request|response:(?P<code>[^.\[{(]+))(?:\((?P<ctype>[^()\s]+)\))?(?=\.|\[\]|\{|$)")


def body_match(rest, path, method, doc):
    """BODY's match of an item's rest, a response's code read as the longest of the operation's own response codes
    that starts it (a code may hold a space or a colon: `x-200:Deprecated Response`)."""
    if rest.startswith("response:") and doc is not None:
        try:
            codes = [str(c) for c in (pointer(doc, ptr("paths", path, method, "responses")) or {})]
        except (KeyError, IndexError, TypeError):
            codes = []
        for c in sorted(codes, key=len, reverse=True):
            after = rest[len("response:") + len(c):]
            if rest[len("response:"):].startswith(c) and (after == "" or after[0] in ".[{("):
                return re.match(rf"^(?P<which>response:(?P<code>{re.escape(c)}))(?:\((?P<ctype>[^()\s]+)\))?(?=\.|\[\]|\{{|$)", rest)
    return BODY.match(rest)


def openapi_pointer(rest, path=None, method=None, doc=None):
    """'Comp.prop[].sub' -> /components/schemas/Comp/properties/prop/items/properties/sub, with {anyOf:<i>} for a member
    of a combinator and ' = <value>' for an enum value: (pointer, enum value or None). An operation's own body, outside
    components/schemas, is `request` (its request body's schema) or `response:<code>` (that response's schema), with
    `(<content type>)` after it where the operation has more than one: `request.amount` ->
    /paths/<path>/<method>/requestBody/content/<content type>/schema/properties/amount (the path and method given)."""
    enum = None
    if " = " in rest:
        rest, enum = rest.split(" = ", 1)
    b = body_match(rest, path, method, doc) if rest.startswith(("request", "response:")) else None
    if b:
        if b.group("which") == "request":
            base = ["paths", path, method, "requestBody"]
        else:
            base = ["paths", path, method, "responses", b.group("code")]
        ctype = b.group("ctype")
        if ctype is None:
            content = pointer(doc, ptr(*base) + "/content") if doc is not None else {}
            if not isinstance(content, dict) or len(content) != 1:
                raise LookupError(f"{b.group('which')} has {len(content or {})} content types: name one, "
                                  f"`{b.group('which')}(<content type>)`")
            ctype = next(iter(content))
        parts, tail = base + ["content", ctype, "schema"], rest[b.end():]
    else:
        m = re.match(rf"^(.+?)(?=\.|\[\]|{COMB}|$)", rest)
        comp, tail = m.group(1), rest[m.end():]
        parts = ["components", "schemas", comp]
    pos = 0
    while pos < len(tail):
        seg = re.compile(rf"\[\]|{COMB}|\.(.+?)(?=\.|\[\]|{COMB}|$)").match(tail, pos)
        if not seg:
            raise LookupError(f"the item's tail {tail[pos:]!r} is not .<property>, [] or {{<combinator>:<i>}}")
        t = seg.group(0)
        if t == "[]":
            parts.append("items")
        elif t.startswith("{"):
            c, i = t[1:-1].split(":")
            parts += [c, i]
        else:                        # a property: the longest the schema declares there, a name may hold a dot
            name = seg.group(1)
            try:
                node = pointer(doc, ptr(*parts)) if doc is not None else None
            except (KeyError, IndexError, TypeError):
                node = None
            props = (node or {}).get("properties") if isinstance(node, dict) else None
            for k in sorted(props or {}, key=len, reverse=True):
                after = tail[pos + 1 + len(k):]
                if tail[pos + 1:].startswith(k) and (after == "" or after.startswith((".", "[]", "{"))):
                    name = k
                    break
            parts += ["properties", name]
            pos += 1 + len(name)
            continue
        pos = seg.end()
    return ptr(*parts), enum


def json_path(p):
    """A JSON pointer spelled as a JSON path, array indexes as []: /data/0/amount -> $.data[].amount."""
    out = "$"
    for seg in p.split("/")[1:]:
        seg = seg.replace("~1", "/").replace("~0", "~")
        out += "[]" if seg.isdigit() else "." + seg
    return out


def seen_type(v):
    return {dict: "object", list: "array", str: "string", bool: "boolean", type(None): "null"}.get(
        type(v), "integer" if isinstance(v, int) else "number")


def example(v):
    s = json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    return s if len(s) <= 200 else s[:199] + "…"


# --- the check -------------------------------------------------------------------------------------------------------

def check_key(row, cite=False):
    """(ok, reason): the row's key resolves, by structure, to the item, type and description the row states."""
    k = parse_key(row.get("key", ""))
    if not k:
        return False, "the key is not in a citation form this check reads"
    if k["repo"] not in REPOS:
        return False, f"unknown repository {k['repo']}"
    if k["repo"] != "woocommerce-11.2.1" and not k["commit"]:
        return False, "the key names no commit"
    item, desc = row.get("item", ""), unesc(row.get("description", ""))
    try:
        value, data = located(k)
    except (LookupError, KeyError, IndexError, ValueError, TypeError) as e:
        return False, f"the locator resolves to nothing: {e}"
    if k["sha"]:
        got = lines_sha(value) if isinstance(value, str) and text_value(k) else json_sha(value)
        if got != k["sha"]:
            return False, f"the value's sha256 is {got}, not the key's"
    kind = source_kind(k, item)
    try:
        if kind == "graphql":
            ok, why = check_gql(k, item, desc, row)
        elif kind == "openapi":
            ok, why = check_openapi(k, item, desc, data)
        elif kind == "instance":
            ok, why = check_instance(k, item, row, value)
        elif kind == "code":
            ok, why = check_code(k, item, value)
        elif kind == "page":
            ok, why = check_page(k, item, desc, data)
        elif kind == "release text":
            ok, why = check_release_text(k, item, value, data)
        else:
            ok, why = check_list(item, value, k)
    except (LookupError, KeyError, IndexError, ValueError, TypeError, AttributeError) as e:
        return False, f"the structure the item names is not there: {type(e).__name__} {e}"
    if ok and cite and k["repo"] == "observed-sh":
        return cite_sh(k)
    return ok, why


def woo_code(k):
    """Whether a release key cites code (a PHP file); the release's other files (readme.txt, a JSON or Markdown file)
    are read by line, as text."""
    return k["repo"] == "woocommerce-11.2.1" and k["path"].endswith(".php")


def source_kind(k, item):
    if woo_code(k):
        return "code"
    if k["repo"] == "woocommerce-11.2.1":
        return "release text"
    if re.search(r"structures/shopify/[a-z-]*graphql-schema/", k["path"]) and k["path"].endswith("items.jsonl"):
        return "graphql"
    if OPENAPI_ITEM.match(item) and (k["path"].endswith("docs-operations/md-openapi/items.jsonl") or LINES.match(k["loc"])):
        return "openapi"
    if is_page_item(k, item):
        return "page"
    if re.search(r" \$(?:[.\[]|$)", item):     # a JSON path ($, $.a, $[]...), not a price ("$27")
        return "instance"
    return "list"


# --- a page held as Markdown in this repository's runs (a BigCommerce reference page, a Zid page with no OpenAPI) ----

PAGE_PATH = re.compile(r"^evidence/product-class/runs/[^/]+/items/(?P<label>[^/]+)/(?:raw|text)\.txt$")
PAGE_HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
PAGE_FIELD = re.compile(r"^(\s*)[-*+]\s+`([^`]+)`\s*(?:\(([^()]*)\))?\s*(?:(?:—|–|-|:)\s*)?(.*)$")
PAGE_OP = re.compile(r"^\s*(?:\*\*)?(GET|POST|PUT|PATCH|DELETE)(?:\*\*)?\s+(https?://\S+|/\S*)\s*$")
PAGE_TABLE_SEP = re.compile(r"^\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")


def page_norm(t):
    """A page's text as an item names it: HTML tags and ** dropped, a link `[text](address)` as its text, whitespace
    collapsed."""
    t = re.sub(r"!?\[([^\]]*)\]\([^)\s]*\)", r"\1", t)
    return " ".join(re.sub(r"<[^>]+>", " ", t).replace("**", "").split())


def page_cells(line):
    s = line.strip()
    s = s[1:] if s.startswith("|") else s
    s = s[:-1] if s.endswith("|") else s
    return [c.strip() for c in s.split("|")]


def page_items(lines):
    """The items a Markdown page states, by its structure: [{a, b, trail, type, description}], lines counted from 1.
    - a heading (`#`…`######`): its trail is the headings above it, by level, then its own text; its description the
      paragraph right after it, if any, which its lines (a to b) take in;
    - a field: a bullet whose first word is in backquotes (`- \\`name\\` (type) — description`), under the headings
      above it and the field bullets it is indented under; an `Allowed values:` line indented under it gives each
      backquoted value as `<field> = <value>`, at that line;
    - a table's row (a header row, its separator, then rows): its first cell, under the headings above; its other
      cells are its description and the header names its type;
    - an operation line (`GET https://…`, `**POST** /path`, backquoted or not): the method and path.
    Lines inside a fenced block (```), blockquotes (`>`) and other prose give no item. A name or heading is written as
    page_norm() gives it (HTML tags and ** dropped)."""
    out, heads, bullets, fence, table, skip = [], [], [], False, None, set()
    n = len(lines)
    for i, raw in enumerate(lines, start=1):
        line = raw.rstrip("\r")
        if line.lstrip().startswith("```"):
            fence, table = not fence, None
            continue
        if fence or i in skip:
            continue
        if not line.strip():
            table = None
            continue
        h = PAGE_HEADING.match(line)
        if h:
            level, text = len(h.group(1)), page_norm(h.group(2))
            heads = [x for x in heads if x[0] < level] + [(level, text)]
            bullets, table = [], None
            j, para = i + 1, []
            while j <= n and not lines[j - 1].strip():
                j += 1
            k = j
            while k <= n and lines[k - 1].strip() and not PAGE_OP.match(lines[k - 1].replace("`", "")) and \
                    not re.match(r"^\s*(#|[-*+]\s|\d+\.\s|\||>|```|<|:::|!\[)", lines[k - 1]):
                para.append(lines[k - 1])
                k += 1
            b = k - 1 if para else i
            out.append({"a": i, "b": b, "trail": [t for _, t in heads], "type": f"heading {level}",
                        "description": page_norm(" ".join(para))})
            continue
        trail = [t for _, t in heads]
        if line.lstrip().startswith("|"):
            cells = page_cells(line)
            if table is None:
                if i < n and PAGE_TABLE_SEP.match(lines[i].strip()):
                    table = cells
                    skip.add(i + 1)
                continue
            name = page_norm(cells[0].replace("`", "")) if cells else ""
            if name:
                out.append({"a": i, "b": i, "trail": trail + [name],
                            "type": "table row (" + " | ".join(page_norm(c) for c in table) + ")",
                            "description": " | ".join(page_norm(c) for c in cells[1:])})
            continue
        table = None
        op = PAGE_OP.match(line.replace("`", ""))
        if op:
            out.append({"a": i, "b": i, "trail": trail + [f"{op.group(1)} {op.group(2)}"], "type": "operation",
                        "description": ""})
            continue
        indent = len(line) - len(line.lstrip())
        f = PAGE_FIELD.match(line)
        if f or re.match(r"^\s*[-*+]\s", line):
            while bullets and bullets[-1][0] >= indent:
                bullets.pop()
        if f:
            name = f.group(2).strip()
            out.append({"a": i, "b": i, "trail": trail + [b for _, b in bullets] + [name],
                        "type": (f.group(3) or "").strip(), "description": page_norm(f.group(4) or "")})
            bullets.append((indent, name))
            continue
        av = re.match(r"^\s*[-*+]\s+Allowed values:\s*(.*)$", line)
        if av and bullets:
            parent = [b for _, b in bullets]
            for v in re.findall(r"`([^`]+)`", av.group(1)):
                out.append({"a": i, "b": i, "trail": trail + parent[:-1] + [f"{parent[-1]} = {v}"], "type": "enum value",
                            "description": ""})
    return out


def is_page_item(k, item):
    """A page item: a key of this repository into a held page's raw.txt or text.txt, by its lines, no --in, whose item
    is `<the page's folder> <trail>` with a trail of two or more steps, or one whose first cited line is a heading."""
    m = PAGE_PATH.match(k["path"])
    if k["repo"] != "sharrwah-knowledge-map" or not m or not LINES.match(k["loc"]) or k["inside"]:
        return False
    label, _, name = item.partition(" ")
    if label != m.group("label") or not name:
        return False
    if " > " in name:
        return True
    data = show(k["repo"], k["commit"], k["path"])
    a = int(LINES.match(k["loc"]).group(1))
    ls = text_lines(data) if data is not None else []
    return a <= len(ls) and bool(PAGE_HEADING.match(ls[a - 1]))


def check_page(k, item, desc, data):
    """A page item resolves by the page's structure (page_items): the item the page states at the key's lines has the
    item's trail, and the description, where the row gives one, is that item's own. The leaf's name is on the first
    cited line too."""
    label, _, name = item.partition(" ")
    lm = LINES.match(k["loc"])
    a, b = int(lm.group(1)), int(lm.group(2) or lm.group(1))
    lines = text_lines(data)
    at = [x for x in page_items(lines) if x["a"] == a]
    if not at:
        return False, f"the page states no heading, field, table row or operation at L{a}"
    want = [x for x in at if " > ".join(x["trail"]) == name]
    if not want:
        return False, f"the page's item at L{a} is {' > '.join(at[0]['trail'])!r}, not {name!r}"
    x = want[0]
    if x["b"] != b:
        return False, f"the item takes L{x['a']}" + (f"-L{x['b']}" if x['b'] != x['a'] else "") + f", not {k['loc']}"
    leaf = x["trail"][-1].split(" = ", 1)[-1] if x["type"] == "enum value" else x["trail"][-1]
    if leaf not in page_norm(lines[a - 1]) and leaf not in page_norm(lines[a - 1].replace("`", "")):
        return False, f"L{a} does not name {leaf!r}"
    if desc and " ".join(desc.split()) != x["description"]:
        return False, f"the description is not {name}'s own"
    return True, "ok"


def check_gql(k, item, desc, row):
    tname, member = gql_item(item)
    whole, _ = located(dict(k, inside=None))
    if whole.get("name") != tname:
        return False, f"the row at {k['loc']} is type {whole.get('name')}, not {tname}"
    if member and not k["inside"] and whole.get("kind") == "ENUM":
        # an enum's value cited at the enum's own row (an enum read as one row, its values in its type): the value is
        # one of the enum's, and the description, where the row gives one, is the value's own
        v = next((f for f in whole.get("enumValues") or [] if f.get("name") == member), None)
        if v is None:
            return False, f"the enum {tname} has no value {member}"
        if desc and desc != (v.get("description") or ""):
            return False, f"the description is not {item}'s own"
        return True, "ok"
    if member:
        if not k["inside"] or not re.match(r"^/(fields|inputFields|enumValues)/\d+$", k["inside"]):
            return False, "a member is cited with --in /fields/<i>, /inputFields/<i> or /enumValues/<i>"
        v = pointer(whole, k["inside"])
        if v.get("name") != member:
            return False, f"{tname}{k['inside']} is {v.get('name')}, not {member}"
        own = v.get("description") or ""
    else:
        if k["inside"]:
            return False, "a type is cited without --in"
        own = whole.get("description") or ""
    if desc and desc != own:
        return False, f"the description is not {item}'s own"
    return True, "ok"


def check_openapi(k, item, desc, data):
    m = OPENAPI_ITEM.match(item)
    if LINES.match(k["loc"]):        # a YAML block in a page
        lm = LINES.match(k["loc"])
        a, b = int(lm.group(1)), int(lm.group(2) or lm.group(1))
        doc = yaml_doc("\n".join(text_lines(data)[a - 1:b]))
        inside = k["inside"] or ""
    else:                              # a docs-operations row: /<line>/document/...
        first = k["loc"][1:].partition("/")[0]
        rowv = jsonl_rows(k["repo"], k["commit"], k["path"])[int(first)]
        doc = rowv["document"]
        inside = (k["loc"][1 + len(first):] + (k["inside"] or "")).removeprefix("/document")
    ops = (doc.get("paths") or {}).get(m.group("path")) or {}
    if m.group("method").lower() not in ops:
        return False, f"the document holds no {m.group('method')} {m.group('path')}"
    rest = m.group("rest")
    if not rest:
        return (True, "ok") if inside in ("", ptr("paths", m.group("path"), m.group("method").lower())) else \
            (False, "an operation is cited at its paths entry")
    if rest.startswith("scope:"):
        sec = pointer(doc, inside) if inside else None
        names = [s for d in (sec or []) for v in d.values() for s in v]
        return (True, "ok") if rest[6:] in names else (False, f"the security there has no scope {rest[6:]}")
    want, enum = openapi_pointer(rest, m.group("path"), m.group("method").lower(), doc)
    if enum is not None and inside == want:
        # an enum value cited at its property (an enum read as one row, its values in its type): one of its values
        prop = pointer(doc, want)
        vals = [str(x) for x in (prop.get("enum") or [])] if isinstance(prop, dict) else []
        if enum not in vals:
            return False, f"{want}'s enum has no value {enum}"
        own = {str(e.get("value")): e.get("description") or "" for e in prop.get("x-apidog-enum") or [] if isinstance(e, dict)}
        if desc and desc != own.get(enum, ""):
            return False, f"the description is not {enum}'s own"
        return True, "ok"
    if enum is not None:                 # an enum value: cited at its place in the property's enum
        m2 = re.match(r"^(.*)/enum/(\d+)$", inside)
        if not m2 or m2.group(1) != want:
            return False, f"the item names {want}/enum/<i>, the key {inside}"
        prop = pointer(doc, want)
        if str(prop["enum"][int(m2.group(2))]) != enum:
            return False, f"{want}/enum/{m2.group(2)} is {prop['enum'][int(m2.group(2))]}, not {enum}"
        own = {str(e.get("value")): e.get("description") or "" for e in prop.get("x-apidog-enum") or [] if isinstance(e, dict)}
        if desc and desc != own.get(enum, ""):
            return False, f"the description is not {enum}'s own"
        return True, "ok"
    if inside != want:
        return False, f"the item names {want}, the key {inside}"
    v = pointer(doc, inside)
    if desc and desc != (v.get("description") or v.get("title") or ""):
        return False, f"the description is not {rest}'s own"
    return True, "ok"


def check_instance(k, item, row, value):
    endpoint, _, path = item.rpartition(" $")
    path = "$" + path
    if k["repo"] == "observed-sh" and k["path"].endswith(".jsonl"):
        # a view row, at its `at`: the pointer is --in, after the place the `at` names in its source (`<file>#<pointer>`
        # or `<pointer>`), so the JSON path is the value's place in the answer or file the row is read from
        loc = k["loc"]
        frag = loc.split("#", 1)[1] if "#" in loc else (loc if loc.startswith("/") and not
                                                         re.match(r"^/\d+(/\d+)*$", loc) else "")
        inside = frag + (k["inside"] or "")
    elif k["repo"] == "observed-sh":                   # a JSON file that is no view's (a structure's answer copy)
        inside = k["loc"] + (k["inside"] or "")
    elif k["path"].endswith(".jsonl"):                 # /<line>/..., then --in
        inside = "/" + k["loc"][1:].partition("/")[2] if "/" in k["loc"][1:] else ""
        inside = inside.rstrip("/") + (k["inside"] or "")
    else:
        inside = k["loc"] + (k["inside"] or "")
    if k["path"].endswith("app-webhook-deliveries/demo/items.jsonl"):
        if not inside.startswith("/payload"):
            return False, "a delivery's value is cited inside its payload"
        inside = inside[len("/payload"):]
    spelled = json_path(inside)
    if spelled != path:
        return False, f"the pointer spells {spelled}, the item {path}"
    # the type as seen, or as seen with what the extract counts in it (`object (2221 entries)`: an options map)
    if row.get("type") and row["type"] != seen_type(value) and not (
            row["type"].startswith(seen_type(value) + " (") and row["type"].endswith(" entries)")
            and isinstance(value, dict) and row["type"] == f"{seen_type(value)} ({len(value)} entries)"):
        return False, f"the value seen is {seen_type(value)}, not {row['type']}"
    ok, why = endpoint_of(k, endpoint)
    return (True, "ok") if ok else (False, why)


def endpoint_of(k, endpoint):
    """The file is the one its run lists for the endpoint or topic the item names."""
    repo, path = k["repo"], k["path"]
    if repo == "observed-sh" and "/webhook-deliveries" in path:
        body = k["loc"].rstrip("#").rsplit("/", 1)[-1]
        items = [json.loads(l) for l in text_lines(show(repo, k["commit"], path.rsplit("/", 1)[0] + "/items.jsonl"))]
        for r in items:
            if r.get("body_file") == body and os.path.dirname(k["loc"]).endswith("files"):
                topic = {a.lower(): b for a, b in r.get("headers", [])}.get("x-shopify-topic")
                return (topic == endpoint), f"the delivery's topic is {topic}, not {endpoint}"
        return False, "no delivery holds that body"
    if repo == "observed-sh" and path.startswith("structures/"):
        # a structure's view file or answer copy, read as an instance: the item's endpoint is the file's place in its
        # label folder (`<label>/<file>`), so the key's file is the one the item names
        return (path.endswith("/" + endpoint) and endpoint.count("/") >= 1), \
            f"the key's file {path} is not the item's {endpoint}"
    if repo == "observed-sa" and path.endswith("app-webhook-deliveries/demo/items.jsonl"):
        r = jsonl_rows(repo, k["commit"], path)[int(k["loc"][1:].split("/")[0])]
        return (r.get("event") == endpoint), f"the delivery's event is {r.get('event')}, not {endpoint}"
    if repo == "observed-sa" and "/responses/" in path:
        run = path.split("/responses/")[0]
        for l in text_lines(show(repo, k["commit"], run + "/responses.jsonl")):
            r = json.loads(l)
            if r.get("file") == "responses/" + path.rsplit("/", 1)[-1]:
                got = f"{r['method']} {r['host']}{r['path']}"
                return (got == endpoint or normal(got) == endpoint), f"the run lists that file for {got}"
        return False, "the run lists no call with that file"
    if repo == "other-product-class" and "/answers/" in path:
        run = path.split("/answers/")[0]
        rel = path[len(run) + 1:]
        gots = []                        # a file the run lists for several calls (the same bytes answered twice)
        for l in text_lines(show(repo, k["commit"], run + "/answers.jsonl")):
            r = json.loads(l)
            if r.get("file") == rel:
                gots.append(f"{r['method']} {r['host']}{opc_path(r)}")
        if not gots:
            return False, "the run lists no answer with that file"
        return (endpoint in gots), f"the run lists that file for {' and '.join(gots)}"
    if repo == "observed-sa" and path.startswith("structures/"):
        return True, "ok"                # a structure's own source (the kyc-schema answer)
    return False, f"no endpoint check for {path}"


def opc_path(r):
    """A WordPress answer's endpoint is its rest_route; any other's, its path."""
    q = (r.get("calls") or [{}])[0].get("query") or ""
    m = re.search(r"(?:^|&)rest_route=([^&]+)", q)
    if m:
        from urllib.parse import unquote
        return "?rest_route=" + unquote(m.group(1))
    return r["path"]


def normal(endpoint):
    """Ids in a path written {id}, as observed-sa's index/rest-endpoints.tsv writes them."""
    return re.sub(r"/(\d+|[0-9a-f]{8}-[0-9a-f-]{27,}|[0-9a-f]{24,})(?=/|$)", "/{id}", endpoint)


def check_release_text(k, item, value, data):
    """A text file of the release that is not code (readme.txt): the file is the release's, the key cites lines, and the
    item is found verbatim in them, as a statement's phrase is (check_list)."""
    want = woo_sums().get(k["path"])
    if not want:
        return False, f"{k['path']} is not a file of the release (files.tsv)"
    if hashlib.sha256(data).hexdigest() != want:
        return False, f"{k['path']}'s sha256 is not the release's"
    if not LINES.match(k["loc"]) or k["inside"] is not None:
        return False, "a text file of the release is cited by its lines, L<n>[-L<m>]"
    return check_list(item, value, k)


def check_code(k, item, value):
    """Code: the file is the release's, and the lines name the item's last name inside the function the item names (or
    in the file that function includes)."""
    data = show(k["repo"], None, k["path"])
    want = woo_sums().get(k["path"])
    if not want:
        return False, f"{k['path']} is not a file of the release (files.tsv)"
    if hashlib.sha256(data).hexdigest() != want:
        return False, f"{k['path']}'s sha256 is not the release's"
    m = LINES.match(k["loc"])
    a, b = int(m.group(1)), int(m.group(2) or m.group(1))
    fn, _, rest = item.partition(" ")
    name = rest.split(" = ", 1)[1] if " = " in rest else rest
    if " = " in rest and "'enum'" in value:
        # an enum's value cited at its property's lines (an enum read as one row): the value is in the enum's array,
        # after `'enum'`, not merely a word of the property's other keys
        value = value[value.index("'enum'"):]
    if not rest:
        cands = ["title"]                  # a schema itself, cited at its title
    elif name.endswith(" enum"):
        cands = ["enum"]
    else:
        cands = [name, re.split(r"\.|\[\]\.?", name)[-1]]
    if not any(c and re.search(r"(?<![\w-])" + re.escape(c) + r"(?![\w-])", value) for c in cands):
        return False, f"lines {a}-{b} do not name {cands[-1]}"
    fname = fn.split("::")[-1]
    span = function_span(text_lines(data), fname)
    if span:
        if not (span[0] <= a and b <= span[1]):
            return False, f"lines {a}-{b} are not inside {fname}"
        return True, "ok"
    for rel in sorted(woo_sums()):
        if rel.endswith(".php") and (rel.startswith("includes/") or rel.startswith("src/")):
            src = show(k["repo"], None, rel)
            if src and re.search(rb"function\s+" + re.escape(fname.encode()) + rb"\s*\(", src):
                if k["path"].encode() in src:
                    return True, "ok (the file the function includes)"
                return False, f"{k['path']} is not {fname}'s file, nor one it includes"
    return False, f"no function {fname} in the release"


def function_span(lines, name):
    """The lines (from 1) of a PHP function's body, by its braces."""
    for i, l in enumerate(lines):
        if re.search(rf"\bfunction\s+{re.escape(name)}\s*\(", l):
            depth, started = 0, False
            for j in range(i, len(lines)):
                depth += lines[j].count("{") - lines[j].count("}")
                started = started or "{" in lines[j]
                if started and depth <= 0:
                    return i + 1, j + 1
    return None


def php_arrays(text, groups=False):
    """[(first line, last line, has `'id' =>`)], lines from 1, of each array literal of a PHP text (`array( … )` or a
    `[ … ]` that is not an index), its brackets matched outside strings and comments; `has_id` where a key `'id'` (or
    "id") is one of its own members. With `groups`, [(first line, last line, kind)] of every bracketed group, a call's
    `( … )` and an index's `[ … ]` too (kind `array`, `(` or `[`)."""
    out, stack, i, n, line = [], [], 0, len(text), 1
    last = ""                                    # the last significant token: an index `[` follows a name, `]` or `)`
    while i < n:
        ch = text[i]
        if ch == "\n":
            line += 1
            i += 1
            continue
        if ch in " \t\r":
            i += 1
            continue
        if text.startswith("//", i) or ch == "#" and not text.startswith("#[", i):
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        if text.startswith("/*", i):
            j = text.find("*/", i + 2)
            j = n if j < 0 else j + 2
            line += text.count("\n", i, j)
            i = j
            continue
        if ch in "'\"":
            j = i + 1
            while j < n and text[j] != ch:
                j += 2 if text[j] == "\\" else 1
            tok = text[i + 1:j]
            line += text.count("\n", i, j)
            i = j + 1
            rest = text[i:i + 40].lstrip()
            if tok == "id" and rest.startswith("=>") and stack and stack[-1][0] == "array":
                stack[-1][2] = True
            last = "string"
            continue
        if ch == "(":
            is_array = re.search(r"(?<![\w$>:])array\s*$", text[max(0, i - 40):i], re.I) is not None
            stack.append(["array" if is_array else "(", line, False])
            last = "("
        elif ch == "[":
            index = last in ("name", "]", ")", "string")
            stack.append(["array" if not index else "[", line, False])
            last = "["
        elif ch in ")]":
            if stack:
                kind, first, has_id = stack.pop()
                if groups:
                    out.append((first, line, kind))
                elif kind == "array":
                    out.append((first, line, has_id))
            last = ch
        elif re.match(r"[\w$]", ch):
            m = re.match(r"[\w$]+", text[i:])
            word = m.group(0)
            i += len(word)
            last = "name" if word.lower() not in ("return", "array", "yield", "echo", "print", "and", "or") else "keyword"
            continue
        else:
            last = ch
        i += 1
    return out


def woo_setting_lines(data, n):
    """(a, b): a WooCommerce setting cited by one of its lines (its id, its title, its description): the lines of the
    setting's own array (the innermost array literal around the line that has an `'id' =>` member: id, title and
    description together), where that array is inside a function; else None (a line of no setting's array)."""
    lines = text_lines(data)
    text = "\n".join(lines)
    arrays = [(a, b) for a, b, has_id in php_arrays(text) if has_id and a <= n <= b and a != b]
    if not arrays:
        return None
    a, b = min(arrays, key=lambda x: x[1] - x[0])
    for i in range(a, 0, -1):                  # the function it is in: the nearest function above whose body holds it
        m = re.search(r"\bfunction\s+(\w+)\s*\(", lines[i - 1])
        if m:
            span = function_span_at(lines, i)
            return (a, b) if span and span[0] <= a and b <= span[1] else None
    return None


def woo_opened_lines(data, n):
    """(n, b): a release line that opens a bracketed group it does not close (a keyed array `'site_visibility_badge' =>
    array(`, a webhook topic's `'product.created' => array(`, a call `add_submenu_page(`), cited with the lines of the
    widest such group, so that the statement read from it (its name, its description, the hooks it lists) is in the
    lines its key cites; None where the line opens none."""
    spans = [(a, b) for a, b, _ in php_arrays("\n".join(text_lines(data)), groups=True) if a == n and b > n]
    return (n, max(b for _, b in spans)) if spans else None


def function_span_at(lines, i):
    """The lines (from 1) of the function declared at line i, by its braces (function_span, from a line)."""
    depth, started = 0, False
    for j in range(i - 1, len(lines)):
        depth += lines[j].count("{") - lines[j].count("}")
        started = started or "{" in lines[j]
        if started and depth <= 0:
            return i, j + 1
    return None


def php_strings(text, key):
    """The string values of `'<key>' => '…'` or `'<key>' => __( '…', … )` (any translation call) in a PHP text, as written."""
    q = r"'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\""
    pat = re.compile(r"['\"]" + re.escape(key) + r"['\"]\s*=>\s*(?:\w+\(\s*)?(?:" + q + ")")
    return [m.group(1) if m.group(1) is not None else m.group(2) for m in pat.finditer(text)]


def docblock(lines, i):
    """The prose of the docblock right above line i (from 1; a function's declaration), its summary and description
    before the first @tag, one source line each, the `*` margins taken off; [] where there is none."""
    j = i - 2
    while j >= 0 and (not lines[j].strip() or lines[j].strip().startswith("#[")):     # blank lines and attributes
        j -= 1
    if j < 0 or not lines[j].strip().endswith("*/"):
        return []
    end = j
    while j >= 0 and not lines[j].strip().startswith("/**"):
        j -= 1
    if j < 0:
        return []
    out = []
    for l in lines[j:end + 1]:
        t = re.sub(r"^\s*(/\*\*|\*/|\*)?\s?", "", l).rstrip()
        t = re.sub(r"\s*\*/\s*$", "", t)
        if t.lstrip().startswith("@"):
            break
        if t.strip():
            out.append(t.strip())
    return out


def code_description(k, item):
    """A code item's own description at its key (`<Class::function> <name>`, lines of the release): the item's name
    itself where the cited lines hold it as a string literal (a label or a description, as the release writes it);
    else, where the name is a setting's id and the cited lines are in its array (woo_setting_lines), the setting's own
    words: its desc_tip, else its desc, else its title; else the docblock of the function whose body holds the lines.
    Lines of source text joined by newlines, each verbatim in the file; "" where none is found."""
    m = LINES.match(k["loc"])
    data = show(k["repo"], None, k["path"])
    if not m or data is None or k["inside"]:
        return ""
    a, b = int(m.group(1)), int(m.group(2) or m.group(1))
    lines = text_lines(data)
    cited = "\n".join(lines[a - 1:b])
    fn, _, name = item.partition(" ")
    name = name.strip()
    if name:
        span = woo_setting_lines(data, a)
        if span and span[0] <= a and b <= span[1]:
            arr = "\n".join(lines[span[0] - 1:span[1]])
            if name in php_strings(arr, "id"):
                for key_ in ("desc_tip", "desc", "title"):
                    got = [x for x in php_strings(arr, key_) if x.strip()]
                    if got:
                        return got[0].strip()
        # the name as a string literal the lines hold as a value (a label, a description): not a key, nor an id
        lit = re.compile(r"(['\"])" + re.escape(name) + r"\1(?!\s*=>)")
        idv = re.compile(r"['\"]id['\"]\s*=>\s*(['\"])" + re.escape(name) + r"\1")
        if lit.search(cited) and not idv.search(cited):
            return name
    fname = fn.split("::")[-1]
    for i in range(a, 0, -1):
        mm = re.search(r"\bfunction\s+(\w+)\s*\(", lines[i - 1])
        if mm:
            sp = function_span_at(lines, i)
            if mm.group(1) == fname and sp and sp[0] <= a and b <= sp[1]:
                return "\n".join(docblock(lines, i))
            return ""
    return ""


def check_list(item, value, k=None):
    """An entry of a list, or a statement, cited by its key: the whole item is found verbatim in the cited value
    (whitespace collapsed; a JSON value as written and as its strings, and as its compact text with the whitespace
    around its punctuation normalised on both sides; a map's member by its own name, the pointer's last segment). An extract list row's item is `<label> <name>`,
    the label its list's folder (the key path's parent folder's name): there, the whole name is found as a word.
    Nothing else passes: a paraphrase, or a word of the statement with others added, fails (inspection-DRB.md N-1)."""
    norm = lambda t: " ".join(str(t).split())
    texts = [norm(value)] if isinstance(value, str) else \
        [norm(json.dumps(value, ensure_ascii=False))] + [norm(x) for x in _strings(value)]
    whole = norm(item)
    if any(whole in t for t in texts):
        return True, "ok"
    if not isinstance(value, str):
        # a JSON value: its compact text (as its file writes it, and as a statement quotes it: SH-S-7142's
        # `"section":"Notifications","path":"webhooks/*"`) and the item compared with the whitespace around JSON's
        # punctuation removed, on both sides
        tight = lambda t: re.sub(r"\s*([:,{}\[\]])\s*", r"\1", norm(t))
        if tight(whole) in tight(json.dumps(value, ensure_ascii=False, separators=(",", ":"))):
            return True, "ok (JSON, whitespace normalised)"
    last = (k.get("inside") or k.get("loc") or "").rsplit("/", 1)[-1] if k else ""
    if last and not LINES.match(k["loc"]) and unptr(last) == whole and not last.isdigit():
        # a member of a map, named by its key (Zid's feature flags: /feature_flags/<name> holds only its value)
        return True, "ok (the member's own name)"
    label, _, name = whole.partition(" ")
    folder = os.path.basename(os.path.dirname(k["path"])) if k else ""
    if name and label == folder and k and k.get("inside") and isinstance(value, dict) and "item" in value:
        # an option of a list row, named by its scope: the row's slug and the option's item (`orders.read_write`, as
        # Salla's scopes are named in docs-operations), cited at the row with --in the option
        row, _ = located(dict(k, inside=None))
        if isinstance(row, dict) and name == f"{row.get('slug')}.{value.get('item')}":
            return True, "ok"
        return False, f"the row's slug and the option's item are {row.get('slug') if isinstance(row, dict) else '?'}." \
                      f"{value.get('item')}, not {name}"
    if name and label == folder:
        pat = re.compile(r"(?<![\w.-])" + re.escape(name) + r"(?![\w-])")
        if any(pat.search(t) for t in texts):
            return True, "ok"
        return False, f"the list's row does not name {name}"
    return False, f"the cited value does not hold the item verbatim ({whole[:60]!r})"


def _strings(v):
    if isinstance(v, dict):
        for x in v.values():
            yield from _strings(x)
    elif isinstance(v, list):
        for x in v:
            yield from _strings(x)
    elif isinstance(v, str):
        yield v


def cite_sh(k):
    """observed-sh's own check of the citation (its capture/check.py --cite)."""
    py = os.environ.get("OBSERVED_SH_PYTHON") or os.path.join(REPOS["observed-sh"], ".venv/bin/python")
    if not os.path.exists(py):
        return False, f"observed-sh's check needs its setup (README, Getting it): no {py}"
    argv = [py, os.path.join(REPOS["observed-sh"], "capture/check.py"), "--cite", k["commit"], k["path"], k["loc"]]
    if k["sha"]:
        argv.append(k["sha"])
    if k["inside"]:
        argv += ["--in", k["inside"]]
    p = subprocess.run(argv, capture_output=True, text=True, cwd=REPOS["observed-sh"])
    if p.returncode == 0:
        return True, "ok (observed-sh check.py --cite)"
    if p.returncode == 2:
        return True, "held, not measured (observed-sh check.py --cite exit 2)"
    lines = [l for l in p.stdout.splitlines() if l.startswith("FAIL") or "fail" in l.lower()]
    return False, "observed-sh check.py --cite: " + (lines[0] if lines else f"exit {p.returncode}")


def main(argv):
    if not argv:
        sys.exit(__doc__)
    cite = "--cite" in argv
    limit = int(argv[argv.index("--limit") + 1]) if "--limit" in argv else None
    with open(argv[0], encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
    bad = 0
    for n, r in enumerate(rows[:limit], start=2):
        ok, why = check_key(r, cite=cite)
        if not ok:
            bad += 1
            print(f"{argv[0]}:{n}\t{r.get('item')}\t{why}")
    print(f"{len(rows[:limit])} keys checked, {bad} failed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
