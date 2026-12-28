# DR-INV-3, the stock movement (transfer, adjustment, count; a grouping): part INV, first run

## Identifiers used

From [`select/inv.tsv`](../../select/inv.tsv), part INV, for this record:
- Shopify `admin-graphql-schema/2026-10:InventoryTransfer`, `InventoryShipment`, `InventoryAdjustmentGroup`, `InventoryChange` (1 hop: their line items, `LocationSnapshot`, `InventoryShipmentTracking`), the list [`inventory-adjustment-reasons/capture-plus@adjust-available`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/inventory-adjustment-reasons/capture-plus@adjust-available), and the transfer and shipment topics (cited at their `WebhookSubscriptionTopic` values).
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
- **DRF-INV-24** `differ`: Salla's log names no place. **DRF-INV-31** `same` (corrected after review): Zid's one transferred quantity against Shopify's per line is a difference of shape.
- **DRR-INV-7** `declared meaning: salla, bigcommerce, shopify`, `differ`: BigCommerce states its own ordering; Salla's operation recommends increment and decrement; Shopify's mutation checks the expected quantity (compare and swap).
- **The events' transitions** are the topics' own words ("Triggers when a transfer is marked as ready to ship", and so on). Moves between the enum values are written only where a topic states one (DRE-INV-12 to DRE-INV-14, DRE-INV-18); an enum's order is not a sequence.

## Question 3 (the run sheet)

