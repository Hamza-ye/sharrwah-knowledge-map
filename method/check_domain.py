"""Check the domain's records (studies/class-model/briefs/DR-domain-design.md, section 3; section 4, step 7; section 6).

Usage: python3 -I method/check_domain.py [--dir DOMAIN_DIR] [--cite] [--complete]
       python3 -I method/check_domain.py --part studies/class-model/domain/parts/<record> [--cite]
  --part      checks one part folder alone, its rows as the merge would compute them (no merged file needed), its ids
              against every other part folder (a collision fails here, not at the merge): an agent runs it on its own
              record, and domain_merge.py runs it on every part before it writes anything.
  Reads the part folders and the merged files of studies/class-model/domain/ (method/domain_merge.py writes them) and
  prints each problem; exits 1 if there is one.
  --cite      also checks each observed-sh evidence key with observed-sh's own capture/check.py --cite (slow; needs
              $OBSERVED_SH_PYTHON or observed-sh's .venv).
  --complete  architecture/depends.tsv's completeness is a problem, not a count of what is not yet covered.

It checks:
- ids and columns: every part file has the template's columns (no `status`); ids are unique across parts and of the
  form DR-<hub>-<n> and DR<F|S|E|X|T|R|A>-<hub>-<n>; every row's record exists; records' cap_ids name capabilities of
  studies/class-model/merged/capabilities.tsv (CM-<area>-<nnn>, the area a capital and two capitals or digits:
  CM-B2B-003); the closed lists (kind, actor, setting scope, how held,
  bases, closes_by, binding time; scope is `general` or `market:<name>`);
- the status: the merged files are what the parts merge to, each row's status as domain_merge.compute_status()
  computes it; `established` only where one group of the basis, of standard, link or declared meaning, names two or
  more holders counted within their role (the domain folder's roles.tsv, read by domain_merge.read_roles(): a holder
  outside its role's witnesses, and not meeting its exception, is not counted, nor one realized through an extension
  or outside the platform), none absent from its list, and meanings `same`; each row whose status the role rule changes is a NOTE (its
  id, the status without the roles and with them, the holder not counted), as the merge prints it; a
  basis of `role` groups alone never established; `meanings` required, and a basis given, wherever two or more platforms
  hold it, and refused where fewer than two do, but for `conflict` on one holder whose evidence cites two or more of its
  keys (a platform contradicting itself, DRC-14: the row is disputed within one reference); an open row has `closes_by` (an absent row, known, needs none); a
  record's hub is one of domain_merge.HUBS;
- the basis per holder group: `<basis>: <platform>, <platform>; <basis>: <platform>`, each basis from the closed list,
  each platform one that holds the item, named once, and wherever two or more hold it, every holder named;
- declared meaning: for each platform of a `declared meaning` group, its evidence item has a description of its own
  (its extract row's in the domain folder's extract/, else the value its key cites (its description, else its title;
  a key of a whole row whose item is one of its members, the member's extract row's: a Salla staff permission cited at
  its group's row takes its own label;
  one keyed by language, as Salla's help-centre articles give it, by its en, else ar, else first string), else, for
  WooCommerce's code
  (`<Class::function> <name>`), an extract row of the same item at lines of the same file that meet the key's, or
  domain_keys.code_description at its key: the setting's own words where the name is its id, the name where the lines
  hold it as a string value (a label, a description), else the function's docblock; else, where the key is a
  statement's cite_key of select/*-statements.tsv and the item a verbatim phrase of the value it cites, the item
  itself), and quote_check.py --batch finds it at the key's source (a docblock line by line); an item read as an
  instance (domain_keys.source_kind: an answer, a delivery, an observed-sh view row or answer copy read as one) has no
  description of its own, neither its extract row's (the value first seen) nor the value it cites: it is not read,
  and each holder of the group needs at least one item described in its platform's own words, so a holder held there
  only in instances or deliveries fails (DR-domain.md: "A holder seen only in an instance or a delivery has no
  description. It goes in a group of its own."); a description that only restates its item's name is none either
  (restates_name: after normalising, no word beyond the item's own words, its name with its namespace or prefix;
  normalising is case, separators and camelCase, and the function words of FUNCTION_WORDS; the platform's prose cited
  as the item itself, a statement's phrase or a code label holding a space, restates nothing), so a holder whose every
  described item restates its name fails, naming each item and its description (DR-domain.md: "A label that only
  repeats a name is not a description, so that holder goes in a `role` group.");
- quoted text: text in quotation marks in a platform cell or a rule, beyond the evidence items, is found verbatim by
  quote_check.py in a source the row cites (a cell's: its platform's);
- nothing from outside the reference platforms (OUTSIDE): no row's own text and no notes.md names Sharrwah as a subject,
  Yemen, the founder, a Decision <n>, the plan's gates (G0 to G4, GM) or the subjects' ids (S-01 to S-11); a key, a
  store's name or a capture's folder is no subject, and closes_by is no exception (DRC-15: it names no product's
  choice);
- evidence: every held cell has an evidence entry for its platform, naming an item the cell holds, and every key
  resolves by structure (domain_keys.check_key);
- absence: an absent cell's value is the item looked for, and its key cites a list of select/complete-lists.tsv (its
  repository, path and commit), which must not name that item (a schema by its types' and members' names, any other
  list by its text); each list matches only its own files (a glob never takes a file another list names exactly, and
  an OpenAPI set only its pages holding an OpenAPI document); a list's `bound` is honoured: `per file`, the one file
  the key cites is the list; `one store` or `one persona`, refused under --complete;
- qualities.tsv: kind from its closed list, the platform's own value holding its evidence item, keys by structure;
- prose: each record folder's notes.md may name the ids of every part's rows; a sentence saying open, unknown, unclear,
  undecided or not known names ids whose rows are open, and never an item without one (no open item only in prose);
- architecture/depends.tsv (domain_merge.DEPENDS), the decision links, outside the domain's folder (traceability runs
  from a product's decisions to the domain, never the reverse; a part folder's depends.tsv is ignored by the merge,
  with a warning, and never checked as the domain's): its columns are domain_merge.DEPENDS_COLUMNS; each decision key
  resolves (a founder row by `founder:<date> <question>`, unique; a register row by its
  id; the architecture plan's first decisions `arch:first-<n>` and section 7's rulings `arch:ruling:<heading>`), each
  domain id exists in the domain's rows or is `none`, rests_as is one of domain_merge.RESTS_AS, and completeness: every
  architecture decision has a row or a stated `none`. Checked on the whole domain, not on one part (--part). Which
  founder rows are "on a hub capability" and which register rows' cap_ids meet a record's the files do not say (the
  registers hold no cap_ids, the founder rows name none), so those keys are checked where written, not required.
"""
import collections, csv, glob, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import domain_merge as M
import domain_keys as K

ROOT = M.ROOT
csv.field_size_limit(10**9)
OPEN_WORDS = re.compile(r"\b(open|unknown|unclear|undecided|not known)\b", re.I)
ANY_ID = re.compile(r"\bDR[FSEXTRA]?-[A-Z]{3}-\d+\b")
ID_RANGE = re.compile(r"\b(DR[FSEXTRA]?-[A-Z]{3})-(\d+) to \1-(\d+)\b")     # "DRS-MKS-6 to DRS-MKS-10" names those between
CAP = re.compile(r"^CM-[A-Z][A-Z0-9]{2}-\d{3}$")  # the area may hold a digit: CM-B2B-003


def rows_of(path):
    if not os.path.isfile(path):
        return None
    head, rows = M.read_tsv(path)
    return [dict(zip(head, r)) for r in rows]


def evidence_entries(v):
    """[(platform, item, key)] of an evidence cell, or raises ValueError."""
    out = []
    for e in [x.strip() for x in (v or "").split(" ;; ") if x.strip()]:
        m = re.match(r"^(\S+) (.+?) <- (\S.*)$", e)
        if not m:
            raise ValueError(f"an evidence entry is `<platform> <item> <- <key>`: {e[:80]!r}")
        out.append(m.groups())
    return out


