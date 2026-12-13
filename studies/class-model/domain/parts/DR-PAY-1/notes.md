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

- 65 of the 840 extract rows that belong to this record's identifiers are cited in these rows (three Zid rows added after the review: DRF-PAY-69 to DRF-PAY-71).
- The other 775 stay in the extract with their keys: Shopify 382, Salla 196, Zid 30 and WooCommerce 167.
- Most of them are outside the grain: the hop into `Order`, `Location`, `Image` and `StaffMember`, the 47 values of `OrderTransactionErrorCode`, the card and customer fields, the tax and meta lines of a refund, and the Salla operations' response envelopes.
- A row was counted to this record by its type or its endpoint. The method is in the coordinator's hands to check.

## Readings

The basis names each holder's group (re-based on 13 December). `declared meaning` rests on each platform's own description, or on a verbatim phrase of its statement. A holder seen only in an instance is `role`. No `meanings` changed.

- DR-PAY-1 (role: shopify, salla, zid, woocommerce; differ):
  - Shopify, Salla and Zid hold a payment transaction, but WooCommerce holds only the refund.
  - Salla records a refund as the payment's status, Shopify as a transaction of its own kind.
  - Salla's `Transaction` and WooCommerce's refund schema have no description of their own, so the row stays role.
- DRF-PAY-1, DRF-PAY-4, DRF-PAY-9 and DRS-PAY-3 (declared meaning: shopify, salla; role: zid; same): Shopify and Salla describe these items, and Zid is seen only in an instance. DRS-PAY-3 reads Shopify's SUCCESS and Salla's paid as the same state of a payment.
- DRF-PAY-3 (role: shopify, zid; same): Shopify's kind and Zid's type, Purchase seen. Only Shopify describes it.
- DRA-PAY-2 and DRA-PAY-12 (split after the review: a refund that records who created it is not a permission that gates refunds):
  - DRA-PAY-2 (declared meaning: shopify, woocommerce; same): Shopify's refund names "The staff member who created the refund", WooCommerce's the user who created it. WooCommerce does not state that the user is staff.
  - DRA-PAY-12 (role: salla, zid; same): Salla's staff permission `order_refund_payment`, labeled order refund payment, and Zid's `refund.zidpay.transactions`, Refund transactions. A permission's label names it and declares no meaning to join on, as DR-EXT-3 reads its permission rows, so the join is by role. Salla's `order_refund_payment` is written here only; DRA-EXT-11 no longer cites it.
- DRF-PAY-69 to DRF-PAY-71 (Zid alone, seen in an instance): Zid's transaction names the deposit it is paid out in (`depositNumber`, Shopify's counterpart being on the balance movement, DRF-PAY-26), a refund status of its own, and a suspicion flag. All three were null or false on the one transaction seen.
- DRT-PAY-3 (role: shopify, woocommerce; same): Shopify's manual setting is a statement, but WooCommerce's flag is seen only in an instance.
- DRR-PAY-1 (declared meaning: salla, zid; same): both state that a refund needs enough balance in the merchant's account.
- DRR-PAY-2 (role: salla, zid; same): Zid states a 30-day limit. Salla's answer has a `within_refund_period` flag on the payment method, which names a refund period without stating it.
- DRF-PAY-2, DRF-PAY-13 and DRF-PAY-14 (declared meaning: shopify, woocommerce; same): their descriptions of the refund's amount and its lines.
- DRF-PAY-5 (declared meaning: shopify, salla, woocommerce; same): Shopify's associated order, Salla's order id, and WooCommerce's parent order id on the refund.
- DRS-PAY-2 (declared meaning: shopify, salla; same): pending.
- DRS-PAY-9 (declared meaning: shopify, salla; differ): Salla's refunded and partially refunded are states of the payment, but Shopify's REFUND is a transaction of its own kind.

## Questions

- Questions 1, 4 and 5 are answered in the notes of DR-PAY-2, DR-PAY-3 and DR-PAY-4.
- For question 1, this record is the path's first step.
  - A payment is recorded with its amount (DRF-PAY-1), status (DRF-PAY-4) and provider (DRF-PAY-9): Shopify and Salla describe these, and Zid is seen in an instance. No WooCommerce payment transaction is held; WooCommerce holds only the refund.
  - A refund is recorded as a kind (Shopify) or as the payment's state (Salla) (DRS-PAY-9).
  - Salla and Zid state that a refund needs enough balance to cover it (DRR-PAY-1). Shopify and WooCommerce hold nothing on it in these rows.
  - Zid's transaction names the deposit it is paid out in (DRF-PAY-69).
- Open, on this first step: DRF-PAY-6, DRF-PAY-10, DRF-PAY-69, DRA-PAY-1, DRR-PAY-5 and DRR-PAY-7.

## What the evidence did not allow

- Both limits of the first run are lifted by the tools' fix of 13 December.
  - Salla's SA-E-cb0032a9 is now cited through its translations, and DRT-PAY-1 quotes the setting's own description.
  - A statement's verbatim phrase now counts as its platform's description, so DRR-PAY-1 is `declared meaning`.

## What BigCommerce's and WooCommerce's cells reflect

- BigCommerce's and WooCommerce's cells in this record reflect the selection, not the platform. The selection took none of BigCommerce's 339 statements on the money capabilities and 4 of WooCommerce's 767 (`select/money-PAY-misses.tsv`, `money-OMM-misses.tsv`, `money-EXT-misses.tsv`).
- So a `not held` in their cells, and any answer below that these rows hold nothing of them, says what the rows hold, not what BigCommerce or WooCommerce hold. Their statements were not read in this correction; a separate pass may read them.

## Proposed record

- The buyer's saved payment method. WooCommerce stores it in its own table, `woocommerce_payment_tokens`, with a token id, the gateway, the user and a default flag, and `woocommerce_payment_tokenmeta` beside it. It is a payment item with its own identity, and it is not a transaction. Whether it belongs to the customer's hub or to the provider's connection is for the coordinator.
