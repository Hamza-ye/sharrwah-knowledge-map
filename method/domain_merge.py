"""Merge the domain's records, written as one part folder per record, and compute each row's status.

Usage: python3 -I method/domain_merge.py [--template] [--dir DOMAIN_DIR]
  (default)   reads studies/class-model/domain/parts/<record>/*.tsv (every folder but _template) and writes
              studies/class-model/domain/<file>.tsv for the ten files below, each row with its computed `status` (the
              first eight files) and its `part`. Prints problems; writes nothing and exits 1 if there is one. A
              `depends.tsv` found in a part folder is ignored, with a warning: decision links are not the domain's
              (below).
  --template  writes the header-only part files, and EXAMPLE.md (one filled row per file, keys from the extract), into
              studies/class-model/domain/parts/_template/.
  --dir       another domain folder (for tests).
The design is studies/class-model/briefs/DR-domain-design.md, section 3; method/check_domain.py checks the result.

A part folder is named by its record's id (DR-<hub>-<n>, the hub one of HUBS); one agent may write several. Agents
write its files with exactly the template's columns, and never `status`: the merge computes it. Item ids run per hub
across all its records (DRF-PAY-<n> unique in the hub), and each folder may hold one notes.md. A part's rows are its own record's: each row's `record` is the folder's id
(in records.tsv, the row's `id` is). Ids are unique across all parts, so no part writes or edits another's rows. One
platform item is written in one part only: the same platform and key in the evidence of rows of the same kind in two
parts is a problem of both for fields, states, events, extensions, settings and actors, and a warning for rules,
qualities and records, whose evidence is a statement that may support two records (written_twice; a key a notes.md
cites is no writing, nor is a key cited by an absent cell, which shows its item is not in a complete list).

Decision links are not the domain's: traceability runs from a product's decisions to the domain, never the reverse, and
the domain holds nothing of a product's choices (the coordinator's instruction of 13 December). They are written in
architecture/depends.tsv (DEPENDS_COLUMNS: decision_key, domain_id, rests_as), outside the domain's folder, which
method/check_domain.py checks; no agent writes one in a part folder, and the merge never reads or writes one.

qualities.tsv (inspection-DRB.md DRB-6) holds a record's qualities: id (DRQ-<hub>-<n>), record, cap_id, platform,
quality, value (the platform's own, holding its evidence item verbatim), kind (commitment, bound, attestation, data
keeping) and evidence. The merge writes domain/qualities.tsv; the qualities pass's files take it later.

The columns. Every row of the first eight files ends with the shared columns:
  shopify, salla, zid, woocommerce, bigcommerce   one cell per platform: `<the platform's own value> | <how held>`,
                 or `... | <how held> | <how realized>` where it holds the item another way (REALIZED)
  basis          the alignment basis per holder group: `<basis>: <platform>, <platform>; <basis>: <platform>`, each
                 basis from BASES, groups separated by `;` and platforms by `,` (e.g. `declared meaning: shopify, salla;
                 role: zid`). Every platform it names holds the item; wherever two or more hold it, each holder is
                 named in exactly one group
  meanings       the agent's reading of the holders' meanings: same, differ or conflict
  scope          `general`, or `market:<name>` for a market's
  vp_id          the subject's variation point that lands on the row, where one does
  binding_time   with a vp_id: build, per-country data or store setting (architecture/plan.md, "binding time")
  closes_by      what would close an open row: capture or law (the domain holds nothing of a
                 product's choices: design, section 6; DRC-15)
  settled_when   when it is settled, in words
  evidence       ` ;; `-separated entries `<platform> <item> <- <key>`: the item as the platform's extract or source
                 names it, and its key (method/domain_keys.py)

The status (design, section 3, with the coordinator's rulings of 13 December, and the basis per holder group of 14
December), computed by compute_status() from the cells, the basis and `meanings`, the first rule that holds:
  disputed      meanings `conflict`;
  varies        meanings `differ`, or one platform holds the item and another is absent from its complete list;
  inferred      every group of the basis is `role`;
  established   one group whose basis is standard, link or declared meaning names two or more of the holders counted
                within their role (a holder is any how held but `not held` and `absent from a complete list at its
                commit`; its role, below; not realized through an extension or outside the platform), and meanings `same`.
                Holders in other groups count as holding; the basis lists them;
  absent        no platform holds it, and one or more is absent from its complete list: known, so no closes_by;
  open          otherwise (check_domain.py requires its closes_by).
`meanings` (`same`, `differ` or `conflict`) is the agent's reading, required wherever two or more platforms hold the
item, and refused where fewer than two hold it, but for `conflict` on one holder whose evidence cites two or more of its
keys: a platform whose own sources state different values (inspection-DRC.md DRC-14), so the row is disputed; meaning comes only from it and the basis, never from how a cell is held.
A malformed cell gives undecided:cells, a basis not in groups undecided:basis.

The roles (the domain folder's roles.tsv: the founder's decisions of 12 and 14 December, with the coordinator's ruling of
14 December on which hubs and records each role covers). Its `#` lines are comments; its columns are ROLES_COLUMNS: a
role, the hubs or record ids it applies to (`;`-separated), its witnesses (`;`-separated platforms), and an exception
(`<platform>, where …`, or empty). A row's role is the one listing its record id (a record row's own id, any other row's
`record`), else the one listing its hub (the id's second part: DRF-STO-3 -> STO); a row no role covers counts every
holder, as before. Toward `established` a holder counts only where it is among its role's witnesses or meets the role's
exception; a holder outside its role keeps its cell, `varies` still reads it, and the row shows it, but it is not
counted. A domain folder with no roles.tsv (the tests' own) has no roles.
The one exception, EXCEPTIONS["woocommerce"], is woopayments(): WooCommerce counts in a role whose exception names it
where every WooCommerce evidence entry of the row (at least one) is from WooPayments, a service WooCommerce runs itself,
read from the entry's key (with its item where the key alone cannot name the route):
  - its REST routes: a key to an admin answer (`other-product-class@<commit>:woocommerce/raw/runs/<run>/answers/…`)
    whose item, as the extract writes an answer's item, is `<METHOD> <host>?rest_route=/wc/v3/payments[/…] $…`;
  - its onboarding structures: a key into `other-product-class@<commit>:woocommerce/structures/woopayments-<name>/`;
  - its plugin's code: a key into the WooPayments plugin, the slug `woocommerce-payments` (a release pinned as
    `woocommerce-payments-<version>:<path>`, or a path under `…/woocommerce-payments/`). None is held today; WooCommerce
    core's own code (`woocommerce-11.2.1:`), its WooPayments provider classes included, is not the plugin's;
  - its own documentation pages (the coordinator's ruling of 14 December): a key into a captured page
    (`…/items/<n>-<host>/<file>`, a statement's cite_key included) whose folder's fetch.json, read at the key's commit,
    gives a URL (final_url, else url) on woocommerce.com or a subdomain with a path segment `woopayments` or
    `woocommerce-payments` (/document/woopayments/…). Decided by the page's own URL, never by the row's text; a
    woocommerce.com page elsewhere (/document/stripe/) is not WooPayments'.
The merge prints a ROLE line for each row whose status the role rule changed (its id, the status without the roles and
with them, and each holder not counted); check_domain.py gives the same list as NOTEs.

The merge writes only when every part passes method/check_domain.py on its own (`check_domain.py --part <folder>`):
a status the merge computes (a row with no basis is computed open) never lands unless the check has passed its part.
"""
import collections, csv, json, os, re, sys, urllib.parse

