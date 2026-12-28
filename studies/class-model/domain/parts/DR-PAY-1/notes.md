# DR-PAY-1: the payment transaction and its kinds

## Identifiers used

- Shopify, Admin GraphQL 2026-10: `OrderTransaction`, `Refund` and `TenderTransaction`, each with one hop: `OrderTransactionKind`, `OrderTransactionStatus`, `OrderAdjustment`, `RefundLineItem` and `RefundShippingLine`.
- Salla, Merchant API: `GET /transactions`, `GET /transactions/{transaction_id}` and `PUT /transactions/{transaction_id}`, and the answer `GET api.salla.dev/admin/v2/transactions` (the public demo run of 9 October).
- Zid: the answer `GET hermod.zid.sa/v1/managers/store/zidpay/transactions`.
- WooCommerce 11.2.1: `WC_REST_Order_Refunds_Controller` and `WC_REST_Refunds_Controller`.
- BigCommerce: nothing was selected for this record in the first run. The added pass (b′) cites its statements on the Transactions API and the Payments API, by key in each row's evidence.
- The statements each row cites are named by their keys in its evidence column.
- The tables `woocommerce_payment_tokens` and `woocommerce_payment_tokenmeta` were read and not used here (see the proposal below).

## cap_ids (a reading)

- CM-PAY-002: payments the platform processes. CM-PAY-020: the transactions list and its refund action. CM-RET-002: refunds, an amount returned to the buyer.
- CM-PAY-004 (added in the added pass): the processor the platform routes a payment to, and the platform's part beside it (DRA-PAY-13, DRA-PAY-14).
- Each capability is read from the name in [`select/money-parts.tsv`](../../select/money-parts.tsv) and from the statements tagged with it.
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

17 rows: DRF-PAY-6, DRF-PAY-7, DRF-PAY-10, DRF-PAY-11, DRF-PAY-12, DRF-PAY-15, DRS-PAY-4, DRS-PAY-5, DRS-PAY-6, DRS-PAY-7, DRR-PAY-3 and DRR-PAY-6; from the added pass, DRR-PAY-57, DRR-PAY-58, DRA-PAY-13 and DRA-PAY-14; and, from the corrections on DRR-PAY-1 (below), DRS-PAY-29.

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
- DRF-PAY-1, DRF-PAY-4 and DRF-PAY-9 (declared meaning: shopify, salla; role: zid; same): Shopify and Salla describe these items, and Zid is seen only in an instance. DRS-PAY-3 reads Shopify's SUCCESS and Salla's paid as the same state of a payment, by role since the whole review (below).
- DRF-PAY-3 (role: shopify, zid; same): Shopify's kind and Zid's type, Purchase seen. Only Shopify describes it.
- DRA-PAY-2 and DRA-PAY-12 (split after the review: a refund that records who created it is not a permission that gates refunds):
  - DRA-PAY-2 (declared meaning: shopify, woocommerce; same): Shopify's refund names "The staff member who created the refund", WooCommerce's the user who created it. WooCommerce does not state that the user is staff.
  - DRA-PAY-12 (role: salla, zid; same): Salla's staff permission `order_refund_payment`, labeled order refund payment, and Zid's `refund.zidpay.transactions`, Refund transactions. A permission's label names it and declares no meaning to join on, as DR-EXT-3 reads its permission rows, so the join is by role. Salla's `order_refund_payment` is written here only. Since the whole review the row also holds Shopify and Zid's second permission (below).
