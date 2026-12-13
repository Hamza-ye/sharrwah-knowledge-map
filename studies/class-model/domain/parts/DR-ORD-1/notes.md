# DR-ORD-1, the order: its money-bearing parts (part OMM, first run; part OMX-b, the added pass)

This run writes only the order's amounts, totals, currencies, payment method and transaction references, payment status, the money-bearing values of its status, and what it states of a merchant of record. Later runs extend this folder with the rest of the order.

The added pass (part OMX-b) read the statements of `select/money-OMM-statements.tsv` selected by rule (b′), BigCommerce's, WooCommerce's and Shopify's; what it changed here is listed under "The added pass" below.

## Identifiers used

From `select/money.tsv`, part OMM, for this record:
- Shopify `structures/shopify/admin-graphql-schema/2026-10:Order` (hops 0), with the state enum `OrderDisplayFinancialStatus` from `extract/skeleton/shopify.tsv`, one hop away.
- Salla `GET /orders/{order_id}` (docs-operations, component `OrderDetails`).
- Zid `067-docs.zid.sa` (`GET /v1/managers/store/orders/{order-id}/view`) and `028-docs.zid.sa` (`GET /v1/managers/store/orders/{order-id}/credit-notes`).
- WooCommerce `WC_REST_Orders_Controller` (its `get_item_schema`, with `wc_get_order_statuses`).
- Statements from `select/money-OMM-statements.tsv`: `SA-E-1121fe67`, `SA-E-fbe0aa65`, `SA-E-08be766a`, `SA-E-8243d396`, `ZD-C-028/boundary/ZD-S-0725`, `ZD-E-7daeb493`.

Not used here, left at their keys: `woocommerce_order_items`, `woocommerce_order_itemmeta`, the test store's answer `GET ?rest_route=/wc/v3/orders`, and `i18n/currencies.php` (the values of the currency enum, which the PAY part's money amount reads). BigCommerce's order is not in the selection, so every BigCommerce cell here is not held.

## cap_ids (a reading)

`CM-ORD-001` (the order, for its money fields), `CM-ORD-003` (statuses, the money-bearing ones: DRS-ORD-1 to DRS-ORD-9), `CM-ORD-015` (payment status: DRF-ORD-19), `CM-CHK-001` (the amounts checkout sets: DRF-ORD-1 to DRF-ORD-9), `CM-MKS-003` (merchant of record: DRF-ORD-22, DRA-ORD-2).

## Counts

