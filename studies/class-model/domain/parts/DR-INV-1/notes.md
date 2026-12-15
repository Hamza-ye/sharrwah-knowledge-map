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

CM-INV-001 (stock quantities: DRF-INV-1 to DRF-INV-10), CM-INV-004 (low stock: DRF-INV-8, DRE-INV-3, DRT-INV-2, DRT-INV-13), CM-INV-008 (stock held for unpaid orders: DRF-INV-9, DRA-INV-2).

## Counts

- Rows: 1 record, 10 fields, 3 states, 6 events, 10 settings, 4 rules, 3 actors (after the review's corrections).
- Class items Shopify alone holds: 2 of 37 (DRF-INV-10, DRE-INV-2).
- Extract rows: 35 of the part's extract rows are cited here; across the part's five records 198 of its 2,673 extract rows are cited and 2,475 stay in `extract/` at their keys (the grain). Among them: Shopify's 246 `CountryCode` and 164 `CurrencyCode` values, `App`, `Metafield`, `StaffMember` and the other variant fields (one hop); Salla's 361 rows of the inventory settings-center page (its structure: the settings it holds are cited through the statements of the same page); every error and envelope schema of the operations; every payload field of the deliveries below the root.

## Readings, for the review

- **Root types:** Shopify `InventoryLevel` (its own id); Zid `ProductStockObject`, the element of `ProductItemObject.stocks`, with its own `id` (`stock_id` in the answer). The record cell cites only `ProductItemObject.stocks`, which carries the description; `ProductStockObject` has none. Salla holds no stock record with its own id in its API: the `/admin/v2/inventory` answer (one store, every element of `$.data`) holds a per-variant breakdown filtered by branch, so its cell is an instance, in a `role` group. BigCommerce's page says its Inventory API holds location-aware, item-level data: `role`. WooCommerce holds stock only as a product field (no place): not held as a record, its fields in DRF-INV-4, DRF-INV-6 to DRF-INV-8.
- **DR-INV-1** `declared meaning: shopify, zid; role: salla, bigcommerce`, `same`.
- **DRF-INV-1, DRF-INV-2** `role` (Zid and Salla have no description of their own; Salla's `branch` is "Branch ID"), `same`.
- **DRF-INV-3** `role: shopify, salla, zid`, `differ`: Shopify and Salla name several quantities, Zid one.
- **DRF-INV-4** `declared meaning: shopify, salla, zid; role: woocommerce` (its description "Stock quantity." only repeats the name), `same`.
- **DRF-INV-5** `declared meaning: salla, zid`, `same` (corrected after review: Zid's product-level `is_infinite` is described; its per-place copy is not). **DRF-INV-8** `declared meaning: salla; role: woocommerce, bigcommerce`: WooCommerce's "Low Stock amount for the variation." repeats the name.
- **DRF-INV-7** `declared meaning: shopify, woocommerce; role: salla`, `same`: Shopify and WooCommerce state whether an out-of-stock item may still be bought; Salla's per-branch `allow_negative` is joined by its place only (*a reading*: no source describes it).
- **DRS-INV-2:** Salla's `ProductDetails.status = out` is already DRS-CAT-6 (the product's status): pointed to, not written again.
- **DRE-INV-1** `role`: Salla's `product.quantity.updated` is held only in the dashboard list, with a label that repeats its name; BigCommerce's `stock_changed` is described on its page, but its statement has no cite key, so the check finds no description for it.
- **DRE-INV-3, DRE-INV-4** `declared meaning` (corrected after review): BigCommerce's topics carry their descriptions on page 089, lines 68 and 69. `differ`: BigCommerce's fire at a location and only where stock changes through an order.
- **DRE-INV-5** `conflict`: Salla contradicts itself. Its partner portal lists `product.available` ("This event is triggered when a product's stock has been available."); its documentation's event list holds the same entry struck through (`~~...~~`). Both are cited.
- **DRT-INV-3** `declared meaning: salla, woocommerce`, `same`. **DRT-INV-5** `declared meaning: salla, woocommerce; role: bigcommerce`, `same` (corrected after review): Salla's setting shows out-of-stock products and WooCommerce's hides them, one switch read either way; BigCommerce's item is a settings section ("What shoppers will see when a product is out of stock, etc."), joined by its place only.
- **DRR-INV-2** `declared meaning: salla, woocommerce`, `differ`: Salla's safety stock is per branch and disables new orders; WooCommerce's threshold is store-wide and does not affect existing in-stock products.
- **DRR-INV-3:** the flag `allow_negative_quantities` is false in the demo store's and the merchant's feature answers (two captures); what it governs no source states. The feature row itself is configuration's.
- **DRA-INV-1** `differ`: Shopify's fulfillment services manage quantities; BigCommerce's partner solutions are the source of truth.
- **DRA-INV-2, DRA-INV-3** cite elements 2, 6 and 0 of Salla's audit answer (one store), each at its own pointer.

## Where I looked before writing "not held"

Zid's stock fields, Salla's product stock fields, WooCommerce's product controller and BigCommerce were searched in `extract/<platform>.tsv` and `extract/skeleton/<platform>.tsv` under stock, quantity, inventory, backorder, threshold and reserved. BigCommerce holds no inventory schema (its page and statements only); its `stock_changed` topic and its inventory settings statements carry no cite key (`BC-S-0032`, `BC-S-0033`, `BC-S-0035`), so they are not cited.

## Questions 1 and 4 (the run sheet)

**1. How stock is stated, per item and per place, and which quantities.**
- Per item and place: Shopify (an `InventoryLevel` per item and Location, DR-INV-1, DRF-INV-1, DRF-INV-2) and Zid (a stock record per product or variant and location, DR-INV-1). Salla takes a branch with each quantity change (DRF-INV-2) and answers per branch (one store). WooCommerce: per item only (DRF-INV-4, no place). BigCommerce: its page says location-level; its webhooks page names, per location, a safety stock, an `is_in_stock` flag and a warning level (DRF-INV-21, DRF-INV-6, DRF-INV-8, DRE-INV-25); its quantity fields are not held. By default its storefront counts the default location's stock only (DRR-INV-9), or, by request, stock summed across locations (DRT-INV-9).
- The quantities, by each platform's names (DRF-INV-3): Shopify, by quantity name (its descriptions name available, on-hand, incoming, committed, reserved, damaged, quality control, safety stock); Salla, total, available, committed, inbound, outbound, reserved, unavailable, standby (one store's answer); Zid, `available_quantity`. The item's own quantity: DRF-INV-4 (Shopify, Salla, Zid, WooCommerce); only Shopify's description calls it a total, and none states the places it covers. Unlimited stock: Salla and Zid (DRF-INV-5).
- Stock status: WooCommerce's enum (DRF-INV-6, DRS-INV-1 to DRS-INV-3); Salla's product status (DRS-CAT-6). Shopify, Zid and BigCommerce: not stated as a field in what is held.

**4. Rules and bounds on stock.**
- Overselling: selling past zero is a per-item choice on Shopify and WooCommerce (DRF-INV-7); Salla holds an `allow_negative` flag on each branch's quantity, false in one store's answers, with no description (DRF-INV-7), and an inventory feature config flag `allow_negative_quantities` whose effect is not stated (DRR-INV-3); Zid's product page's own OpenAPI document holds no such field (DRF-INV-7, absent); a threshold turns an item out of stock (DRR-INV-2: Salla per branch, disabling new orders; WooCommerce store-wide); BigCommerce orders concurrent changes strictly to avoid overselling (DRR-INV-7). Zid: not stated.
- Reserving: WooCommerce holds stock per unpaid order until an expiry (DRF-INV-9), its time set by DRT-ORD-11, the order cancelled when it runs out (DRR-ORD-13, DRA-ORD-9); Zid reserves a product for 30 minutes at the card payment page (DRR-ORD-21); Shopify's draft orders reserve stock until a time (DRR-ORD-28); Salla's log shows stock reserved by an unpaid order and returned when it is cancelled (DRA-INV-2, DRA-INV-3). BigCommerce: not stated.
- Tracking switched off: Shopify's inventory item and WooCommerce's product say whether stock is tracked (DRF-INV-39, established; Shopify's may be locked); WooCommerce also switches stock management off store-wide (DRT-INV-1); Salla and Zid hold whether an item's stock is unlimited (DRF-INV-5); neither holds whether stock is tracked. What happens to selling when tracking is off: not stated by any record held.
- Salla: a variant's own quantity is written only where products are not managed by branch (DRR-INV-1).

## Records proposed

- **The stock reservation** (WooCommerce `wc_reserved_stock`, a table of its own keyed by order and product). Held here as DRF-INV-9.

## Left, and where it belongs

- Salla's `multi_warehouses.stock_quantity` answer and its branch allocation operations (`/branches/allocation`, `/branches/allocation/settings`: routes, rules, a strategy and branch priorities) are how stock is withdrawn from a place for an order: DR-ORD-4's (DRT-ORD-501, DRT-ORD-521, DRT-ORD-522). Salla's auto-restock by order status is DRT-ORD-9; its carriers' stock sync is DRT-ORD-524.
- The feature and plan flags (Salla `product-advance-management`, `product-quantity-notify`, `inventory-management`; Zid's `inventory_locations.*` policies; Shopify's `inventory` entitlements) are configuration's (DR-CFG).

## Corrections after review

From `review/inv-cus.tsv` (corrections in `review/inv-cus-corrections.tsv`). Each correction was verified at its key first.
- **DRF-INV-5:** Zid's cell cites `ProductItemObject.is_infinite` ("Indicates unlimited stock availability."), so the basis is `declared meaning: salla, zid`. The per-place `ProductStockObject.is_infinite` has no description; it is named in shape and left at its key.
- **DRF-INV-4:** the field is "the item's stock quantity". Only Shopify's description says total, and Salla's variant quantity "Only updated if the store feature manage product by branches is not activated."; none states the places the quantity covers.
- **DRF-INV-6, DRF-INV-8, DRE-INV-25:** BigCommerce's `settings_changed` topic (089 L70) names, at a location, a product's safety stock, `is_in_stock` flag and warning level. They are added by `role`, since no description of the fields themselves is held. The safety stock is in DRF-INV-21 (DR-INV-2), cited at the inventory overview's definition (`001-docs.bigcommerce.com` L425), because one key is written in one part only. In DRE-INV-25 the Zid cell is absent from its webhooks page.
- **DRF-INV-7:** Salla holds `allow_negative` on each branch's quantity of a product and of a variant: `GET api.salla.dev/admin/v2/products/{id}` and `.../variants`, false in two answers of one store (0175, 0623). It has no description, so it is in its own `role` group, and joining it here is *a reading*. Zid's cell is absent from page 056's own OpenAPI document, searched for negative, backorder, oversell, out_of_stock and sell. The unreleased Salla feature `negative-quantity` is configuration's, at observed-sa@ef100c5d `raw/runs/20261203T032508Z-journey-merchant-sign-in-en/responses/0003.json /features/negative-quantity`.
- **DRF-INV-8:** `ProductDetails.notify_quantity` is out of the low-stock row. The API says only "Notify quantity of the product.", and Salla's dashboard texts label keys of that name both ways. `products.json /product/notify_quantity` reads "Quantity for out-of-stock alert"; `/information/notify_quantity/label` reads "Receive a notification when stock is low"; `/actions_bar/notifications/notify_quantity/label` reads "Notify me when product stock drops to". All are at observed-sa@ef100c5d `structures/salla/dashboard-translations/en/products.json`. That the dashboard keys label the API field is *a reading* from the shared name, so no conflict is written. The field stays at its key.
- **DRE-INV-1, DRE-INV-3, DRE-INV-4:** BigCommerce's `stock_changed` (089 L67) is added. Statement `BC-S-0035` is uncited only because its quote drops the link text of "[Absolute adjustment](...)". The descriptions at 089 L68 and L69 make DRE-INV-3 and DRE-INV-4 `declared meaning`, with meanings `differ`: BigCommerce fires at a location and only when stock changes through an order. The absences written:
  - Shopify's `WebhookSubscriptionTopic` at b22c71ed has no low-stock value. Its inventory and variant values are levels connect, update and disconnect, items, transfers, shipments, and variants in and out of stock.
  - Salla's three ruled event lists have no out-of-stock event. Salla's `product.status.updated` reports product status changes, and a product's status can be `out` (DRS-CAT-6); reading that event as an out-of-stock event would be *a reading*, so it is not counted.
  - Zid's webhooks page (070 L18-L62) has no stock, inventory or location event.
- **DRT-INV-2:** Salla's dashboard texts are added: "Low stock notification" (`/notifications#low-stock.label`) and "Set up notifications for low stock levels" (`/orders#stock-alerts.description`). They are by `role`, because the check finds no description for a dashboard text outside the extract or a statement's cite key. So DRT-INV-2 stays open.
- **DRT-INV-5:** Salla's `show_out_products` is added ("Whether or not to show products being out of stock"). BigCommerce's item is a settings section, not a setting, so it is moved to `role`.
- **DRT-INV-13, new:** this setting notifies buyers who wait for an item when it is back in stock or runs low.
  - Salla: its stock-notification settings, at `/products~1stock-notifications#availability.description` and `#low_stock.description`. A product-level minimum before back-in-stock notices go out ("The default is 15.") is at `products.json /actions_bar/notifications/minimum_notify_quantity/description`, left at its key.
  - WooCommerce: the options `woocommerce_feature_customer_stock_notifications_enabled` (no) and `woocommerce_customer_stock_notifications_allow_signups` (yes), seen in one database capture.
- **DRR-INV-3:** the rule no longer reads a ban from the flag's name.
- **DRR-INV-9, new:** BigCommerce's default-location rule (066 L12).
- **Question 4's wording on unlimited stock** no longer pairs it with tracking.

## Sweep, 14 December

A sweep for three kinds of gap (absences a complete list shows, statements newly cited, the corrections' leftovers); each input and its outcome is a row of `review/sweep-b.tsv`.

- **Absent from a complete list:** DRF-INV-5, Shopify and WooCommerce (no unlimited-stock flag). A reading for the review: switching tracking off (DRF-INV-39) may serve the same end; the descriptions differ, so the rows stay apart. The row now varies.
- **Regrouped:** DRE-INV-1, statement BC-S-0035 credits BigCommerce's description: declared meaning: shopify, bigcommerce; role: salla. Its causes (a merchant's manual adjustment among them) are added to delivery_terms.
- **BigCommerce:** DRF-INV-4 takes "Inventory Level" (088 L1005), by role.
- **How held:** DRT-INV-3's Salla cell (dashboard translations, no complete list) is stated on a page.
- **How held, the same error:** the Salla cell of DRT-INV-8 cites dashboard translations only; set to stated on a page.


## Capabilities added after Q3's rescoring (`studies/class-model/q3/domain-rescore.md`)

- `CM-NTF-001`: held by DRT-INV-3, DRT-INV-13, DRT-INV-2, DRT-INV-7, DRT-INV-3 (Q3 rows NTF-01, NTF-02).
