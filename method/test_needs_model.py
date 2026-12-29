"""Tests of method/needs_model.py, written from its design alone, before any code (D: studies/class-model/briefs/
DR-needs-design.md; "D n" below is its section n). Each assertion names the check and the clause of D it tests.

Usage: python3 -I method/test_needs_model.py

The fixtures are made in a temporary folder: a small model (the order, the customer, and the payment transaction, which
is reached only by a relation), with the real tables' columns and real keys at a fixed commit, and pilots on it:
  BASE    every row type, every kind of move, a need of another kind: what must pass;
  LADDER  one need for each case of the status, D 3: what must be computed, and one violation a need for what must fail;
  RANK    needs whose reach is known by hand, their ids in the other order;
  BLIND   two pilots that differ only in what the blind file must not show;
  KAPPA   two readers' layers whose kappa and interval are worked out by hand;
and a sample/ beside three of them, which only `--also` reads (D 10);
  NAMES   BASE and rows that rows.tsv doesn't hold, which name its rows by id, one another, or nothing in reach (D 7).
A comment that begins "Question" gives the answer taken where D leaves one open.
Each expected set (of links marked, of items reached) is written by hand here, never computed from the script's output.
The names, needs and cells are made up: they say nothing of what a platform does.

The forms of the files are D 10's. Exits 1 on any failure.
"""
import atexit
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import domain_merge as M  # noqa: E402  (the real tables' columns and today's platforms)

SCRIPT = os.path.join(HERE, "needs_model.py")
CHECKS = ["C1", "C2", "N1", "N2", "N3", "N4", "N5", "D1", "D2", "D3", "L1", "L2", "I1", "A1", "V1"]   # D 9
NEEDS = ["id", "kind", "record", "capability", "need", "why", "reason", *M.PLATFORMS, "unmet", "unmet_kind",
         "unmet_met_by", "variability", "variability_reason", "alternative_to", "evidence", "scope", "status",
         "unmet_status"]                                                                              # D 2
TABLES = {"needs": NEEDS, "rows": ["id", "need", "target", "move_of"],
          "moves": ["event", "platform", "from_state", "to_state", "basis", "question"],
          "terms": ["id", "context", "term", "definition", "synonyms", "source"],
          "searches": ["need", "route", "phrasings", "read", "found"],
          "links": ["child", "child_version", "parent", "parent_version", "rule", "standing", "by", "date"]}
DESIGN = {"capabilities": ["capability", "name"], "contexts": ["context", "name", "records", "basis", "reason"],
          "context_map": ["id", "context_a", "context_b", "pattern", "fields", "reason"],
          "left_out": ["need", "reason"]}                                                             # D 10
REVIEW = {"suspects": ["changed", "child", "parent", "rule"],                                         # D 8, D 10
          "dependents": ["record", "item", "path", "listed"]}                                         # D 10
READER2 = ["need", "layer", "degree", "unmet", "evidence"]                                            # D 10
COLUMNS = {**TABLES, **DESIGN, **REVIEW}
ID = re.compile(r"\b(?:(?:DN|DR[A-Z]?)-[A-Z]{3}-\d+|DT-\d+|CTX-\d+|CX-\d+|decision-\d+)\b")
PROBLEM = re.compile(r"^(?P<file>\S+) (?P<id>\S.*?): (?P<check>[A-Z]\d): (?P<what>.+)$")              # D 8
LAST = re.compile(r"^(?P<check>[A-Z]\d) tested (?P<n>\d+): (?P<result>pass|fail|not tested)$")        # D 8

failures = []


def check(clause, what, ok, detail=""):
    """One assertion: `clause` names the check and the section of D, `what` the sentence of D that must hold."""
    if not ok:
        failures.append(f"[{clause}] {what}" + (f"\n      {detail}" if detail else ""))


def same(clause, what, got, want):
    check(clause, what, got == want, f"got  {got!r}\n      want {want!r}")


# --- the model ------------------------------------------------------------------------------------------------------

SH = "observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/admin-graphql-schema/2026-10/items.jsonl"
SA = "observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:structures/salla"
T = "/data/__schema/types/"
CATALOG = ("sharrwah-knowledge-map@6d9f54b0a8454c37646fae295e755dc52ead20d8:studies/class-model/standards-catalog.md L273 "
           "sha256:7bc1272a9b08fb15931f199646527ae618b3915fc5a1238cc57756fcdc5cecc7")     # a source that is no platform's
KEYS = {   # (platform, item) -> key; each resolves by structure (domain_keys.check_key) at its commit
    ("shopify", "Order"): f"{SH} {T}2305 sha256:5401e2014f720a76a2fd8899137e42850cb884edbd0f94976ba6e6f127a065d2",
    ("shopify", "Customer"): f"{SH} {T}991 sha256:72363f59759f12e8e750b7ba0e1b58571eb0a793f1c0bc45c5e15dc1147ebbd9",
    ("shopify", "OrderTransaction"): f"{SH} {T}2446 sha256:c52246c171f5a2a2b881a547f593ec57c0a3c0be4742b764628aec6cfd6cc59b",
    ("shopify", "OrderTransaction.order"): f"{SH} {T}2446 --in /fields/22 sha256:4d84f8f811036fc8f3d6e20523bb64775bda0b15a68eccccfd5ce3a9d9502057",
    ("shopify", "Order.totalPriceSet"): f"{SH} {T}2305 --in /fields/137 sha256:2b7792a48610bbbbd82d036951bb80d6e94891ab5b37cc80ab12d939cc5f2929",
    ("shopify", "Order.customer"): f"{SH} {T}2305 --in /fields/38 sha256:2731b050b1041367fbf969f13082d96a9c87902f6077a139a6d93bda7f5ba8a7",
    ("shopify", "Order.note"): f"{SH} {T}2305 --in /fields/81 sha256:9b0a1c4a85fbc78a524b87e213dd432494b52d6e2485efd961e9e5ced46c6d91",
    ("shopify", "Order.cancelReason"): f"{SH} {T}2305 --in /fields/9 sha256:9fcd07c42b613e14aee3cc4d063682ad76d7e5f426f53adb406a596ebf47ff6f",
    ("shopify", "Order.cancelledAt"): f"{SH} {T}2305 --in /fields/11 sha256:21abed90f68eb46514335defd75878d8ccce95607efc94a50a845b0a8ed4e955",
    ("shopify", "Order.closed"): f"{SH} {T}2305 --in /fields/20 sha256:d6c2f123392976b5591061f7b91b4060005be1be258cf4d446f31c2200a8d1fd",
    ("shopify", "Order.closedAt"): f"{SH} {T}2305 --in /fields/21 sha256:127ff7c770d30747a1f0a0df7ade9a0f2deb50fa8df2ff02e1df7f763162e48f",
    ("shopify", "Order.channelInformation"): f"{SH} {T}2305 --in /fields/17 sha256:1690b89f87beddff730849c37b6a98fa49f17bc572f5edbf378a14f2aef2af19",
    ("shopify", "Order.confirmationNumber"): f"{SH} {T}2305 --in /fields/22 sha256:bae34451c57d4df85d007dbdb1b9aaa92d82206f6530ad863b6289b06e9a534f",
    ("shopify", "Order.taxesIncluded"): f"{SH} {T}2305 --in /fields/128 sha256:cf5d86a35928695bbaac6dd7a5f0a3c84b1238345ed85ccfb65c9bb6b1a3912d",
    ("shopify", "Order.tags"): f"{SH} {T}2305 --in /fields/125 sha256:6507a71d876714060e81aaccec18fcb62b716b45e84e476c9c1108767ea22644",
    ("shopify", "Order.test"): f"{SH} {T}2305 --in /fields/129 sha256:f27d9bff53c703f47b60011179fbd40503d4a88b341f78f993f9de686876c017",
    ("shopify", "Customer.displayName"): f"{SH} {T}991 --in /fields/10 sha256:6c79edaa9f518af5fc3067416e8d4ae7a9dd25e8033a5d2276414b40f248d6fc",
    ("shopify", "Mutation.orderCancel"): f"{SH} {T}2267 --in /fields/311 sha256:1beb48953e07e0868d472a1b0e314af1b6f99b5e7e55b4a7a83bfe09e456308c",
    ("shopify", "OrderCancelReason.CUSTOMER"): f"{SH} {T}2327 --in /enumValues/0 sha256:de4bea71f5059b77909cd638e3f1da5acf07e58bf05c6f7a34ded7422a39b4b9",
    ("shopify", "WebhookSubscriptionTopic.ORDERS_CREATE"): f"{SH} {T}3703 --in /enumValues/48 sha256:4356d168fe6b35f48ccd27d13688d11ca5604cef331a8878452a073efa407bf1",
    ("shopify", "WebhookSubscriptionTopic.ORDERS_CANCELLED"): f"{SH} {T}3703 --in /enumValues/47 sha256:e6ac303fa48430d247527b6ff084783a765a1bd65c39886b2cac2b2b3d4c2014",
    ("shopify", "WebhookSubscriptionTopic.ORDERS_DELETE"): f"{SH} {T}3703 --in /enumValues/49 sha256:18d4b5efe4c5c16ac945c1f40618997a9211e111ebf4ebd306f237cf1dbd167c",
    ("shopify", "WebhookSubscriptionTopic.ORDERS_EDITED"): f"{SH} {T}3703 --in /enumValues/50 sha256:fd7a381c211ad651c143f8f3c8dbecac9cdb63c32528230c21eed797ae519950",
    ("salla", "GET /orders/{order_id} OrderDetails.amounts.total.amount"): f"{SA}/docs-operations/md-openapi/items.jsonl /4 --in /document/components/schemas/OrderDetails/properties/amounts/properties/total/properties/amount sha256:4a7f4067690711b2412e4792be1cca2560290728760119494a83eea1356ca488",
    ("salla", "GET /orders/{order_id} OrderDetails.status"): f"{SA}/docs-operations/md-openapi/items.jsonl /4 --in /document/components/schemas/OrderDetails/properties/status sha256:17eeece378be9f69fbb92657f95254c0627e11994e273d60a97eb38fdae9844a",
    ("salla", "partner@en order.created"): f"{SA}/portal-webhook-events/partner@en/items.jsonl /13 sha256:4e33adbcbd54de3c7602ed0d0f9b053fa320c11b7b6c99874d751eb485d36982",
    ("zid", "GET /v1/managers/store/orders/{order-id}/view DefaultOrderSerializer.payment_status"): "sharrwah-knowledge-map@c141290b1ef498db0bebab30e522877c9a9de03c:evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/067-docs.zid.sa/raw.txt L6-L3792 --in /components/schemas/DefaultOrderSerializer/properties/payment_status sha256:1564fceaf1bc316687cddb8f65fa3bb69e7c3d2d4779bbb7bf63638540b4be1e",
    ("salla", "partner@en order.cancelled"): f"{SA}/portal-webhook-events/partner@en/items.jsonl /17 sha256:a40d2ffc0a374b3d586fb1bdced65eee7dd77a927a55ede3eea520e18690fe41",
}
LISTED, PAGE = "stated in a complete list", "stated on a page"
HELD_ZID = "GET /v1/managers/store/orders/{order-id}/view DefaultOrderSerializer.payment_status"
SA_TOTAL = "GET /orders/{order_id} OrderDetails.amounts.total.amount"


def name(key):
    """A key as a link names it: its repository, path and locator (with its --in, the locator's place inside the value),
    without the commit and the sha256 (D 7)."""
    return re.sub(r"@[0-9a-f]+:", ":", key.rsplit(" sha256:", 1)[0], count=1)


def entry(platform, item):
    return f"{platform} {item} <- {KEYS[platform, item]}"


def row(f, rid, name, held=(), absent=(), realized="", **kv):
    """One row of the model's table `f`: `name` its own words, `held` the (platform, item) it is held by."""
    name_col = {"records": "record", "fields": "field", "states": "state", "events": "transition", "extensions": "point",
                "settings": "setting", "rules": "rule", "actors": "action"}[f]
    r = {h: "" for h in M.merged_head(f)}
    r.update({p: "- | not held" for p in M.PLATFORMS})
    r.update({p: "the item looked for | absent from a complete list at its commit" for p in absent})
    for p, item in held:
        r[p] = f"{item} | {LISTED}" + (f" | {realized}" if realized and p == "shopify" else "")
    r.update({"id": rid, name_col: name, "scope": "general", "status": "open",
              "evidence": " ;; ".join(entry(p, i) for p, i in held)})
    if f == "records":
        r["hub"] = rid.split("-")[1]
    else:
        r["record"] = kv.pop("record", "DR-" + rid.split("-")[1] + "-1")
    if len(held) > 1:
        r.update({"basis": "declared meaning: " + ", ".join(p for p, _ in held), "meanings": "same", "status": "established"})
    r.update(kv)
    r["part"] = r["id"] if f == "records" else r["record"]
    return r


S, OTHERS = "shopify", ["salla", "zid", "woocommerce", "bigcommerce"]
CAPS = [("CM-ORD-001", "C", "ORD", "Orders: the store's orders", ""),
        ("CM-ORD-004", "C", "ORD", "Order cancellation", "CM-ORD-001"),
        ("CM-ORD-013", "C", "ORD", "Notes on an order", "CM-ORD-001"),
        ("CM-CUS-001", "D", "CUS", "Customer records", ""),
        ("CM-PAY-020", "C", "PAY", "Payment transactions on an order", "CM-ORD-001")]


def base_model():
    """{file: [row]}: three small records. The payment transaction is reached only by its field that points at the
    order (D 2, `target`). DRR-ORD-1's text names a row by id (D 7, `names`)."""
    return {
        "records": [
            row("records", "DR-ORD-1", "the order", [(S, "Order")], cap_ids="CM-ORD-001;CM-ORD-004;CM-ORD-013;CM-CUS-001"),
            row("records", "DR-CUS-1", "the customer", [(S, "Customer")], cap_ids="CM-CUS-001"),
            row("records", "DR-PAY-1", "the payment transaction", [(S, "OrderTransaction")], cap_ids="CM-PAY-020;CM-ORD-001")],
        "fields": [
            row("fields", "DRF-ORD-1", "the order's total", [(S, "Order.totalPriceSet"), ("salla", SA_TOTAL)], kind="money",
                shape="one amount in the store's currency, or two", meanings="differ", status="varies"),
            row("fields", "DRF-ORD-2", "the customer who placed the order", [(S, "Order.customer")], kind="relation"),
            row("fields", "DRF-ORD-3", "the note on the order", [(S, "Order.note")], kind="value"),
            row("fields", "DRF-ORD-4", "why the order was cancelled", [(S, "Order.cancelReason")], kind="value"),
            row("fields", "DRF-ORD-5", "the channel the order came from", [(S, "Order.channelInformation")], kind="relation"),
            row("fields", "DRF-ORD-6", "a second number shown for the order", [(S, "Order.confirmationNumber")], kind="value"),
            row("fields", "DRF-CUS-1", "the customer's full name", [(S, "Customer.displayName")], kind="value"),
            row("fields", "DRF-PAY-1", "the order the transaction is on", [(S, "OrderTransaction.order")], kind="relation")],
        "states": [
            row("states", "DRS-ORD-1", "open", [(S, "Order.closed")]),
            row("states", "DRS-ORD-2", "cancelled (by the merchant): final", [(S, "Order.cancelledAt")]),
            row("states", "DRS-ORD-3", "open → cancelled", [(S, "Order.cancelledAt")]),
            row("states", "DRS-ORD-4", "closed", [(S, "Order.closedAt")])],
        "events": [
            row("events", "DRE-ORD-1", "an order is placed", [(S, "WebhookSubscriptionTopic.ORDERS_CREATE"),
                                                              ("salla", "partner@en order.created")],
                basis="role: shopify, salla", status="inferred"),
            row("events", "DRE-ORD-2", "an order becomes cancelled", [(S, "WebhookSubscriptionTopic.ORDERS_CANCELLED")]),
            row("events", "DRE-ORD-3", "an order is deleted", [(S, "WebhookSubscriptionTopic.ORDERS_DELETE")]),
            row("events", "DRE-ORD-4", "an order's lines are edited", [(S, "WebhookSubscriptionTopic.ORDERS_EDITED")])],
        "extensions": [row("extensions", "DRX-ORD-1", "a check on the order before it is placed", absent=M.PLATFORMS,
                           reads_or_changes="changes: refuses the order", authority="an app")],
        "settings": [row("settings", "DRT-ORD-1", "the hours in which the store takes orders", absent=M.PLATFORMS,
                         setting_scope="store")],
        "rules": [row("rules", "DRR-ORD-1", "the total of DRF-ORD-1 holds the taxes", [(S, "Order.taxesIncluded")],
                      kind="invariant")],
        "actors": [row("actors", "DRA-ORD-1", "cancels an order", [(S, "Mutation.orderCancel")], actor="merchant",
                       authority="a staff permission")],
        # a quality row is not a mechanism: N1 counts it and leaves it out (D 10)
        "qualities": [{"id": "DRQ-ORD-1", "record": "DR-ORD-1", "cap_id": "CM-ORD-001", "platform": S, "quality": "a deleted order",
                       "value": "Order.closed", "kind": "data keeping", "evidence": entry(S, "Order.closed"), "part": "DR-ORD-1"}],
    }


