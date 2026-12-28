# DR-ORD-2, the line item (part ORD-A, run `ord`)

## Identifiers used

- Shopify: `LineItem` (hops 1, with `LineItemGroup`, `LineItemSellingPlan`, `DiscountAllocation`, `TaxLine` one hop away), admin-graphql-schema 2026-10; the Storefront API's `CartLine`; the cart transform function's `Operation` (2026-10); `CalculatedOrder` (the order's identifier, read here for the edit of lines).
- Salla: `GET /orders/items` (`OrderItem`), `POST /orders/items`, `PUT /orders/items/{item_id}`, the Checkout API's `CartItem` (`GET /{id}`).
- Zid: View Order's `DefaultOrderProductSerializer`.
- WooCommerce: the orders controller's `line_items`, the literal SQL tables `woocommerce_order_items` and `wc_order_product_lookup`, the Store API's `CartItemSchema`.
- BigCommerce: no line item is held (its order pages hold headings only).
- Statement cited: WC-C-087/boundary/WC-S-0778.

## cap_ids (a reading)

CM-ORD-001 (the line, DRF-ORD-60 to DRF-ORD-72), CM-ORD-002 (editing lines, DRA-ORD-10, DRF-ORD-67), CM-CHK-002 (the cart's line, DRF-ORD-73 to DRF-ORD-75, DRR-ORD-19), CM-CHK-006 (cart transform, DRX-ORD-2).

## Counts

- Rows: 1 record, 16 fields (DRF-ORD-60 to DRF-ORD-75), 2 rules (DRR-ORD-18, DRR-ORD-19), 1 actor (DRA-ORD-10), 1 extension point (DRX-ORD-2).
- Class items Shopify alone holds: 7 (DRF-ORD-66, DRF-ORD-67, DRF-ORD-69, DRF-ORD-70, DRF-ORD-71, DRF-ORD-75, DRR-ORD-18).
- Extract rows: by source (a reading) about 776 are the line's; 73 are cited; about 703 stay at their keys (Zid's product serializer repeated by List Orders and Change Order Status; formatted strings beside each Zid amount; images, weights, SKUs, barcodes, downloadable files and vouchers; the WooCommerce test store's answers, which repeat the schema).

## Readings, for the review

- Root types: Shopify `LineItem`; Salla `OrderItem` (its own list and edit operations); Zid `DefaultOrderProductSerializer` (an embedded array, each line with its own order_product_id); WooCommerce the `woocommerce_order_items` table (its REST schema's line, tax, shipping, fee and coupon lines are rows of that one table, typed by `order_item_type`, DRF-ORD-72). Basis `role`, meanings `same`.
- The order's line and the cart's line are different records and are not joined: DRF-ORD-60 to DRF-ORD-72 are the order's line; DRF-ORD-73 to DRF-ORD-75 the cart's.
- `declared meaning`, `same`: DRF-ORD-64, DRF-ORD-65, DRF-ORD-68 (after review: Salla's and Zid's chosen product options, size or colour). Mixed, `same`: DRF-ORD-60 (Salla names the product only when a line is added, by id or SKU), DRF-ORD-61 (after review Zid is in role: its quantity is described as "Quantity of the product in the draft order."), DRF-ORD-73 and DRF-ORD-74 (after review `declared meaning: shopify, woocommerce; role: salla`).
- Shopify's `LineItem.customAttributes` ("custom features or special requests") is not the chosen options; after review it is out of DRF-ORD-68 and left at its key.
- `differ`: DRF-ORD-62 (Shopify's unit price is before discounts; Salla's without tax; Zid's including VAT; WooCommerce's a number), DRF-ORD-63 (Shopify's total is after line-level discounts and before order-level ones; Zid's after all discounts; WooCommerce's excludes tax), DRX-ORD-2.
- `role` only: DRA-ORD-10 (Shopify's edit session and Salla's item operations both add or change a placed order's lines), DRX-ORD-2.

## Records proposed

- Shopify's `DraftOrderLineItem` and `AbandonedCheckoutLineItem` are lines of the draft and the abandoned checkout, records of their own; they are named in DR-ORD-7 and DR-ORD-3 as relations only.
- The discount, tax and gift-card records: DRF-ORD-64 and DRF-ORD-65 name Shopify's `DiscountAllocation` and `TaxLine`.

## The run sheet's questions, as the line holds them

- **Question 1:** a line names its product or variant (DRF-ORD-60), quantity (DRF-ORD-61), unit price, total, discount and tax (DRF-ORD-62 to DRF-ORD-65), the product options chosen (DRF-ORD-68, Salla and Zid); Shopify adds a selling plan, a bundle and a staff member (DRF-ORD-69 to DRF-ORD-71).
- **Question 2:** no platform states a line's status as an enum. Shopify derives how much is fulfilled from quantities, and a deprecated string reads fulfilled, partial or unfulfilled (DRF-ORD-66); the other platforms' lines state no state: not stated.
- **Question 3:** a placed order's lines are changed through Shopify's edit session and Salla's item operations (DRA-ORD-10); Shopify states whether a line can still be edited, restocked or refunded (DRF-ORD-67), and its quantity keeps the units refunded or removed while its current quantity leaves them out (DRR-ORD-18).
- **Question 6:** DRR-ORD-18; a cart line's quantity limits (DRR-ORD-19, WooCommerce).
- **Question 7:** a line holds nothing of cash on delivery in these records: not stated.

- Rows of these answers, rows whose status is open: DRF-ORD-66, DRF-ORD-67, DRF-ORD-69, DRF-ORD-70, DRF-ORD-71, DRF-ORD-75, DRR-ORD-18. DRF-ORD-73 and DRF-ORD-74 are established since 27 December, when the Salla-or-Zid guard was removed ([briefs/DR-domain-design.md](../../../briefs/DR-domain-design.md#15-the-change-of-27-december-realization-and-three-rules-removed), section 15).

## Corrections after review ([`review/ord.tsv`](../../review/ord.tsv), [`review/ord-corrections.tsv`](../../review/ord-corrections.tsv))

- DRF-ORD-68: Shopify's custom attributes taken out; Salla's options cited by `options[].name` and `options[].product_option_id`, whose descriptions name size and colour; `declared meaning: salla, zid`, `same` (still established).
- DRF-ORD-61: Zid in role, the reason in `shape` (still established on Shopify, Salla and WooCommerce).
- DRF-ORD-73, DRF-ORD-74: WooCommerce's descriptions put it in the `declared meaning` group (established since 27 December, when the Salla-or-Zid guard was removed ([briefs/DR-domain-design.md](../../../briefs/DR-domain-design.md#15-the-change-of-27-december-realization-and-three-rules-removed), section 15); Salla's cell, in role, is read again in the migration).

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- DRF-ORD-64: WooCommerce `line_discount`, absent (a line holds subtotal before and total after discounts). DRF-ORD-68: Shopify `LineItem.options` and WooCommerce `product_options`, absent; each holds the variant (DRF-ORD-60), Shopify also `variantTitle`, a reading for the review. Both established to varies. No `src/` controller holds them.
- Label rule: Salla moves to `role` in DRF-ORD-62 to DRF-ORD-65.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-TAX-001`: held by DRF-ORD-65 (Q3 rows TAX-01).
- Read again in part 10 ([`studies/class-model/domain/review/shopify-not-held-run10.tsv`](../../review/shopify-not-held-run10.tsv)): DRF-ORD-72 held another way, `elsewhere in its model`: Shopify's Sale.lineType, the line type of an order agreement's sale, not of LineItem (`role: woocommerce, shopify`, `differ`: the kinds differ). A reading.
