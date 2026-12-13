# DR-PAY-1: the payment transaction and its kinds

## Identifiers used

- Shopify, Admin GraphQL 2026-10: `OrderTransaction`, `Refund` and `TenderTransaction`, each with one hop: `OrderTransactionKind`, `OrderTransactionStatus`, `OrderAdjustment`, `RefundLineItem` and `RefundShippingLine`.
- Salla, Merchant API: `GET /transactions`, `GET /transactions/{transaction_id}` and `PUT /transactions/{transaction_id}`, and the answer `GET api.salla.dev/admin/v2/transactions` (the public demo run of 9 October).
- Zid: the answer `GET hermod.zid.sa/v1/managers/store/zidpay/transactions`.
- WooCommerce 11.2.1: `WC_REST_Order_Refunds_Controller` and `WC_REST_Refunds_Controller`.
- BigCommerce: nothing was selected for this record.
- The statements each row cites are named by their keys in its evidence column.
- The tables `woocommerce_payment_tokens` and `woocommerce_payment_tokenmeta` were read and not used here (see the proposal below).

## cap_ids (a reading)

- CM-PAY-002: payments the platform processes. CM-PAY-020: the transactions list and its refund action. CM-RET-002: refunds, an amount returned to the buyer.
- Each capability is read from the name in `select/money-parts.tsv` and from the statements tagged with it.
- These PAY capabilities are served by no PAY record:
  - CM-PAY-001, CM-PAY-012, CM-PAY-013, CM-PAY-014 and CM-PAY-017, which concern payment methods, wallets and networks at checkout;
  - CM-PAY-011 and CM-PAY-019, the providers' connection and payment rules, kept by another part;
  - CM-PAY-016, the list of offline payment methods;
  - CM-PAY-021, point-of-sale payment;
  - CM-PAY-028, accounting links;
  - CM-PAY-032, payment links;
  - CM-PAY-008, CM-PAY-010, CM-PAY-018, CM-PAY-022 to CM-PAY-025, CM-PAY-027 and CM-PAY-033, which have no statement in this part's selection.

## The record's root types (a reading)

- Shopify: `OrderTransaction` is the root. Its kind (`OrderTransactionKind`) carries sale, authorization, capture, void, refund and the others. `Refund` groups an order's refund transactions with their lines. `TenderTransaction` is Shopify's second record of the same money, kept for reconciling actual money movement. All three are in the record's row.
- Salla: `Transaction` is the root. A refund, a void or a reversal is an action on it (`PUT /transactions/{transaction_id}`), and the payment's status then reads refunded or partially refunded.
- Zid: the ZidPay transaction, as the dashboard's answer shows it.
- WooCommerce: the order refund is the only record of this kind in the selection. The order's own payment fields belong to the order's record.

## Class items Shopify alone holds

12 rows: DRF-PAY-6, DRF-PAY-7, DRF-PAY-10, DRF-PAY-11, DRF-PAY-12, DRF-PAY-15, DRS-PAY-4, DRS-PAY-5, DRS-PAY-6, DRS-PAY-7, DRR-PAY-3 and DRR-PAY-6.

## Extract rows left at their keys

- 62 of the 840 extract rows that belong to this record's identifiers are cited in these rows.
- The other 778 stay in the extract with their keys: Shopify 382, Salla 196, Zid 33 and WooCommerce 167.
- Most of them are outside the grain: the hop into `Order`, `Location`, `Image` and `StaffMember`, the 47 values of `OrderTransactionErrorCode`, the card and customer fields, the tax and meta lines of a refund, and the Salla operations' response envelopes.
- A row was counted to this record by its type or its endpoint. The method is in the coordinator's hands to check.

## Readings

- DR-PAY-1 (role, differ): Shopify, Salla and Zid hold a payment transaction, but WooCommerce holds only the refund. Salla records a refund as the payment's status, Shopify as a transaction of its own kind.
- DRF-PAY-1, DRF-PAY-4, DRF-PAY-9 and DRS-PAY-3 (role, same): Shopify and Salla describe these items. Zid is seen only in an instance, so the row stays role.
- DRF-PAY-3 (role, same): Shopify's kind and Zid's type, Purchase seen. Zid is seen only in an instance.
- DRA-PAY-2 (role, same): Shopify and WooCommerce record the staff member or user who made the refund, and Salla and Zid give staff a permission to refund. The permissions are statements, which have no description the check can quote.
- DRT-PAY-3 (role, same): Shopify's manual setting is a statement and WooCommerce's flag is seen in an instance.
- DRR-PAY-1 (role, same): Salla and Zid each state the rule in a statement.
- DRR-PAY-2 (role, same): Zid states a 30-day limit. Salla's answer has a `within_refund_period` flag on the payment method, which names a refund period without stating it.
- DRF-PAY-2, DRF-PAY-13 and DRF-PAY-14 (declared meaning, same): Shopify's and WooCommerce's descriptions of the refund's amount and its lines.
- DRF-PAY-5 (declared meaning, same): Shopify's associated order, Salla's order id, and WooCommerce's parent order id on the refund.
- DRS-PAY-2 (declared meaning, same): Shopify's and Salla's pending.
- DRS-PAY-9 (declared meaning, differ): Salla's refunded and partially refunded are states of the payment, but Shopify's REFUND is a transaction of its own kind.

## Questions

- Questions 1, 4 and 5 are answered in the notes of DR-PAY-2, DR-PAY-3 and DR-PAY-4.
- For question 1, this record is the path's first step. A payment is recorded with its amount (DRF-PAY-1), status (DRF-PAY-4) and provider (DRF-PAY-9). A refund is recorded as a kind or a state (DRS-PAY-9), and needs enough balance to cover it (DRR-PAY-1).
- Open, on this first step: DRF-PAY-6, DRF-PAY-10, DRA-PAY-1, DRR-PAY-5 and DRR-PAY-7.

## What the evidence did not allow

- Salla's statement SA-E-cb0032a9 renders the setting's label from translations, but its cited source holds only the translation keys. So DRT-PAY-1 quotes the setting's id, `control-refund`.
- A statement has no description of its own that the check can quote. So a row whose holders state the same rule in statements can only be `role`, as DRR-PAY-1 is.

## Proposed record

- The buyer's saved payment method. WooCommerce stores it in its own table, `woocommerce_payment_tokens`, with a token id, the gateway, the user and a default flag, and `woocommerce_payment_tokenmeta` beside it. It is a payment item with its own identity, and it is not a transaction. Whether it belongs to the customer's hub or to the provider's connection is for the coordinator.