# --- the pilots -----------------------------------------------------------------------------------------------------

NOT_READ = "- | not read | -"


def need(nid, text, shopify="", kind="need", capability="CM-ORD-001", others=None, **kv):
    """One line of needs.tsv, its computed columns empty: only the script writes them (D 2)."""
    n = {h: "" for h in NEEDS}
    n.update(id=nid, kind=kind, record="DR-" + nid.split("-")[1] + "-1", need=text)
    if kind == "need":
        n.update(capability=capability, why=f"without it, {text} fails", shopify=shopify, reason="the capability it serves",
                 variability="optional, by the merchant")
        n.update({p: NOT_READ for p in OTHERS})
        n.update(others or {})
    n.update(kv)
    return n


def search(nid, phrasings="ending an order ;; cancel order reason ;; why was it cancelled"):
    return {"need": nid, "route": "the guides, the help center's tree, the lookup", "phrasings": phrasings,
            "read": "the first ten results of each", "found": "nothing that serves the rest"}


def rows_of(nid, *ids, **kv):
    return [dict({"id": i, "need": nid, "target": "", "move_of": ""}, **kv.get(i.replace("-", "_"), {})) for i in ids]


def base_pilot():
    absent_all = {p: "none | none | DRT-ORD-1, DRX-ORD-1" for p in OTHERS}
    return {
        "needs": [
            need("DN-ORD-1", "a merchant knows what each order is worth", "core | full | DRF-ORD-1",
                 others={"salla": "core | full | DRF-ORD-1"}, variability="common",
                 variability_reason="DRF-ORD-1: a store can't charge for an order whose worth it doesn't know"),
            need("DN-ORD-2", "a merchant knows who placed an {order}", "core | full | DRF-ORD-2", capability="CM-CUS-001",
                 variability_reason="DRF-ORD-2: an order can be placed by someone the store doesn't know"),
            need("DN-ORD-3", "a merchant follows each {order} from when it is placed until it ends",
                 "core | full | DR-ORD-1, DRS-ORD-1",
                 others={"salla": "core | partial | DRE-ORD-1 | by role"}, variability="common",
                 variability_reason="DR-ORD-1: a store can't serve an order it can't follow"),
            need("DN-ORD-4", "a merchant ends an order that won't be served", "core | partial | DRF-ORD-4",
                 capability="CM-ORD-004", unmet="the buyer reads why the order ended", unmet_kind="part",
                 variability_reason="DRA-ORD-1: a store can leave every order to be served",
                 evidence=entry(S, "OrderCancelReason.CUSTOMER")),
            need("DN-ORD-5", "a second number for the order", kind="not known",
                 reason="its sources don't say who reads it: is it for the buyer?"),
            need("DN-ORD-6", "a merchant takes orders only while the store can serve them", "buildable | none | DRX-ORD-1",
                 others=absent_all, unmet="taking orders only in set hours", unmet_kind="part",
                 variability_reason="DRT-ORD-1: a store can leave it unset"),
            need("DN-CUS-1", "a merchant recognizes a returning {customer}", "core | full | DR-CUS-1", capability="CM-CUS-001",
                 variability="common", variability_reason="DR-CUS-1: a store can't greet a buyer it doesn't recognize")],
        "rows": rows_of("DN-ORD-1", "DRF-ORD-1", "DRR-ORD-1")
        + rows_of("DN-ORD-2", "DRF-ORD-2", DRF_ORD_2={"target": "DR-CUS-1"})
        + rows_of("DN-ORD-3", "DR-ORD-1", "DRS-ORD-1", "DRS-ORD-4", "DRE-ORD-1", "DRE-ORD-3", "DRE-ORD-4", "DRF-ORD-3", "DRF-ORD-5",
                  DRF_ORD_5={"target": "none: ChannelInformation"},
                  DRE_ORD_4={"move_of": "none: it changes the order's lines, not its state"})
        + rows_of("DN-ORD-4", "DRF-ORD-4", "DRS-ORD-2", "DRS-ORD-3", "DRE-ORD-2", "DRA-ORD-1",
                  DRS_ORD_3={"move_of": "DRE-ORD-2"})
        + rows_of("DN-ORD-5", "DRF-ORD-6") + rows_of("DN-ORD-6", "DRX-ORD-1", "DRT-ORD-1")
        + rows_of("DN-CUS-1", "DR-CUS-1", "DRF-CUS-1") + rows_of("", "DRF-PAY-1", DRF_PAY_1={"target": "DR-ORD-1"}),
        "moves": [move("DRE-ORD-1", "before creation", "DRS-ORD-1"),
                  move("DRE-ORD-1", "before creation", "DRS-ORD-1", platform="salla"),
                  move("DRE-ORD-2", "DRS-ORD-1, DRS-ORD-4", "DRS-ORD-2", basis="by rule"),
                  move("DRE-ORD-3", "not stated", "after deletion", question="from which states can an order be deleted?")],
        "terms": TERMS, "searches": [search("DN-ORD-4"), search("DN-ORD-6")], "links": [],
        "capabilities": [{"capability": "CM-ORD-001", "name": "Keep and follow the store's orders"},
                         {"capability": "CM-ORD-004", "name": "Cancel an order"}],
        "contexts": [context("CTX-1", "Orders", "DR-ORD-1, DR-PAY-1"), context("CTX-2", "Customers", "DR-CUS-1", basis="reading")],
        "context_map": [{"id": "CX-1", "context_a": "CTX-2", "context_b": "CTX-1", "pattern": "Customer/Supplier Development",
                         "fields": "DRF-ORD-2", "reason": "the order names its customer"}],
        "left_out": [], "suspects": expected_lines(EXPECTED), "dependents": DEPENDENTS, "decision-1": decision()}


# review/dependents.tsv of BASE, by hand (D 10): what each record that has needs reaches, its own rows left out
DEPENDENTS = [dict(zip(REVIEW["dependents"], x)) for x in (
    ("DR-ORD-1", "DRF-PAY-1", "DR-ORD-1 > DRF-PAY-1", "before"),
    ("DR-ORD-1", "DN-ORD-1", "DR-ORD-1 > DRF-ORD-1 > DN-ORD-1", "before"),
    ("DR-ORD-1", "DN-ORD-2", "DR-ORD-1 > DRF-ORD-2 > DN-ORD-2", "before"),
    ("DR-ORD-1", "DN-ORD-3", "DR-ORD-1 > DN-ORD-3", "before"),
    ("DR-ORD-1", "DN-ORD-4", "DR-ORD-1 > DRF-ORD-4 > DN-ORD-4", "before"),
    ("DR-ORD-1", "DN-ORD-6", "DR-ORD-1 > DRX-ORD-1 > DN-ORD-6", "before"),
    ("DR-ORD-1", "CX-1", "DR-ORD-1 > DRF-ORD-2 > CX-1", "after"),
    ("DR-ORD-1", "decision-1", "DR-ORD-1 > DRF-ORD-3 > decision-1", "after"),
    ("DR-CUS-1", "DN-CUS-1", "DR-CUS-1 > DN-CUS-1", "before"),
    ("DR-CUS-1", "DRF-ORD-2", "DR-CUS-1 > DRF-ORD-2", "before"),
    ("DR-CUS-1", "DN-ORD-2", "DR-CUS-1 > DRF-ORD-2 > DN-ORD-2", "before"),
    ("DR-CUS-1", "CX-1", "DR-CUS-1 > DRF-ORD-2 > CX-1", "before"))]


def context(cid, name_, records, basis="tested"):
    return {"context": cid, "name": name_, "records": records, "basis": basis, "reason": "its words have one meaning"}


def term(tid, ctx, word, definition, source, synonyms=""):
    return {"id": tid, "context": ctx, "term": word, "definition": definition, "synonyms": synonyms, "source": source}


TERMS = [   # each quote stands in the value its key names; the last one's source is no platform's (D 10)
    term("DT-1", "CTX-1", "order", 'what a buyer asks a store for: "request to purchase one or more products from a store"',
         entry(S, "Order"), "salla: طلب ;; zid: order"),
    term("DT-2", "CTX-2", "customer", '"Information about a customer of the shop", kept by the store', entry(S, "Customer"), "salla: عميل"),
    term("DT-3", "CTX-1", "capability", '"A particular ability or capacity that a business may possess"', f"the catalog <- {CATALOG}")]
CONTEXT, OPTIONS, OUTCOME, PROS = ("Context and Problem Statement", "Considered Options", "Decision Outcome", "Pros and Cons of the Options")
TOTALS = ("One total, in one currency", "Two totals, one for each currency")


def decision(status="proposed", affects=("DN-ORD-1", "DRF-ORD-3"), order=(CONTEXT, OPTIONS, OUTCOME, PROS), inline=False,
             evidence=("DRF-ORD-1 holds one amount", f"it stands at `{KEYS['salla', SA_TOTAL]}`")):
    """A decision record in MADR's form, 4.0.0: its options are the bullets of Considered Options, each with a heading of
    its own under Pros and Cons; `affects` is a list in the front matter, in either of YAML's two forms."""
    ids = f" [{', '.join(affects)}]" if inline else "".join(f"\n  - {a}" for a in affects)
    body = {CONTEXT: "Is an order's total one amount, or one in each currency?", OPTIONS: "\n".join(f"* {o}" for o in TOTALS),
            OUTCOME: f'Chosen option: "{TOTALS[1]}", because the buyer pays in one and the merchant counts in the other.',
            PROS: "\n\n".join(f"### {o}\n\n* Good, because {e}" for o, e in zip(TOTALS, evidence))}
    return (f'---\nstatus: "{status}"\ndate: 2026-12-28\ndecision-makers: the modeller\naffects:{ids}\n---\n\n'
            "# How an order's total is kept\n\n" + "\n\n".join(f"## {h}\n\n{body[h]}" for h in order) + "\n")


def move(event, start, end, basis="stated", question="", platform="shopify"):
    return {"event": event, "platform": platform, "from_state": start, "to_state": end, "basis": basis, "question": question}


# LADDER: (id, Shopify's cell, the other platforms' cells, searched, status, unmet_status or None where D doesn't say);
# MET is each one's unmet_met_by, empty where it isn't there
MET = {13: "salla: DRF-ORD-13", 14: "salla: DRF-ORD-14 | part: the first half ;; left: the second half",
       15: "salla: DRF-ORD-15 | part: the first half ;; zid: DRF-ORD-15 | part: the second half",
       16: "salla: DRF-ORD-16"}
NONE_ALL = {p: "none | none" for p in OTHERS}
LADDER = [
    (1, "core | full", {}, False, "fitted", None),
    (2, "configuration | full", {}, False, "fitted", None),
    (3, "extension it names | full", {}, False, "fitted", None),
    (4, "core | partial", {}, True, "fitted in part", "unread"),
    (5, "configuration | partial", NONE_ALL, True, "fitted in part", "candidate gap"),
    (6, "extension it names | partial", NONE_ALL, True, "fitted in part", "candidate gap"),
    (7, "buildable | none", NONE_ALL, True, "candidate gap", "candidate gap"),
    (8, "none | none", NONE_ALL, True, "candidate gap", "candidate gap"),
    (9, "none | none", dict(NONE_ALL, zid=NOT_READ), True, "unread", "unread"),
    (10, "buildable | none", dict(NONE_ALL, salla="core | partial"), True, "unread", "unread"),
    (11, "core | partial", {}, False, "unread", None),
    (12, "none | none", NONE_ALL, False, "unread", None),
    (13, "core | partial", dict(NONE_ALL, salla="core | full"), True, "fitted in part", "misfit"),
    (14, "buildable | none", {"salla": "core | partial"}, True, "misfit in part", "misfit in part"),
    (15, "none | none", dict(NONE_ALL, salla="core | partial", zid="configuration | partial"), True, "misfit", "misfit"),
    (16, "core | partial", {"salla": "core | full"}, False, "unread", None),
]
UNSEARCHED = {"DN-ORD-11", "DN-ORD-12", "DN-ORD-16"}


def ladder(only=None):
    """(model, pilot): one need a case, each with one row of its own whose cells agree with it (D 3)."""
    m, p = {f: [] for f in M.ROW_FILES}, {f: [] for f in TABLES}
    p["capabilities"] = []
    m["records"] = [r for r in base_model()["records"] if r["id"] == "DR-ORD-1"]
    p["rows"] += rows_of("DN-ORD-1", "DR-ORD-1")
    for n, sh, others, searched, _, _ in LADDER:
        if only and n not in only:
            continue
        rid, nid = f"DRF-ORD-{n}", f"DN-ORD-{n}"
        cells = {q: (v if v == NOT_READ else f"{v} | {rid}") for q, v in others.items()}
        held = [(S, "Order.tags")] if sh.split(" |")[0] not in ("buildable", "none") else []
        held += [(q, "GET /orders/{order_id} OrderDetails.status") for q, v in others.items() if v.startswith("core")]
        held += [(q, HELD_ZID) for q, v in others.items() if v.startswith("configuration")]
        m["fields"].append(row("fields", rid, f"the thing of case {n}", held, [q for q, v in others.items() if v == "none | none"],
                               kind="value"))
        nd = need(nid, f"a merchant keeps the thing of case {n}", f"{sh} | {rid}", others=cells,
                  variability_reason=f"{rid}: a store can run without it")
        if "full" not in sh:
            nd.update(unmet=f"the rest of case {n}", unmet_kind="part", unmet_met_by=MET.get(n, ""))
        p["needs"].append(nd)
        p["rows"] += rows_of(nid, rid)
        if searched:
            p["searches"].append(search(nid))
    return m, p


# --- writing, running, reading --------------------------------------------------------------------------------------

_TMP = []


def tmp():
    if not _TMP:
        _TMP.append(tempfile.mkdtemp(prefix="needs-"))
        atexit.register(shutil.rmtree, _TMP[0], True)
    return tempfile.mkdtemp(dir=_TMP[0])


