# DR-ORD-5, the fulfilment or shipment (a grouping): part ORD-B, first run

## Identifiers used

From `select/ord.tsv`, part ORD-B, for this record:
- Shopify `Fulfillment` (1 hop), `FulfillmentEvent`, `ShippingLabel`; the deliveries `fulfillments/create`, `fulfillments/update`, `fulfillment_events/create`, `orders/fulfilled`, `orders/partially_fulfilled` (`fulfillment_events/delete` has no delivery held).
- Salla `POST /shipments`, `GET /shipments`, `GET /shipments/{shipment_id}`, `PUT /shipments/{shipment_id}`, `POST /shipments/{shipment_id}/cancel`, `GET /shipments/{shipment_id}/tracking` (two documents each); the answers `GET api.salla.dev/admin/v2/shipments`, `.../orders/{id}/shipments`, `.../shipping/shipments-history`; the topics `order.shipment.*` and `shipment.*`.
- Zid the answer `GET hermod.zid.sa/v1/managers/store/zidship/shipments` (its result list was empty: no shipment fields are seen).
- BigCommerce `rest/admin/management/pickup.md`.
- Statements of `select/ord-ORD-B-statements.tsv` on CM-SHP-009, CM-SHP-002, CM-SHP-006, CM-SHP-007, CM-SHP-008, CM-SHP-017, CM-SHP-024.

## cap_ids (a reading)