- DRF-PAY-69 to DRF-PAY-71 (Zid alone, seen in an instance): Zid's transaction names the deposit it is paid out in (`depositNumber`, Shopify's counterpart being on the balance movement, DRF-PAY-26), a refund status of its own, and a suspicion flag. All three were null or false on the one transaction seen.
- DRT-PAY-3 (role: shopify, woocommerce; same): Shopify's manual setting is a statement, but WooCommerce's flag is seen only in an instance.
- DRR-PAY-1 (declared meaning: salla, zid; same, until the corrections below rewrote the row: now declared meaning: salla, zid; role: shopify, woocommerce, bigcommerce; differ): Salla and Zid state that a refund needs enough balance in the merchant's account.
- DRR-PAY-2 (role: salla, zid; same): Zid states a 30-day limit. Salla's answer has a `within_refund_period` flag on the payment method, which names a refund period without stating it.
- DRF-PAY-2, DRF-PAY-13 and DRF-PAY-14 (declared meaning: shopify, woocommerce; same): their descriptions of the refund's amount and its lines.
- DRF-PAY-5 (declared meaning: shopify, salla, woocommerce; same): Shopify's associated order, Salla's order id, and WooCommerce's parent order id on the refund.
- DRS-PAY-2 (declared meaning: shopify, salla; same): pending.
- DRS-PAY-9 (declared meaning: shopify, salla; differ): Salla's refunded and partially refunded are states of the payment, but Shopify's REFUND is a transaction of its own kind.

## Readings of the added pass (b′)

The pass changed no other run's cell. It filled empty cells and revised `basis` and `meanings` to take the new holders in.

- DR-PAY-1 (role: shopify, salla, zid, woocommerce, bigcommerce; differ): BigCommerce's Transactions API creates transaction records for payments processed outside BigCommerce, so that capture, void and refund can be done on them. Whether the same record holds the payments BigCommerce's own Payments API takes is not stated in the statements read.
- DRF-PAY-9 (declared meaning: shopify, salla, bigcommerce; role: zid; same): BigCommerce stores the payment provider's ID on the transaction when it is created.
- DRT-PAY-3 (role: shopify, woocommerce, bigcommerce; same): BigCommerce's gateway configured for authorization only, captured later in the control panel or by the Capture API.
- DRA-PAY-1 (role: salla, bigcommerce; same): BigCommerce's API performs captures, refunds and voids. The scope that allows it is the authority record's (DR-EXT-3).
- DRA-PAY-12 (role: salla, zid, woocommerce; differ, changed in this pass from same): WooCommerce checks `edit_shop_orders`, the capability to edit orders, before it refunds line items. Salla's and Zid's permissions are for refunds alone, so the meanings differ.
- DRR-PAY-57, DRR-PAY-58, DRA-PAY-13 and DRA-PAY-14 (Shopify alone): the authorization period, the capture sent to the acquirer, Shopify routing each payment to a processor as the merchant's agent, and Shopify as a registered payment facilitator acting for the acquirer.
- DRR-PAY-59 (BigCommerce alone): a transaction recorded through the Transactions API names its provider only if the provider is configured, for the order's channel and currency, when it is created.
- DRQ-PAY-5 (BigCommerce): BigCommerce states its responsibility for payment data ends at the payment processor.
- Left, though the rows hold them: Shopify's manual capture statement (DRT-PAY-3 holds Shopify's cell), and Shopify's refund permission `REFUND_ORDERS`, then written in DR-EXT-3 (now in DRA-PAY-12, below). WooCommerce's refunded and partially refunded order statuses are the order's (DRS-ORD-6).

## Questions

- Questions 1, 4 and 5 are answered in the notes of DR-PAY-2, DR-PAY-3 and DR-PAY-4.
- For question 1, this record is the path's first step.
  - A payment is recorded with its amount (DRF-PAY-1), status (DRF-PAY-4) and provider (DRF-PAY-9): Shopify and Salla describe these, and Zid is seen in an instance. No WooCommerce payment transaction is held; WooCommerce holds only the refund.
  - A refund is recorded as a kind (Shopify) or as the payment's state (Salla) (DRS-PAY-9).
  - What happens to a refund the payments balance can't cover varies (DRR-PAY-1, rewritten in the corrections below). Salla and Zid state that the balance must be enough to refund. Shopify Payments issues the refund and covers the shortfall from the bank account or later payouts, by country; past a negative balance limit it holds the refund pending (DRS-PAY-29). WooPayments' balance can go negative on a refund, and with a negative balance a refund may not be possible. BigCommerce Payments refunds from its balance, and a refund fails for insufficient funds.
  - Zid's transaction names the deposit it is paid out in (DRF-PAY-69).
  - BigCommerce records payments taken outside it as transactions, with their provider (DR-PAY-1, DRF-PAY-9, DRR-PAY-59), and an app can capture, refund or void them (DRA-PAY-1).
  - Shopify routes each of its own payments to the processor most likely to authorize it, as the merchant's agent (DRA-PAY-13). A capture sends the transaction to the acquirer (DRR-PAY-58), and an authorization lapses after a period the provider sets (DRR-PAY-57). Shopify, BigCommerce and WooCommerce can capture later (DRT-PAY-3).
