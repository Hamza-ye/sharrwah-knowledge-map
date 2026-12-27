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
- **`role` groups only:** DRF-ORD-17 (Zid's split payments carry no description), DRF-ORD-26 (`differ`: Salla's is a bank account record with IBAN and certificates; Zid's a bank name string on a bank transfer), DRF-ORD-27 (Zid's slip is described only as "if order payment method is a banck transfer"), DRS-ORD-7 (only Shopify describes its value), DRS-ORD-9 (`conflict`: Zid's description of `payment_status` lists `failed` among its common values, its enum doesn't), DRA-ORD-1 (since the whole review, Shopify's staff permission `MARK_ORDERS_AS_PAID` beside Zid's `orders.manage.payment.status`: two permission labels, joined by their place in the flow). Both permissions are written here only; DR-EXT-3 holds neither.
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

# Part ORD-A (the order's run, `ord`): the order beyond its money

This pass adds to the rows above, which it does not change: the order's lines, parties, addresses, channel and number, its statuses beyond payment, its changes after placement, its risk, history and assignment, cash on delivery's own fields on the order, and the order's events that DR-EXT-1 does not hold. Money's rows (DRF-ORD-1 to DRF-ORD-32, DRS-ORD-1 to DRS-ORD-9, DRR-ORD-1 to DRR-ORD-7, DRT-ORD-1, DRA-ORD-1, DRA-ORD-2) are pointed to, not written again.

## Identifiers used (select/ord.tsv, part ORD-A, record DR-ORD-1)

