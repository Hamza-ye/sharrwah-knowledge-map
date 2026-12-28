# Inspection of the domain's records design (12 December 2026)

**What this is:** an inspection, before anything runs, of [`studies/class-model/briefs/DR-domain-design.md`](briefs/DR-domain-design.md) (written at [`50a71b2f`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/50a71b2f7a5733bf4385c61db2f6ba26acd0b397), unchanged at [`1ddfc3ae`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1ddfc3ae4fb11fcbd8bc2f199ab3bdeb8cf01ca9)). It is read against what governs it:
- [`PLAN.md`](../../PLAN.md), Stage 4A ("The domain's records, before GM", lines 233 to 244, with the qualities pass at 224 and the review at 246) and section 8 (lines 436 to 439);
- the founder's row of 12 December ([`founder-decisions.tsv:35`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/founder-decisions.tsv?plain=1#L35));
- [`reports/domain-foundation.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/domain-foundation.md), sections 1, 5, 8 and 9;
- [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-test.md), E1 to E8 and the appendix;
- the tools [`method/schema_type.py`](../../method/schema_type.py), [`method/quote_check.py`](../../method/quote_check.py) and [`method/observed_archive.py`](../../method/observed_archive.py).

The inspector wrote none of it and changed no file except this one. Evidence was read at observed-sh [`b22c71ed`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6), observed-sa [`ef100c5d`](https://github.com/Hamza-ye/observed-sa/commit/ef100c5dc6274cbbdd3628d140e7c83de50257e6), other-product-class [`0d79b794`](https://github.com/Hamza-ye/other-product-class/commit/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4), the WooCommerce 11.2.1 release, and this repository at [`1ddfc3ae`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1ddfc3ae4fb11fcbd8bc2f199ab3bdeb8cf01ca9). Commands ran from the repository's root, with Python run as `python3 -I`. Line numbers are at [`1ddfc3ae`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1ddfc3ae4fb11fcbd8bc2f199ab3bdeb8cf01ca9).

**Marks.** Each claim is marked *fact* (checked here, with its file and line or command) or *reading*. **Must fix** means the run would write wrong rows, send a capture request for what is already held, or fail to do what the founder's decision or the plan requires. **Should fix** means the result would be less consistent, harder to check, or more costly than it needs to be. **Note** is for the record.

**What holds** (facts, from the design's text):
- It reads the nine the decision names, by the decision's own grouping: six hub records and three mechanisms (design:7, 22 to 32).
- It keeps the rule of two platforms, one of them Salla or Zid where held (design:37, 75, 118).
- It states the plan's cost factors (design:127 to 132) and weighs three routes (design:134 to 137).
- It puts money and the event and extension contract first, which is what [`STATE.md:69`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/STATE.md?plain=1#L69) says T6a waits on.
- It adds nothing outside the nine.

**In one paragraph** (*a reading*). The design is the right shape: script first, then agents, with rows in the model. But it is built on a table of what is held that misses most of what the first record, money, needs. Salla's and Zid's own API references are held. So are Salla's store-wallet answers, with its payout schedule and its withdrawal rule, and Zid's ZidPay deposits and orders. Salla's capture request would ask for what is held, and step 0, as specified, would miss the same things again. The row design can't record per platform whether something is stated, seen in an instance, absent or not held. Three of its five statuses will be applied differently by different agents. Across platforms, alignment "by stated evidence" comes down almost everywhere to a reading on meaning. The design itself already pairs two different records by name: Salla's settlements, held for partners, with Shopify's payouts. The key check would pass a field quoted under the wrong type. T6a can't be framed after money and events alone, because merchant of record is on the order and the market, and payouts go to the owner's business entity. The plan's move of the hub records' qualities into this work, and of the omission control, isn't carried, and neither are checkout or the store's owner. `depends.tsv` has no keys for the founder's rows or the architecture plan's rulings, and its impact test can't fail.

## The findings at a glance

| Id | Severity | In one line |
| --- | --- | --- |
| DR-1 | must fix | Section 2 and section 7 miss held shapes, most of them for money. Salla's capture request asks for what is held, and step 0 would miss them again |
| DR-2 | must fix | The extractor reads Salla's mixed `docs-dataschemas`, not its Merchant API reference. It has no source for Zid's held OpenAPI pages, instances or code, and no column for an item's surface |
| DR-3 | must fix | T6a's evidence isn't complete after money and events. Merchant of record is on the order and the market, and payouts go to the owner's business entity |
| DR-4 | must fix | Statuses: no per-platform state, and three of five statuses are ambiguous. Actors have no status, and the open view's "trigger" has no column |
| DR-5 | must fix | Alignment across platforms is a reading on meaning almost everywhere. Section 7 already pairs two records by name |
| DR-6 | must fix | The key check passes a field quoted under a type that doesn't have it (tested) |
| DR-7 | must fix | It reads less than required: qualities beyond bounds, the omission control the plan moved here, checkout, and the store's owner |
| DR-8 | must fix | `depends.tsv`: no keys for founder rows or architecture rulings, the currency ruling missing, an untyped relation, an impact test that can't fail, and no detection of changed evidence |
| DR-9 | should fix | No boundary for a record within a schema, no rule for `cap_ids`, and no grain for what agents align |
| DR-10 | should fix | The event and extension contract, and settings, have no form of row |
| DR-11 | should fix | "varies" doesn't carry a variation point: no `vp_id`, no binding time |
| DR-12 | should fix | "2026-10" names two captures that differ in 191 types. The one meant is no longer observed-sh's default |
| DR-13 | should fix | Cost: no estimate, no budget, no trigger. Cheaper routes of equal result are overlooked |
| DR-14 | should fix | No "done when": the report's own measures of success aren't adopted |
| DR-15 | should fix | Four of section 8's six controls don't control their risk, and four risks are missing |
| DR-16 | note | Counts and claims in section 2 and section 7 that don't check |
| DR-17 | note | observed-sh has no [`structures/REGISTER.tsv`](https://github.com/Hamza-ye/observed-sh/blob/24fd48bfad858247562939af27174bed1388a7f9/structures/REGISTER.tsv) |
| DR-18 | note | The id prefixes `S-`, `R-`, `A-` and `F-` read beside the subjects and the statement ids |

---

## Must fix

### DR-1. Section 2 and section 7 miss shapes that are held, most of them for money, the first record. Salla's capture request would ask for what is held, and step 0 would miss the same shapes again.

**Found.**
- **What the design says** (facts, from its text):
  - Salla's money has "no payout or transaction schema" (design:24).
  - Salla's inventory has "Branch; no stock schema" (design:28).
  - Zid holds "none" for money, the order, products, inventory and customers (design:24 to 29).
  - BigCommerce holds "none" for money and markets (design:24, 31).
  - Section 7 says Zid's API reference "is not held" (design:108), and asks Salla for "stock and inventory, payouts and settlements, returns" (design:110).
- **What is held** (facts):
  1. **Salla's API reference.** observed-sa [`structures/salla/docs-operations/md-openapi/`](https://github.com/Hamza-ye/observed-sa/tree/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi) holds 285 OpenAPI 3.0.1 documents ([`structures/REGISTER.tsv:110`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/REGISTER.tsv?plain=1#L110)). Each has its request and response schemas, and 261 state their scopes.
     - `GET /transactions`, "all of the Store Owner's payment transactions": its component `Transaction` has id, customer, references, total, payment_method, status, card, available_actions, created_at and notes.
     - `/settlements/instant`: its component `Settlement` has a status enum of pending, ready, settled and canceled, each value with its own meaning.
     - `/products/quantities`, `/products/quantities/audit` (`QuantityAudit`: old_quantity, new_quantity, unlimited_quantity, reason, user) and `/products/quantities/quantity-change-reason`.
     - `/branches/allocation`, `/orders/statuses`, `/orders/{order_id}/histories`, `/shipments/{shipment_id}/return`, `/payment/methods`, `/currencies` and `/users`.
     - The command:

       ```
       python3 -I -c "import json; rows=[json.loads(l) for l in open('/home/user/observed-sa/structures/salla/docs-operations/md-openapi/items.jsonl')]; ..."
       ```

       It printed the components above, for instance `Settlement {"status": {"enum": ["pending","ready","settled","canceled"], ...}}` and `QuantityAudit old_quantity integer | Previous quantity value`.
  2. **Salla's run answers.**
     - observed-sa [`index/rest-endpoints.tsv:149`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/index/rest-endpoints.tsv?plain=1#L149) lists `GET /admin/v2/store-wallet/wallet/summary`, called 8 times. The same index lists `/admin/v2/transactions`, `/admin/v2/inventory`, `/admin/v2/products/quantities` and `/merchant-reports/v1/wallets/transactions-list`.
     - The body [`raw/runs/20261008T122729Z-sweep-merchant-menus-ar/responses/1722.json`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261008T122729Z-sweep-merchant-menus-ar/responses/1722.json) (in git) holds:
       - `total_balance`;
       - `payout_schedule_messages` ("يتم تحويل مستحقاتك كل يوم أربعاء عند تجاوز الرصيد 100 ريال.", and for cash on delivery "كل أحد وأربعاء");
       - a wallet with `can_withdraw: false` and `withdraw_disabled_reason: "store_documents_required"`.

       That is a payout record, a bound and an authority rule, from Salla's own payment service.
  3. **Zid's API reference, held in this repository.**
     - [`evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/`](../../evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items) holds 70 docs.zid.sa pages (`ls | grep -c docs.zid.sa`). Among them:
       - `067` view-order, an OpenAPI 3.0.1 document of 3,793 lines with `order_status` and `payment_status`;
       - `020` create-reverse-orders (returns);
       - `043` list-store-locations and `040` list-of-payment-method;
       - `070` webhooks, which names `order.create`, `order.status.update`, `order.payment_status.update`, `product.*` and `customer.*`.
     - Zid's own [`GAPS.md:18`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/docs/GAPS.md?plain=1#L18) points to them ("sharrwah-knowledge-map holds some of their pages ([`evidence/product-class/`](../../evidence/product-class))").
  4. **Zid's run answers.**
     - Zid's [`README.md:30`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/README.md?plain=1#L30) names them as where to read "What the dashboard's API answered".
     - Held:
       - `/v1/managers/store/orders/`: 133 KB of orders with `order_status`, `display_status` and `currency_code`;
       - `/orders/custom-statuses`: New, Preparing, Ready, In delivery, Delivered, and the rest;
       - `/zidpay/transactions`;
       - `/zidpay/deposits`, Zid's payout: `amount`, `fees`, `netAmount` with `currencyIso`, `bankIBan` and `depositDate`;
       - `/managers/store/customers`;
       - `/v1/locations`, with `active_locations_limit: 6`;
       - `/v1/stock-history`, `/v1/stocks-transfers` and `/v1/stocks/adjustment-reasons`;
       - `/managers/permissions-grouped` and `/managers/store/kyc-schema`.
     - The design's own table counts Zid's `store-feature-flags` and `plans-offered` (design:32). Those are held only as answers (zid [`structures/REGISTER.tsv:10-11`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/REGISTER.tsv?plain=1#L10-L11), status "held as an answer"). By the design's own criterion, then, these answers count too.
  5. **BigCommerce.** It holds [`structures/payment-gateways/`](https://github.com/Hamza-ye/other-product-class/tree/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/bigcommerce/structures/payment-gateways) ("the Embedded Payment Providers with their features (manual capture, 3D Secure, multicurrency, stored methods, recurring …)", [`REGISTER.tsv:9`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/bigcommerce/structures/REGISTER.tsv?plain=1#L9)) and `localization-countries/` ([`REGISTER.tsv:3`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/bigcommerce/structures/REGISTER.tsv?plain=1#L3)). Its runs hold answers on `/currencies`, `/localization-settings` and `/payments/profiles`.
  6. **WooCommerce's own payment service.** The run [`20261029T023950Z-plugin-code`](https://github.com/Hamza-ye/other-product-class/tree/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/woocommerce/raw/runs/20261029T023950Z-plugin-code) holds WooPayments 11.2.0's source ([`urls.txt`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/woocommerce/raw/runs/20261029T023950Z-plugin-code/urls.txt)). The test store's runs hold `wc/v3/payments/deposits/overview-all` (4 calls). The money cell (design:24) doesn't name WooPayments.
- **Why it matters** (*a reading*).
  - Money runs first, and T6a waits on "the platforms' own payment services" ([`STATE.md:69`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/STATE.md?plain=1#L69)). Read from the table, Salla's and Zid's payment services would be marked open with a capture request, and the rule of two would look met by Shopify plus WooCommerce's list of gateways.
  - The founder's standing decision of 30 October ("How what the evidence repositories hold is read before a capture request goes out", [`founder-decisions.tsv`](../../founder-decisions.tsv)) and [`handoffs/README.md`](../../handoffs/README.md), step 1, both rule out a request for what is held.
- **Step 0 would repeat the miss** (*a reading*).
  - Its sources are "each repository's [`structures/REGISTER.tsv`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/zid/structures/REGISTER.tsv) and indexes" (design:64). Neither Zid's answers nor this repository's [`evidence/product-class/`](../../evidence/product-class) is in a register or an index.
  - observed-sh's register is retired (DR-17).
  - A script that matches structures to records by name would find `docs-operations` under no record's name.

**Fix.**
- **Step 0 reads one level down.** For each platform: its guides first, then its register or catalog, then the items inside it:
  - the paths of each API reference (Salla's `docs-operations`; Zid's pages in [`evidence/product-class/`](../../evidence/product-class));
  - the endpoints its runs answered: observed-sa [`index/rest-endpoints.tsv`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/index/rest-endpoints.tsv), each Zid, BigCommerce and WooCommerce run's `answers.jsonl`, and observed-sh's run answers and [`derived/`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/derived) operation catalogues;
  - WooCommerce's code.

  The record each item serves is an agent's assignment, a reading, reviewed, never a match on names.
- **Rewrite section 7.**
  - Drop the Salla request: it is held.
  - Narrow Zid's to what neither the 70 pages nor the answers hold, named after step 0.
  - Keep BigCommerce's, naming the rows it could change.
- **Correct section 2's cells now** (appendix A), so the run brief doesn't inherit them.

### DR-2. The extractor reads Salla's mixed `docs-dataschemas`, not its Merchant API reference. It has no source for Zid's OpenAPI pages, instances or code, and nothing records which surface an item comes from.

**Found.**
- **What the extractor reads** (fact): Shopify's GraphQL schema, Salla's [`docs-dataschemas/definitions`](https://github.com/Hamza-ye/observed-sa/tree/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-dataschemas/definitions), the event lists, the permission lists, and WooCommerce's REST item schemas (design:65 to 72).
- **`docs-dataschemas` mixes surfaces** (facts, from [`definitions/items.jsonl`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-dataschemas/definitions/items.jsonl), each schema's `source.uri`):
  - Three schemas are titled "Order":
    - `1307351`, 8 properties, from `twilight-engine/thank-you`;
    - `1387922`, 18 properties, from `twilight-engine/order-details`;
    - `17383732`, 40 properties, from the Merchant API page.
  - The table's other Salla schemas come from the theme engine or from App Functions' event pages, not the Merchant API:
    - ProductVariant (`1307391`) from `twilight-engine/options`;
    - Store (`1387925`) from `twilight-engine/global-variables`;
    - Customer (`1307288`) and Branch (`1307300`) from App Functions' event pages.
  - 70 of the 409 have no properties. Among them are "Order Completed" (`10821252`) and "Payment Failed" (`10824838`), which the table cites as Salla's order and money evidence (design:24, 26). Both come from App Functions' cart and checkout page. That page lists customer storefront events: "`Payment Failed` - Customer completes an order" ([`docs-event-lists/app-fuctions.events-cart-checkout/items.jsonl`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-event-lists/app-fuctions.events-cart-checkout/items.jsonl#L10), line 10). They are not states of an order or a payment.
- **`docs-operations` holds the Merchant API's own record shapes** (fact): `ProductDetails` (56 properties), `OrderDetails` (40), `Transaction`, `Settlement` and `QuantityAudit`, each operation with its scope. The scope is the authority [`actors.tsv`](domain/actors.tsv) asks for (design:49).
- **Zid's 70 held pages use the same Apidog OpenAPI form** (fact: `openapi: 3.0.1` at line 6 of `067` and `020`). One extractor can serve both platforms.
- **Instances and code have no extractor** (facts):
  - Shopify's 762 order-journey deliveries ([`structures/shopify/webhook-deliveries/demo-fake-dev-store@2026-11-02-order-journeys/`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/webhook-deliveries/demo-fake-dev-store@2026-11-02-order-journeys)) are transitions observed in order: checkouts/create 25, orders/create 26, orders/paid 23, fulfillments/create 10, orders/fulfilled 9, returns/approve 4, refunds/create 4, and others.
  - Salla's `app-webhook-deliveries` holds 16 deliveries (`REGISTER.tsv:114`).
  - WooCommerce's literal sources:
    - its order statuses ([`includes/wc-order-functions.php:104-115`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/dc5df8eaa8a54917e839de8d0c07c3089e17b1b1/evidence/product-class/woocommerce-11.2.1/files/includes/wc-order-functions.php#L104-L115));
    - its tables ([`includes/class-wc-install.php:1458`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/dc5df8eaa8a54917e839de8d0c07c3089e17b1b1/evidence/product-class/woocommerce-11.2.1/files/includes/class-wc-install.php#L1458), and 1853 to 2185);
    - its roles and capabilities (`create_roles`, :2326; `get_core_capabilities`, :2414);
    - its webhook topics, each with the hooks that fire it ([`includes/class-wc-webhook.php:1020`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/dc5df8eaa8a54917e839de8d0c07c3089e17b1b1/evidence/product-class/woocommerce-11.2.1/files/includes/class-wc-webhook.php#L1020) onward: `'order.updated' => array( 'woocommerce_update_order', 'woocommerce_order_refunded' )`).
- **No surface column** (fact): the extract's columns (design:50) have none.

**Fix.**
- **Salla:** extract `docs-operations`' components and scopes first. Use `docs-dataschemas` only as a cross-check, with its page.
- **Zid:** extract the held OpenAPI pages with the same code.
- **Instances:** add an extractor for answers and deliveries: the JSON path, the type as seen, an example, and the file and pointer. The status rule for an instance is in DR-4.
- **WooCommerce:** extract the literal SQL, the status list, the capabilities, and the map from topic to hook. For the REST schemas, see DR-13.
- **Surface:** add a `surface` column to [`extract/`](domain/extract) (Merchant API, theme engine, App Functions, storefront, admin answer, webhook delivery, code). State the rule: a record's fields come from its platform's admin or merchant API; the other surfaces are evidence for events or views of the record.

### DR-3. T6a's evidence isn't complete after money and events. Merchant of record is on the order and the market, and payouts go to the owner's business entity.

**Found.**
- **The design's claim:** "Together these give T6a its evidence: the platforms' own payment services, merchant of record (CM-MKS-003), and how providers plug in" (design:85).
- **Merchant of record is on the order** (fact). Shopify's `Order.merchantOfRecordApp`: "The application acting as the Merchant of Record for the order" (`grep -c -i "merchant of record\|merchantOfRecord"` on the 2026-10 `items.jsonl` gives 2).
- **Payouts go to the owner's business entity** (fact).
  - `ShopifyPaymentsPayout.businessEntity` is `BusinessEntity!` (`schema_type.py … ShopifyPaymentsPayout`).
  - `BusinessEntity` is "A legal entity through which a merchant operates … can be associated with its own `ShopifyPaymentsAccount`. `Market` objects can be assigned to a business entity to determine payment processing and `Order` attribution" (`schema_type.py … BusinessEntity`).
- **Those records come later** (facts):
  - CM-MKS-003 is in area MKS ([`merged/capabilities.tsv`](merged/capabilities.tsv)), the market-parameter mechanism, which runs fifth (design:89).
  - The owner runs fourth (design:88), and the order second (design:86).
- **So** (*a reading*): after step 1, T6a has the payment services and how providers plug in, but not who is merchant of record or whom payouts go to. Money's relation rows would also point at records not yet read (order, owner, market), and the row form gives them no target id.

**Fix.**
- Define the first read as money together with the money-bearing parts of the order, the owner and the market:
  - on Shopify: the Order's money and merchant-of-record fields, `BusinessEntity`, and Market's payment assignment;
  - their Salla and Zid equivalents: the store-wallet's `store_validation`, the `kyc-schema` workflows, and Zid's `kyc-schema` answer.
- Or run DR-13's skeleton pass first.
- Either way, state which of T6a's questions step 1 answers and which wait for a later record.

### DR-4. The statuses can't record a platform's own state, and three of the five will be applied differently. Actors have no status, and the open view's "trigger" has no column.

**Found** (the design's text is fact; how agents would apply it is *a reading*):
- **One status per row, several platforms per row.** One status (design:45 to 49) must stand for several platforms, and a platform's cell can be any of:
  - stated in a complete list (an introspection, an OpenAPI document);
  - seen in an instance (an answer: a field present, where a null may be left out);
  - absent from a complete list;
  - not held.

  The plan counts absence "only from a complete list" (risk 5, [`PLAN.md:417`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L417)), and the model keeps "nothing held" apart from "absent" ([`reports/domain-foundation.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/domain-foundation.md), section 1). The row form can't.