class Pilot:
    """A pilot's folder (tables/, design/, views/, review/) and the model it reads (D 10)."""

    def __init__(self, model=None, tables=None, caps=CAPS):
        self.top = tmp()
        self.dir, self.model = os.path.join(self.top, "pilot"), os.path.join(self.top, "class-model", "domain")
        for d in ("tables", "design", "views", "review"):
            os.makedirs(os.path.join(self.dir, d))
        self.write_model(model if model is not None else base_model(), caps)
        for name_, rows in (tables if tables is not None else base_pilot()).items():
            self.write(name_, rows)

    def write_model(self, model, caps=CAPS):
        self.rows = model
        for f in M.ITEM_FILES:
            M.write_tsv(os.path.join(self.model, f + ".tsv"), M.merged_head(f), model.get(f, []))
        head = ["cap_id", "domain", "area", "capability", "parent", "note", "part"]
        M.write_tsv(os.path.join(os.path.dirname(self.model), "merged", "capabilities.tsv"), head, [dict(zip(head, c)) for c in caps])

    def edit_model(self, rid, **kv):
        for rows in self.rows.values():
            for r in rows:
                if r["id"] == rid:
                    r.update(kv)
        self.write_model(self.rows)

    def path(self, name):
        folder = "design" if name in DESIGN or name.startswith("decision-") else "review" if name in REVIEW else "tables"
        return os.path.join(self.dir, folder, name + (".md" if name.startswith("decision-") else ".tsv"))

    def write(self, name, rows):
        """A table from its rows; a decision record from its text."""
        if isinstance(rows, str):
            with open(self.path(name), "w", encoding="utf-8") as f:
                f.write(rows)
        else:
            M.write_tsv(self.path(name), COLUMNS[name], rows)

    def remove(self, *names):
        for n in names:
            os.remove(self.path(n))

    def read(self, name):
        if not os.path.isfile(self.path(name)):
            return []
        head, rows = M.read_tsv(self.path(name))
        return [dict(zip(head, r)) for r in rows]

    def edit(self, name, where, **kv):
        """Change the lines whose first column (or whole-line test) is `where`."""
        rows = self.read(name)
        for r in rows:
            if where(r) if callable(where) else next(iter(r.values())) == where:
                r.update(kv)
        self.write(name, rows)

    def sample(self, needs, rows, searches=()):
        """sample/, beside tables/: its three tables stand in it directly (D 10). Returns the folder, for `--also`."""
        folder = os.path.join(self.dir, "sample")
        for name_, lines in (("needs", needs), ("rows", rows), ("searches", searches)):
            M.write_tsv(os.path.join(folder, name_ + ".tsv"), TABLES[name_], list(lines))
        return folder

    def run(self, *args, script=SCRIPT, env=None):
        a = [sys.executable, "-I", script, *args, "--dir", self.dir, "--model", self.model]
        return Run(subprocess.run(a, cwd=ROOT, capture_output=True, text=True, timeout=120, env=dict(os.environ, **(env or {}))))

    def copy(self):
        p = object.__new__(Pilot)
        p.top = tmp()
        shutil.rmtree(p.top)
        shutil.copytree(self.top, p.top)
        p.dir, p.model = os.path.join(p.top, "pilot"), os.path.join(p.top, "class-model", "domain")
        p.rows = {f: [dict(r) for r in rows] for f, rows in self.rows.items()}
        return p


class Run:
    def __init__(self, p):
        self.code, self.out, self.err = p.returncode, p.stdout, p.stderr
        self.lines = [ln.rstrip() for ln in p.stdout.splitlines() if ln.strip()]
        self.last = {m["check"]: m["result"] for m in map(LAST.match, self.lines) if m}
        self.problems = [m.groupdict() for m in map(PROBLEM.match, self.lines) if m]

    def ids(self, chk=None):
        """The ids problem lines name, of one check or of any."""
        return {p["id"] for p in self.problems if chk in (None, p["check"])}

    def named(self):
        """The checks the last line of all names."""
        return set(re.findall(r"\b[A-Z]\d\b", self.lines[-1])) if self.lines else set()

    def tail(self):
        return f"exit {self.code}; the end of its output: {(self.out + self.err).strip()[-500:]!r}"


def tree(folder):
    """{path: sha256} of every file under a folder."""
    out = {}
    for d, _, names in os.walk(folder):
        for n in names:
            with open(os.path.join(d, n), "rb") as f:
                out[os.path.relpath(os.path.join(d, n), folder)] = hashlib.sha256(f.read()).hexdigest()
    return out


def passes(p, chk, clause, what, **kw):
    """`check --only <chk>` exits 0 and the check's last line says pass (D 8, D 10)."""
    r = p.run("check", "--only", chk, **kw)
    check(clause, f"{what}: must pass", r.code == 0 and r.last == {chk: "pass"} and not r.problems, r.tail())


def fails(p, chk, clause, violations, *more):
    """`check --only <chk>` exits 1, the check's last line says fail, and each id of `violations` has its problem line."""
    r = p.run("check", "--only", chk, *more)
    check(clause, f"{chk} on a folder that breaks it: exit 1 and a last line that says fail",
          r.code == 1 and r.last == {chk: "fail"}, r.tail())
    for rid, what in violations.items():
        check(clause, f"MUST FAIL: {what} ({rid}): its line is `<file> <id>: {chk}: <what is wrong>`", rid in r.ids(chk), r.tail())
    return r


def not_tested(p, chk, clause, what):
    """`check --only <chk>` prints `<chk> tested <n>: not tested`; it is no pass, so it exits 3 (D 9 R9, D 10)."""
    r = p.run("check", "--only", chk)
    check(clause, f"{what}: `{chk} tested <n>: not tested`, never a pass, and exit 3", r.last == {chk: "not tested"} and r.code == 3, r.tail())
    same("D 10, exit codes", f"exit 3: the last line of all names {chk}", r.named(), {chk})


def links(p):
    return {(x["child"], x["parent"], x["rule"]): x for x in p.read("links")}


def all_valid(p):
    """Every link's verdict as a reader who wrote neither end would have set it."""
    rows = p.read("links")
    for x in rows:
        x.update({"standing": "valid", "by": "reader-1", "date": "2026-01-01"})
    p.write("links", rows)


def suspects(p):
    return {k for k, x in links(p).items() if x["standing"] == "suspect"}


# --- the tests ------------------------------------------------------------------------------------------------------

TOTAL = name(KEYS[S, "Order.totalPriceSet"])          # the key of DRF-ORD-1, as a link names it
ORDER = name(KEYS[S, "Order"])                         # the key of DR-ORD-1, and of the term DT-1
ORD_ROWS = ["DRF-ORD-1", "DRF-ORD-2", "DRF-ORD-3", "DRF-ORD-4", "DRF-ORD-5", "DRF-ORD-6", "DRS-ORD-1", "DRS-ORD-2", "DRS-ORD-3",
            "DRS-ORD-4", "DRE-ORD-1", "DRE-ORD-2", "DRE-ORD-3", "DRE-ORD-4", "DRX-ORD-1", "DRT-ORD-1", "DRR-ORD-1", "DRA-ORD-1"]
# By hand: for each item changed in BASE, the links that must be marked (D 7: a link whose parent changed; no other)
RECORD_CHANGED = {(r, "DR-ORD-1", "of") for r in ORD_ROWS} | {("DRF-PAY-1", "DR-ORD-1", "target"), ("DN-ORD-3", "DR-ORD-1", "serves")}
EXPECTED = {
    TOTAL: {("DRF-ORD-1", TOTAL, "evidence"), ("DN-ORD-1", TOTAL, "fit")},
    ORDER: {("DR-ORD-1", ORDER, "evidence"), ("DN-ORD-3", ORDER, "fit"), ("DT-1", ORDER, "defined by")},
    "DRF-ORD-1": {("DN-ORD-1", "DRF-ORD-1", "serves"), ("DRR-ORD-1", "DRF-ORD-1", "names")},
    "DRF-ORD-2": {("DN-ORD-2", "DRF-ORD-2", "serves"), ("CX-1", "DRF-ORD-2", "crosses")},
    "DRS-ORD-1": {("DN-ORD-3", "DRS-ORD-1", "serves"), ("DRE-ORD-1", "DRS-ORD-1", "moves"), ("DRE-ORD-2", "DRS-ORD-1", "moves")},
    "DRE-ORD-2": {("DN-ORD-4", "DRE-ORD-2", "serves"), ("DRS-ORD-3", "DRE-ORD-2", "names")},
    "DR-ORD-1": RECORD_CHANGED,
    "DN-ORD-1": {("decision-1", "DN-ORD-1", "affects")},
    "DN-ORD-2": set(),
    "DT-1": {("DN-ORD-2", "DT-1", "uses"), ("DN-ORD-3", "DT-1", "uses")},
    "CTX-1": {("DR-ORD-1", "CTX-1", "placed in"), ("DR-PAY-1", "CTX-1", "placed in")},
    "CM-CUS-001": {("DN-ORD-2", "CM-CUS-001", "capability"), ("DN-CUS-1", "CM-CUS-001", "capability")},
}
WHAT = {TOTAL: "a key", ORDER: "a key that is a term's source too", "DRF-ORD-1": "a row", "DRF-ORD-2": "a relation that crosses contexts", "DRS-ORD-1": "a state",
        "DRE-ORD-2": "an event a state's move_of names", "DR-ORD-1": "a record", "DN-ORD-1": "a need a decision affects",
        "DN-ORD-2": "a need nothing rests on", "DT-1": "a term", "CTX-1": "a context", "CM-CUS-001": "a capability"}


def expected_lines(expected):
    """review/suspects.tsv: one line a link; a change that marks nothing has one line, the rest of it empty (D 10)."""
    return [dict(zip(REVIEW["suspects"], (changed, *k))) for changed, ks in expected.items() for k in sorted(ks) or [("", "", "")]]


def test_usage(p):
    for args, what in (((), "no command"), (("frobnicate",), "an unknown command"),
                       (("verdict", "DN-ORD-1", "DRF-ORD-1", "serves", "maybe", "--by", "reader-1"),
                        "a verdict that is neither valid nor invalid")):
        same("D 8, exit codes", f"{what} is wrong usage: exit 2", p.run(*args).code, 2)


def test_compute(p):
    """D 2 (computed columns), D 3 (the status), D 7 and D 10 (the links), on BASE already computed."""
    got = {n["id"]: (n["status"], n["unmet_status"] if n["status"] != "fitted" else "") for n in p.read("needs") if n["kind"] == "need"}
    same("D 3, the status, computed", "BASE's needs", got, {
        "DN-ORD-1": ("fitted", ""), "DN-ORD-2": ("fitted", ""), "DN-ORD-3": ("fitted", ""), "DN-CUS-1": ("fitted", ""),
        "DN-ORD-4": ("fitted in part", "unread"), "DN-ORD-6": ("candidate gap", "candidate gap")})
    other = next(n for n in p.read("needs") if n["id"] == "DN-ORD-5")
    same("D 1, the other kinds", "a line of another kind has no fit and no status", (other["shopify"], other["status"]), ("", ""))
    L = links(p)
    of_rule = lambda rule: {(c, q) for c, q, r in L if r == rule}  # noqa: E731
    key = lambda item, platform=S: name(KEYS[platform, item])  # noqa: E731
    for rule, what, want in (
            ("serves", "need, on a row under it; a line of another kind has no link", {(r["need"], r["id"]) for r in base_pilot()["rows"]
                                                                                      if r["need"] not in ("", "DN-ORD-5")}),
            ("capability", "need, on its capability", {
                ("DN-ORD-1", "CM-ORD-001"), ("DN-ORD-2", "CM-CUS-001"), ("DN-ORD-3", "CM-ORD-001"), ("DN-ORD-4", "CM-ORD-004"),
                ("DN-ORD-6", "CM-ORD-001"), ("DN-CUS-1", "CM-CUS-001")}),
            ("target", "field, on the record it points to; `none:` points to none", {("DRF-ORD-2", "DR-CUS-1"), ("DRF-PAY-1", "DR-ORD-1")}),
            ("moves", "event, on a state it names; an outside end or `not stated` is no state", {
                ("DRE-ORD-1", "DRS-ORD-1"), ("DRE-ORD-2", "DRS-ORD-1"), ("DRE-ORD-2", "DRS-ORD-4"), ("DRE-ORD-2", "DRS-ORD-2")}),
            ("names", "row, on a row its text names by id, or its move_of names", {("DRR-ORD-1", "DRF-ORD-1"), ("DRS-ORD-3", "DRE-ORD-2")}),
            ("fit", "need, on the Shopify keys of the rows Shopify's cell names, and on those of its own evidence; no other row's, "
             "no other platform's", {
                 ("DN-ORD-1", TOTAL), ("DN-ORD-2", key("Order.customer")), ("DN-ORD-3", key("Order")), ("DN-ORD-3", key("Order.closed")),
                 ("DN-ORD-4", key("Order.cancelReason")), ("DN-ORD-4", key("OrderCancelReason.CUSTOMER")), ("DN-CUS-1", key("Customer"))}),
            ("uses", "need, on a term: the entry of its record's context", {("DN-ORD-2", "DT-1"), ("DN-ORD-3", "DT-1"), ("DN-CUS-1", "DT-2")}),
            ("defined by", "term, on its source's key, a platform's or another source's", {
                ("DT-1", key("Order")), ("DT-2", key("Customer")), ("DT-3", name(CATALOG))}),
            ("placed in", "record, on its context", {("DR-ORD-1", "CTX-1"), ("DR-PAY-1", "CTX-1"), ("DR-CUS-1", "CTX-2")}),
            ("crosses", "map line, on a field", {("CX-1", "DRF-ORD-2")}),
            ("affects", "decision, on a need or row", {("decision-1", "DN-ORD-1"), ("decision-1", "DRF-ORD-3")})):
        same(f"D 7, D 10, rule `{rule}`", what, of_rule(rule), want)
    check("D 7, rule `of`", "row, on its record", {(r, "DR-ORD-1") for r in ORD_ROWS} | {("DRF-CUS-1", "DR-CUS-1")} <= of_rule("of"),
          repr(sorted(of_rule("of"))))
    check("D 7, rule `evidence`", "row, on a key: each platform's, named without its commit and sha256",
          {("DRF-ORD-1", TOTAL), ("DRF-ORD-1", key(SA_TOTAL, "salla")), ("DR-ORD-1", key("Order"))} <= of_rule("evidence"))
    check("D 7, standing", "a new link is suspect, and one with no verdict yet has an empty `by`",
          bool(L) and all(x["standing"] == "suspect" and not x["by"] for x in L.values()))
    sha = re.compile(r"^(sha256:)?[0-9a-f]{64}$")
    check("L1, D 7, a version", "both versions are stored, each a sha256",
          bool(L) and all(sha.match(x["child_version"]) and sha.match(x["parent_version"]) for x in L.values()))
    check("D 7, a version", "a key's version is the sha256 it carries",
          L.get(("DRF-ORD-1", TOTAL, "evidence"), {}).get("parent_version", "").endswith(KEYS[S, "Order.totalPriceSet"][-64:]))
    before = tree(p.dir)
    r = p.run("compute")
    check("D 8, compute", "run again with nothing changed, it changes nothing", r.code == 0 and tree(p.dir) == before, r.tail())