- Shopify: `Order`, `OrderDisplayFulfillmentStatus`, `OrderCancelReason`, `OrderCancellation`, `OrderReturnStatus`, `OrderRiskSummary` (one hop: `OrderRiskAssessment`), `CalculatedOrder`, `OrderDisplayRequestedEditStatus` (admin-graphql-schema 2026-10); the deliveries orders/updated, orders/cancelled, orders/edited, orders/delete, orders/risk_assessment_changed; the CLI topics orders/link_requested, orders/shopify_protect_eligibility_changed, requested_order_edit/created, declined and resolved.
- Salla: `GET /orders/{order_id}`, `POST /orders`, `PUT /orders/{order_id}`, `POST /orders/duplicate`, `POST /orders/{order_id}/status`, `GET /orders/statuses/{status_id}`, `POST /orders/statuses`, `GET /orders/{order_id}/histories`, `GET /orders/assignment/rules`, `GET /orders/assignment/{order_id}`, `GET /orders/items` (as the order's relation); `structures/salla/order-statuses/merchant@ar`; the Partners portal's topics order.cancelled, order.deleted, order.products.updated, order.shipping.address.updated, order.customer.updated, order.coupon.updated; the deliveries order.updated and order.status.updated.
- Zid: 067 (View Order), 062 (Change Order Status), the answer `GET hermod.zid.sa/v1/managers/store/orders/custom-statuses`, the webhooks page's order.status.update.
- WooCommerce: `WC_REST_Orders_Controller`, `WC_REST_Order_Notes_Controller`, `wc_get_order_statuses`, the topic-to-hook map's order.updated, order.deleted and order.restored; the settings code that WooCommerce's statements cite.
- BigCommerce: no field (its order pages hold only headings and currency fields); its selected statements, and the webhooks page's lines 592 and 594.
- Statements cited by this pass's rows on DR-ORD-1: SA-E-9f2dbcd3, SA-E-fa855993, SA-E-6a038d03, SA-E-a206a436, SA-E-d36ad310, SA-E-7648ac6d, SA-E-879a4a16, SA-E-012db6a3, SA-E-fbd30374, SA-E-bebd8868, SA-E-20e8a15d, SA-E-5085d422, SA-E-9445e479, SA-E-9125a793, SA-E-96139132, SA-E-e73f43a4, SA-E-3ab9c79c, SA-E-51816b06, ZD-C-080/where/ZD-S-0906, ZD-C-080/decides/ZD-S-1010, BC-C-018/boundary/BC-S-0107, BC-I-0166, BC-I-0168, SH-E-c48c60a1, SH-C-054/boundary/SH-S-5932, WC-C-013/boundary/WC-S-0863, WC-I-0324, and WooCommerce's settings statements WC-E-112487ab, WC-C-068/decides/WC-S-5401, WC-E-f9e0768e, WC-E-cc9ecc11, WC-E-2c0bf5d5, WC-E-7ac6bfc3 (cited at the lines that hold them, below).

## cap_ids (a reading)

The record row is money's and is not rewritten. This pass's rows on DR-ORD-1 serve, as I read them: CM-ORD-001 (DRF-ORD-33 to DRF-ORD-39), CM-ORD-002 (DRF-ORD-42, DRF-ORD-44, DRF-ORD-45, DRR-ORD-9, DRR-ORD-16, DRT-ORD-6, DRA-ORD-7, DRE-ORD-7, DRE-ORD-12), CM-ORD-003 (DRF-ORD-40, DRF-ORD-58, DRF-ORD-59, DRS-ORD-10 to DRS-ORD-41, DRE-ORD-2, DRT-ORD-8), CM-ORD-004 (DRF-ORD-43, DRF-ORD-46, DRR-ORD-13, DRR-ORD-17, DRT-ORD-5, DRT-ORD-7, DRA-ORD-5, DRA-ORD-6, DRA-ORD-9, DRE-ORD-3), CM-ORD-006 (DRF-ORD-47, DRR-ORD-14, DRE-ORD-11, DRX-ORD-1), CM-ORD-007 (DRF-ORD-52, DRT-ORD-14), CM-ORD-010 (DRT-ORD-2 to DRT-ORD-4), CM-ORD-011 (DRF-ORD-48), CM-ORD-012 (DRS-ORD-29, DRE-ORD-4 to DRE-ORD-6, DRQ-ORD-1 to DRQ-ORD-3), CM-ORD-013 (DRF-ORD-49 to DRF-ORD-51, DRE-ORD-15), CM-ORD-014 (DRF-ORD-57, DRT-ORD-13), CM-CHK-001 (DRF-ORD-53), CM-CHK-012 (DRF-ORD-54). The record row's cap_ids name none of CM-ORD-002, CM-ORD-004, CM-ORD-006, CM-ORD-007 and CM-ORD-010 to CM-ORD-014, nor CM-CHK-012: the coordinator may add them.

## Counts

- Rows added: 27 fields (DRF-ORD-33 to DRF-ORD-59), 32 states (DRS-ORD-10 to DRS-ORD-41), 15 events (DRE-ORD-1 to DRE-ORD-15), 10 rules (DRR-ORD-8 to DRR-ORD-17), 13 settings (DRT-ORD-2 to DRT-ORD-14), 7 actors (DRA-ORD-3 to DRA-ORD-9), 1 extension point (DRX-ORD-1), 4 qualities (DRQ-ORD-1 to DRQ-ORD-3, and a fourth since removed). No earlier row changed. What the review's corrections changed is under "Corrections after review", below.
- Class items Shopify alone holds in this pass, after the corrections: 28 (DRF-ORD-42, DRF-ORD-54, DRA-ORD-13, DRA-ORD-14; DRS-ORD-18, DRS-ORD-24 to DRS-ORD-27, DRS-ORD-31 to DRS-ORD-41; DRE-ORD-11 to DRE-ORD-14; DRR-ORD-8, DRR-ORD-10, DRR-ORD-11; DRX-ORD-1). They are Shopify's own enums and topics; no other platform's row is named from them.
- Extract rows: the part's extract holds 12,219 rows. By source (a reading), about 8,480 are the order's. This pass cites 130 of them; about 8,350 stay at their keys: Zid's List Orders (1,296 rows) and Change Order Status (475) repeat the serializer View Order holds; Shopify's 2,281 delivery rows are instances of orders the schema already describes; Salla's Order, OrderDetails and the create, update and duplicate operations repeat one component; customer, product, app and staff types one hop away are other hubs'; WooCommerce's currency list (164) is money's; the grain leaves value fields no rule, state, event or actor names (dates, URLs, weights, flags).

## Readings, for the review

- Root types: as money's (Shopify `Order`; Salla `OrderDetails`; Zid `DefaultOrderSerializer`; WooCommerce the orders controller's item schema).
- `declared meaning`, meanings `same`: DRF-ORD-34 (the customer), DRF-ORD-35 (the receiver: Salla's "Order receiver information", Zid's consignee, who "May differ from the customer"), DRF-ORD-37, DRF-ORD-38, DRF-ORD-45, DRF-ORD-48, DRF-ORD-53, DRA-ORD-5 (after review), DRA-ORD-8.
- Mixed groups, meanings `same`: DRF-ORD-33 (Salla's lines are a list operation of their own, joined by role; Zid's in role after review, below), DRF-ORD-36 (Salla's ship_to is in its update request only; its read schema holds no address), DRF-ORD-50 (Salla's histories and WooCommerce's order notes carry no description; Zid's in role after review), DRF-ORD-59, DRS-ORD-20, DRS-ORD-22, DRE-ORD-2, DRE-ORD-3, DRE-ORD-7, DRA-ORD-3 and DRA-ORD-4 (after review: BigCommerce's phrases name where an order is made, not who makes it, so BigCommerce is in role).
- `differ`: DRF-ORD-39 (a name with prefix and suffix, an integer, a code, a string), DRF-ORD-43 (after review: Zid's reason applies to marketplace orders only), DRF-ORD-44 (a flag against a count), DRF-ORD-47 (an assessment with a recommendation, a flag with reasons, a flag), DRF-ORD-49 (Shopify's note is the merchant's or the customer's; Zid's and WooCommerce's the customer's at checkout), DRF-ORD-51, DRF-ORD-52 (one staff member against a list of employees), DRF-ORD-58, DRS-ORD-11 (Salla's under review takes bank transfer and cash on delivery; WooCommerce's on hold is where a bank transfer is set by a filter, DRR-ORD-6), DRS-ORD-17 (Salla's completed is the parent of shipped, in delivery and delivered), DRS-ORD-21 (Shopify: some items returned), DRR-ORD-9, DRA-ORD-7 (Shopify's buyer requests an edit; Salla's buyer edits), DRE-ORD-4 (WooCommerce trashes, and restores, DRE-ORD-5).
- `role` only: DRS-ORD-12, DRS-ORD-15, DRS-ORD-16, DRE-ORD-1: the statuses carry labels, not descriptions, and are joined by their place in the order's flow.
- **Zid's View Order schema describes a draft order** (a reading, from its own descriptions): its serializer `DefaultOrderSerializer` describes itself as "Draft order object that has been created.", and some of its fields name the draft order (`products`, `histories`, `invoice_number`, and the product serializer's `quantity`). Where a row's join rested on one of those descriptions (DRF-ORD-33, DRF-ORD-50, DRF-ORD-61, DRF-ORD-96), Zid is in role and the row's `shape` says why. The other fields of the serializer used here describe themselves as the order's (`customer`, `consignee`, `shipping`, `source`, `code`, `tags`, `customer_note`, `inventory_address`), and their joins stand on those descriptions; that the serializer is the one Zid names for viewing a placed order is money's root-type reading for DR-ORD-1, not changed here.
- Salla's statuses are cited from the store's status list (`structures/salla/order-statuses/merchant@ar`), seen in an instance: in that store all 13 are type custom, each naming its original; shipped, delivering and delivered name completed as their parent; payment_pending is money's DRS-ORD-1.
- Zid's statuses: the change-status operation's enum (9 codes) and the store's custom-statuses answer, the same 9.
- Names alike, kept apart: Salla's closed (DRS-ORD-19) and Shopify's closed (DRS-ORD-18); Shopify's fulfilment status FULFILLED (DRS-ORD-33) and Salla's shipped or delivered (DRS-ORD-14, DRS-ORD-16).
- fired_by is written only where a source states the mover: DRS-ORD-13, DRS-ORD-15, DRS-ORD-18, DRS-ORD-39 to DRS-ORD-41.
- Where money's reading and this pass's meet: money's DRF-ORD-7 reads Salla's `amounts.cash_on_delivery` as the cash-on-delivery fee. Salla's create and update requests also carry an amount, `POST /orders post_order_request_body.payment.cash_on_delivery.amount` and `PUT /orders/{order_id} request.payment.cash_on_delivery.amount`, described only as "Cash on Delivery amount". Whether it is the fee or the amount to collect is not stated, so no second row is written. Salla's two invoice documents differ: one describes the invoice's cash-on-delivery amount as "Cash on delivery fees amount", the other as "Cash On Delivery Amount" under "Cash on delivery cost." (both cited in DRF-ORD-103).

