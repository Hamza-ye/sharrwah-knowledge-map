# DR-ORD-6, the return: part ORD-B, first run

## Identifiers used

From [`select/ord.tsv`](../../select/ord.tsv), part ORD-B, for this record:
- Shopify `Return`, `ReturnLineItem`, `ReverseFulfillmentOrder`, `ReverseDelivery`, `ExchangeV2` (1 hop each), `ReturnReasonDefinition`; the list [`return-reasons/capture-plus@the-complete-snowboard`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/return-reasons/capture-plus@the-complete-snowboard); the deliveries `returns/*`, `reverse_deliveries/attach_deliverable`, `reverse_fulfillment_orders/dispose` (`returns/update` has no delivery held).
- Salla `POST /shipments/{shipment_id}/return` (and `POST /shipments` with `shipment_type = return`); the answer `GET api.salla.dev/admin/v2/orders/items/refunded` (empty in the instance); the topics `order.shipment.return.*`.
- Zid `020-docs.zid.sa` (`POST /v1/managers/store/reverse-orders`); the answers `GET hermod.zid.sa/v1/managers/store/return-policy` (empty payload) and `.../refund-exchange-policy/`.
- Statements of [`select/ord-ORD-B-statements.tsv`](../../select/ord-ORD-B-statements.tsv) on CM-RET-001 to CM-RET-004.

## cap_ids (a reading)

CM-RET-001 and CM-RET-002 (the return and its refund outcome: DRF-ORD-540 to DRF-ORD-545; the refund record is DR-PAY-1's), CM-RET-003 (returns and exchanges), CM-RET-004 (a buyer's request to withdraw: DRT-ORD-512, DRR-ORD-513, DRA-ORD-507).

## Counts