def established_ok(r, roles=None):
    """The condition for `established`, checked apart from compute_status(): one group of the basis, of standard, link
    or declared meaning, names two or more holders counted within their role (domain_merge.counted_holders); none is
    absent from its list; meanings same."""
    how, holders, absent = M.presence(r)
    groups = M.basis_groups(r.get("basis"))
    if how is None or groups is None or absent or r.get("meanings") != "same":
        return False
    holders = M.counted_holders(r, holders, roles)[0]
    for b, ps in groups:
        named = {p for p in ps if p in holders}
        if b in M.ALIGNING and len(named) >= 2:
            return True
    return False


def check_basis(where, r, holders):
    """The basis names its platforms per group: [problem]."""
    p = []
    groups = M.basis_groups(r.get("basis"))
    if groups is None:
        return [f"{where}: basis {r.get('basis')!r} does not name its platforms: write `<basis>: <platform>, <platform>` "
                f"per group, groups separated by `;` (e.g. `declared meaning: shopify, salla; role: zid`)"]
    seen = {}
    for b, ps in groups:
        if b not in M.BASES:
            p.append(f"{where}: basis {b!r} is not one of the closed list {M.BASES}")
        if not ps:
            p.append(f"{where}: the basis group {b!r} names no platform")
        for pl in ps:
            if pl not in M.PLATFORMS:
                p.append(f"{where}: the basis group {b!r} names {pl!r}, which is not one of {M.PLATFORMS}")
            elif pl in seen:
                p.append(f"{where}: the basis names {pl} in two groups ({seen[pl]!r} and {b!r})")
            elif pl not in holders:
                p.append(f"{where}: the basis group {b!r} names {pl}, which does not hold the item")
            seen.setdefault(pl, b)
    if len(holders) >= 2 and groups:
        missing = [pl for pl in holders if pl not in seen]
        if missing:
            p.append(f"{where}: the basis names no group for {', '.join(missing)}, which hold(s) the item: every holder is "
                     f"named in one group")
    return p


# --- decision keys ---------------------------------------------------------------------------------------------------

def decision_keys(root=ROOT):
    """{key: what it is} for every decision a depends.tsv row may name, and the keys completeness requires."""
    keys, required = {}, set()
    fd = rows_of(os.path.join(root, "founder-decisions.tsv")) or []
    seen = collections.Counter((r["date"], r["question"]) for r in fd)
    for r in fd:
        k = f"founder:{r['date']} {r['question']}"
        keys[k] = "founder row" + (" (not unique)" if seen[(r["date"], r["question"])] > 1 else "")
    for reg in sorted(__import__("glob").glob(os.path.join(root, "studies/subjects/*/register.tsv"))):
        for r in rows_of(reg) or []:
            keys[r["id"]] = f"register row ({os.path.relpath(reg, root)})"
    plan = os.path.join(root, "architecture/plan.md")
    if os.path.isfile(plan):
        text = open(plan, encoding="utf-8").read()
        first = re.search(r"\*\*The decisions that cut across every area come first,\*\*.*?\n((?:\d+\. .*\n)+)", text)
        for m in re.finditer(r"^(\d+)\. (.*)$", first.group(1) if first else "", re.M):
            keys[f"arch:first-{m.group(1)}"] = "architecture first decision: " + m.group(2)[:60]
            required.add(f"arch:first-{m.group(1)}")
        sec7 = re.search(r"^## 7\..*?(?=^## )", text, re.M | re.S)
        for m in re.finditer(r"^### (.+)$", sec7.group(0) if sec7 else "", re.M):
            keys[f"arch:ruling:{m.group(1).strip()}"] = "architecture ruling"
            required.add(f"arch:ruling:{m.group(1).strip()}")
    return keys, required


def check_depends(depends, ids, root=ROOT, complete=False):
    """(problems, not yet covered)."""
    problems = []
    keys, required = decision_keys(root)
    for n, r in enumerate(depends, start=2):
        where = f"{M.DEPENDS}:{n} {r['decision_key']}"
        what = keys.get(r["decision_key"])
        if what is None:
            problems.append(f"{where}: no founder row, register row or architecture decision has that key")
        elif "not unique" in what:
            problems.append(f"{where}: two founder rows share that date and question")
        if r["domain_id"] == "none":
            if r["rests_as"]:
                problems.append(f"{where}: a stated none has no rests_as")
        else:
            if r["domain_id"] not in ids:
                problems.append(f"{where}: no row has id {r['domain_id']}")
            if r["rests_as"] not in M.RESTS_AS:
                problems.append(f"{where}: rests_as {r['rests_as']!r} is not one of {M.RESTS_AS}")
    covered = {r["decision_key"] for r in depends}
    missing = sorted(required - covered)
    if complete:
        problems += [f"{M.DEPENDS}: {k} has no row and no stated none (completeness)" for k in missing]
    return problems, missing


def read_depends(path):
    """(rows, problems) of the decision links file: no file is no rows; its columns must be DEPENDS_COLUMNS."""
    if not os.path.isfile(path):
        return [], []
    head, rows = M.read_tsv(path)
    if head != M.DEPENDS_COLUMNS:
        return [], [f"{M.DEPENDS}: its columns are not {M.DEPENDS_COLUMNS}"]
    out, problems = [], []
    for n, vals in enumerate(rows, start=2):
        if len(vals) != len(head):
            problems.append(f"{M.DEPENDS}:{n}: {len(vals)} cells, not {len(head)}")
            continue
        out.append(dict(zip(head, vals)))
    return out, problems


# --- prose -----------------------------------------------------------------------------------------------------------

def check_notes(path, status):
    problems = []
    text = open(path, encoding="utf-8").read()
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    for n, para in enumerate(re.split(r"\n\s*\n|(?<=[.!?])\s+", text)):
        s = " ".join(para.split())
        if not s or s.startswith("#") and not OPEN_WORDS.search(s):
            continue
        found = ANY_ID.findall(s)
        named = list(found)
        for pre, lo, hi in ID_RANGE.findall(s):      # a range names each row between its ends that a row holds
            found += [f"{pre}-{n}" for n in range(int(lo) + 1, int(hi)) if f"{pre}-{n}" in status]
        for i in named:
            if i not in status:
                problems.append(f"{os.path.relpath(path, ROOT)}: names {i}, which no row holds: {s[:100]!r}")
        if OPEN_WORDS.search(s):
            if not found:
                problems.append(f"{os.path.relpath(path, ROOT)}: says something is open with no row's id (an open item only in prose): {s[:100]!r}")
            for i in found:
                if i in status and status[i] != "open":
                    problems.append(f"{os.path.relpath(path, ROOT)}: says {i} is open, unknown or unclear, but its row is {status[i]}: {s[:100]!r}")
    return problems


# --- declared meaning: each holder's own description, quote-checked -------------------------------------------------

def extract_index(domain):
    """{(item, key): description} of the extract files in the domain folder (method/domain_extract.py writes them)."""
    out = {}
    for fp in sorted(__import__("glob").glob(os.path.join(domain, "extract", "*.tsv")) +
                     __import__("glob").glob(os.path.join(domain, "extract", "skeleton", "*.tsv"))):
        for r in rows_of(fp) or []:
            out.setdefault((r["item"], r["key"]), K.unesc(r["description"]))
            if uncommitted(r["key"]) != r["key"]:      # the same value at another commit: by its sha256, not its commit
                out.setdefault((r["item"], uncommitted(r["key"])), K.unesc(r["description"]))
            k = K.parse_key(r["key"])
            if k and k["inside"]:                      # a member of a row, by the row (member_of)
                out.setdefault((r["item"], member_of(k)), K.unesc(r["description"]))
    return out


def member_of(k):
    """The index entry of a row a key cites without --in, under which its members' extract rows are found: a key of a
    whole row (Salla's staff-permission group, keyed so before each permission had its own row) whose item names one of
    its members takes that member's description (its label)."""
    return ("row", k["repo"], k["path"], k["loc"])


def uncommitted(key):
    """A key without its commit, where it carries a sha256 of the value (the value, not the commit, is what it names)."""
    k = K.parse_key(key or "")
    if not k or not k["sha"] or not k["commit"]:
        return key
    return re.sub(r"@[0-9a-f]{7,40}:", "@:", key, count=1)