csv.field_size_limit(10**9)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)                    # python3 -I leaves the script's folder off sys.path (inspection-DRB.md DRB-16)
ROOT = os.path.dirname(HERE)
DOMAIN = os.path.join(ROOT, "studies/class-model/domain")

PLATFORMS = ["shopify", "salla", "zid", "woocommerce", "bigcommerce"]
HOW_HELD = ["stated in a complete list", "stated on a page", "seen in an instance", "observed in a delivery or a run",
            "absent from a complete list at its commit", "not held"]
PRESENT = {"stated in a complete list", "stated on a page", "seen in an instance", "observed in a delivery or a run"}
ABSENT = "absent from a complete list at its commit"
# How a platform realizes an item it holds another way (briefs/DR-domain-design.md, section 15): a cell's optional
# third part. A holder realized through an extension or outside the platform holds the slot, not the item, and isn't
# counted toward established.
REALIZED = ["elsewhere in its model", "computed", "an extension it names", "outside the platform"]
NOT_COUNTED_REALIZED = {"an extension it names", "outside the platform"}
ALIGNING = {"standard", "link", "declared meaning"}
MEANINGS = ["same", "differ", "conflict"]
HUBS = {"PAY": "money", "ORD": "the order", "CAT": "products and variants", "INV": "inventory and locations",
        "CUS": "customers", "STO": "the store, its owner and staff", "EXT": "the event and extension contract",
        "MKS": "the store's markets: its selling regions and their values", "CFG": "configuration and plan limits",
        "CNT": "custom data", "MKT": "discounts", "CHN": "the sales channel"}
BASES = ["standard", "link", "declared meaning", "role"]
CLOSES_BY = ["capture", "law"]
BINDING_TIMES = ["build", "per-country data", "store setting"]
STATUSES = ["established", "varies", "inferred", "disputed", "open"]        # the design's five (references.tsv)
ROW_STATUSES = STATUSES + ["absent"]        # a row's, with the coordinator's sixth of 13 December
SHARED = PLATFORMS + ["basis", "meanings", "scope", "vp_id", "binding_time", "closes_by", "settled_when", "evidence"]
OWN = {
    "records": ["id", "hub", "record", "cap_ids"],
    "fields": ["id", "record", "field", "kind", "shape"],
    "states": ["id", "record", "state", "fired_by"],
    "events": ["id", "record", "transition", "delivery_terms"],
    "extensions": ["id", "record", "point", "reads_or_changes", "authority"],
    "settings": ["id", "record", "setting", "setting_scope", "plan_gate"],
    "rules": ["id", "record", "rule", "kind"],
    "actors": ["id", "record", "actor", "action", "authority"],
}
ROW_FILES = list(OWN)
COLUMNS = {f: OWN[f] + SHARED for f in ROW_FILES}
COLUMNS["qualities"] = ["id", "record", "cap_id", "platform", "quality", "value", "kind", "evidence"]
COLUMNS["references"] = ["reference", "axis", "value", "evidence", "status"]
ITEM_FILES = ROW_FILES + ["qualities"]      # the files whose rows are a record's items, each with its id
FILES = ITEM_FILES + ["references"]
# The decision links, outside the domain's folder: a product's decisions resting on domain items (check_domain.py)
DEPENDS = "architecture/depends.tsv"
DEPENDS_COLUMNS = ["decision_key", "domain_id", "rests_as"]
RESTS_AS = ["binds", "leaves open", "assumes", "reads"]
PREFIX = {"qualities": "DRQ", "fields": "DRF", "states": "DRS", "events": "DRE", "extensions": "DRX", "settings": "DRT", "rules": "DRR",
          "actors": "DRA"}