**What moves stock, who the records say may move it, which reasons they list, and which events report it.**
- A sale: Shopify's adjustment group can reference the order as why a change happened: when a merchant creates an order from a draft order whose units were reserved, the adjustment's `referenceDocumentUri` references the order (DRF-INV-27), and its quantities include units committed to orders (DRF-INV-3, DRA-INV-1); BigCommerce's stock events fire only when stock changes through an order (DRE-INV-3, DRE-INV-4), and its webhooks page states that, by the store's inventory settings, stock can change when an order is placed, or completed or shipped, and when it is refunded or cancelled (089 L63, sharrwah-knowledge-map@7b7cc6cf [`evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/bd8aad363fd9c39cd0c33d79564b3049a98fe5e9/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L63) L63); Salla's log shows an order created through the store decreasing stock, and an unpaid order reserving it (DRA-INV-2, one store); setting an order paid reduces stock in WooCommerce (DRR-ORD-3). Zid: not stated.
- A return or cancellation: Salla's log shows stock returned when an order is cancelled, by the platform for unpaid orders (DRA-INV-3); return-to-stock by order status is DRT-ORD-9; Shopify's adjustment reasons include return restock (DRF-INV-23); WooCommerce's refund takes `api_restock`, "When true, refunded items are restocked." (woocommerce-11.2.1 [`includes/rest-api/Controllers/Version3/class-wc-rest-order-refunds-controller.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-order-refunds-controller.php#L622) L622, left at its key: a refund's field is DR-ORD's); BigCommerce: refunding or cancelling an order can change stock (089 L63, above).
- A transfer: Shopify (`InventoryTransfer` and its shipments: DRF-INV-29 to DRF-INV-34, DRS-INV-8 to DRS-INV-17) and Zid (its transfers, one store: DRF-INV-29 to DRF-INV-31, DRS-INV-11, DRS-INV-13). Salla's dashboard has an inventory transfer page; no record of it is held.
- An adjustment: Shopify's adjustment group, Salla's quantity change (a mode, DRF-INV-28, and a reason id), Zid's stock-history entry, BigCommerce's absolute or relative adjustments (DR-INV-3). A purchase order brings stock in through its transfers (DRF-INV-48).
- A count: Zid's stocktaking (DRF-INV-35 to DRF-INV-37, DRS-INV-18), and Shopify's stock count, stated on its help pages (read again on 27 December: DRF-INV-35, DRF-INV-36, DRS-INV-18, DRA-INV-6). Shopify gates counts behind permissions and an entitlement, but no count record is in its schema held; Salla's "Inventory audit" page holds no count record either.
- Reasons: DRF-INV-23 (Shopify, Salla, Zid). Salla requires a reason to lower a quantity (DRR-INV-6).
- Who: Shopify records the app or staff member on each adjustment (DRF-INV-26, DRA-INV-4); Salla a user typed customer, system or user (DRF-INV-26, DRA-INV-2, DRA-INV-3); Zid an actor and the dashboard as the channel (DRA-INV-4), a transfer's creator, approver and receiver (DRA-INV-5), a count's user (DRA-INV-6); Shopify a stock count's creator (DRA-INV-6) and a transfer's events (DRA-INV-5). Who may: the staff permissions are STO's (Shopify `MANAGE_INVENTORY`, `VIEW_INVENTORY_TRANSFERS`, `CREATE_AND_EDIT_INVENTORY_TRANSFERS`, `MANAGE_INVENTORY_SHIPMENTS`, the counts' three: DRA-STO-58, DRA-STO-60, DRA-STO-61; Salla `products_stock_management`, `product_browse_quantity_logs`, `inventory_transfer_*`; Zid `stock.transfer.request`, `.approval`, `.send`, `.receive`, `stocktaking.manage`), and the app scopes EXT-B's (Shopify `write_inventory` and the transfer and shipment scopes: DRA-EXT-31, DRA-EXT-32; Salla `products.read_write`). Shopify's statement adds that a user must have a permission to apply changes to inventory quantities (`SH-S-6213`), which is STO's DRA-STO-58.
- Events: Shopify's transfer and shipment topics (DRE-INV-12 to DRE-INV-21) and its level update (DRE-INV-1); Salla's quantity updated (DRE-INV-1); BigCommerce's stock changed (DRE-INV-1), low stock reached and out of stock reached (DRE-INV-3, DRE-INV-4) and inventory settings changed (DRE-INV-25). Zid: absent from its webhooks page (DRE-INV-1, DRE-INV-3, DRE-INV-4). WooCommerce: not stated.

## Records proposed

None. Zid's auto-restock rules (a transfer request raised by a rule, by its permission `stock.transfer.request.auto.restock` and feature `inventory_locations.transferring_stock_auto_restock`) would be one, but its answer is an authentication refusal: nothing of it is held.

## Corrections after review

From [`review/inv-cus.tsv`](../../review/inv-cus.tsv); the corrections, one per finding, are in [`review/inv-cus-corrections.tsv`](../../review/inv-cus-corrections.tsv). Each was verified at its key first.
- **DRF-INV-31:** meanings `same`. Zid's `transferred_quantities` is an instance with no description, and one number against Shopify's lines is shape.
- **DRA-INV-4:**
  - Shopify's cell is now `not held`: its only item, `InventoryAdjustmentGroup.createdAt`, states a time, not who adjusts.
  - Shopify's staff member and app are DRF-INV-26.
  - The row is Zid's alone: its stock history names the channel "Merchant Dashboard", in one store's answer.
- **Question 3:**
  - A sale: Shopify (DRF-INV-27, DRF-INV-3, DRA-INV-1) and BigCommerce (DRE-INV-3, DRE-INV-4; 089 L63) now answer it.
  - Events: BigCommerce's stock events are named; Zid's are absent from its webhooks page.
  - A refund that restocks: WooCommerce's `api_restock`. Its row would be DR-ORD's, as the refund's field; no part writes it.

## Sweep, 14 December

A sweep for three kinds of gap (absences a complete list shows, statements newly cited, the corrections' leftovers); each input and its outcome is a row of [`review/sweep-b.tsv`](../../review/sweep-b.tsv).

- **Absent from a complete list:** DRF-INV-23, DRF-INV-25 and DRF-INV-26, WooCommerce (no stock movement record; `inventory_delta` is a request parameter in no item schema). These rows now vary.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-INV-001`: held by DRR-INV-7 (Q3 rows CHK-06).
