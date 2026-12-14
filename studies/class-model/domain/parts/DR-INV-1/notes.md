# DR-INV-1, the stock of an item at a place: part INV, first run

## Identifiers used

From `select/inv.tsv`, part INV, for this record:
- Shopify `admin-graphql-schema/2026-10:InventoryLevel`, `InventoryQuantity`, `InventoryScheduledChange` (read, nothing written: its fields restate a level's quantities by name), the deliveries `inventory_levels/update`, `inventory_levels/connect`, `variants/in_stock`, `variants/out_of_stock`, the topic `inventory_levels/disconnect`.
- Salla `GET /products/quantities`, `POST /products/quantities/bulk`, `PUT /products/quantities/variant/{variant}`; the answers `GET api.salla.dev/admin/v2/inventory`, `.../products/quantities`, `.../settings/fields/multi_warehouses.stock_quantity` (ORD's: the strategy stock is withdrawn by), `.../settings-center/settings/inventory`; the topics `product.quantity.updated`, `product.quantity.low`, `product.available`.
- Zid the answers `GET hermod.zid.sa/v2/products/stock/` and `GET hermod.zid.sa/v1/auto-restock/rules` (its answer is an authentication refusal: nothing held).
- WooCommerce `wc_reserved_stock`, `wc_product_meta_lookup` (read; its stock columns duplicate the REST fields, so the REST fields are cited), `wc_get_product_stock_status_options`, `wc_get_product_backorder_options`, `WC_REST_Product_Variations_Controller`.
- BigCommerce `rest/admin/management/inventory.md`.
- Beyond the part's extract: the run sheet gives a product's and variant's stock fields to INV, so the product records' stock fields were read in `extract/<platform>.tsv` (Shopify `ProductVariant.inventoryQuantity`, `inventoryPolicy` and `ProductVariantInventoryPolicy`; Salla `GET /products/{product}` `ProductDetails.quantity`, `unlimited_quantity`, `notify_quantity`, `ProductVariant.notify_low`; Zid `GET /v1/products/` `ProductItemObject.stocks`, `ProductStockObject`, `ProductItemObject.quantity`; WooCommerce `WC_REST_Products_Controller` stock fields), and Shopify's `WebhookSubscriptionTopic` values for the topics (described, in a complete list), in place of the delivery and CLI rows.

## cap_ids (a reading)

CM-INV-001 (stock quantities: DRF-INV-1 to DRF-INV-10), CM-INV-004 (low stock: DRF-INV-8, DRE-INV-3, DRT-INV-2), CM-INV-008 (stock held for unpaid orders: DRF-INV-9, DRA-INV-2).

## Counts

- Rows: 1 record, 10 fields, 3 states, 5 events, 9 settings, 3 rules, 3 actors.
- Class items Shopify alone holds: 2 of 34 (DRF-INV-10, DRE-INV-2).
- Extract rows: 35 of the part's extract rows are cited here; across the part's five records 198 of its 2,673 extract rows are cited and 2,475 stay in `extract/` at their keys (the grain). Among them: Shopify's 246 `CountryCode` and 164 `CurrencyCode` values, `App`, `Metafield`, `StaffMember` and the other variant fields (one hop); Salla's 361 rows of the inventory settings-center page (its structure: the settings it holds are cited through the statements of the same page); every error and envelope schema of the operations; every payload field of the deliveries below the root.

## Readings, for the review

- **Root types:** Shopify `InventoryLevel` (its own id); Zid `ProductStockObject`, the element of `ProductItemObject.stocks`, with its own `id` (`stock_id` in the answer). The record cell cites only `ProductItemObject.stocks`, which carries the description; `ProductStockObject` has none. Salla holds no stock record with its own id in its API: the `/admin/v2/inventory` answer (one store, every element of `$.data`) holds a per-variant breakdown filtered by branch, so its cell is an instance, in a `role` group. BigCommerce's page says its Inventory API holds location-aware, item-level data: `role`. WooCommerce holds stock only as a product field (no place): not held as a record, its fields in DRF-INV-4, DRF-INV-6 to DRF-INV-8.
- **DR-INV-1** `declared meaning: shopify, zid; role: salla, bigcommerce`, `same`.
- **DRF-INV-1, DRF-INV-2** `role` (Zid and Salla have no description of their own; Salla's `branch` is "Branch ID"), `same`.
- **DRF-INV-3** `role: shopify, salla, zid`, `differ`: Shopify and Salla name several quantities, Zid one.
- **DRF-INV-4** `declared meaning: shopify, salla, zid; role: woocommerce` (its description "Stock quantity." only repeats the name), `same`.
- **DRF-INV-5** `declared meaning: salla; role: zid` (Zid's `is_infinite` has no description), `same`. **DRF-INV-8** likewise: WooCommerce's "Low Stock amount for the variation." repeats the name.
- **DRF-INV-7** `declared meaning: shopify, woocommerce`, `same`: both state whether an out-of-stock item may still be bought.
- **DRS-INV-2:** Salla's `ProductDetails.status = out` is already DRS-CAT-6 (the product's status): pointed to, not written again.
- **DRE-INV-1** `role`: Salla's `product.quantity.updated` is held only in the dashboard list, with a label that repeats its name.
- **DRE-INV-3, DRE-INV-4** `role`: BigCommerce's topics are named in a list with no description.
- **DRE-INV-5** `conflict`: Salla contradicts itself. Its partner portal lists `product.available` ("This event is triggered when a product's stock has been available."); its documentation's event list holds the same entry struck through (`~~...~~`). Both are cited.
- **DRT-INV-3** `declared meaning: salla, woocommerce`, `same`. **DRT-INV-5** `differ`: WooCommerce's setting hides out-of-stock items; BigCommerce's settings section states only "What shoppers will see when a product is out of stock, etc.".
- **DRR-INV-2** `declared meaning: salla, woocommerce`, `differ`: Salla's safety stock is per branch and disables new orders; WooCommerce's threshold is store-wide and does not affect existing in-stock products.
- **DRR-INV-3:** the flag `allow_negative_quantities` is false in the demo store's and the merchant's feature answers (two captures); the feature row itself is configuration's.
- **DRA-INV-1** `differ`: Shopify's fulfillment services manage quantities; BigCommerce's partner solutions are the source of truth.
- **DRA-INV-2, DRA-INV-3** cite elements 2, 6 and 0 of Salla's audit answer (one store), each at its own pointer.

## Where I looked before writing "not held"

Zid's stock fields, Salla's product stock fields, WooCommerce's product controller and BigCommerce were searched in `extract/<platform>.tsv` and `extract/skeleton/<platform>.tsv` under stock, quantity, inventory, backorder, threshold and reserved. BigCommerce holds no inventory schema (its page and statements only); its `stock_changed` topic and its inventory settings statements carry no cite key (`BC-S-0032`, `BC-S-0033`, `BC-S-0035`), so they are not cited.

## Questions 1 and 4 (the run sheet)

**1. How stock is stated, per item and per place, and which quantities.**
- Per item and place: Shopify (an `InventoryLevel` per item and Location, DR-INV-1, DRF-INV-1, DRF-INV-2) and Zid (a stock record per product or variant and location, DR-INV-1). Salla takes a branch with each quantity change (DRF-INV-2) and answers per branch (one store). WooCommerce: per item only (DRF-INV-4, no place). BigCommerce: its page says location-level; no fields held.
- The quantities, by each platform's names (DRF-INV-3): Shopify, by quantity name (its descriptions name available, on-hand, incoming, committed, reserved, damaged, quality control, safety stock); Salla, total, available, committed, inbound, outbound, reserved, unavailable, standby (one store's answer); Zid, `available_quantity`. Totals per item: DRF-INV-4 (Shopify, Salla, Zid, WooCommerce). Unlimited stock: Salla and Zid (DRF-INV-5).
- Stock status: WooCommerce's enum (DRF-INV-6, DRS-INV-1 to DRS-INV-3); Salla's product status (DRS-CAT-6). Shopify, Zid and BigCommerce: not stated as a field in what is held.

**4. Rules and bounds on stock.**
- Overselling: selling past zero is a per-item choice on Shopify and WooCommerce (DRF-INV-7, established); Salla's flag disallows negative quantities (DRR-INV-3); a threshold turns an item out of stock (DRR-INV-2: Salla per branch, disabling new orders; WooCommerce store-wide); BigCommerce orders concurrent changes strictly to avoid overselling (DRR-INV-7). Zid: not stated.
- Reserving: WooCommerce holds stock per unpaid order until an expiry (DRF-INV-9), its time set by DRT-ORD-11, the order cancelled when it runs out (DRR-ORD-13, DRA-ORD-9); Zid reserves a product for 30 minutes at the card payment page (DRR-ORD-21); Shopify's draft orders reserve stock until a time (DRR-ORD-28); Salla's log shows stock reserved by an unpaid order and returned when it is cancelled (DRA-INV-2, DRA-INV-3). BigCommerce: not stated.
- Tracking switched off: Shopify's inventory item and WooCommerce's product say whether stock is tracked (DRF-INV-39, established; Shopify's may be locked); WooCommerce also switches stock management off store-wide (DRT-INV-1); Salla and Zid hold unlimited stock instead (DRF-INV-5). What happens to selling when tracking is off: not stated by any record held.
- Salla: a variant's own quantity is written only where products are not managed by branch (DRR-INV-1).

## Records proposed

- **The stock reservation** (WooCommerce `wc_reserved_stock`, a table of its own keyed by order and product). Held here as DRF-INV-9.

## Left, and where it belongs

- Salla's `multi_warehouses.stock_quantity` answer and its branch allocation operations (`/branches/allocation`, `/branches/allocation/settings`: routes, rules, a strategy and branch priorities) are how stock is withdrawn from a place for an order: DR-ORD-4's (DRT-ORD-501, DRT-ORD-521, DRT-ORD-522). Salla's auto-restock by order status is DRT-ORD-9; its carriers' stock sync is DRT-ORD-524.
- The feature and plan flags (Salla `product-advance-management`, `product-quantity-notify`, `inventory-management`; Zid's `inventory_locations.*` policies; Shopify's `inventory` entitlements) are configuration's (DR-CFG).