RECORD_ID = re.compile(r"^DR-([A-Z]{3})-(\d+)$")
CLOSED = {   # a column's closed list, where the design gives one
    ("fields", "kind"): ["value", "relation", "money", "state"],
    ("settings", "setting_scope"): ["store", "market", "plan"],
    ("rules", "kind"): ["invariant", "policy", "bound", "exception"],
    ("actors", "actor"): ["buyer", "merchant", "staff", "app", "partner", "platform", "outside party"],
    ("qualities", "kind"): ["commitment", "bound", "attestation", "data keeping"],
}
def item_id_re(f):
    return re.compile(rf"^{PREFIX[f]}-([A-Z]{{3}})-(\d+)$")


def realized(v):
    """A cell's how realized, its third part where that part is one of REALIZED; else None (held as the item itself)."""
    rest, sep, last = (v or "").rpartition(" | ")
    return last.strip() if sep and last.strip() in REALIZED else None


def cell(v):
    """(value, how held) of a platform cell, or None where it isn't `<value> | <how held>` with a listed how-held,
    optionally followed by ` | <how realized>` (REALIZED). Only a listed how realized is read as one, so a value that
    holds " | " parses as it did before the third part existed."""
    if " | " not in (v or ""):
        return None
    if realized(v):
        v = v.rsplit(" | ", 1)[0]
        if " | " not in v:
            return None
    value, how = v.rsplit(" | ", 1)
    return (value.strip(), how.strip()) if how.strip() in HOW_HELD else None


GROUP = re.compile(r"^(?P<basis>[a-z ]+?)\s*:\s*(?P<platforms>\S.*)$")


def basis_groups(v):
    """[(basis, [platform])] of a basis cell `<basis>: <platform>, <platform>; <basis>: <platform>`, or None where a
    group is not in that form (the bare basis of the first run's rows, `role`, names no platforms). Neither the bases
    nor the platforms are checked here: check_domain.py names each off its list."""
    out = []
    for g in [x.strip() for x in (v or "").split(";") if x.strip()]:
        m = GROUP.match(g)
        if not m:
            return None
        out.append((m.group("basis").strip(), [p.strip() for p in m.group("platforms").split(",") if p.strip()]))
    return out


def bases(v):
    """The bases a basis cell names, in order (each group's basis; a group not in form, by its text)."""
    groups = basis_groups(v)
    if groups is None:
        return [g.split(":", 1)[0].strip() for g in (v or "").split(";") if g.strip()]
    return [b for b, _ in groups]


def presence(row):
    """({platform: how held} or None for a malformed cell, the platforms that hold it, those absent from a list)."""
    cells = {p: cell(row.get(p, "")) for p in PLATFORMS}
    if any(c is None for c in cells.values()):
        return None, [], []
    how = {p: c[1] for p, c in cells.items()}
    return how, [p for p in PLATFORMS if how[p] in PRESENT], [p for p in PLATFORMS if how[p] == ABSENT]


ROLES = "roles.tsv"                         # in the domain folder (module docstring, "The roles")
ROLES_COLUMNS = ["role", "applies_to", "witnesses", "except"]
WOO_ANSWER = re.compile(r"^other-product-class@[0-9a-f]+:woocommerce/raw/runs/[^/\s]+/answers/")
WOOPAYMENTS_ROUTE = re.compile(r"^[A-Z]+ \S+\?rest_route=/wc/v3/payments(?:/\S*)? ")
WOOPAYMENTS_STRUCTURE = re.compile(r"^other-product-class@[0-9a-f]+:woocommerce/structures/woopayments-[^/\s]+/")
WOOPAYMENTS_PLUGIN = re.compile(r"^woocommerce-payments(?:-[0-9][\w.]*)?:|/woocommerce-payments/")


HELD_PAGE = re.compile(r"^(?P<dir>.*/items/\d+-[^/]+)/[^/]+$")   # a captured page's folder: its fetch.json beside it
WOOPAYMENTS_DOC = re.compile(r"/(?:woopayments|woocommerce-payments)(?:/|$)")


def held_page_url(key):
    """The URL a key's held page was fetched from (its folder's fetch.json at the key's commit: final_url, else url), or
    "" where the key is no captured page's."""
    import domain_keys as K
    k = K.parse_key((key or "").strip())
    m = k and k.get("repo") in K.REPOS and HELD_PAGE.match(k.get("path") or "")
    if not m:
        return ""
    try:
        data = K.show(k["repo"], k["commit"], m.group("dir") + "/fetch.json")
        fetch = json.loads(data) if data else {}
    except Exception:  # noqa: BLE001 - an unreadable record names no page
        return ""
    return str(fetch.get("final_url") or fetch.get("url") or "") if isinstance(fetch, dict) else ""


def woopayments_doc(key):
    """Whether a key cites a held woocommerce.com page (or a subdomain's) of WooPayments' own documentation: its URL's
    path has a segment `woopayments` or `woocommerce-payments` (/document/woopayments/…, /products/woocommerce-payments/).
    Read from the key's own page record, never from the row's text."""
    u = urllib.parse.urlsplit(held_page_url(key))
    host = (u.hostname or "").lower()
    return (host == "woocommerce.com" or host.endswith(".woocommerce.com")) and bool(WOOPAYMENTS_DOC.search(u.path))


def woopayments_entry(item, key):
    """Whether one WooCommerce evidence entry is from WooPayments: a REST answer under /wc/v3/payments, its onboarding
    structures (woopayments-*), its plugin's code, or its own documentation pages on woocommerce.com (module docstring,
    "The roles")."""
    key = (key or "").strip()
    if WOO_ANSWER.match(key) and WOOPAYMENTS_ROUTE.match((item or "").strip() + " "):
        return True
    return bool(WOOPAYMENTS_STRUCTURE.match(key) or WOOPAYMENTS_PLUGIN.search(key.split(" ", 1)[0])
                or woopayments_doc(key))


