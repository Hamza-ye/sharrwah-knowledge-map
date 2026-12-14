# DR-INV-3, the stock movement (transfer, adjustment, count; a grouping): part INV, first run

## Identifiers used

From `select/inv.tsv`, part INV, for this record:
- Shopify `admin-graphql-schema/2026-10:InventoryTransfer`, `InventoryShipment`, `InventoryAdjustmentGroup`, `InventoryChange` (1 hop: their line items, `LocationSnapshot`, `InventoryShipmentTracking`), the list `inventory-adjustment-reasons/capture-plus@adjust-available`, and the transfer and shipment topics (cited at their `WebhookSubscriptionTopic` values).
- Salla `GET /products/quantities/audit`, `GET /products/quantities/quantity-change-reason`, `POST /products/quantities/bulk` (its mode and reason); the answers `.../products/quantities/audit` (two runs) and `.../quantity-change-reason`.
- Zid the answers `GET hermod.zid.sa/v2/stock-history`, `.../v2/stocks/adjustment-reasons`, `.../v1/stocks-transfers`, `.../v1/stocktakings`.
- BigCommerce `rest/admin/management/inventory.md` (its Adjustments heading).

## cap_ids (a reading)

CM-INV-002 (history: DRF-INV-23 to DRF-INV-28), CM-INV-003 (counts: DRF-INV-35 to DRF-INV-37, DRS-INV-18, DRA-INV-6), CM-INV-006 (transfers and shipments: DRF-INV-29 to DRF-INV-34, DRS-INV-8 to DRS-INV-17, DRE-INV-12 to DRE-INV-21, DRA-INV-5).

## Counts

- Rows: 1 record, 15 fields, 11 states, 10 events, 3 rules, 3 actors.
- Class items Shopify alone holds: 21 of 43 (the transfer and shipment states and events, DRF-INV-32 to DRF-INV-34).
- Extract rows cited here: 87 of the part's extract rows. Left at their keys: the shipments' tracking, barcodes and dates; the transfers' names, notes, tags, metafields and events; Zid's product names, images, the transfer's frequency fields; Salla's product name, image and dates in the log.

## Readings, for the review

- **A grouping:** each platform's records stay apart. Root types: Shopify `InventoryAdjustmentGroup` (with its `InventoryChange`s), `InventoryTransfer`, `InventoryShipment`; Salla `QuantityAudit` (a log entry; its `id` is the product's, so no own identity is stated); Zid a stock-history entry (`history_id`), a transfer (`id`) and a stocktaking (`id`), all seen in one store's answers; BigCommerce adjustments, on its page. WooCommerce: not held (no movement record in its REST controllers or literal SQL).
- **DR-INV-3** `role` across all, `differ`.
- **DRF-INV-23** `declared meaning: shopify, salla; role: zid`, `same`. Every element of the reason lists was read: Shopify's seven, Salla's seven, Zid's six (listed in the row's shape).
- **DRF-INV-25, DRF-INV-26** `declared meaning: shopify, salla; role: zid`, `same`.
- **DRF-INV-27, DRF-INV-28, DRF-INV-30, DRS-INV-11** `role`: Zid's and BigCommerce's are instances or headings without a description of the item. DRS-INV-11 joins Shopify's `TRANSFERRED` ("completely received at the destination") with Zid's `RECEIVED`, a reading.
- **DRF-INV-24, DRF-INV-31** `differ`: Salla's log names no place; Zid's transfer holds one transferred quantity, Shopify's per line.
- **DRR-INV-7** `declared meaning: salla, bigcommerce`, `differ`: BigCommerce states its own ordering; Salla's operation recommends increment and decrement.
- **The events' transitions** are the topics' own words ("Triggers when a transfer is marked as ready to ship", and so on). Moves between the enum values are written only where a topic states one (DRE-INV-12 to DRE-INV-14, DRE-INV-18); an enum's order is not a sequence.

## Question 3 (the run sheet)

**What moves stock, who the records say may move it, which reasons they list, and which events report it.**
- A sale: Salla's log shows an order created through the store decreasing stock, and an unpaid order reserving it (DRA-INV-2, one store); setting an order paid reduces stock in WooCommerce (DRR-ORD-3). Others: not stated in this record's sources.
- A return or cancellation: Salla's log shows stock returned when an order is cancelled, by the platform for unpaid orders (DRA-INV-3); return-to-stock by order status is DRT-ORD-9; Shopify's adjustment reasons include return restock (DRF-INV-23).
- A transfer: Shopify (`InventoryTransfer` and its shipments: DRF-INV-29 to DRF-INV-34, DRS-INV-8 to DRS-INV-17) and Zid (its transfers, one store: DRF-INV-29 to DRF-INV-31, DRS-INV-11, DRS-INV-13). Salla's dashboard has an inventory transfer page; no record of it is held.
- An adjustment: Shopify's adjustment group, Salla's quantity change (a mode, DRF-INV-28, and a reason id), Zid's stock-history entry, BigCommerce's absolute or relative adjustments (DR-INV-3). A purchase order brings stock in through its transfers (DRF-INV-48).
- A count: Zid's stocktaking (DRF-INV-35 to DRF-INV-37, DRS-INV-18). Shopify gates counts behind permissions and an entitlement, but no count record is in its schema held; Salla's "Inventory audit" page holds no count record either.
- Reasons: DRF-INV-23 (Shopify, Salla, Zid). Salla requires a reason to lower a quantity (DRR-INV-6).
- Who: Shopify records the app or staff member on each adjustment (DRF-INV-26, DRA-INV-4); Salla a user typed customer, system or user (DRF-INV-26, DRA-INV-2, DRA-INV-3); Zid an actor and a channel (DRA-INV-4), a transfer's creator, approver and receiver (DRA-INV-5), a count's user (DRA-INV-6). Who may: the staff permissions are STO's (Shopify `MANAGE_INVENTORY`, `VIEW_INVENTORY_TRANSFERS`, `CREATE_AND_EDIT_INVENTORY_TRANSFERS`, `MANAGE_INVENTORY_SHIPMENTS`, the counts' three: DRA-STO-58, DRA-STO-60, DRA-STO-61; Salla `products_stock_management`, `product_browse_quantity_logs`, `inventory_transfer_*`; Zid `stock.transfer.request`, `.approval`, `.send`, `.receive`, `stocktaking.manage`), and the app scopes EXT-B's (Shopify `write_inventory` and the transfer and shipment scopes: DRA-EXT-31, DRA-EXT-32; Salla `products.read_write`). Shopify's statement adds that a user must have a permission to apply changes to inventory quantities (`SH-S-6213`), which is STO's DRA-STO-58.
- Events: Shopify's transfer and shipment topics (DRE-INV-12 to DRE-INV-21) and its level update (DRE-INV-1); Salla's quantity updated (DRE-INV-1). Zid, WooCommerce and BigCommerce: no movement event among the cited sources (BigCommerce's `stock_changed` statement, `BC-S-0035`, has no cite key).

## Records proposed

None. Zid's auto-restock rules (a transfer request raised by a rule, by its permission `stock.transfer.request.auto.restock` and feature `inventory_locations.transferring_stock_auto_restock`) would be one, but its answer is an authentication refusal: nothing of it is held.