def statement_keys(domain):
    """{(repo, path, locator, --in): {commit}} of every statement's cite_key in the domain folder's
    select/*-statements.tsv (method/domain_statements.py writes them; a cite_key may hold several keys, ` ;; `)."""
    out = {}
    for fp in sorted(__import__("glob").glob(os.path.join(domain, "select", "*-statements.tsv"))):
        for r in rows_of(fp) or []:
            for k in [x.strip() for x in (r.get("cite_key") or "").split(" ;; ") if x.strip()]:
                pk = K.parse_key(k)
                if pk:
                    out.setdefault((pk["repo"], pk["path"], pk["loc"], pk["inside"]), set()).add(pk["commit"])
    return out


def is_statement_key(key, statements):
    """Whether a key cites a statement: a cite_key of select/*-statements.tsv, at its commit or at another commit where
    the file is the same bytes."""
    k = K.parse_key(key)
    if not k or not statements:
        return False
    commits = statements.get((k["repo"], k["path"], k["loc"], k["inside"])) or set()
    return k["commit"] in commits or any(c and k["commit"] and same_blob(k["repo"], k["path"], k["commit"], c) for c in commits) \
        or (k["repo"] == "woocommerce-11.2.1" and bool(commits))


def text_of(x):
    """A cited value's text: a string as it is; an object keyed by language (Salla's help-centre articles give `title`
    as one), its `en`, else its `ar`, else its first string value; anything else, or an object with no string, ""."""
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        for lang in ("en", "ar"):
            if isinstance(x.get(lang), str) and x[lang].strip():
                return x[lang]
        return next((s for s in x.values() if isinstance(s, str) and s.strip()), "")
    return ""


def is_instance(item, key):
    """Whether an evidence item is read as an instance (domain_keys.source_kind): an answer or a delivery seen at a store,
    an observed-sh view row or answer copy read as one, a Zid or Salla dashboard answer (`<endpoint> $.path`)."""
    k = K.parse_key(key or "")
    return bool(k) and K.source_kind(k, item) == "instance"


def description(item, key, extracts, statements=None):
    """The item's own description: its extract row's, else the value the key cites (a member's or a property's), else,
    for an item cited by a statement's cite_key and found verbatim in the value it cites, the item itself: a verbatim
    phrase of the platform's own statement is its own description. An item read as an instance has none (DR-domain.md:
    "A holder seen only in an instance or a delivery has no description"): its extract row's description is the value
    first seen (domain_extract.py writes domain_keys.example()), and the value it cites is the store's, never the
    platform's words, so neither is read."""
    if is_instance(item, key):
        return ""
    if (item, key) in extracts:
        return extracts[(item, key)].strip()
    if (item, uncommitted(key)) in extracts:
        return extracts[(item, uncommitted(key))].strip()
    k = K.parse_key(key)
    if k and K.woo_code(k):
        # code (`<Class::function> <name>`): its extract row's at lines of the same file that meet the key's, else the
        # setting's words, the label, or the function's docblock at its key (domain_keys.code_description)
        lm = K.LINES.match(k["loc"])
        if lm:
            a, b = int(lm.group(1)), int(lm.group(2) or lm.group(1))
            for (it, ek), d in extracts.items():
                if it != item or not d.strip():
                    continue
                e = K.parse_key(ek)
                em = e and e["repo"] == k["repo"] and e["path"] == k["path"] and K.LINES.match(e["loc"])
                if em and int(em.group(1)) <= b and a <= int(em.group(2) or em.group(1)):
                    return d.strip()
        try:
            got = K.code_description(k, item)
        except Exception:  # noqa: BLE001 - the key's own check names why it does not resolve
            got = ""
        if got:
            return got
    try:
        v, _ = K.located(k)
        m = re.match(r"^(.*)/enum/(\d+)$", k["inside"] or "")
        if m and not isinstance(v, dict):          # an OpenAPI enum value: its meaning in the property's x-apidog-enum
            prop, _ = K.located(dict(k, inside=m.group(1)))
            return next((str(e.get("description") or "") for e in prop.get("x-apidog-enum") or []
                         if isinstance(e, dict) and str(e.get("value")) == str(v)), "").strip()
    except Exception:          # noqa: BLE001 - the key's own check names why it does not resolve
        return ""
    own = ((text_of(v.get("description")) or text_of(v.get("title"))) if isinstance(v, dict) else "").strip()
    if own:
        return own
    # a held page's own words: a Markdown page cited by lines whose text holds the item verbatim (the design, section 3,
    # declared meaning: "both platforms' own descriptions are quoted in the row"; inspection of step 6's first part)
    # A phrase of the page, cited as the item, is the platform's own prose, as a statement's phrase is (below)
    if (isinstance(v, str) and k["path"].endswith(".md") and K.LINES.match(k["loc"] or "") and item.strip()
            and item.strip() in v):
        return item.strip()
    if not k["inside"] and (item, member_of(k)) in extracts and K.check_key({"item": item, "key": key})[0]:
        return extracts[(item, member_of(k))].strip()    # a member's own row, where the key cites its whole row
    if is_statement_key(key, statements) and K.source_kind(k, item) == "list" and K.check_list(item, v, k)[0]:
        return item.strip()
    return ""


# --- a description that only restates the item's name is no description ---------------------------------------------
# DR-domain.md: "A label that only repeats a name is not a description, so that holder goes in a `role` group." Defined
# narrowly, by words, never by meaning: a description restates the name when, after normalising, it holds no word beyond
# the item's own words. Normalising: case; separators (`_`, `-`, `.`, `/`, `:`, `@`, spaces, any non-word character)
# and a camelCase or digit boundary split words; the item's namespace or prefix, as the evidence item writes it and its
# key resolves it (a GraphQL type, an OpenAPI operation and component, a list's label, a code item's class and
# function, a page's folder and trail), counts as the name's own words; and the function words below are dropped. A
# description that adds one other word passes, in any script: an Arabic description beside a Latin name adds words.

FUNCTION_WORDS = frozenset("a an the of for to in on at by with from and or its s".split())
WORD = re.compile(r"[^\W_]+")
CAMEL = re.compile(r"[A-Z]+(?=[A-Z][a-z])|[A-Z]?[a-z]+|[A-Z]+|\d+|[^\W\d_A-Za-z]+")


def words(text):
    """The words of a text, normalised: split at separators and at camelCase and digit boundaries, lower-cased, the
    function words dropped (FUNCTION_WORDS)."""
    out = []
    for w in WORD.findall(text or ""):
        parts = CAMEL.findall(w) if w.isascii() else [w]
        out += [x.casefold() for x in parts if x.casefold() not in FUNCTION_WORDS]
    return out


def own_words_cited(item, key, desc):
    """Whether the description is the platform's prose cited as the item itself, so it restates no name: a statement's
    phrase (description() gives the item itself) or a code item whose name is a label quoted in the code (`<function>
    <label>`, domain_keys.code_description gives the label). Prose holds a space; a cited identifier holds none
    (`untrashed_post`, `store/order/created`, `disabled`): it is a name, and is tested as one."""
    d = desc.strip()
    if not re.search(r"\s", d):
        return False
    if d == item.strip():
        return True
    k = K.parse_key(key or "")
    return bool(k) and K.woo_code(k) and item.strip().endswith(" " + d)


def restates_name(item, key, desc):
    """Whether a description only restates the item's name: no word of it, normalised (words()), is beyond the item's
    own words (its name with its namespace or prefix). The item's own words cited as its name restate nothing
    (own_words_cited)."""
    if not desc.strip() or own_words_cited(item, key, desc):
        return False
    name = set(words(item))
    return bool(name) and not (set(words(desc)) - name)