def woopayments(row):
    """Whether the row's WooCommerce evidence is from WooPayments: every WooCommerce entry, and at least one."""
    ents = [(item, key) for p, item, key in evidence_entries(row.get("evidence")) if p == "woocommerce"]
    return bool(ents) and all(woopayments_entry(item, key) for item, key in ents)


EXCEPTIONS = {"woocommerce": woopayments}   # a role's exception, by the platform it names first


def read_roles(domain):
    """([role], problems) of the domain folder's roles.tsv; no file, no roles. A role is {role, applies (set), witnesses
    (set), except (a platform of EXCEPTIONS, or None), except_text}."""
    path = os.path.join(domain, ROLES)
    if not os.path.isfile(path):
        return [], []
    with open(path, encoding="utf-8") as f:
        lines = [ln.rstrip("\n") for ln in f if ln.strip() and not ln.startswith("#")]
    if not lines or lines[0].split("\t") != ROLES_COLUMNS:
        return [], [f"{ROLES}: its columns are not {ROLES_COLUMNS}"]
    roles, problems, where = [], [], {}
    for n, ln in enumerate(lines[1:], start=2):
        vals = ln.split("\t")
        vals += [""] * (len(ROLES_COLUMNS) - len(vals))
        if len(vals) != len(ROLES_COLUMNS):
            problems.append(f"{ROLES}: row {n}: {len(vals)} cells, not {len(ROLES_COLUMNS)}")
            continue
        r = dict(zip(ROLES_COLUMNS, [v.strip() for v in vals]))
        applies = [x.strip() for x in r["applies_to"].split(";") if x.strip()]
        witnesses = {x.strip() for x in r["witnesses"].split(";") if x.strip()}
        for a in applies:
            if a not in HUBS and not RECORD_ID.match(a):
                problems.append(f"{ROLES}: {r['role']}: {a!r} is neither a hub ({', '.join(HUBS)}) nor a record id")
            if a in where:
                problems.append(f"{ROLES}: {a} is in two roles ({where[a]!r} and {r['role']!r})")
            where.setdefault(a, r["role"])
        for w in sorted(witnesses - set(PLATFORMS)):
            problems.append(f"{ROLES}: {r['role']}: witness {w!r} is not one of {PLATFORMS}")
        exc = r["except"].split(",", 1)[0].strip() or None
        if exc and (exc not in EXCEPTIONS or exc in witnesses):
            problems.append(f"{ROLES}: {r['role']}: its exception names {exc!r}, which has no test here "
                            f"({', '.join(EXCEPTIONS)}) or is already a witness")
            exc = None
        roles.append({"role": r["role"], "applies": set(applies), "witnesses": witnesses, "except": exc,
                      "except_text": r["except"]})
    return roles, problems


def role_of(row, roles):
    """The role covering the row: the one listing its record id, else the one listing its hub; None where none does."""
    rid = (row.get("id") or "").strip()
    rec = rid if RECORD_ID.match(rid) else (row.get("record") or "").strip()
    bits = rid.split("-")
    hub = bits[1] if len(bits) >= 3 else ""
    for want in (rec, hub):
        for r in roles or []:
            if want and want in r["applies"]:
                return r
    return None


def counted_holders(row, holders, roles):
    """(the holders counted toward established, those not: outside the row's role and not meeting its exception, or
    realized through an extension or outside the platform, which holds the slot and not the item)."""
    role = role_of(row, roles)
    counted, outside = [], []
    for p in holders:
        if realized(row.get(p, "")) in NOT_COUNTED_REALIZED:
            outside.append(p)
        elif role is None or p in role["witnesses"] or (p == role["except"] and EXCEPTIONS[p](row)):
            counted.append(p)
        else:
            outside.append(p)
    return counted, outside


def establishing_group(groups, holders):
    """The first group of the basis that establishes the row: its basis standard, link or declared meaning, and two or
    more of the holders in it; else None. (Until 27 December it also required Salla or Zid in the group wherever either
    held the item, a rule with no measure behind it: briefs/DR-domain-design.md, section 15.)"""
    for b, ps in groups or []:
        mine = [p for p in ps if p in holders]
        if b in ALIGNING and len(set(mine)) >= 2:
            return b, ps
    return None


def compute_status(row, roles=None):
    """UNDER CHANGE (27 December): established by agreement among counted platforms is being replaced (STATE.md,
    "Resume here", item 0); no new step builds on it. The row's status (design, section 3, with the coordinator's rulings of 13 December and the basis per holder group
    of 14 December), first rule that holds: disputed (meanings conflict); varies (meanings differ, or one platform holds
    it and another is absent from its complete list); inferred (every group of the basis is role); established (one
    group of standard, link or declared meaning names two or more holders counted within their role (`roles`, from
    read_roles(); none given, every holder counts; a holder realized through an extension or outside the platform
    never counts), and meanings
    same); absent (no holder, one or more absent from its list); open (otherwise). A malformed cell gives
    undecided:cells, a basis not in groups undecided:basis, which check_domain.py names."""
    how, holders, absent = presence(row)
    if how is None:
        return "undecided:cells"
    groups = basis_groups(row.get("basis"))
    if groups is None:
        return "undecided:basis"
    meanings = (row.get("meanings") or "").strip()
    if meanings == "conflict":
        return "disputed"
    if meanings == "differ" or (holders and absent):
        return "varies"
    if groups and all(b == "role" for b, _ in groups):
        return "inferred"
    if meanings == "same" and establishing_group(groups, counted_holders(row, holders, roles)[0]):
        return "established"
    if not holders and absent:
        return "absent"                   # known: no platform holds it, and a complete list shows it absent
    return "open"