def test_ladder():
    """D 3, the status's rules in order, and N3, N4, N5, N2 on one violation a need."""
    p = Pilot(*ladder())
    # scope, D 4: a market's row beside a general one; and three rows of two markets
    m = p.rows
    for rid, nid, scope in (("DRF-ORD-31", 1, "market:SA"), ("DRF-ORD-32", 2, "market:SA"), ("DRF-ORD-33", 2, "market:SA")):
        m["fields"].append(row("fields", rid, f"a market's thing {rid}", [(S, "Order.test")], kind="value", scope=scope))
        p.write("rows", p.read("rows") + rows_of(f"DN-ORD-{nid}", rid))
    next(r for r in m["fields"] if r["id"] == "DRF-ORD-2")["scope"] = "market:SA"
    m["fields"][-1]["scope"] = "market:AE"
    p.write_model(m)
    r = p.run("compute")
    same("D 8, compute", f"it writes the ladder: exit 0 ({r.tail() if r.code else ''})", r.code, 0)
    got = {n["id"]: n for n in p.read("needs")}
    for n, sh, others, searched, status, unmet in LADDER:
        g = got.get(f"DN-ORD-{n}", {})
        what = (f"case {n}: Shopify `{sh}`, {'searched' if searched else 'no line in searches.tsv'}, "
                f"others {sorted(set(others.values())) or 'not read'}, unmet_met_by {MET.get(n, '')!r}")
        same("N3, D 3, the status, first that applies", what, g.get("status"), status)
        if unmet:
            same("N3, D 3, D 10, the unmet part's status", what, g.get("unmet_status"), unmet)
    same("D 4, scope", "general if any row under the need is", got.get("DN-ORD-1", {}).get("scope"), "general")
    same("D 4, D 10, scope", "else every market the rows name, once each, in alphabetical order", got.get("DN-ORD-2", {}).get("scope"), "market:AE,SA")

    passes(p, "N3", "N3, D 3", "the ladder's layers, degrees, keys and statuses, two unmet parts met by other platforms among them")
    passes(p, "N5", "N5, D 4", "the ladder's variability: the market's need, DN-ORD-2, is not common")
    passes(p, "N2", "N2, D 1", "the ladder's wording")

    # N4: each partial, buildable or none has its line, with three phrasings
    q = p.copy()
    q.edit("searches", "DN-ORD-5", phrasings="ending an order ;; cancel order reason")
    r = fails(q, "N4", "N4, D 3", {**{n: "a partial fit, or none, with no line in searches.tsv" for n in sorted(UNSEARCHED)},
                                   "DN-ORD-5": "a line with two phrasings, not three"})
    same("N4, D 3", "a searched need, and one Shopify meets in full, has no problem", r.ids("N4"), UNSEARCHED | {"DN-ORD-5"})
    q.write("searches", [search(f"DN-ORD-{n}") for n in range(4, 17)])
    q.run("compute")
    passes(q, "N4", "N4, D 3", "a line of three phrasings for each partial, buildable or none")

    # N3: one violation a need, its status as computed before it
    q = p.copy()
    q.edit_model("DRF-ORD-9", shopify="- | not held")
    q.edit_model("DRF-ORD-6", salla="- | not held")
    q.edit_model("DRF-ORD-15", basis="role: salla, zid")
    q.edit("needs", "DN-ORD-1", shopify="feature | full | DRF-ORD-1")
    q.edit("needs", "DN-ORD-2", shopify="configuration | most | DRF-ORD-2")
    q.edit("needs", "DN-ORD-3", shopify=NOT_READ)
    q.edit("needs", "DN-ORD-4", zid="core | partial | DRF-ORD-4")
    q.edit("needs", "DN-ORD-5", evidence=entry(S, "Order.tags"))
    q.edit("needs", "DN-ORD-7", shopify="buildable | partial | DRF-ORD-7")
    q.edit("needs", "DN-ORD-8", status="fitted")
    q.edit("needs", "DN-ORD-9", shopify="core | full | DRF-ORD-9", unmet="", unmet_kind="", status="fitted", unmet_status="")
    q.edit("needs", "DN-ORD-10", salla="core | full | DRF-ORD-10")
    q.edit("needs", "DN-ORD-13", unmet_met_by="salla: DRF-ORD-13 ;; zid: DRF-ORD-13")
    r = fails(q, "N3", "N3, D 3, D 10", {
        "DN-ORD-1": "a layer off the list", "DN-ORD-2": "a degree off the list",
        "DN-ORD-3": "`- | not read | -` is refused for Shopify", "DN-ORD-7": "buildable is always degree none",
        "DN-ORD-9": "a layer of core with no Shopify key", "DN-ORD-8": "a status that isn't the one recomputed",
        "DN-ORD-10": "a platform whose cell is full, not named in unmet_met_by",
        "DN-ORD-13": "a platform in unmet_met_by whose cell meets nothing",
        "DN-ORD-4": "Zid's cell read as met, where every row under the need says `not held`",
        "DN-ORD-6": "Salla's cell `none | none`, where its row says `not held`, not `absent from a complete list`",
        "DN-ORD-15": "cells whose rows were joined by role alone, without ` | by role`",
        "DN-ORD-5": "a key in `evidence` that a row of the model already holds"})
    check("N3, D 3", "a need that breaks nothing has no problem",
          not r.ids("N3") & {"DN-ORD-11", "DN-ORD-12", "DN-ORD-14", "DN-ORD-16"}, r.tail())
    q = p.copy()
    q.edit_model("DRF-ORD-3", evidence="shopify Order.tags <- observed-sh:structures/shopify/admin-graphql-schema/2026-10/items.jsonl /data")
    fails(q, "N3", "N3, D 3", {"DN-ORD-3": "its only Shopify key names no commit"})
    q = p.copy()
    q.edit("needs", "DN-ORD-14", unmet_met_by="salla: DRF-ORD-14 | part: the first half")
    q.edit("needs", "DN-ORD-8", unmet_met_by="left: the rest of case 8")
    q.run("compute")
    r = fails(q, "N3", "N3, D 10", {"DN-ORD-14": "one platform alone with a `part`, and no `left`", "DN-ORD-8": "a `left` with no platform beside it"})
    check("N3, D 10", "two platforms with a `part` each, or one that meets it all, need no `left`", not r.ids("N3") & {"DN-ORD-13", "DN-ORD-15"}, r.tail())

    # N5
    q = p.copy()
    for n, kv in {1: dict(variability="mandatory"), 2: dict(variability="common"),
                  3: dict(variability_reason="a store can run without it"),
                  4: dict(variability_reason="DRF-ORD-4: four of the five platforms hold it"),
                  5: dict(variability_reason="DRF-ORD-5: Shopify, Salla and Zid hold it"),
                  6: dict(variability_reason="DRF-ORD-99: a store can run without it")}.items():
        q.edit("needs", f"DN-ORD-{n}", **kv)
    r = fails(q, "N5", "N5, D 4", {
        "DN-ORD-1": "a kind off the list", "DN-ORD-2": "a market's need called common", "DN-ORD-3": "a reason that cites no row",
        "DN-ORD-4": "a reason that counts platforms", "DN-ORD-5": "a reason that lists platforms",
        "DN-ORD-6": "a reason that cites a row the model doesn't hold"})
    check("N5, D 4", "a need that breaks nothing has no problem", not r.ids("N5") & {"DN-ORD-7", "DN-ORD-8"}, r.tail())

    # N2
    q = p.copy()
    names = ["Shopify", "Salla", "Zid", "WooCommerce", "BigCommerce"]
    for n, nm in enumerate(names, 1):
        q.edit("needs", f"DN-ORD-{n}", need=f"a merchant keeps the orders {nm} sends")
    for n, word, item in ((6, "cancelReason", (S, "Order.cancelReason")),
                          (7, "ORDERS_CANCELLED", (S, "WebhookSubscriptionTopic.ORDERS_CANCELLED")),
                          (8, "order.cancelled", ("salla", "partner@en order.cancelled"))):
        q.edit("needs", f"DN-ORD-{n}", need=f"a merchant reads the {word} of an order", evidence=entry(*item))
    want = {f"DN-ORD-{n}": f"a need that names {nm}" for n, nm in enumerate(names, 1)}
    want.update({"DN-ORD-6": "a name of its evidence written as joined words", "DN-ORD-7": "a name of its evidence with an underscore",
                 "DN-ORD-8": "a name of its evidence with a dot"})
    r = fails(q, "N2", "N2, D 9", want)
    check("N2, D 9", "a need in plain words has no problem", not r.ids("N2") & {"DN-ORD-9", "DN-ORD-10"}, r.tail())

    # the script refuses a computed column someone else wrote
    q = p.copy()
    q.edit("needs", "DN-ORD-1", scope="market:AE")
    q.edit("needs", "DN-ORD-5", unmet_status="misfit")
    q.edit("needs", "DN-ORD-7", status="fitted")
    r = q.run("check")
    check("D 2, a computed column", "written by someone else, scope, unmet_status or status is refused",
          r.code == 1 and {"DN-ORD-1", "DN-ORD-5", "DN-ORD-7"} <= r.ids(), r.tail())

    # nothing to test
    q = Pilot(*ladder(only={1, 2, 3}))
    q.run("compute")
    not_tested(q, "N4", "N4, R9", "every fit is full")


def test_checks(p):
    """Every check on BASE, its views written; then C1, C2, N1, D1, D2 and L1 broken."""
    r = p.run("check")
    same("D 8, D 9, check", f"BASE breaks nothing: each of the fifteen checks has its last line, and it says pass ({r.tail()})",
         r.last, {c: "pass" for c in CHECKS})
    check("D 10, exit codes", "every check asked for passes: exit 0", r.code == 0 and not r.problems, r.tail())
    r = p.run("check", "--only", "N1,N2")
    same("D 10, --only", "check names joined by `,`: these and no other", (r.code, r.last), (0, {"N1": "pass", "N2": "pass"}))
    q = p.copy()
    q.remove("suspects")
    r = q.run("check", "--only", "N1,L2")
    same("D 10, exit codes", "none fails and one is not tested: exit 3, and the last line names that one alone", (r.code, r.named()), (3, {"L2"}))
    r = q.run("check")
    same("D 10, exit codes", "every check asked for, one of them not tested: exit 3, and the last line names it", (r.code, r.named()), (3, {"L2"}))
    q.edit("needs", "DN-ORD-1", need="a merchant knows what each order Shopify sends is worth")
    r = q.run("check", "--only", "N2,L2")
    same("D 10, exit codes", "one fails and one is not tested: exit 1", (r.code, r.last), (1, {"N2": "fail", "L2": "not tested"}))
    r = p.run("check", "--only", "N1")
    check("N1, D 10", "it prints how many quality rows the record has, and leaves them out",
          any(re.search("qualit", ln, re.I) and re.search(r"\b1\b", ID.sub("", ln)) for ln in r.lines), r.tail())
    r = p.run("check", "--only", "L1")
    said = [ln for ln in r.lines if not LAST.match(ln)]
    for rule in ("of", "evidence", "serves", "fit", "capability", "target", "names", "moves", "uses", "defined by", "placed in",
                 "crosses", "affects"):
        check("L1, D 7, each rule's standing", f"it is printed for `{rule}`", any(re.search(rf"(?<!\w){rule}(?!\w)", ln) for ln in said), r.tail())

    q = p.copy()
    q.write("capabilities", q.read("capabilities") + [{"capability": "CM-ORD-999", "name": "Do what the map doesn't hold"}])
    fails(q, "C1", "C1, D 9", {"CM-ORD-999": "a page for a capability the map doesn't hold"})
    q = p.copy()
    q.write_model(q.rows, [c if c[0] != "CM-ORD-004" else (*c[:4], "CM-ORD-998") for c in CAPS])
    fails(q, "C1", "C1, D 9", {"CM-ORD-004": "a capability whose parent the map doesn't hold"})

    q = p.copy()
    page = os.path.join(q.dir, "views", "capability-CM-ORD-004.md")
    text = open(page, encoding="utf-8").read().splitlines(True) if os.path.isfile(page) else []
    check("C2, D 8", "People shows the actor rows: the page of CM-ORD-004 names DRA-ORD-1", any("DRA-ORD-1" in ln for ln in text))
    if text:
        open(page, "w", encoding="utf-8").writelines(ln for ln in text if "DRA-ORD-1" not in ln)
        r = q.run("check", "--only", "C2")
        check("C2, D 9", "MUST FAIL: a page whose People holds no id and no known issue", r.code == 1 and r.last == {"C2": "fail"}, r.tail())

    # N1: one row of each type left out; a row under two needs; the lines it refuses
    q = p.copy()
    gone = {"DRF-ORD-3", "DRS-ORD-4", "DRE-ORD-3", "DRX-ORD-1", "DRT-ORD-1", "DRR-ORD-1", "DRA-ORD-1", "DR-CUS-1"}
    q.write("rows", [x for x in q.read("rows") if x["id"] not in gone] + rows_of("DN-ORD-2", "DRF-ORD-4"))
    r = fails(q, "N1", "N1, D 1", {**{g: "a row of the record under no line of needs.tsv" for g in sorted(gone)},
                                   "DRF-ORD-4": "a row under two needs"})
    check("N1, D 1", "a row under one need, and another record's field with `need` empty, has no problem",
          not r.ids("N1") & {"DRF-ORD-1", "DRF-PAY-1", "DRF-ORD-6"}, r.tail())
    q = p.copy()
    q.edit("needs", "DN-ORD-1", capability="CM-PAY-020")
    q.edit("needs", "DN-ORD-2", capability="")
    q.edit("needs", "DN-ORD-5", why="without it, nobody can say which order is meant")
    r = fails(q, "N1", "N1, D 10", {"DN-ORD-1": "a capability that is not one of the record's cap_ids", "DN-ORD-2": "no capability",
                                    "DN-ORD-5": "a line of another kind with more than its five columns filled"})
    check("N1, D 10", "a need with its record's capability has no problem", "DN-ORD-4" not in r.ids("N1"), r.tail())

    # D1
    q = p.copy()
    q.edit("rows", "DRF-ORD-2", target="")
    q.edit("rows", "DRF-ORD-5", target="DR-ORD-99")
    q.edit("rows", "DRE-ORD-4", move_of="")
    q.edit("moves", "DRE-ORD-1", to_state="DRS-ORD-99")
    q.edit("moves", "DRE-ORD-3", question="")
    r = fails(q, "D1", "D1, D 5", {
        "DRF-ORD-2": "a relation with no target", "DRF-ORD-5": "a target that is no record of the model",
        "DRE-ORD-4": "an event with no move and no reason", "DRE-ORD-1": "an end that is neither a state nor an outside end",
        "DRE-ORD-3": "`not stated` with no question"})
    check("D1, D 5", "an event whose ends are named has no problem", "DRE-ORD-2" not in r.ids("D1"), r.tail())
    q = p.copy()
    for e in ("DRE-ORD-1", "DRE-ORD-2"):
        q.edit("moves", e, from_state="not stated", question="from which state?")
    not_tested(q, "D1", "D1, D 9", "no move is complete")

    # D2
    q = p.copy()
    q.edit("needs", "DN-ORD-1", need="a merchant knows what each {parcel} is worth")
    q.edit("needs", "DN-ORD-4", need="a merchant ends what a {customer} asked for")
    q.edit("needs", "DN-ORD-6", need="a merchant sets a {price} only while the store can serve it")
    good = 'a price: "request to purchase one or more products"'
    q.write("terms", [dict(TERMS[0], definition='what a buyer asks for: "a thing the source never says"'), TERMS[1], TERMS[2],
                      term("DT-4", "CTX-1", "note", "what is said of an order, with no quote", entry(S, "Order.note")),
                      term("DT-5", "CTX-1", "price", good, entry(S, "Order")), term("DT-6", "CTX-1", "price", good, entry(S, "Order"))])
    r = fails(q, "D2", "D2, D 6, D 10", {
        "DN-ORD-1": "a term in braces with no entry", "DN-ORD-4": "a term whose only entry is in another record's context",
        "DT-1": "a quote that isn't at its source", "DT-4": "a definition that quotes nothing"})
    check("D2, D 10", "MUST FAIL: one term with two entries in one context", bool(r.ids("D2") & {"DN-ORD-6", "DT-5", "DT-6"}), r.tail())
    check("D2, D 10", "an entry whose quote is at its source, a platform's or another's, has no problem",
          not r.ids("D2") & {"DT-2", "DT-3"}, r.tail())
    q = p.copy()
    q.edit_model("DRF-ORD-1", meanings="same")
    q.write("terms", [])
    for n in ("DN-ORD-2", "DN-ORD-3", "DN-CUS-1"):
        q.edit("needs", n, need="a merchant reaches a goal in plain words")
    not_tested(q, "D2", "D2, R9", "no term in braces and no row whose meanings differ")

    # L1
    q = p.copy()
    q.edit("links", lambda x: (x["child"], x["rule"]) == ("DN-ORD-1", "capability"), parent_version="")
    r = q.run("check", "--only", "L1")
    check("L1, D 9", "MUST FAIL: a link with one version missing", r.code == 1 and r.last == {"L1": "fail"}, r.tail())
    q = p.copy()
    q.write("links", [x for x in q.read("links") if x["rule"] not in ("serves", "fit", "capability")])
    r = q.run("check", "--only", "L1")
    check("L1, D 9", "MUST FAIL: views that show links links.tsv doesn't record", r.code == 1 and r.last == {"L1": "fail"}, r.tail())