def quote_sources(quotes):
    """The quote_check.py --batch result of each quote at its sources: [problem]. A quote is a tuple
    (where, what, [key], text, why): it passes where any of its keys' sources holds the text verbatim."""
    import subprocess, tempfile
    lines, back = [], []
    for where, what, keys, text, why in quotes:
        ns = []
        for key in keys:
            k = K.parse_key(key)
            if not k:
                continue
            src = f"{k['repo']}:{k['path']}" if k["repo"] == "woocommerce-11.2.1" else f"{k['repo']}@{k['commit']}:{k['path']}"
            lines.append(f"{src}\t\t{' '.join(text.split())}")
            ns.append(len(lines))
        back.append((where, what, why, ns))
    if not lines:
        return [f"{where}: {what}: {why} (it cites no source)" for where, what, why, ns in back if not ns]
    with tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False, encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    try:
        out = subprocess.run([sys.executable, "-I", os.path.join(HERE, "quote_check.py"), "--batch", f.name],
                             capture_output=True, text=True).stdout
    finally:
        os.unlink(f.name)
    res = {int(l.split("\t", 1)[0]): l.split("\t", 1)[1] for l in out.splitlines() if "\t" in l and l.split("\t", 1)[0].isdigit()}
    problems = []
    for where, what, why, ns in back:
        got = [res.get(n, "no result") for n in ns]
        if not any(g.startswith("found") for g in got):
            problems.append(f"{where}: {what}: {why} (quote_check.py: {got[0] if got else 'no source cited'})")
    return problems


# --- quoted text beyond the item: found verbatim in a cited source ---------------------------------------------------

QUOTED = re.compile(r'"([^"]+)"|\u201c([^\u201d]+)\u201d|\u00ab([^\u00bb]+)\u00bb')


def quoted_spans(text, items=()):
    """The texts a value quotes (in "…", \u201c…\u201d or \u00ab…\u00bb), once its evidence items are taken out of it."""
    for it in sorted({i for i in items if i}, key=len, reverse=True):
        text = text.replace(it, " ")
    return [next(g for g in m.groups() if g is not None).strip() for m in QUOTED.finditer(text)
            if next(g for g in m.groups() if g is not None).strip()]


def quoted_text(where, f, r, cells, ents, quotes):
    """A platform cell's or a rule's quoted text, beyond its evidence items, goes to the quote check against the sources
    the row cites: a cell's, its platform's; a rule's, any of the row's."""
    for pl, c in cells.items():
        if not c or c[1] not in M.PRESENT:
            continue
        mine = [(i, k) for p_, i, k in ents if p_ == pl]
        for q in quoted_spans(c[0], [i for i, _ in mine]):
            quotes.append((where, f"{pl}'s cell quotes {q[:60]!r}", [k for _, k in mine],
                           q, "the quoted text is not found verbatim in a source the platform's evidence cites"))
    if f == "rules":
        for q in quoted_spans(r.get("rule", ""), [i for _, i, _ in ents]):
            quotes.append((where, f"the rule quotes {q[:60]!r}", [k for _, _, k in ents], q,
                           "the quoted text is not found verbatim in a source the row cites"))


# --- nothing from outside the reference platforms steers the rows ----------------------------------------------------

# The words that name Sharrwah's choices or anything decided for it (the coordinator's list). "Sharrwah" counts as a
# subject, not inside a key, a store's name or a capture's folder (`sharrwah-knowledge-map@…`, `fake-demo-sharrwah`,
# `sharrwah@…`, `sharrwah.myshopify.com`): no letter, digit, `@`, `/`, `-` or `_` beside it, nor a `.` and a letter
# after it.
OUTSIDE = [
    ("Sharrwah as a subject", re.compile(r"(?<![\w@./-])sharrwah(?![\w@/-]|\.\w)", re.I)),
    ("Yemen", re.compile(r"\byemen(?:i|is)?\b|\u0627\u0644\u064a\u0645\u0646|\u064a\u0645\u0646\u064a", re.I)),
    ("the founder", re.compile(r"\bfounder(?:s|'s|s')?\b", re.I)),
    ("a decision of Sharrwah's (Decision <n>)", re.compile(r"\bdecision\s+\d+\b", re.I)),
    ("the plan's gates (G0 to G4, GM)", re.compile(r"(?<![\w-])(?:G[0-4]|GM)(?![\w-])")),
    ("a subject's id (S-01 to S-11)", re.compile(r"(?<![\w-])S-?(?:0[1-9]|1[01])(?![\w]|-[A-Z]{2}-)")),
]
OWN_TEXT_SKIP = {"id", "record", "evidence", "part", "status", "hub", "cap_ids", "cap_id", "platform", "decision_key",
                 "domain_id", "rests_as"}


def outside_words(text):
    """[(what, the words found)] of OUTSIDE in a text."""
    out = []
    for what, pat in OUTSIDE:
        m = pat.search(text or "")
        if m:
            out.append((what, m.group(0)))
    return out


def check_outside(where, r, f):
    """No row's own text names Sharrwah's choices or anything decided for it (OUTSIDE). A platform cell is read without
    its evidence items (the platform's own words). closes_by is checked like any other column (DRC-15)."""
    p = []
    try:
        items = [i for _, i, _ in evidence_entries(r.get("evidence"))]
    except ValueError:
        items = []
    for col, v in r.items():
        if col in OWN_TEXT_SKIP or not v:
            continue
        text = v
        if col in M.PLATFORMS or col == "value":
            for it in sorted(set(items), key=len, reverse=True):
                text = text.replace(it, " ")
        for what, w in outside_words(text):
            p.append(f"{where}: {col} names {what} ({w!r}): nothing from outside the reference platforms steers a row")
    return p


def check_notes_outside(path):
    text = open(path, encoding="utf-8").read()
    return [f"{os.path.relpath(path, ROOT)}: names {what} ({w!r}): nothing from outside the reference platforms steers a "
            f"record's notes" for what, w in outside_words(text)]


# --- absence from a complete list (inspection-DRB.md DRB-14) ----------------------------------------------------------

COMPLETE = os.path.join(M.DOMAIN, "select", "complete-lists.tsv")