def role_change(row, roles):
    """(status without the roles, status with them, [holder not counted]) where the role rule changes the row's status;
    else None."""
    old, new = compute_status(row), compute_status(row, roles)
    if old == new:
        return None
    _, holders, _ = presence(row)
    outside = counted_holders(row, holders, roles)[1]
    # only the holders the role rule leaves out: one realized through an extension or outside the platform is left out
    # with or without the roles, so it is not the role rule's
    return old, new, [p for p in outside if realized(row.get(p, "")) not in NOT_COUNTED_REALIZED]


def role_lines(changes):
    """One line per changed row: `<id>\t<old> -> <new>\tnot counted: <platform> (role <role>)`."""
    return [f"{c['id']}\t{c['old']} -> {c['new']}\tnot counted: {', '.join(c['outside'])} (role: {c['role']})"
            for c in changes]


def read_tsv(path):
    with open(path, encoding="utf-8", newline="") as f:
        r = csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        rows = list(r)
    return (rows[0], rows[1:]) if rows else ([], [])


def write_tsv(path, head, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(head) + "\n")
        for r in rows:
            f.write("\t".join(r.get(h, "") for h in head) + "\n")


def part_dirs(domain, only=None):
    base = os.path.join(domain, "parts")
    if not os.path.isdir(base):
        return []
    return sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d)) and not d.startswith("_")
                  and (only is None or d in only))


def own_id(f, r):
    return r.get("id") if f in ITEM_FILES else None


def merge(domain, only=None, warnings=None, role_changes=None):
    """({file: [rows]}, problems), of every part or of the parts named in `only`. A part's `depends.tsv` is never
    merged: `warnings`, a list, gets a line for each one found. Each status is computed with the domain folder's roles
    (read_roles()); `role_changes`, a list, gets {id, file, part, old, new, outside, role} for each row whose status
    they change."""
    roles, problems = read_roles(domain)
    out = {f: [] for f in FILES}
    warnings = warnings if warnings is not None else []
    owner = {}                              # id -> part
    for part in part_dirs(domain, only):
        if not RECORD_ID.match(part):
            problems.append(f"parts/{part}: a part folder is named by its record's id, DR-<hub>-<n>")
            continue
        hub = RECORD_ID.match(part).group(1)
        if hub not in HUBS:
            problems.append(f"parts/{part}: hub {hub} is not one of {', '.join(HUBS)}")
            continue
        pdir = os.path.join(domain, "parts", part)
        for name in sorted(os.listdir(pdir)):
            if not name.endswith(".tsv"):
                continue
            f = name[:-4]
            where = f"parts/{part}/{name}"
            if f == "depends":
                warnings.append(f"{where}: ignored: decision links are not the domain's; they go in {DEPENDS}")
                continue
            if f not in COLUMNS:
                problems.append(f"{where}: not one of the domain's files ({', '.join(FILES)})")
                continue
            head, rows = read_tsv(os.path.join(pdir, name))
            if head != COLUMNS[f]:
                problems.append(f"{where}: its columns are not the template's ({'status is computed by the merge' if 'status' in head and f != 'references' else 'see parts/_template/' + name})")
                continue
            for n, vals in enumerate(rows, start=2):
                if len(vals) != len(head):
                    problems.append(f"{where}:{n}: {len(vals)} cells, not {len(head)}")
                    continue
                r = dict(zip(head, vals))
                rid = own_id(f, r)
                if f == "records" and rid != part:
                    problems.append(f"{where}:{n}: records.tsv holds only its part's record ({part}), not {rid}")
                    continue
                if f in ITEM_FILES and f != "records":
                    if r["record"] != part:
                        problems.append(f"{where}:{n}: {rid} names record {r['record']}: a part writes only its own record's rows")
                        continue
                    m = item_id_re(f).match(rid or "")
                    if not m or m.group(1) != hub:
                        problems.append(f"{where}:{n}: id {rid!r} is not {PREFIX[f]}-{hub}-<n>")
                        continue
                if rid:
                    if rid in owner:
                        problems.append(f"{where}:{n}: id {rid} is also in parts/{owner[rid]}")
                        continue
                    owner[rid] = part
                if f in ROW_FILES:
                    r["status"] = compute_status(r, roles)
                    ch = role_change(r, roles) if role_changes is not None else None
                    if ch:
                        role_changes.append({"id": rid, "file": f, "part": part, "old": ch[0], "new": ch[1],
                                             "outside": ch[2], "role": role_of(r, roles)["role"]})
                r["part"] = part
                out[f].append(r)
    twice_p, twice_w = written_twice(out)
    problems += twice_p
    warnings += twice_w
    seen = collections.Counter((r["reference"], r["axis"]) for r in out["references"])
    for k, n in seen.items():
        if n > 1:
            problems.append(f"references.tsv: {k[0]} on axis {k[1]} is written {n} times across parts")
    return out, problems


def evidence_entries(v):
    """[(platform, item, key)] of an evidence cell's ` ;; `-separated entries `<platform> <item> <- <key>`."""
    out = []
    for e in [x.strip() for x in (v or "").split(" ;; ") if x.strip()]:
        head, sep, key = e.rpartition(" <- ")
        if not sep:
            continue
        platform, _, item = head.partition(" ")
        out.append((platform, item, key.strip()))
    return out


