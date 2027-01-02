# DR-INV-5, the purchase order: part INV, first run

## Identifiers used

From [`select/inv.tsv`](../../select/inv.tsv), part INV, for this record: Shopify `admin-graphql-schema/2026-10:InventoryPurchaseOrder` (1 hop: `InventoryPurchaseOrderLineItem`, `InventorySupplierSnapshot`, `InventoryPurchaseOrderStatus`). No other platform's identifier was selected for it.

## cap_ids (a reading)

CM-INV-007 (purchase orders and suppliers: every row).

## Counts

- Rows: 1 record, 7 fields, 2 states.
- Class items Shopify alone holds: 10 of 10.
- Extract rows cited here: 18 of the part's extract rows. Left at their keys: the order's name and dates created, the line's supplier SKU and titles.

## Readings, for the review

- **Root type:** Shopify `InventoryPurchaseOrder`. Salla, Zid, WooCommerce and BigCommerce: not held. Searched in their extracts and skeletons under purchase, supplier, restock and order: Salla's `inventory-order` feature names its inventory transfer page, not a purchase order; Zid's auto-restock is a transfer request (DR-INV-3's notes); nothing else is held.
- **DRS-INV-19, DRS-INV-20:** the enum's two values; a move from draft to ordered is not stated (an enum's order is not a sequence).

## Questions

Question 3, a purchase order as a mover of stock: Shopify's purchase order links the transfers that bring its goods in (DRF-INV-48), and is placed with a supplier (DRF-INV-42) for a place (DRF-INV-43). Who may: Shopify's `VIEW_INVENTORY_PURCHASE_ORDERS` and `CREATE_AND_EDIT_INVENTORY_PURCHASE_ORDERS` are STO's (DRA-STO-62); the scopes `read_inventory_purchase_orders` and `write_inventory_purchase_orders` are EXT-B's (DRA-EXT-32). Events for a purchase order: none in Shopify's topic list; not stated for the others.

## Records proposed

- **The supplier** (Shopify's admin has a `suppliers` page, `SH-S-5184`; the schema holds only the snapshot on the purchase order). Not held as a record with its own id.