- Open, on this first step: DRF-PAY-6, DRF-PAY-10, DRF-PAY-69, DRR-PAY-57, DRR-PAY-58, DRR-PAY-59, DRA-PAY-13, DRA-PAY-14 and DRS-PAY-29.

## What the evidence did not allow

- Both limits of the first run are lifted by the tools' fix of 13 December.
  - Salla's SA-E-cb0032a9 is now cited through its translations, and DRT-PAY-1 quotes the setting's own description.
  - A statement's verbatim phrase now counts as its platform's description, so DRR-PAY-1 is `declared meaning`.

## What the added pass read and found

- The added pass read every (b′) statement of [`select/money-PAY-statements.tsv`](../../select/money-PAY-statements.tsv): 1,343 in all, BigCommerce 204, WooCommerce 512 and Shopify 627. Of them 34, 76 and 45 have no cite key and are not cited.
- Across DR-PAY-1 to DR-PAY-5 it cited 106 statements: 30 fill a cell of an existing row (24 rows), and 76 support the 39 rows it added. The other 1,237 were left: most concern payment methods, wallets, providers' lists, point of sale, cards, credit, bill pay, accounting apps, the providers' connection, the money events and the scopes, which belong to other records or to none of this run.
- A `not held` in a BigCommerce or WooCommerce cell now says that neither the extract rows nor the (b′) statements hold the item. It still says nothing of what those platforms hold beyond both.
- For this record:
  - BigCommerce: 7 statements cited, 4 in cells (DR-PAY-1, DRF-PAY-9, DRT-PAY-3, DRA-PAY-1) and 3 in new rows (DRR-PAY-59, DRQ-PAY-5). Its statements on refunds through the control panel or the Refunds API (BC-C-021/boundary/BC-S-0119) and on refunds against orders with settled payments (BC-C-021/boundary/BC-S-0120) have no cite key.
  - WooCommerce: 1 statement cited, in DRA-PAY-12. Its order refunds and refunds API statements (WC-C-071/boundary/WC-S-0669, WC-C-071/boundary/WC-S-0680) have no cite key; the record's cell already holds the refund schema.
  - Shopify: 8 statements cited, all in new rows (DRR-PAY-57, DRR-PAY-58, DRA-PAY-13, DRA-PAY-14).

## Proposed record

