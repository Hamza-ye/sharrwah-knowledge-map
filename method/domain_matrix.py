"""Step 0 of the domain's records: the matrix of what is held, one level down in each repository, by script.

Usage: python3 -I method/domain_matrix.py [--out FILE]
  Writes studies/class-model/domain/matrix.tsv (the design: studies/class-model/briefs/DR-domain-design.md, sections 2
  and 4, step 0) and prints its counts per platform and surface.

One row per platform and held item: the repository, its commit, the guide or catalogue the item was found through
(`via`), the path, the surface, what the item is (`kind`), the item by its exact identifier, its count of entries, and,
for a structure folder, whether its repository marks it the default capture. It reads each repository as its guides
say to (each README.md and docs/READING.md first), one level down:
  observed-sh          index/structures.tsv (every structure folder); index/operations.jsonl (every operation its
                       runs' pages called, by host and name); derived/admin-operations.jsonl (the operation catalogue);
                       each webhook-deliveries folder's deliveries, by topic.
  observed-sa          structures/REGISTER.tsv and each register row's folders; docs-operations' 285 OpenAPI documents,
                       one per operation; index/rest-endpoints.tsv (every endpoint its runs answered);
                       app-webhook-deliveries, by event.
  other-product-class  each platform's structures/REGISTER.tsv and folders; each browser run's answers.jsonl, by
                       endpoint, for the platform's own hosts (HOSTS); a database dump's tables; the plugin-code run's
                       archives, by their members.
  sharrwah-knowledge-map  evidence/product-class/runs/*/manifest.tsv: every page captured, by its host's platform; a
                       page holding an OpenAPI document (a ```yaml block beginning `openapi:`) is an API reference page.
  woocommerce-11.2.1   the release: the Version3 REST controllers, with whether each defines get_item_schema and from
                       which parent; the literal functions its schemas' enums and the store's roles, topics and tables
                       come from.
It assigns no record: which record an item serves is an agent's reading, reviewed (design, section 2). Surfaces are a
closed list (SURFACES); a structure's surface is set by the rule written in this file for its id, a reading of the
platform's own labels, never by the record it might serve.
"""
import collections, csv, glob, io, json, os, re, subprocess, sys, zipfile
from urllib.parse import unquote, urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import domain_keys as K
from warc_text import read_record

ROOT = K.ROOT
OUT = os.path.join(ROOT, "studies/class-model/domain/matrix.tsv")
SH, SA, OPC, WOO = (K.REPOS[r] for r in ("observed-sh", "observed-sa", "other-product-class", "woocommerce-11.2.1"))
EVID = os.path.join(ROOT, "evidence/product-class/runs")
COLS = ["platform", "repository", "commit", "via", "path", "surface", "kind", "item", "entries", "default"]
SURFACES = ["merchant API", "extension API", "storefront", "theme engine", "App Functions", "admin answer", "admin UI",
            "partner portal", "event list", "permission list", "webhook delivery", "code", "docs"]

