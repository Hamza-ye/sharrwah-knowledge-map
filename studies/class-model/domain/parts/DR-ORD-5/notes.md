# DR-ORD-5, the fulfilment or shipment (a grouping): part ORD-B, first run

## Identifiers used

From [`select/ord.tsv`](../../select/ord.tsv), part ORD-B, for this record:
- Shopify `Fulfillment` (1 hop), `FulfillmentEvent`, `ShippingLabel`; the deliveries `fulfillments/create`, `fulfillments/update`, `fulfillment_events/create`, `orders/fulfilled`, `orders/partially_fulfilled` (`fulfillment_events/delete` has no delivery held).
- Salla `POST /shipments`, `GET /shipments`, `GET /shipments/{shipment_id}`, `PUT /shipments/{shipment_id}`, `POST /shipments/{shipment_id}/cancel`, `GET /shipments/{shipment_id}/tracking` (two documents each); the answers `GET api.salla.dev/admin/v2/shipments`, `.../orders/{id}/shipments`, `.../shipping/shipments-history`; the topics `order.shipment.*` and `shipment.*`.
- Zid the answer `GET hermod.zid.sa/v1/managers/store/zidship/shipments` (its result list was empty: no shipment fields are seen).
- BigCommerce `rest/admin/management/pickup.md`.
- Statements of [`select/ord-ORD-B-statements.tsv`](../../select/ord-ORD-B-statements.tsv) on CM-SHP-009, CM-SHP-002, CM-SHP-006, CM-SHP-007, CM-SHP-008, CM-SHP-017, CM-SHP-024.

## cap_ids (a reading)

CM-SHP-009 (the shipment), CM-SHP-002 (the label: DRF-ORD-525, DRS-ORD-525, DRT-ORD-505), CM-SHP-006, CM-SHP-007, CM-SHP-008 (pickup and local delivery as kinds: DRF-ORD-520, DRS-ORD-526, the record's BigCommerce cell), CM-SHP-017 (tracking: DRF-ORD-523, DRF-ORD-524, DRE-ORD-528, DRR-ORD-508, DRT-ORD-507), CM-SHP-024 (a shipment received by another person: DRT-ORD-504).

## Counts

- Rows: 1 record, 17 fields, 11 states, 11 events, 1 extension point, 9 settings, 6 rules, 2 actors (after the corrections: DRT-ORD-526, DRT-ORD-527, DRT-ORD-530, DRT-ORD-531 and DRR-ORD-528 added).
- Class items Shopify alone holds: 13 (DRF-ORD-517, DRF-ORD-522, DRS-ORD-516, DRS-ORD-518, DRS-ORD-524, DRS-ORD-525, DRS-ORD-526, DRE-ORD-528 to DRE-ORD-531, DRR-ORD-508, DRA-ORD-506). Salla alone held 15 before Shopify's re-read of 27 December, which added Shopify to DRE-ORD-527 (fulfillments/update, elsewhere in its model) and DRT-ORD-505 (Shopify Flow's label action, an extension it names) (DRF-ORD-520, DRF-ORD-527 to DRF-ORD-532, DRS-ORD-520, DRS-ORD-523, DRE-ORD-521, DRE-ORD-524, DRE-ORD-525, DRE-ORD-527, DRX-ORD-503, and the settings and rules named below).
- Extract rows cited here: 74. Left at their keys: Salla's address sub-fields (`ship_to.*`, `ship_from.*`), package sub-fields, weights, timestamps, pagination and error components; the instance fields of `GET api.salla.dev/admin/v2/shipments` beyond those cited (amounts, exchange rate, `is_bullet_delivery`, `is_mahly_express`, `shipping_profile`); `shipments-history` (amount per label, `shipment_type`, `action_type`); Shopify's `FulfillmentEvent` place fields, `FulfillmentLineItem` amounts and `FulfillmentOriginAddress`; every delivery payload field below its root.

## Readings, for the review