- Rows: 1 record, 17 fields, 5 states, 12 events, 4 settings, 5 rules, 3 actors, 3 qualities (DRR-ORD-530 added after review).
- Class items Shopify alone holds: 23 rows (DRF-ORD-543 to DRF-ORD-548, DRS-ORD-527 to DRS-ORD-531, DRE-ORD-532 to DRE-ORD-540, DRA-ORD-508, DRA-ORD-509, and the record's Shopify reverse types within DRF-ORD-538).
- Extract rows cited here: 61. Left at their keys: Zid's product, order product, inventory and consignee city sub-objects (about 150 rows), the response envelopes; Shopify's `ExchangeLineItem`, `ExchangeV2Additions`, `ExchangeV2Returns` amounts, `SuggestedReturnRefund` (deprecated) and `SuggestedReturnFinancialOutcome` members, `ReturnLineItemType` (the interface repeating `ReturnLineItem`), `ReverseFulfillmentOrderLineItem` and `ReverseDeliveryLineItem` dispositions, the deprecated `ReturnReason` enum, `ReturnShippingFee.finalizedTaxAmountSet`; every delivery payload field below its root.

## Readings, for the review

- **Root types:** Shopify `Return`, "the intent of a buyer to ship one or more items from an order back to a merchant"; Salla a shipment of type `return`, "The shipment is of return type." (the return shipment is the record; no return request record is in Salla's selection); Zid `OrderReversePresenter`, the answer of Create Reverse Orders; BigCommerce returns, enabled per store, stated on a help page. Basis, after review, `declared meaning: shopify; role: salla, zid, bigcommerce`, meanings `differ` (Salla's item is a value of the shipment's field, not a record's own description): Shopify's return is the buyer's intent; Salla's is the carriage back; Zid's reverse order is a request carrying a consignee, a waybill and a refund.
- **DRF-ORD-533** (`declared meaning: shopify, zid`, `same`), **DRF-ORD-536** (`declared meaning: shopify, zid; role: bigcommerce`, `same`; Shopify's reason is per line, from the platform's library; Zid's per reverse order), **DRF-ORD-538** (`declared meaning: shopify, salla; role: zid`, `same`).
- **DRF-ORD-537**, `differ`: Zid's `shipment_status` is the reverse shipment's status, not a status of the request.
- **DRT-ORD-510**, after review `declared meaning: bigcommerce; role: shopify`, `differ`: Shopify's reasons are definitions of the platform's taxonomy (one store's form shows 10, e.g. Changed my mind); BigCommerce's are the store's, with defaults it can reset.
- **DRA-ORD-507**, `role: shopify, woocommerce`, `differ`: a buyer's return (Shopify) and a buyer's withdrawal request (WooCommerce) are not the same request.
- **Not paired by name:** Salla's order statuses `restored` and `restoring` (مسترجع, قيد الإسترجاع; `SA-C-041/boundary/SA-S-2680`, `SA-S-2681`) are the order's custom statuses, DR-ORD-1's (ORD-A), not the return's.

## The coordinator's questions

**Question 2, the return's states.**
- Shopify: REQUESTED, the in-progress value, DECLINED, CANCELED, CLOSED (DRS-ORD-527 to DRS-ORD-531), the platform's enum. Events seen in deliveries: request, approve, decline, cancel, process, close, reopen (DRE-ORD-532 to DRE-ORD-538), and the reverse delivery's and disposal's (DRE-ORD-539, DRE-ORD-540). The deliveries carry the status after each event; no move is stated as `from → to`.
- Who moves it: the buyer asks (DRA-ORD-507); staff create returns (DRA-ORD-508); the automation app cancels, closes and reopens (DRA-ORD-509). Who approves or declines: not stated by a record held (Shopify's `RETURN_ORDERS` and `REFUND_ORDERS` permissions gate the admin's return and refund pages; STO's).
- Salla: the return shipment's states are the shipment's (DR-ORD-5); events for its creation and cancellation (DRE-ORD-541 to DRE-ORD-543).
- Zid: one shipment status string (DRF-ORD-537); its values are not stated.
- WooCommerce: a withdrawal request adds an order note and an inbox notification (DRR-ORD-513); no state is stated.
- BigCommerce: return states are not stated in its selected sources.
- Who defines the return's statuses: the platform, in Shopify; a store's own return statuses: not stated. Salla lets the store choose the order statuses in which a refund can be issued (DRT-PAY-1, money's).

**Question 4, relations.**
- Return to order: Shopify, Zid (DRF-ORD-533). Order to return: Zid's order holds its reverse order label requests (`DefaultOrderSerializer.reverse_order_label_request(s)` in [`extract/skeleton/zid.tsv`](../../extract/skeleton/zid.tsv), ORD-A's field).
- Return to shipment: Salla's return names the shipment it returns (DRF-ORD-534); Shopify's returned lines link to fulfilment line items (DRF-ORD-535); the shipment back is DRF-ORD-538.
- Return to refund: Shopify's refunds and transactions, Zid's refund (DRF-ORD-540); the refund record is DR-PAY-1's; money's event DRE-EXT-6 (refund created). Exchanges: Shopify (DRF-ORD-546).

**Question 5.** The place returned items go to: Zid's inventory location, and the location of Shopify's disposition of a returned item (DRF-ORD-539); Zid lets the merchant choose a return carrier (a plan feature, `ZD-I-0208`, not written: its `cite_key` is the same line as DRT-ORD-501's Zid key, and the merge refuses one key in two parts' settings). Only some carriers support returns on Zid (DRR-ORD-511).

**Question 6, rules and bounds.** DRR-ORD-510 to DRR-ORD-513, DRR-ORD-530 (BigCommerce translates its default return reasons and actions per storefront, not customised ones; Shopify names its library's reasons in the requested locale); text limits on Shopify's return notes (DRQ-ORD-501 to DRQ-ORD-503). Zid's 30-day limit on refunds (`ZD-C-002/decides/ZD-S-0539`) and its rule that the refund method follows the order's payment method (DRR-PAY-4) are money's. Numbering (Shopify's `Return.name`) is left at its key; how long returns are kept: not stated.

**Question 7, cash on delivery.** The return holds nothing of it in any platform's selected sources: not stated.

## Left at their statements, and why

- Shopify `S02-SH-491`, `S02-SH-492` (Managed Markets applies cancellation and return policies to European orders, and can be turned off): a market's setting, DR-MKS's.
- BigCommerce `S02-BC-336` (the Manage Settings and Manage Returns permissions): STO's.
- Salla `SA-C-123/decides/SA-S-0181` (enough balance to process refunds) and the refund statements of CM-RET-002: money's.

## Records proposed

- **The reverse fulfilment order and the reverse delivery** (Shopify `ReverseFulfillmentOrder`, `ReverseDelivery`, each with its own id and states CANCELED, CLOSED and in progress): held here within DRF-ORD-538.
- **The exchange** (Shopify `ExchangeV2`, with its own id): held here within DRF-ORD-546.
- **The return reason definition** (Shopify's taxonomy, each with an id and handle): held here as DRF-ORD-536 and DRT-ORD-510.

## Corrections after review ([`review/ord.tsv`](../../review/ord.tsv), [`review/ord-corrections.tsv`](../../review/ord-corrections.tsv))

- DR-ORD-6: Salla moves to role; the record's status stays `varies`.
- DRT-ORD-509: BigCommerce's own phrase is its description; with Shopify's own page sentence the basis is `declared meaning: shopify, bigcommerce; role: zid`, `same`. DRT-ORD-510: `declared meaning: bigcommerce; role: shopify`, `differ`.
- The re-read of ORD-B's long statements added DRR-ORD-530 (`S02-BC-341`).

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- DRF-ORD-533: Salla filled, `POST /shipments shipment_request_body.order_id` (a return is a shipment of type return), `declared meaning` beside Shopify; Zid's description restates its name and moves to `role`; WooCommerce `return.order_id` absent. DRF-ORD-536: Salla and WooCommerce `return_reason`, absent. DRF-ORD-538: WooCommerce `return_shipment`, absent. Each established to varies. No `src/` controller holds a return.
- Label rule: DRF-ORD-537 Shopify moves to `role`.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-CNT-008`: held by DRT-ORD-511 (Q3 rows CNT-02, CNT-04).
