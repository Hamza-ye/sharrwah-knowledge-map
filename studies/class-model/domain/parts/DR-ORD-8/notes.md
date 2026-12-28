# DR-ORD-8, the invoice or credit note (a grouping: the store's document to its buyer; part ORD-A, run `ord`)

The platform's bill to the merchant is not this record. Each platform's records stay apart, joined only on a basis.

## Identifiers used

- Salla: `GET /orders/invoices`, `GET /orders/invoices/{invoice_id}` (`InvoiceDetails`); the invoice-created topic is money's DRE-EXT-13.
- Zid: View Order's invoice fields (invoice_number, pos_invoice_number, return_invoice_number, invoice_link); the credit notes, `GET /v1/managers/store/orders/{order-id}/credit-notes`, which money's selection holds (DRF-ORD-11), cited from the domain's extract as the target of that relation.
- Shopify, WooCommerce, BigCommerce: no invoice record in the selection. Shopify's draft invoice is DR-ORD-7's (DRF-ORD-92).
- Statements cited: SA-E-2716122d, SA-E-adeb989a, SA-E-caf60c71, ZD-C-054/boundary/ZD-S-0833, ZD-C-054/decides/ZD-S-1007, ZD-C-054/decides/ZD-S-1008, ZD-C-054/reason/ZD-S-1009, ZD-C-052/boundary/ZD-S-0825, ZD-C-052/decides/ZD-S-0823.

## cap_ids (a reading)

CM-ORD-008 (invoices issued for an order), CM-ORD-009 (printed order documents: the invoice, and since the whole review Shopify's packing slip template, DRT-ORD-24; the prep list is left).

## Counts

- Rows: 1 record, 12 fields (DRF-ORD-95 to DRF-ORD-106), 4 rules (DRR-ORD-31 to DRR-ORD-34), 4 settings (DRT-ORD-20 to DRT-ORD-23, the last added after review).
- Class items Shopify alone holds: none.
- Extract rows: by source (a reading) about 148; 19 of this part's extract are cited, with 8 of the credit note's from money's extract; the rest stay at their keys (the invoice's QR code, dates, currencies of each amount, the items' prices and discounts).

## Readings, for the review

- Root types: Salla's `InvoiceDetails` (its own id and uuid); Zid's credit note (`OrderCreditNotePresenter`, its own id), with the order's invoice held only as fields of the order. Basis `role`, meanings `differ`: an invoice against a credit note.
- DRF-ORD-95: after review `declared meaning: salla; role: zid` (Salla's "A unique identifier assigned to the order."). DRF-ORD-96: after review `declared meaning: salla; role: zid` (Shopify's re-read of 27 December adds Shopify, through Shopify Order Printer, an extension it names, to the role group): Zid's View Order describes its invoice number as "generated for the draft order" (see DR-ORD-1's notes on that schema). DRT-ORD-20: after review Zid's alone: Salla's `invoice_reference_id` is DRF-ORD-100's field, not a setting.
- DRF-ORD-103: Salla's two invoice documents name the item differently. `GET /orders/invoices/{invoice_id}` describes the amount as "Cash on delivery fees amount"; `GET /orders/invoices` describes `cod_cost` as "Cash on delivery cost." and its amount as "Cash On Delivery Amount". Both are cited. One says fee and the other amount; whether the amount is a fee or the amount to collect is not stated beyond these words.
- Zid's `service_fee_invoice_link` (if a service fee was applied to the order) is left: its description names no party, and the platform's bill to the merchant is not this record.
- Where I looked before writing not held: WooCommerce's REST controllers and Store API classes of this extract hold no invoice; Shopify's admin types in this extract hold the draft's invoice link only; BigCommerce's selected pages hold none.

## Records proposed

None beyond the grouping's own.

## The run sheet's questions, as the invoice holds them

- **Question 2:** what an order's status ties to its documents: Salla creates the invoice when the order's status becomes completed or restored (DRR-ORD-31) and sends it when the order is completed (DRT-ORD-21); Zid issues a credit or debit note when the order is cancelled or changed (DRR-ORD-32). The documents' own states: not stated.
- **Question 3:** a change after placement leaves the original invoice unchanged and adds linked notes (Zid, DRR-ORD-32, DRR-ORD-33), not sent to the customers of a store whose VAT settings are on (DRR-ORD-34).
- **Question 6:** numbering DRF-ORD-96, DRF-ORD-97; a prefix DRT-ORD-22; who issues the invoices DRT-ORD-20 (Zid); the invoice's design, such as its watermark's opacity (DRT-ORD-23, Salla).
- **Question 7:** the cash-on-delivery cost on Salla's invoice (DRF-ORD-103: one document says fees, the other amount); nothing else of cash on delivery is stated on these records.