- **Root types:** Shopify `Fulfillment`; Salla `ShipmentsResponse` (the `GET /shipments` component, described as a model of "shipments made by a courier service"); Zid the ZidShip shipments answer; WooCommerce the v4 REST controller `fulfillments` (feature off by default, DRT-ORD-508); BigCommerce the orders API's shipments and its pickups. Basis `declared meaning: shopify, salla; role: zid, woocommerce, bigcommerce`; after review `differ`: Salla's shipment record holds return shipments as well as outbound ones (its type, return or shipment), while Shopify's Fulfillment is outbound only (its returns are ReverseDelivery). BigCommerce's pickup statement describes a pickup, another kind; it stays in role.
- **DRF-ORD-516, DRF-ORD-521, DRF-ORD-523 to DRF-ORD-526:** `declared meaning: shopify, salla`, `same`. In DRF-ORD-521, Shopify's carrier is the tracking company's name and Salla's a courier id that points to a shipping company (DR-ORD-10): the purpose is read as the same, the shape differs.
- **DRF-ORD-518**, `declared meaning: shopify; role: salla`: Salla's packages carry no description of their own beyond "Package Item ID".
- **DRF-ORD-520 is disputed within Salla:** `GET /shipments` states the shipment's `type` as `return` or `shipment`; `GET /shipments/{shipment_id}` (the other document) states `type` as `pickup` or `delivery`. Both are cited.
- **DRF-ORD-519 is disputed within Salla** (after review): Salla's two documents state different status sets, 8 values in `GET /shipments` and 19 in the `Shipment` component of `GET /shipments/{shipment_id}` (`pending`, `under_review`, `in_progress`, `completed`, `canceled`, `payment_failed`, `payment_pending`, `restored`, `delivering`, `delivered`, `restoring`, `shipped`, `cancelled`, `returned`, `returning`, `created`, `creating`, `deleted`, `other`). Both are cited, `meanings` `conflict`. Neither carries a description beyond its name, so Salla is in role. The states DRS-ORD-517, DRS-ORD-519 to DRS-ORD-523 cite each value in both lists; each value they hold is in both, so neither document contradicts the other on that value, and their meanings are unchanged. The ten values only the 19-value list holds are left at its key.
- **States:** Salla's values carry no description of their own, so they join Shopify's by role (DRS-ORD-517, DRS-ORD-521, DRS-ORD-522). DRS-ORD-521 holds Salla's `delivering` only: Salla's `in_progress` carries no description here, and its order status of that slug is "being processed" (DRS-ORD-12). DRS-ORD-519 is `differ`: Shopify's deprecated PENDING waits for a third-party fulfilment service; Salla's `pending` has no description.
- **DRE-ORD-522 and DRE-ORD-523 are disputed within Salla:** for `order.shipment.created` the Partners portal says "an order shipment has been created" and the docs' event list says "an order shipment return has been created"; the same holds for `order.shipment.cancelled`. Both descriptions are cited.
- **DRE-ORD-526**, `declared meaning: salla; role: shopify`, `same`.
- **WooCommerce's fulfilment emails** (after review, out of the event rows): `WC_Email_Customer_Fulfillment_Created`, `_Updated` and `_Deleted` (`WC-C-092/where/WC-S-0310`, `WC-S-0311`, `WC-S-0312`) are messages to the buyer tied to the fulfilment, not event topics.
- **DRT-ORD-504**, after review Salla's alone: Salla shows a delegate's details on the invoice when one is assigned to receive the order. Zid's plan policy key `orders_and_products_specifications.shipment_receipt_by_different_consignee` was joined to it by its name; it is left at its key.
- **DRF-ORD-528:** Salla's shipment `cash_on_delivery.amount` is described as "Shipment Cash On Delivery Amount". Who collects it is not stated (after review: the first run read it as the amount the carrier collects). Money's DRF-ORD-7 reads Salla's order field `OrderDetails.amounts.cash_on_delivery` as a fee; the two are different keys on different records, and no row joins them.
- **Scope:** DRR-ORD-507 is `market:SA`; Salla's fields state the national address is required only for Saudi addresses.