def complete_lists(path=None):
    fp = path or COMPLETE
    if not os.path.isfile(fp):
        return []
    with open(fp, encoding="utf-8", newline="") as f:
        return list(csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t", quoting=csv.QUOTE_NONE))


def gql_names(texts):
    """The names a GraphQL schema view's rows give: each type, each `Type.member`, and each enum value alone."""
    names = set()
    for t in texts:
        for line in t.split("\n"):
            if not line.strip():
                continue
            r = json.loads(line)
            names.add(r.get("name"))
            for m in ("fields", "inputFields", "enumValues"):
                for x in r.get(m) or []:
                    names.add(f"{r.get('name')}.{x['name']}")
                    if m == "enumValues":
                        names.add(x["name"])
    return names


GLOB = "*?["
PATHS_SEP = " ; "   # a complete list's `path` may name several paths (globs or files), joined by " ; "


def list_paths(path):
    """The paths a complete list's `path` names: one, or several joined by " ; "."""
    return [x.strip() for x in path.split(PATHS_SEP) if x.strip()]
# Lists whose glob covers pages of which only those holding an OpenAPI document (a ```yaml block that starts
# `openapi:`, as method/domain_extract.py's zid_pages() reads them) are the list's own files.
OPENAPI_LISTS = {("zid", "OpenAPI set")}


def holds_openapi(data):
    ls = (data or b"").decode("utf-8", "replace").split("\n")
    return any(l == "```yaml" and i + 1 < len(ls) and ls[i + 1].startswith("openapi:") for i, l in enumerate(ls))


def own_file(L, repo, commit, path, exact):
    """Whether a file the list's path matches is the list's own: not named exactly by another list of the platform, and,
    for an OpenAPI set, a page holding an OpenAPI document."""
    if any(ch in L["path"] for ch in GLOB) and (L["platform"], L["repository"], path) in exact \
            and path not in list_paths(L["path"]):
        return False
    if (L["platform"], L["list"]) in OPENAPI_LISTS and not holds_openapi(K.show(repo, commit, path)):
        return False
    return True


def list_texts(repo, commit, glob_path, locator, keep=None):
    """The texts of a complete list: each file its path (a glob) names, at its commit, those `keep` refuses apart (a list
    matches only its own files: own_file()); with a locator, only the view row at that `at` (observed-sh) or the value
    at that pointer."""
    import fnmatch, subprocess
    if PATHS_SEP in glob_path:          # a list over several paths: the union of each path's files (DRE sweep)
        return [t for g in list_paths(glob_path) for t in list_texts(repo, commit, g, locator, keep)]
    if repo == "woocommerce-11.2.1":
        import glob
        files = [os.path.relpath(f, K.REPOS[repo]) for f in glob.glob(os.path.join(K.REPOS[repo], glob_path))]
    elif any(ch in glob_path for ch in GLOB):
        listed = subprocess.run(["git", "-C", K.REPOS[repo], "ls-tree", "-r", "--name-only", commit],
                                capture_output=True, text=True).stdout.split("\n")
        files = [f for f in listed if fnmatch.fnmatch(f, glob_path)]
    else:
        files = [glob_path]
    files = [f for f in files if keep is None or keep(f)]
    out = []
    for f in files:
        if locator:
            k = {"repo": repo, "commit": commit, "path": f, "loc": locator, "inside": None}
            try:
                v, _ = K.located(k)
            except Exception:       # noqa: BLE001 - a locator that names nothing gives no text, and the check fails
                continue
            out.append(json.dumps(v, ensure_ascii=False))
        else:
            data = K.show(repo, commit, f)
            if data is not None:
                out.append(data.decode("utf-8", "replace"))
    return out


def same_blob(repo, path, a, b):
    """Whether a file is the same bytes at two commits (a list cited at another commit than the one it is named at)."""
    import subprocess
    ids = [subprocess.run(["git", "-C", K.REPOS[repo], "rev-parse", "-q", "--verify", f"{c}:{path}"], capture_output=True,
                          text=True).stdout.strip() for c in (a, b)]
    return bool(ids[0]) and ids[0] == ids[1]


STORE_BOUNDS = ("one store", "one persona")


def check_absent(platform, looked_for, key, lists=None, complete=None):
    """An absent cell: its key cites a list of complete-lists.tsv for its platform (repository, path, commit), and that
    list does not name the item the cell looked for (its value), as a whole word. The list's `bound` (DRC-18): `per
    file`, the list is the one file the key cites, never the glob's other files; `one store` or `one persona`, with
    --complete (`complete`, else the check's mode), the absence is refused: it is that store's or account's only."""
    complete = complete_mode if complete is None else complete
    import fnmatch
    k = K.parse_key(key)
    if not k:
        return ["an absent cell's key is in no citation form"]
    if not looked_for or looked_for.strip() in ("-", ""):
        return ["an absent cell names the item looked for as its value"]
    every = [L for L in (lists if lists is not None else complete_lists())]
    # a list matches only its own files: a glob never takes a file another list of the platform names exactly
    exact = {(L["platform"], L["repository"], g) for L in every for g in list_paths(L["path"])
             if not any(ch in g for ch in GLOB)}
    cands = sorted(every, key=lambda L: (L.get("locator", "") != k["loc"],          # a list narrowed to the cited row,
                                         any(ch in L["path"] for ch in GLOB)))     # then one naming the file exactly
    for L in cands:
        if L.get("locator") and L["locator"] != k["loc"]:
            continue
        if L["platform"] != platform or L["repository"] != k["repo"] or \
                not any(fnmatch.fnmatch(k["path"], g) for g in list_paths(L["path"])):
            continue
        if not own_file(L, k["repo"], k["commit"], k["path"], exact):
            continue                      # the file is another list's, or no page of an OpenAPI set
        if L["commit"] and not (k["commit"] or "").startswith(L["commit"]) and not L["commit"].startswith(k["commit"] or "-") \
                and not same_blob(k["repo"], k["path"], k["commit"], L["commit"]):
            continue                      # another commit, where the cited file differs from the list's
        bound = (L.get("bound") or "platform").strip()
        if bound in STORE_BOUNDS and complete:
            return [f"the complete list {L['list']} is bounded to {bound} ({L.get('what it lists', '')[:80]}): with "
                    f"--complete, an absent cell resting on it is refused"]
        texts = list_texts(k["repo"], k["commit"], k["path"] if bound == "per file" else L["path"], L.get("locator", ""),
                           lambda f, L=L: own_file(L, k["repo"], k["commit"], f, exact))
        if not texts:
            return [f"the complete list {L['list']} holds nothing at {k['commit']}"]
        if "graphql-schema/" in L["path"]:      # a schema: by its types' and members' names, not by its text
            if looked_for.strip() in gql_names(texts):
                return [f"the complete list {L['list']} names {looked_for!r}: it is not absent"]
            return []
        pat = re.compile(r"(?<![\w./-])" + re.escape(looked_for.strip()) + r"(?![\w/-])")
        if any(pat.search(t) for t in texts):
            return [f"the complete list {L['list']} names {looked_for!r}: it is not absent"]
        return []
    return [f"its key ({k['path']}) cites no list of select/complete-lists.tsv for {platform}"]


# --- qualities (inspection-DRB.md DRB-6) -------------------------------------------------------------------------------

def check_quality(r, records, caps, cite):
    where = f"qualities.tsv {r.get('id')} ({r.get('part', '')})"
    p = []
    if r["kind"] not in M.CLOSED[("qualities", "kind")]:
        p.append(f"{where}: kind {r['kind']!r} is not one of {M.CLOSED[('qualities', 'kind')]}")
    if r["platform"] not in M.PLATFORMS:
        p.append(f"{where}: platform {r['platform']!r} is not one of {M.PLATFORMS}")
    if r["record"] not in records:
        p.append(f"{where}: no record {r['record']}")
    if not CAP.match(r["cap_id"]) or (caps is not None and r["cap_id"] not in caps):
        p.append(f"{where}: cap_id {r['cap_id']} is not a capability of merged/capabilities.tsv")
    if not r["quality"].strip() or not r["value"].strip():
        p.append(f"{where}: a quality names itself and its value")
    try:
        ents = evidence_entries(r["evidence"])
    except ValueError as e:
        return p + [f"{where}: {e}"]
    if not ents:
        p.append(f"{where}: a quality cites its evidence")
    for pl, item, key in ents:
        if pl != r["platform"]:
            p.append(f"{where}: its evidence is {pl}'s, not {r['platform']}'s")
        if item not in r["value"]:
            p.append(f"{where}: evidence item {item!r} is not in its value")
        ok, why = K.check_key({"item": item, "key": key}, cite=cite)
        if not ok:
            p.append(f"{where}: {item}: its key does not resolve by structure: {why}")
    return p


# --- rows ------------------------------------------------------------------------------------------------------------

def check_row(f, r, records, caps, cite, extracts=None, quotes=None, statements=None, roles=None):
    extracts = extracts if extracts is not None else {}
    quotes = quotes if quotes is not None else []
    p = []
    rid = r.get("id")
    where = f"{f}.tsv {rid} ({r.get('part', '')})"
    for col, allowed in M.CLOSED.items():
        if col[0] == f and r.get(col[1]) not in allowed:
            p.append(f"{where}: {col[1]} {r.get(col[1])!r} is not one of {allowed}")
    if f == "records":
        if not M.RECORD_ID.match(rid or "") or M.RECORD_ID.match(rid).group(1) != r["hub"]:
            p.append(f"{where}: its id is not DR-{r['hub']}-<n>")
        if r["hub"] not in M.HUBS:
            p.append(f"{where}: hub {r['hub']!r} is not one of {', '.join(M.HUBS)}")
        for c in [x for x in re.split(r"[;,\s]+", r["cap_ids"]) if x]:
            if not CAP.match(c) or (caps is not None and c not in caps):
                p.append(f"{where}: cap_id {c} is not a capability of merged/capabilities.tsv")
    elif r["record"] not in records:
        p.append(f"{where}: no record {r['record']}")
    cells = {}
    for pl in M.PLATFORMS:
        c = M.cell(r.get(pl, ""))
        if c is None:
            p.append(f"{where}: {pl}'s cell is not `<value> | <how held>`, optionally ` | <how realized>`, with a how "
                     f"held of {M.HOW_HELD} and a how realized of {M.REALIZED}")
        elif M.realized(r.get(pl, "")) and c[1] not in M.PRESENT:
            p.append(f"{where}: {pl}'s cell gives how it is realized ({M.realized(r.get(pl, ''))}) but is {c[1]}: only a "
                     f"held cell is realized")
        cells[pl] = c
    if not (r["scope"] == "general" or re.match(r"^market:\S+$", r["scope"])):
        p.append(f"{where}: scope {r['scope']!r} is neither general nor market:<name>")
    if r["binding_time"] and r["binding_time"] not in M.BINDING_TIMES:
        p.append(f"{where}: binding_time {r['binding_time']!r} is not one of {M.BINDING_TIMES}")
    if bool(r["vp_id"]) != bool(r["binding_time"]):
        p.append(f"{where}: vp_id and binding_time go together")
    if r["closes_by"] and r["closes_by"] not in M.CLOSES_BY:
        p.append(f"{where}: closes_by {r['closes_by']!r} is not one of {M.CLOSES_BY}")
    want = M.compute_status(r, roles)
    if r.get("status") != want:
        p.append(f"{where}: status {r.get('status')!r} is not the one computed from its cells, basis and meanings ({want})")
    _, holders, _ = M.presence(r)
    p += check_basis(where, r, holders)
    if r.get("meanings") and r["meanings"] not in M.MEANINGS:
        p.append(f"{where}: meanings {r['meanings']!r} is not one of {M.MEANINGS}")
    if len(holders) < 2 and r.get("meanings"):
        # a platform contradicting itself (inspection-DRC.md DRC-14): `conflict` on one holder whose cell cites two or
        # more keys of its own, so the row is disputed "within one" reference; `same` and `differ` stay refused
        own_keys = {k for pl, _, k in M.evidence_entries(r.get("evidence")) if holders and pl == holders[0]}
        if not (r["meanings"] == "conflict" and len(holders) == 1 and len(own_keys) >= 2):
            p.append(f"{where}: meanings {r['meanings']!r} where fewer than two platforms hold it" +
                     (" (conflict on one holder needs two or more of its keys in the evidence)"
                      if r["meanings"] == "conflict" and len(holders) == 1 else ""))
    if len(holders) >= 2 and not r.get("meanings"):
        p.append(f"{where}: two or more platforms hold it ({', '.join(holders)}): meanings (same, differ, conflict) is required")
    if len(holders) >= 2 and not M.bases(r["basis"]):
        p.append(f"{where}: two or more platforms hold it, and it gives no basis")
    if r.get("status") == "established" and not established_ok(r, roles):
        p.append(f"{where}: established, but no group of standard, link or declared meaning names two or more holders "
                 f"counted within their role (roles.tsv)")
    if M.bases(r["basis"]) and set(M.bases(r["basis"])) == {"role"} and r.get("status") == "established":
        p.append(f"{where}: a row whose only basis is role is never established")
    if (r.get("status") == "open" or want == "open") and not r["closes_by"]:
        ch = M.role_change(r, roles) if roles else None
        p.append(f"{where}: an open row names what would close it (closes_by)" +
                 (f"; it is open by the role rule ({ch[0]} without it; not counted: {', '.join(ch[2])}, roles.tsv)"
                  if ch and ch[1] == "open" else ""))
    try:
        ents = evidence_entries(r["evidence"])
    except ValueError as e:
        return p + [f"{where}: {e}"]
    for pl, c in cells.items():
        if c and c[1] != "not held" and not any(e[0] == pl for e in ents):
            p.append(f"{where}: {pl}'s cell is {c[1]} with no evidence entry for {pl}")
    declared = {pl for b, ps in (M.basis_groups(r["basis"]) or []) if b == "declared meaning" for pl in ps}
    described, instances, undescribed = set(), collections.defaultdict(list), set()
    restated = collections.defaultdict(list)
    p += check_outside(where, r, f)
    quoted_text(where, f, r, cells, ents, quotes)
    for pl, item, key in ents:
        if pl not in M.PLATFORMS:
            p.append(f"{where}: evidence names platform {pl!r}")
            continue
        if cells.get(pl) and cells[pl][1] != M.ABSENT and item not in cells[pl][0]:
            p.append(f"{where}: evidence item {item!r} is not in {pl}'s cell ({cells[pl][0]!r})")
        # an absent cell cites the complete list that lacks the item: its item is the list's, not the cell's value
        if cells.get(pl) and cells[pl][1] == M.ABSENT:
            p += [f"{where}: {pl}: {x}" for x in check_absent(pl, cells[pl][0], key, complete_lists_override)]
        ok, why = K.check_key({"item": item, "key": key}, cite=cite)
        if not ok:
            p.append(f"{where}: {pl} {item}: its key does not resolve by structure: {why}")
            undescribed.add(pl)          # its own failure: not counted as held only in an instance
        elif pl in declared and cells.get(pl) and cells[pl][1] in M.PRESENT:
            if is_instance(item, key):  # no description of its own: it neither fails nor counts (below)
                instances[pl].append(item)
                continue
            desc = description(item, key, extracts, statements)
            if not desc:
                undescribed.add(pl)
                p.append(f"{where}: basis declared meaning, but {pl} {item} has no description of its own (extract, "
                         f"source, or a statement's cite_key whose value holds it verbatim)")
            elif restates_name(item, key, desc):    # a label that only repeats its name: it neither fails nor counts
                restated[pl].append(f"{item} {desc!r}")
            else:       # a description over several source lines (a docblock) is found line by line
                described.add(pl)
                for part in [x for x in desc.split("\n") if x.strip()] or [desc]:
                    quotes.append((where, f"{pl} {item}", [key], part, "its description is not found at its source"))
    # a holder of a declared meaning group needs one item described in its platform's own words; one seen only in an
    # instance or a delivery has no description, and goes in a group of its own (DR-domain.md, "The bases")
    # one whose every described item only restates its name has none either (DR-domain.md: "A label that only repeats a
    # name is not a description, so that holder goes in a `role` group"; restates_name)
    for pl in sorted(set(restated) - described - undescribed):
        p.append(f"{where}: basis declared meaning, but {pl}'s description only restates its item's name, adding no "
                 f"word beyond the name and its namespace ({'; '.join(restated[pl])})"
                 + (f", and it is otherwise held there only in an instance or a delivery ({'; '.join(instances[pl])})"
                    if instances.get(pl) else "")
                 + ": it has no description of its own, and goes in a group of its own (role)")
    for pl in sorted(set(instances) - set(restated) - described - undescribed):
        p.append(f"{where}: basis declared meaning, but {pl} is held there only in an instance or a delivery "
                 f"({'; '.join(instances[pl])}), which has no description of its own: it goes in a group of its own "
                 f"(standard, link or role)")
    return p


# The migration's run logs (briefs/DR-run-shopify-not-held.md): one line per row read, checked against its cell.
RUN_LOGS = "review/shopify-not-held-run*.tsv"           # one per part, in the domain folder
RUN_LOG_COLUMNS = ["id", "outcome", "kind", "tree", "schema", "lookup", "found_by", "shopify_words", "note"]
RUN_OUTCOMES = ["held as itself", "held another way", "held, no kind fits", "absent", "not held", "held in another row"]
ANOTHER_ROW_KINDS = ["the same item", "a broader item", ""]     # "" only in parts logged before part 7
ANOTHER_ROW_KIND_FROM = 7
ROW_ID = re.compile(r"\bDR[A-Z]-[A-Z]{3}-\d+\b")     # a domain row's id, as a note names it
ROUTE_RESULTS = ["found", "missed", "not read"]
FOUND_BY = ["tree", "schema", "lookup", "other", "none"]
# step 7's logs (briefs/DR-run-others-not-held.md): the other platforms' samples, one log per part, a platform a line;
# a row may sit in two platforms' samples, so a line is the row and its platform
OTHERS_RUN_LOGS = "review/others-not-held-run*.tsv"
OTHERS_RUN_LOG_COLUMNS = ["id", "platform", "outcome", "kind", "guide", "reference", "search", "found_by", "words", "note"]
OTHERS_PLATFORMS = ["salla", "zid", "woocommerce", "bigcommerce"]


def check_run_log(path, every, reads, platform="shopify", only_ids=None, seen_ids=None):
    """Problems of a run log: its columns and closed values, and each line against its row's cell: the outcome as the
    cell holds it, the kind as its third part, a `not held` row's line in not-held-reads.tsv (`reads`, its ids), and
    for `held in another row`, a cell left `not held` whose note names the row that holds Shopify's item."""
    lines = rows_of(path)
    if lines is None:
        return []
    step7 = os.path.basename(path).startswith("others-")       # step 7's log: a platform a line, the other platforms' route
    want_cols = OTHERS_RUN_LOG_COLUMNS if step7 else RUN_LOG_COLUMNS
    if lines and list(lines[0]) != want_cols:
        return [f"{os.path.basename(path)}: its columns are not {want_cols}"]
    route = ("guide", "reference", "search") if step7 else ("tree", "schema", "lookup")
    found_by = list(route) + ["other", "none"]
    rows = {r["id"]: r for f in M.ITEM_FILES for r in every[f]}
    part_no = re.search(r"run(\d+)\.tsv$", os.path.basename(path))
    later = not step7 and bool(part_no) and int(part_no.group(1)) >= 2   # Shopify's parts 2 on: the schema not a step
    p, seen = [], set()
    shop = platform
    for x in lines:
        if only_ids is not None and x["id"] not in only_ids:
            continue
        platform = x["platform"] if step7 else shop
        where = f"{os.path.basename(path)} {x['id']}" + (f" {platform}" if step7 else "")
        if step7 and platform not in OTHERS_PLATFORMS:
            p.append(f"{where}: platform {platform!r} is not one of {OTHERS_PLATFORMS}"); continue
        line_key = (x["id"], platform) if step7 else x["id"]
        if line_key in seen or (seen_ids is not None and line_key in seen_ids):
            p.append(f"{where}: written twice, in this log or another part's")
        seen.add(line_key)
        if seen_ids is not None:
            seen_ids.add(line_key)
        r = rows.get(x["id"])
        if r is None:
            p.append(f"{where}: no such row"); continue
        for col, allowed in [("outcome", RUN_OUTCOMES)] + [(s, ROUTE_RESULTS) for s in route] + [("found_by", found_by)]:
            if x[col] not in allowed:
                p.append(f"{where}: {col} {x[col]!r} is not one of {allowed}")
        v = r.get(platform, "")
        c, real = M.cell(v), M.realized(v)
        how = c[1] if c else None
        want = {"held as itself": how in M.PRESENT and real is None,
                "held another way": how in M.PRESENT and real is not None and real == x["kind"],
                "held, no kind fits": how in M.PRESENT and real is None,
                "absent": how == M.ABSENT,
                "not held": how == "not held" and (x["id"], platform) in reads,
                "held in another row": how == "not held"}.get(x["outcome"])
        if want is False:
            p.append(f"{where}: outcome {x['outcome']!r} (kind {x['kind']!r}) is not what its {platform} cell holds: {v!r}"
                     + (" (or its not-held-reads.tsv line is missing)" if x["outcome"] == "not held" else ""))
        if x["outcome"] == "held in another row":
            # from part 7, whether Shopify's item is the row's own (the same item) or covers it with others (a broader item)
            if x["kind"] not in ANOTHER_ROW_KINDS[:(2 if step7 or (part_no and int(part_no.group(1)) >= ANOTHER_ROW_KIND_FROM)
                                                    else 3)]:
                p.append(f"{where}: held in another row, kind {x['kind']!r} is not one of {ANOTHER_ROW_KINDS[:2]}")
        elif (x["outcome"] == "held another way") != bool(x["kind"]):
            p.append(f"{where}: a kind is given exactly for `held another way`")
        steps = [s for s in route if x[s] == "found"]
        first = steps[0] if steps else None
        if x["outcome"] == "not held" and (steps or x["found_by"] != "none"):
            p.append(f"{where}: logged not held, but a step found it or found_by is {x['found_by']!r}")
        elif x["outcome"] == "held in another row":
            # the item Shopify holds is written in another row (DR-domain.md, "One item, one part"): the note names it
            if not (x["found_by"] == first or (not first and x["found_by"] in ("other", "none"))):
                p.append(f"{where}: found_by {x['found_by']!r} is not the first step that found it ({first or 'none'})")
            others = [i for i in ROW_ID.findall(x["note"]) if i != x["id"] and i in rows]
            if not any((M.cell(rows[i].get(platform, "")) or (None, None))[1] in M.PRESENT for i in others):
                p.append(f"{where}: held in another row, but its note names no other row whose {platform} cell holds an item")
        elif x["outcome"].startswith("held") and not (x["found_by"] == first or (x["found_by"] == "other" and not first)):
            p.append(f"{where}: found_by {x['found_by']!r} is not the first step that found it ({first or 'none'})")
        if x["outcome"] == "absent" and (steps or x["found_by"] != "none"):
            p.append(f"{where}: logged absent, but a step found it or found_by is {x['found_by']!r}")
        if later:
            if x["schema"] != "not read":
                p.append(f"{where}: the schema is not a step from part 2 on: it is `not read`, not {x['schema']!r}")
        if later or step7:     # stop at the first find: a step after it is not read
            order = ["tree", "lookup"] if later else list(route)
            if x["found_by"] in order and any(x[s] != "not read" for s in order[order.index(x["found_by"]) + 1:]):
                p.append(f"{where}: a step after the one that found it ({x['found_by']}) is read, not `not read`")
        if x["outcome"] == "held, no kind fits":
            groups = M.basis_groups(r.get("basis")) or []
            if not any(b == "role" and ps == [platform] for b, ps in groups):
                p.append(f"{where}: held, no kind fits, but {platform} is not in a `role` group of its own")
    return p


def check(domain=M.DOMAIN, root=ROOT, cite=False, complete=False, only=None, merged_files=True, lists=None,
          depends=None):
    """(problems, notes) of the domain folder; with `only`, of those parts alone (their ids still checked against every
    other part folder, so a collision fails before the merge), and with merged_files False, of their rows as the merge
    would compute them, before any merged file is written. The decision links are read from `depends` (default: root's
    architecture/depends.tsv) on the whole domain's check; a part folder's depends.tsv is a note, never checked."""
    warnings, changes = [], []
    every, all_problems = M.merge(domain, warnings=warnings, role_changes=changes)
    roles = M.read_roles(domain)[0]
    if only is None:
        out, problems = every, list(all_problems)
    else:
        out = {f: [r for r in rows if r.get("part") in only] for f, rows in every.items()}
        own, problems = M.merge(domain, only)
        problems += [x for x in all_problems if x not in problems and any(f"parts/{o}" in x for o in only)]
        for f in M.FILES:      # a part's rows the merge of all refused (a collision) are still its rows to check
            ids = {r.get("id") for r in out[f]}
            out[f] += [r for r in own[f] if r.get("id") not in ids or not r.get("id")]
    notes = [w for w in warnings if only is None or any(f"parts/{o}/" in w for o in only)]
    mine = [c for c in changes if only is None or c["part"] in only]
    if mine:      # the rows whose status the role rule changed, as the merge prints them
        notes.append(f"{M.ROLES}: the role rule changes {len(mine)} row(s)' status (id, without the roles -> with them, "
                     f"the holder not counted):")
        notes += [f"{M.ROLES}: " + line for line in M.role_lines(mine)]
    for f in (M.FILES if merged_files else []):
        merged = rows_of(os.path.join(domain, f + ".tsv"))
        want = [{h: r.get(h, "") for h in M.merged_head(f)} for r in out[f]]
        if merged is None:
            if want:
                problems.append(f"{f}.tsv: not written: run method/domain_merge.py")
            continue
        if merged and list(merged[0]) != M.merged_head(f):
            problems.append(f"{f}.tsv: its columns are not the merge's")
            continue
        if merged != want:
            problems.append(f"{f}.tsv: not what the parts merge to (a hand edit, or stale: run method/domain_merge.py)")
    caps_rows = rows_of(os.path.join(root, "studies/class-model/merged/capabilities.tsv"))
    caps = {r["cap_id"] for r in caps_rows} if caps_rows is not None else None
    records = {r["id"] for r in every["records"]} | {r["id"] for r in out["records"]}
    # the rows as written in the merged files, so that a status edited by hand is caught
    extracts, quotes, statements = extract_index(domain), [], statement_keys(domain)
    global complete_lists_override, complete_mode
    complete_lists_override = lists
    complete_mode = complete
    for f in M.ROW_FILES:
        for r in (rows_of(os.path.join(domain, f + ".tsv")) if merged_files else None) or out[f]:
            problems += check_row(f, r, records, caps, cite, extracts, quotes, statements, roles)
    for r in (rows_of(os.path.join(domain, "qualities.tsv")) if merged_files else None) or out["qualities"]:
        problems += check_quality(r, records, caps, cite)
        problems += check_outside(f"qualities.tsv {r.get('id')} ({r.get('part', '')})", r, "qualities")
    problems += quote_sources(quotes)
    # notes.md, one per record folder, read against every part's rows (inspection-DRB.md DRB-8)
    status = {r["id"]: r["status"] for f in M.ROW_FILES for r in every[f]}
    status.update({r["id"]: r["status"] for f in M.ROW_FILES for r in out[f]})
    status.update({r["id"]: "quality" for r in every["qualities"] + out["qualities"]})
    for part in M.part_dirs(domain, only):
        nf = os.path.join(domain, "parts", part, "notes.md")
        if os.path.isfile(nf):
            problems += check_notes(nf, status)
            problems += check_notes_outside(nf)
    if only is None:                     # the decision links: outside the domain, read from architecture/
        links, p = read_depends(depends or os.path.join(root, M.DEPENDS))
        all_ids = {r["id"] for f in M.ITEM_FILES for r in every[f]}
        p2, missing = check_depends(links, all_ids, root, complete)
        problems += p + p2
        if missing and not complete:
            notes.append(f"{M.DEPENDS}: {len(missing)} architecture decisions have no row yet: {', '.join(missing)}")
    part_ids = None if only is None else {r["id"] for f in M.ITEM_FILES for r in out[f]}
    problems += check_not_held_reads(os.path.join(domain, NOT_HELD_READS), every,
                                     required=None if only is None else set(), only_ids=part_ids)
    read_rows = [x for f in sorted(glob.glob(os.path.join(domain, NOT_HELD_READS_GLOB))) for x in (rows_of(f) or [])]
    reads = {(x["id"], x["platform"]) for x in read_rows}
    logged = set()
    for log in sorted(glob.glob(os.path.join(domain, RUN_LOGS))):
        problems += check_run_log(log, every, reads, only_ids=part_ids, seen_ids=logged)
    logged_others = set()
    for log in sorted(glob.glob(os.path.join(domain, OTHERS_RUN_LOGS))):
        problems += check_run_log(log, every, reads, only_ids=part_ids, seen_ids=logged_others)
    for r in out["references"]:
        problems += check_outside(f"references.tsv {r['reference']} {r['axis']} ({r.get('part', '')})", r, "references")
        if r["status"] not in M.STATUSES:
            problems.append(f"references.tsv {r['reference']} {r['axis']}: status {r['status']!r} is not one of {M.STATUSES}")
    return problems, notes


complete_lists_override = None
complete_mode = False

# What was read before a cell was left "not held" (briefs/DR-domain-design.md, section 15, step 6a).
NOT_HELD_READS = "review/not-held-reads.tsv"          # in the domain folder; part 1's, and each later part's beside
NOT_HELD_READS_GLOB = "review/not-held-reads*.tsv"   # it (not-held-reads-part<N>.tsv), so agents at once never share one
NOT_HELD_READS_COLUMNS = ["id", "platform", "read"]   # read: the places read, separated by " ; "
# The platforms whose "not held" cells have all been read under step 6a: each such cell, in a row another platform
# holds, needs a line. Empty until a platform's pass is done (the migration's steps 6 and 7).
NOT_HELD_READ_PLATFORMS = set()


OWN_CAPTURES = ("evidence/product-class/runs/", "evidence/product-class/blocked-evidence-founder/")   # pages captured


def place_exists(s):
    """Whether a place named as read exists: a key (domain_keys.parse_key) whose file is at its commit, or a path to a file
    one of the evidence repositories holds at its HEAD. A folder is not a place read, nor a file of this repository
    outside the platform pages its `evidence/` captured (OWN_CAPTURES), which CLAUDE.md counts among the evidence and
    step 7's route for Zid and BigCommerce reads; its notes there (`to-save-*.md`, README.md) are not."""
    s = s.strip()
    k = K.parse_key(s)
    own = "sharrwah-knowledge-map"
    evidence = [r for r in K.REPOS if r != own] + [own]
    tries = [(k["repo"], k["commit"] or "HEAD", k["path"])] if k else [(r, "HEAD", s) for r in evidence]
    for repo, commit, path in tries:
        where = K.REPOS.get(repo)
        if not where or repo not in evidence or (repo == own and not path.startswith(OWN_CAPTURES)):
            continue
        if repo == "woocommerce-11.2.1":
            if os.path.isfile(os.path.join(where, path)):
                return True
        elif os.path.isdir(where) and subprocess.run(["git", "-C", where, "cat-file", "-t", f"{commit}:{path}"],
                                                     capture_output=True, text=True).stdout.strip() == "blob":
            return True
    return False


def check_not_held_reads(path, every, required=None, only_ids=None):
    """Problems of not-held-reads.tsv: each line names an item row and a platform whose cell is `not held`, with
    places read that exist (a key, or a path a repository holds); no line twice; and, for each platform in `required`,
    a line for every `not held` cell of a row that another platform holds. With `only_ids`, those rows' lines alone."""
    required = NOT_HELD_READ_PLATFORMS if required is None else required
    rows = {r["id"]: r for f in M.ITEM_FILES for r in every[f]}
    paths = [path] if os.path.isfile(path) or not os.path.isdir(os.path.dirname(path)) else []
    paths += sorted(x for x in glob.glob(os.path.join(os.path.dirname(path), "not-held-reads*.tsv")) if x != path)
    lines = []
    for one in [x for x in paths if os.path.isfile(x)]:
        got = rows_of(one) or []
        if got and list(got[0]) != NOT_HELD_READS_COLUMNS:
            return [f"{os.path.basename(one)}: its columns are not {NOT_HELD_READS_COLUMNS}"]
        lines += got
    if not paths or not any(os.path.isfile(x) for x in paths):
        return [f"{NOT_HELD_READS}: missing"] if required else []
    p, seen = [], set()
    if only_ids is not None:
        lines = [x for x in lines if x["id"] in only_ids]
    for x in lines:
        where = f"{NOT_HELD_READS} {x['id']} {x['platform']}"
        if (x["id"], x["platform"]) in seen:
            p.append(f"{where}: written twice")
        seen.add((x["id"], x["platform"]))
        r = rows.get(x["id"])
        c = M.cell(r.get(x["platform"], "")) if r and x["platform"] in M.PLATFORMS else None
        if r is None or x["platform"] not in M.PLATFORMS:
            p.append(f"{where}: no such row or platform")
        elif c is None or c[1] != "not held":
            p.append(f"{where}: its cell is not `not held`")
        places = [s for s in x["read"].split(" ; ") if s.strip()]
        if not places:
            p.append(f"{where}: names no place read")
        for s in places:
            if not place_exists(s):
                p.append(f"{where}: {s.strip()!r} is not a key or a path any repository holds")
    for pl in sorted(required):
        for i, r in rows.items():
            how, holders, _ = M.presence(r)
            if how and how.get(pl) == "not held" and holders and (i, pl) not in seen:
                p.append(f"{NOT_HELD_READS}: {i} {pl} is `not held` in a row another platform holds, with no line")
    return p


def main(argv):
    domain = argv[argv.index("--dir") + 1] if "--dir" in argv else M.DOMAIN
    if "--part" in argv:              # one part folder, before the merge: what an agent runs on its own record
        folder = os.path.abspath(argv[argv.index("--part") + 1].rstrip("/"))
        domain = os.path.dirname(os.path.dirname(folder))
        problems, notes = check(domain, cite="--cite" in argv, only=[os.path.basename(folder)], merged_files=False)
    else:
        problems, notes = check(domain, cite="--cite" in argv, complete="--complete" in argv)
    for n in notes:
        print("NOTE\t" + n)
    for p in problems:
        print("PROBLEM\t" + p)
    print(f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
