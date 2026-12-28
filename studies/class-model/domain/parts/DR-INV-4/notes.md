# DR-INV-4, the inventory item: part INV, first run

## Identifiers used

From [`select/inv.tsv`](../../select/inv.tsv), part INV, for this record: Shopify `admin-graphql-schema/2026-10:InventoryItem` (1 hop), the delivery `inventory_items/update` and the topics `inventory_items/create`, `inventory_items/delete` (cited at their `WebhookSubscriptionTopic` values); BigCommerce `rest/admin/management/inventory.md` (its Items heading). The cost fields (CM-CAT-012, moved here) were read in `extract/<platform>.tsv`: Salla `GET /products/{product}` `ProductDetails.cost_price` and `ProductVariant.cost_price`, Zid `GET /v1/products/ ProductItemObject.cost`, WooCommerce's cost of goods sold (its statements `WC-S-5445` to `WC-S-5447`, cited at the release's code). Tracking: Shopify `Product.tracksInventory`, WooCommerce `manage_stock`.

## cap_ids (a reading)

CM-INV-001 (whether stock is tracked: DRF-INV-39; where stocked: DRF-INV-41), CM-CAT-012 (cost: DRF-INV-40).

## Counts

- Rows: 1 record, 4 fields, 3 events.
- Class items Shopify alone holds: 5 of 8 (DRF-INV-38, DRF-INV-41, DRE-INV-22 to DRE-INV-24).
- Extract rows cited here: 10 of the part's extract rows. Left at their keys: SKU and duplicate SKU count (identity, DR-CAT's), shipping requirement, measurement, harmonized system codes, country and province of origin, history URL, dates.

## Readings, for the review

- **Root types:** Shopify `InventoryItem`; BigCommerce's inventory item, stated on its page ("All product variants whose inventories are tracked by variant are inventory items"). Salla, Zid and WooCommerce hold no separate inventory item: stock and cost sit on the product and variant (DR-INV-1's fields, DRF-INV-40).
- **DR-INV-4** `declared meaning: shopify, bigcommerce`, `same`: both state an item that holds a variant's inventory.
- **DRF-INV-39** `declared meaning: shopify, woocommerce`, `same`.
- **DRF-INV-40** `declared meaning: shopify, salla, zid; role: woocommerce`, `same` (corrected after review: WooCommerce's "Cost of Goods Sold data." restates its name). Shopify's description adds that once product granular permissions are on, the user needs the "View product costs" permission (STO's); WooCommerce's field sits behind the cost of goods sold feature, whose definition sets `'enabled_by_default' => false` (`WC-S-5445`, cited in the row at `CostOfGoodsSoldController.php` L57-L59; the feature is configuration's). Zid's variant cost (`ProductVariantObject.cost`) has no description and is left at its key.

## Questions

Question 1's per-item totals and question 4's tracking are answered in DR-INV-1's notes, pointing to DRF-INV-39 here.

## Records proposed

None.

## Corrections after review

From [`review/inv-cus.tsv`](../../review/inv-cus.tsv); the corrections, one per finding, are in [`review/inv-cus-corrections.tsv`](../../review/inv-cus-corrections.tsv).
- **DRF-INV-40:**
  - WooCommerce moves to its own `role` group: its description only restates the field's name. The row stays established on Shopify, Salla and Zid.
  - "Off by default" is now cited at the code item of statement `WC-S-5445`, `CostOfGoodsSoldController::add_feature_definition` L57-L59 (`'enabled_by_default' => false`).
  - Zid's shape says "on the product" only. Its variant cost, `ProductVariantObject.cost`, has no description and stays at its key: page 056, `/components/schemas/ProductVariantObject/properties/cost`.

## Sweep, 14 December

A sweep for three kinds of gap (absences a complete list shows, statements newly cited, the corrections' leftovers); each input and its outcome is a row of [`review/sweep-b.tsv`](../../review/sweep-b.tsv).

- **Absent from a complete list:** the record, Salla (no inventory item among its operations); DRF-INV-39, Salla and Zid (no tracking flag; each holds an unlimited flag, DRF-INV-5, kept apart). Both now vary. Zid's record cell is unchanged: its per-file list cannot show a record absent.
- **BigCommerce:** "Inventory Tracking" in DRF-INV-39 and "Cost Price" in DRF-INV-40 (088 L1004, L1025), by role.
- **How held:** DRF-INV-40's WooCommerce cell (src/Internal, no complete list) is stated on a page.
