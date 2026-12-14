"""Steps 1 and 2 of the domain's records: what the platforms hold, extracted by script in each platform's own shape.

Usage: python3 -I method/domain_extract.py --skeleton [--platform P]
       python3 -I method/domain_extract.py [--select FILE ...] [--platform P]
       python3 -I method/domain_extract.py --counts
       python3 -I method/domain_extract.py --show RECORD --part-name PART
  --show      prints the extract rows of one part: those of the selection rows of select/RECORD.tsv whose `part` is
              PART, extracted again (hop types included), as TSV. It only prints: no file is written. Any argument
              this tool does not know stops it before anything is read or written (exit 2).
  --skeleton  writes studies/class-model/domain/extract/skeleton/<platform>.tsv: for every surface held, only the
              root types (object types and documents' components), their relations (members whose type is another
              object), the state enums (an enum whose own name, or the name of a member it types, holds "status" or
              "state": a rule on the platform's own names, never a record's), the topics and the scopes.
  (default)   writes studies/class-model/domain/extract/<platform>.tsv: every member of what the selection files name
              (studies/class-model/domain/select/*.tsv, or --select FILE), surface by surface. A selection file names
              identifiers, each with where it is named (`named_in`); a later record's selection is added beside it.
  --counts    checks the extraction counts against the sources' own and exits 1 on a difference.
The design is studies/class-model/briefs/DR-domain-design.md, sections 3 and 4 (steps 1 and 2).

Each row: platform, surface, source, item, type, description, key. `description` is the platform's own words (an
instance's, an example of the value as seen), escaped as domain_keys.esc() says; `key` is in the repository's citation
form (domain_keys.py). Sources, by surface:
  Shopify      the GraphQL schemas observed-sh holds (items.jsonl: one row per type, with its fields, input fields
               and enum values; keyed by the row's `at` and --in /fields/<i>); the order-journey and other webhook
               deliveries (payloads.jsonl, keyed by `at` and --in the pointer); the topic and scope lists.
  Salla        docs-operations' OpenAPI documents (each operation, its scopes and every property of its components,
               keyed by line and pointer); docs-dataschemas' definitions, counted as a cross-check only; its runs'
               answers (responses/NNNN.json); the kyc-schema answer; app-webhook-deliveries; the event, scope and
               permission lists.
  Zid          the OpenAPI documents in this repository's evidence/product-class/runs/*/items/*docs.zid.sa/raw.txt
               (the ```yaml block, keyed by its lines and a pointer into it, at the commit that last changed the page);
               its runs' answers; its webhooks page's event tables; its permissions.
  OpenAPI      (Salla and Zid) each operation's own request body and responses where they declare a schema in place,
               outside components/schemas, as `<op> request` and `<op> response:<code>`, every property inside.
  WooCommerce  the release 11.2.1: each Version3 controller's get_item_schema, read as a literal PHP array, following
               parent::get_item_schema() and the assignments and unsets made on it; the literal functions its enums
               call; the topic-to-hooks map; the core capabilities; the tables of WC_Install::get_schema; the test
               store's answers.
  BigCommerce  its runs' answers, and its payment-gateways list.
Readers beyond money's (the selections of 13 December for the seven other records):
  topic        one named topic of a held event list, no delivery held: each list's own entry that names it as written
               (Shopify's cli-webhook-topics, Salla's event lists, Zid's webhooks page, WooCommerce's topic-to-hook map
               with the hooks of the topic), keyed into the list it comes from.
  page         a held page of this repository's runs (a BigCommerce reference page by its path under
               docs.bigcommerce.com/developer/api-reference/, a Zid page with no OpenAPI block by its address): its
               headings, field bullets, table rows and operation lines (domain_keys.page_items), each keyed to its line
               or lines (L<n>, L<n>-L<m>) at the commit that last changed the capture.
  list         each list by its own structure (its meta.json `view` and contract): Shopify's admin-roles,
               admin-role-permissions, admin-assignable-permissions, collaborator-access-permissions (the choices, and
               the labels with the choice each holds), billing-plans, dev-store-plans, admin-settings-nav (with its
               children), return-reasons, tracking-carriers, inventory-adjustment-reasons, bulk-editor-columns (each
               column under its heading), app-install-consent (each heading with the text after it),
               account-organization (each link), plan-feature-set (each section and feature as first seen),
               product-taxonomy (its verticals, and each release file's JSON paths as first seen), and the answers of shop-request-details, admin-api-state and
               webhook-subscription-answers (JSON paths as first seen, spelled from each row's `at`); Salla's
               com-plans-comparison; Zid's store-plan-policies; WooCommerce's options table (woocommerce/options, by
               line); BigCommerce's payment-gateways, contracting-entities, plan-comparison and settings-list.
  function     a literal function (as before), and a class's static method a name alone names: create_roles' add_role
               calls (each role and each capability it grants) and add_cap calls (the role and what it adds).
  store-api    `cart`: the Store API's cart routes (src/StoreApi/Routes/V1/Cart*.php: each path, its endpoints' methods
               and args) and the schema classes they and their constructors name, by get_properties, as far as literal.
An identifier no reader reads, or whose reader finds nothing, is printed `not read: <platform> <reader> <identifier>` on
stderr (--show and the default mode).
Compact readers (13 December: a reading agent reads a part's rows, and some parts were too large to read well). None
loses an item: every value stays reachable by its row, or by the row's key, which domain_keys.check_key resolves, and a
value cited inside a row is checked against the row's key (check_domain.py's evidence check):
  path         a selection row may name part of an answer or of an OpenAPI page: `<source> within <path>`, with any
               number of ` except <path>` (split_ident): an answer's JSON path (`$.user`) or an OpenAPI item's path after
               its operation (`response:200.user`); only the rows at or under `within`, none at or under `except`; an
               OpenAPI page keeps its operation, its scopes and every component a kept row names by `$ref`. Another row
               naming the source whole gives it whole.
  entries      Salla's features (ENTRY_MAPS): one row per feature, its value whole (its state, its plans and countries).
  options      an `options` map (a member of that name holding an object of scalars): one row per map, at its own key,
               typed `object (<n> entries)`.
  aliases      a batched GraphQL answer (Shopify's webhook-subscription-answers: one field asked under many aliases, read
               from the query file the view's row names): one row per alias, its answer at its own key; each path under
               the aliases once, at the first alias, its description the example and the aliases it came under.
  permissions  Shopify's admin-role-permissions one row per role (its permissions by access level, keyed at the role in
               its answer); the admin permission tree one row per category (keyed by its lines); the Dev Dashboard's
               scopes one row (the list the dialog shows); each entry cited at its row's key.
  enums        an enum whose values state no meaning of their own: one row, `<type> enum (<n>): v1 | v2 | …` (GraphQL:
               `ENUM (<n>): …`), its values in their order; an enum whose values state a meaning keeps a row per value,
               so each value's own words stay quotable at its own key (a declared meaning). A value is cited at the
               enum's row as `<item> = <value>` (GraphQL `<Enum>.<VALUE>`). The skeleton keeps a row per value.
  account-organization  Shopify's account navigation, above its stores: each link with its address.
Instances and deliveries give one row per endpoint (or topic) and JSON path, as first seen: its type as seen, an
example, and the file and pointer. An instance is not a list: absence from an answer is not absence from the platform.
"""
import bisect, collections, csv, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import domain_keys as K
from schema_type import type_name

ROOT = K.ROOT
DOMAIN = os.path.join(ROOT, "studies/class-model/domain")
SH, SA, OPC, WOO = (K.REPOS[r] for r in ("observed-sh", "observed-sa", "other-product-class", "woocommerce-11.2.1"))
EVID = "evidence/product-class/runs"
COLS = ["platform", "surface", "source", "item", "type", "description", "key"]
PLATFORMS = ["shopify", "salla", "zid", "woocommerce", "bigcommerce"]
STATE = re.compile(r"status|state", re.I)
csv.field_size_limit(10**9)

# The schema folders the skeleton reads: the admin API at the folder the design names (section 13: 2026-10, the capture
# of 30 September), and each other schema's default folder (index/structures.tsv).
SH_ADMIN = "structures/shopify/admin-graphql-schema/2026-10"
SH_SCHEMA_SURFACE = {"admin-graphql-schema": "merchant API", "payments-apps-graphql-schema": "extension API",
                     "functions-graphql-schema": "extension API", "customer-account-graphql-schema": "storefront",
                     "storefront-graphql-schema": "storefront"}


def row(platform, surface, source, item, typ, desc, key):
    return [platform, surface, source, item, typ or "", desc if desc is not None else "", key]


# --- Shopify: GraphQL views -----------------------------------------------------------------------------------------