# The kinds of row that write the platform item itself; a rule, quality or record row cites a statement as its evidence,
# and one statement may honestly support rows of two records (the coordinator, 13 December).
WRITES_ITEM = {"fields", "states", "events", "extensions", "settings", "actors"}


def written_twice(out):
    """(problems, warnings): one platform item is written in one part only (the run sheets; money's independent review,
    13 December). The same platform and key in the evidence cell of rows of the same kind in two or more parts is, for
    the kinds that write the item itself (WRITES_ITEM: fields, states, events, extensions, settings, actors), a problem,
    named in each part's terms so that each part's own check (--part) fails too; for rules, qualities and records, which
    cite a statement as evidence, a warning listing the rows, and the merge writes. A key cited in a notes.md is no
    writing; rows of different kinds, or of one part, may cite the same key. An absence is no writing either: an entry
    of a platform whose cell is `absent from a complete list at its commit` cites a row of the list to show the item is
    not in it (Salla's event list /13, Zid's L26, each cited by two parts for two absences), so it is not counted."""
    import domain_keys as K

    def same(key):
        """A key as the same item: its repository, path, locator, --in and sha256; the commit only where it gives no
        sha256 (the same value cited at two commits is one item: DRA-PAY-2 and DRA-EXT-11 cite one Salla permission)."""
        k = K.parse_key(key)
        if not k:
            return key
        return (k["repo"], k["path"], k["loc"], k["inside"] or "", k["sha"] or k["commit"] or "")
    where = collections.defaultdict(list)
    for f in ITEM_FILES:
        for r in out[f]:
            for platform, item, key in evidence_entries(r.get("evidence")):
                c = cell(r.get(platform, ""))
                if c and c[1] == ABSENT:     # an absence cites a row of its complete list: no writing of that row's item
                    continue
                where[(f, platform, same(key))].append((r["part"], r.get("id", ""), item, key))
    problems, warnings = [], []
    for (f, platform, key), hits in sorted(where.items()):
        parts = sorted({h[0] for h in hits})
        if len(parts) > 1:
            rows_ = "; ".join(sorted({f"parts/{h[0]}/{f}.tsv {h[1]}" for h in hits}))
            head = f"{f}.tsv: {platform} {hits[0][2]} (its key {hits[0][3]}) is written in {len(parts)} parts: {rows_}"
            if f in WRITES_ITEM:
                problems.append(f"{head}: one platform item is written in one part only")
            else:
                warnings.append(f"{head}: one statement cited by {f} rows of {len(parts)} parts (a warning: a statement "
                                f"may support rows of two records)")
    return problems, warnings


def merged_head(f):
    return COLUMNS[f] + (["status"] if f in ROW_FILES else []) + ["part"]


def write_template(domain):
    for f in FILES:
        write_tsv(os.path.join(domain, "parts", "_template", f + ".tsv"), COLUMNS[f], [])


def main(argv):
    domain = argv[argv.index("--dir") + 1] if "--dir" in argv else DOMAIN
    if "--template" in argv:
        write_template(domain)
        write_example(domain)
        print(f"wrote {len(FILES)} header-only files and EXAMPLE.md to {os.path.relpath(os.path.join(domain, 'parts', '_template'), ROOT)}")
        return 0
    warnings, changes = [], []
    out, problems = merge(domain, warnings=warnings, role_changes=changes)
    for w in warnings:
        print("WARNING\t" + w)
    for line in role_lines(changes):      # the rows whose status the role rule changed (roles.tsv)
        print("ROLE\t" + line)
    if changes:
        print(f"{len(changes)} row(s) changed by the role rule: " + ", ".join(
            f"{k} {v}" for k, v in sorted(collections.Counter(f"{c['old']} -> {c['new']}" for c in changes).items())))
    import check_domain                   # each part must pass its own check before anything lands
    for part in part_dirs(domain):
        problems += [f"{part}: {p}" for p in check_domain.check(domain, only=[part], merged_files=False)[0]]
    for p in problems:
        print("PROBLEM\t" + p)
    if problems:
        print(f"{len(problems)} problem(s): nothing written (each part passes check_domain.py --part <folder> first)")
        return 1
    for f in FILES:
        write_tsv(os.path.join(domain, f + ".tsv"), merged_head(f), out[f])
    st = collections.Counter(r["status"] for f in ROW_FILES for r in out[f])
    print(f"merged {len(part_dirs(domain))} parts: " + ", ".join(f"{f} {len(out[f])}" for f in FILES))
    print("status: " + (", ".join(f"{k} {v}" for k, v in sorted(st.items())) or "no rows"))
    return 0



# --- the template's example (inspection-DRB.md DRB-4) ------------------------------------------------------------------

EXAMPLE_ITEMS = {   # (platform, source or None, item): each example's evidence item, its key read from the extract
    "tx": ("shopify", "admin-graphql-schema/2026-10", "OrderTransaction"),
    "tx_sa": ("salla", "docs-operations", "GET /transactions Transaction"),
    "amount": ("shopify", "admin-graphql-schema/2026-10", "OrderTransaction.amountSet"),
    "amount_sa": ("salla", "docs-operations", "GET /transactions Transaction.total.amount"),
    "currency_sa": ("salla", "docs-operations", "GET /transactions Transaction.total.currency"),
    "pending": ("shopify", "admin-graphql-schema/2026-10", "OrderTransactionStatus.PENDING"),
    "pending_sa": ("salla", "docs-operations", "GET /transactions Transaction.status.slug = pending"),
    "topic_enum": ("shopify", "admin-graphql-schema/2026-10", "WebhookSubscriptionTopic"),
    "topic_zid": ("zid", None, "070-docs.zid.sa order.create"),
    "topic": ("shopify", None, "fake-demo-sharrwah ORDER_TRANSACTIONS_CREATE"),
    "session": ("shopify", "payments-apps-graphql-schema/2026-10", "PaymentSession"),
    "parent": ("shopify", "admin-graphql-schema/2026-10", "OrderTransaction.parentTransaction"),
    "currencies": ("salla", "docs-operations", "GET /currencies Currencies"),
    "scope": ("salla", "docs-operations", "GET /transactions scope:offline_access"),
    "payout": ("shopify", "admin-graphql-schema/2026-10", "ShopifyPaymentsPayout"),
    "schedule": ("salla", None, "GET api.salla.dev/admin/v2/store-wallet/wallet/summary $.data.payout_schedule_messages"),
    "schedule_ep": ("salla", None, "GET api.salla.dev/admin/v2/store-wallet/wallet/summary $.data.payout_schedule_messages.epayment"),
}


