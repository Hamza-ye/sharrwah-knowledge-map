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
        out.append(row(platform, surface, src, n, tkind, t.get("description"),
                       K.key("observed-sh", path, t["at"], sha=K.json_sha(t))))
        for member in ("fields", "inputFields", "enumValues"):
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
    """One row per entry of a list a structure view holds, keyed by its `at` (observed-sh) or its line (the others)."""
    root = K.REPOS[repo]
    path = f"{folder}/{file}"
    out = []
    with open(os.path.join(root, path), encoding="utf-8") as f:
        for i, l in enumerate(x for x in f if x.strip()):
            r = json.loads(l)
            for name, desc in name_of(r):
                if repo == "observed-sh" and K.view_rows(path):
                    k = K.key(repo, path, r["at"], sha=K.json_sha(r))
                else:
                    k = K.key(repo, path, f"/{i}", sha=K.json_sha(r))
                out.append(row(platform, surface, folder.split("structures/", 1)[-1], f"{os.path.basename(folder)} {name}",
                               typ, desc if desc else desc_of(r), k))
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


def json_walk(v, p=""):
    yield p, v
    if isinstance(v, dict):
        for k, x in v.items():
            yield from json_walk(x, p + K.ptr(k))
    elif isinstance(v, list):
        for i, x in enumerate(v):
            yield from json_walk(x, p + K.ptr(i))


def instance_rows(platform, surface, source, endpoint, doc, keyf, seen, skip="", exclude=()):
    """One row per JSON path not yet seen for the endpoint: its type as seen, an example, and its key."""
    out = []
    for p, v in json_walk(doc):
        if skip and not p.startswith(skip):
            continue
        if p in exclude:
            continue
        jp = K.json_path(p[len(skip):] if skip else p)
        if (endpoint, jp) in seen:
            continue
        seen.add((endpoint, jp))
        out.append(row(platform, surface, source, f"{endpoint} {jp}", K.seen_type(v), K.example(v), keyf(p, v)))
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


def schema_rows(platform, surface, source, item, s, p, keyf, skeleton, top=False):
    out = []
    if not isinstance(s, dict):
        return out
    typ = schema_type(s)
    rel = top or "object" in typ or "$ref" in typ
    is_enum = isinstance(s.get("enum"), list)
    state = is_enum and STATE.search(item.rsplit(".", 1)[-1])
    if not skeleton or rel or state:
        out.append(row(platform, surface, source, item, typ + (" enum" if is_enum else ""),
                       s.get("description") or s.get("title") or "", keyf(p, s)))
    if is_enum and (not skeleton or state):
        meaning = {str(e.get("value")): e.get("description") or "" for e in s.get("x-apidog-enum") or [] if isinstance(e, dict)}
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
                                 lambda p, v, rel=rel: K.key("observed-sa", rel, p, sha=K.json_sha(v)), seen, exclude={""})
    return out


