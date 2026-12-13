# DR-PAY-3: the payout

## Identifiers used

- Shopify, Admin GraphQL 2026-10: `ShopifyPaymentsPayout`, with one hop: `ShopifyPaymentsBankAccount`, `ShopifyPaymentsPayoutSchedule`, `ShopifyPaymentsPayoutStatus`, `ShopifyPaymentsPayoutSummary` and `ShopifyPaymentsPayoutTransactionType`. Also `ShopifyPaymentsAccount.bankAccounts`, from `ShopifyPaymentsAccount`.
- Salla: the answer `GET api.salla.dev/admin/v2/store-wallet/wallet/summary` (its `latest_payment` and `payout_schedule_messages`), and the statements each row cites.
- Zid: the answer `GET hermod.zid.sa/v1/managers/store/zidpay/deposits`, and statements.
- WooCommerce: the WooPayments answers `* GET ?rest_route=/wc/v3/payments/deposits/overview-all` and `* GET ?rest_route=/wc/v3/payments/accounts` (the runs of 29 October; the banner of DRR-PAY-26 is from the Stripe onboarding run).
- BigCommerce: nothing was selected for this record.

## cap_ids (a reading)

- CM-PAY-004: settlement under the payment services contract.
- CM-PAY-005: transfers and deposits to the bank.
- CM-PAY-006: verification and holds before a payout.
- CM-PAY-015: a pay-later provider paying the merchant itself.
- CM-PAY-029: the cash-on-delivery payout schedule.

## The record's root types (a reading)

- Shopify: `ShopifyPaymentsPayout`, a transfer between the Shopify Payments balance and a bank account.
- Salla: the transfer of the merchant's dues to the bank account (تحويل المستحقات), as stated, with the latest electronic and cash-on-delivery payments in the wallet answer.
- Zid: the deposit (الإيداع), each with its own id, amount, fee, net amount and IBAN.
- WooCommerce: the WooPayments payout (a `po_` id), named a deposit in the answer.
- All four pay the merchant's own sales proceeds to the merchant's bank account. Salla's transfer to a dropshipping partner is a different party's record and is not here (see DR-PAY-2).

## Class items Shopify alone holds

5 rows: DRF-PAY-34, DRF-PAY-37, DRS-PAY-17, DRS-PAY-19 and DRS-PAY-20.

## Extract rows left at their keys

- 40 of the 183 extract rows counted to this record are cited.
- The other 143 stay at their keys: Shopify 33, Zid 22 and WooCommerce 88.
- The WooCommerce rows are mostly the minimum amounts per currency, one row each. The Shopify rows are the bank account's name, digits and dates, and the payout's dates and trace id.

## Readings

- DR-PAY-3 (role, same): every holder's record pays the merchant's sales proceeds into a bank account.
- DRF-PAY-30 (role, same): Shopify's net amount, Salla's latest electronic payment amount, Zid's net amount and WooCommerce's amount. The fee on WooCommerce's payout was 0, so its amount is read as net.
- DRF-PAY-33 and DRT-PAY-5 (role, same): a bank account in every case.
- DRF-PAY-35, DRF-PAY-36, DRF-PAY-38 and DRS-PAY-18 (role, same): WooCommerce's and Salla's values are seen only in an instance.
- DRT-PAY-4 (role, same): Shopify's interval and anchors, Salla's transfer cycle, and WooCommerce's interval and anchors.
- DRR-PAY-20 (role, same): Zid's set days and Salla's Wednesday in the wallet answer. Zid's own statements disagree with each other: Sunday, Tuesday and Thursday; daily from Sunday to Thursday; and, in a quality, every 2 to 3 days (DRQ-PAY-2).
- DRR-PAY-21 (role, same): Salla's 100 SAR minimum and WooCommerce's minimum per currency. Salla also states, elsewhere, that there is no minimum (SA-S-0087, not cited: the statement alone does not say which plan or market it applies to).
- DRR-PAY-24, DRR-PAY-25 and DRR-PAY-26 (role, same): statements and instances.
- DRR-PAY-27 (role, differ): Salla requires the account holder's name to match the verification. Zid pays to the bank details given at registration.

## Question 4: payouts

- **Paid to:**
  - Every holder pays to a bank account: Shopify's bank account, Salla's account given at the store's verification, Zid's IBAN, and WooPayments' external account per currency (DRF-PAY-33, DRT-PAY-5).
  - Shopify's payout also names its business entity (DRF-PAY-34).
  - Salla and Zid state conditions on the bank details (DRR-PAY-27).
  - The bank account has a status of its own (DRF-PAY-38).
- **Schedule:**
  - A setting at Shopify, Salla and WooCommerce (DRT-PAY-4). At Salla, the plan decides the cycle (DRR-PAY-19).
  - Set days at Zid, and in Salla's answer (DRR-PAY-20).
  - Markets: Thursdays above 250 AED in the UAE (DRR-PAY-22), and the next working day with a minimum of one dinar in Kuwait (DRR-PAY-23).
  - A delay after the payment (DRR-PAY-24), and a separate schedule for cash on delivery (DRR-PAY-25).
  - A payout on request at WooCommerce (DRR-PAY-29).
  - Each platform's own promise: DRQ-PAY-2, DRQ-PAY-3 and DRQ-PAY-4.
- **Conditions before a payout:**
  - a minimum amount (DRR-PAY-21);
  - the store's verification or review (DRR-PAY-26);
  - a first waiting period (DRR-PAY-30);
  - a stop for large sums from abroad (DRR-PAY-28);
  - the payment services contract (DRR-PAY-31);
  - a movement needing action before it can be paid out (DRS-PAY-11);
  - reserves and holds on the balance (DRR-PAY-14, DRR-PAY-15).
- **States:** scheduled, paid, failed, and canceled by the platform (DRS-PAY-17 to DRS-PAY-20).
- Open on question 4: DRF-PAY-34, DRR-PAY-19, DRR-PAY-22, DRR-PAY-23, DRR-PAY-28, DRR-PAY-29, DRR-PAY-30, DRR-PAY-31, DRS-PAY-11, DRS-PAY-17, DRS-PAY-19 and DRS-PAY-20.
- BigCommerce: these rows state nothing of its payouts.

## Proposed record

None beyond those in the notes of DR-PAY-2.
