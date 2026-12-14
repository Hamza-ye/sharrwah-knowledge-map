# Tests method/domain_matrix.py (studies/class-model/briefs/DR-domain-design.md, section 4, step 0): the matrix reads each
# repository one level down and reports the sources' own counts, each test naming what it checks against the source.
# Run: python3 -I method/test_domain_matrix.py
import collections, csv, glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import domain_matrix as M
import domain_keys as K

failures = []


def check(name, got, want):
    if got != want:
        failures.append(f"{name}: got {got!r}, want {want!r}")


def lines(p):
    return sum(1 for l in open(p, encoding="utf-8") if l.strip())


def main():
    rows = [dict(zip(M.COLS, r)) for r in M.build()]
    by = collections.defaultdict(list)
    for r in rows:
        by[(r["platform"], r["kind"].split(" (")[0])].append(r)

    check("every surface is on the closed list", sorted({r["surface"] for r in rows} - set(M.SURFACES)), [])
    check("every row names a platform, a repository, a path and an item",
          [r for r in rows if not (r["platform"] and r["repository"] and r["path"] and r["item"])][:1], [])
    check("no row assigns a record (no record column)", "record" in M.COLS, False)
    check("Shopify: one row per folder of index/structures.tsv",
          len(by[("shopify", "structure folder")]), lines(os.path.join(M.SH, "index/structures.tsv")) - 1)
    ops = {(json.loads(l)["host"], json.loads(l)["operation"] or json.loads(l)["endpoint"])
           for l in open(os.path.join(M.SH, "index/operations.jsonl"), encoding="utf-8")}
    check("Shopify: one row per host and operation of index/operations.jsonl",
          len(by[("shopify", "answered operation")]), len(ops))
    check("Shopify: the order journey's 762 deliveries, by topic",
          sum(int(r["entries"]) for r in by[("shopify", "delivery topic")] if "order-journeys" in r["path"]),
          sum(1 for l in open(glob.glob(os.path.join(M.SH, "structures/shopify/webhook-deliveries/*order-journeys/items.jsonl"))[0])
              if "X-Shopify-Topic" in l))
    check("Shopify: the admin schema's 2026-10 folder counts 3,716 types",
          next(r["entries"] for r in by[("shopify", "structure folder")] if r["item"] == "admin-graphql-schema/2026-10"), 3716)
    check("Salla: docs-operations' 285 documents, one row each", len(by[("salla", "API reference operation")]), 285)
    check("Salla: one row per endpoint of index/rest-endpoints.tsv",
          len(by[("salla", "answered endpoint")]), lines(os.path.join(M.SA, "index/rest-endpoints.tsv")) - 1)
    check("Salla: staff-permission-groups counts its 16 groups",
          next(r["entries"] for r in rows if r["item"] == "staff-permission-groups/demo@en"), 16)
    check("Salla: every register row is read",
          {r["item"].split("/")[0] for r in rows if r["platform"] == "salla" and r["via"] == "structures/REGISTER.tsv"
           and r["kind"] == "structure folder"} | {r["item"].split("/")[1] for r in rows if r["platform"] == "salla"
                                                   and r["kind"].startswith("register row")},
          {l.split("\t")[0].split("/")[1] for l in list(open(os.path.join(M.SA, "structures/REGISTER.tsv"), encoding="utf-8"))[1:]})
    for p in ("zid", "bigcommerce", "woocommerce"):
        check(f"{p}: one row per register row", len([r for r in rows if r["platform"] == p and r["kind"].startswith("register row")]),
              lines(os.path.join(M.OPC, p, "structures/REGISTER.tsv")) - 1)
    check("Zid: its API reference pages holding an OpenAPI document (this repository's runs)",
          len(by[("zid", "API reference page")]) and len([r for r in rows if r["platform"] == "zid" and r["kind"] == "API reference page (OpenAPI)"]), 53)
    check("Zid: its OpenAPI pages count one operation each",
          sorted({r["entries"] for r in rows if r["platform"] == "zid" and r["kind"] == "API reference page (OpenAPI)"}), [1])
    check("Zid: the ZidPay deposits answer is listed",
          any(r["item"] == "GET hermod.zid.sa/v1/managers/store/zidpay/deposits" for r in rows), True)
    check("WooCommerce: the 53 Version3 controllers, 24 defining get_item_schema",
          (len([r for r in rows if r["kind"].startswith("REST controller")]),
           len([r for r in rows if r["kind"].startswith("REST controller, get_item_schema")])), (53, 24))
    check("WooCommerce: 6 of them from parent::",
          len([r for r in rows if r["kind"].startswith("REST controller, get_item_schema from parent::")]), 6)
    check("WooCommerce: wc_get_order_statuses' seven statuses",
          next(r["entries"] for r in rows if r["item"] == "wc_get_order_statuses"), 7)
    check("WooCommerce: WooPayments' archive is counted by its members",
          isinstance(next(r["entries"] for r in rows if r["item"].endswith("woocommerce-payments.11.2.0.zip")), int), True)
    check("BigCommerce: its API reference pages in this repository's runs are listed",
          len(by[("bigcommerce", "API reference page")]) > 0, True)
    missing = []
    for r in rows:
        root = K.REPOS[r["repository"]]
        p = r["path"].split("@")[0] if r["repository"] == "other-product-class" else r["path"]
        p = p.rsplit(":", 1)[0] if p.rsplit(":", 1)[-1].isdigit() else p   # a line number, as file:line
        if "*" in p:
            continue
        if not os.path.exists(os.path.join(root, p)):
            missing.append(r["path"])
    check("every path the matrix names exists in its repository", missing[:3], [])

    if failures:
        print(f"{len(failures)} failed:\n  " + "\n  ".join(failures))
        sys.exit(1)
    print("all domain_matrix tests pass")


if __name__ == "__main__":
    main()