def test_contexts(p):
    """D3, D 6 and D 10: each record in one context, each relation that crosses typed."""
    r = p.run("check", "--only", "D3")
    check("D3, D 9", "how many relations cross is reported: one", r.last == {"D3": "pass"}
          and any("cross" in ln.lower() and re.search(r"\b1\b", ID.sub("", ln)) for ln in r.lines), r.tail())
    q = p.copy()
    q.write("contexts", [context("CTX-1", "Orders", "DR-ORD-1, DR-PAY-1, DR-CUS-1")])
    q.write("context_map", [])
    r = q.run("check", "--only", "D3")
    check("D3, D 9", "none crosses: it is a result, reported, and the check passes", r.code == 0 and r.last == {"D3": "pass"}
          and any("cross" in ln.lower() for ln in r.lines), r.tail())
    line = p.read("context_map")[0]
    for what, name_, rows, bad in (
            ("a record in two contexts", "contexts", [context("CTX-1", "Orders", "DR-ORD-1, DR-PAY-1, DR-CUS-1"),
                                                      context("CTX-2", "Customers", "DR-CUS-1")], "DR-CUS-1"),
            ("a record in no context", "contexts", [context("CTX-1", "Orders", "DR-ORD-1, DR-PAY-1")], "DR-CUS-1"),
            ("a relation that crosses and has no line in the map", "context_map", [], "DRF-ORD-2"),
            ("a pattern that is not one of the nine", "context_map", [dict(line, pattern="Shared Database")], "CX-1")):
        q = p.copy()
        q.write(name_, rows)
        fails(q, "D3", "D3, D 9, D 10", {bad: what})


def test_decision(p):
    """A1, D 9 and D 10: MADR's sections in order, a listed status, evidence for each option, affected ids that resolve."""
    for what, text in (("`affects` in YAML's inline form, and `accepted`", decision("accepted", inline=True)),
                       ("an option whose evidence is a row", decision(evidence=("DRF-ORD-1 holds it", "DRR-ORD-1 holds the taxes")))):
        q = p.copy()
        q.write("decision-1", text)
        passes(q, "A1", "A1, D 10", what)
    q = p.copy()
    q.write("decision-1", decision(inline=True))
    before = links(p)
    q.run("compute")
    same("D 7, rule `affects`", "a list in either of YAML's forms gives the same links", {k for k in links(q) if k[2] == "affects"},
         {k for k in before if k[2] == "affects"})
    for what, text in (("sections out of MADR's order", decision(order=(CONTEXT, OUTCOME, OPTIONS, PROS))),
                       ("no Pros and Cons of the Options", decision(order=(CONTEXT, OPTIONS, OUTCOME))),
                       ("a status off the list", decision("decided")),
                       ("an option with no id and no key", decision(evidence=("DRF-ORD-1 holds one amount", "it is simpler"))),
                       ("an affected id that no table holds", decision(affects=("DN-ORD-1", "DRF-ORD-99")))):
        q = p.copy()
        q.write("decision-1", text)
        fails(q, "A1", "A1, D 9, D 10", {"decision-1": what})
    q = p.copy()
    q.remove("decision-1")
    not_tested(q, "A1", "A1, R9", "no decision")


def test_nothing(p):
    """R9: a check with nothing to test says so, and is no pass: a folder whose tables hold only their headers; one whose
    needs.tsv holds only lines of the three other kinds; and BASE without what a check reads."""
    e = Pilot({f: [] for f in M.ITEM_FILES}, {**{t: [] for t in TABLES}, "capabilities": [], "contexts": [], "context_map": [], "left_out": []})
    os.rmdir(os.path.join(e.dir, "views"))
    r = e.run("check")
    same("D 9, R9", f"a folder that holds nothing: every check is not tested ({r.tail()})", r.last, {c: "not tested" for c in CHECKS})
    same("D 10, exit codes", "none fails and all are not tested: exit 3, and the last line names them all", (r.code, r.named()), (3, set(CHECKS)))
    model = {f: [] for f in M.ITEM_FILES}
    model["records"] = [r for r in base_model()["records"] if r["id"] == "DR-ORD-1"]
    model["fields"] = [r for r in base_model()["fields"] if r["id"] in ("DRF-ORD-3", "DRF-ORD-6")]
    others = [need("DN-ORD-1", "the vendor's own order desk", kind="outside the class", reason="the class has no desk of its own"),
              need("DN-ORD-2", "the vendor's Order.note", kind="no need behind it", reason="the vendor's own arrangement"),
              need("DN-ORD-3", "a second number", kind="not known", reason="who reads it?")]
    q = Pilot(model, {**{t: [] for t in TABLES}, "capabilities": [], "needs": others,
                      "rows": rows_of("DN-ORD-1", "DR-ORD-1") + rows_of("DN-ORD-2", "DRF-ORD-3") + rows_of("DN-ORD-3", "DRF-ORD-6")})
    q.run("compute")
    same("D 10, the links", "a line of another kind has no link, and its rows no `serves` link", {k for k in links(q) if k[2] in ("serves", "fit", "capability")}, set())
    r = q.run("check")
    same("N1, D 1", "rows under lines of the three other kinds are under exactly one line each", r.last.get("N1"), "pass")
    same("D 1, R9", "lines of the other kinds only, which are not needs and have no fit: not tested",
         {c: r.last.get(c) for c in ("N2", "N3", "N4", "N5")}, {c: "not tested" for c in ("N2", "N3", "N4", "N5")})
    q = p.copy()
    q.remove("suspects")
    not_tested(q, "L2", "L2, D 10", "review/suspects.tsv is absent")
    q = p.copy()
    q.write("dependents", [])
    not_tested(q, "I1", "I1, D 10", "review/dependents.tsv holds its headings alone")
    open(q.path("dependents"), "w").close()
    not_tested(q, "I1", "I1, D 10", "review/dependents.tsv is an empty file")
    q.remove("dependents")
    not_tested(q, "I1", "I1, D 10", "review/dependents.tsv is absent")
    q = p.copy()
    q.write("capabilities", [])
    not_tested(q, "C1", "C1, R9", "no page to write")
    not_tested(q, "C2", "C2, R9", "no page to write")


def expected_file(path, expected):
    M.write_tsv(path, REVIEW["suspects"], expected_lines(expected))
    return path


def test_suspects(p):
    """L2: the command `suspects` against sets written by hand, each item changed in turn; and the check that runs it."""
    f = os.path.join(p.top, "expected.tsv")
    before = tree(p.dir), tree(p.model)
    for changed, want in EXPECTED.items():
        r = p.run("suspects", expected_file(f, {changed: want}))
        same("L2, D 7, child links only", f"{WHAT[changed]} changed: exactly the links that rest on it are marked ({r.tail() if r.code else ''})", r.code, 0)
    r = p.run("suspects", expected_file(f, {**EXPECTED, "DRF-ORD-1": {("DN-ORD-1", "DRF-ORD-1", "serves")}}))
    same("L2, D 8", "MUST FAIL: a link marked that the file doesn't expect", r.code, 1)
    same("L2, D 10", "MUST FAIL: the file expects nothing marked, and a link is", p.run("suspects", expected_file(f, {"DN-ORD-1": set()})).code, 1)
    for extra, what in ((("DRF-ORD-1", "DR-ORD-1", "of"), "the changed row's own link to its record, which is new again and not marked"),
                        (("decision-1", "DN-ORD-1", "affects"), "a link one step past the row's children")):
        r = p.run("suspects", expected_file(f, {"DRF-ORD-1": EXPECTED["DRF-ORD-1"] | {extra}}))
        same("L2, D 7", f"MUST FAIL: the file expects {what}", r.code, 1)
    check("L2, D 8", "it works on a shadow copy: the pilot's folder and the model are unchanged", (tree(p.dir), tree(p.model)) == before)
    q = p.copy()
    q.write("suspects", expected_lines({**EXPECTED, "DT-1": {("DN-ORD-2", "DT-1", "uses")}}))
    r = q.run("check", "--only", "L2")
    check("L2, D 10", "MUST FAIL: the check, on a review/suspects.tsv that misses a link", r.code == 1 and r.last == {"L2": "fail"}, r.tail())


def standing(p):
    """({links marked: suspect, with their `by`}, {links with no verdict: suspect, `by` empty})."""
    L = links(p)
    return ({k for k, x in L.items() if x["standing"] == "suspect" and x["by"]}, {k for k, x in L.items() if x["standing"] == "suspect" and not x["by"]})


def verdicts(p, *ks, what="valid"):
    for k in sorted(ks):
        r = p.run("verdict", *k, what, "--by", "reader-2")
        x = links(p).get(k, {})
        check("D 8, verdict", "it records the reader's verdict, who gave it and when",
              r.code == 0 and (x.get("standing"), x.get("by")) == (what, "reader-2") and bool(x.get("date")), r.tail())


def test_chain(p):
    """D 7: a mark travels only as far as contents change, from a key to the decision."""
    p = p.copy()
    all_valid(p)
    r = p.run("compute")
    check("D 8, compute", "it keeps each verdict whose two versions are unchanged",
          r.code == 0 and bool(links(p)) and all((x["standing"], x["by"]) == ("valid", "reader-1") for x in links(p).values()), r.tail())

    # the key changes: the source is read again at another commit, and says something else
    old = KEYS[S, "Order.totalPriceSet"]
    new = old.replace("b22c71ed1065dea228b12ab9a43aa02d9eabaae6", "e4984072995bf730a98292a1903de1a49390229a")[:-64] + "0" * 64
    q = p.copy()
    q.edit_model("DRF-ORD-1", evidence=next(x for x in q.rows["fields"] if x["id"] == "DRF-ORD-1")["evidence"].replace(old, new))
    q.run("compute")
    same("D 7, a changed key", "the row's link and the fit that rests on it are marked, their `by` kept; the row's version leaves out its "
         "evidence, so no link of its own is new and nothing past them is marked", standing(q), (EXPECTED[TOTAL], set()))
    verdicts(q, *EXPECTED[TOTAL])
    q.run("compute")
    same("D 7, the chain stops", "the reader finds the row and the need still right: nothing is marked", standing(q), (set(), set()))
    # the reader corrects the row: its own children are marked; its links to its parents are new again
    q.edit_model("DRF-ORD-1", field="the order's total, taxes left out")
    q.run("compute")
    new_again = {("DRF-ORD-1", "DR-ORD-1", "of"), ("DRF-ORD-1", TOTAL, "evidence"), ("DRF-ORD-1", name(KEYS["salla", SA_TOTAL]), "evidence")}
    same("D 7, the chain goes on; a link whose child changed", "the row corrected: its children become suspect, and its own links are "
         "new again, with an empty `by`", standing(q), (EXPECTED["DRF-ORD-1"], new_again))
    verdicts(q, *EXPECTED["DRF-ORD-1"], *new_again)
    # and so on to the decision
    q.edit("needs", "DN-ORD-1", need="a merchant knows what each order is worth before taxes")
    q.run("compute")
    marked, fresh = standing(q)
    same("D 7, and so on to the decision", "the need corrected: the decision that affects it becomes suspect", marked, {("decision-1", "DN-ORD-1", "affects")})
    same("D 7, a link whose child changed", "the need's own links are new again", fresh, {k for k in links(q) if k[0] == "DN-ORD-1"})

    # a source read again at a new commit that says the same is the same parent, unchanged
    commits = old.split("@")[1].split(":")[0], new.split("@")[1].split(":")[0]

    def edit_key(change, *more):
        """BASE, every link valid, with the total's key changed in its row, then the order's in its row and its term."""
        z = p.copy()
        for rid, k in more:
            f = next(x for rows in z.rows.values() for x in rows if x["id"] == rid)
            z.edit_model(rid, evidence=f["evidence"].replace(k, change(k)))
            z.edit("terms", lambda t: k in t["source"], source=f"{S} Order <- {change(k)}")
        z.run("compute")
        return z
    order_key = KEYS[S, "Order"]
    q = edit_key(lambda k: k.replace(*commits), ("DRF-ORD-1", old), ("DR-ORD-1", order_key))
    same("D 7, a version", "a key read again at a new commit, its sha256 the same: nothing is marked or new", standing(q), (set(), set()))
    # a key that is a term's source changes: the term's version leaves it out, so the needs that use the term are not marked
    q = edit_key(lambda k: k.replace(*commits)[:-64] + "0" * 64, ("DR-ORD-1", order_key))
    same("D 7, a term's version", "a changed key that is a term's source: the term's link is marked, its `by` kept; none past it is",
         standing(q), (EXPECTED[ORDER], set()))
    # the source captured again at another path is another parent, though it says the same
    q = edit_key(lambda k: k.replace("/2026-10/", "/2026-07/"), ("DRF-ORD-1", old))
    other = TOTAL.replace("/2026-10/", "/2026-07/")
    same("D 7, another path is another parent", "its links are new and not yet reviewed; nothing is marked", standing(q),
         (set(), {("DRF-ORD-1", other, "evidence"), ("DN-ORD-1", other, "fit")}))
    same("D 7, another path is another parent", "nothing rests on the old path any more", {k for k in links(q) if k[1] == TOTAL}, set())
    # both ends change at once: the child's verdict is dropped all the same
    q = p.copy()
    q.edit_model("DRF-ORD-1", field="the order's total, taxes left out",
                 evidence=next(x for x in q.rows["fields"] if x["id"] == "DRF-ORD-1")["evidence"].replace(old, new))
    q.run("compute")
    same("D 7, the child changed, and its parent too", "the row and its key both changed: the row's own links are new again, `by` empty; the "
         "links whose parent alone changed are marked", standing(q), (EXPECTED["DRF-ORD-1"] | {("DN-ORD-1", TOTAL, "fit")}, new_again))

    # a record changes: every row's link to it is marked, and nothing past them
    q = p.copy()
    q.edit_model("DR-ORD-1", record="the order a buyer places")
    q.run("compute")
    same("D 7, standing", "a record changed: the links whose parent it is are marked, its own are new again", standing(q),
         (RECORD_CHANGED, {("DR-ORD-1", name(KEYS[S, "Order"]), "evidence"), ("DR-ORD-1", "CTX-1", "placed in")}))
    marked = suspects(q)
    link = ("DRF-ORD-1", "DR-ORD-1", "of")
    verdicts(q, link)
    same("D 8, verdict", "it changes no other link", suspects(q), marked - {link})
    verdicts(q, ("DRF-ORD-2", "DR-ORD-1", "of"), what="invalid")
    # a term changes
    q = p.copy()
    q.edit("terms", "DT-1", synonyms="salla: طلب")
    q.run("compute")
    same("D 7, standing", "a term changed: the needs that use it are marked, its own link is new again", standing(q),
         (EXPECTED["DT-1"], {("DT-1", name(KEYS[S, "Order"]), "defined by")}))
    check("D 8, verdict", "a verdict on a link that doesn't exist is no success",
          p.run("verdict", "DN-ORD-1", "DRF-ORD-4", "serves", "valid", "--by", "reader-2").code != 0)