- Rows: 1 record, 32 fields, 9 states, 7 rules, 1 setting, 2 actors (the added pass: 2 rules added, DRR-ORD-6 and DRR-ORD-7; 2 cells filled, BigCommerce's in DRF-ORD-18 and DRS-ORD-1).
- Class items Shopify alone holds: 14 (DRF-ORD-2, DRF-ORD-22, DRF-ORD-23, DRF-ORD-29, DRF-ORD-30, DRF-ORD-31, DRS-ORD-2, DRS-ORD-3, DRS-ORD-5, DRS-ORD-8, DRR-ORD-1, DRR-ORD-2, DRR-ORD-7, DRA-ORD-2). In DRF-ORD-22 and DRF-ORD-23 the other platforms' order schemas are absent from their complete lists, so those two rows are `varies`, not Shopify's shape taken as the class's.
- Extract rows of this record's identifiers: 1,681 (`domain_extract.py --show money --part-name OMM`, Order's share). 83 are cited here (after the review, seven more: Shopify's four state fields in DRF-ORD-20, Salla's `payment_actions`, and Zid's reseller flag and metadata in DRF-ORD-32; and three fewer: Zid's enum values `pending`, `paid` and `refunded`, since DRS-ORD-1, DRS-ORD-4 and DRS-ORD-6 now cite Zid's `payment_status`); 1,598 stay in `extract/` at their keys (the grain: fields of kind relation, money or state, and value fields a rule, state or actor row names).

## Readings, for the review

- **Root types:** Shopify `Order`; Salla `OrderDetails` (the component `GET /orders/{order_id}` answers with; the same document also holds a component `Order`, not cited); Zid `DefaultOrderSerializer`; WooCommerce the orders controller's item schema. Basis `role`, meanings `same`.
- **The basis names its holders per group** (re-based on 14 December, after the tools' fix `8b1f9a0f`). A platform is in a `declared meaning` group only where its own description is in the row's evidence (its extract row's, or a verbatim phrase of its statement). Otherwise it is in a `role` group. No `meanings` changed in the re-basing.
- **`declared meaning` groups:** DRF-ORD-1, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 18, 19 and 21 name every holder in one group. Their meanings:
  - `same`: DRF-ORD-1 (total: "This includes taxes and discounts", "Final order total amount", "Raw order total value", "Grand total, including tax"), DRF-ORD-5, DRF-ORD-6, DRF-ORD-8, DRF-ORD-10, DRF-ORD-12, DRF-ORD-13, DRF-ORD-14.
  - `differ`: DRF-ORD-3 (Shopify's subtotal is after discounts; Salla's is "before additional charges and adjustments"), DRF-ORD-7 (Shopify's fees are duties and import fees, Salla's the cash on delivery fee, WooCommerce's any fee line), DRF-ORD-9 (Shopify's outstanding amount can be negative, in the buyer's favour; Salla's is the remaining amount to be paid), DRF-ORD-21 (paid in full from amounts received, from a remaining amount, or from status and total).
  - `differ` since the review: DRF-ORD-18 (Shopify's is a relation to the platform's own transaction records; Salla's, Zid's and WooCommerce's are a reference to the payment at its provider, whose Shopify counterpart would be on the transaction, not the order); DRF-ORD-19 (Salla's `payment_actions`, "Payment-related actions and payment state associated with the order.", held since the review, is an object, not an enum).
  - `conflict`: DRF-ORD-4. Shopify's own description of `totalShippingPriceSet` is "The total shipping costs returned to the customer", while its deprecated `totalShippingPrice` is "The total shipping amount before discounts and returns", and Salla and WooCommerce describe the shipping charged.
- **Mixed groups:**
  - DRF-ORD-16 is `declared meaning: salla, zid, woocommerce; role: shopify`, meanings `same`, since the review: Shopify's field lists gateway names, and a gateway is not a payment method (the reading DR-EXT-2 makes of WooCommerce's gateway id), so Shopify joins by role.
  - DRF-ORD-20 is `declared meaning: salla, zid, woocommerce; role: shopify`, meanings `differ`, since the review. Shopify has no single status field; it holds the order's state in separate fields (closed, canceled, fulfillment and return). Its cell was absent from the schema before.
- **Zid's `payment_status` description,** "Current payment status of the order. Common values: - pending - paid - failed - refunded", now counts in every row that rests on it (since the review): DRS-ORD-1, DRS-ORD-4 and DRS-ORD-6 cite the field with its description, and DRS-ORD-9 already did.
  - DRS-ORD-1 is `declared meaning: shopify, salla, zid, woocommerce`, meanings `same`. Shopify: "Orders have this status when the payment provider needs time to complete the payment, or when manual payment methods are being used". Salla's order status is labelled "بإنتظار الدفع" (awaiting payment) in its invoice settings. WooCommerce's is "Pending payment". That all four describe a payment not yet completed is a reading, for the review.
  - DRS-ORD-4 (`declared meaning: shopify, zid`) and DRS-ORD-6 (`declared meaning: shopify, zid, woocommerce`), meanings `same`, now compute established.
  - DRS-ORD-6: Salla's order status list was looked at. It holds مسترجع (slug `restored`) and قيد الإسترجاع (`restoring`). The labels name a returned order; no description held says the payment is refunded, so Salla's cell stays not held. A capture of Salla's own description of `restored` would settle it.
- **`role` groups only:** DRF-ORD-17 (Zid's split payments carry no description), DRF-ORD-26 (`differ`: Salla's is a bank account record with IBAN and certificates; Zid's a bank name string on a bank transfer), DRF-ORD-27 (Zid's slip is described only as "if order payment method is a banck transfer"), DRS-ORD-7 (only Shopify describes its value), DRS-ORD-9 (`conflict`: Zid's description of `payment_status` lists `failed` among its common values, its enum doesn't), DRA-ORD-1 (Shopify's "manually marked as paid" and Zid's "Manage Payment Status" don't declare the same action). Zid's `orders.manage.payment.status` is written here only; DRA-EXT-13 no longer cites it.
- **Absent cells,** each against its complete list: `payment_status` in WooCommerce's REST controllers (DRF-ORD-19); `merchant_of_record` and `business_entity` in Salla's, Zid's and WooCommerce's lists (DRF-ORD-22, DRF-ORD-23). Since the review, Salla's DRF-ORD-19 and Shopify's DRF-ORD-20 are held under other names (above). WooCommerce keeps payment within the order's status (DRS-ORD-1, DRS-ORD-6); Salla holds it under the order's payment actions (DRF-ORD-19) and in its order status awaiting payment (DRS-ORD-1).
- **Where items that sound alike are not the same:** Zid's marketplace commission (DRF-ORD-24) is "deducted by the marketplace", a party other than the platform, and isn't the platform's fee on the merchant's sales. Zid's credit notes (DRF-ORD-11) are documents issued on the order; they are not paired with the refunds of DRF-ORD-10.

## The coordinator's questions

**Question 2, the merchant of record.**
- Shopify names it on the order: `Order.merchantOfRecordApp` (DRF-ORD-22), an app, "responsible for tax collection and remittance" (DRA-ORD-2). It also names the business entity responsible for the order, `Order.merchantBusinessEntity` (DRF-ORD-23), which DR-STO-1 holds.
- Salla's, Zid's and WooCommerce's order schemas name neither, at their commits (the absent cells of DRF-ORD-22 and DRF-ORD-23).
- Salla states a partner area, "payments and selling on behalf (MoR)", for merchants selling in a target market abroad (DRA-MKS-1). It is stated on a partners' page, not on the order.
- Zid's order states two cases where the order passes through another party: an order placed as part of a reseller transaction, with reseller metadata (DRF-ORD-32), and an order that came through a marketplace (DRF-ORD-25), whose commission the marketplace deducts (DRF-ORD-24, DRR-ORD-5). Neither field names a merchant of record.
- Shopify's terms state that the merchant is "the seller or merchant of record for all sales through the Services", and that Shopify is not (DRR-ORD-7). Its markets page states that "most merchants act as their own merchant of record", unless another party such as Global-e is hired. So Shopify's own sources state two values for the same item, and DRR-ORD-7 is `disputed`, within Shopify.
- The condition under which it is someone other than the store, as Shopify states it: the merchant uses Managed Markets, and Global-e becomes the merchant of record (DRA-MKS-1, with its plan, payments and country gates in DRT-MKS-1). Shopify's order field (DRF-ORD-22) is nullable and says only that an app acts as merchant of record; no row joins that field to Managed Markets.
- BigCommerce's and WooCommerce's statements read in the added pass state nothing on an order's merchant of record. One WooCommerce statement names the company a merchant contracts with for its payments by country of residence, but it has no `cite_key` (below).
- Rows whose status is open: DRA-ORD-2, DRF-ORD-24, DRF-ORD-25, DRF-ORD-32. DRA-MKS-1 is `varies` since the added pass.

**Question 4, payouts, as far as the order reaches.** The order names no payout. It names the payment method (DRF-ORD-16), the transactions (DRF-ORD-18), and on Salla and Zid a bank account or bank for a bank transfer (DRF-ORD-26). A marketplace's commission is deducted on Zid's marketplace orders (DRF-ORD-24, DRR-ORD-5). Where payouts are paid to, and on what schedule, is not answered by these rows.

## What BigCommerce's and WooCommerce's cells reflect

- The first run read no BigCommerce statement and 4 of WooCommerce's. The added pass (part OMX-b) read every statement of `select/money-OMM-statements.tsv` selected by rule (b′): 269 in all, BigCommerce 30, WooCommerce 101 and Shopify 138. They serve this record, DR-STO-1 and DR-MKS-1 together.
- What the pass did with them, across the three records (a statement is counted once, by what it did first):
  - BigCommerce, 30: 5 filled a cell (2 here, 1 in DR-MKS-1, and 2 in DR-EXT-1 and DR-EXT-3, whose items are that part's), 2 added rows (DR-MKS-1), 23 left.
  - WooCommerce, 101: 1 filled a cell (DR-STO-1), 4 added rows (1 here, 3 in DR-STO-1), 96 left.
  - Shopify, 138: 7 filled a cell (DR-STO-1, DR-MKS-1), 32 added rows (in this record, DR-STO-1 and DR-MKS-1, and, where the item is EXT's, 7 in DR-EXT-1 to DR-EXT-3: the finance app topics, the platform's checkout, and the 60 days of orders an app reads), 99 left. A statement cited under two capabilities is two rows of the file, and is counted twice.
- In this record: BigCommerce's order names its transactions on its orders API page (DRF-ORD-18) and its status-updated topic names the status Awaiting Payment (DRS-ORD-1). WooCommerce's bank transfer gateway puts the order on hold (DRR-ORD-6).
- What BigCommerce's order holds beyond these, its fields and amounts, is still not held: its statements name the orders API's areas, not its fields, and no BigCommerce order schema is in the selection. A `not held` in BigCommerce's cells of the amount fields says that, not that the platform lacks them. WooCommerce's cells come from its order schema, read in the first run.
- Left: the statements on checkout settings and pages, order storage (HPOS) and its options, the order post type's capabilities (WooCommerce's 17 `capability: …` statements gate all of the order's editing, not its money), the order statuses without a money meaning (Processing, Completed, Draft), and webhook topics already held in DR-EXT-1.

## The added pass: readings, for the review

- **DRF-ORD-18**, BigCommerce `role`: its orders API page says it can "Retrieve order transactions" (`BC-C-018/where/BC-S-0104`). Whether those are the platform's own transaction records or a provider's reference isn't stated; `meanings` stays `differ`.
- **DRS-ORD-1**, BigCommerce `role`: the status Awaiting Payment is named only as an example in the description of the topic `store/order/statusUpdated` (`BC-C-018/boundary/BC-S-0108`), with no description of its own. `meanings` stays `same`, and the row stays established on the other four.
- **DRR-ORD-6**, `role: shopify, woocommerce`, `differ`: Shopify marks orders with manual payments unpaid (`SH-C-079/boundary/SH-S-0386`); WooCommerce's bank transfer gateway gives the order the status on hold, through the filter `woocommerce_bacs_process_payment_order_status` (`WC-C-002/boundary/WC-S-5004`). That both show an order not yet paid is a reading. Shopify's schema puts orders using manual payment methods in `PENDING` (DRS-ORD-1); its help says unpaid. The two are a display label and an enum value, so they are not written as a conflict.
- **DRR-ORD-7**, Shopify alone, `conflict`: its terms (`SH-C-047/responsible/SH-S-0011`, `SH-S-0013`, and `SH-C-054/responsible/SH-S-0012` for what the role covers) state the merchant is merchant of record "for all sales through the Services"; its markets page (`SH-C-106/responsible/SH-S-7275`) states "most merchants", unless another party is hired. Managed Markets, where Global-e becomes merchant of record, is DR-MKS-1's (DRA-MKS-1).
- **Statements with no `cite_key`, not cited:**
  - `WC-C-006/responsible/WC-S-0459`, "If you reside outside of the Designated Countries: WooCommerce, Inc.": who a merchant contracts with for WooPayments. It would sit beside BigCommerce's contracting entity (DRF-STO-9).
  - `SH-C-110/responsible/SH-S-0127` and `SH-S-0128`: the Managed Markets terms are with Global-e, "the merchant of record service provider", and Shopify is not a party to them.
- **Left to PAY:** `SH-C-068/decides/SH-S-0332` (a review can bring payout holds, reserves or payout delays) is a condition on payouts, PAY's record; it is also in PAY's statements.

## Records proposed

- **The credit note** (Zid): `GET /v1/managers/store/orders/{order-id}/credit-notes` lists credit notes, each with its own id, invoice number, issue reason, payment status and amounts. This run holds it only as the order's relation, DRF-ORD-11.
- **The payment method on the order** may need its own record, or a place in PAY's or EXT's: Zid's `DefaultOrderPaymentMethodSerializer.code` enumerates 44 methods, among them the platform's own (`zidpay`), outside providers (`moyasar`, `tap`, `tabby`), bank transfer and cash on delivery in two forms each (`bank_transfer`, `zid_bank_transfer`, `cod`, `zid_cod`), and marketplaces' prepaid orders (`prepaid_amazon`, `prepaid_trendyol`). That list would show each payment route the order can take (question 1). DRF-ORD-16 holds only the field.

## Notes for the coordinator

- The statement `ZD-C-028/boundary/ZD-S-0725` (DRR-ORD-4) is on Zid's webhooks page, beside the topic `order.payment_status.update`. The topic is EXT's; only the rule on the status values is written here.
- `Order.canMarkAsPaid` is cited twice: by the rule DRR-ORD-1 and by the actor DRA-ORD-1. `Order.merchantOfRecordApp` is cited by DRF-ORD-22 and DRA-ORD-2. All are in this part.