def opc_answers(platform, endpoints):
    out, seen = [], set()
    for aj in sorted(glob.glob(os.path.join(OPC, platform, "raw/runs/*/answers.jsonl"))):
        run = os.path.relpath(os.path.dirname(aj), OPC)
        for l in open(aj, encoding="utf-8"):
            r = json.loads(l)
            if not r.get("file"):
                continue
            ep = f"{r['method']} {r['host']}{K.opc_path(r)}"
            if not any(ep == e or (e.startswith("* ") and ep.split(" ", 1)[0] == e.split(" ")[1] and ep.endswith(e.split(" ", 2)[2]))
                       for e in endpoints):
                continue
            try:
                doc = json.load(open(os.path.join(OPC, run, r["file"]), encoding="utf-8"))
            except (OSError, ValueError):
                continue
            rel = f"{run}/{r['file']}"
            out += instance_rows(platform, "admin answer", run.split("/")[-1], ep, doc,
                                 lambda p, v, rel=rel: K.key("other-product-class", rel, p, sha=K.json_sha(v)), seen,
                                 exclude={""})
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
    out += view_list_rows("salla", "permission list", "observed-sa", sa + "staff-permission-groups/demo@en",
                          lambda r: [(p["name"], p.get("label")) for p in r.get("permissions") or []], "permission")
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
            enum = s.get("enum")
            is_rel = "object" in typ
            state = enum is not None and STATE.search(name)
            if not skeleton or is_rel or state:
                out.append(row("woocommerce", "merchant API", src, f"{fn} {item}", typ + (" enum" if enum is not None else ""),
                               s.get("description", "") if isinstance(s.get("description"), str) else "", woo_key(file, ln)))
            if enum is not None and (not skeleton or state):
                eln = s.lines.get("enum") if hasattr(s, "lines") else ln
                efile = getattr(s, "file", file)
                if isinstance(enum, PList):
                    for v, vl in zip(enum, enum.lines):
                        if isinstance(v, str):
                            out.append(row("woocommerce", "merchant API", src, f"{fn} {item} = {v}", "enum value", "",
                                           woo_key(efile, vl)))
                        elif isinstance(v, Expr):
                            out.append(row("woocommerce", "merchant API", src, f"{fn} {item} enum", "enum (expression)",
                                           str(v), woo_key(efile, vl)))
                            if resolve and v.call:
                                out.extend(literal_function(v.call, cls))
                elif isinstance(enum, Expr):
                    out.append(row("woocommerce", "merchant API", src, f"{fn} {item} enum", "enum (expression)", str(enum),
                                   woo_key(efile, eln or ln)))
                    for call in re.findall(r"(\$this->\w+|\b\w+)\s*\(", enum):
                        if resolve:
                            out.extend(literal_function(call, cls))
            walk(s.get("properties"), item + ".")
            if isinstance(s.get("items"), dict):
                walk(s["items"].get("properties"), item + "[].")
    walk(schema.get("properties"), "")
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
    if not rel:
        return []
    php = PHP(rel)
    i, end = php.function(name)
    out = []
    owner = (cls + "::" if call.startswith("$this->") else "") + name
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


def extract(platform, sel):
    s = sel.get(platform, {})
    ids = lambda reader: [r["identifier"] for r in s.get(reader, [])]
    out = []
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
            out += sh_scopes() + sh_permission_tree()
        if "business-entity-types" in ids("list"):
            out += sh_business_entity_types()
    elif platform == "salla":
        if s.get("openapi"):
            out += salla_ops(select=set(ids("openapi")))
        if s.get("answer"):
            out += salla_answers(set(ids("answer")))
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
            out += zid_ops(select=set(ids("openapi")))
        if s.get("answer"):
            out += opc_answers("zid", ids("answer"))
        if s.get("topics"):
            out += zid_topics()
        if s.get("scopes"):
            out += zid_scopes()
    elif platform == "woocommerce":
        for cls in ids("schema"):
            out += woo_schema_rows(cls)
        for fn in ids("function"):
            out += literal_function(fn, None)
        if s.get("topics"):
            out += woo_topics()
        if s.get("table"):
            out += woo_tables(names=set(ids("table")))
        if s.get("answer"):
            out += opc_answers("woocommerce", ids("answer"))
        if s.get("scopes"):
            out += woo_scopes()
    elif platform == "bigcommerce":
        if s.get("answer"):
            out += opc_answers("bigcommerce", ids("answer"))
        if "payment-gateways" in ids("list"):
            out += bc_gateways()
        if "contracting-entities" in ids("list"):
            out += bc_contracting()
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
        res.append((f"{folder}: members (fields, input fields, enum values in items.jsonl)", sum(1 for r in rows_ if "." in r[3]), members))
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
    for p in plats:
        for r in extract(p, sel):
            out.write("\t".join(K.esc(x) for x in r) + "\n")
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
        for p in plats:
            rows = extract(p, sel)
            write(os.path.join(DOMAIN, "extract", f"{p}.tsv"), rows)
            for r in rows:
                summary[(p, r[1])] += 1
            print(f"{p}\t{len(rows)} rows -> studies/class-model/domain/extract/{p}.tsv")
    for (p, s_), n in sorted(summary.items()):
        print(f"  {p}\t{s_}\t{n}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