# NAMES: rows of BASE's model that rows.tsv holds no line of (D 2). A row of another record names one in reach; a second names
# the first, and so on; two name each other. A row in reach names a row and a record elsewhere, and so does the chain's end; a
# row elsewhere that is only named is not in reach. Its tables are read in another order than the chain runs.
def names_pilot():
    m, b = base_model(), base_pilot()
    m["records"] += [row("records", "DR-SHP-1", "the parcel that DR-ORD-1 leaves in", cap_ids="CM-PAY-020"),
                     row("records", "DR-RCT-1", "the receipt", cap_ids="CM-PAY-020")]
    m["fields"] += [row("fields", "DRF-PAY-2", "what is left to pay", kind="value", shape="nothing, once DRR-PAY-1 holds"),
                    row("fields", "DRF-CUS-9", "the customer's second name", [(S, "Customer.displayName")], kind="value")]
    m["rules"] += [row("rules", "DRR-PAY-1", "a payment is of DRF-ORD-1 or less", [(S, "OrderTransaction.order")], kind="invariant"),
                   row("rules", "DRR-SHP-1", "it goes out once DRX-SHP-1 has let it, from DRS-SHP-1", kind="policy"),
                   row("rules", "DRR-CUS-9", "DRF-CUS-9 is never shown to a buyer", kind="policy"),
                   row("rules", "DRR-PAY-2", "it is kept with DRF-ORD-10 and DRE-ORD-11", kind="policy")]     # ids that hold others
    m["extensions"].append(row("extensions", "DRX-SHP-1", "a check of DRF-PAY-2, by DRR-SHP-1", reads_or_changes="reads"))
    m["settings"].append(row("settings", "DRT-PAY-1", "the ways to pay a store takes", setting_scope="store",
                             evidence=f"shopify the total, DRF-ORD-1 <- {KEYS[S, 'Order.totalPriceSet']}"))
    m["states"] += [row("states", "DRS-SHP-1", "packed, until DRS-SHP-2"), row("states", "DRS-SHP-2", "sent, after DRS-SHP-1")]
    m["actors"].append(row("actors", "DRA-SHP-1", "carries the parcel", actor="the carrier", authority="none before DRF-PAY-1 is known"))
    next(r for r in m["settings"] if r["id"] == "DRT-ORD-1")["setting"] += ", whatever DRF-CUS-9 and DR-RCT-1 say"
    reached = ["DRR-PAY-1", "DRF-PAY-2", "DRX-SHP-1", "DRR-SHP-1", "DRA-SHP-1", "DR-SHP-1"]
    b["dependents"] = DEPENDENTS + [dict(record="DR-ORD-1", item=i, path=f"DR-ORD-1 > {i}", listed="before") for i in reached]
    p = Pilot(m, b)
    return p, p.run("compute")


CHAIN = {("DRR-PAY-1", "DRF-ORD-1", "names"), ("DRF-PAY-2", "DRR-PAY-1", "names"), ("DRX-SHP-1", "DRF-PAY-2", "names"),
         ("DRX-SHP-1", "DRR-SHP-1", "names"), ("DRR-SHP-1", "DRX-SHP-1", "names"), ("DRR-SHP-1", "DRS-SHP-1", "names")}
OUTSIDE = {"DR-SHP-1", "DR-RCT-1", "DRR-CUS-9", "DRF-PAY-2", "DRF-CUS-9", "DRR-PAY-1", "DRR-SHP-1", "DRR-PAY-2", "DRX-SHP-1", "DRT-PAY-1", "DRS-SHP-1", "DRS-SHP-2",
           "DRA-SHP-1"}


def test_names():
    """D 7, the rule `names`: a row in reach, on every row and record its text names; a row elsewhere that names one in reach is
    in reach for this rule alone, and so on from that row."""
    p, r = names_pilot()
    L = set(links(p))
    same("D 7, rule `names`", "a row in reach, on each row and record it names, in reach or not; rows with no line in rows.tsv that "
         "name one in reach, from any column of theirs, and those that name them, and so on; no link for an id in an `evidence` cell, for one that is part of a longer id (DRF-ORD-10), for a row's own "
         f"`record`, or for a row elsewhere that names only rows elsewhere, be they named from in reach (exit {r.code})", {k for k in L if k[2] == "names"},
         {("DRR-ORD-1", "DRF-ORD-1", "names"), ("DRS-ORD-3", "DRE-ORD-2", "names"), ("DRA-SHP-1", "DRF-PAY-1", "names"),
          ("DR-SHP-1", "DR-ORD-1", "names"), ("DRT-ORD-1", "DRF-CUS-9", "names"), ("DRT-ORD-1", "DR-RCT-1", "names")} | CHAIN)
    same("D 7, a row with no line in rows.tsv", "its links are those by which it names, and no other", {k[2] for k in L if k[0] in OUTSIDE}, {"names"})
    r = p.run("impact", "DRF-ORD-1")
    same("I1, D 7, what a change reaches", f"it follows them to the end, and ends, though two name each other ({r.tail() if r.code else 'exit 0'})",
         (r.code, set(ID.findall(r.out)) - {"DRF-ORD-1"}),
         (0, {"DN-ORD-1", "DRR-ORD-1", "decision-1", "DRR-PAY-1", "DRF-PAY-2", "DRX-SHP-1", "DRR-SHP-1"}))
    passes(p, "I1", "I1, D 7, D 10", "what the record reaches holds the rows that name it or its rows, of whatever record")
    got, paths, r = ranking(p)
    same("D 7, rank", f"what a decision reaches follows them: the total's need reaches the payment and the parcel too (exit {r.code})", got,
         [("DN-ORD-1", 3, 1, 1), ("DN-ORD-4", 1, 1, 1), ("DN-ORD-6", 1, 1, 1), "tie: DN-ORD-4, DN-ORD-6"])
    check("D 7, D 10, rank", "its path to the parcel goes by each row that names the one before", any(
        [i for i in ID.findall(ln) if i in ("DRF-ORD-1", "DRR-PAY-1", "DRF-PAY-2", "DRX-SHP-1")] == ["DRF-ORD-1", "DRR-PAY-1", "DRF-PAY-2", "DRX-SHP-1"]
        for ln in paths.get("DN-ORD-1", [])), repr(paths.get("DN-ORD-1")))
    r = p.run("suspects", expected_file(os.path.join(p.top, "expected.tsv"), {
        "DRF-ORD-1": EXPECTED["DRF-ORD-1"] | {("DRR-PAY-1", "DRF-ORD-1", "names")}, "DRR-PAY-1": {("DRF-PAY-2", "DRR-PAY-1", "names")},
        "DR-ORD-1": RECORD_CHANGED | {("DR-SHP-1", "DR-ORD-1", "names")}, "DRF-CUS-9": {("DRT-ORD-1", "DRF-CUS-9", "names")},
        "DR-RCT-1": {("DRT-ORD-1", "DR-RCT-1", "names")}, "DRS-SHP-1": {("DRR-SHP-1", "DRS-SHP-1", "names")}}))
    check("L2, D 7", "a row or record changed, in reach or not: the rows that name it are marked, whatever their record, and nothing one step past", r.code == 0, r.tail())

    # the first row of the chain names DRF-ORD-1 no more: nothing in reach is named by any of the chain, two of which name each other
    all_valid(p)
    p.edit_model("DRR-PAY-1", rule="a payment is of the total or less")
    r = p.run("compute")
    same("D 7, and so on from that row", "the first row names nothing in reach any more: the links of all the chain are gone, though its last "
         "two name each other, and nothing is marked or new", ({k for k in links(p) if k[0] in OUTSIDE}, standing(p), sorted(gone(r))),
         ({("DRA-SHP-1", "DRF-PAY-1", "names"), ("DR-SHP-1", "DR-ORD-1", "names")}, (set(), set()), sorted((*k, "reader-1") for k in CHAIN)))


GONE = re.compile(r"^gone: (?P<child>\S+) (?P<rule>of|evidence|serves|fit|capability|target|names|moves|uses|defined by|placed in|crosses|affects) "
                  r"(?P<parent>.+?)(?:, last judged by (?P<by>.+))?$")                                    # D 10


def gone(r):
    """[(child, parent, rule, who last judged it, or None)] of the lines `compute` prints for the links that are gone."""
    return [(m["child"], m["parent"], m["rule"], m["by"]) for m in map(GONE.match, r.lines) if m]


def test_versions(p):
    """D 7: a row's version covers its target and move_of, an event's its lines in moves.tsv; and nothing of `evidence`."""
    p = p.copy()
    all_valid(p)
    of = lambda rid, *items: {(rid, "DR-ORD-1", "of")} | {(rid, name(KEYS[i]), "evidence") for i in items}  # noqa: E731
    topic = lambda t: (S, "WebhookSubscriptionTopic." + t)  # noqa: E731
    on = lambda rid, *states: {(rid, s, "moves") for s in states}  # noqa: E731
    created = of("DRE-ORD-1", topic("ORDERS_CREATE"), ("salla", "partner@en order.created"))
    cancelled = of("DRE-ORD-2", topic("ORDERS_CANCELLED")) | on("DRE-ORD-2", "DRS-ORD-1", "DRS-ORD-2", "DRS-ORD-4")
    deleted, of_salla = of("DRE-ORD-3", topic("ORDERS_DELETE")), lambda m: (m["event"], m["platform"]) == ("DRE-ORD-1", "salla")
    follows = lambda rid: {("DN-ORD-3", rid, "serves")}  # noqa: E731

    def turned(q):
        """An event's question changed, and the lines of moves.tsv turned round. Question: does the order of an event's lines
        count? Answer taken: no; it states nothing, and "a mark travels only as far as contents change"."""
        q.edit("moves", "DRE-ORD-3", question="who may delete an order, and when?")
        q.write("moves", q.read("moves")[::-1])
    for what, change, marked, fresh in (
            ("a relation points to one record more", lambda q: q.edit("rows", "DRF-ORD-2", target="DR-CUS-1, DR-PAY-1"), EXPECTED["DRF-ORD-2"],
             of("DRF-ORD-2", (S, "Order.customer")) | {("DRF-ORD-2", "DR-CUS-1", "target"), ("DRF-ORD-2", "DR-PAY-1", "target")}),
            ("a `none:` target names another type", lambda q: q.edit("rows", "DRF-ORD-5", target="none: ChannelDefinition"),
             follows("DRF-ORD-5"), of("DRF-ORD-5", (S, "Order.channelInformation"))),
            ("the reason in `move_of`", lambda q: q.edit("rows", "DRE-ORD-4", move_of="none: an edit leaves the order where it stood"),
             follows("DRE-ORD-4"), of("DRE-ORD-4", topic("ORDERS_EDITED"))),
            ("a move's end", lambda q: q.edit("moves", of_salla, to_state="DRS-ORD-4"), follows("DRE-ORD-1"),
             created | on("DRE-ORD-1", "DRS-ORD-1", "DRS-ORD-4")),
            ("a move's basis", lambda q: q.edit("moves", "DRE-ORD-2", basis="stated"), EXPECTED["DRE-ORD-2"], cancelled),
            ("a move's question, and the order of the lines (a question)", turned, follows("DRE-ORD-3"), deleted),
            ("one of an event's two moves is taken out", lambda q: q.write("moves", [m for m in q.read("moves") if not of_salla(m)]),
             follows("DRE-ORD-1"), created | on("DRE-ORD-1", "DRS-ORD-1"))):
        q = p.copy()
        change(q)
        r = q.run("compute")
        same("D 7, a version", f"{what}: the links that rest on the row or event are marked, its own are new again, and nothing else "
             f"({r.tail() if r.code else 'exit 0'})", standing(q), (marked, fresh))


def test_gone(p):
    """D 7 and D 10: `compute` lists each link that is gone, who last judged it, and how many; it exits 0; they mark nothing."""
    p = p.copy()
    all_valid(p)
    customer = name(KEYS[S, "Customer"])
    for at, kv in ((("CX-1", "DRF-ORD-2", "crosses"), {"standing": "suspect", "by": "", "date": ""}),
                   (("DT-2", customer, "defined by"), {"standing": "invalid", "by": "reader-3"}),
                   (("DN-CUS-1", "DT-2", "uses"), {"standing": "suspect", "by": "the second reader", "parent_version": "0" * 64})):
        p.edit("links", lambda x: (x["child"], x["parent"], x["rule"]) == at, **kv)

    def lists(what, change, want, left=(set(), set())):
        q = p.copy()
        change(q)
        r = q.run("compute")
        again = q.run("compute")
        same("D 7, D 10, a link that is gone", f"{what}: listed once each, with who last judged it; what is marked, and what is new; run "
             f"again, none is gone and none is listed ({r.tail() if r.code else 'exit 0'})",
             (r.code, sorted(gone(r), key=str), standing(q), gone(again)), (0, sorted(want, key=str), left, []))
        # Question: how is the count worded, and where? Answer taken: a line that is no link's own, holds the number and says "gone".
        check("D 10, a count of the links that are gone", f"{what}: {len(want)}", any(
            re.search(rf"\b{len(want)}\b", ID.sub("", ln)) and "gone" in ln for ln in r.lines if not GONE.match(ln)), r.tail())

    never = {("CX-1", "DRF-ORD-2", "crosses")}                      # not yet reviewed before the change, and after it
    unread = {("DN-CUS-1", "DT-2", "uses")}                         # changed since its verdict, before and after

    def term_goes(q):
        q.write("terms", [t for t in q.read("terms") if t["id"] != "DT-2"])
        q.write("context_map", [])
    lists("a term and a map line went: links whose child went and whose parent did, one judged invalid, one changed since its verdict, and "
          "one never judged", term_goes, [("DT-2", customer, "defined by", "reader-3"), ("DN-CUS-1", "DT-2", "uses", "the second reader"),
                                          ("CX-1", "DRF-ORD-2", "crosses", None)])
    other = "/fields/129"                                           # another key of the order's, which no row of BASE holds
    note, test = name(KEYS[S, "Order.note"]), name(KEYS[S, "Order.test"])
    assert test.endswith(other)
    lists("a row's key exchanged for another: the row's version leaves its evidence out, so only the new key's link is new",
          lambda q: q.edit_model("DRF-ORD-3", evidence=entry(S, "Order.test")), [("DRF-ORD-3", note, "evidence", "reader-1")],
          (unread, never | {("DRF-ORD-3", test, "evidence")}))
    # Question: does a row's version cover its `need` in rows.tsv? Answer taken: no; D 7 names `target` and `move_of` alone.
    lists("a row put under another need: its own links and the decision that rests on it stand", lambda q: q.edit("rows", "DRF-ORD-3", need="DN-ORD-1"),
          [("DN-ORD-3", "DRF-ORD-3", "serves", "reader-1")], (unread, never | {("DN-ORD-1", "DRF-ORD-3", "serves")}))
    lists("a row that names another no more: what rests on the row is marked, for its words changed", lambda q: q.edit_model(
        "DRR-ORD-1", rule="the total holds the taxes"), [("DRR-ORD-1", "DRF-ORD-1", "names", "reader-1")],
          (unread | {("DN-ORD-1", "DRR-ORD-1", "serves")},
           never | {("DRR-ORD-1", "DR-ORD-1", "of"), ("DRR-ORD-1", name(KEYS[S, "Order.taxesIncluded"]), "evidence")}))


def test_verdict_refused(p):
    """A verdict on words the links weren't computed on: refused, and nothing written (D 7: a verdict is on both versions)."""
    q = p.copy()
    q.edit_model("DRF-ORD-1", field="the order's total, taxes left out")
    before = tree(q.dir)
    for k, what in ((("DN-ORD-1", "DRF-ORD-1", "serves"), "its parent"), (("DRF-ORD-1", "DR-ORD-1", "of"), "its child")):
        r = q.run("verdict", *k, "valid", "--by", "reader-2")
        check("D 8, verdict", f"MUST FAIL: {what} changed since `compute`: exit 1, and links.tsv is unchanged", r.code == 1 and tree(q.dir) == before, r.tail())
    verdicts(q, ("DN-ORD-2", "DRF-ORD-2", "serves"))
    q.run("compute")
    verdicts(q, ("DN-ORD-1", "DRF-ORD-1", "serves"), ("DRF-ORD-1", "DR-ORD-1", "of"))