## Where I looked before writing not held

- A receiver apart from the customer: WooCommerce's orders controller (its shipping address carries names only) and Shopify's Order (its shipping address carries the name) hold none.
- A billing address: Salla's OrderDetails and Order components and Zid's View Order and List Orders serializers hold none.
- A fraud flag: WooCommerce's orders controller holds none; WooPayments' blocking rule is DRR-ORD-14.
- BigCommerce: the order pages selected are held as headings (orders.md's currency fields only), so its cells rest on its statements.

## Records proposed

- The order status definition: Salla's `OrderStatuses` (id, type original or custom, parent, message, sort, is_active; created through `POST /orders/statuses`) and Zid's custom statuses (id, code, is_customizable, sub_statuses). DRF-ORD-58 and DRF-ORD-59 hold two of its fields.
- The order's history entry: Salla's `ListOrderHistories` (id, comment or activity, created_by), Zid's `DefaultOrderHistorySerializer`, WooCommerce's order note (a REST resource with id and author), Shopify's `Event`. DRF-ORD-50, DRF-ORD-51.
- The order edit session and the buyer's requested edit: Shopify's `CalculatedOrder` (its own id, the original order, the staged changes) and `RequestedOrderEdit`.
- The order tag: Zid's `OrderTagPresenter` (id, name, store, user, orders), listed by `GET /v1/managers/order/tags`.
- The automatic assignment rule: Salla's `OrderAutoAssignment` (id, user, rules), held here as the setting DRT-ORD-14.
- The risk assessment: Shopify's `OrderRiskAssessment` (provider, risk level, facts), DRX-ORD-1.
- The discount, tax and gift-card records (the run sheet's): Shopify's `DiscountAllocation`, `TaxLine`, `AppliedGiftCard`; WooCommerce's coupon and tax lines; Salla's and Zid's coupon objects. The line's DRF-ORD-64 and DRF-ORD-65 name them.

## For the coordinator: what the selection or the statements got wrong

- BC-I-0166 and BC-I-0168 cite the webhooks page's first lines, not their topics' rows; DRE-ORD-6 and DRE-ORD-15 cite lines 592 and 594.
- WooCommerce's settings statements (WC-E-112487ab, WC-E-f9e0768e, WC-E-cc9ecc11, WC-E-2c0bf5d5, WC-E-7ac6bfc3, WC-E-f3690d3b) cite only the setting's id line, so the statement's phrase is not in the cited value and the key names no function; the rows cite the lines holding the description and the id, under the function that holds them.
- WC-I-0324 cites the line registering checkout-draft; DRS-ORD-30 cites it under its function.
- The control-refund setting (SA-E-cb0032a9) is money's DRT-PAY-1; it is not written again.
- BigCommerce's store/order/statusUpdated is cited by DRE-ORD-2 (since the whole review: its description states a change of the order's status) and by the state DRS-ORD-1; DRE-EXT-2 no longer cites it.

## The run sheet's questions (ORD-A: 1, 2, 3, 6 and 7, as the order holds them)

**Question 1, what an order holds.**
- Lines: DRF-ORD-33, on all four platforms whose order schemas are held (Zid's described as the draft order's products); the line itself is DR-ORD-2.
- Parties: the customer DRF-ORD-34 (all four; a guest is Shopify's null customer, Zid's is_guest_customer, WooCommerce's 0); the receiver where not the customer DRF-ORD-35 (Salla, Zid); the staff it is assigned to DRF-ORD-52 (Shopify, Salla).
- Addresses: shipping DRF-ORD-36 (all four), billing DRF-ORD-37 (Shopify, WooCommerce).
- Channel DRF-ORD-38 (all four); number DRF-ORD-39 (all four, differing in form).
- Amounts: money's DRF-ORD-1 to DRF-ORD-31; tips DRF-ORD-54 (Shopify).
- Around it: the checkout it came from DRF-ORD-53 (Shopify, Salla), its history DRF-ORD-50, tags DRF-ORD-48, note DRF-ORD-49, risk DRF-ORD-47.
- Cardinality: the schemas state lists (lines, tags, history entries, Salla's assigned employees) and single objects (customer, addresses); nothing else on cardinality is stated.
- BigCommerce: its order pages selected hold only currency fields; its statement on the Orders V2 API names coupons, messages, products, shipping addresses, statuses, taxes and shipments as what the API manages (left, not a field).

**Question 2, states, moves and statuses.**
- The order's status beyond payment: DRS-ORD-10 to DRS-ORD-30 (Salla's 13, Zid's 9, WooCommerce's list and the Blocks checkout's draft, DRS-ORD-30). Shopify holds no single status: its `closed`, `cancelledAt`, `displayFulfillmentStatus` and `returnStatus` fields are money's DRF-ORD-20, and this part holds the time it closed (DRS-ORD-18), the fulfilment values DRS-ORD-31 to DRS-ORD-38 and the return values DRS-ORD-21, DRS-ORD-22, DRS-ORD-24 to DRS-ORD-27, and the buyer's requested edits DRS-ORD-39 to DRS-ORD-41 (field DRF-ORD-42). Salla's order also carries a shipping status (DRF-ORD-40). Zid's order carries two statuses: the internal one (money's DRF-ORD-20) and a user-facing one (DRF-ORD-107). Payment states are money's DRS-ORD-1 to DRS-ORD-9.
- Line item states: DR-ORD-2's notes. The fulfilment and return records are ORD-B's.
- Moves stated: placement to under review for bank transfer and cash on delivery, or completed where the store sets it (Salla, DRR-ORD-15, DRT-ORD-1); ready to in delivery by the shipping company (Zid, DRS-ORD-15, DRA-ORD-8), and ready never back to new once an integrated carrier ships it (Zid, DRR-ORD-12); a status moved by carriers as the shipment moves (Salla, DRT-ORD-10, DRA-ORD-8); awaiting payment to cancelled when the stock-holding time runs out (WooCommerce, DRR-ORD-13, DRA-ORD-9); a fraud-blocked payment leaves the order awaiting payment (WooCommerce, DRR-ORD-14); closed by the platform when all items are fulfilled or canceled and all transactions complete (Shopify, DRR-ORD-8, DRS-ORD-18); paid to processing (WooCommerce, money's DRR-ORD-3); the buyer's requested edit to resolved or declined by the merchant (Shopify, DRS-ORD-39 to DRS-ORD-41); out of cancelled or paused by reactivation, the state it moves to not stated (Zid, DRS-ORD-48). No other move is stated in these rows: an enum's order is not read as a sequence.
- Who moved it: Zid's history names the mover's type, Admin, Customer, System or Integration; Salla's names the user; WooCommerce's note names its author (DRF-ORD-51).
- Events: a status change DRE-ORD-2 (Salla, Zid, BigCommerce), cancelled DRE-ORD-3, deleted DRE-ORD-4, restored DRE-ORD-5, archived DRE-ORD-6, updated DRE-ORD-1 (Shopify, Salla, WooCommerce, BigCommerce), created DRE-EXT-1. Shopify holds no order-status topic among these; its fulfilment topics are ORD-B's.
- Who defines the statuses: Zid's order shows a user-facing status beside its internal one (DRF-ORD-107); Salla's are the platform's originals and the merchant's custom ones, nested under a parent (DRF-ORD-58, DRF-ORD-59); Zid's are predefined codes, its change-status operation accepts a custom code (DRR-ORD-12's cell), and its list marks which are customizable (DRF-ORD-58); WooCommerce's are a literal list to which the Blocks checkout adds its draft (DRS-ORD-30), passed through a filter by which an extension can add or change statuses (DRX-ORD-6); Shopify's are its own enums, and a store-defined status is not stated; BigCommerce: not stated in these rows.
- What a status carries: a message to the buyer (each Salla status's message, seen in the list; the channels DRT-ORD-8); stock (DRT-ORD-9, Salla; DRT-ORD-11, WooCommerce); downloads (DRT-CAT-1, WooCommerce: DR-CAT-1's, in WooCommerce's products settings); an invoice (DRR-ORD-31, Salla); refunds (money's DRT-PAY-1); the buyer's cancelling and editing (DRT-ORD-5, DRR-ORD-16); carriers' updates (DRT-ORD-10). Permissions: Salla's staff permissions name statuses (order_browse_status_wait_paid and others), and Zid's orders.manage.status and Shopify's EDIT_ORDERS gate changes; those rows are STO's.

**Question 3, changes after placement.**
- Editing: Shopify DRF-ORD-44, DRF-ORD-45, DRR-ORD-9, the buyer's requests DRA-ORD-7 and DRE-ORD-12, an app's edit of lines DRA-ORD-10; Salla's buyer edits once, while under review, within a window (DRR-ORD-16, DRT-ORD-6, DRA-ORD-7), and an app adds or changes items (DRA-ORD-10, events DRE-ORD-7 to DRE-ORD-10); Zid counts edits (DRF-ORD-44) and issues a credit or debit note on each change (DRR-ORD-32); WooCommerce flags whether the order can be edited (DRF-ORD-45). What an edit changes: Shopify's edit session stages added or removed lines (DRA-ORD-10), and the merchant can overwrite the customer's phone on a placed order through the automation app's Admin API action (DRA-ORD-14); what Salla's update request changes: not answered by these rows.
- Cancelling: the buyer (DRA-ORD-5: Salla, WooCommerce), the merchant (DRA-ORD-6: WooCommerce), the automation app (DRA-ORD-13: Shopify, an action that cancels an order and voids the authorization), the platform (DRA-ORD-9: WooCommerce); the reason DRF-ORD-43 (Shopify; Zid for a marketplace order, where it is required, DRR-ORD-36), the reasons offered DRT-ORD-7 (Salla), the window DRT-ORD-5, DRR-ORD-17, whether it can be cancelled DRF-ORD-46; the event DRE-ORD-3; Zid's credit note on cancelling DRR-ORD-32.
- Archiving and unarchiving: Shopify's automation app (DRA-ORD-13); BigCommerce's archived event (DRE-ORD-6).
- Splitting or merging an order: not stated by any record or statement this part read. A fulfilment's split is ORD-B's.
- Who may: the staff permissions are STO's and the app scopes EXT-B's; the rows name them where a source states one.

**Question 6, rules and bounds.**
- Numbering: DRR-ORD-10, DRF-ORD-39; drafts DRR-ORD-29; invoices DRF-ORD-96.
- Limits: the note's length DRR-ORD-11; orders accepted per day, the hours, and cash-on-delivery orders per customer (DRT-ORD-2 to DRT-ORD-4).
- Keeping: WooCommerce trashes unpaid pending, failed and cancelled orders after a set time (DRQ-ORD-1 to DRQ-ORD-3) and restores from the trash (DRE-ORD-5); Salla keeps deleted orders in a list (DRS-ORD-29); Shopify purges inactive drafts after a year (DRQ-ORD-5); an app reads 60 days of orders by default (EXT's DRR-EXT-18).
- Required fields: a cancellation reason for a marketplace order (Zid, DRR-ORD-36); Salla's create request's conditional required fields: not answered by these rows.

**Question 7, cash on delivery, as the order holds it.**
- Whether it is offered: Salla's order carries it (DRF-ORD-55: true in one delivery, false in one store's answer, and a pickup branch's own availability and cost), and states it unavailable for an order without shipping data (DRR-ORD-35); Shopify names it only among gateway names (money's DRF-ORD-16); Zid's manual orders list cod among their payment methods in a plan policy (DR-CFG's: order_management_new_order.payment_methods).
- The amount to collect: not stated as such on the order; money's fee DRF-ORD-7, and the request amount above.
- Confirmation: Zid's cod_confirmed (DRF-ORD-56); Salla places a cash-on-delivery order under review (DRR-ORD-15, DRS-ORD-11), or completed where the store sets it (money's DRT-ORD-1).
- Limits: DRT-ORD-4. The fee on the invoice: DRF-ORD-103.
- Who collects it: not stated, on the order or (DR-ORD-5, DR-ORD-10) on the shipment and carrier records.
- How collected money is remitted and settled: money's DRR-PAY-9, DRR-PAY-10, DRR-PAY-11, DRR-PAY-25, DRR-PAY-42 and DRF-PAY-60.
- Events marking the steps: not stated beyond the status change (DRE-ORD-2) and the payment events (DRE-EXT-2).

