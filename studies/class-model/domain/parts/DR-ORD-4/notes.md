# DR-ORD-4, the fulfilment order (the work assigned to a place): part ORD-B, first run

## Identifiers used

From [`select/ord.tsv`](../../select/ord.tsv), part ORD-B, for this record:
- Shopify `structures/shopify/admin-graphql-schema/2026-10:FulfillmentOrder` (1 hop), `FulfillmentOrderLineItem`, `FulfillmentHold`; the Functions schemas `fulfillment_constraints/2026-10` (`Input`, `CartFulfillmentConstraintsGenerateRunResult`, `Operation`, `DeliverableCartLine`) and `order_routing_location_rule/2026-10` (`Input`, `CartFulfillmentGroupsLocationRankingsGenerateRunResult`, `Operation`); the deliveries `fulfillment_holds/*` and `fulfillment_orders/*` of [`webhook-deliveries/demo-fake-dev-store@2026-11-02-order-journeys`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/webhook-deliveries/demo-fake-dev-store@2026-11-02-order-journeys).
- Salla `POST /orders/{order_id}/inventory/relocate` and the answer `GET api.salla.dev/admin/v2/settings/fields/multi_warehouses.shipment_strategy`.
- Statements of [`select/ord-ORD-B-statements.tsv`](../../select/ord-ORD-B-statements.tsv) on CM-SHP-009, CM-SHP-005, CM-SHP-010, CM-SHP-014 and CM-INV-009.

## cap_ids (a reading)

CM-SHP-009 (the work of fulfilment), CM-SHP-005 (order routing: DRX-ORD-502, DRT-ORD-501), CM-SHP-010 (fulfilment batching: no row; see below), CM-SHP-014 (fulfilment constraints: DRX-ORD-501), CM-INV-009 (withdrawal priority and the place stock is taken from: DRT-ORD-501 to DRT-ORD-503, DRT-ORD-521, DRT-ORD-522, DRR-ORD-524, DRR-ORD-526).

## Counts