- **established:** "stated by the platforms that hold it, named" (design:54). Where only Shopify holds a field, one agent writes established, since Shopify is "the platforms that hold it", and another writes open, since the rule of two isn't met ([`PLAN.md:239`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L239)).
- **varies:** "the platforms state it differently" (design:55).
  - Shopify's `MoneyV2 {amount, currencyCode}`, Salla's Settlement `amount` (a number, its currency held elsewhere) and Zid's deposit `{value, currencyIso}` differ in shape and agree in meaning. One agent writes varies, another established.
  - If shape counts, nearly every field varies, and the founder's open view (design:104) lists most of the model.
- **disputed:**
  - The plan says "disputed between references" ([`PLAN.md:238`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L238)). The design makes it a conflict within one platform, and moves differences between platforms to varies (design:56).
  - That restates a rule rather than quoting it ([`PLAN.md:83`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L83): "A brief quotes the rules it applies from their source"). Ruling 1 lists "The five statuses" (design:149), not this change.
- **open:** "not held for any platform, or no platform can tell (law, a market's practice, Sharrwah's choice)" (design:58). That is one word for three different things: what a capture would find, what is for a lawyer, and what is Sharrwah's decision. The founder asked to see "what is genuinely open for later discovery or decision" kept apart ([`founder-messages/2026-12-12-domain-foundation.md:41`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/founder-messages/2026-12-12-domain-foundation.md?plain=1#L41)).
- **Actors carry no status.** [`actors.tsv`](domain/actors.tsv) (design:49) has no status column, so an actor's authority can't be marked inferred or open. The plan asks it of every item ([`PLAN.md:238`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L238): "Each item states whether it is established …").
- **"trigger" has no column, and two meanings.**
  - The open view lists items "with its trigger" (design:104), but no file has a column for it.
  - [`states.tsv`](domain/states.tsv)'s `trigger` (design:47) is what fires a transition: one word, two meanings.