**Rows by question whose status computes as open** (the merge computes status; these are the ones that would close by capture):
- Question 1, rows whose status is open: DRF-ORD-50, DRF-ORD-54. DRF-ORD-33 is established since 27 December, when the Salla-or-Zid guard was removed (briefs/DR-domain-design.md, section 15); its Salla and Zid cells, both in role, are read again in the migration.
- Question 2, rows whose status is open: DRS-ORD-10, DRS-ORD-13, DRS-ORD-14, DRS-ORD-18, DRS-ORD-19, DRS-ORD-22, DRS-ORD-23, DRS-ORD-24, DRS-ORD-25, DRS-ORD-26, DRS-ORD-27, DRS-ORD-28, DRS-ORD-29, DRS-ORD-30, DRS-ORD-31, DRS-ORD-32, DRS-ORD-33, DRS-ORD-34, DRS-ORD-35, DRS-ORD-36, DRS-ORD-37, DRS-ORD-38, DRS-ORD-39, DRS-ORD-40, DRS-ORD-41, DRS-ORD-48, DRF-ORD-40, DRF-ORD-42, DRF-ORD-59, DRF-ORD-107, DRX-ORD-6, DRE-ORD-3, DRE-ORD-5, DRE-ORD-6, DRR-ORD-8, DRR-ORD-12, DRR-ORD-13, DRR-ORD-14, DRR-ORD-15, DRT-ORD-5, DRT-ORD-8, DRT-ORD-9, DRT-ORD-10, DRT-ORD-11, DRA-ORD-9.
- Question 3, rows whose status is open: DRF-ORD-46, DRR-ORD-16, DRR-ORD-17, DRR-ORD-36, DRT-ORD-5, DRT-ORD-6, DRT-ORD-7, DRA-ORD-6, DRA-ORD-9, DRA-ORD-13, DRA-ORD-14, DRE-ORD-3, DRE-ORD-7, DRE-ORD-8, DRE-ORD-9, DRE-ORD-10, DRE-ORD-12.
- Question 6, rows whose status is open: DRR-ORD-10, DRR-ORD-11, DRR-ORD-36, DRT-ORD-2, DRT-ORD-3, DRT-ORD-4, DRS-ORD-29, DRE-ORD-5.
- Question 7, rows whose status is open: DRF-ORD-55, DRF-ORD-56, DRR-ORD-15, DRR-ORD-35, DRT-ORD-4.

