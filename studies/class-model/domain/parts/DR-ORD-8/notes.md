# DR-ORD-8, the invoice or credit note (a grouping: the store's document to its buyer; part ORD-A, run `ord`)

The platform's bill to the merchant is not this record. Each platform's records stay apart, joined only on a basis.

## Identifiers used

- Salla: `GET /orders/invoices`, `GET /orders/invoices/{invoice_id}` (`InvoiceDetails`); the invoice-created topic is money's DRE-EXT-13.
- Zid: View Order's invoice fields (invoice_number, pos_invoice_number, return_invoice_number, invoice_link); the credit notes, `GET /v1/managers/store/orders/{order-id}/credit-notes`, which money's selection holds (DRF-ORD-11), cited from the domain's extract as the target of that relation.
- Shopify, WooCommerce, BigCommerce: no invoice record in the selection. Shopify's draft invoice is DR-ORD-7's (DRF-ORD-92).
- Statements cited: SA-E-2716122d, SA-E-adeb989a, SA-E-caf60c71, ZD-C-054/boundary/ZD-S-0833, ZD-C-054/decides/ZD-S-1007, ZD-C-054/decides/ZD-S-1008, ZD-C-054/reason/ZD-S-1009, ZD-C-052/boundary/ZD-S-0825, ZD-C-052/decides/ZD-S-0823.

## cap_ids (a reading)

CM-ORD-008 (invoices issued for an order), CM-ORD-009 (printed order documents: the invoice is the one held; the packing slip and prep list are left).

## Counts

- Rows: 1 record, 12 fields (DRF-ORD-95 to DRF-ORD-106), 4 rules (DRR-ORD-31 to DRR-ORD-34), 3 settings (DRT-ORD-20 to DRT-ORD-22).
- Class items Shopify alone holds: none.
- Extract rows: by source (a reading) about 148; 19 of this part's extract are cited, with 8 of the credit note's from money's extract; the rest stay at their keys (the invoice's QR code, dates, currencies of each amount, the items' prices and discounts).

## Readings, for the review

- Root types: Salla's `InvoiceDetails` (its own id and uuid); Zid's credit note (`OrderCreditNotePresenter`, its own id), with the order's invoice held only as fields of the order. Basis `role`, meanings `differ`: an invoice against a credit note.
- DRF-ORD-95: `role` (neither field is described). DRF-ORD-96: `declared meaning`, `same`. DRT-ORD-20: `declared meaning`, `differ` (Zid lets the store stop the platform's invoices; Salla records the reference of an invoice issued outside it).
- Zid's `service_fee_invoice_link` (if a service fee was applied to the order) is left: its description names no party, and the platform's bill to the merchant is not this record.
- Where I looked before writing not held: WooCommerce's REST controllers and Store API classes of this extract hold no invoice; Shopify's admin types in this extract hold the draft's invoice link only; BigCommerce's selected pages hold none.

## Records proposed

None beyond the grouping's own.

## The run sheet's questions, as the invoice holds them

- **Question 2:** what an order's status ties to its documents: Salla creates the invoice when the order's status becomes completed or restored (DRR-ORD-31) and sends it when the order is completed (DRT-ORD-21); Zid issues a credit or debit note when the order is cancelled or changed (DRR-ORD-32). The documents' own states: not stated.
- **Question 3:** a change after placement leaves the original invoice unchanged and adds linked notes (Zid, DRR-ORD-32, DRR-ORD-33), not sent to the customers of a store whose VAT settings are on (DRR-ORD-34).
- **Question 6:** numbering DRF-ORD-96, DRF-ORD-97; a prefix DRT-ORD-22; who issues the invoices DRT-ORD-20.
- **Question 7:** the cash-on-delivery fee on Salla's invoice (DRF-ORD-103); nothing else of cash on delivery is stated on these records.

- Rows of these answers, rows whose status is open: DRF-ORD-97, DRF-ORD-98, DRF-ORD-99, DRF-ORD-100, DRF-ORD-101, DRF-ORD-102, DRF-ORD-103, DRF-ORD-104, DRF-ORD-105, DRF-ORD-106, DRR-ORD-31, DRR-ORD-32, DRR-ORD-33, DRR-ORD-34, DRT-ORD-21, DRT-ORD-22.