## The coordinator's questions

**Question 2, states, moves and events.**
- Shopify: the fulfilment's status (DRS-ORD-516 to DRS-ORD-519) and a display status (DRS-ORD-521, DRS-ORD-522, DRS-ORD-524 to DRS-ORD-526), both the platform's enums.
- Salla: the shipment's status, an enum of the platform (DRS-ORD-517, DRS-ORD-519 to DRS-ORD-523), with two documents stating different sets (DRF-ORD-519, disputed).
- WooCommerce: its release's `FulfillmentUtils` holds the order's fulfilment statuses (Fulfilled, Partially fulfilled, Unfulfilled, No fulfillments) and the fulfilment's (Fulfilled, Unfulfilled), each list passed through a filter an extension can use (`woocommerce_fulfillment_order_fulfillment_statuses`, `woocommerce_fulfillment_fulfillment_statuses`; [`src/Admin/Features/Fulfillments/FulfillmentUtils.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/src/Admin/Features/Fulfillments/FulfillmentUtils.php#L365-L404), lines 365 to 404 and 465 to 514). The extract does not take them, so no row cites them: a gap of the extract.
- Zid, BigCommerce: the shipment's states are not stated in their selected sources.
- Moves: none is stated as `from → to`. Who moves it: Salla's carrier updates the shipment, its first update firing `shipment.created` (DRA-ORD-505, DRE-ORD-525); Salla lets carriers change the order's status from the shipment's (DRT-ORD-506); Shopify's automation app creates a fulfilment or buys its label (DRA-ORD-506). Otherwise not stated.
- Who defines the statuses: the platform, in Shopify and Salla; a store adding or renaming shipment statuses is not stated.
- What is tied to a status: events (DRE-ORD-521 to DRE-ORD-531), messages (Salla's tracking link in order notifications, DRT-ORD-507, and whether that link is the platform's or the carrier's, DRT-ORD-526; WooCommerce's emails to the buyer when a fulfilment is created, updated or deleted, named above; Zid's message to carriers when the order is ready, DRR-ORD-509). Permissions on shipments are STO's: Zid's `manage.zidship.orders`, `zidship.view.shipment`; BigCommerce's `store_order_fulfillment_manage`; Salla's `shipment_history_management`; Shopify's `FULFILL_AND_SHIP_ORDERS`.

**Question 4, relations.**
- Order to shipment: Shopify's fulfilment points to its order and fulfilment orders (DRF-ORD-516, DRF-ORD-517); Salla's shipment to its order (DRF-ORD-516). Salla generates a pending shipment when the order is created (DRR-ORD-505). Zid's order holds a shipping method with tracking and a courier (`OrderShippingMethodPresenter.tracking`, `.courier` in [`extract/skeleton/zid.tsv`](../../extract/skeleton/zid.tsv)): the order's fields, ORD-A's, not written here.
- Checkout to shipment: Salla's shipment names the shipping route it came through (DRF-ORD-531, seen in one store); Shopify's fulfilment order keeps the delivery method from checkout (DRF-ORD-510, DR-ORD-4).
- Shipment to return: Salla's return is a shipment naming the shipment it returns (DRR-ORD-506, DRF-ORD-534); see DR-ORD-6.
- A draft order: not stated here.

**Question 5.** Assignment to a carrier: Salla's `shipment.creating` fires when a shipment is assigned to a shipping company (DRE-ORD-524); the carrier itself is DRF-ORD-521. How the carrier is chosen: DR-ORD-10.

**Question 6, rules and bounds.** DRR-ORD-505 to DRR-ORD-509; Zid's carrier measures the shipment's weight and the platform updates its cost from it (DRR-ORD-528); Salla warns when a label is made for an order over a weight limit, and can ship overweight orders automatically (DRT-ORD-527, DRT-ORD-531). Numbering: Shopify's `Fulfillment.name`, a human-readable reference, is left at its key; how it is formed is not stated. How long shipments are kept: not stated.

**Question 7, cash on delivery on the shipment.**
- Salla: the shipment's cash-on-delivery amount (DRF-ORD-528; who collects it: not stated), whether the shipment is cash on delivery or prepaid (DRF-ORD-529), and whose carrier account bills it, the platform's labels or the merchant's own (DRF-ORD-530). What happens to the collected money is money's: DRR-PAY-9 (under the platform's service, transferred to the merchant), DRR-PAY-10 (under the merchant's own carrier contract, settled outside the platform), DRR-PAY-11, DRR-PAY-25 and DRF-PAY-60.
- Shopify, Zid, WooCommerce, BigCommerce: their shipment records hold nothing of it in the selected sources.
- The collection's confirmation, and any state or event marking collection or remittance: not stated on any platform's shipment.

## Left at their statements, and why

- `BC-I-0202` (`store/shipment/updated`) and `BC-I-0203` (`store/shipment/deleted`): their `cite_key` points at line 9 of the BigCommerce webhooks page, which does not hold the topic (the check: "the cited value does not hold the item verbatim"). Not cited; BigCommerce's cells in DRE-ORD-523 and DRE-ORD-526 stay not held for that reason.
- Zid's plan features on labels (`ZD-I-0188`, `ZD-I-0204`, `ZD-I-0205`, `ZD-I-0209`, `ZD-I-0220`) and Salla's label pricing and wallet statements: plan features are CFG's, the label's cost is money's (DRR-PAY-43, DRT-PAY-6).
- Salla's feature flags for shipping companies (81 statements of `dashboard-features`, one store): CFG's.

## Records proposed

- **The shipping label** (Shopify `ShippingLabel`, with its own id; Salla's label within the shipment): held here as DRF-ORD-525.
- **The tracking event** (Shopify `FulfillmentEvent`, with its own id): held here as DRF-ORD-524.

## Corrections after review ([`review/ord.tsv`](../../review/ord.tsv), [`review/ord-corrections.tsv`](../../review/ord-corrections.tsv))

- DR-ORD-5: `differ` (now varies, not established). DRF-ORD-519: Salla's 19-value list cited, `conflict` (now disputed); Salla moved to role. DRS-ORD-517 and DRS-ORD-519 to DRS-ORD-523 cite both lists; DRS-ORD-521 keeps `delivering` only.
- DRE-ORD-522, DRE-ORD-523, DRE-ORD-526: WooCommerce's emails taken out (named above).
- DRT-ORD-504: Zid's plan-policy key taken out.
- DRF-ORD-528: named "the shipment's cash-on-delivery amount"; who collects is not stated, here or in question 7.
- WooCommerce's fulfilment statuses: named above as a gap of the extract.
- The re-read of ORD-B's long statements added DRT-ORD-526 (`SA-E-c222f89b`), DRT-ORD-527 (`SA-E-ff919f15`), DRT-ORD-530 (`SA-E-75d03528`), DRT-ORD-531 (`SA-E-722226eb`) and DRR-ORD-528 (`ZD-C-060/boundary/ZD-S-0843`).

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- WooCommerce's fulfilments are in `src/` (OrderFulfillmentsRestController and the v4 fulfilments schema), outside the REST controllers list. Filled from them, `role`: DRF-ORD-516 (entity_type and entity_id, under the order's route), DRF-ORD-521 (shipping_provider) and DRF-ORD-523 (tracking_number, tracking_url), both from the controller's tracking-number lookup, read as the fulfilment's carrier and tracking (a reading). DRF-ORD-524 to DRF-ORD-526 stay `not held`: no `src/` controller holds them.
- Label rule: Salla moves to `role` in DRF-ORD-524 and DRF-ORD-525, established to inferred.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-NTF-001`: held by DRT-ORD-507 (Q3 rows NTF-01).