CM-SHP-009 (the shipment), CM-SHP-002 (the label: DRF-ORD-525, DRS-ORD-525, DRT-ORD-505), CM-SHP-006, CM-SHP-007, CM-SHP-008 (pickup and local delivery as kinds: DRF-ORD-520, DRS-ORD-526, the record's BigCommerce cell), CM-SHP-017 (tracking: DRF-ORD-523, DRF-ORD-524, DRE-ORD-528, DRR-ORD-508, DRT-ORD-507), CM-SHP-024 (a shipment received by another person: DRT-ORD-504).

## Counts

- Rows: 1 record, 17 fields, 11 states, 11 events, 1 extension point, 5 settings, 5 rules, 2 actors.
- Class items Shopify alone holds: 13 (DRF-ORD-517, DRF-ORD-522, DRS-ORD-516, DRS-ORD-518, DRS-ORD-524, DRS-ORD-525, DRS-ORD-526, DRE-ORD-528 to DRE-ORD-531, DRR-ORD-508, DRA-ORD-506). Salla alone holds 15 (DRF-ORD-520, DRF-ORD-527 to DRF-ORD-532, DRS-ORD-520, DRS-ORD-523, DRE-ORD-521, DRE-ORD-524, DRE-ORD-525, DRE-ORD-527, DRX-ORD-503, and the settings and rules named below).
- Extract rows cited here: 74. Left at their keys: Salla's address sub-fields (`ship_to.*`, `ship_from.*`), package sub-fields, weights, timestamps, pagination and error components; the instance fields of `GET api.salla.dev/admin/v2/shipments` beyond those cited (amounts, exchange rate, `is_bullet_delivery`, `is_mahly_express`, `shipping_profile`); `shipments-history` (amount per label, `shipment_type`, `action_type`); Shopify's `FulfillmentEvent` place fields, `FulfillmentLineItem` amounts and `FulfillmentOriginAddress`; every delivery payload field below its root.

## Readings, for the review

- **Root types:** Shopify `Fulfillment`; Salla `ShipmentsResponse` (the `GET /shipments` component, described as a model of "shipments made by a courier service"); Zid the ZidShip shipments answer; WooCommerce the v4 REST controller `fulfillments` (feature off by default, DRT-ORD-508); BigCommerce the orders API's shipments and its pickups. Basis `declared meaning: shopify, salla; role: zid, woocommerce, bigcommerce`, `same`.
- **DRF-ORD-516, DRF-ORD-519, DRF-ORD-521, DRF-ORD-523 to DRF-ORD-526:** `declared meaning: shopify, salla`, `same`. In DRF-ORD-521, Shopify's carrier is the tracking company's name and Salla's a courier id that points to a shipping company (DR-ORD-10): the purpose is read as the same, the shape differs.
- **DRF-ORD-518**, `declared meaning: shopify; role: salla`: Salla's packages carry no description of their own beyond "Package Item ID".
- **DRF-ORD-520 is disputed within Salla:** `GET /shipments` states the shipment's `type` as `return` or `shipment`; `GET /shipments/{shipment_id}` (the other document) states `type` as `pickup` or `delivery`. Both are cited.
- **DRF-ORD-519:** Salla's two documents also state different status sets: 8 values in `GET /shipments` (cited) and 19 in the `Shipment` component of `GET /shipments/{shipment_id}` (`pending`, `under_review`, `in_progress`, `completed`, `canceled`, `payment_failed`, `payment_pending`, `restored`, `delivering`, `delivered`, `restoring`, `shipped`, `cancelled`, `returned`, `returning`, `created`, `creating`, `deleted`, `other`). The component has no description, so it is not cited in DRF-ORD-519's `declared meaning` group; its key is `observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:structures/salla/docs-operations/md-openapi/items.jsonl`, the `Shipment` component of `GET /shipments/{shipment_id}`.
- **States:** Salla's values carry no description of their own, so they join Shopify's by role (DRS-ORD-517, DRS-ORD-521, DRS-ORD-522). DRS-ORD-519 is `differ`: Shopify's deprecated PENDING waits for a third-party fulfilment service; Salla's `pending` has no description.
- **DRE-ORD-522 and DRE-ORD-523 are disputed within Salla:** for `order.shipment.created` the Partners portal says "an order shipment has been created" and the docs' event list says "an order shipment return has been created"; the same holds for `order.shipment.cancelled`. Both descriptions are cited. WooCommerce's cells are emails to the customer (Fulfillment created, Fulfillment deleted, Fulfillment updated), a role only.
- **DRE-ORD-526**, `declared meaning: salla; role: shopify, woocommerce`, `same`.
- **DRT-ORD-504**, `declared meaning: salla; role: zid`, `same`: Salla shows a delegate's details on the invoice when one is assigned to receive the order; Zid's plan policy names a shipment received by a different consignee.
- **DRF-ORD-528:** Salla's shipment `cash_on_delivery.amount`, "Shipment Cash On Delivery Amount", is read as the amount the carrier collects. Money's DRF-ORD-7 reads Salla's order field `OrderDetails.amounts.cash_on_delivery` as a fee; the two are different keys on different records, and no row joins them.
- **Scope:** DRR-ORD-507 is `market:SA`; Salla's fields state the national address is required only for Saudi addresses.

## The coordinator's questions

**Question 2, states, moves and events.**
- Shopify: the fulfilment's status (DRS-ORD-516 to DRS-ORD-519) and a display status (DRS-ORD-521, DRS-ORD-522, DRS-ORD-524 to DRS-ORD-526), both the platform's enums.
- Salla: the shipment's status, an enum of the platform (DRS-ORD-517, DRS-ORD-519 to DRS-ORD-523), with two documents stating different sets (above).
- Zid, WooCommerce, BigCommerce: the shipment's states are not stated in their selected sources.
- Moves: none is stated as `from → to`. Who moves it: Salla's carrier updates the shipment, its first update firing `shipment.created` (DRA-ORD-505, DRE-ORD-525); Salla lets carriers change the order's status from the shipment's (DRT-ORD-506); Shopify's automation app creates a fulfilment or buys its label (DRA-ORD-506). Otherwise not stated.
- Who defines the statuses: the platform, in Shopify and Salla; a store adding or renaming shipment statuses is not stated.
- What is tied to a status: events (DRE-ORD-521 to DRE-ORD-531), messages (Salla's tracking link in order notifications, DRT-ORD-507; WooCommerce's emails in DRE-ORD-522, DRE-ORD-523, DRE-ORD-526; Zid's message to carriers when the order is ready, DRR-ORD-509). Permissions on shipments are STO's: Zid's `manage.zidship.orders`, `zidship.view.shipment`; BigCommerce's `store_order_fulfillment_manage`; Salla's `shipment_history_management`; Shopify's `FULFILL_AND_SHIP_ORDERS`.

**Question 4, relations.**
- Order to shipment: Shopify's fulfilment points to its order and fulfilment orders (DRF-ORD-516, DRF-ORD-517); Salla's shipment to its order (DRF-ORD-516). Salla generates a pending shipment when the order is created (DRR-ORD-505). Zid's order holds a shipping method with tracking and a courier (`OrderShippingMethodPresenter.tracking`, `.courier` in `extract/skeleton/zid.tsv`): the order's fields, ORD-A's, not written here.
- Checkout to shipment: Salla's shipment names the shipping route it came through (DRF-ORD-531, seen in one store); Shopify's fulfilment order keeps the delivery method from checkout (DRF-ORD-510, DR-ORD-4).
- Shipment to return: Salla's return is a shipment naming the shipment it returns (DRR-ORD-506, DRF-ORD-534); see DR-ORD-6.
- A draft order: not stated here.

**Question 5.** Assignment to a carrier: Salla's `shipment.creating` fires when a shipment is assigned to a shipping company (DRE-ORD-524); the carrier itself is DRF-ORD-521. How the carrier is chosen: DR-ORD-10.

**Question 6, rules and bounds.** DRR-ORD-505 to DRR-ORD-509. Numbering: Shopify's `Fulfillment.name`, a human-readable reference, is left at its key; how it is formed is not stated. How long shipments are kept: not stated.

**Question 7, cash on delivery on the shipment.**
- Salla: the amount the carrier collects (DRF-ORD-528), whether the shipment is cash on delivery or prepaid (DRF-ORD-529), and whose carrier account bills it, the platform's labels or the merchant's own (DRF-ORD-530). What happens to the collected money is money's: DRR-PAY-9 (under the platform's service, transferred to the merchant), DRR-PAY-10 (under the merchant's own carrier contract, settled outside the platform), DRR-PAY-11, DRR-PAY-25 and DRF-PAY-60.
- Shopify, Zid, WooCommerce, BigCommerce: their shipment records hold nothing of it in the selected sources.
- The collection's confirmation, and any state or event marking collection or remittance: not stated on any platform's shipment.

## Left at their statements, and why

- `BC-I-0202` (`store/shipment/updated`) and `BC-I-0203` (`store/shipment/deleted`): their `cite_key` points at line 9 of the BigCommerce webhooks page, which does not hold the topic (the check: "the cited value does not hold the item verbatim"). Not cited; BigCommerce's cells in DRE-ORD-523 and DRE-ORD-526 stay not held for that reason.
- Zid's plan features on labels (`ZD-I-0188`, `ZD-I-0204`, `ZD-I-0205`, `ZD-I-0209`, `ZD-I-0220`) and Salla's label pricing and wallet statements: plan features are CFG's, the label's cost is money's (DRR-PAY-43, DRT-PAY-6).
- Salla's feature flags for shipping companies (81 statements of `dashboard-features`, one store): CFG's.

## Records proposed

- **The shipping label** (Shopify `ShippingLabel`, with its own id; Salla's label within the shipment): held here as DRF-ORD-525.
- **The tracking event** (Shopify `FulfillmentEvent`, with its own id): held here as DRF-ORD-524.
