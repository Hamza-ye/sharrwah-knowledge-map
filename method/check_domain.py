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
  --complete  depends.tsv's completeness is a problem, not a count of what is not yet covered.

It checks:
- ids and columns: every part file has the template's columns (no `status`); ids are unique across parts and of the
  form DR-<hub>-<n> and DR<F|S|E|X|T|R|A>-<hub>-<n>; every row's record exists; records' cap_ids name capabilities of
  studies/class-model/merged/capabilities.tsv; the closed lists (kind, actor, setting scope, rests_as, how held,
  bases, closes_by, binding time; scope is `general` or `market:<name>`);
- the status: the merged files are what the parts merge to, each row's status as domain_merge.compute_status()
  computes it; `established` only where two or more platforms hold it, none absent from its list, with a basis from
  standard, link or declared meaning and meanings `same`, Salla or Zid among the holders where either holds it; `role`
  alone never established; `meanings` required, and a basis given, wherever two or more platforms hold it, and
  refused where fewer than two do; an open row has `closes_by` (an absent row, known, needs none); a record's hub is one of domain_merge.HUBS;
- declared meaning: on a row with that basis, each holder's evidence item has a description of its own (its extract
  row's in the domain folder's extract/, else the value its key cites), and quote_check.py --batch finds it at the
  key's source;
- evidence: every held cell has an evidence entry for its platform, naming an item the cell holds, and every key
  resolves by structure (domain_keys.check_key);
- absence: an absent cell's value is the item looked for, and its key cites a list of select/complete-lists.tsv (its
  repository, path and commit), which must not name that item (a schema by its types' and members' names, any other
  list by its text);
- qualities.tsv: kind from its closed list, the platform's own value holding its evidence item, keys by structure;
- prose: each record folder's notes.md may name the ids of every part's rows; a sentence saying open, unknown, unclear,
  undecided or not known names ids whose rows are open, and never an item without one (no open item only in prose);
- depends.tsv: each decision key resolves (a founder row by `founder:<date> <question>`, unique; a register row by its
  id; the architecture plan's first decisions `arch:first-<n>` and section 7's rulings `arch:ruling:<heading>`), each
  domain id exists or is `none`, and completeness: every architecture decision has a row or a stated `none`. Which
  founder rows are "on a hub capability" and which register rows' cap_ids meet a record's the files do not say (the
  registers hold no cap_ids, the founder rows name none), so those keys are checked where written, not required.