## Corrections after review (`review/ord.tsv`, `review/ord-corrections.tsv`)

- **Bases the descriptions now support:** DRA-ORD-5 (`declared meaning: salla, woocommerce`, now established), DRF-ORD-51 (`declared meaning: zid, woocommerce; role: salla`), DRF-ORD-52 (`declared meaning: shopify, salla`; Salla's assigned-employees list is now cited by its operation, whose description says what it returns).
- **Zid's View Order describes a draft order:** DRF-ORD-33 and DRF-ORD-50 move Zid to role, with the reason in `shape`; see "Readings". DRF-ORD-50 stays open. DRF-ORD-33 is established since 27 December, when the Salla-or-Zid guard was removed (briefs/DR-domain-design.md, section 15).
- **Items written twice, removed from this part:** the row of the order's aggregated return status (Shopify's `Order.returnStatus`, Shopify alone) is removed; DRF-ORD-40 keeps Salla's shipping status only; DRS-ORD-20 keeps Salla, Zid and WooCommerce, and DRS-ORD-18 keeps `Order.closedAt`. Shopify's `Order.displayFulfillmentStatus`, `Order.returnStatus`, `Order.cancelledAt` and `Order.closed` are money's DRF-ORD-20. DRR-ORD-8 still quotes `Order.closed`'s description, as the rule it states, not as a second field. The quality of how far back an app reads orders is removed: it is EXT's DRR-EXT-18.
- **Actors:** DRA-ORD-3 and DRA-ORD-4 move BigCommerce to role (now open). DRA-ORD-6 is WooCommerce's alone; Shopify's automation action moves to DRA-ORD-13, the automation app's actions on orders (cancel, archive, unarchive, add or remove tags, replace the note), which also holds the tasks the review found uncited. DRA-ORD-14: the merchant overwrites the customer's phone on a placed order.
- **Added:** DRF-ORD-107 (Zid's user-facing status), DRS-ORD-48 (Zid's reactivation), DRX-ORD-6 (WooCommerce's status filter), DRR-ORD-35 (Salla: cash on delivery unavailable without shipping data), DRR-ORD-36 (Zid: a marketplace order's cancellation reason is required), and Zid's cell on DRF-ORD-43.
- **Cash on delivery:** DRF-ORD-55 now holds Salla's false availability with its message, and the pickup branch's own availability and cost; who collects is not stated on any record.
- **Answers:** question 2 names the one move Zid states and WooCommerce's filter; question 3 and question 6 no longer summarise items left at their keys.