def example_rows(domain=DOMAIN):
    """{file: [row]}: one filled row per file, each key read from the domain folder's extract files. They show the
    form; whether two platforms' meanings are the same, or what closes an open row, is each row's own reading."""
    ext = {}
    for p in PLATFORMS:
        fp = os.path.join(domain, "extract", p + ".tsv")
        if os.path.isfile(fp):
            head, rows = read_tsv(fp)
            for r in rows:
                d = dict(zip(head, r))
                ext.setdefault((p, d["item"]), []).append(d)
    keys = {}
    for name, (p, src, item) in EXAMPLE_ITEMS.items():
        hits = [d for d in ext.get((p, item), []) if src is None or d["source"] == src]
        if not hits:
            raise LookupError(f"the extract holds no {p} {item}: run method/domain_extract.py first")
        keys[name] = f"{p} {item} <- {hits[0]['key']}"
    blank = {pl: "- | not held" for pl in PLATFORMS}
    base = dict(blank, basis="", meanings="", scope="general", vp_id="", binding_time="", closes_by="", settled_when="")
    ev = lambda *names: " ;; ".join(keys[n] for n in names)
    it = lambda n: EXAMPLE_ITEMS[n][2]
    return {
        "records": [
            dict(base, id="DR-PAY-1", hub="PAY", record="the payment transaction", cap_ids="CM-PAY-002",
                 shopify=f"{it('tx')} | stated in a complete list", salla=f"{it('tx_sa')} | stated in a complete list",
                 basis="role: shopify, salla", meanings="same", evidence=ev("tx", "tx_sa")),
            dict(base, id="DR-PAY-3", hub="PAY", record="the payout", cap_ids="CM-PAY-005",
                 shopify=f"{it('payout')} | stated in a complete list", salla=f"{it('schedule')} | seen in an instance",
                 basis="role: shopify, salla", meanings="same", evidence=ev("payout", "schedule")),
            dict(base, id="DR-EXT-1", hub="EXT", record="the money events", cap_ids="CM-API-008",
                 shopify=f"{it('topic_enum')} | stated in a complete list", zid=f"{it('topic_zid')} | stated on a page",
                 basis="role: shopify, zid", meanings="same", evidence=ev("topic_enum", "topic_zid"))],
        "fields": [dict(base, id="DRF-PAY-1", record="DR-PAY-1", field="the transaction's amount and its currency", kind="money",
                        shape="Shopify: a MoneyBag (shop and presentment amounts); Salla: a number, its currency beside it. "
                              "Salla's amount is described only by its name (\"Total amount.\"), which counts for nothing toward "
                              "the join; its currency's description is its own (tool fix 4)",
                        shopify=f"{it('amount')} | stated in a complete list",
                        salla=f"{it('amount_sa')}; {it('currency_sa')} | stated in a complete list",
                        basis="declared meaning: shopify, salla", meanings="same", evidence=ev("amount", "amount_sa", "currency_sa"))],
        "states": [dict(base, id="DRS-PAY-1", record="DR-PAY-1", state="pending", fired_by="",
                        shopify=f"{it('pending')} | stated in a complete list", salla=f"{it('pending_sa')} | stated in a complete list",
                        basis="role: shopify, salla", meanings="same", evidence=ev("pending", "pending_sa"))],
        "events": [dict(base, id="DRE-EXT-1", record="DR-EXT-1", transition="OrderTransaction.status: SUCCESS", delivery_terms="",
                        shopify=f"{it('topic')} | stated in a complete list",
                        zid="order_transactions/create | absent from a complete list at its commit",
                        evidence=ev("topic", "topic_zid"))],
        "extensions": [dict(base, id="DRX-EXT-1", record="DR-EXT-1", point="a payments app's payment session",
                            reads_or_changes="changes: resolves, rejects or pends the session", authority="the payments app",
                            shopify=f"{it('session')} | stated in a complete list", closes_by="capture",
                            evidence=ev("session"))],
        "settings": [dict(base, id="DRT-PAY-1", record="DR-PAY-1", setting="the store's currencies", setting_scope="store",
                          plan_gate="", salla=f"{it('currencies')} | stated in a complete list", closes_by="capture",
                          evidence=ev("currencies"))],
        "rules": [dict(base, id="DRR-PAY-1", record="DR-PAY-3", rule="the epayment payout schedule, as the answer states it",
                       kind="policy", salla=f"{it('schedule_ep')} | seen in an instance", closes_by="capture",
                       evidence=ev("schedule_ep"))],
        "actors": [dict(base, id="DRA-PAY-1", record="DR-PAY-1", actor="app", action="reads the store's transactions",
                        authority="the scope the operation states", salla=f"{it('scope')} | stated in a complete list",
                        closes_by="capture", evidence=ev("scope"))],
        "qualities": [{"id": "DRQ-PAY-1", "record": "DR-PAY-3", "cap_id": "CM-PAY-005", "platform": "salla",
                       "quality": "payout schedule", "value": it("schedule_ep"), "kind": "bound",
                       "evidence": ev("schedule_ep")}],
        "references": [{"reference": "zid", "axis": "extension locus", "value": "webhooks to an app's URL",
                        "evidence": ev("topic_zid"), "status": "open"}],
    }