"""
import collections, csv, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import domain_merge as M
import domain_keys as K

ROOT = M.ROOT
csv.field_size_limit(10**9)
OPEN_WORDS = re.compile(r"\b(open|unknown|unclear|undecided|not known)\b", re.I)
ANY_ID = re.compile(r"\bDR[FSEXTRA]?-[A-Z]{3}-\d+\b")
CAP = re.compile(r"^CM-[A-Z]{3}-\d{3}$")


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


def established_ok(r):
    """The condition for `established`, checked apart from compute_status()."""
    how, holders, absent = M.presence(r)
    if how is None:
        return False
    b = set(M.bases(r.get("basis")))
    sz = [p for p in ("salla", "zid") if how[p] != "not held"]
    return (len(holders) >= 2 and not absent and bool(b & M.ALIGNING) and r.get("meanings") == "same"
            and (not sz or any(p in holders for p in sz)))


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
    for r in depends:
        where = f"depends.tsv ({r.get('part', '')}) {r['decision_key']}"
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
            if r["rests_as"] not in M.CLOSED[("depends", "rests_as")]:
                problems.append(f"{where}: rests_as {r['rests_as']!r} is not one of {M.CLOSED[('depends', 'rests_as')]}")
    covered = {r["decision_key"] for r in depends}
    missing = sorted(required - covered)
    if complete:
        problems += [f"depends.tsv: {k} has no row and no stated none (completeness)" for k in missing]
    return problems, missing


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
        for i in found:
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
    return out


def description(item, key, extracts):
    """The item's own description: its extract row's, else the value the key cites (a member's or a property's)."""
    if (item, key) in extracts:
        return extracts[(item, key)].strip()
    k = K.parse_key(key)
    try:
        v, _ = K.located(k)
        m = re.match(r"^(.*)/enum/(\d+)$", k["inside"] or "")
        if m and not isinstance(v, dict):          # an OpenAPI enum value: its meaning in the property's x-apidog-enum
            prop, _ = K.located(dict(k, inside=m.group(1)))
            return next((str(e.get("description") or "") for e in prop.get("x-apidog-enum") or []
                         if isinstance(e, dict) and str(e.get("value")) == str(v)), "").strip()
    except Exception:          # noqa: BLE001 - the key's own check names why it does not resolve
        return ""
    return ((v.get("description") or v.get("title") or "") if isinstance(v, dict) else "").strip()


def quote_sources(quotes):
    """The quote_check.py --batch result of each description at its source: [problem]."""
    import subprocess, tempfile
    lines, back = [], []
    for where, pl, item, key, desc in quotes:
        k = K.parse_key(key)
        src = f"{k['repo']}:{k['path']}" if k["repo"] == "woocommerce-11.2.1" else f"{k['repo']}@{k['commit']}:{k['path']}"
        lines.append(f"{src}\t\t{' '.join(desc.split())}")
        back.append((where, pl, item))
    if not lines:
        return []
    with tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False, encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    try:
        out = subprocess.run([sys.executable, "-I", os.path.join(HERE, "quote_check.py"), "--batch", f.name],
                             capture_output=True, text=True).stdout
    finally:
        os.unlink(f.name)
    res = {int(l.split("\t", 1)[0]): l.split("\t", 1)[1] for l in out.splitlines() if "\t" in l and l.split("\t", 1)[0].isdigit()}
    problems = []
    for n, (where, pl, item) in enumerate(back, start=1):
        got = res.get(n, "no result")
        if not got.startswith("found"):
            problems.append(f"{where}: {pl} {item}: its description is not found at its source (quote_check.py: {got})")
    return problems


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


def list_texts(repo, commit, glob_path, locator):
    """The texts of a complete list: each file its path (a glob) names, at its commit; with a locator, only the view row
    at that `at` (observed-sh) or the value at that pointer."""
    import fnmatch, subprocess
    if repo == "woocommerce-11.2.1":
        import glob
        files = [os.path.relpath(f, K.REPOS[repo]) for f in glob.glob(os.path.join(K.REPOS[repo], glob_path))]
    elif any(ch in glob_path for ch in "*?["):
        listed = subprocess.run(["git", "-C", K.REPOS[repo], "ls-tree", "-r", "--name-only", commit],
                                capture_output=True, text=True).stdout.split("\n")
        files = [f for f in listed if fnmatch.fnmatch(f, glob_path)]
    else:
        files = [glob_path]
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


def check_absent(platform, looked_for, key, lists=None):
    """An absent cell: its key cites a list of complete-lists.tsv for its platform (repository, path, commit), and that
    list does not name the item the cell looked for (its value), as a whole word."""
    import fnmatch
    k = K.parse_key(key)
    if not k:
        return ["an absent cell's key is in no citation form"]
    if not looked_for or looked_for.strip() in ("-", ""):
        return ["an absent cell names the item looked for as its value"]
    cands = [L for L in (lists if lists is not None else complete_lists())]
    cands.sort(key=lambda L: L.get("locator", "") != k["loc"])     # a list narrowed to the cited row first
    for L in cands:
        if L.get("locator") and L["locator"] != k["loc"]:
            continue
        if L["platform"] != platform or L["repository"] != k["repo"] or not fnmatch.fnmatch(k["path"], L["path"]):
            continue
        if L["commit"] and not (k["commit"] or "").startswith(L["commit"]) and not L["commit"].startswith(k["commit"] or "-") \
                and not same_blob(k["repo"], k["path"], k["commit"], L["commit"]):
            continue                      # another commit, where the cited file differs from the list's
        texts = list_texts(k["repo"], k["commit"], L["path"], L.get("locator", ""))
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

def check_row(f, r, records, caps, cite, extracts=None, quotes=None):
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
            p.append(f"{where}: {pl}'s cell is not `<value> | <how held>` with a how held of {M.HOW_HELD}")
        cells[pl] = c
    for b in M.bases(r["basis"]):
        if b not in M.BASES:
            p.append(f"{where}: basis {b!r} is not one of the closed list {M.BASES}")
    if not (r["scope"] == "general" or re.match(r"^market:\S+$", r["scope"])):
        p.append(f"{where}: scope {r['scope']!r} is neither general nor market:<name>")
    if r["binding_time"] and r["binding_time"] not in M.BINDING_TIMES:
        p.append(f"{where}: binding_time {r['binding_time']!r} is not one of {M.BINDING_TIMES}")
    if bool(r["vp_id"]) != bool(r["binding_time"]):
        p.append(f"{where}: vp_id and binding_time go together")
    if r["closes_by"] and r["closes_by"] not in M.CLOSES_BY:
        p.append(f"{where}: closes_by {r['closes_by']!r} is not one of {M.CLOSES_BY}")
    want = M.compute_status(r)
    if r.get("status") != want:
        p.append(f"{where}: status {r.get('status')!r} is not the one computed from its cells, basis and meanings ({want})")
    _, holders, _ = M.presence(r)
    if r.get("meanings") and r["meanings"] not in M.MEANINGS:
        p.append(f"{where}: meanings {r['meanings']!r} is not one of {M.MEANINGS}")
    if len(holders) < 2 and r.get("meanings"):
        p.append(f"{where}: meanings {r['meanings']!r} where fewer than two platforms hold it")
    if len(holders) >= 2 and not r.get("meanings"):
        p.append(f"{where}: two or more platforms hold it ({', '.join(holders)}): meanings (same, differ, conflict) is required")
    if len(holders) >= 2 and not M.bases(r["basis"]):
        p.append(f"{where}: two or more platforms hold it, and it gives no basis")
    if r.get("status") == "established" and not established_ok(r):
        p.append(f"{where}: established, but not two platforms stating it with a basis other than role, one Salla or Zid where held")
    if M.bases(r["basis"]) == ["role"] and r.get("status") == "established":
        p.append(f"{where}: a row whose only basis is role is never established")
    if (r.get("status") == "open" or want == "open") and not r["closes_by"]:
        p.append(f"{where}: an open row names what would close it (closes_by)")
    try:
        ents = evidence_entries(r["evidence"])
    except ValueError as e:
        return p + [f"{where}: {e}"]
    for pl, c in cells.items():
        if c and c[1] != "not held" and not any(e[0] == pl for e in ents):
            p.append(f"{where}: {pl}'s cell is {c[1]} with no evidence entry for {pl}")
    declared = "declared meaning" in M.bases(r["basis"])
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
        elif declared and cells.get(pl) and cells[pl][1] in M.PRESENT:
            desc = description(item, key, extracts)
            if not desc:
                p.append(f"{where}: basis declared meaning, but {pl} {item} has no description of its own (extract or source)")
            else:
                quotes.append((where, pl, item, key, desc))
    return p


def check(domain=M.DOMAIN, root=ROOT, cite=False, complete=False, only=None, merged_files=True, lists=None):
    """(problems, notes) of the domain folder; with `only`, of those parts alone (their ids still checked against every
    other part folder, so a collision fails before the merge), and with merged_files False, of their rows as the merge
    would compute them, before any merged file is written."""
    every, all_problems = M.merge(domain)
    if only is None:
        out, problems = every, list(all_problems)
    else:
        out = {f: [r for r in rows if r.get("part") in only] for f, rows in every.items()}
        own, problems = M.merge(domain, only)
        problems += [x for x in all_problems if x not in problems and any(f"parts/{o}" in x for o in only)]
        for f in M.FILES:      # a part's rows the merge of all refused (a collision) are still its rows to check
            ids = {r.get("id") for r in out[f]}
            out[f] += [r for r in own[f] if r.get("id") not in ids or not r.get("id")]
    notes = []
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
    extracts, quotes = extract_index(domain), []
    global complete_lists_override
    complete_lists_override = lists
    for f in M.ROW_FILES:
        for r in (rows_of(os.path.join(domain, f + ".tsv")) if merged_files else None) or out[f]:
            problems += check_row(f, r, records, caps, cite, extracts, quotes)
    for r in (rows_of(os.path.join(domain, "qualities.tsv")) if merged_files else None) or out["qualities"]:
        problems += check_quality(r, records, caps, cite)
    problems += quote_sources(quotes)
    # notes.md, one per record folder, read against every part's rows (inspection-DRB.md DRB-8)
    status = {r["id"]: r["status"] for f in M.ROW_FILES for r in every[f]}
    status.update({r["id"]: r["status"] for f in M.ROW_FILES for r in out[f]})
    status.update({r["id"]: "quality" for r in every["qualities"] + out["qualities"]})
    for part in M.part_dirs(domain, only):
        nf = os.path.join(domain, "parts", part, "notes.md")
        if os.path.isfile(nf):
            problems += check_notes(nf, status)
    own_ids = {r["id"] for f in M.ITEM_FILES for r in out[f]}
    p, missing = check_depends(out["depends"], own_ids, root, complete and only is None)
    problems += p
    if missing and not complete and only is None:
        notes.append(f"depends.tsv: {len(missing)} architecture decisions have no row yet: {', '.join(missing)}")
    for r in out["references"]:
        if r["status"] not in M.STATUSES:
            problems.append(f"references.tsv {r['reference']} {r['axis']}: status {r['status']!r} is not one of {M.STATUSES}")
    return problems, notes


complete_lists_override = None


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