- Rows of these answers, rows whose status is open: DRF-ORD-95, DRF-ORD-96, DRF-ORD-97, DRF-ORD-98, DRF-ORD-99, DRF-ORD-103, DRF-ORD-105, DRR-ORD-32, DRR-ORD-34, DRT-ORD-21, DRT-ORD-23. Part 5 of Shopify's not-held reading gave DRF-ORD-101, DRF-ORD-102, DRF-ORD-104, DRF-ORD-106, DRR-ORD-31, DRR-ORD-33, DRT-ORD-20 and DRT-ORD-22 a Shopify cell (below).

## Corrections after review ([`review/ord.tsv`](../../review/ord.tsv), [`review/ord-corrections.tsv`](../../review/ord-corrections.tsv))

- DRF-ORD-95: Salla's description supports `declared meaning: salla; role: zid` (inferred to open).
- DRF-ORD-96: Zid in role, the reason in `shape` (established to open).
- DRT-ORD-20: Salla's cell taken out, a field joined with a setting (its status fell from varies); Shopify's cell, written in part 5 of the not-held reading, now holds it beside Zid's.
- DRF-ORD-103: both of Salla's invoice documents cited; see "Readings".
- DRT-ORD-23 added: Salla's invoice watermark opacity (`SA-E-4b949451`), the review's missed item.

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **DRT-ORD-24, the packing slip's template** (added, for CM-ORD-009): Shopify's admin route `packing_slip_template`, "Edit packing slip template", in its Shipping section (`SH-C-061/where/SH-S-7100`). No record of any platform holds a packing slip with its own identity in what is held; the template is the store's, so it is a setting of this grouping (a reading: a packing slip goes to the buyer with the shipment). Shopify's app scopes `read_packing_slip_templates` and `write_packing_slip_templates` (`SH-C-061/boundary/SH-S-1036`) are EXT-B's, left at their key; Zid's feature flag on order documents (`ZD-E-6b3131f1`) is DR-CFG-3's.

## Shopify's not-held cells read again (part 5 of the not-held reading)

Each row's outcome, steps and note are in [`studies/class-model/domain/review/shopify-not-held-run5.tsv`](../../review/shopify-not-held-run5.tsv); where each row left `not held` was looked for, in [`studies/class-model/domain/review/not-held-reads-part5.tsv`](../../review/not-held-reads-part5.tsv). Every basis and `meanings` below is a reading, for the review.

- **The record:** Shopify's VAT invoices, generated in the admin for orders shipped to the European Union or the United Kingdom, attached to the order (`role: salla, zid, shopify`, `differ`). Held as itself: DRF-ORD-95 (the invoice attached to its order, `same`), DRF-ORD-106 (shown on the order status page), DRR-ORD-31 (generated when orders are placed), DRR-ORD-33 (VAT invoices can't be regenerated after order changes, with no linked note), DRT-ORD-20 (the setting that turns automatic VAT invoices on). `differ` except DRF-ORD-95.
- **Held another way, `elsewhere in its model`, as for DRF-ORD-96:** DRF-ORD-101, DRF-ORD-102, DRF-ORD-104, DRF-ORD-105, the Shopify Order Printer invoice template's order variables (`total_price`, `subtotal_price`, `tax_price`, `shipping_price`, `line_items`), `same`; DRT-ORD-22, the shop's orderNumberFormatPrefix, the prefix of the order number the invoice carries (`differ`: what Salla's store-prefix prefixes is not described).
- **Held through an extension it names:** DRF-ORD-100, where Shopify names a Flow template that fetches invoices issued outside an order management app and attaches them to the order.
- **Not held:** DRF-ORD-97, DRF-ORD-98, DRF-ORD-99, DRF-ORD-103, DRR-ORD-32, DRR-ORD-34, DRT-ORD-21 (Shopify states VAT invoices aren't automatically emailed), DRT-ORD-23. Shopify's own credit notes are on the merchant's Shopify bills, another party's document, and are not joined.