def write_example(domain=DOMAIN, to=None):
    rows = example_rows(domain)
    lines = ["# One filled row per file (inspection-DRB.md DRB-4)", "",
             "These rows show the form; each passes `python3 -I method/check_domain.py --part` (tested by "
             "`method/test_domain_check.py`). They are not findings: whether two platforms' meanings are the same, what "
             "closes an open row, and every wording is each row's own reading. Copy the form, not the content. Each row "
             "goes in its record's folder (`parts/<record id>/`); `references.tsv` in the folder of the record it rests "
             "on. A part writes no decision links: no `depends.tsv` (the merge ignores one, with a warning).", "",
             "## The rules the check applies to every row", "",
             "- **A platform cell** is `<the platform's own value> | <how held>`, or `<the platform's own value> | <how "
             "held> | <how realized>` where the platform holds the item another way than as the item itself (the kinds "
             "below; design, section 15). A holder realized through `an extension it names` or `outside the platform` "
             "isn't counted toward `established`. The value holds each of its evidence "
             "items verbatim, as the extract (`extract/<platform>.tsv`, column `item`) or the statements' `cite_key` gives "
             "it. An absent cell's value is the item looked for; its evidence cites a list of `select/complete-lists.tsv`, "
             "which must not name that item.",
             "- **Evidence** is ` ;; `-separated entries `<platform> <item> <- <key>`: the item verbatim, and its key in "
             "the form `method/domain_keys.py` gives (copy it from the extract's `key` column, or a statement's "
             "`cite_key`). Every cell other than `not held` has an entry for its platform.",
             "- **`vp_id`, `binding_time` and `settled_when` stay empty in this run.**",
             "- **`meanings`** is required where two or more platforms hold the item, and refused where fewer do, with one "
             "exception: a platform contradicting itself. One holder whose cell cites two or more of its own keys stating "
             "different values takes `meanings` `conflict`, and the row is `disputed` (within one reference). `same` and "
             "`differ` stay refused below two holders.",
             "- **`basis`** names its platforms, one group per basis: `declared meaning: shopify, salla; role: zid` "
             "(groups separated by `;`, platforms by `,`). Every platform it names holds the item, and wherever two or "
             "more hold it, each holder is in exactly one group. The row is established when one group of `standard`, "
             "`link` or `declared meaning` names two or more holders counted within their role, none of them realized "
             "through an extension or outside the platform, and `meanings` is `same`; inferred when every group is "
             "`role`.",
             "- **Roles** (`roles.tsv`): a row's role is the one listing its record, else its hub. Toward `established` "
             "a holder counts only where it is one of its role's witnesses, or meets the role's exception (WooCommerce "
             "on a platform-operated service's row: every WooCommerce evidence entry from WooPayments, its REST routes "
             "under `/wc/v3/payments`, its plugin's code, its `woopayments-*` onboarding structures, or its own documentation pages on woocommerce.com, by the page's URL). A holder outside "
             "its role keeps its cell and its place in the basis; it just isn't counted.",
             "- **`declared meaning`** needs, for each platform of its group, the holder's own description: its extract "
             "row's (or the source's), or, for an item cited by a statement's `cite_key`, the item itself, a verbatim "
             "phrase of the platform's statement. `quote_check.py` finds it at the source.",
             "- **Quoted text** (in quotation marks) in a platform cell or a rule, beyond the evidence items, must be "
             "found verbatim in a source the row cites (for a cell, its platform's).",
             "- **Nothing from outside the reference platforms** in a row's own text or `notes.md`: not Sharrwah as a "
             "subject, its market, the founder, its decisions, the plan's gates or the subjects' ids (`check_domain.py`, "
             "OUTSIDE). `closes_by` is `capture` or `law`, never a product's choice.",
             "- **Ids** run per hub across all its records: `DRF-PAY-1`, `DRF-PAY-2` … whichever PAY record they are on.",
             "- **`notes.md`**, one per record folder, may name any part's ids; a sentence saying open, unknown, unclear, "
             "undecided or not known names only rows whose status is open.", "",
             "## Every closed column's literal values", ""]
    lists = [("how held (a platform cell's second part)", HOW_HELD),
             ("how realized (a platform cell's optional third part)", REALIZED), ("basis (`<basis>: <platform>, …`, groups `;`-separated)", BASES),
             ("meanings", MEANINGS), ("scope", ["general", "market:<name>"]), ("closes_by", CLOSES_BY),
             ("binding_time (empty in this run)", BINDING_TIMES), ("hubs", list(HUBS))]
    lists += [(f"{f}.{c}", v) for (f, c), v in CLOSED.items()]
    lists += [("references.status", STATUSES)]
    for name, vals in lists:
        lines.append(f"- **{name}:** " + ", ".join(f"`{v}`" for v in vals))
    for f in FILES:
        lines += ["", f"## {f}.tsv", "", "```tsv", "\t".join(COLUMNS[f])]
        lines += ["\t".join(r.get(h, "") for h in COLUMNS[f]) for r in rows[f]]
        lines.append("```")
    path = to or os.path.join(domain, "parts", "_template", "EXAMPLE.md")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    return path


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