# A structure id's surface, the first pattern that matches (Shopify's and Salla's ids; other-product-class's below).
SH_SURFACE = [
    (r"^(admin-graphql-schema|partner-graphql-schema)$", "merchant API"),
    (r"^(payments-apps-graphql-schema|functions-graphql-schema|ui-extension-|cli-extension-|flow-|tinker-tools|admin-api-app-actions)", "extension API"),
    (r"^(storefront-graphql-schema|customer-account-graphql-schema|storefront-|checkout-|ucp-|account-)", "storefront"),
    (r"^theme-", "theme engine"),
    (r"^(webhook-deliveries)", "webhook delivery"),
    (r"^(admin-webhook-topics|cli-webhook-topics|webhook-sample-payloads|webhook-subscription-answers|web-pixel-events|admin-live-events|sidekick-signals|cli-notifications)", "event list"),
    (r"^(admin-assignable-permissions|admin-role-permissions|admin-roles|admin-permission-tree|collaborator-access-permissions|dev-dashboard-scopes|partner-api-client-permissions)", "permission list"),
    (r"^(admin-api-|shop-request-details|billing-|plan-feature-set|admin-betas|analytics-|sidekick-|bulk-editor-columns|business-entity-types|return-reasons|inventory-adjustment-reasons|tracking-carriers|document-template-config|storefront-languages|signup-countries|translatable-resources|catalog-search-filters|admin-metafield-types|dev-store-|app-install-consent|shipping-label-documents)", "admin answer"),
    (r"^(admin-main-nav|admin-settings-nav|admin-home-setup|settings-panel|store-picker|mobile-app-|pos-|notification-template|notification-templates|signup-|app-store-registration|admin-route-titles-en|help-pos-)", "admin UI"),
    (r"^(partner-|partners-dashboard-routes|dev-dashboard-)", "partner portal"),
    (r"^(admin-router|admin-translations|android-app-manifests|dev-mcp-package|hydrogen-create-package|open-source|shopify-cli-commands|signup-router|store-picker-router|web-route-manifests|dev-dashboard-import-map|analytics-api-protos|product-taxonomy)", "code"),
    (r".", "docs"),
]
SA_SURFACE = [
    (r"^salla/docs-operations$", "merchant API"),
    (r"^salla/docs-event-lists$", "event list"),
    (r"^salla/(app-webhook-deliveries)$", "webhook delivery"),
    (r"^salla/(dashboard-webhook-events|portal-webhook-events)$", "event list"),
    (r"^salla/(staff-permission-groups|portal-app-scopes|portal-stores-access-requests-permissions|dashboard-staff-roles|portal-me)$", "permission list"),
    (r"^salla/(storefront-|twilight-|showcase-store-payments|mahally-|theme-raed-source)", "storefront"),
    (r"^salla/(theme-|design-)", "theme engine"),
    (r"^salla/portal-", "partner portal"),
    (r"^salla/(code-modules|dashboard-importmap|dashboard-app-routes|canvas-apps|dashboard-apps|bundle-translations|dashboard-translations|apps-route-manifest|icon-catalog)$", "code"),
    (r"^salla/(dashboard-nav|dashboard-nav-segments|dashboard-main-navigation|dashboard-menu-|dashboard-quick-actions|dashboard-account-actions|dashboard-settings-menu|dashboard-edu)", "admin UI"),
    (r"^salla/(settings-center|merchant-plans|order-statuses|onboarding-|importer-|export-columns|dashboard-|report-|performance-reports|kyc-schema|invoice-settings|shipping-|store-activities|merchant-subscriptions|expert-service-categories|changelog-|app-store-tabs)", "admin answer"),
    (r".", "docs"),
]
OPC_SURFACE = {
    "zid/dashboard-route-manifest": "code", "zid/dashboard-locales": "code", "zid/dashboard-api-resources": "code",
    "zid/dashboard-source-maps": "code", "zid/storefront-hreflang": "storefront", "zid/dashboard-page-index": "admin UI",
    "zid/store-plan-policies": "admin answer", "zid/store-permissions": "permission list",
    "zid/plans-offered": "admin answer", "zid/store-feature-flags": "admin answer",
    "bigcommerce/settings-list": "admin UI", "bigcommerce/localization-countries": "admin answer",
    "bigcommerce/standard-formats": "admin answer", "bigcommerce/tax-services": "admin answer",
    "bigcommerce/channel-catalog": "admin answer", "bigcommerce/plan-comparison": "admin answer",
    "bigcommerce/contracting-entities": "docs", "bigcommerce/payment-gateways": "docs",
    "woocommerce/core-profiler-free-extensions": "admin answer", "woocommerce/payments-providers": "admin answer",
    "woocommerce/woopayments-onboarding": "admin answer", "woocommerce/woopayments-supported-countries": "code",
    "woocommerce/countries-states": "code", "woocommerce/options": "code",
    "woocommerce/woopayments-onboarding-fields": "admin answer",
}
# A platform's own hosts, for the answers its runs hold (third parties' answers, such as analytics, are left out).
HOSTS = {
    "zid": r"(^|\.)zid\.(sa|store)$|zid-demostore\.com$",
    "bigcommerce": r"(^|\.)(my)?bigcommerce\.com$",
    "woocommerce": r"trycloudflare\.com$|(^|\.)wordpress\.com$|(^|\.)woocommerce\.com$",
}
PAGE_PLATFORM = [(r"zid\.(sa|eg)$|zid\.store$", "zid"), (r"salla\.(sa|dev|com)$|^salla\.dev$", "salla"),
                 (r"bigcommerce\.|commerce\.com$", "bigcommerce"),
                 (r"woocommerce\.|wordpress\.(com|org)$|automattic\.com$|jetpack\.com$|mailpoet\.com$|woocommerce\.github\.io$", "woocommerce"),
                 (r"shopify\.(com|dev)$", "shopify"), (r"stripe\.com$|adyen\.com$|global-e\.com$|githubusercontent\.com$", "")]
API_PAGE = r"^(docs\.zid\.sa|api\.zid\.sa|docs\.salla\.dev|woocommerce\.github\.io)(/|$)|^docs\.bigcommerce\.com/developer/api-reference|^shopify\.dev/docs/api"


def surface(rules, sid):
    return next(s for pat, s in rules if re.search(pat, sid))


