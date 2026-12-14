# DR-ORD-4, the fulfilment order (the work assigned to a place): part ORD-B, first run

## Identifiers used

From `select/ord.tsv`, part ORD-B, for this record:
- Shopify `structures/shopify/admin-graphql-schema/2026-10:FulfillmentOrder` (1 hop), `FulfillmentOrderLineItem`, `FulfillmentHold`; the Functions schemas `fulfillment_constraints/2026-10` (`Input`, `CartFulfillmentConstraintsGenerateRunResult`, `Operation`, `DeliverableCartLine`) and `order_routing_location_rule/2026-10` (`Input`, `CartFulfillmentGroupsLocationRankingsGenerateRunResult`, `Operation`); the deliveries `fulfillment_holds/*` and `fulfillment_orders/*` of `webhook-deliveries/demo-fake-dev-store@2026-11-02-order-journeys`.
- Salla `POST /orders/{order_id}/inventory/relocate` and the answer `GET api.salla.dev/admin/v2/settings/fields/multi_warehouses.shipment_strategy`.
- Statements of `select/ord-ORD-B-statements.tsv` on CM-SHP-009, CM-SHP-005, CM-SHP-010, CM-SHP-014 and CM-INV-009.

## cap_ids (a reading)

CM-SHP-009 (the work of fulfilment), CM-SHP-005 (order routing: DRX-ORD-502, DRT-ORD-501), CM-SHP-010 (fulfilment batching: no row; see below), CM-SHP-014 (fulfilment constraints: DRX-ORD-501), CM-INV-009 (withdrawal priority: DRT-ORD-501 to DRT-ORD-503).

## Counts