- Rows: 1 record, 15 fields, 15 states, 20 events, 2 extension points, 5 settings, 6 rules, 4 actors (after the corrections: DRT-ORD-521, DRT-ORD-522, DRR-ORD-524 and DRR-ORD-526 added).
- Class items Shopify alone holds: 58 of the 67 rows (every row but DRF-ORD-502, DRT-ORD-501, DRT-ORD-502, DRT-ORD-503, DRT-ORD-521, DRT-ORD-522, DRR-ORD-504, DRR-ORD-524 and DRR-ORD-526). No other platform's selected schema holds a record of work assigned to a place; Salla and Zid hold the places associated with the order and how the place stock is taken from is chosen (DRF-ORD-502, DRT-ORD-501, DRT-ORD-521, DRT-ORD-522).
- Extract rows cited here: 73 (20 of them the deliveries' root rows). Across the part's five records 284 of the part's 5,104 extract rows are cited; 4,820 stay in [`extract/`](../../extract) at their keys (the grain). Among them: the 155 `Order` rows one hop from FulfillmentOrder (DR-ORD-1's, ORD-A's), the `FulfillmentOrderLineItem` value fields (sku, vendor, weight, warnings), `FulfillmentOrderAssignedLocation` and `FulfillmentOrderDestination` address lines, the Functions' `Cart`, `Localization` and `Shop` types, and every payload field of the deliveries below the root.

## Readings, for the review

- **Root type:** Shopify `FulfillmentOrder`. Salla's relocation is an operation on the order, not a record with its own id, so Salla's record cell is not held.
- **DRF-ORD-502**, after review `declared meaning: shopify, salla, zid`, `differ`: Shopify's assigned location is "the location where the fulfillment is expected to happen", per fulfilment order; Zid's order states its "Inventory location(s) associated with the order" (one object for one fulfilment location, an array for several); Salla's order states its branches ("List of branches associated with the order."), and its relocation request "the source branch from which stock is deducted". The descriptions name the same kind of place; Shopify's sits on the work, Zid's and Salla's on the order, and Salla's relocation is an input to an operation.
- **DRT-ORD-501**, after review `declared meaning: salla, zid`, `same`: Salla's option "allows you to set the priority order for branches when deducting inventory"; Zid's feature lets the store "Set inventory withdrawal priority to avoid stockouts and ensure quick order fulfillment." Shopify's order routing, which assigns by configured rules and states no order of places, moved to DRT-ORD-521.
- **DRT-ORD-521**, `declared meaning: shopify, salla`, `differ`: how the place an order's stock is taken from is chosen. Salla's three options (closest to the customer, highest stock, priority); Shopify's order routing by configured rules.
- **DRR-ORD-524** (Zid's help page, line 98) states how the priority is applied. It is a page line outside any selected statement and extract row, so the check does not read it as a description; it is cited as a rule, not in DRT-ORD-501's group.
- **The events' transitions** state the values the delivery carried, as seen in one run. They are observations, not stated moves.
- **DRS-ORD-507, DRS-ORD-509 to DRS-ORD-515:** `fired_by` is written only where the enum value's own description names who acts (the merchant, the fulfilment service).

## The coordinator's questions

**Question 2, states and moves.**
- Only Shopify holds states for this record: the fulfilment order's status (DRS-ORD-501 to DRS-ORD-507) and the status of its request to a fulfilment service (DRS-ORD-508 to DRS-ORD-515). Both are the platform's enums; nothing held lets a store add, rename or map them.
- Moves stated: SCHEDULED becomes ready at its fulfil-at time (DRS-ORD-503, DRF-ORD-511); ON_HOLD cannot start fulfilment until the hold is released (DRR-ORD-501). Other moves between values are not stated by any record or statement held.
- Who moves it: the merchant submits and asks cancellation; the fulfilment service accepts, rejects or closes (DRS-ORD-509 to DRS-ORD-515, DRA-ORD-501, DRA-ORD-502); an app places holds (DRA-ORD-503); the automation app holds, releases, moves, submits and asks to cancel requests (DRA-ORD-504). Staff permissions that gate these are STO's (Shopify's `fulfill_and_ship_orders`, named in the operations' statements); app scopes are EXT-B's (Shopify's `read/write_assigned_fulfillment_orders`, `*_merchant_managed_fulfillment_orders`, `*_third_party_fulfillment_orders`, `*_marketplace_fulfillment_orders`).
- Events: DRE-ORD-501 to DRE-ORD-520, Shopify only, each seen in a delivery. `fulfillment_orders/fulfillment_service_failed_to_complete` and `fulfillment_orders/rescheduled` were selected but no delivery or extract row holds them, so no row is written.
- Salla, Zid, WooCommerce and BigCommerce: not stated (no record of this kind in their selected sources).

**Question 4, relations.** The fulfilment order points to its order (DRF-ORD-501) and order lines (DRF-ORD-505), to its fulfilments (DRF-ORD-506), and to the delivery method chosen at checkout (DRF-ORD-510: DeliveryMethod "stores details from checkout"). It is split, merged and moved (DRE-ORD-512 to DRE-ORD-515, DRF-ORD-514, DRF-ORD-515). A draft order link: not stated here.

**Question 5, what assigns the work to a place.**
- Shopify: order routing, by configured rules (DRT-ORD-521), with an app's location-ranking function (DRX-ORD-502) and fulfilment constraints (DRX-ORD-501); the result is the assigned location (DRF-ORD-502) and the routing-complete event (DRE-ORD-505).
- Salla: stock is taken from the branch closest to the customer, the one with the highest stock, or by the branches' priority (DRT-ORD-521, DRT-ORD-501); the buyer may switch branch, or one is selected automatically (DRT-ORD-522); an order across several branches ships as one shipment or several, assigned to the lowest-cost carrier or by the carriers' priority (DRT-ORD-502); products without stock limits are taken from the default warehouse where the store enables it (DRR-ORD-526); a warehouse is assigned by the buyer's city when the order is marked completed (DRT-ORD-503, DRR-ORD-504); the order names its branches, and its stock can be relocated between branches (DRF-ORD-502).
- Zid: an inventory withdrawal priority (DRT-ORD-501), applied from the first warehouse in the order and then the next, the waybill issued from one warehouse (DRR-ORD-524); the order names its inventory location or locations (DRF-ORD-502).
- WooCommerce and BigCommerce: not stated in their selected sources.

**Question 6, rules and bounds.** DRR-ORD-501 to DRR-ORD-504, DRR-ORD-524, DRR-ORD-526. Numbering of fulfilment orders and how long they are kept: not stated.

**Question 7, cash on delivery.** This record holds nothing of it; see DR-ORD-5 and DR-ORD-9.

## Left at their statements, and why

- CM-SHP-010, fulfilment batching: Shopify's statements state only an admin route and a feature eligibility `fulfillmentBatchingEligible` (`SH-C-118/decides/SH-S-7135`, `SH-S-5224`, `SH-S-5792`, `SH-S-5794`). A feature gate is CFG's; no row here.
- Zid `ZD-E-48d360b3` (`inventory.locations.withdrawal.priority.manage`) is a staff permission, STO's.
- Shopify's scopes statements on fulfilment orders (`SH-S-5933` to `SH-S-6302`) are EXT-B's.

## Records proposed

- **The fulfilment hold** (Shopify `FulfillmentHold`, with its own id, reason, notes, handle and the app that held it). Held here as a relation (DRF-ORD-507) and its reason (DRF-ORD-508).
- **The merchant's request to a fulfilment service** (Shopify `FulfillmentOrderMerchantRequest`, with its own id, kind, message and the service's response). Held here as DRF-ORD-512.

## Corrections after review ([`review/ord.tsv`](../../review/ord.tsv), [`review/ord-corrections.tsv`](../../review/ord-corrections.tsv))

- DRF-ORD-502: Zid's `inventory_address` and Salla's `order_branches` added; the basis is `declared meaning: shopify, salla, zid`, `differ` (it was `role`).
- DRT-ORD-501: Salla's and Zid's own descriptions are now cited (Salla's `stock_quantity.priority.text`; Zid's plan-feature description, statement `ZD-C-085/decides/ZD-S-0919`), and Shopify's routing statement moved to the new DRT-ORD-521, which also holds Salla's three options (the review's missed item SA-E-07e296e8).
- DRR-ORD-524: how Zid applies its withdrawal priority (the review's answer finding: question 5 said it was not stated).
- The re-read of ORD-B's long statements added here DRT-ORD-522 (`SA-E-da218a04`), DRR-ORD-526 and DRT-ORD-502's carrier-assignment options (`SA-E-2affd7d1`), DRT-ORD-521's own description (`SA-E-8a91367e`), and the automation app's cancellation request in DRA-ORD-504 (`SH-E-dff108b5`).