## Sweep, 14 December

A sweep of three kinds of gap (`review/sweep-a.tsv` lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies `check_domain.py`'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- Absent from a complete list: WooCommerce DRF-ORD-8 (`amount_received`), DRF-ORD-13 (`store_currency`), DRF-ORD-14 (`exchange_rate`), DRF-ORD-35 (`receiver`), DRF-ORD-48 (`order_tags`), DRF-ORD-53 (`cart_token`; its `cart_hash` is a check on the items); Shopify DRF-ORD-14 (`Order.exchangeRate`) and DRF-ORD-35 (`Order.receiver`); Salla DRF-ORD-37 (`billing_address`) and DRF-ORD-45 (`is_editable`). Each moved from established to varies. Reading for the review: the shipping address's name (DRF-ORD-36) is not read as a receiver on Shopify and WooCommerce.
- Filled: DRF-ORD-13 Salla `OrderDetails.exchange_rate.base_currency`, `role` (read as the store's own currency); DRS-ORD-4 Salla `POST /orders` payment.status `paid` and WooCommerce `date_paid`, both `role` (as DRS-ORD-18 holds closed by a date). DRS-ORD-6 Salla stays `not held`: the list names refunded only for transactions, and restored is a return (DRS-ORD-21).
- The WooCommerce absences, this run's and the earlier DRF-ORD-19, DRF-ORD-22 and DRF-ORD-23, were checked against the `src/` REST controllers (v4 order schemas among them), which the coordinator rules outside the REST controllers list: none holds these items, so the absences stand on a list ruled incomplete for the WC REST API.
- Label rule: DRF-ORD-39 Salla, DRS-ORD-6 and DRS-ORD-20 WooCommerce move to `role`; DRS-ORD-20 moves to inferred.
- Statements read and left: the WooCommerce trash options (DRQ-ORD-1 to DRQ-ORD-3 already hold them) and `woocommerce_terms_page_id` (a name only).

## Corrections after the whole review (`review/whole.tsv`, `review/whole-corrections.tsv`)

- **The download-access setting removed from this record.** WooCommerce's `woocommerce_downloads_grant_access_after_payment` was written twice, here and in DR-CAT-1; it is kept as DRT-CAT-1, among the product's digital goods settings in WooCommerce's products settings section, and the order-status answer points there.
- **DRA-ORD-1** holds the two platforms' staff permissions: Shopify's `MARK_ORDERS_AS_PAID` (moved from DR-EXT-3, whose marking-paid row is removed) beside Zid's `orders.manage.payment.status`; `role: shopify, zid`, `same` (a reading: two labels, no description). `Order.canMarkAsPaid` left the actor row: it is a field stating whether an order can be marked paid, and stays in the rule DRR-ORD-1.
- **DRE-ORD-2** now holds BigCommerce's `store/order/statusUpdated`, whose own description ("Fires only if the order status has changed") states a change of the order's status: `declared meaning: zid, bigcommerce; role: salla`, `same`. The key moved from money's DRE-EXT-2, which now leaves BigCommerce `not held`. What the move changes: DRE-ORD-2 gains a described holder beside Zid; DRE-EXT-2 loses a role holder and keeps its other platforms.
- **DRE-ORD-1** now holds BigCommerce's `store/order/updated`, "Fires when an already created order is updated." (088-docs.bigcommerce.com L591): a change to a placed order, by role beside the others. It is the row that holds BigCommerce's change of a placed order; no row holds the Orders V2 update operation itself, whose reference page is not among the held pages.
- **DRS-ORD-4, DRS-ORD-6, DRS-ORD-1:** Zid's `payment_status` description names `pending`, `paid` and `refunded` only as a list of values, so Zid joins by `role`. DRS-ORD-4 and DRS-ORD-6, with no other described holder beside Shopify, are `role` throughout; DRS-ORD-1 keeps `declared meaning: shopify, salla, woocommerce`. The reading under "Readings, for the review" that counts Zid's description in these rows is superseded.
- **cap_ids:** the record now names the capabilities this file says its rows serve: CM-ORD-002, CM-ORD-004, CM-ORD-006, CM-ORD-007, CM-ORD-010 to CM-ORD-014 and CM-CHK-012, each among ORD-A's (`select/ord-parts.tsv`).


## Capabilities added after Q3's rescoring (`studies/class-model/q3/domain-rescore.md`)

- `CM-TAX-001`: held by DRF-ORD-5 (Q3 rows TAX-01).
- `CM-PAY-020`: held by DRF-ORD-17 (Q3 rows pay PAY-10).
- `CM-PAY-016`: held by DRR-ORD-6 (Q3 rows pay PAY-80).