**Fix.**
- **Per-platform cells:** `<value> | <how held>`, where how held is one of: stated in a complete list, stated on a page, seen in an instance, observed in a delivery or run, absent from a complete list at its commit, or not held.
- **The row's status, computed by script from the cells:**
  - **established:** two or more platforms state it, one Salla or Zid where held, with the same declared meaning. Shape differences go in a `shape` column, not the status.
  - **varies:** the meanings differ, each kept with its scope.
  - **disputed:** between references, as the plan says, or within one.
  - **open:** with `closes_by` (capture, law (the founder's), market practice, or Sharrwah's decision) and `settled_when`.
- Add the status to [`actors.tsv`](domain/actors.tsv), and rename [`states.tsv`](domain/states.tsv)'s `trigger` to `fired_by`.
- Quote [`PLAN.md:238`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L238) in the brief, and list each change to it as a ruling for veto.

### DR-5. Across platforms, alignment "by stated evidence" is a reading on meaning almost everywhere. Section 7 already pairs two different records by name.

**Found.**
- **No key or link joins the platforms** (*a reading*, from the shapes read): each platform's ids are its own, and no Salla page links to Shopify's. The one shared key is an external code list, and even there only one side names it (facts):
  - Shopify's `CurrencyCode`: "Currency codes include standard ISO 4217 codes";
  - Salla's `Currencies.code`: "Code of the currency", with the example "SAR" and no standard named.
- **An example of a pairing by name** (facts):
  - Shopify's `ShopifyPaymentsPayout`: "A transfer of funds between a merchant's Shopify Payments balance and their `ShopifyPaymentsBankAccount`".
  - Salla's `POST /settlements/instant`: "allows you to temporarily withhold a specific amount of money for settlement from the Merchant's wallet", "allowed only for dropshipping applications". Its status `settled` means "when money is successfully transfered to the Partner".
  - The model already says so: CM-PAY-031, "Amounts withheld from the merchant's wallet for app partners" ([`merged/capabilities.tsv:142`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/studies/class-model/merged/capabilities.tsv?plain=1#L142)).
  - Yet design:110 asks Salla for "payouts and settlements" together, and design:24 frames Salla's money as lacking a "payout or transaction schema". Salla's payout is the store-wallet's payout schedule (DR-1).
- **So the mark doesn't discriminate** (*a reading*). "A join on meaning is marked as a reading" (design:60) marks nearly every join, so it doesn't tell a safe join from a risky one. The review "samples" them (design:120) at no stated rate.

**Fix.**
- **A closed list of bases:**
  - `standard`: both platforms name the same external list;
  - `link`;
  - `declared meaning`: both platforms' descriptions quoted in the row, at their commits;
  - `role`: a reading; the same place in a flow, with no declared meaning.

  Only `standard`, `link` and `declared meaning` can make a row established.
- Send every join on a field of kind money, state or relation to the independent review, not a sample.
- Drop "payouts and settlements" from section 7.

### DR-6. The key check would pass a field quoted under a type that doesn't have it.

**Found** (fact, tested):

```
$ python3 -I method/quote_check.py "observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:raw/runs/20260930T002617Z-graphql-introspection/fetch.warc.gz" "1029798 (type Order)" "issuedAt The exact time when the payout was issued."
found
```

- `Order` has no field `issuedAt`; the field is `ShopifyPaymentsPayout`'s (checked on `items.jsonl`).
- [`quote_check.py`](../../method/quote_check.py) searches the whole 7.3 MB introspection record. The locator's "(type Order)" is free text: [`schema_type.py:88`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/method/schema_type.py#L88) prints it, and [`quote_check.py:150`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/method/quote_check.py#L150) reads only its digits.
- The design relies on that check for "every key resolves, and every quote is found at its commit" (design:78).
- Each call took about 6.6 seconds (`time`), so a check over thousands of fields needs `--batch`.

**Fix.**
- [`check_domain.py`](../../method/check_domain.py) resolves each key by its structure:
  - Shopify: folder, type, and field or value, against `items.jsonl` at the cited commit;
  - Salla's and Zid's OpenAPI: path, method, component and property;
  - answers: file and JSON pointer.

  [`quote_check.py`](../../method/quote_check.py) then checks only the descriptions, in `--batch`.
- Add the case above as a test that must fail.

### DR-7. The design reads less than the plan and the decision require: qualities beyond bounds, the omission control the plan moved here, checkout, and the store's owner.

**Found** (facts, unless marked):
- **Qualities beyond bounds.**
  - The plan: "The qualities of the hub records and mechanisms are read with the domain's records, before GM" ([`PLAN.md:224`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L224)), in four forms: commitment, bound, attestation, and how data is kept. Again at [`PLAN.md:716`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L716): "the hub records' qualities are read before GM".
  - The design reads only bounds, as rules (design:48, 74). There is no form of row or step for:
    - a commitment, such as a webhook's delivery terms;
    - an attestation, such as the PCI DSS attestation in observed-sh's [`structures/shopify/compliance-reports/`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/compliance-reports) ([`QL-qualities-design.md:94`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/studies/class-model/briefs/QL-qualities-design.md?plain=1#L94)), which bears on money;
    - how data is kept.
  - The design doesn't say whether the qualities pass's 44 asks run for the hub records, or where their rows land. The qualities pass writes `qualities/<platform>/<part>.tsv` ([`QL-qualities-design.md:21`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/studies/class-model/briefs/QL-qualities-design.md?plain=1#L21)), so a bound would have two homes.
- **The omission control.** [`PLAN.md:717`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L717) reassigns the omission review's control: "the domain's records read their own areas from the schemas". The design has no step that reports either of these:
  - an extracted item that no capability covers (a candidate omission);
  - a cell holding nothing where the schema holds something.
- **Checkout.** The decision names "the order, from checkout through fulfilment to return and refund" ([`founder-decisions.tsv:35`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/founder-decisions.tsv?plain=1#L35)). The order's row (design:26) names no checkout item for any platform. Held:
  - Shopify's `checkouts/create` and `checkouts/update` deliveries (25 and 182) and its carts;
  - Salla's Checkout APIs (9 operations in `docs-operations`);
  - WooCommerce's `woocommerce_sessions` table (`class-wc-install.php:1853`).
- **The store's owner.** For "the store, its owner and its staff", design:30 names Shop, StaffMember and access scopes, not the owner. Held:
  - Shopify's `BusinessEntity` and `account-organization`;
  - Salla's `kyc-schema`, "a workflow 'merchants_saudi_kyc' with its states" (`REGISTER.tsv:121`);
  - Zid's `/managers/store/kyc-schema` answers.
- **The review's cells.** [`PLAN.md:246`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L246) has the review before GM cover "the domain's records and the cells of the areas they read". The design doesn't say which areas' cells; it can't, while `cap_ids` has no rule (DR-9).

**Fix.**
- **Qualities:** add them to each record's reading. Scope the qualities pass's asks to the hub records' capabilities, land the rows in its files with a DR record id, so a quality has one home, and keep in [`rules.tsv`](domain/rules.tsv) only the class's own bounds.
- **Omissions:** add a step 4b. It lists, as candidate omissions for the coordinator, extracted items with no capability, and cells of the hub areas holding nothing where an extract holds an item.
- **Checkout and owner:** add their items to section 2 and to step 0.

### DR-8. `depends.tsv` has no keys for two of its three kinds of decision and omits the architecture ruling that rests most directly on money. Its impact test can't fail, and nothing detects changed evidence.

**Found.**
- **The founder's rows have no key** (fact). [`founder-decisions.tsv`](../../founder-decisions.tsv)'s columns are date, gate, question, decision and basis: no id. Six rows are dated 2026-10-25 and six 2026-10-30 (`cut -f1`). A `depends.tsv` row needs a key that survives a row inserted above it.
- **The architecture plan's decisions have none either** (fact).
  - D1 to D6 exist only in [`fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-test.md); [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), section 3, numbers them in prose.
  - Section 7's rulings have only headings.
  - "Every amount points to a currency entry, decided now" ([`architecture/plan.md:240`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/architecture/plan.md?plain=1#L240)) rests directly on "every amount's currency", a hub item, yet `depends.tsv`'s first rows (design:97 to 99) don't include it.
  - What the records hold bears on it: Shopify's `MoneyV2` carries a bare `currencyCode`; Salla's Merchant API Order carries `currency`, `exchange_rate` and `scope_exchange_rate` (properties of `17383732`); Zid's deposits carry `currencyIso` (facts; their weight on the ruling is *a reading*).
- **The relation is untyped** (fact). It is free text, "how it rests on it" (design:51). The per-decision view wants "what it binds and what it leaves open" (design:103), and no column holds either.
- **The impact test can't fail** (*a reading*). The test (design:100) checks that [`domain_impact.py`](../../method/domain_impact.py) returns what `depends.tsv` says. That tests the script against its own input, never that `depends.tsv` is complete. No check finds a register row, a founder row or an architecture decision on a hub capability with no depends row. The report's own measure isn't adopted: "The share of register rows and architecture decisions linked to domain items. The target is every one" ([`reports/domain-foundation.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/domain-foundation.md), section 8).
- **Nothing turns changed evidence into a changed key** (*a reading*). Citations pin a commit, so a newer capture never shows as a change. observed-sh's `2026-10@2026-11-10` superseded the folder the work cites, with 191 types changed (DR-12), and nothing would have reported it.

**Fix.**
- **Keys:**
  - Give each founder row a stable key: an `id` column the coordinator adds, leaving the founder's words untouched; or the date with the question's text, checked unique.
  - Give the architecture plan's decisions, and its section 7 rulings, ids.
- **Relation:** add `rests_as`, one of binds, leaves open, assumes or reads.
- **A completeness check:** every register row whose `cap_ids` meet a record's, every founder row on a hub capability, and every architecture decision has a depends row or a stated "none".
- **A newer-capture check:**
  - For each cited folder, read observed-sh's [`index/structures.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structures.tsv) `default` column, which reads "no: <newer folder>", and the other repositories' equivalents.
  - List the rows that cite a superseded folder, and feed their keys to [`domain_impact.py`](../../method/domain_impact.py).
- **The impact test:** keep it, and add one in which a depends row is removed and the completeness check must fail.

---

## Should fix

### DR-9. Nothing says where a record ends inside a schema, how a record gets its capabilities, or which items an agent aligns.

**Found.**
- **No boundary** (facts; the consequence is *a reading*).
  - From `Order`, the admin schema reaches 55 types in one hop, 172 in two, 369 in three and 616 in four. From `OrderTransaction`: 17, 82, 191 and 382. 282 type names hold Payment, Payout, Transaction, Money, Currency, Balance, Refund, Dispute or Capture (command in appendix B).
  - The design says only "Shopify's GraphQL types and enums" (design:66), with no boundary. So "the share of rows a script wrote" (design:141) has no denominator, and a record's extent is whatever its agent picks.
- **No rule for `cap_ids`** (fact).
  - [`records.tsv`](domain/records.tsv)'s `cap_ids` (design:45) drive step 2's reading, `depends.tsv`'s mapping (design:99), the per-area view and the review's cells. No rule says how they are set.
  - The model's [`merged/interfaces.tsv`](merged/interfaces.tsv) (14,236 rows of identifiers per capability) doesn't settle it: 9 of its 6,306 Shopify rows name a schema type. It does carry 53 of Shopify's webhook topics and Salla's scope slugs (`transactions`, `settlements`).
- **No grain** (fact). Nothing says which items agents align. `Order` has 154 fields, `LineItem` 49 and `Customer` 49.

**Fix.**
- **A record's extent:** the root types its agent names in [`records.tsv`](domain/records.tsv) (a reading, reviewed), plus what the script reaches from them in one hop, with connections and payload wrappers unwrapped. Deeper types are taken only through a field of kind relation, money or state.
- **`cap_ids`:** set by the agent from the statements that name the record's own identifiers (exact: types, topics, scopes, paths), and reviewed.
- **The grain:** agents align the fields of kind relation, money or state, and any value field that a rule, state or actor row names. The rest stay in [`extract/`](domain/extract) with their keys, counted.

### DR-10. The event and extension contract, and settings, have no form of row.

**Found.**
- **The files are all about records** (fact: design:43 to 51).
- **The event and extension contract is not a record** (*a reading*). It is two catalogues:
  - events: the topic, the record it carries, the transition that fires it, and its delivery terms;
  - extension points: where a third party plugs in, what it can read or change, and under which authority.
- **What is held of it** (facts):
  - Shopify's 236 `WebhookSubscriptionTopic` values, its 13 function schemas, and the payments apps' `PaymentSession` states;
  - Salla's 37 event lists and its App Functions;
  - WooCommerce's map from topic to hook.

  None of it fits [`records.tsv`](domain/records.tsv), [`fields.tsv`](domain/fields.tsv) or [`states.tsv`](domain/states.tsv).
- **The open question on Salla's event payloads uses events only as evidence.** Its answer, "evidence for the record it carries" (design:158), uses events to read records but never states the contract.
- **Settings have no form.** Configuration's resolution rule fits [`rules.tsv`](domain/rules.tsv): "one-value settings take the most specific value" ([`fitness-test.md:497`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/architecture/fitness-test.md?plain=1#L497), from S-02's E1). The setting itself has no row: its value, scope and plan gate. Held examples: Salla's `settings-center`, each `s:field` with its save action, permissions and feature flag (`REGISTER.tsv:18`), and Zid's `store-plan-policies`.

**Fix.**
- Add [`events.tsv`](domain/events.tsv): id, event, record, transition id, each platform's topic, delivery terms, status, evidence.
- Add [`extensions.tsv`](domain/extensions.tsv): id, point, what it reads or changes, authority, platforms, status, evidence.
- Hold settings as a record whose fields are scope and plan gate, or in a [`settings.tsv`](domain/settings.tsv).

### DR-11. "varies" doesn't carry what the plan calls a variation point.

**Found.**
- **No `vp_id` and no binding time** (facts).
  - The plan names "variation points with their binding time (Pohl, Böckle & van der Linden 2005; Svahnberg, van Gurp & Bosch 2005)" ([`PLAN.md:252`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L252)).
  - The model's points land on capabilities (`studies/class-model/points/P-*.tsv`: subject, vp_id, question, cap_ids, …).
  - The design's varies keeps "each variant with its scope" (design:55), but has no `vp_id`, no binding time, and no link to a subject's point.
- **varies mixes two things** (*a reading*): platforms that differ, and a class that varies by market ([`rules.tsv`](domain/rules.tsv)'s scope, design:48). A field only the Saudi platforms hold can be written either way. The held Zid customers answer, with `tax_number` and `commercial_registration`, is one.

**Fix.**
- Keep varies for differences between platforms, and market scope apart from it.
- Add `vp_id` and `binding_time` to fields, states and rules. When a subject's point lands (ruling 4, design:152), its `vp_id` is written on the row.

### DR-12. "2026-10" names two different captures, and the one the design means is no longer observed-sh's default.

**Found** (facts).
- **Two folders.** observed-sh holds [`admin-graphql-schema/2026-10`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10) (run `20260930T002617Z`, sha256 `e9cb50…`) and `2026-10@2026-11-10` (run `20261110T163607Z`, sha256 `70a258…`).
- **The first is superseded.** [`index/structures.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structures.tsv) marks it "no: structures/shopify/admin-graphql-schema/2026-10@2026-11-10". The rule: "A later capture of the same thing supersedes the earlier" ([`docs/READING.md:183-192`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/docs/READING.md?plain=1#L183-L192)).
- **191 of their 3,716 types differ:** in fields (111), enum values (60), input fields (15) and descriptions (10). Some are rule evidence:
  - `LocationDeactivateUserErrorCode` gains `FAILED_TO_RELOCATE_INCOMING_TRANSFERS` and `HAS_ACTIVE_TRANSFERS_ERROR`;
  - `DisputeEvidenceUpdateUserErrorCode` gains `EVIDENCE_UNDER_REVIEW`.
- **Which commit new rows cite.** The work's pins up to [`3cae5171c`](https://github.com/Hamza-ye/observed-sh/commit/3cae5171c5e61668ed801f65a2a4746844e909a4) (31 October) predate the second capture. New rows cite the HEAD [`b22c71ed`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6), which [`schema_type.py`](../../method/schema_type.py) prints, and at that commit both folders exist.
- **The design's proposal names neither folder:** "`2026-10`, the version held at the work's pins" (design:156).

**Fix.**
- Name the folder, not the version: `2026-10` (the capture of 30 September), with its reason (the model's 79 citations of it), or the default.
- Read the difference to the default, by script, as part of "later versions read only where a record changed" (design:156).

### DR-13. Cost: no estimate, no budget and no trigger. Cheaper routes of equal result are overlooked.

**Found.**
- **No estimate, budget or trigger** (facts).
  - Section 9 states its factors and three routes (design:127 to 137), but gives no estimate, even as an assumption, and no budget line.
  - Section 8's rule on a cheaper route ([`PLAN.md:436-439`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L436-L439)) and its quarter-over rule both need an estimate to act on.
  - Stage 4A has two budgets, the extent's 250 million ([`PLAN.md:262`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L262)) and architecture's 30 million ([`PLAN.md:260`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L260)). The design doesn't say which one this counts against.
- **Step 2's reading is unmeasured** (facts). It is the one agent step the design treats as cheap without a measure (design:73).
  - PAY alone has 33 capabilities and 3,528 evidence rows. ORD, CHK, SHP and RET add 4,433 (command in appendix B).
  - Each row is a key to a statement, not a quote ([`merged/evidence.tsv`](merged/evidence.tsv)'s columns: cap_id, platform, supports, key, why, part).
- **Overlooked routes of equal result** (*readings*):
  1. **The held OpenAPI references** (Salla's 285 documents, Zid's 70 pages) parse mechanically. Reading them needs no agent and no capture.
  2. **WooCommerce's schemas** aren't literal where it matters (facts):
     - 24 of the 53 Version3 files define `get_item_schema`, and 6 of those start from `parent::get_item_schema()`;
     - the state and currency enums are function calls (`'enum' => $this->get_order_statuses()`, `array_keys( get_woocommerce_currencies() )`, in the Version2 orders controller).

     Two routes are cheaper than evaluating PHP:
     - follow the literal functions those calls name (`wc_get_order_statuses` is literal);
     - ask the local agent to save the resolved schemas from the test store it already runs. That WordPress answers an OPTIONS request on a route with its schema is an assumption, not tested here.

     Add the literal SQL.
  3. **Select step 2's statements by the record's own identifiers** (type names, topics, scopes, paths, matched exactly), rather than reading every row of the record's capabilities.
  4. **Extract every record's skeleton by script before money's agents run**: root types, relations, state enums, topics and scopes. It is cheap, it gives the relation targets (DR-3), and it makes the measure on money representative.

**Fix.**
- Give an estimate range per record, as an assumption, the budget it counts against, and the trigger.
- Add routes 1 to 4 to the routes weighed, each with its cost and its result.

### DR-14. No "done when": the report's own measures of success aren't adopted.

**Found** (facts).
- The design measures only cost, on money (design:139 to 145). Nothing says when a record is done, or how its result is judged.
- [`reports/domain-foundation.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/domain-foundation.md), section 8, lists the measures:
  - E3 and E4 per decision;
  - Q3's 179 questions and 81 payment rows, answered with their *how*;
  - the founder's ten-question test;
  - the share of decisions traced;
  - open items with a trigger;
  - the impact test.

  Only the impact test is taken.

**Fix.**
- A record is done when:
  - [`check_domain.py`](../../method/check_domain.py) passes;
  - E3 and E4 are recomputed for each decision whose list meets the record;
  - the Q3 rows on the record's capabilities are scored again.

  A mechanism is done by the same tests.
- The measure on money reports these beside its tokens, so that "the same result" (design:145) is measured, not asserted.

### DR-15. Four of section 8's six controls don't control their risk, and four risks are missing.

**Found** (*readings*, on the design's text).
- **F2, Shopify's shape** (design:118). The agent "writes the class's items, aligns each platform's items to them" (design:74), and nothing says where the class's items come from. Taken from the deepest extract (`Order`'s 154 fields, against Salla's 40 and Zid's answer), they will be Shopify's. The rule of two then only checks that a second platform maps onto them.
  - *Control:* name the class's items from the platforms' shared declared meanings, with Salla or Zid read beside Shopify, as the extent's anchor reads both ([`PLAN.md`](../../PLAN.md), Stage 4A). Report, per record, how many class items Shopify alone holds.
- **A script's error** (design:119). A fixture test doesn't catch a misread source, and DR-6 shows the key check doesn't either.
  - *Control:* the extract's counts equal the source's own (`meta.json`'s 3,716 types, `docs-operations`' 285, `definitions`' 409), and keys are resolved by structure.
- **Joins on similar names** (design:120): see DR-5.
- **Scope creep** (design:121): that control holds, but nothing controls scope shrinking (DR-7).
- **Open lost in prose** (design:122): the design defines no prose file (design:43 to 51), so the check has nothing to read.
- **Drift** (design:123): checks at the same commits never see a newer capture (DR-8, DR-12).
- **Missing risks:**
  - schemas with the same name from different surfaces of one platform (DR-2);
  - an instance read as a schema: absence from an answer isn't absence;
  - the founder's open view overloaded if shape differences count as varies (DR-4; risk 9, [`PLAN.md:421`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L421));
  - up to four agents at once ([`PLAN.md:82`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/PLAN.md?plain=1#L82)) writing one [`records.tsv`](domain/records.tsv) and one [`fields.tsv`](domain/fields.tsv). That needs a part file per record and a merge, as [`class_merge.py`](../../method/class_merge.py) does for the extent.

---

## Notes

### DR-16. Counts and claims in section 2 and section 7 that don't check.

- **"192 permissions in 16 groups"** (design:30). The file holds 201 in 16 ([`staff-permission-groups/demo@en/items.jsonl`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/staff-permission-groups/demo@en/items.jsonl); `REGISTER.tsv:39` also says 201). Fact.
- **"37 webhook event models"** (design:25) doesn't reproduce. 29 schemas are titled "Webhook Event(s) Model", and 38 are titled or tagged as webhooks. 37 is the number of lists in `docs-event-lists`, a different structure (`REGISTER.tsv:113`). Fact.
- **"Zid publishes one"** (design:108) and BigCommerce's "OpenAPI documents" (design:109) are claims about the platforms with no citation and no mark ([`CLAUDE.md`](../../CLAUDE.md), "Every claim is one of three"). The first is held in part (DR-1).
- **"dashboard-api-resources (calls only)"** (design:25) sits under the event contract. It is the dashboard's API calls, "backlogged" and held only as bytes (zid `REGISTER.tsv:4`), not a list of events. Zid's events are on its held webhooks page. Fact.

### DR-17. observed-sh has no [`structures/REGISTER.tsv`](https://github.com/Hamza-ye/observed-sh/blob/24fd48bfad858247562939af27174bed1388a7f9/structures/REGISTER.tsv).

- Its notes are "carried from the retired REGISTER, as it stood on 2026-11-06" (observed-sh [`README.md:44`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/5a8d9efb563c3e9c1bed4afd6eae902c1879e261/README.md?plain=1#L44)). Fact.
- Step 0 (design:64) should name observed-sh's [`index/structures.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structures.tsv) and [`index/structure-notes.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structure-notes.tsv) instead.

### DR-18. The id prefixes `S-`, `R-`, `A-` and `F-` read beside the subjects and the statement ids.

- Each of these prefixes is followed by the record's id (design:41). They will be read beside the subjects S-01 to S-11: S-02 alone is named 121 times in [`PLAN.md`](../../PLAN.md), [`STATE.md`](../../STATE.md), [`architecture/`](../../architecture) and the merged files. They will also be read beside the model's statement ids, such as `SH-S-2520` (fact, `git grep -o`).
- A `DR-` prefix on every kind (`DR-F-`, `DR-S-`, …) avoids both.

---

## Appendix A. The cells of section 2 checked

| Cell (design line) | Claim | Checked against | Result |
| --- | --- | --- | --- |
| Money, Shopify (24) | OrderTransaction, ShopifyPaymentsPayout, ShopifyPaymentsBalanceTransaction, MoneyV2, CurrencyCode; the payments apps' schema | [`admin-graphql-schema/2026-10/items.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl); [`payments-apps-graphql-schema/2026-10`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/payments-apps-graphql-schema/2026-10) | Holds (39, 11, 14, 2 fields; 163 values). The payments apps' schema has PaymentSession and CaptureSession with their states |
| Money, Salla (24) | Currencies, Payment Failed and Payment Info Entered events, Customer Wallet; "no payout or transaction schema" | `docs-dataschemas`, `docs-operations`, `rest-endpoints.tsv` | Wrong. The two events are empty App Functions storefront events. Transaction and Settlement are held in `docs-operations`, and the store-wallet answers are held (DR-1, DR-2) |
| Money, WooCommerce (24) | REST: payment-gateways, refunds, data-currencies | Version3 controllers | Holds; WooPayments' code and deposits are missed |
| Money, Zid (24) | none held | Zid's run answers; [`evidence/product-class`](../../evidence/product-class) | Wrong: the ZidPay transactions and deposits answers, and the payment-method and embedded-payment pages |
| Money, BigCommerce (24) | none held | bigcommerce `REGISTER.tsv:9` | Wrong: `payment-gateways` |
| Events, Shopify (25) | admin-webhook-topics, cli-webhook-topics, functions schema, AppInstallation, WebhookSubscription | structures and types | Holds; the sample payloads and 762 deliveries are missed |
| Events, Salla (25) | 37 webhook event models, … | `definitions` | The count doesn't reproduce (DR-16) |
| Events, Zid (25) | dashboard-api-resources (calls only) | zid `REGISTER.tsv:4`; item `070` | Not an event list; the webhooks page is held (DR-16) |
| Order, Shopify (26) | Order, LineItem, FulfillmentOrder, Fulfillment, Return, Refund, status enums | types | Holds (154, 49, 24, 21, 18, 16 fields; ReturnStatus 5, FulfillmentOrderStatus 7); checkout is missed |
| Order, Salla (26) | Order events (Completed, Updated, Refunded, Cancelled), Shipment, Invoice events | `definitions`; `REGISTER.tsv:20` | Misses the Merchant API's Order (40 properties), OrderStatus, `order-statuses` (13) and the status and history operations; the events named are App Functions events |
| Products, Salla (27) | ProductVariant, Product events | `definitions` `1307391` | The schema is the theme engine's; ProductDetails (56) is in `docs-operations` |
| Inventory, Salla (28) | Branch; no stock schema | `docs-operations` | Wrong: the quantities, audit, change-reason and branch-allocation operations, and `/admin/v2/inventory` answers |
| Customers, Shopify (29) | Customer, CustomerAccount schema | types; `customer-account-graphql-schema` | Holds |
| Store, Salla (30) | staff-permission-groups (192 in 16) | [`items.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/payments-apps-graphql-schema/2026-10/items.jsonl) | 201 in 16 |
| Store, Zid (30) | store-permissions | [`zid/structures/store-permissions/`](https://github.com/Hamza-ye/other-product-class/tree/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/zid/structures/store-permissions) | Holds; the kyc and moderators answers are missed |
| Market, BigCommerce (31) | none held | bigcommerce [`REGISTER.tsv:3`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/zid/structures/REGISTER.tsv?plain=1#L3); run answers | Wrong: `localization-countries` and the localization answers |
| Market, Salla (31) | none as schema | [`REGISTER.tsv:18`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/zid/structures/REGISTER.tsv?plain=1#L18) | `settings-center` (with Markets in `merchant@en`), `dashboard-countries` and `docs-operations /countries` are held |
| Config, Zid (32) | store-plan-policies, store-feature-flags, plans-offered | zid `structures/`; [`REGISTER.tsv:10-11`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/zid/structures/REGISTER.tsv?plain=1#L10-L11) | Holds; two of the three are held only as answers, the criterion DR-1 applies to the rest |

## Appendix B. Commands run

```
python3 -I method/schema_type.py /home/user/observed-sh/structures/shopify/admin-graphql-schema/2026-10 ShopifyPaymentsPayout    # works, about 1 s
python3 -I method/schema_type.py …/2026-10 BusinessEntity CurrencyCode MoneyV2
python3 -I method/quote_check.py "observed-sh@b22c71ed…:raw/runs/20260930T002617Z-graphql-introspection/fetch.warc.gz" "1029798 (type Order)" "issuedAt The exact time when the payout was issued."   # found (DR-6)
# the two 2026-10 folders: items.jsonl compared by type name, after dropping `at`: 191 types differ (DR-12)
# reach from a root type, following field, input-field and possible types: Order 55/172/369/616 (DR-9)
# evidence rows by area: cut on merged/evidence.tsv's cap_id: PAY 3,528; ORD 1,158; CHK 815; SHP 2,082; RET 378 (DR-13)
# interfaces.tsv joined to the admin schema's type names: 9 of 6,306 Shopify rows (DR-9)
# Zid's run answers: every answers.jsonl under other-product-class/zid/raw/runs, host hermod.zid.sa, paths grouped (DR-1)
# Salla's docs-operations: items.jsonl read for paths, components and scopes (DR-1, DR-2)
```

## What this inspection could not check

- [`domain_extract.py`](../../method/domain_extract.py), [`check_domain.py`](../../method/check_domain.py) and [`domain_impact.py`](../../method/domain_impact.py) don't exist yet, so nothing of them ran.
- That WordPress answers an OPTIONS request with a route's schema on the held test store (DR-13) is an assumption.
- WooPayments' code is held inside a WARC as a zip. It wasn't unpacked or read.
- Agent token costs weren't measured. Every cost claim here is a reading.
- That BigCommerce publishes OpenAPI documents wasn't checked.
- Whether [`method/km_page.py`](../../method/km_page.py) can take the three views at a stated cost wasn't checked.