def test_markets():
    """N5, D 4 and D 10: a need scoped to two markets."""
    m, t = ladder(only={1, 2})
    m["fields"][-1]["scope"] = "market:SA"
    m["fields"] += [row("fields", f"DRF-ORD-{n}", "a market's thing", [(S, "Order.test")], kind="value", scope=s)
                    for n, s in ((31, "market:AE"), (32, "market:AE,SA"))]
    t["rows"] += rows_of("DN-ORD-2", "DRF-ORD-31", "DRF-ORD-32")
    p = Pilot(m, t)
    p.edit("needs", "DN-ORD-2", variability="optional, by market", variability_reason="DRF-ORD-31: a rule of each market asks for it")
    p.run("compute")
    same("D 4, D 10, scope", "both markets, once each, in alphabetical order", next(n["scope"] for n in p.read("needs") if n["id"] == "DN-ORD-2"), "market:AE,SA")
    passes(p, "N5", "N5, D 4", "a need of two markets that is `optional, by market`")
    p.edit("needs", "DN-ORD-2", variability="common")
    r = fails(p, "N5", "N5, D 4", {"DN-ORD-2": "a need of two markets called common"})
    same("N5, D 4", "that need alone is refused", r.ids("N5"), {"DN-ORD-2"})


def test_elsewhere():
    """N3, D 3: another platform's cell may name a row elsewhere in the model that holds the platform's item. Every row under
    DN-ORD-4 says `not held` for Salla."""
    m = base_model()
    m["records"].append(row("records", "DR-RET-1", "the return", cap_ids="CM-PAY-020"))
    m["fields"].append(row("fields", "DRF-RET-1", "why it came back", [("salla", SA_TOTAL)], kind="value"))
    p = Pilot(m)

    def with_cell(cell, nid="DN-ORD-4", **row_cell):
        q = p.copy()
        for rid, v in row_cell.items():
            q.edit_model(rid.replace("_", "-"), salla=v)
        q.edit("needs", nid, salla=cell)
        q.run("compute")
        return q
    absent = "the item looked for | absent from a complete list at its commit"
    for what, q in (("every row under the need says `not held`, and the cell names a row elsewhere that holds it", with_cell("core | partial | DRF-RET-1")),
                    ("one row is absent from a complete list, the rest `not held`, and the cell names such a row", with_cell("core | partial | DRF-RET-1", DRF_ORD_4=absent)),
                    ("the row elsewhere was joined by role alone, and the cell ends ` | by role`", with_cell("core | partial | DRE-ORD-1 | by role")),
                    ("a row under the need holds it, and the cell names it and one elsewhere that does", with_cell("core | full | DRF-ORD-1, DRF-RET-1", "DN-ORD-1")),
                    ("no row is named, and every one is `not held`: `not read`", with_cell(NOT_READ))):
        passes(q, "N3", "N3, D 3, a row elsewhere", what)
    for what, nid, cell in (
            ("its cell names a row elsewhere that doesn't hold Salla's item", "DN-ORD-4", "core | partial | DRF-PAY-1"),
            ("its cell names two rows elsewhere, and one doesn't hold it", "DN-ORD-4", "core | partial | DRF-RET-1, DRF-PAY-1"),
            ("a row under the need holds it, and its cell names one elsewhere that doesn't", "DN-ORD-1", "core | full | DRF-ORD-1, DRF-PAY-1"),
            ("no row is named, every one is `not held`, and its cell says none", "DN-ORD-4", "none | none | -"),
            ("no row is named, every one is `not held`, and its cell says core", "DN-ORD-4", "core | partial | -"),
            ("every row under it is `not held`, and its cell says none, though it names a row elsewhere that holds it", "DN-ORD-4", "none | none | DRF-RET-1")):
        r = fails(with_cell(cell, nid), "N3", "N3, D 3, a row elsewhere", {nid: what})
        same("N3, D 3, a row elsewhere", f"{what}: that need alone is refused", r.ids("N3"), {nid})
    q = with_cell("core | partial | -")
    q.edit("needs", "DN-ORD-4", evidence=f"{entry(S, 'OrderCancelReason.CUSTOMER')} ;; {entry('salla', 'partner@en order.cancelled')}")
    fails(q, "N3", "N3, D 3, a row elsewhere", {"DN-ORD-4": "no row is named and every one is `not held`, though the need's own evidence holds a key of Salla's"})


def test_absent_kinds():
    """N3, D 3: rows that are all events or extension points, each absent from a complete list, never give `none`: such an
    absence shows only that the platform sends no message, or has no hook. One row of another kind, absent too, does."""
    m = base_model()
    m["events"].append(row("events", "DRE-ORD-5", "an order is refused", absent=M.PLATFORMS))

    def with_rows(cell, *under):
        """DN-ORD-6 with these rows alone, its other ones under DN-ORD-4; Salla's cell as given, the others' not read."""
        b = base_pilot()
        b["rows"] = [x for x in b["rows"] if x["id"] not in ("DRX-ORD-1", "DRT-ORD-1")]
        for rid in ("DRX-ORD-1", "DRT-ORD-1", "DRE-ORD-5"):
            b["rows"] += rows_of("DN-ORD-6" if rid in under else "DN-ORD-4", rid)
        next(n for n in b["needs"] if n["id"] == "DN-ORD-6").update({**dict.fromkeys(OTHERS, NOT_READ), "salla": cell})
        q = Pilot(m, b)
        q.run("compute")
        return q
    event, point, setting = "DRE-ORD-5", "DRX-ORD-1", "DRT-ORD-1"
    for what, under in (("one extension point", (point,)), ("one event", (event,)), ("an event and an extension point", (event, point))):
        r = fails(with_rows(f"none | none | {', '.join(under)}", *under), "N3", "N3, D 3, events and extension points alone",
                  {"DN-ORD-6": f"`none | none`, where the need's rows are {what}, absent from a complete list"})
        same("N3, D 3, events and extension points alone", f"{what}: that need alone is refused", r.ids("N3"), {"DN-ORD-6"})
        passes(with_rows(NOT_READ, *under), "N3", "N3, D 3, events and extension points alone", f"{what}, and the cell is `not read`")
    for under in ((event, point, setting), (event, setting)):
        passes(with_rows(f"none | none | {', '.join(under)}", *under), "N3", "N3, D 3, one row of another kind among them",
               f"{', '.join(under)}, all absent: `none | none` stands")


def test_impact(p):
    """I1: what a change reaches, from parent to child, with its paths; sets by hand."""
    for start, what, want in (
            (TOTAL, "a key", {"DRF-ORD-1", "DN-ORD-1", "DRR-ORD-1", "decision-1"}),
            ("DRF-ORD-1", "a row", {"DN-ORD-1", "DRR-ORD-1", "decision-1"}),
            ("DRF-ORD-2", "a relation field: its target is its parent, not reached by a change", {"DN-ORD-2", "CX-1"}),
            ("DT-1", "a term", {"DN-ORD-2", "DN-ORD-3"}),
            ("DR-CUS-1", "a record: its rows, the field that points to it, and what rests on them",
             {"DRF-CUS-1", "DN-CUS-1", "DRF-ORD-2", "DN-ORD-2", "CX-1"})):
        r = p.run("impact", start)
        same("I1, D 7, what a change reaches", f"{what} ({r.tail() if r.code else 'exit 0'})", (r.code, set(ID.findall(r.out)) - {start}), (0, want))
    r = p.run("impact", TOTAL)
    check("I1, D 7, with its paths", "DRR-ORD-1 is reached only through DRF-ORD-1, so its path names both",
          any("DRF-ORD-1" in ln and "DRR-ORD-1" in ln for ln in r.lines), r.tail())
    check("I1, D 8", "an id no table holds is no success", p.run("impact", "DRF-ORD-99").code != 0)


def test_dependents(p):
    """I1, D 10: what the record reaches against review/dependents.tsv, written by hand; it fails both ways."""
    r = p.run("check", "--only", "I1")
    plain = [ID.sub("", ln) for ln in r.lines]
    check("I1, D 10", "the list equals what the records reach: must pass", r.code == 0 and r.last == {"I1": "pass"} and not r.problems, r.tail())
    check("I1, D 10", "it prints how many items were listed `after`: two", any("after" in ln and re.search(r"\b2\b", ln) for ln in plain), r.tail())
    check("I1, D 10", "the record's own rows are counted: 18 of the order's, 1 of the customer's", any(re.search(r"\b1[89]\b", ln) for ln in plain), r.tail())
    more = lambda item, record="DR-ORD-1": dict(record=record, item=item, path=f"{record} > {item}", listed="before")  # noqa: E731
    q = p.copy()
    q.write("dependents", DEPENDENTS + [more("DRF-ORD-1")])
    passes(q, "I1", "I1, D 10", "a row of the record's own in the list is left out of both")
    for what, rows, item in (
            ("a listed item is not reached", DEPENDENTS + [more("DN-CUS-1")], "DN-CUS-1"),
            ("a listed item is not reached: a need of another kind, which has no link", DEPENDENTS + [more("DN-ORD-5")], "DN-ORD-5"),
            ("a reached item is not listed: a need", [x for x in DEPENDENTS if x["item"] != "DN-ORD-4"], "DN-ORD-4"),
            ("a reached item is not listed: another record's field that points here", [x for x in DEPENDENTS if x["item"] != "DRF-PAY-1"], "DRF-PAY-1"),
            ("a reached item is not listed: the decision, at the end of the chain", [x for x in DEPENDENTS if x["item"] != "decision-1"], "decision-1"),
            ("a reached item is listed for the other record only",
             [x for x in DEPENDENTS if (x["record"], x["item"]) != ("DR-CUS-1", "DN-ORD-2")], "DN-ORD-2")):
        q = p.copy()
        q.write("dependents", rows)
        r = q.run("check", "--only", "I1")
        check("I1, D 9, D 10", f"MUST FAIL: {what}: exit 1, and a problem line names {item}", r.code == 1 and r.last == {"I1": "fail"}
              and {i for ln in r.lines if (m := PROBLEM.match(ln)) and m["check"] == "I1" for i in ID.findall(ln)} >= {item}, r.tail())


def test_sample(p):
    """D 10, the sample: needs on another record's rows; N2 to N5 apply to them, and nothing else does."""
    def lines(**kv):
        one, two = (need("DN-PAY-1", "a merchant sees each {payment} on an order", "core | full | DR-PAY-1", capability="",
                         variability_reason="DR-PAY-1: an order can be free"),     # a term with no entry: D2 doesn't read it
                    need("DN-PAY-2", "a merchant knows which order a payment is for", "core | partial | DRF-PAY-1", capability="",
                         unmet="a payment for two orders", unmet_kind="part", variability_reason="DRF-PAY-1: an order can be free"))
        two.update(kv)
        return [one, two]
    rows = rows_of("DN-PAY-1", "DR-PAY-1") + rows_of("DN-PAY-2", "DRF-PAY-1")      # a relation with no target: D1 doesn't read it
    q = p.copy()
    before = tree(q.dir)
    folder = q.sample(lines(), rows, [search("DN-PAY-2")])
    r = q.run("compute", "--also", folder)
    head, got = M.read_tsv(os.path.join(folder, "needs.tsv"))
    got = [dict(zip(head, x)) for x in got]
    same("D 10, compute --also", "the sample's computed columns are written", (r.code, [(x["scope"], x["status"]) for x in got], got[1]["unmet_status"]),
         (0, [("general", "fitted"), ("general", "fitted in part")], "unread"))
    same("D 10, compute --also", "it makes no link and no view, and changes nothing outside the sample", (
        {k: v for k, v in tree(q.dir).items() if not k.startswith("sample")}, sorted(os.listdir(folder))),
        (before, ["needs.tsv", "rows.tsv", "searches.tsv"]))
    r = q.run("check", "--also", folder)
    same("D 10, check --also", f"a sample that breaks none of N2 to N5: every check passes, N1, D1, D2, L1 and V1 among them ({r.tail()})",
         (r.code, r.last), (0, {c: "pass" for c in CHECKS}))
    r = q.run("write", script=os.path.join(HERE, "needs_views.py"))
    same("D 10, the sample", "written again beside it, the views are the same: none of its needs is in one", (r.code, {
        k: v for k, v in tree(q.dir).items() if not k.startswith("sample")}), (0, before))
    for chk, what, kv, found in (
            ("N2", "a need that names a platform", {"need": "a merchant knows which order Zid's payment is for"}, True),
            ("N3", "a layer off the list", {"shopify": "feature | partial | DRF-PAY-1"}, True),
            ("N4", "a partial fit with no line in searches.tsv", {}, False),
            ("N5", "a kind off the list", {"variability": "mandatory"}, True)):
        q = p.copy()
        folder = q.sample(lines(**kv), rows, [search("DN-PAY-2")] if found else [])
        q.run("compute", "--also", folder)
        fails(q, chk, f"{chk}, D 10, check --also", {"DN-PAY-2": f"in the sample, {what}"}, "--also", folder)
        passes(q, chk, f"{chk}, D 10", "the same folder without `--also`: the sample is not read")


def rank_pilot(needs, extra_rules=()):
    """A pilot of BASE's model whose needs are {id: (capability, rows)}, each fitted in part, so each a candidate; every
    other row of the order is under a line `not known`, DN-ORD-99, which is no need. Its needs are written with the
    highest id first."""
    m, b = base_model(), base_pilot()
    m["rules"] += extra_rules
    used = {r for _, rows in needs.values() for r in rows}
    rows = []
    for nid, (_, ids) in needs.items():
        rows += rows_of(nid, *ids)
    rows += rows_of("DN-ORD-99", *[i for i in ["DR-ORD-1", *ORD_ROWS] if i not in used]) + rows_of("", "DRF-PAY-1")
    old = {x["id"]: x for x in b["rows"]}
    for x in rows:
        x.update({k: old[x["id"]][k] for k in ("target", "move_of") if x["id"] in old})
    lines = [need(nid, "a merchant keeps one thing", f"core | partial | {ids[0]}", capability=cap, unmet="the rest", unmet_kind="part",
                  variability_reason=f"{ids[0]}: a store can run without it") for nid, (cap, ids) in needs.items()]
    lines.append(need("DN-ORD-99", "the rest", kind="not known", reason="what is it for?"))
    p = Pilot(m, dict(b, needs=sorted(lines, key=lambda n: int(n["id"].split("-")[2]), reverse=True), rows=rows,
                      searches=[search(n) for n in needs], capabilities=[]))
    p.run("compute")
    return p


CANDIDATE = re.compile(r"^(DN-[A-Z]{3}-\d+)\t(\d+)\t(\d+)\t(\d+)$")


def ranking(p):
    """([(need, records, capabilities, needs) or the text of a tie line, in order], {need: its indented lines}, the run)."""
    r, out, paths, at = p.run("rank"), [], {}, None
    for ln in r.out.splitlines():
        m = CANDIDATE.match(ln)
        if m:
            at = m[1]
            out.append((at, *map(int, m.groups()[1:])))
        elif ln.startswith("tie: "):
            out.append(ln)
        elif at and ln[:1] in (" ", "\t") and ln.strip():
            paths.setdefault(at, []).append(ln)
    return out, paths, r