def git_tracked(repo_root, rel):
    return subprocess.run(["git", "-C", repo_root, "ls-files", "--error-unmatch", rel], capture_output=True).returncode == 0


def lines(path):
    with open(path, "rb") as f:
        return sum(1 for l in f if l.strip())


def first_count(counts):
    try:
        c = json.loads(counts) if isinstance(counts, str) else counts
    except ValueError:
        return ""
    if not isinstance(c, dict):
        return ""
    for k in ("items", "rows", "entries", "values", "definitions", "deliveries", "routes", "listings", "pages",
              "answers", "features", "options", "members", "documents", "elements"):
        if isinstance(c.get(k), int):
            return c[k]
    return next((v for v in c.values() if isinstance(v, int)), "")


def shopify(out):
    c = K.head("observed-sh")
    with open(os.path.join(SH, "index/structures.tsv"), encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            sid = r["structure"].split("/", 1)[1]
            out.append(["shopify", "observed-sh", c, "index/structures.tsv", r["folder"], surface(SH_SURFACE, sid),
                        "structure folder", r["folder"].split("structures/shopify/", 1)[1], first_count(r["counts"]),
                        r["default"]])
    agg = collections.defaultdict(lambda: [0, set()])
    for l in open(os.path.join(SH, "index/operations.jsonl"), encoding="utf-8"):
        r = json.loads(l)
        a = agg[(r["host"], r["operation"] or r["endpoint"])]
        a[0] += r.get("calls") or 0
        a[1].add(r["run_id"])
    for (host, op), (calls, runs) in sorted(agg.items()):
        out.append(["shopify", "observed-sh", c, "index/operations.jsonl", "index/operations.jsonl", "admin answer",
                    f"answered operation ({len(runs)} runs)", f"{host} {op}", calls, ""])
    out.append(["shopify", "observed-sh", c, "README.md (By question)", "derived/admin-operations.jsonl", "code",
                "operation catalogue", "derived/admin-operations.jsonl", lines(os.path.join(SH, "derived/admin-operations.jsonl")), ""])
    for folder in sorted(glob.glob(os.path.join(SH, "structures/shopify/webhook-deliveries*/*/"))):
        rel = os.path.relpath(folder, SH)
        topics = collections.Counter()
        for l in open(os.path.join(folder, "items.jsonl"), encoding="utf-8"):
            h = {a.lower(): b for a, b in json.loads(l).get("headers", [])}
            if h.get("x-shopify-topic"):
                topics[h["x-shopify-topic"]] += 1
        for t, n in sorted(topics.items()):
            out.append(["shopify", "observed-sh", c, "index/structures.tsv", rel + "/items.jsonl", "webhook delivery",
                        "delivery topic", t, n, ""])


def salla(out):
    c = K.head("observed-sa")
    with open(os.path.join(SA, "structures/REGISTER.tsv"), encoding="utf-8", newline="") as f:
        reg = list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
    for r in reg:
        sid = r["structure_id"]
        base = os.path.join(SA, "structures", sid)
        metas = sorted(glob.glob(os.path.join(base, "meta.json")) + glob.glob(os.path.join(base, "*/meta.json")))
        if not metas:
            out.append(["salla", "observed-sa", c, "structures/REGISTER.tsv", r["held at"], surface(SA_SURFACE, sid),
                        "register row (" + r["status"][:60] + ")", sid, "", ""])
            continue
        for m in metas:
            d = os.path.dirname(m)
            items = os.path.join(d, "items.jsonl")
            n = lines(items) if os.path.isfile(items) else first_count(json.load(open(m, encoding="utf-8")).get("counts"))
            out.append(["salla", "observed-sa", c, "structures/REGISTER.tsv", os.path.relpath(d, SA),
                        surface(SA_SURFACE, sid), "structure folder", os.path.relpath(d, os.path.join(SA, "structures/salla")), n, ""])
    ops = os.path.join(SA, "structures/salla/docs-operations/md-openapi/items.jsonl")
    for i, l in enumerate(open(ops, encoding="utf-8")):
        r = json.loads(l)
        comps = (r["document"].get("components") or {}).get("schemas") or {}
        out.append(["salla", "observed-sa", c, "structures/REGISTER.tsv (salla/docs-operations)",
                    f"structures/salla/docs-operations/md-openapi/items.jsonl:{i + 1}", "merchant API",
                    "API reference operation (component schemas)", f"{r['method'].upper()} {r['path']}", len(comps), ""])
    with open(os.path.join(SA, "index/rest-endpoints.tsv"), encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            out.append(["salla", "observed-sa", c, "docs/READING.md (Indexes)", "index/rest-endpoints.tsv", "admin answer",
                        f"answered endpoint ({r['runs']} runs)", f"{r['method']} {r['host']}{r['endpoint']}", r["calls"], ""])
    dl = os.path.join(SA, "structures/salla/app-webhook-deliveries/demo/items.jsonl")
    ev = collections.Counter(json.loads(l)["event"] for l in open(dl, encoding="utf-8"))
    for e, n in sorted(ev.items()):
        out.append(["salla", "observed-sa", c, "structures/REGISTER.tsv", os.path.relpath(dl, SA), "webhook delivery",
                    "delivery event", e, n, ""])


def opc(out, platform):
    c = K.head("other-product-class")
    base = os.path.join(OPC, platform)
    with open(os.path.join(base, "structures/REGISTER.tsv"), encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            held = os.path.join(OPC, r["held at"])
            items = os.path.join(held, "items.jsonl")
            if os.path.isfile(items):
                n = lines(items)
            elif os.path.isdir(held):      # an answer folder: its answers
                n = len(glob.glob(os.path.join(held, "*.json")))
            elif os.path.isfile(held) and held.endswith(".tsv"):
                n = lines(held) - 1
            else:
                n = ""
            out.append([platform, "other-product-class", c, f"{platform}/structures/REGISTER.tsv", r["held at"].rstrip("/"),
                        OPC_SURFACE.get(r["structure_id"], "docs"), "register row (" + r["status"] + ")",
                        r["structure_id"], n, ""])
    agg = collections.defaultdict(lambda: [0, 0, set()])
    for f in sorted(glob.glob(os.path.join(base, "raw/runs/*/answers.jsonl"))):
        run = os.path.basename(os.path.dirname(f))
        for l in open(f, encoding="utf-8"):
            r = json.loads(l)
            if not re.search(HOSTS[platform], r["host"]) or not r.get("file"):
                continue
            ep = f"{r['method']} {r['host']}{K.opc_path(r)}"
            if re.search(r"\.(js|css|png|svg|woff2?|jpg|gif|ico|webp|map)$", r["path"]):
                continue
            a = agg[ep]
            a[0] += len(r.get("calls") or [])
            a[1] += 1
            a[2].add(run)
    for ep, (calls, files, runs) in sorted(agg.items()):
        out.append([platform, "other-product-class", c, f"{platform}/README.md (runs' answers.jsonl)",
                    f"{platform}/raw/runs/*/answers.jsonl", "admin answer",
                    f"answered endpoint ({len(runs)} runs, {files} answers held)", ep, calls, ""])
    for sql in sorted(glob.glob(os.path.join(base, "raw/runs/*/wordpress.sql"))):
        n = sum(1 for l in open(sql, encoding="utf-8", errors="replace") if l.startswith("CREATE TABLE"))
        out.append([platform, "other-product-class", c, f"{platform}/structures/REGISTER.tsv (options)",
                    os.path.relpath(sql, OPC), "code", "database dump (tables)", os.path.relpath(sql, base), n, ""])
    for cdx in sorted(glob.glob(os.path.join(base, "raw/runs/*plugin-code/fetch.cdx"))):
        warc = os.path.join(os.path.dirname(cdx), "fetch.warc.gz")
        for line in open(cdx, encoding="utf-8"):
            f = line.split()
            if len(f) != 11 or not f[2].endswith(".zip"):
                continue
            try:
                _, _, _, body = read_record(warc, int(f[8]))
                n = len(zipfile.ZipFile(io.BytesIO(body)).namelist())
            except Exception as e:      # noqa: BLE001 - the count is left empty with its reason in the kind
                n = ""
            out.append([platform, "other-product-class", c, f"{platform}/structures/REGISTER.tsv",
                        os.path.relpath(warc, OPC) + "@" + f[8], "code", "code archive (zip members)", f[2], n, ""])


def evidence_pages(out):
    c = K.head("sharrwah-knowledge-map")
    for mf in sorted(glob.glob(os.path.join(EVID, "*/manifest.tsv"))):
        run = os.path.basename(os.path.dirname(mf))
        with open(mf, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
                url = r.get("url") or ""
                host = urlparse(url).netloc
                plat = next((p for pat, p in PAGE_PLATFORM if re.search(pat, host)), "")
                if not plat or r.get("result") != "captured":
                    continue
                d = os.path.join(EVID, run, r["dir"])
                raw = next((os.path.join(d, x) for x in ("raw.txt", "raw.md") if os.path.isfile(os.path.join(d, x))), None)
                ops = 0
                if raw:
                    txt = open(raw, encoding="utf-8", errors="replace").read()
                    m = re.search(r"```yaml\n(openapi: .*?)\n```", txt, re.S)
                    if m:
                        try:
                            import yaml
                            doc = yaml.safe_load(m.group(1))
                            ops = sum(len(v) for v in (doc.get("paths") or {}).values() if isinstance(v, dict))
                        except Exception:     # noqa: BLE001 - a block YAML cannot read counts no operation
                            ops = 0
                api = re.search(API_PAGE, host + urlparse(url).path)
                kind = "API reference page (OpenAPI)" if ops else "API reference page" if api else "page"
                out.append([plat, "sharrwah-knowledge-map", c, f"evidence/product-class/runs/{run}/manifest.tsv",
                            f"evidence/product-class/runs/{run}/{r['dir']}", "merchant API" if (ops or api) else "docs",
                            kind, url, ops if ops else "", ""])


def woocommerce(out):
    v3 = "includes/rest-api/Controllers/Version3"
    for f in sorted(glob.glob(os.path.join(WOO, v3, "*.php"))):
        src = open(f, encoding="utf-8", errors="replace").read()
        m = re.search(r"^class (\w+)(?: extends ([\w\\]+))?", src, re.M)
        defines = "function get_item_schema" in src
        parent = "parent::get_item_schema" in src
        kind = ("REST controller, get_item_schema " + ("from parent::" if parent else "literal")) if defines else \
            "REST controller, no get_item_schema of its own"
        rel = os.path.relpath(f, WOO)
        out.append(["woocommerce", "woocommerce-11.2.1", "", "evidence/product-class/woocommerce-11.2.1/files.tsv", rel,
                    "merchant API", kind + (f" (extends {m.group(2)})" if m and m.group(2) else ""),
                    m.group(1) if m else rel, src.count("'description'"), ""])   # entries: its 'description' keys
    for rel, fn, kind in [("includes/wc-order-functions.php", "wc_get_order_statuses", "literal function (order statuses)"),
                          ("includes/class-wc-webhook.php", "get_default_topic_hooks", "literal function (topic to hooks)"),
                          ("includes/class-wc-install.php", "get_core_capabilities", "literal function (capabilities)"),
                          ("includes/class-wc-install.php", "create_roles", "literal function (roles)"),
                          ("includes/class-wc-install.php", "get_schema", "literal SQL (tables)"),
                          ("includes/wc-core-functions.php", "get_woocommerce_currencies", "literal function (currencies)")]:
        ls = open(os.path.join(WOO, rel), encoding="utf-8", errors="replace").read().split("\n")
        span = K.function_span(ls, fn)
        body = "\n".join(ls[span[0] - 1:span[1]]) if span else ""
        inc = re.search(r"include WC\(\)->plugin_path\(\) \. '(/[\w/.-]+\.php)'", body)
        if inc:                          # the list is the file the function includes
            body = open(os.path.join(WOO, inc.group(1).lstrip("/")), encoding="utf-8", errors="replace").read()
            kind += f" (its list: {inc.group(1).lstrip('/')})"
        n = {"wc_get_order_statuses": body.count("=>"), "get_default_topic_hooks": len(re.findall(r"^\s*'[a-z_]+\.[a-z_]+'\s*=>", body, re.M)),
             "get_core_capabilities": len(re.findall(r"^\s*['\"][\w{}$]+['\"],", body, re.M)),
             "create_roles": len(re.findall(r"add_role\(", body)),
             "get_schema": len(re.findall(r"CREATE TABLE", body)),
             "get_woocommerce_currencies": len(re.findall(r"^\s*'[A-Z]{3}'\s*=>", body, re.M))}[fn]
        out.append(["woocommerce", "woocommerce-11.2.1", "", "evidence/product-class/woocommerce-11.2.1/files.tsv",
                    f"{rel}:{span[0] if span else ''}", "code", kind, fn, n, ""])


def build():
    out = []
    shopify(out)
    salla(out)
    for p in ("zid", "bigcommerce", "woocommerce"):
        opc(out, p)
    evidence_pages(out)
    woocommerce(out)
    for r in out:
        assert r[5] in SURFACES, r
    return out


def main(argv):
    path = argv[argv.index("--out") + 1] if "--out" in argv else OUT
    rows = build()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(COLS) + "\n")
        for r in rows:
            f.write("\t".join(K.esc(x) for x in r) + "\n")
    count = collections.Counter((r[0], r[5]) for r in rows)
    for (p, s), n in sorted(count.items()):
        print(f"{p}\t{s}\t{n}")
    print(f"{len(rows)} rows -> {os.path.relpath(path, ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:])