- Rows: 1 record, 15 fields, 15 states, 20 events, 2 extension points, 3 settings, 4 rules, 4 actors.
- Class items Shopify alone holds: 59 of the 63 rows (every row but DRF-ORD-502, DRT-ORD-501, DRT-ORD-502, DRT-ORD-503 and DRR-ORD-504). No other platform's selected schema holds a record of work assigned to a place; Salla and Zid hold only the place stock is taken from (DRF-ORD-502, DRT-ORD-501).
- Extract rows cited here: 73 (20 of them the deliveries' root rows). Across the part's five records 284 of the part's 5,104 extract rows are cited; 4,820 stay in `extract/` at their keys (the grain). Among them: the 155 `Order` rows one hop from FulfillmentOrder (DR-ORD-1's, ORD-A's), the `FulfillmentOrderLineItem` value fields (sku, vendor, weight, warnings), `FulfillmentOrderAssignedLocation` and `FulfillmentOrderDestination` address lines, the Functions' `Cart`, `Localization` and `Shop` types, and every payload field of the deliveries below the root.

## Readings, for the review

- **Root type:** Shopify `FulfillmentOrder`. Salla's relocation is an operation on the order, not a record with its own id, so Salla's record cell is not held.
- **DRF-ORD-502**, `role: shopify, salla`, `differ`: Shopify's assigned location is "the location where the fulfillment is expected to happen"; Salla's `source` is the branch stock is deducted from when an order's stock is relocated. Both name a place for an order's goods; Shopify's is a field of the work, Salla's an input to an operation on the order.
- **DRT-ORD-501**, `declared meaning: salla, zid; role: shopify`, `same`: Salla's "Branch and warehouse priority order" and Zid's "Inventory Withdrawal Priority" both order the places stock is withdrawn from. Shopify's order routing "automatically assign[s] orders to fulfillment locations based on configured rules", a role only.
- **The events' transitions** state the values the delivery carried, as seen in one run. They are observations, not stated moves.
- **DRS-ORD-507, DRS-ORD-509 to DRS-ORD-515:** `fired_by` is written only where the enum value's own description names who acts (the merchant, the fulfilment service).

## The coordinator's questions

**Question 2, states and moves.**
- Only Shopify holds states for this record: the fulfilment order's status (DRS-ORD-501 to DRS-ORD-507) and the status of its request to a fulfilment service (DRS-ORD-508 to DRS-ORD-515). Both are the platform's enums; nothing held lets a store add, rename or map them.
- Moves stated: SCHEDULED becomes ready at its fulfil-at time (DRS-ORD-503, DRF-ORD-511); ON_HOLD cannot start fulfilment until the hold is released (DRR-ORD-501). Other moves between values are not stated by any record or statement held.
- Who moves it: the merchant submits and asks cancellation; the fulfilment service accepts, rejects or closes (DRS-ORD-509 to DRS-ORD-515, DRA-ORD-501, DRA-ORD-502); an app places holds (DRA-ORD-503); the automation app holds, releases, moves and submits (DRA-ORD-504). Staff permissions that gate these are STO's (Shopify's `fulfill_and_ship_orders`, named in the operations' statements); app scopes are EXT-B's (Shopify's `read/write_assigned_fulfillment_orders`, `*_merchant_managed_fulfillment_orders`, `*_third_party_fulfillment_orders`, `*_marketplace_fulfillment_orders`).
- Events: DRE-ORD-501 to DRE-ORD-520, Shopify only, each seen in a delivery. `fulfillment_orders/fulfillment_service_failed_to_complete` and `fulfillment_orders/rescheduled` were selected but no delivery or extract row holds them, so no row is written.
- Salla, Zid, WooCommerce and BigCommerce: not stated (no record of this kind in their selected sources).

**Question 4, relations.** The fulfilment order points to its order (DRF-ORD-501) and order lines (DRF-ORD-505), to its fulfilments (DRF-ORD-506), and to the delivery method chosen at checkout (DRF-ORD-510: DeliveryMethod "stores details from checkout"). It is split, merged and moved (DRE-ORD-512 to DRE-ORD-515, DRF-ORD-514, DRF-ORD-515). A draft order link: not stated here.

**Question 5, what assigns the work to a place.**
- Shopify: order routing, by configured rules (DRT-ORD-501), with an app's location-ranking function (DRX-ORD-502) and fulfilment constraints (DRX-ORD-501); the result is the assigned location (DRF-ORD-502) and the routing-complete event (DRE-ORD-505).
- Salla: a branch priority (DRT-ORD-501), a multi-branch shipping strategy, seen as one shipment assigned by lowest price in one store (DRT-ORD-502), a warehouse assigned by the buyer's city when the order is marked completed (DRT-ORD-503, DRR-ORD-504), and the relocation of an order's stock between branches (DRF-ORD-502).
- Zid: an inventory withdrawal priority (DRT-ORD-501). How it is applied is not stated.
- WooCommerce and BigCommerce: not stated in their selected sources.

**Question 6, rules and bounds.** DRR-ORD-501 to DRR-ORD-504. Numbering of fulfilment orders and how long they are kept: not stated.

**Question 7, cash on delivery.** This record holds nothing of it; see DR-ORD-5 and DR-ORD-9.

## Left at their statements, and why

- CM-SHP-010, fulfilment batching: Shopify's statements state only an admin route and a feature eligibility `fulfillmentBatchingEligible` (`SH-C-118/decides/SH-S-7135`, `SH-S-5224`, `SH-S-5792`, `SH-S-5794`). A feature gate is CFG's; no row here.
- Zid `ZD-E-48d360b3` (`inventory.locations.withdrawal.priority.manage`) is a staff permission, STO's.
- Shopify's scopes statements on fulfilment orders (`SH-S-5933` to `SH-S-6302`) are EXT-B's.

## Records proposed

- **The fulfilment hold** (Shopify `FulfillmentHold`, with its own id, reason, notes, handle and the app that held it). Held here as a relation (DRF-ORD-507) and its reason (DRF-ORD-508).
- **The merchant's request to a fulfilment service** (Shopify `FulfillmentOrderMerchantRequest`, with its own id, kind, message and the service's response). Held here as DRF-ORD-512.