- The buyer's saved payment method. The added pass found it at the other two platforms' statements too: BigCommerce's Stored Instruments API, and Shopify's customer payment methods and payment mandates. WooCommerce stores it in its own table, `woocommerce_payment_tokens`, with a token id, the gateway, the user and a default flag, and `woocommerce_payment_tokenmeta` beside it. It is a payment item with its own identity, and it is not a transaction. Whether it belongs to the customer's hub or to the provider's connection is for the coordinator.

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- DRF-PAY-2, DRF-PAY-13 and DRF-PAY-14: Salla absent (`refunded_amount`, `refund_line_items`, `refund_shipping_lines`): the Merchant API holds no refund record. Established to varies.
- WooCommerce's cells of DRF-PAY-1, DRF-PAY-4, DRF-PAY-9, DRS-PAY-2 and DRS-PAY-3 stay `not held`: payment transactions are WooPayments', outside the REST controllers list.
- Label rule: Salla moves to `role` in DRF-PAY-1 and DRF-PAY-4, established to inferred.
- DRR-PAY-3: BigCommerce's refunds against orders with settled payments (BC-S-0120), `role` with Shopify; inferred now. DRA-PAY-17 (new): the merchant issues a refund in the control panel, the Refunds API or at the gateway (BC-S-0119). DRQ-PAY-7 (new quality): raw card data is handled on a separate PCI-compliant payments server (BC-S-0139).
- New row DRA-PAY-17 now has a Shopify holder; the merge computes its status.

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **DRA-PAY-12** is now the one row for refunding an order under a staff permission: Shopify's `REFUND_ORDERS` ("Refund to original payment") and Zid's `zidpay.request.refunds` ("Request a Refund", from the dashboard's store-permissions list) moved here from DR-EXT-3, whose refund row is removed. `role: shopify, salla, zid, woocommerce`, `differ`. Zid's cell cites two items from two of its own lists: `zidpay.request.refunds` (store-permissions, "Request a Refund") and `refund.zidpay.transactions` (docs.zid.sa's permission table, "Refund transactions"). No source states whether they are one permission or two; read as two (a reading), since their keys and labels differ, one requesting a refund and one refunding transactions.
- **DRS-PAY-3:** Salla's `paid` is described only as "Payment is paid.", which repeats the value's name. No other Salla description of the value is held, so Salla joins by `role`; with Shopify alone described, the row is `role: shopify, salla, zid`.
- **DRS-PAY-2** (the coordinator, after the whole review): Shopify's `PENDING` is described only as "The transaction is pending." and Salla's `pending` as "Payment is pending.", each repeating the value's name, as DRS-PAY-3's `paid` does. Neither is a description to join on, so the row is `role: shopify, salla`. The template's example in [`method/domain_merge.py`](../../../../../method/domain_merge.py) makes the same join, and is moved to `role` with it.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-PAY-016`: held by DRR-PAY-59 (Q3 rows pay PAY-80).

## Corrections after the reader's question (DRR-PAY-1)

A reader found DRR-PAY-1 misleading: it read "a refund needs enough balance to cover it" as the class's rule, from Salla and Zid alone, while Shopify's own help states a different rule. The row keeps its id and is rewritten from the platforms' own pages.

**The row's wording.** "what happens to a refund that the payments balance the platform runs can't cover". Each cell states that platform's answer.

**The cells.**
- Shopify (`payouts/refunds.md` L39, L41, L42, L52, L56 and `refunds-troubleshooting.md` L102, observed-sh at [`b22c71ed`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6)): where the Shopify Payments payout lacks sufficient funds for a return, the balance required is debited from the bank account in the countries the page lists, and in all other countries deducted from subsequent payouts. Past a dynamic negative balance limit, refunds can still be issued, but the funds aren't returned to the customer until the negative balance is cleared; pending refunds are then processed in the order they were created.
- Salla and Zid: unchanged. Each states that the store must have enough balance to refund. Neither states what happens to a refund the balance can't cover beyond that requirement; reading it as a refusal is a reading.
- WooCommerce (WooPayments' own pages on woocommerce.com, captured in this repository's [`evidence/product-class/runs/20261012T104936Z-s01-sources/`](../../../../../evidence/product-class/runs/20261012T104936Z-s01-sources), items 087 and 090): a refund after a payout can make the balance negative; the negative balance is recovered from the FROD balance or by debiting a bank account used for payouts; with a debit card for payouts and a negative balance, refunds can't be issued until new sales bring the balance positive; and a refund may not be possible when the balance has gone negative.
- BigCommerce (BigCommerce Payments' Help Center article, other-product-class at [`2d826fcf`](https://github.com/Hamza-ye/other-product-class/commit/2d826fcfaf09585ed1427848e8569d88affc5800), run [`20261029T025543Z-help-center-2-en`](https://github.com/Hamza-ye/other-product-class/tree/2d826fcfaf09585ed1427848e8569d88affc5800/bigcommerce/raw/runs/20261029T025543Z-help-center-2-en), step 001, L376, L386 and L387): refunds are issued from the BigCommerce Payments balance, not from linked bank accounts; insufficient funds are a common cause for failed refunds; a failed refund can't be retried in the control panel and must be completed in the PayPal dashboard.

**Basis and meanings (readings).** `declared meaning: salla, zid; role: shopify, woocommerce, bigcommerce`, `differ`.
- The meanings differ: Salla and Zid state a requirement on the balance; Shopify issues the refund and recovers the shortfall, and past a limit holds the refund pending; WooPayments lets the balance go negative, recovers it, and may then refuse refunds; BigCommerce Payments' refund fails.
- Shopify, WooCommerce and BigCommerce are in a `role` group only because [`check_domain.py`](../../../../../method/check_domain.py) reads no description for a phrase of a page that no statement of `select/*-statements.tsv` cites: none of these pages is in the selection. With `declared meaning` for all five, the check failed on each of their 15 items. Each cell is still the platform's own words, stated on a page. The row's status is `varies` either way, since its meanings differ.

**The state added: DRS-PAY-29**, a refund pending because the balance is past its negative balance limit. Shopify only, stated on a page: `payouts/refunds.md` L58 (orders refunded past the threshold show "Refund pending" on the Orders page) and `refunds-troubleshooting.md` L50. No other platform's cell holds such a state in what was read. Where I looked in Shopify's admin schema:
- In 2026-10, `Refund` has no status field, and neither `OrderTransactionStatus` nor `OrderDisplayFinancialStatus` has a refund-pending value. DRS-PAY-2's `OrderTransactionStatus.PENDING` is described only as "The transaction is pending.", and nothing joins it to the balance; troubleshooting L48's Pending status during processing is not joined to it either.
- The `unstable` and `unstable@2026-10-31` schemas hold `OrderDisplayRefundStatus`, whose one value `DEFERRED` is "Displayed as **Refund pending**. Means that the refund has not yet been submitted to the payments processor." 2026-10 and 2027-01 don't hold it. The admin translations ([`structures/shopify/admin-translations/en-ar@2026-10-31/english.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-translations/en-ar@2026-10-31/english.jsonl), the Orders index module) map `deferred` to "Refund pending". Neither is cited in DRS-PAY-29: the enum is the order's display status, in unstable versions only, and its description doesn't name the balance, so joining it to the help's state would rest on the label alone. Whether the order's display status belongs in the order's record is the coordinator's.
- 2026-10's `BasicEvent` description lists a `refund_pending` action ("The refund is in process. The funds are still with shop."), an event that names no balance. It is not cited.

**Where else I looked for the rule.**
- WooPayments in other-product-class: the six structures held in [`woocommerce/structures/`](https://github.com/Hamza-ye/other-product-class/tree/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/woocommerce/structures) (the payment providers, WooPayments' onboarding and its fields, its supported countries, the set-up's free extensions, and the countries and states) hold no statement on a refund and the balance. Its [`20261029T032300Z-woopayments-docs`](https://github.com/Hamza-ye/other-product-class/tree/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/woocommerce/raw/runs/20261029T032300Z-woopayments-docs) run fetched 14 WooPayments pages; none of them states it. The WooPayments plugin 11.2.0 is held only inside the [`20261029T023950Z-plugin-code`](https://github.com/Hamza-ye/other-product-class/tree/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/woocommerce/raw/runs/20261029T023950Z-plugin-code) run's `fetch.warc.gz`: its code names the error `insufficient_balance_for_refund`, the refund failure reason `insufficient_funds` ("Insufficient funds in your WooPayments balance.") and an order note on a refund that failed for it. No key form reaches a file inside an archive, so it is not cited.
- BigCommerce in other-product-class: the `payment-gateways` structure lists BigCommerce Payments' features only; the [`20261029T024622Z-legal-pricing-docs`](https://github.com/Hamza-ye/other-product-class/tree/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/bigcommerce/raw/runs/20261029T024622Z-legal-pricing-docs) run (with bigcommerce.com/payments/) and [`20261029T025119Z-fees-and-billing`](https://github.com/Hamza-ye/other-product-class/tree/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/bigcommerce/raw/runs/20261029T025119Z-fees-and-billing) hold nothing on it. The rule is in the Help Center run cited above.

**Keys.** Every key was made by [`method/domain_statements.py`](../../../../../method/domain_statements.py)'s `translate()`: the observed-sh and other-product-class pages by their line, and WooPayments' pages through `page_capture()`. `check_domain.py --part … --cite` passes.