def gql_types(folder):
    """[(line object)] of a schema view, in the view's order."""
    with open(os.path.join(SH, folder, "items.jsonl"), encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def base(t):
    while t and t.get("ofType"):
        t = t["ofType"]
    return (t or {}).get("name")


def unwrap(name, types):
    """A connection or an edge stands for its node type (the design, step 3)."""
    t = types.get(name)
    for _ in range(2):
        if not t or t["kind"] != "OBJECT" or not re.search(r"(Connection|Edge)$", t["name"]):
            break
        fs = {f["name"]: f for f in t.get("fields") or []}
        nxt = base((fs.get("nodes") or fs.get("node") or fs.get("edges") or {}).get("type"))
        if not nxt:
            break
        name, t = nxt, types.get(nxt)
    return name


def gql_reach(types, roots, hops):
    """The roots and every type their members reach in `hops` steps, connections and edges unwrapped."""
    sel, frontier = set(roots), set(roots)
    for _ in range(hops):
        nxt = set()
        for n in frontier:
            t = types.get(n) or {}
            for f in (t.get("fields") or []) + (t.get("inputFields") or []):
                b = unwrap(base(f.get("type")), types)
                if b in types and types[b]["kind"] != "SCALAR":
                    nxt.add(b)
            for p in t.get("possibleTypes") or []:
                nxt.add(p["name"])
        frontier = nxt - sel
        sel |= nxt
    return sel


def gql_rows(platform, surface, folder, names=None, skeleton=False):
    """Rows of a schema view: each type, and each field, input field and enum value, as the view holds them."""
    rows_ = gql_types(folder)
    types = {t["name"]: t for t in rows_}
    path = f"{folder}/items.jsonl"
    src = folder.split("structures/shopify/", 1)[1]
    state_enums = {n for n, t in types.items() if t["kind"] == "ENUM" and STATE.search(n)}
    if skeleton:
        for t in rows_:
            for f in t.get("fields") or []:
                b = base(f.get("type"))
                if b in types and types[b]["kind"] == "ENUM" and STATE.search(f["name"]):
                    state_enums.add(b)
        query = json.loads(open(os.path.join(SH, folder, "schema.jsonl"), encoding="utf-8").readline()).get("queryType") or {}
        qfields = {unwrap(base(f.get("type")), types) for f in (types.get(query.get("name")) or {}).get("fields") or []}
    out = []
    for t in rows_:
        n = t["name"]
        if names is not None and n not in names:
            continue
        if skeleton and n.startswith("__"):     # introspection's own types: in the full rows, not the skeleton
            continue
        if skeleton and not (t["kind"] in ("OBJECT", "INTERFACE", "UNION") or n in state_enums):
            continue
        tkind = t["kind"] + (" (QueryRoot)" if skeleton and n in qfields else "")
        whole = (not skeleton and t["kind"] == "ENUM" and t.get("enumValues")
                 and not any(f.get("description") for f in t["enumValues"]))
        if whole:                     # an enum none of whose values states a meaning: one row, its values in order
            tkind += f" ({len(t['enumValues'])}): " + " | ".join(
                f["name"] + (" (deprecated)" if f.get("isDeprecated") else "") for f in t["enumValues"])
        out.append(row(platform, surface, src, n, tkind, t.get("description"),
                       K.key("observed-sh", path, t["at"], sha=K.json_sha(t))))
        for member in ("fields", "inputFields", "enumValues"):
            if whole and member == "enumValues":
                continue
            for i, f in enumerate(t.get(member) or []):
                if skeleton and member != "enumValues":
                    b = unwrap(base(f.get("type")), types)
                    if not (b in types and types[b]["kind"] in ("OBJECT", "INTERFACE", "UNION")) and b not in state_enums:
                        continue
                if skeleton and member == "enumValues" and n not in state_enums:
                    continue
                typ = type_name(f.get("type")) if member != "enumValues" else "enum value"
                if f.get("isDeprecated"):
                    typ += " (deprecated)"
                out.append(row(platform, surface, src, f"{n}.{f['name']}", typ, f.get("description"),
                               K.key("observed-sh", path, t["at"], inside=f"/{member}/{i}", sha=K.json_sha(f))))
    return out


def sh_default_schema_folders():
    """One folder per schema structure: the version the design names for the admin API (2026-10, the capture of 30
    September), and for each other schema its own 2026-10 folder among those index/structures.tsv marks default, else
    its latest dated version."""
    groups = collections.defaultdict(list)
    with open(os.path.join(SH, "index/structures.tsv"), encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            sid = r["structure"].split("/")[1]
            if sid in SH_SCHEMA_SURFACE and r["default"] == "yes" and sid != "admin-graphql-schema":
                groups[(sid, r["structure"])].append(r)
    for (sid, _), rs in sorted(groups.items()):
        pick = [r for r in rs if r["label"] == "2026-10"] or sorted(
            [r for r in rs if re.match(r"^\d{4}-\d{2}$", r["label"])], key=lambda r: r["label"])[-1:] or rs[:1]
        yield SH_SCHEMA_SURFACE[sid], pick[0]["folder"]
    yield "merchant API", SH_ADMIN


# --- Shopify: lists and deliveries -----------------------------------------------------------------------------------

def view_list_rows(platform, surface, repo, folder, name_of, typ, desc_of=lambda r: "", file="items.jsonl"):
    """One row per entry of a list a structure view holds, keyed by its `at` (observed-sh) or its line (the others).
    name_of(row) yields (name, description), or (name, description, type, inside): the entry's own type, and the place
    inside the row it is cited at (--in), where it is one member of the row."""
    root = K.REPOS[repo]
    path = f"{folder}/{file}"
    out = []
    view = repo == "observed-sh" and K.view_rows(path)
    with open(os.path.join(root, path), encoding="utf-8") as f:
        for i, l in enumerate(x for x in f if x.strip()):
            r = json.loads(l)
            for e in name_of(r):
                name, desc = e[0], e[1]
                t = (e[2] if len(e) > 2 and e[2] else typ)
                inside = e[3] if len(e) > 3 and e[3] else None
                sha = K.json_sha(K.pointer(r, inside) if inside else r)
                k = K.key(repo, path, r["at"] if view else f"/{i}", inside=inside, sha=sha)
                out.append(row(platform, surface, folder.split("structures/", 1)[-1], f"{os.path.basename(folder)} {name}",
                               t, desc if desc else desc_of(r), k))
    return out


def view_instance_rows(platform, surface, folder, file, seen=None):
    """An observed-sh view file read as an instance (an answer's members, a release file's rows): one row per JSON path,
    as first seen, spelled from each row's `at` (its place in its source: `<file>#<pointer>` or `<pointer>`) and the
    member's place inside the row; the endpoint is `<label>/<file>`. A JSON file that is no view's (a structure's copy
    of an answer) is read whole, by its pointers."""
    path = f"{folder}/{file}"
    label = os.path.basename(folder)
    endpoint = f"{label}/{file}"
    src = folder.split("structures/shopify/", 1)[-1]
    seen = set() if seen is None else seen
    out = []
    if not file.endswith(".jsonl"):
        doc = json.load(open(os.path.join(SH, path), encoding="utf-8"))
        return instance_rows(platform, surface, src, endpoint, doc,
                             lambda p, v: K.key("observed-sh", path, p, sha=K.json_sha(v)), seen, exclude={""})
    for l in open(os.path.join(SH, path), encoding="utf-8"):
        if not l.strip():
            continue
        r = json.loads(l)
        at = r["at"]
        base = at.split("#", 1)[1] if "#" in at else (at if at.startswith("/") else "")
        out += instance_rows(platform, surface, src, endpoint, r,
                             lambda p, v, at=at: K.key("observed-sh", path, at, inside=p or None, sha=K.json_sha(v)),
                             seen, exclude={"/at"}, prefix=base)
    return out


def sh_default_folder(structure):
    """The default folder of an observed-sh structure, the latest captured where several are default."""
    with open(os.path.join(SH, "index/structures.tsv"), encoding="utf-8", newline="") as f:
        rs = [r for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
              if r["structure"] == structure and r["default"] == "yes"]
    return sorted(rs, key=lambda r: r["captured"])[-1]["folder"]


def sh_permission_tree():
    return view_list_rows("shopify", "permission list", "observed-sh", sh_default_folder("shopify/admin-permission-tree"),
                          lambda r: [(r["id"], r.get("title"))], "permission")


def sh_permission_tree_lists():
    """The admin's permission tree as lists: one row per category, its permissions in the tree's order (each id with
    its title), keyed by the run of the tree's lines (items.jsonl, L<a>-L<b>) that hold them, so every permission is
    cited at its category's key."""
    folder = sh_default_folder("shopify/admin-permission-tree")
    path = f"{folder}/items.jsonl"
    lines = K.text_lines(open(os.path.join(SH, path), "rb").read())
    groups = []                                  # [category, first line, last line, [(id, title)]]
    for n, l in enumerate(lines, start=1):
        if not l.strip():
            continue
        r = json.loads(l)
        if not groups or groups[-1][0] != r.get("category"):
            groups.append([r.get("category"), n, n, []])
        groups[-1][2] = n
        groups[-1][3].append((r["id"], r.get("title") or ""))
    out = []
    for cat, a, b, perms in groups:
        loc = f"L{a}" + (f"-L{b}" if b != a else "")
        out.append(row("shopify", "permission list", folder.split("structures/", 1)[1], f"{os.path.basename(folder)} {cat}",
                       f"permission category ({len(perms)} permissions)",
                       ", ".join(f"{i} ({t})" if t else i for i, t in perms),
                       K.key("observed-sh", path, loc, sha=K.lines_sha("\n".join(lines[a - 1:b])))))
    return out


SCOPES_LIST = "structures/shopify/dev-dashboard-scopes/dev-dashboard@select-scopes"


def sh_scopes_list():
    """The Dev Dashboard's scopes as a list: one row, the list the dialog shows (its lists.jsonl row, `Available
    scopes`), its scopes in the page's order, keyed at the list's `at`, so every scope is cited at the list's key."""
    path = f"{SCOPES_LIST}/lists.jsonl"
    scopes = [r[3].split(" ", 1)[1] for r in sh_scopes()]
    out = []
    for l in open(os.path.join(SH, path), encoding="utf-8"):
        if not l.strip():
            continue
        r = json.loads(l)
        name = (r.get("attributes") or {}).get("aria-label") or r["at"]
        held = [x for x in scopes if re.search(r"(?<![\w.-])" + re.escape(x) + r"(?![\w-])", r.get("textContent") or "")]
        out.append(row("shopify", "permission list", SCOPES_LIST.split("structures/", 1)[1],
                       f"{os.path.basename(SCOPES_LIST)} {name}", f"scope list ({len(held)} scopes)", ", ".join(held),
                       K.key("observed-sh", path, r["at"], sha=K.json_sha(r))))
    return out


def sh_business_entity_types():
    return view_list_rows("shopify", "admin answer", "observed-sh", "structures/shopify/business-entity-types/fake-demo-sharrwah@types",
                          lambda r: [(r["attributes"]["data-listbox-option-value"], r["attributes"].get("aria-label"))]
                          if (r.get("attributes") or {}).get("data-listbox-option-value") else [], "business entity type")


def bc_contracting():
    return view_list_rows("bigcommerce", "docs", "other-product-class", "bigcommerce/structures/contracting-entities",
                          lambda r: [(r.get("Country of Residence of Merchant"), r.get("Commerce Entity"))], "contracting entity")


def sh_topics():
    out = gql_rows("shopify", "merchant API", SH_ADMIN, names={"WebhookSubscriptionTopic"})
    out += view_list_rows("shopify", "event list", "observed-sh", "structures/shopify/admin-webhook-topics/fake-demo-sharrwah",
                          lambda r: [(r["topic"], r.get("description"))], "topic")
    out += view_list_rows("shopify", "event list", "observed-sh", "structures/shopify/cli-webhook-topics/app-webhook-trigger@2026-10",
                          lambda r: [(r["text"], "")], "topic")
    return out


SCOPE = re.compile(r"^(?:[a-z]+_)?(?:read|write)_[a-z_]+$")


def sh_scopes():
    return view_list_rows("shopify", "permission list", "observed-sh", "structures/shopify/dev-dashboard-scopes/dev-dashboard@select-scopes",
                          lambda r: [(r["data"], "")] if SCOPE.match(r.get("data") or "") else [], "scope")


# --- Lists a selection names by its structure (`list` rows), each read by its own structure --------------------------

def compact(v):
    return json.dumps(v, ensure_ascii=False, separators=(",", ":"))


def dom_text(t):
    """A DOM element's textContent as a reader sees it (observed-sh docs/READING.md, Structures: the readable form)."""
    return " ".join((t or "").split())


def sh_list_folders(ident):
    """The observed-sh folders a `list` identifier names: `<structure>/<label>`, or `<structure>` (every label; for
    business-entity-types, money's row, the types folder)."""
    struct, _, label = ident.partition("/")
    if not label and struct == "business-entity-types":
        label = "fake-demo-sharrwah@types"
    base = os.path.join(SH, "structures/shopify", struct)
    labels = [label] if label else sorted(os.listdir(base)) if os.path.isdir(base) else []
    return [f"structures/shopify/{struct}/{x}" for x in labels if os.path.isdir(os.path.join(base, x))]


def sh_list_rows(struct, folder):
    """The rows of one Shopify list folder, each by its structure's own shape (its meta.json `view` and contract)."""
    S, L = "shopify", "admin answer"
    v = lambda name_of, typ, file="items.jsonl", surface=L: view_list_rows(S, surface, "observed-sh", folder, name_of, typ,
                                                                         file=file)
    attr = lambda r, a: (r.get("attributes") or {}).get(a)
    if struct == "business-entity-types":
        return v(lambda r: [(attr(r, "data-listbox-option-value"), attr(r, "aria-label"))]
                 if attr(r, "data-listbox-option-value") else [], "business entity type")
    if struct == "admin-roles":                 # data.organization.accessRoles.nodes: each AccessRole
        return v(lambda r: [(r["name"], r.get("description") or "", f"access role ({r.get('category')}, {r.get('roleType')})")],
                 "access role", surface="permission list")
    if struct == "admin-role-permissions":
        # data.organization.accessRole.permissions, one answer per role: one row per role, its permissions in the
        # answer's order, grouped by access level, keyed at the role in its answer (source.<n>.json), so each
        # permission is cited at its role's key
        files = []
        for l in open(os.path.join(SH, folder, "items.jsonl"), encoding="utf-8"):
            if l.strip():
                f_ = json.loads(l)["at"].split("#", 1)[0]
                if f_ not in files:
                    files.append(f_)
        out = []
        for f_ in files:
            role = json.load(open(os.path.join(SH, folder, f_), encoding="utf-8"))["data"]["organization"]["accessRole"]
            by = collections.OrderedDict()
            for x in role.get("permissions") or []:
                by.setdefault(x.get("accessLevel"), []).append(x["handle"])
            out.append(row(S, "permission list", folder.split("structures/", 1)[1], f"{os.path.basename(folder)} {role['name']}",
                           f"role permissions ({len(role.get('permissions') or [])}; {role.get('category')}, {role.get('roleType')})",
                           "; ".join(f"{lv} ({len(hs)}): {', '.join(hs)}" for lv, hs in by.items()),
                           K.key("observed-sh", f"{folder}/{f_}", "/data/organization/accessRole", sha=K.json_sha(role))))
        return out
    if struct == "account-organization":
        # the Shopify account's navigation, above its stores and organizations: each link (its text, its address as
        # its description) and button, and with them the text outside them, in the page's order
        def nav(r):
            if r.get("localName"):
                t = dom_text(r.get("textContent"))
                kind = "link" if r["localName"] == "a" else "button"
                return [(t, attr(r, "href") or "", kind)] if t else []
            t = dom_text(r.get("data"))
            return [(t, "", "text")] if t else []
        return v(nav, "link", surface="account page")
    if struct == "admin-assignable-permissions":
        return v(lambda r: [(r["value"], "")], "assignable permission", surface="permission list")
    if struct == "collaborator-access-permissions":
        # the page's choices: each section's header (its section id, the text it shows) and each permission's input
        # (its value); and, from labels.jsonl, each label, with the value of the choice it holds (its element contains it)
        items = [json.loads(l) for l in open(os.path.join(SH, folder, "items.jsonl"), encoding="utf-8") if l.strip()]

        def choice(r):
            if r["localName"] == "button" and attr(r, "data-section-id"):
                return [(attr(r, "data-section-id"), dom_text(r.get("textContent")), "permission section")]
            if r["localName"] == "input" and attr(r, "value"):
                return [(attr(r, "value"), "", f"collaborator permission (section {attr(r, 'data-section-id')}, "
                                               f"parent {attr(r, 'data-parent-id') or '-'})")]
            return []

        def label(r):
            held = [attr(x, "value") or attr(x, "data-node-id") for x in items
                    if x["localName"] == "input" and x["at"].startswith(r["at"] + "/")]
            return [(dom_text(r.get("textContent")), "", f"label of {held[0]}" if len(held) == 1 else "label")] \
                if dom_text(r.get("textContent")) else []
        return v(choice, "collaborator permission", surface="permission list") + \
            v(label, "label", file="labels.jsonl", surface="permission list")
    if struct in ("shop-request-details", "admin-api-state", "webhook-subscription-answers"):
        # answers: data.shop's plan, resourceLimits, entitlements and features (a view whose rows are read from the
        # answers); a capture's answer files copied under answers/ (the view lists them): their JSON paths, as first seen
        if struct == "shop-request-details":
            return view_instance_rows(S, L, folder, "items.jsonl")
        out, seen = [], set()
        queries = {}                             # each answer copy's query file, as the view's row names it
        if os.path.isfile(os.path.join(SH, folder, "items.jsonl")):
            for l in open(os.path.join(SH, folder, "items.jsonl"), encoding="utf-8"):
                if l.strip():
                    r = json.loads(l)
                    if r.get("copy") and r.get("--query-file"):
                        queries[r["copy"]] = r["--query-file"]
        for fp in sorted(glob.glob(os.path.join(SH, folder, "answers", "**", "*.json"), recursive=True)):
            file = os.path.relpath(fp, os.path.join(SH, folder))
            qf = queries.get(file)
            got = None
            if qf and os.path.isfile(os.path.join(SH, qf)):
                path = f"{folder}/{file}"
                got = aliased_rows(S, L, folder.split("structures/shopify/", 1)[-1], f"{os.path.basename(folder)}/{file}",
                                   json.load(open(fp, encoding="utf-8")),
                                   lambda p, v, path=path: K.key("observed-sh", path, p, sha=K.json_sha(v)),
                                   gql_aliases(open(os.path.join(SH, qf), encoding="utf-8").read()))
            out += got if got is not None else view_instance_rows(S, L, folder, file, seen)
        return out
    if struct == "plan-feature-set":
        # each section and each feature as first seen: the same section or feature (all its members alike) answered
        # again is not repeated; a feature's type names its section, by the section the answer holds it under
        secs, out, seen = {}, [], set()
        for l in open(os.path.join(SH, folder, "sections.jsonl"), encoding="utf-8"):
            r = json.loads(l)
            secs[r["at"]] = r.get("title")

        def first(r, ident):
            k = compact({a: b for a, b in r.items() if a != "at"})
            if k in seen:
                return False
            seen.add(k)
            return True

        out += v(lambda r: [(r["featureCategory"], r.get("title"), "plan feature section")] if first(r, 0) else [],
                 "plan feature section", file="sections.jsonl", surface="plan list")
        out += v(lambda r: [(r["type"], compact({a: r.get(a) for a in ("summary", "description", "values",
                                                                        "requiresShopifyPayments")}),
                             f"plan feature ({secs.get(r['at'].rsplit('/features/', 1)[0], '?')})")]
                 if first(r, 1) else [], "plan feature", file="features.jsonl", surface="plan list")
        return out
    if struct == "billing-plans":
        return v(lambda r: [(r["plan"]["name"], compact(r["plan"]), "billing plan")], "billing plan", surface="plan list")
    if struct in ("dev-store-plans", "return-reasons", "inventory-adjustment-reasons"):
        typ = {"dev-store-plans": "plan option", "return-reasons": "return reason",
               "inventory-adjustment-reasons": "adjustment reason"}[struct]
        return v(lambda r: [(attr(r, "value"), dom_text(r.get("textContent")))] if attr(r, "value") else [], typ,
                 surface="admin page")
    if struct == "tracking-carriers":
        return v(lambda r: [(attr(r, "data-listbox-option-value"), attr(r, "aria-label"))]
                 if attr(r, "data-listbox-option-value") else [], "tracking carrier", surface="admin page")
    if struct == "admin-settings-nav":           # data.shop.navigationSettings, each with its children
        return v(lambda r: [(r["id"], r.get("title"), f"settings section ({r.get('scope')})")] +
                 [(c["id"], c.get("title"), f"settings section ({c.get('scope')}, under {r['id']})", f"/children/{j}")
                  for j, c in enumerate(r.get("children") or [])], "settings section")
    if struct == "bulk-editor-columns":          # headings, then the columns' checkboxes under each, in page order
        cur = [""]

        def col(r):
            if r["localName"] == "s-internal-heading":
                cur[0] = dom_text(r.get("textContent"))
                return [(cur[0], "", "column group")]
            name = attr(r, "label") or dom_text(r.get("textContent"))
            return [(name, "", f"column ({cur[0]})" + (" (disabled)" if attr(r, "disabled") is not None else ""))] if name else []
        return v(col, "column", surface="admin page")
    if struct == "app-install-consent":         # the install dialog's snapshot: each heading, with the text after it
        def heads(r):
            out, items = [], []

            def flat(x):
                if isinstance(x, list):
                    for y in x:
                        flat(y)
                elif isinstance(x, dict):
                    if set(x) == {"text"}:
                        items.append(x)
                    else:
                        for k_, y in x.items():
                            if k_ != "at":
                                flat(y)
                else:
                    items.append(x)
            flat(r)
            for j, x in enumerate(items):
                m = re.match(r'^heading "(.*)" \[level=(\d+)\]$', x) if isinstance(x, str) else None
                if m:
                    nxt = items[j + 1] if j + 1 < len(items) else None
                    out.append((m.group(1), nxt["text"] if isinstance(nxt, dict) else "", f"heading (level {m.group(2)})"))
            return out
        return v(heads, "heading", surface="admin page")
    if struct == "product-taxonomy":
        # the verticals, each as an entry; every other release file by its JSON paths as first seen (the taxonomy's
        # shape: 64,292 categories, 12,334 attributes and their values are the release's own instances)
        out = v(lambda r: [(r["name"], r.get("prefix"))], "vertical", file="verticals.jsonl", surface="taxonomy")
        meta = json.load(open(os.path.join(SH, folder, "meta.json"), encoding="utf-8"))
        seen = set()
        for f in sorted(meta["view"]["rows"]):
            if f != "verticals.jsonl":
                out += view_instance_rows(S, "taxonomy", folder, f, seen if f.startswith("categories/") else None)
        return out
    return None


def salla_list_rows(ident):
    if ident == "com-plans-comparison":          # salla.com's plan table: each group, and each feature with its marks
        out = []
        for d in sorted(glob.glob(os.path.join(SA, "structures/salla/com-plans-comparison/*/items.jsonl"))):
            out += view_list_rows("salla", "plan list", "observed-sa", os.path.relpath(os.path.dirname(d), SA),
                                  lambda r: [(r["text"], compact(r.get("marks") or {}) if r.get("marks") else "",
                                              "plan feature group" if r.get("kind") == "group" else f"plan feature ({r.get('group')})")],
                                  "plan feature")
        return out
    return None


def zid_list_rows(ident):
    if ident == "zid/store-plan-policies":       # policies_v2 keyed by policy key, with `policies`' boolean
        return view_list_rows("zid", "plan list", "other-product-class", "zid/structures/store-plan-policies",
                              lambda r: [(r["key"], compact({a: r.get(a) for a in ("config", "available_in", "policies")}),
                                          "plan policy (" + ("enabled" if r.get("enabled") else "not enabled") + ")")],
                              "plan policy")
    return None


def woo_options():
    """The register's woocommerce/options: the options table as held (a TSV: option_name, autoload, option_value), one
    row per option, keyed by its line."""
    rel = "woocommerce/raw/runs/20261029T023745Z-db-after-country-change/options.tsv"
    data = open(os.path.join(OPC, rel), "rb").read()
    ls = K.text_lines(data)
    head = ls[0].split("\t")
    out = []
    label = os.path.basename(os.path.dirname(rel))
    for n, l in enumerate(ls[1:], start=2):
        cells = dict(zip(head, l.split("\t")))
        if not cells.get("option_name"):
            continue
        val = cells.get("option_value", "")
        out.append(row("woocommerce", "database", rel.split("/raw/runs/", 1)[1], f"{label} {cells['option_name']}",
                       f"option (autoload {cells.get('autoload')})", val if len(val) <= 200 else val[:199] + "…",
                       K.key("other-product-class", rel, f"L{n}", sha=K.lines_sha(l))))
    return out


def woo_list_rows(ident):
    return woo_options() if ident == "woocommerce/options" else None


def bc_list_rows(ident):
    if ident == "payment-gateways":
        return bc_gateways()
    if ident == "contracting-entities":
        return bc_contracting()
    if ident == "plan-comparison":               # the plan table: each feature with each plan's cell
        return view_list_rows("bigcommerce", "plan list", "other-product-class", "bigcommerce/structures/plan-comparison",
                              lambda r: [(r["feature"], compact({a: b for a, b in r.items() if a != "feature"}))],
                              "plan feature")
    if ident == "settings-list":                 # the control panel's settings: each section in its group
        return view_list_rows("bigcommerce", "control panel", "other-product-class", "bigcommerce/structures/settings-list",
                              lambda r: [(r["section"], r.get("description"), f"settings section ({r.get('group')})")],
                              "settings section")
    return None


def list_rows(platform, ident):
    """The rows of a `list` identifier, or None where no reader reads it."""
    if platform == "shopify":
        folders = sh_list_folders(ident)
        out = None
        for f in folders:
            got = sh_list_rows(ident.split("/", 1)[0], f)
            if got is not None:
                out = (out or []) + got
        return out
    return {"salla": salla_list_rows, "zid": zid_list_rows, "woocommerce": woo_list_rows,
            "bigcommerce": bc_list_rows}.get(platform, lambda i: None)(ident)


# --- Topics a selection names one by one (`topic` rows: no delivery held) ---------------------------------------------

def topic_rows(platform, topics):
    """The rows of the platform's event lists that name one of the topics, as written: each list's own entry, keyed
    into the list it comes from (a WooCommerce topic with the hooks that fire it)."""
    rows_ = {"shopify": lambda: [r for r in sh_topics() if r[2] != "admin-graphql-schema/2026-10"],
             "salla": salla_topics, "zid": zid_topics, "woocommerce": woo_topics}.get(platform, lambda: [])()
    return [r for r in rows_ if r[3].split(" ", 1)[1].split(" = ", 1)[0] in topics]


# --- Pages held as Markdown in this repository's runs (`page` rows) ---------------------------------------------------

_page_index = {}


def page_dirs(platform, ident):
    """The captures of a page this repository holds (evidence/product-class/runs/*/manifest.tsv), by the address a
    selection names: a BigCommerce reference page by its path under docs.bigcommerce.com/developer/api-reference/, any
    other by its full address. Two captures with the same bytes are one."""
    if not _page_index:
        for mf in sorted(glob.glob(os.path.join(ROOT, EVID, "*/manifest.tsv"))):
            with open(mf, encoding="utf-8", newline="") as f:
                for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
                    if r.get("result") == "captured" and r.get("primary_file"):
                        _page_index.setdefault(r["url"], []).append(
                            os.path.relpath(os.path.join(os.path.dirname(mf), r["dir"], r["primary_file"]), ROOT))
    url = f"https://docs.bigcommerce.com/developer/api-reference/{ident}" if platform == "bigcommerce" else ident
    out, shas = [], set()
    for rel in _page_index.get(url, []):
        sha = K.lines_sha(open(os.path.join(ROOT, rel), encoding="utf-8", errors="replace").read())
        if sha not in shas:
            shas.add(sha)
            out.append(rel)
    return out


def page_rows(platform, ident):
    """A page's items by its structure (domain_keys.page_items: its headings, field bullets, table rows and operation
    lines), each keyed to its line or lines at the commit that last changed the capture."""
    out = []
    for rel in page_dirs(platform, ident):
        data = open(os.path.join(ROOT, rel), "rb").read()
        lines = K.text_lines(data)
        label = rel.split("/items/", 1)[1].split("/", 1)[0]
        src = f"{ident.rsplit('://', 1)[-1]} ({rel.split(EVID + '/', 1)[1].rsplit('/', 1)[0]})"
        for x in K.page_items(lines):
            loc = f"L{x['a']}" + (f"-L{x['b']}" if x["b"] != x["a"] else "")
            out.append(row(platform, "docs", src, f"{label} {' > '.join(x['trail'])}", x["type"], x["description"],
                           K.key("sharrwah-knowledge-map", rel, loc, sha=K.lines_sha("\n".join(lines[x['a'] - 1:x['b']])))))
    return out


def json_walk(v, p=""):
    yield p, v
    if isinstance(v, dict):
        for k, x in v.items():
            yield from json_walk(x, p + K.ptr(k))
    elif isinstance(v, list):
        for i, x in enumerate(v):
            yield from json_walk(x, p + K.ptr(i))


def is_options_map(p, v):
    """An `options` map: a member named `options` whose value is an object of scalars (WooCommerce's settings' choices,
    `{"AF": "Afghanistan", …}`). A rule on the platform's own member name and the value's shape, never a record's."""
    return (p.rsplit("/", 1)[-1] == "options" and isinstance(v, dict) and bool(v)
            and all(not isinstance(x, (dict, list)) for x in v.values()))


# Answers whose maps hold one entry per thing the platform lists, read as a list (one row per entry, its value whole):
# {endpoint: {the map's JSON path}}. Salla's features: one row per feature, with its name, its state (enabled,
# released), its gate (plans, countries) and its type, as the answer states them.
ENTRY_MAPS = {"GET api.salla.dev/admin/v2/user/features": {"$.features"}}


def instance_rows(platform, surface, source, endpoint, doc, keyf, seen, skip="", exclude=(), prefix="", entries=()):
    """One row per JSON path not yet seen for the endpoint: its type as seen, an example, and its key. `prefix` is the
    pointer of the document's own place in its source (a view row's `at`), which the JSON path is spelled from.
    Two shapes are read whole, at their own key, nothing under them given a row of its own:
    - an entry of a map `entries` names (ENTRY_MAPS): one row per entry, its value written whole as its description;
    - an `options` map (is_options_map): one row per map, its type `object (<n> entries)`, an example; each map at its
      own place gets its row (several settings' options share one JSON path), a map with the same entries once."""
    out, pruned = [], []
    entries = set(entries or ())
    for p, v in json_walk(doc):
        if skip and not p.startswith(skip):
            continue
        if p in exclude or any(p.startswith(x + "/") for x in exclude if x):
            continue
        if pruned and any(p.startswith(x + "/") for x in pruned):
            continue
        rel = p[len(skip):] if skip else p
        jp = K.json_path(prefix + rel)
        if entries and "/" in rel and K.json_path(prefix + rel.rsplit("/", 1)[0]) in entries:
            pruned.append(p)
            if (endpoint, jp) in seen:
                continue
            seen.add((endpoint, jp))
            out.append(row(platform, surface, source, f"{endpoint} {jp}", K.seen_type(v), compact(v), keyf(p, v)))
            continue
        if is_options_map(p, v):
            pruned.append(p)
            mk = ("options", endpoint, jp, K.json_sha(v))
            if mk in seen:
                continue
            seen.add(mk)
            seen.add((endpoint, jp))
            out.append(row(platform, surface, source, f"{endpoint} {jp}", f"object ({len(v)} entries)", K.example(v),
                           keyf(p, v)))
            continue
        if (endpoint, jp) in seen:
            continue
        seen.add((endpoint, jp))
        out.append(row(platform, surface, source, f"{endpoint} {jp}", K.seen_type(v), K.example(v), keyf(p, v)))
    return out


# --- A GraphQL answer batched by aliases (one field asked many times, each under an alias the query gives) -----------

def gql_aliases(text):
    """{alias: field} of a GraphQL document's top selection (`alias: field(...)` at its first level), its comments
    dropped."""
    text = re.sub(r"#[^\n]*", "", text)
    depth = paren = 0
    top = []
    for ch in text:
        if ch == "{":
            depth += 1
            if depth == 2 and paren == 0:
                top.append(" { ")
            continue
        if ch == "}":
            depth -= 1
            continue
        if ch == "(":
            paren += 1
        elif ch == ")":
            paren -= 1
        elif depth == 1 and paren == 0:
            top.append(ch)
    return {a: f for a, f in re.findall(r"\b(\w+)\s*:\s*(\w+)", "".join(top))}


def aliased_rows(platform, surface, source, endpoint, doc, keyf, aliases):
    """A batched answer (two or more of its top members aliases of one field): each alias's member, one row each (its
    value at its own key, so every alias's answer stays reachable), and each path under the aliases given once, at the
    first alias it is seen under, its description the example then the aliases it came under (the capture's, from the
    query). Members that are no alias are read as any answer is. None where the answer is not batched."""
    if not isinstance(doc, dict):
        return None
    fields = collections.Counter(aliases[k] for k in doc if k in aliases)
    if not fields or max(fields.values()) < 2:
        return None
    out, seen, under, first = [], set(), collections.defaultdict(list), {}
    for k, v in doc.items():
        if k not in aliases:
            out += instance_rows(platform, surface, source, endpoint, {k: v}, lambda p, x: keyf(p, x), seen, exclude={""})
            continue
        field = aliases[k]
        for p, x in json_walk(v, K.ptr(k)):
            if p == K.ptr(k):
                out.append(row(platform, surface, source, f"{endpoint} {K.json_path(p)}", K.seen_type(x), K.example(x),
                               keyf(p, x)))
                continue
            stripped = (field, K.json_path(p[len(K.ptr(k)):]))
            if k not in under[stripped]:
                under[stripped].append(k)
            if stripped not in first:
                first[stripped] = len(out)
                out.append(row(platform, surface, source, f"{endpoint} {K.json_path(p)}", K.seen_type(x), K.example(x),
                               keyf(p, x)))
    total = collections.Counter(aliases[k] for k in doc if k in aliases)
    for stripped, i in first.items():
        field, names = stripped[0], under[stripped]
        n = total[field]
        said = (f"under all {n} aliases of {field}" if len(names) == n else
                f"under {len(names)} of {n} aliases of {field}: {', '.join(names)}")
        out[i][5] = f"{out[i][5]} — {said}"
    return out


# --- A selection row that names part of an answer or a page, by its path ----------------------------------------------

def split_ident(ident):
    """(source, [within], [except]) of a selection row's identifier: `<source>`, or `<source> within <path>` with any
    number of ` except <path>` after it. A path is an answer's JSON path (`$.user`) or an OpenAPI item's path after its
    operation (`response:200.user`); `within` gives only the rows at or under it, `except` takes out those at or under
    it."""
    parts = re.split(r" (within|except) ", ident)
    src, within, excepts = parts[0], [], []
    for word, path in zip(parts[1::2], parts[2::2]):
        (within if word == "within" else excepts).append(path.strip())
    return src, within, excepts


def path_under(path, prefix):
    """The path is the prefix, or a member, element, combinator or enum value under it."""
    return path == prefix or (path.startswith(prefix) and path[len(prefix)] in ".[{ ")


def admits(path, within, excepts):
    return (not within or any(path_under(path, w) for w in within)) and not any(path_under(path, x) for x in excepts)


def openapi_selected(rows, specs):
    """The OpenAPI rows a selection's `within`/`except` paths keep: per source (specs: {source: [(within, except)] or
    None for the whole}), each operation and its scopes, the rows the paths admit, and every component a kept row names
    by `$ref` (and the components those name), so that no type a kept row points to is left out."""
    def spec_of(r):
        op = " ".join(r[3].split(" ", 2)[:2])
        page = r[2].split("/items/", 1)[-1]
        for s in (r[2], page, op):
            if s in specs:
                return specs[s]
        return None
    out, comps = [], collections.defaultdict(set)
    pending = []
    for r in rows:
        sp = spec_of(r)
        parts = r[3].split(" ", 2)
        if sp is None or any(x is None for x in sp) or len(parts) < 3 or parts[2].startswith("scope:"):
            out.append(r)
            continue
        path = parts[2].split(" = ", 1)[0]
        if path.startswith(("request", "response:")):
            if any(admits(path, w, x) for w, x in sp):
                out.append(r)
            continue
        pending.append(r)                                # a component's row: kept where a kept row names it
    def refs(rs):
        got = collections.defaultdict(set)
        for r in rs:
            for name in re.findall(r"\$ref:([^>\s|]+)", r[4]):
                got[(r[2], " ".join(r[3].split(" ", 2)[:2]))].add(name)
        return got
    new = refs(out)
    while new:
        for k, names in new.items():
            comps[k] |= names
        kept, rest = [], []
        for r in pending:
            op = (r[2], " ".join(r[3].split(" ", 2)[:2]))
            comp = re.match(rf"^(.+?)(?=\.|\[\]|{K.COMB}|$)", r[3].split(" ", 2)[2]).group(1)
            (kept if comp in comps[op] else rest).append(r)
        pending = rest
        out += kept
        new = {k: v - comps[k] for k, v in refs(kept).items() if v - comps[k]}
    order = {id(r): i for i, r in enumerate(rows)}
    return sorted(out, key=lambda r: order[id(r)])


def answer_selected(rows, specs, match):
    """The answer rows a selection's paths keep (specs: {endpoint as selected: [(within, except)] or None}); `match`
    tells whether a row's endpoint is the one a selection row names."""
    out = []
    for r in rows:
        ep, _, path = r[3].rpartition(" $")
        sp = [s for e, ss in specs.items() if match(ep, e) for s in ss]
        if not sp or any(s is None for s in sp) or any(admits("$" + path, w, x) for w, x in sp):
            out.append(r)
    return out


def path_specs(sel_rows):
    """{source: [(within, except)] or [None]}: a selection row without a path names its source whole (None)."""
    out = collections.defaultdict(list)
    for r in sel_rows:
        src, w, x = split_ident(r["identifier"])
        out[src].append((w, x) if (w or x) else None)
    return out


def sh_deliveries(topics):
    out, seen = [], set()
    for folder in sorted(glob.glob(os.path.join(SH, "structures/shopify/webhook-deliveries/*/"))):
        rel = os.path.relpath(folder, SH)
        topic = {}
        for l in open(os.path.join(folder, "items.jsonl"), encoding="utf-8"):
            r = json.loads(l)
            h = {a.lower(): b for a, b in r.get("headers", [])}
            topic[r.get("body_file")] = h.get("x-shopify-topic")
        meta = json.load(open(os.path.join(folder, "meta.json"), encoding="utf-8"))
        run_dir = os.path.dirname(meta["view"]["rows"]["items.jsonl"]["source"])
        for l in open(os.path.join(folder, "payloads.jsonl"), encoding="utf-8"):
            r = json.loads(l)
            at = r["at"]                   # the view's own key: the row is cited whole, `at` included
            if not at.startswith(run_dir + "/"):
                continue
            t = topic.get(at.rstrip("#").rsplit("/", 1)[-1])
            if t not in topics:
                continue
            out += instance_rows("shopify", "webhook delivery", rel.split("structures/shopify/", 1)[1], t, r,
                                 lambda p, v, at=at: K.key("observed-sh", f"{rel}/payloads.jsonl", at, inside=p,
                                                           sha=K.json_sha(v)), seen, exclude={"/at"})
    return out


# --- OpenAPI: Salla's docs-operations and Zid's pages ----------------------------------------------------------------

def openapi_rows(platform, surface, source, doc, keyf, skeleton=False):
    """Each operation, its scopes, and every property of its component schemas (enum values apart), as declared."""
    out = []
    comps = (doc.get("components") or {}).get("schemas") or {}
    for path, ops in (doc.get("paths") or {}).items():
        for method, op in (ops or {}).items():
            if not isinstance(op, dict):
                continue
            M = method.upper()
            opid = f"{M} {path}"
            out.append(row(platform, surface, source, opid, "operation",
                           (op.get("summary") or "") + (("\n\n" + op["description"]) if op.get("description") else ""),
                           keyf(K.ptr("paths", path, method), op)))
            for si, sec in enumerate(op.get("security") or []):
                for scheme, scopes in (sec or {}).items():
                    for s in scopes or []:
                        out.append(row(platform, surface, source, f"{opid} scope:{s}", f"scope ({scheme})", "",
                                       keyf(K.ptr("paths", path, method, "security"), op.get("security"))))
            for cname, schema in comps.items():
                out += schema_rows(platform, surface, source, f"{opid} {cname}", schema, K.ptr("components", "schemas", cname),
                                   keyf, skeleton, top=True)
            out += body_rows(platform, surface, source, opid, path, method, op, keyf, skeleton)
    return out


def body_rows(platform, surface, source, opid, path, method, op, keyf, skeleton=False):
    """The operation's own request body and responses, where they declare a schema in place, outside
    components/schemas: `<op> request` and `<op> response:<code>` (with `(<content type>)` where there are several),
    and every property inside, keyed by their pointers (domain_keys.openapi_pointer reads the same names)."""
    out = []
    bodies = []
    rb = op.get("requestBody")
    if isinstance(rb, dict):
        bodies.append(("request", ["requestBody"], rb.get("content")))
    for code, resp in (op.get("responses") or {}).items():
        if isinstance(resp, dict):
            bodies.append((f"response:{code}", ["responses", str(code)], resp.get("content")))
    for label, at, content in bodies:
        if not isinstance(content, dict):
            continue
        for ctype, media in content.items():
            schema = (media or {}).get("schema") if isinstance(media, dict) else None
            if not isinstance(schema, dict):
                continue
            name = label + (f"({ctype})" if len(content) > 1 else "")
            out += schema_rows(platform, surface, source, f"{opid} {name}", schema,
                               K.ptr("paths", path, method, *at, "content", ctype, "schema"), keyf, skeleton, top=True)
    return out


def schema_type(s):
    if not isinstance(s, dict):
        return ""
    if "$ref" in s:
        return "$ref:" + s["$ref"].rsplit("/", 1)[-1]
    t = s.get("type") or ("object" if "properties" in s else "")
    t = "|".join(map(str, t)) if isinstance(t, list) else str(t)
    if t == "array" and isinstance(s.get("items"), dict):
        t = f"array<{schema_type(s['items'])}>"
    if s.get("nullable"):
        t += " (nullable)"
    return t


def enum_type(values):
    """An enum read as one row: ` enum (<n>): <its values, in their order, joined by ' | '>` after its type. Only an enum
    whose values state no meaning of their own is read so (the extract, not the skeleton); one whose values state one
    keeps a row per value, so each value's own words stay at its own key."""
    return f" enum ({len(values)}): " + " | ".join(str(v) for v in values)


def schema_rows(platform, surface, source, item, s, p, keyf, skeleton, top=False):
    out = []
    if not isinstance(s, dict):
        return out
    typ = schema_type(s)
    rel = top or "object" in typ or "$ref" in typ
    is_enum = isinstance(s.get("enum"), list)
    state = is_enum and STATE.search(item.rsplit(".", 1)[-1])
    meaning = {str(e.get("value")): e.get("description") or "" for e in s.get("x-apidog-enum") or [] if isinstance(e, dict)} \
        if is_enum else {}
    whole = is_enum and not skeleton and not any(meaning.get(str(v)) for v in s["enum"])
    if not skeleton or rel or state:
        out.append(row(platform, surface, source, item, typ + (enum_type(s["enum"]) if whole else " enum" if is_enum else ""),
                       s.get("description") or s.get("title") or "", keyf(p, s)))
    if is_enum and (not skeleton or state) and not whole:
        for i, v in enumerate(s["enum"]):     # each value with its own meaning, where the document states one
            out.append(row(platform, surface, source, f"{item} = {v}", "enum value", meaning.get(str(v), ""),
                           keyf(p + K.ptr("enum", i), v)))
    for k, sub in (s.get("properties") or {}).items():
        out += schema_rows(platform, surface, source, f"{item}.{k}", sub, p + K.ptr("properties", k), keyf, skeleton)
    if isinstance(s.get("items"), dict):
        out += [r for r in schema_rows(platform, surface, source, f"{item}[]", s["items"], p + "/items", keyf, skeleton)
                if r[3] != f"{item}[]"]
    for comb in ("allOf", "oneOf", "anyOf"):
        for i, sub in enumerate(s.get(comb) or []):
            if isinstance(sub, dict) and "properties" in sub:
                out += [r for r in schema_rows(platform, surface, source, f"{item}{{{comb}:{i}}}", sub, p + K.ptr(comb, i),
                                               keyf, skeleton) if r[3] != f"{item}{{{comb}:{i}}}"]
    return out


SALLA_OPS = "structures/salla/docs-operations/md-openapi/items.jsonl"


def salla_ops(select=None, skeleton=False):
    out = []
    for i, l in enumerate(open(os.path.join(SA, SALLA_OPS), encoding="utf-8")):
        r = json.loads(l)
        opid = f"{r['method'].upper()} {r['path']}"
        if select is not None and opid not in select:
            continue
        doc = r["document"]
        keyf = lambda p, v, i=i: K.key("observed-sa", SALLA_OPS, f"/{i}", inside="/document" + p, sha=K.json_sha(v))
        out += openapi_rows("salla", "merchant API", "docs-operations", doc, keyf, skeleton)
    return out


def zid_pages():
    """(path of raw.txt, first line, last line, document) of each held docs.zid.sa page holding an OpenAPI block."""
    for raw in sorted(glob.glob(os.path.join(ROOT, EVID, "*/items/*docs.zid.sa/raw.txt"))):
        ls = open(raw, encoding="utf-8").read().split("\n")
        try:
            a = ls.index("```yaml") + 1
        except ValueError:
            continue
        if not ls[a].startswith("openapi:"):
            continue
        b = next(j for j in range(a, len(ls)) if ls[j] == "```")
        yield os.path.relpath(raw, ROOT), a + 1, b, K.yaml_doc("\n".join(ls[a:b]))


def zid_ops(select=None, skeleton=False):
    out = []
    for rel, a, b, doc in zid_pages():
        page = rel.split("/items/")[1].split("/")[0]
        if select is not None and page not in select and rel.split(EVID + "/")[1].rsplit("/raw.txt")[0] not in select:
            continue
        keyf = lambda p, v, rel=rel, a=a, b=b: K.key("sharrwah-knowledge-map", rel, f"L{a}-L{b}", inside=p or None,
                                                     sha=K.json_sha(v))
        out += openapi_rows("zid", "merchant API", rel.split(EVID + "/")[1].rsplit("/raw.txt")[0], doc, keyf, skeleton)
    return out


# --- Answers -------------------------------------------------------------------------------------------------------

def salla_answers(endpoints):
    out, seen = [], set()
    for rj in sorted(glob.glob(os.path.join(SA, "raw/runs/*/responses.jsonl"))):
        run = os.path.relpath(os.path.dirname(rj), SA)
        for l in open(rj, encoding="utf-8"):
            r = json.loads(l)
            ep = K.normal(f"{r['method']} {r['host']}{r['path']}")
            if ep not in endpoints or not r.get("file", "").endswith(".json"):
                continue
            fp = os.path.join(SA, run, r["file"])
            try:
                doc = json.load(open(fp, encoding="utf-8"))
            except (OSError, ValueError):
                continue
            rel = f"{run}/{r['file']}"
            out += instance_rows("salla", "admin answer", run.split("/")[-1], ep, doc,
                                 lambda p, v, rel=rel: K.key("observed-sa", rel, p, sha=K.json_sha(v)), seen, exclude={""},
                                 entries=ENTRY_MAPS.get(ep))
    return out


def endpoint_matches(ep, e):
    """An answered endpoint is the one a selection names: the same, or `* <METHOD> <tail>` (any host) ending it."""
    return ep == e or (e.startswith("* ") and ep.split(" ", 1)[0] == e.split(" ")[1] and ep.endswith(e.split(" ", 2)[2]))


def opc_answers(platform, endpoints):
    out, seen = [], set()
    for aj in sorted(glob.glob(os.path.join(OPC, platform, "raw/runs/*/answers.jsonl"))):
        run = os.path.relpath(os.path.dirname(aj), OPC)
        for l in open(aj, encoding="utf-8"):
            r = json.loads(l)
            if not r.get("file"):
                continue
            ep = f"{r['method']} {r['host']}{K.opc_path(r)}"
            if not any(endpoint_matches(ep, e) for e in endpoints):
                continue
            try:
                doc = json.load(open(os.path.join(OPC, run, r["file"]), encoding="utf-8"))
            except (OSError, ValueError):
                continue
            rel = f"{run}/{r['file']}"
            out += instance_rows(platform, "admin answer", run.split("/")[-1], ep, doc,
                                 lambda p, v, rel=rel: K.key("other-product-class", rel, p, sha=K.json_sha(v)), seen,
                                 exclude={""}, entries=ENTRY_MAPS.get(ep))
    return out


def salla_structure_answer(folder, label):
    path = f"{folder}/source.json"
    doc = json.load(open(os.path.join(SA, path), encoding="utf-8"))
    return instance_rows("salla", "admin answer", folder.split("structures/salla/", 1)[1], label, doc,
                         lambda p, v: K.key("observed-sa", path, p, sha=K.json_sha(v)), set(), exclude={""})


def salla_deliveries(events):
    path = "structures/salla/app-webhook-deliveries/demo/items.jsonl"
    out, seen = [], set()
    for i, l in enumerate(open(os.path.join(SA, path), encoding="utf-8")):
        r = json.loads(l)
        if r["event"] not in events or r.get("payload") is None:
            continue
        out += instance_rows("salla", "webhook delivery", "app-webhook-deliveries/demo", r["event"], r,
                             lambda p, v, i=i: K.key("observed-sa", path, f"/{i}", inside=p, sha=K.json_sha(v)),
                             seen, skip="/payload")
    return out


# --- Lists: events, scopes, permissions ------------------------------------------------------------------------------

def salla_topics():
    sa = "structures/salla/"
    out = view_list_rows("salla", "event list", "observed-sa", sa + "portal-webhook-events/partner@en",
                         lambda r: [(r["slug"], (r.get("description") or {}).get("en"))], "topic")
    out += view_list_rows("salla", "event list", "observed-sa", sa + "dashboard-webhook-events/demo@en",
                          lambda r: [(r["event"], r.get("label"))], "topic")
    name = lambda r: [(re.sub(r"[\[\]`*~]|\(.*?\)", "", r["cells"].get("Name") or r["cells"].get("Event Name") or r["cells"].get("Event") or "").strip(),
                       r["cells"].get("Description", ""))] if r.get("cells") else []
    out += view_list_rows("salla", "event list", "observed-sa", sa + "docs-event-lists/webhooks", name, "topic")
    out += view_list_rows("salla", "App Functions", "observed-sa", sa + "docs-event-lists/app-functions.supported-events",
                          name, "event")
    return [r for r in out if r[3].split(" ", 1)[1]]


def salla_scopes():
    sa = "structures/salla/"
    path = sa + "portal-app-scopes/partner@en/items.jsonl"
    out = []
    for i, l in enumerate(x for x in open(os.path.join(SA, path), encoding="utf-8") if x.strip()):
        r = json.loads(l)                 # each area, and each of its options at its own place in the row
        out.append(row("salla", "permission list", "salla/portal-app-scopes/partner@en", f"partner@en {r['slug']}",
                       "scope area", r["name"].get("en"), K.key("observed-sa", path, f"/{i}", sha=K.json_sha(r))))
        for j, o in enumerate(r.get("options") or []):
            # each option by its own scope, its area's slug and its item (`orders.read_write`, as docs-operations names
            # Salla's scopes), cited at the area's row with --in the option
            out.append(row("salla", "permission list", "salla/portal-app-scopes/partner@en",
                           f"partner@en {r['slug']}.{o['item']}", f"scope ({r['slug']})", r["name"].get("en"),
                           K.key("observed-sa", path, f"/{i}", inside=f"/options/{j}", sha=K.json_sha(o))))
    # each staff permission its own row, with its label, cited at its own place in its group's row (--in
    # /permissions/<n>), so that its key carries its label; a key of the group's row naming the permission still
    # resolves (domain_keys.check_list), and check_domain.description reads its label from this row
    out += view_list_rows("salla", "permission list", "observed-sa", sa + "staff-permission-groups/demo@en",
                          lambda r: [(p["name"], p.get("label"), "", f"/permissions/{j}")
                                     for j, p in enumerate(r.get("permissions") or [])], "permission")
    return out


def zid_topics():
    rel = f"{EVID}/20261012T045101Z-q1-zid-sources/items/070-docs.zid.sa/raw.txt"
    ls = open(os.path.join(ROOT, rel), encoding="utf-8").read().split("\n")
    out = []
    for n, l in enumerate(ls, start=1):
        m = re.match(r"^\| ([a-z_]+(?:\.[a-z_*]+)+)\b[^|]*\| ([^|]*)\|", l)
        if m:
            out.append(row("zid", "event list", "docs.zid.sa webhooks (070)", f"070-docs.zid.sa {m.group(1)}", "topic",
                           m.group(2).strip(), K.key("sharrwah-knowledge-map", rel, f"L{n}", sha=K.lines_sha(l))))
    return out


def zid_scopes():
    return view_list_rows("zid", "permission list", "other-product-class", "zid/structures/store-permissions",
                          lambda r: [(r["slug"], r.get("name"))], "permission")


def bc_gateways():
    return view_list_rows("bigcommerce", "docs", "other-product-class", "bigcommerce/structures/payment-gateways",
                          lambda r: [(next(v for k, v in r.items() if k not in ("table", "section")),
                                      json.dumps({k: v for k, v in list(r.items())[3:]}, ensure_ascii=False))],
                          "payment gateway")


# --- WooCommerce: literal PHP ----------------------------------------------------------------------------------------

TOK = re.compile(r"""(?P<ws>\s+)|(?P<com>//[^\n]*|\#[^\n]*|/\*.*?\*/)|(?P<s1>'(?:[^'\\]|\\.)*')|(?P<s2>"(?:[^"\\]|\\.)*")|
(?P<op>=>|::|->|\.\.\.)|(?P<var>\$\w+)|(?P<num>\d+(?:\.\d+)?)|(?P<id>\\?[A-Za-z_][\w\\]*)|(?P<ch>.)""", re.S | re.X)
TRANSL = {"__", "_x", "esc_html__", "esc_attr__", "_n", "esc_html_x", "esc_attr_x"}


class Expr(str):
    """PHP text this reader does not evaluate, with the call it starts with, if any."""
    call = None


class PHP:
    def __init__(self, rel):
        self.rel = rel
        self.src = open(os.path.join(WOO, rel), encoding="utf-8", errors="replace").read()
        self.nl = [i for i, c in enumerate(self.src) if c == "\n"]
        self.toks = [(m.lastgroup, m.group(), m.start()) for m in TOK.finditer(self.src) if m.lastgroup not in ("ws", "com")]

    def line(self, i):
        return bisect.bisect_right(self.nl, self.toks[i][2] - 1) + 1 if i < len(self.toks) else 0

    def t(self, i):
        return self.toks[i][1] if i < len(self.toks) else ""

    def value(self, i):
        """(value, next index): a literal array (dict with .lines, or list with .lines), a string, or Expr."""
        k, s, _ = self.toks[i]
        if s.lower() == "array" and self.t(i + 1) == "(":
            return self.array(i + 2, ")")
        if s == "[":
            return self.array(i + 1, "]")
        if k in ("s1", "s2") and self.t(i + 1) in (",", ")", "]", "=>", ";"):
            return s[1:-1].replace("\\'", "'").replace('\\"', '"'), i + 1
        if k == "id" and s in TRANSL and self.t(i + 1) == "(":
            v, j = self.value(i + 2)
            return v, self.skip(i + 1) + 1
        if k == "num" and self.t(i + 1) in (",", ")", "]", ";"):
            return float(s) if "." in s else int(s), i + 1
        if s.lower() in ("true", "false", "null") and self.t(i + 1) in (",", ")", "]", ";"):
            return {"true": True, "false": False, "null": None}[s.lower()], i + 1
        start, j, depth = self.toks[i][2], i, 0
        while j < len(self.toks):
            x = self.t(j)
            if x in ("(", "[", "{"):
                depth += 1
            elif x in (")", "]", "}"):
                if depth == 0:
                    break
                depth -= 1
            elif depth == 0 and x in (",", "=>", ";"):
                break
            j += 1
        e = Expr(self.src[start:self.toks[j - 1][2] + len(self.t(j - 1))])
        m = re.match(r"^(\$this->|[\w\\]+::)?(\w+)\s*\(", e)
        e.call = (m.group(1) or "") + m.group(2) if m else None
        return e, j

    def skip(self, i):
        """The index of the bracket closing the one at i."""
        depth = 0
        for j in range(i, len(self.toks)):
            depth += self.t(j) in ("(", "[", "{")
            depth -= self.t(j) in (")", "]", "}")
            if depth == 0:
                return j
        return len(self.toks)

    def array(self, i, close):
        items, keyed = [], False
        while i < len(self.toks) and self.t(i) != close:
            ln = self.line(i)
            v, i = self.value(i)
            if self.t(i) == "=>":
                v2, i = self.value(i + 1)
                items.append((v, v2, ln))
                keyed = True
            else:
                items.append((None, v, ln))
            if self.t(i) == ",":
                i += 1
        if keyed:
            d = PDict((str(k), v) for k, v, _ in items)
            d.lines = {str(k): ln for k, v, ln in items}
        else:
            d = PList(v for _, v, _ in items)
            d.lines = [ln for _, _, ln in items]
        d.file = self.rel
        return d, i + 1

    def function(self, name):
        """(first token index of the body, index of its closing brace) of a function or method."""
        for i in range(len(self.toks) - 2):
            if self.t(i) == "function" and self.t(i + 1) == name and self.t(i + 2) == "(":
                j = i + 2
                while self.t(j) != "{":
                    j += 1
                return j + 1, self.skip(j)
        return None


class PDict(dict):
    pass


class PList(list):
    pass


_classes = {}


def class_file(name):
    """The release file that defines a class (includes/ and src/ read once)."""
    if not _classes:
        for f in glob.glob(os.path.join(WOO, "includes/**/*.php"), recursive=True) + glob.glob(os.path.join(WOO, "src/**/*.php"), recursive=True):
            for m in re.finditer(r"^\s*(?:abstract |final )?(?:class|interface|trait|enum) (\w+)(?:\s+extends\s+([\w\\]+))?",
                                 open(f, encoding="utf-8", errors="replace").read(), re.M):
                _classes.setdefault(m.group(1), (os.path.relpath(f, WOO), (m.group(2) or "").split("\\")[-1]))
    return _classes.get(name, (None, None))


_functions = {}


def function_file(name):
    if not _functions:
        for f in glob.glob(os.path.join(WOO, "includes/*.php")):
            for m in re.finditer(r"^function (\w+)\s*\(", open(f, encoding="utf-8", errors="replace").read(), re.M):
                _functions.setdefault(m.group(1), os.path.relpath(f, WOO))
    return _functions.get(name)


def class_const(expr):
    m = re.match(r"^\\?([\w\\]+)::([A-Z_]+)$", expr.strip())
    if not m:
        return None
    rel, _ = class_file(m.group(1).split("\\")[-1])
    if not rel:
        return None
    c = re.search(rf"const {m.group(2)}\s*=\s*'([^']*)'", open(os.path.join(WOO, rel), encoding="utf-8").read())
    return c.group(1) if c else None


def item_schema(cls, depth=0):
    """get_item_schema of a controller class, read literally: (schema, the class that defines it)."""
    rel, parent = class_file(cls)
    if not rel or depth > 6:
        return None, None
    php = PHP(rel)
    span = php.function("get_item_schema")
    if not span:
        return item_schema(parent, depth + 1) if parent else (None, None)
    i, end = span
    schema = None
    while i < end:
        if php.t(i) == "$schema" and php.t(i + 1) == "=":
            if php.t(i + 2) == "parent" and php.t(i + 3) == "::":
                schema, _ = item_schema(parent, depth + 1)
                schema = schema if schema is not None else PDict()
                i += 4
                continue
            if php.t(i + 2).lower() == "array" or php.t(i + 2) == "[":
                schema, i = php.value(i + 2)
                continue
        if php.t(i) == "$schema" and php.t(i + 1) == "[":   # $schema['a']['b'] = value;
            keys, j = [], i
            while php.t(j + 1) == "[" and php.toks[j + 2][0] in ("s1", "s2") and php.t(j + 3) == "]":
                keys.append(php.t(j + 2)[1:-1])
                j += 3
            if keys and php.t(j + 1) == "=" and schema is not None:
                v, i = php.value(j + 2)
                if isinstance(v, Expr) and v.call == "array_merge":
                    k0 = php.toks.index(next(t for t in php.toks[j + 2:] if t[1] == "("), j + 2)
                    merged = PDict(dig(schema, keys) or {})
                    merged.lines = dict(getattr(dig(schema, keys), "lines", {}) or {})
                    merged.file = getattr(dig(schema, keys), "file", rel)
                    merged.files = dict(getattr(dig(schema, keys), "files", {}) or {})
                    a = k0 + 1
                    while php.t(a) not in (")", ""):
                        arg, a = php.value(a)
                        if isinstance(arg, PDict):
                            merged.update(arg)
                            merged.lines.update(arg.lines)
                            merged.files = dict(getattr(merged, "files", {}), **{k: arg.file for k in arg})
                        if php.t(a) == ",":
                            a += 1
                    v = merged
                put(schema, keys, v, php.line(j + 2), rel)
                continue
        if php.t(i) == "unset" and php.t(i + 1) == "(" and php.t(i + 2) == "$schema":
            keys, j = [], i + 2
            while php.t(j + 1) == "[" and php.toks[j + 2][0] in ("s1", "s2"):
                keys.append(php.t(j + 2)[1:-1])
                j += 3
            parent_d = dig(schema, keys[:-1])
            if isinstance(parent_d, dict):
                parent_d.pop(keys[-1], None)
        i += 1
    return schema, cls


def dig(d, keys):
    for k in keys:
        if not isinstance(d, dict) or k not in d:
            return None
        d = d[k]
    return d


def put(d, keys, v, ln, rel):
    """An assignment $schema['a']['b'] = v, at line ln of file rel."""
    for k in keys[:-1]:
        d = d.setdefault(k, PDict())
    d[keys[-1]] = v
    if not hasattr(d, "lines"):
        d.lines = {}
    d.lines[keys[-1]] = ln
    d.files = dict(getattr(d, "files", {}) or {}, **{keys[-1]: rel})


def woo_key(rel, a, b=None):
    ls = K.text_lines(open(os.path.join(WOO, rel), "rb").read())
    b = b or a
    return K.key("woocommerce-11.2.1", rel, f"L{a}" + (f"-L{b}" if b != a else ""), sha=K.lines_sha("\n".join(ls[a - 1:b])))


def woo_schema_rows(cls, skeleton=False, resolve=True):
    schema, _ = item_schema(cls)
    if not isinstance(schema, dict):
        return []
    fn = f"{cls}::get_item_schema"
    out = []
    _done_fn.clear()
    title = schema.get("title", "")
    src = f"{cls} ({title})"
    if getattr(schema, "lines", {}).get("title"):     # the schema itself, at its title
        out.append(row("woocommerce", "merchant API", src, fn, f"object ({title})", "",
                       woo_key(schema.file, schema.lines["title"])))
    out += woo_props_rows(schema.get("properties"), "", fn, src, skeleton=skeleton, resolve=resolve, cls=cls)
    return out


def woo_props_rows(props, prefix, fn, src, surface="merchant API", skeleton=False, resolve=True, cls=None):
    """The rows of a literal schema's properties (a get_item_schema's, a Store API schema's get_properties or a route's
    args): each property at its own file and line, its enum's values, and the properties inside it."""
    out = []

    def walk(props, prefix):
        if not isinstance(props, dict):        # properties a call returns: named in the parent row's type
            return
        for name, s in props.items():
            if not isinstance(s, dict):
                continue
            file = (getattr(props, "files", {}) or {}).get(name) or getattr(props, "file", None)
            ln = (getattr(props, "lines", {}) or {}).get(name)
            if not file or not ln:
                continue
            item = f"{prefix}{name}"
            typ = s.get("type", "")
            typ = "|".join(typ) if isinstance(typ, list) else str(typ)
            if typ == "array" and isinstance(s.get("items"), dict):
                typ = f"array<{s['items'].get('type', '')}>"
            if isinstance(s.get("properties"), Expr):
                typ += f" (properties: {s['properties']})"
            if isinstance(s.get("items"), dict) and isinstance(s["items"].get("properties"), Expr):
                typ += f" (items' properties: {s['items']['properties']})"
            enum = s.get("enum")
            is_rel = "object" in typ
            state = enum is not None and STATE.search(name)
            eln = s.lines.get("enum") if hasattr(s, "lines") else ln
            efile = getattr(s, "file", file)
            # a literal list of strings (no value states a meaning) in the property's own file, after its line: one
            # row, keyed by the lines from the property to its last value
            whole = (not skeleton and isinstance(enum, PList) and enum and efile == file and min(enum.lines) >= ln
                     and all(isinstance(v, str) and not getattr(v, "call", None) for v in enum))
            if not skeleton or is_rel or state:
                out.append(row("woocommerce", surface, src, f"{fn} {item}",
                               typ + (enum_type(list(enum)) if whole else " enum" if enum is not None else ""),
                               s.get("description", "") if isinstance(s.get("description"), str) else "",
                               woo_key(file, ln, max(enum.lines)) if whole else woo_key(file, ln)))
            if enum is not None and (not skeleton or state) and not whole:
                if isinstance(enum, PList):
                    for v, vl in zip(enum, enum.lines):
                        if isinstance(v, str):
                            out.append(row("woocommerce", surface, src, f"{fn} {item} = {v}", "enum value", "",
                                           woo_key(efile, vl)))
                        elif isinstance(v, Expr):
                            out.append(row("woocommerce", surface, src, f"{fn} {item} enum", "enum (expression)",
                                           str(v), woo_key(efile, vl)))
                            if resolve and v.call:
                                out.extend(literal_function(v.call, cls))
                elif isinstance(enum, Expr):
                    out.append(row("woocommerce", surface, src, f"{fn} {item} enum", "enum (expression)", str(enum),
                                   woo_key(efile, eln or ln)))
                    for call in re.findall(r"(\$this->\w+|\b\w+)\s*\(", enum):
                        if resolve:
                            out.extend(literal_function(call, cls))
            walk(s.get("properties"), item + ".")
            if isinstance(s.get("items"), dict):
                walk(s["items"].get("properties"), item + "[].")
    walk(props, prefix)
    return out


_done_fn = set()


def literal_function(call, cls, depth=0):
    """The literal array a function an enum calls returns (following its own calls two deep), as rows."""
    name = call.split("->")[-1].split("::")[-1]
    if (name, cls) in _done_fn or depth > 2 or name in ("array_keys", "array_merge", "array_values", "apply_filters",
                                                          "array_unique", "str_replace", "array_map"):
        return []
    _done_fn.add((name, cls))
    rel = None
    if call.startswith("$this->"):
        c = cls
        while c and not rel:
            f, parent = class_file(c)
            if f and PHP(f).function(name):
                rel = f
            c = parent
    else:
        rel = function_file(name)
    owner = (cls + "::" if call.startswith("$this->") else "") + name
    if not rel and depth == 0 and not call.startswith("$this->"):
        rel, owner = method_file(call)       # a class's static method a selection names (create_roles)
    if not rel:
        return []
    php = PHP(rel)
    i, end = php.function(name)
    out = []
    roles = add_role_rows(php, i, end, rel, owner)
    if roles:                            # the roles a function adds (add_role, add_cap): its literal arguments
        return roles
    inc = re.search(r"include WC\(\)->plugin_path\(\) \. '/([\w/.-]+\.php)'", php.src[php.toks[i][2]:php.toks[end][2]])
    if inc:                              # the list is the file the function includes: its returned array
        php, i, end = PHP(inc.group(1)), 0, None
        end = len(php.toks)
        rel = inc.group(1)
    while i < end:
        if php.t(i).lower() == "array" and php.t(i + 1) == "(" or php.t(i) == "[" and php.t(i - 1) in ("=", "return"):
            arr, j = php.value(i)
            if isinstance(arr, PDict) and arr:
                for k, v in arr.items():
                    const = class_const(k)
                    out.append(row("woocommerce", "code", rel, f"{owner} {k}", "enum value" + (f" {const}" if const else ""),
                                   v if isinstance(v, str) else str(v), woo_key(rel, arr.lines[k])))
                return out
            i = j
            continue
        if php.toks[i][0] == "id" and php.t(i + 1) == "(" and php.t(i - 1) not in ("function", "->", "::"):
            out += literal_function(php.t(i), cls, depth + 1)
        i += 1
    return out


def method_file(call):
    """(file, `Class::method`) of the one class method of the release (includes/, src/) a name, or `Class::name`,
    names; (None, None) where none or several do."""
    cname, _, name = call.rpartition("::")
    hits = []
    for f in sorted(glob.glob(os.path.join(WOO, "includes/**/*.php"), recursive=True) +
                    glob.glob(os.path.join(WOO, "src/**/*.php"), recursive=True)):
        src = open(f, encoding="utf-8", errors="replace").read()
        if re.search(rf"^\s*(?:public |protected |private |static |final )*function {re.escape(name)}\s*\(", src, re.M):
            c = re.search(r"^\s*(?:abstract |final )?class (\w+)", src, re.M)
            if c and (not cname or c.group(1) == cname):
                hits.append((os.path.relpath(f, WOO), f"{c.group(1)}::{name}"))
    return hits[0] if len(hits) == 1 else (None, None)


def add_role_rows(php, i, end, rel, owner):
    """The roles a function's body adds, as far as literal: each add_role( '<slug>', '<name>', array( '<cap>' => true,
    … ) ) as the role (its name as description) and each capability it grants; each $wp_roles->add_cap( '<role>', … )
    as the role it adds capabilities to, with the expression it adds."""
    out = []
    while i < end:
        if php.t(i) == "add_role" and php.t(i + 1) == "(" and php.t(i - 1) not in ("function", "::"):
            slug, j = php.value(i + 2)
            ln = php.line(i + 2)
            name, j = php.value(j + 1) if php.t(j) == "," else ("", j)
            caps, j = php.value(j + 1) if php.t(j) == "," else (None, j)
            if isinstance(slug, str) and not isinstance(slug, Expr):
                out.append(row("woocommerce", "code", rel, f"{owner} {slug}", "role (add_role)",
                               name if isinstance(name, str) else "", woo_key(rel, ln)))
                if isinstance(caps, PDict):
                    for c, granted in caps.items():
                        out.append(row("woocommerce", "code", rel, f"{owner} {slug}.{c}", "role capability (add_role)",
                                       str(granted).lower() if isinstance(granted, bool) else str(granted),
                                       woo_key(rel, caps.lines[c])))
            i = j
            continue
        if php.t(i) == "add_cap" and php.t(i - 1) == "->" and php.t(i + 1) == "(":
            role_, j = php.value(i + 2)
            cap, _ = php.value(j + 1) if php.t(j) == "," else ("", j)
            if isinstance(role_, str) and not isinstance(role_, Expr):
                out.append(row("woocommerce", "code", rel, f"{owner} {role_}", f"role (add_cap: {cap})", "",
                               woo_key(rel, php.line(i + 2))))
        i += 1
    return out


# --- WooCommerce: the Store API's cart routes and their schema classes ------------------------------------------------

STORE_ROUTES = "src/StoreApi/Routes/V1"
STORE_SCHEMAS = "src/StoreApi/Schemas/V1"


def php_const(cls, name, depth=0):
    """(value, file, line) of a class constant a class or its parents define literally, or (None, None, None)."""
    rel, parent = class_file(cls)
    if not rel or depth > 6:
        return None, None, None
    src = open(os.path.join(WOO, rel), encoding="utf-8").read()
    m = re.search(rf"^\s*const {name}\s*=\s*'([^']*)'", src, re.M)
    if m:
        return m.group(1), rel, src[:m.start(1)].count("\n") + 1
    return php_const(parent, name, depth + 1) if parent else (None, None, None)


def schema_classes():
    """{IDENTIFIER: class} of the Store API's schema classes (each one's const IDENTIFIER)."""
    out = {}
    for f in sorted(glob.glob(os.path.join(WOO, STORE_SCHEMAS, "*.php"))):
        src = open(f, encoding="utf-8").read()
        c = re.search(r"^\s*(?:abstract |final )?class (\w+)", src, re.M)
        m = re.search(r"^\s*const IDENTIFIER\s*=\s*'([^']*)'", src, re.M)
        if c and m:
            out[m.group(1)] = c.group(1)
    return out


def method_array(cls, method, depth=0):
    """(the literal array a method returns, the class that defines it): `return [ … ]`, or `return array_merge( … )`
    of literal arrays and parent::<method>() (or a variable assigned from it), each property keeping its file and
    line."""
    rel, parent = class_file(cls)
    if not rel or depth > 6:
        return None, None
    php = PHP(rel)
    span = php.function(method)
    if not span:
        return method_array(parent, method, depth + 1) if parent else (None, None)
    i, end = span
    vars_ = {}
    while i < end:
        if php.toks[i][0] == "var" and php.t(i + 1) == "=" and php.t(i + 2) == "parent" and php.t(i + 3) == "::":
            vars_[php.t(i)] = "parent"
        if php.t(i) == "return":
            if php.t(i + 1) == "[" or php.t(i + 1).lower() == "array" and php.t(i + 2) == "(":
                arr, _ = php.value(i + 1)
                return (arr if isinstance(arr, PDict) else PDict()), cls
            if php.t(i + 1) == "array_merge" and php.t(i + 2) == "(":
                merged = PDict()
                merged.lines, merged.files = {}, {}
                a = i + 3
                while php.t(a) not in (")", ""):
                    if php.t(a) == "parent" and php.t(a + 1) == "::" or vars_.get(php.t(a)) == "parent":
                        base_, _ = method_array(parent, method, depth + 1)
                        if isinstance(base_, PDict):
                            for k, v in base_.items():
                                merged[k] = v
                                merged.lines[k] = base_.lines[k]
                                merged.files[k] = (getattr(base_, "files", {}) or {}).get(k) or base_.file
                        arg, a = php.value(a)
                    else:
                        arg, a = php.value(a)
                        if isinstance(arg, PDict):
                            for k, v in arg.items():
                                merged[k] = v
                                merged.lines[k] = arg.lines[k]
                                merged.files[k] = arg.file
                    if php.t(a) == ",":
                        a += 1
                merged.file = rel
                return merged, cls
        i += 1
    return None, cls


def store_cart_rows():
    """The Store API's cart routes (src/StoreApi/Routes/V1/Cart*.php), as far as they are literal: each route's path
    (get_path_regex), its arguments (get_args' `args`), and its schema class (its SCHEMA_TYPE, the schema class whose
    IDENTIFIER it is); then each schema class a cart route names, and each its constructor gets from the controller
    (`$this->x = $this->controller->get( <Class>::IDENTIFIER )`), by get_properties, read as a literal array."""
    out, todo, done = [], [], set()
    ids = schema_classes()
    for f in sorted(glob.glob(os.path.join(WOO, STORE_ROUTES, "Cart*.php"))):
        rel = os.path.relpath(f, WOO)
        src = open(f, encoding="utf-8").read()
        cls = re.search(r"^\s*class (\w+)", src, re.M).group(1)
        ident, _, _ = php_const(cls, "IDENTIFIER")
        stype, sfile, sline = php_const(cls, "SCHEMA_TYPE")
        php = PHP(rel)
        span = php.function("get_path_regex")
        if span:
            i, end = span
            while i < end and php.t(i) != "return":
                i += 1
            path, _ = php.value(i + 1)
            if isinstance(path, str) and not isinstance(path, Expr):
                out.append(row("woocommerce", "Store API", f"{cls} ({ident})", f"{cls}::get_path_regex {path}",
                               f"route ({ident}; schema {stype})", "", woo_key(rel, php.line(i + 1))))
        if stype in ids:
            todo.append(ids[stype])
        span = php.function("get_args")
        if span:
            i, end = span
            while i < end and php.t(i) != "return":
                i += 1
            eps, _ = php.value(i + 1)
            # a list of endpoints, with `schema` and `allow_batch` beside them (a PHP array of both kinds)
            for ep in (eps.values() if isinstance(eps, PDict) else eps if isinstance(eps, PList) else []):
                if not isinstance(ep, PDict) or not ({"methods", "args"} & set(ep)):
                    continue
                meth = ep.get("methods")
                if isinstance(meth, (str, Expr)):
                    out.append(row("woocommerce", "Store API", f"{cls} ({ident})", f"{cls}::get_args methods",
                                   f"methods ({meth})", "", woo_key(rel, ep.lines["methods"])))
                out += woo_props_rows(ep.get("args"), "", f"{cls}::get_args", f"{cls} ({ident})", surface="Store API")
    while todo:
        cls = todo.pop(0)
        if cls in done:
            continue
        done.add(cls)
        props, owner = method_array(cls, "get_properties")
        rel, _ = class_file(cls)
        ident = next((k for k, v in ids.items() if v == cls), "")
        src_ = f"{cls} ({ident})" + (f", get_properties of {owner}" if owner and owner != cls else "")
        out += woo_props_rows(props, "", f"{cls}::get_properties", src_, surface="Store API")
        text = open(os.path.join(WOO, rel), encoding="utf-8").read()
        for m in re.finditer(r"\$this->controller->get\(\s*(\w+)::IDENTIFIER\s*\)", text):
            todo.append(m.group(1))
    return out


def woo_topics():
    rel = "includes/class-wc-webhook.php"
    php = PHP(rel)
    i, end = php.function("get_default_topic_hooks")
    while i < end and not (php.t(i).lower() == "array" and php.t(i + 1) == "("):
        i += 1
    arr, _ = php.value(i)
    out = []
    for topic, hooks in arr.items():
        out.append(row("woocommerce", "code", rel, f"WC_Webhook::get_default_topic_hooks {topic}", "topic", "",
                       woo_key(rel, arr.lines[topic])))
        for h, hl in zip(hooks, hooks.lines):
            out.append(row("woocommerce", "code", rel, f"WC_Webhook::get_default_topic_hooks {topic} = {h}", "hook", "",
                           woo_key(rel, hl)))
    return out


def woo_scopes():
    rel = "includes/class-wc-install.php"
    ls = open(os.path.join(WOO, rel), encoding="utf-8").read().split("\n")
    a, b = K.function_span(ls, "get_core_capabilities")
    out = []
    for n in range(a, b + 1):
        m = re.match(r"""^\s*(['"])([\w{}$]+)\1,""", ls[n - 1])
        if m:
            out.append(row("woocommerce", "code", rel, f"WC_Install::get_core_capabilities {m.group(2)}", "capability", "",
                           woo_key(rel, n)))
    return out


def woo_tables(names=None, skeleton=False):
    rel = "includes/class-wc-install.php"
    ls = open(os.path.join(WOO, rel), encoding="utf-8").read().split("\n")
    a, b = K.function_span(ls, "get_schema")
    out, table = [], None
    for n in range(a, b + 1):
        l = ls[n - 1]
        m = re.match(r"^CREATE TABLE \{\$wpdb->prefix\}(\w+) \(", l)
        if m:
            table = m.group(1)
            if names is None or table in names:
                out.append(row("woocommerce", "code", rel, f"WC_Install::get_schema {table}", "table", "", woo_key(rel, n)))
            continue
        if table and re.match(r"^\) \$collate;", l):
            table = None
            continue
        c = re.match(r"^\s+(\w+) ([A-Za-z]+(?:\(\d+(?:,\d+)?\))?)", l)
        if table and c and not skeleton and (names is None or table in names) and c.group(1).upper() not in ("PRIMARY", "KEY", "UNIQUE"):
            out.append(row("woocommerce", "code", rel, f"WC_Install::get_schema {table}.{c.group(1)}", c.group(2), "",
                           woo_key(rel, n)))
    return out


def woo_controllers():
    for f in sorted(glob.glob(os.path.join(WOO, "includes/rest-api/Controllers/Version3/*.php"))):
        src = open(f, encoding="utf-8", errors="replace").read()
        if "function get_item_schema" in src:
            yield re.search(r"^class (\w+)", src, re.M).group(1)


# --- skeleton and selection ------------------------------------------------------------------------------------------

def skeleton(platform):
    out = []
    if platform == "shopify":
        for surf, folder in sh_default_schema_folders():
            out += gql_rows("shopify", surf, folder, skeleton=True)
        out += [r for r in sh_topics() if r[2] != "admin-graphql-schema/2026-10"]   # the enum is in the schema's rows
        out += sh_scopes()
    elif platform == "salla":
        out += salla_ops(skeleton=True)
        out += salla_topics() + salla_scopes()
    elif platform == "zid":
        out += zid_ops(skeleton=True)
        out += zid_topics() + zid_scopes()
    elif platform == "woocommerce":
        for cls in woo_controllers():
            out += woo_schema_rows(cls, skeleton=True)
        out += woo_topics() + woo_scopes() + woo_tables(skeleton=True)
    return dedupe(out)


def dedupe(rows):
    seen, out = set(), []
    for r in rows:
        k = (r[0], r[2], r[3], r[6])
        if k not in seen:
            seen.add(k)
            out.append(r)
    return out


def read_select_rows(fp):
    with open(fp, encoding="utf-8", newline="") as f:
        return list(csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t", quoting=csv.QUOTE_NONE))


def read_select(files):
    sel = collections.defaultdict(lambda: collections.defaultdict(list))
    for fp in files:
        if fp.endswith(("-parts.tsv", "-statements.tsv", "-misses.tsv")) or os.path.basename(fp) == "complete-lists.tsv":
            continue                  # the selector's and the check's files beside the selections
        for r in read_select_rows(fp):
            sel[r["platform"]][r["reader"]].append(r)
    return sel


def extract(platform, sel, unread=None):
    """The rows the selection's identifiers of a platform name, each by its reader. `unread`, a list, gets each
    (platform, reader, identifier) no reader reads, or whose reader finds nothing."""
    s = sel.get(platform, {})
    ids = lambda reader: [r["identifier"] for r in s.get(reader, [])]
    src = lambda reader: [split_ident(r["identifier"])[0] for r in s.get(reader, [])]
    out = []
    miss = unread if unread is not None else []
    if platform == "shopify":
        by_folder = collections.defaultdict(dict)
        for r in s.get("gql", []):
            folder, _, t = r["identifier"].partition(":")
            by_folder[folder][t] = max(int(r.get("hops") or 0), by_folder[folder].get(t, 0))
        for folder, roots in by_folder.items():
            types = {t["name"]: t for t in gql_types(folder)}
            names = set()
            for t, hops in roots.items():
                names |= gql_reach(types, [t], hops) if t != "*" else set(types)
            surf = SH_SCHEMA_SURFACE[folder.split("/")[2]]
            out += gql_rows("shopify", surf, folder, names=names)
        if s.get("delivery"):
            out += sh_deliveries(set(ids("delivery")))
        if s.get("topics"):
            out += [r for r in sh_topics() if r[2] != "admin-graphql-schema/2026-10"]
        if s.get("scopes"):
            out += sh_scopes_list() + sh_permission_tree_lists()
    elif platform == "salla":
        if s.get("openapi"):
            out += openapi_selected(salla_ops(select=set(src("openapi"))), path_specs(s["openapi"]))
        if s.get("answer"):
            out += answer_selected(salla_answers(set(src("answer"))), path_specs(s["answer"]), lambda a, b: a == b)
        for r in s.get("structure-answer", []):
            out += salla_structure_answer(r["identifier"], r["identifier"].split("structures/salla/", 1)[1])
        if s.get("delivery"):
            out += salla_deliveries(set(ids("delivery")))
        if s.get("topics"):
            out += salla_topics()
        if s.get("scopes"):
            out += salla_scopes()
    elif platform == "zid":
        if s.get("openapi"):
            out += openapi_selected(zid_ops(select=set(src("openapi"))), path_specs(s["openapi"]))
        if s.get("answer"):
            out += answer_selected(opc_answers("zid", src("answer")), path_specs(s["answer"]), endpoint_matches)
        if s.get("topics"):
            out += zid_topics()
        if s.get("scopes"):
            out += zid_scopes()
    elif platform == "woocommerce":
        for cls in ids("schema"):
            out += woo_schema_rows(cls)
        for fn in ids("function"):
            _done_fn.clear()
            got = literal_function(fn, None)
            if not got:
                miss.append((platform, "function", fn))
            out += got
        if s.get("topics"):
            out += woo_topics()
        if s.get("table"):
            out += woo_tables(names=set(ids("table")))
        if s.get("answer"):
            out += answer_selected(opc_answers("woocommerce", src("answer")), path_specs(s["answer"]), endpoint_matches)
        if s.get("scopes"):
            out += woo_scopes()
        for r in s.get("store-api", []):
            if r["identifier"] in ("cart", "all"):
                out += store_cart_rows()
            else:
                miss.append((platform, "store-api", r["identifier"]))
    elif platform == "bigcommerce":
        if s.get("answer"):
            out += answer_selected(opc_answers("bigcommerce", src("answer")), path_specs(s["answer"]), endpoint_matches)
    for ident in ids("list"):
        got = list_rows(platform, ident)
        if not got:
            miss.append((platform, "list", ident))
        out += got or []
    if s.get("topic"):
        want = set(ids("topic"))
        got = topic_rows(platform, want)
        named = {r[3].split(" ", 1)[1].split(" = ", 1)[0] for r in got}
        miss += [(platform, "topic", t) for t in sorted(want - named)]
        out += got
    for ident in ids("page"):
        got = page_rows(platform, ident)
        if not got:
            miss.append((platform, "page", ident))
        out += got
    known = {"gql", "delivery", "topics", "scopes", "list", "topic", "page", "openapi", "answer", "structure-answer",
             "schema", "function", "table", "store-api"}
    miss += [(platform, rd, r["identifier"]) for rd in s if rd not in known for r in s[rd]]
    return dedupe(out)


# --- counts against the sources' own ---------------------------------------------------------------------------------

def counts():
    """[(what, extracted, the source's own)]."""
    res = []
    for folder in (SH_ADMIN, "structures/shopify/payments-apps-graphql-schema/2026-10"):
        meta = json.load(open(os.path.join(SH, folder, "meta.json"), encoding="utf-8"))
        types = gql_types(folder)
        rows_ = gql_rows("shopify", "merchant API", folder)
        res.append((f"{folder}: types (meta.json counts.items)", sum(1 for r in rows_ if "." not in r[3]), meta["counts"]["items"]))
        by_kind = collections.Counter(t["kind"] for t in types)
        res.append((f"{folder}: types by kind (meta.json counts.by_kind)", dict(sorted(by_kind.items())), dict(sorted(meta["counts"]["by_kind"].items()))))
        members = sum(len(t.get(m) or []) for t in types for m in ("fields", "inputFields", "enumValues"))
        # an enum read as one row (gql_rows: none of its values states a meaning) counts its values, `ENUM (<n>): …`
        whole = sum(int(m.group(1)) for r in rows_ for m in [re.match(r"^ENUM \((\d+)\): ", r[4])] if m)
        res.append((f"{folder}: members (fields, input fields, enum values in items.jsonl)",
                    sum(1 for r in rows_ if "." in r[3]) + whole, members))
    ops = [json.loads(l) for l in open(os.path.join(SA, SALLA_OPS), encoding="utf-8")]
    meta = json.load(open(os.path.join(SA, os.path.dirname(SALLA_OPS), "meta.json"), encoding="utf-8"))
    sops = salla_ops()
    res.append(("salla docs-operations: documents (the design: 285)", len(ops), 285))
    res.append(("salla docs-operations: operations extracted, one per document", sum(1 for r in sops if r[4] == "operation"), len(ops)))
    defs = os.path.join(SA, "structures/salla/docs-dataschemas/definitions")
    dmeta = json.load(open(os.path.join(defs, "meta.json"), encoding="utf-8"))
    res.append(("salla docs-dataschemas definitions (the design: 409; a cross-check only)",
                sum(1 for l in open(os.path.join(defs, "items.jsonl"), encoding="utf-8") if l.strip()), dmeta["counts"]["definitions"]))
    res.append(("salla docs-dataschemas definitions: the design's number", dmeta["counts"]["definitions"], 409))
    pages = list(zid_pages())
    zops = zid_ops()
    res.append(("zid OpenAPI pages: operations extracted, one per path and method",
                sum(1 for r in zops if r[4] == "operation"),
                sum(len([m for m in v if isinstance(v, dict)]) for _, _, _, d in pages for v in (d.get("paths") or {}).values())))
    staff = [json.loads(l) for l in open(os.path.join(SA, "structures/salla/staff-permission-groups/demo@en/items.jsonl"), encoding="utf-8")]
    res.append(("salla staff permissions (the design: 201 in 16 groups)",
                (sum(1 for r in salla_scopes() if r[4] == "permission"), len(staff)),
                (sum(len(g["permissions"]) for g in staff), 16)))
    res.append(("woocommerce Version3 controllers defining get_item_schema (the design: 24)", len(list(woo_controllers())), 24))
    return res


# --- writing ---------------------------------------------------------------------------------------------------------

def write(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(COLS) + "\n")
        for r in rows:
            f.write("\t".join(K.esc(x) for x in r) + "\n")


USAGE = ("usage: domain_extract.py --skeleton [--platform P] | [--select FILE ...] [--platform P] | --counts | "
         "--show RECORD --part-name PART [--platform P]")


def usage_error(msg):
    print(f"{msg}: nothing read or written\n{USAGE}", file=sys.stderr)
    raise SystemExit(2)


def parse_args(argv):
    """{option: value} of the command line, or SystemExit (exit 2, nothing read or written) on anything else: an option
    this tool does not know, one without its value, a stray word, or --show beside a writing mode. `--opt=value` is read
    as `--opt value`."""
    flags, valued = {"--skeleton", "--counts"}, {"--select", "--platform", "--show", "--part-name"}
    out, i, args = {"--select": []}, 0, []
    for a in argv:
        args += a.split("=", 1) if a.startswith("--") and "=" in a else [a]
    while i < len(args):
        a = args[i]
        if a in flags:
            out[a] = True
            i += 1
        elif a in valued:
            if i + 1 >= len(args) or args[i + 1].startswith("--"):
                usage_error(f"{a} needs a value")
            if a == "--select":
                out[a].append(args[i + 1])
            else:
                out[a] = args[i + 1]
            i += 2
        else:
            usage_error(f"unknown argument {a!r}")
    modes = [m for m in ("--skeleton", "--counts", "--show") if m in out]
    if len(modes) > 1 or ("--show" in out and out["--select"]):
        usage_error(f"{', '.join(modes + (['--select'] if out['--select'] else []))} do not go together")
    if "--part-name" in out and "--show" not in out:
        usage_error("--part-name goes with --show")
    if "--show" in out and "--part-name" not in out:
        usage_error("--show needs --part-name")
    if "--platform" in out and out["--platform"] not in PLATFORMS:
        usage_error(f"--platform is one of {', '.join(PLATFORMS)}")
    return out


def show(record, part, plats, out=None):
    """A part's own extract rows, printed: its selection rows of select/RECORD.tsv, extracted again. It only prints:
    nothing under extract/ (or anywhere) is written."""
    out = out or sys.stdout
    rows_ = [r for r in read_select_rows(os.path.join(DOMAIN, "select", record + ".tsv")) if r.get("part") == part]
    if not rows_:
        raise SystemExit(f"select/{record}.tsv names no identifier for part {part}")
    sel = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in rows_:
        sel[r["platform"]][r["reader"]].append(r)
    out.write("\t".join(COLS) + "\n")
    unread = []
    for p in plats:
        for r in extract(p, sel, unread):
            out.write("\t".join(K.esc(x) for x in r) + "\n")
    for p, rd, ident in unread:
        print(f"not read: {p} {rd} {ident}", file=sys.stderr)
    return 0


def main(argv):
    a = parse_args(argv)
    plats = [a["--platform"]] if "--platform" in a else PLATFORMS
    if "--counts" in a:
        bad = 0
        for what, got, want in counts():
            ok = got == want
            bad += not ok
            print(f"{'ok  ' if ok else 'FAIL'}\t{what}\t{got}\t{want}")
        return 1 if bad else 0
    if "--show" in a:                 # a part's own extract rows: its selection rows, extracted again, printed only
        return show(a["--show"], a["--part-name"], plats)
    summary = collections.Counter()
    if "--skeleton" in a:
        for p in plats:
            rows = skeleton(p)
            write(os.path.join(DOMAIN, "extract/skeleton", f"{p}.tsv"), rows)
            for r in rows:
                summary[(p, r[1])] += 1
            print(f"{p}\t{len(rows)} rows -> studies/class-model/domain/extract/skeleton/{p}.tsv")
    else:
        files = a["--select"] or sorted(glob.glob(os.path.join(DOMAIN, "select/*.tsv")))
        sel = read_select(files)
        unread = []
        for p in plats:
            rows = extract(p, sel, unread)
            write(os.path.join(DOMAIN, "extract", f"{p}.tsv"), rows)
            for r in rows:
                summary[(p, r[1])] += 1
            print(f"{p}\t{len(rows)} rows -> studies/class-model/domain/extract/{p}.tsv")
    for (p, s_), n in sorted(summary.items()):
        print(f"  {p}\t{s_}\t{n}")
    for p, rd, ident in (unread if "--skeleton" not in a else []):
        print(f"not read: {p} {rd} {ident}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