def test_rank(p):
    """D 7 and D 10: by the records reached, then the capabilities, then the needs, never by rows; ties; the candidates."""
    O1, O4 = "CM-ORD-001", "CM-ORD-004"

    def ranked(what, q, want):
        got, paths, r = ranking(q)
        same("D 7, D 10, rank", f"{what} (exit {r.code})", (r.code, got), (0, want))
        return paths, r
    paths, r = ranked("DN-ORD-2, one relation, reaches two records; DN-ORD-1, five rows, reaches one",
                      rank_pilot({"DN-ORD-1": (O1, ["DRF-ORD-1", "DRF-ORD-4", "DRF-ORD-6", "DRR-ORD-1", "DRA-ORD-1"]), "DN-ORD-2": (O1, ["DRF-ORD-2"])}),
                      [("DN-ORD-2", 2, 1, 1), ("DN-ORD-1", 1, 1, 1)])
    check("D 10, rank", "a candidate's paths are under it, indented: DN-ORD-2's goes through its relation to the customer",
          any("DRF-ORD-2" in ln and "DR-CUS-1" in ln for ln in paths.get("DN-ORD-2", [])), r.tail())
    named = [row("rules", f"DRR-ORD-{n}", "the note of DRF-ORD-3 is kept", [(S, "Order.note")], kind="policy") for n in (11, 12)]
    ranked("one record each: two capabilities before three needs of one; three equal candidates, their ids in order",
           rank_pilot({"DN-ORD-1": (O1, ["DRF-ORD-3"]), "DN-ORD-2": (O1, ["DRF-ORD-1"]), "DN-ORD-3": (O1, ["DRR-ORD-11"]),
                       "DN-ORD-4": (O1, ["DRR-ORD-12"]), "DN-ORD-5": (O4, ["DRR-ORD-1"])}, named),
           [("DN-ORD-2", 1, 2, 2), ("DN-ORD-1", 1, 1, 3), ("DN-ORD-3", 1, 1, 1), ("DN-ORD-4", 1, 1, 1), ("DN-ORD-5", 1, 1, 1),
            "tie: DN-ORD-3, DN-ORD-4, DN-ORD-5"])
    ranked("two needs before one with more rows",
           rank_pilot({"DN-ORD-1": (O1, ["DRF-ORD-3", "DRF-ORD-4", "DRF-ORD-6"]), "DN-ORD-2": (O1, ["DRF-ORD-1"]), "DN-ORD-3": (O1, ["DRR-ORD-1"])}),
           [("DN-ORD-2", 1, 1, 2), ("DN-ORD-1", 1, 1, 1), ("DN-ORD-3", 1, 1, 1), "tie: DN-ORD-1, DN-ORD-3"])
    ranked("a tie: the lower number first, 2 before 10, whatever the rows and the order in needs.tsv",
           rank_pilot({"DN-ORD-2": (O1, ["DRF-ORD-3"]), "DN-ORD-10": (O1, ["DRF-ORD-4", "DRF-ORD-6"])}),
           [("DN-ORD-2", 1, 1, 1), ("DN-ORD-10", 1, 1, 1), "tie: DN-ORD-2, DN-ORD-10"])
    # the candidates of BASE: DN-ORD-1 is fitted, with a row whose meanings differ; DN-ORD-4 and DN-ORD-6 are not fitted
    ranked("the candidates: a need with a row whose meanings differ, or not met in full by Shopify; no other", p,
           [("DN-ORD-1", 1, 1, 1), ("DN-ORD-4", 1, 1, 1), ("DN-ORD-6", 1, 1, 1), "tie: DN-ORD-1, DN-ORD-4, DN-ORD-6"])
    q = p.copy()
    q.write("searches", [])
    q.run("compute")
    _, r = ranked("a need not met in full and never searched is no candidate on that ground: DN-ORD-4 and DN-ORD-6 are out", q, [("DN-ORD-1", 1, 1, 1)])
    same("D 10, rank, a search not done", "the last line names them", r.lines[-1:], ["not searched: DN-ORD-4, DN-ORD-6"])
    q.edit("needs", "DN-ORD-1", shopify="core | partial | DRF-ORD-1", unmet="its worth in a second currency", unmet_kind="part")
    q.run("compute")
    _, r = ranked("never searched, but with a row whose meanings differ: DN-ORD-1 is a candidate on that ground", q, [("DN-ORD-1", 1, 1, 1)])
    check("D 10, rank, a search not done", "the last line still names the others", bool(r.lines) and r.lines[-1].startswith("not searched: ")
          and {"DN-ORD-4", "DN-ORD-6"} <= set(ID.findall(r.lines[-1])), r.tail())
    # DN-ORD-3 holds the record's own row: it reaches every row of the order, the transaction that points at it, and the
    # customer its relation points to, which is counted and not entered, so DN-CUS-1 is not among its five needs
    q = p.copy()
    q.edit_model("DRE-ORD-1", meanings="conflict", status="disputed")
    q.write("left_out", [{"need": "DN-ORD-6", "reason": "its area is read elsewhere"}])
    q.run("compute")
    ranked("the need with the record's own row; and one design/left_out.tsv names is not ranked", q,
           [("DN-ORD-3", 3, 3, 5), ("DN-ORD-1", 1, 1, 1), ("DN-ORD-4", 1, 1, 1), "tie: DN-ORD-1, DN-ORD-4"])


def layers(hub, first, capability):
    """Needs whose Shopify cells are the first reader's layers, one a need."""
    return [need(f"DN-{hub}-{n}", f"a merchant reaches goal {n}", f"{layer} | full | DR-{hub}-1", capability=capability,
                 variability_reason=f"DR-{hub}-1: a store can run without it") for n, layer in enumerate(first, 1)]


def kappa_pilot(first):
    q = Pilot(tables={**{t: [] for t in TABLES}, "needs": layers("ORD", first, "CM-ORD-001"), "rows": rows_of("DN-ORD-1", "DR-ORD-1")})
    q.run("compute")
    return q


def test_kappa():
    """D 8 and D 10, `kappa`, worked out by hand.
    One folder: (core, core) 4, (core, configuration) 1, (configuration, configuration) 3, (configuration, core) 2: n = 10,
    p = 7/10, e = (5 x 6 + 5 x 4)/100 = 1/2, kappa = 0.4, half of the interval 1.96 x sqrt(0.21/(10 x 0.25)) = 0.568.
    With the sample, (core, core) and (core, configuration): n = 12, p = 8/12, e = (7 x 7 + 5 x 5)/144 = 74/144,
    kappa = 22/70 = 0.314, half of the interval 1.96 x sqrt((2/9)/(12 x (70/144)^2)) = 0.549."""
    C, F = "core", "configuration"
    calls = [(C, C)] * 4 + [(C, F)] + [(F, F)] * 3 + [(F, C)] * 2
    a = kappa_pilot([x for x, _ in calls])
    folder = a.sample(layers("CUS", [C, C], ""), rows_of("DN-CUS-1", "DR-CUS-1"))
    a.run("compute", "--also", folder)

    def second(hub, called):
        return [{"need": f"DN-{hub}-{n}", "layer": x, "degree": "full", "unmet": "", "evidence": ""} for n, x in enumerate(called, 1)]

    def kappa(rows, *more):
        """The run, and every number with a decimal point it prints, as printed."""
        f = os.path.join(a.top, "fit-reader2.tsv")
        M.write_tsv(f, READER2, rows)
        r = a.run("kappa", f, *more)
        return r, set(re.findall(r"(?<![\w.])-?\d+\.\d+", r.out.replace("\u2212", "-")))
    own, sampled = second("ORD", [y for _, y in calls]), second("CUS", [C, F])
    r, nums = kappa(own)
    check("D 10, kappa", "one folder: 0.40", r.code == 0 and "0.40" in nums, r.tail())
    check("D 10, kappa's 95% interval", "-0.17 to 0.97", {"-0.17", "0.97"} <= nums or "0.57" in nums, r.tail())
    same("D 10, kappa", "every number has two decimals", [x for x in sorted(nums) if not re.search(r"\.\d\d$", x)], [])
    check("D 8, kappa", "with the number of needs, 10", bool(re.search(r"(?<![\w.-])10(?![\w.%])", r.out)), r.tail())
    check("D 8, kappa", "the two readers' layers as a table", all(x in r.out for x in (C, F)), r.tail())
    r, nums = kappa(own + sampled, "--also", folder)
    check("D 10, kappa --also", "over the pilot and the sample: 0.31, from -0.23 to 0.86",
          r.code == 0 and "0.31" in nums and ({"-0.23", "0.86"} <= nums or "0.55" in nums), r.tail())
    for what, pattern in (("7 of 10", r"0\.70(?!\d)|\b70(\.00)?\s?%|\b7\s?(of|/)\s?10\b"), ("1 of 2", r"0\.50(?!\d)|\b50(\.00)?\s?%|\b1\s?(of|/)\s?2\b")):
        check("D 8, kappa", f"the agreement in each folder apart: {what}", bool(re.search(pattern, r.out)), r.tail())
    for what, rows, more, named in (("lacks a need", own[:-1], (), "DN-ORD-10"), ("has one more", own + second("ORD", [C] * 11)[-1:], (), "DN-ORD-11"),
                                    ("lacks a need of the sample", own + sampled[:-1], ("--also", folder), "DN-CUS-2")):
        r, _ = kappa(rows, *more)
        check("D 10, kappa", f"MUST FAIL: the second reader's file {what}: exit 1, and it names {named}",
              r.code == 1 and set(ID.findall(r.out + r.err)) == {named}, r.tail())
    a = kappa_pilot([C] * 5)
    r, _ = kappa(second("ORD", [C] * 5))
    check("D 10, kappa", "every call of both readers is one layer: it prints `not tested`", "not tested" in r.out, r.tail())


def blind_pilot(shown):
    """BLIND: the same needs, rows and Shopify items. With `shown` False, the cells, fits and searches hold every word
    the blind file must not show; with True, each fit is the plainest one."""
    hidden = [("core | partial", "elsewhere in its model"), ("configuration | full", "computed"),
              ("extension it names | partial", "an extension it names"), ("buildable | none", "outside the platform"), ("none | none", "")]
    items = ["Order.totalPriceSet", "Order.customer", "Order.note", "Order.cancelReason", "Order.tags"]
    m, p = {f: [] for f in M.ITEM_FILES}, {t: [] for t in TABLES}
    p["capabilities"] = []
    m["records"] = [row("records", "DR-ORD-1", "the order", [(S, "Order")], cap_ids="CM-ORD-001"),
                    row("records", "DR-CUS-1", "the customer", [(S, "Customer")], cap_ids="CM-CUS-001")]     # the sample's
    m["fields"] = [row("fields", "DRF-CUS-1", "the customer's full name", [(S, "Customer.displayName")], kind="value")]
    for n, ((fit, how), item) in enumerate(zip(hidden, items), 1):
        rid, nid = f"DRF-ORD-{n}", f"DN-ORD-{n}"
        m["fields"].append(row("fields", rid, f"the named thing number {n}", [(S, item)], ["salla"], realized="" if shown else how, kind="value"))
        nd = need(nid, f"a merchant reaches goal number {n}", f"core | full | {rid}", why=f"goal number {n} keeps the store going",
                  variability_reason=f"{rid}: a store can run without it", others={"salla": f"none | none | {rid}"})
        if not shown:
            nd.update(shopify=f"{fit} | {rid}", evidence=entry(S, "OrderCancelReason.CUSTOMER") if n == 1 else "",
                      reason="WORD-REASON", variability="common", variability_reason=f"{rid}: WORD-VARIABILITY")
            if "full" not in fit:
                nd.update(unmet="WORD-UNMET", unmet_kind="part")
                if n != 5:                            # the last has no search, so its status is unread
                    p["searches"].append({"need": nid, "route": "WORD-ROUTE", "phrasings": "WORD-A ;; WORD-B ;; WORD-C",
                                          "read": "WORD-READ", "found": "WORD-FOUND"})
        p["needs"].append(nd)
        p["rows"] += rows_of(nid, rid)
    p["rows"] += rows_of("DN-ORD-1", "DR-ORD-1")
    q = Pilot(m, p)
    q.run("compute")
    return q


def test_blind():
    """D 8, `blind`: what it shows, and what it never does."""
    def blind(q, *more):
        f = os.path.join(q.top, "blind.out")
        r = q.run("blind", f, *more)
        return (open(f, encoding="utf-8").read() if r.code == 0 and os.path.isfile(f) else ""), r
    plain, r = blind(blind_pilot(True))
    check("D 8, blind", "it writes the second reader's file", bool(plain), r.tail())
    a = blind_pilot(False)
    full, r = blind(a)
    for n, item in enumerate(["Order.totalPriceSet", "Order.customer", "Order.note", "Order.cancelReason", "Order.tags"], 1):
        for what, text in (("the need", f"a merchant reaches goal number {n}"), ("its why", f"goal number {n} keeps the store going"),
                           ("its row's name", f"the named thing number {n}"), ("Shopify's item", item), ("the item's key", KEYS[S, item])):
            check("D 8, blind, each need", f"DN-ORD-{n}: {what}", text in full)
    check("D 8, blind", "never a key the first reader added", bool(full) and KEYS[S, "OrderCancelReason.CUSTOMER"] not in full
          and "OrderCancelReason.CUSTOMER" not in full)
    same("D 8, blind", "never a search, nor the first reader's reasons or unmet part", sorted(set(re.findall(r"WORD-[A-Z]+", full))), [])
    same("D 8, blind", "never how a cell says it is realized", [w for w in M.REALIZED if re.search(rf"\b{w}\b", full)], [])
    # whatever its headings and instructions say, they can't differ with the first reader's answers
    check("D 8, blind, never a layer, a degree or a status", "two pilots that differ only in these, the searches, the keys added and "
          "how cells are realized give the same file", bool(full) and full == plain,
          "the lines that differ: " + repr([x for x in full.splitlines() if x not in plain.splitlines()][:5]))
    same("D 8, blind, an order drawn by a seed", "the same folder gives the same file again", blind(a)[0], full)

    folder = a.sample([need(f"DN-CUS-{n}", f"a merchant reaches the sample's goal number {n}", "configuration | full | DRF-CUS-1", capability="",
                            why=f"the sample's reason number {n}") for n in range(1, 6)], rows_of("DN-CUS-1", "DRF-CUS-1"))
    a.run("compute", "--also", folder)
    both, r = blind(a, "--also", folder)
    goals = re.findall(r"a merchant reaches (goal|the sample's goal) number (\d)", both)
    same("D 8, blind --also", "each need of both folders is in the one file, once", sorted(goals),
         sorted((g, str(n)) for g in ("goal", "the sample's goal") for n in range(1, 6)))
    check("D 8, blind --also", "both folders in one order: neither folder's needs stand all together",
          len(re.sub(r"(.)\1+", r"\1", "".join(g[0] for g, _ in goals))) > 2, repr(goals))
    check("D 8, blind --also", "the sample's rows and Shopify's item with its key are shown", all(
        x in both for x in ("the customer's full name", "Customer.displayName", KEYS[S, "Customer.displayName"], "the sample's reason number 1")), r.tail())


def main():
    if not os.path.isfile(SCRIPT):
        print("method/needs_model.py doesn't exist yet: these tests are written before it (D 8)")
        sys.exit(1)
    p = Pilot()
    model = tree(p.model)
    r = p.run("compute")
    if r.code != 0:
        check("D 8, compute", "BASE, which breaks no rule: exit 0", False, r.tail())
    else:
        views = p.run("write", script=os.path.join(HERE, "needs_views.py"))
        same("D 8, needs_views.py write", f"BASE's views are written ({views.tail() if views.code else ''})", views.code, 0)
        for t in (test_usage, test_compute, test_checks, test_contexts, test_decision, test_suspects, test_chain, test_impact, test_dependents,
                  test_sample, test_rank, test_nothing, test_versions, test_gone, test_verdict_refused):
            t(p)
        test_names()
        test_markets()
        test_elsewhere()
        test_absent_kinds()
        test_ladder()
        test_kappa()
        test_blind()
        same("D 2, the model's tables", "read where they stand, never edited", tree(p.model), model)
    if failures:
        print(f"{len(failures)} failed:\n  " + "\n  ".join(failures))
        sys.exit(1)
    print("all needs_model tests pass")


if __name__ == "__main__":
    main()
