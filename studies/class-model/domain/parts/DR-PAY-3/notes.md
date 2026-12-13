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

6 rows: DRF-PAY-34, DRF-PAY-37, DRS-PAY-17, DRS-PAY-19, DRS-PAY-20 and DRS-PAY-28.

## Extract rows left at their keys

- 50 of the 183 extract rows counted to this record are cited (ten added after the review, in DRF-PAY-63 to DRF-PAY-67). DRF-PAY-68 also cites four rows of the wallet answer, counted to DR-PAY-2, and DRS-PAY-28 a value of the schema one hop away.
- The other 133 stay at their keys: Shopify 33, Zid 18 and WooCommerce 82.
- The WooCommerce rows are mostly the minimum amounts per currency, one row each. The Shopify rows are the bank account's name, digits and dates, and the payout's dates and trace id.

## Readings

The basis names each holder's group (re-based on 13 December). No `meanings` changed.

- DR-PAY-3 (role: shopify, salla, zid, woocommerce; same):
  - Every holder's record pays the merchant's sales proceeds into a bank account.
  - Salla's and Zid's cells join statements to answers seen only in an instance, and WooCommerce is seen only in an instance. With Shopify the only described holder, the row stays role.
  - Zid's statement that the merchant's balance is transferred to the bank account (ZD-S-0556) was added to Zid's cell in the re-base.
- DRF-PAY-30 (role: shopify, salla, zid, woocommerce; same): Shopify's net amount and the other three seen in an instance. The fee on WooCommerce's payout was 0, so its amount is read as net.
- DRF-PAY-33 (declared meaning: shopify, salla; role: zid, woocommerce; same): Shopify's bank account for the payout, and Salla's transfers sent to the bank account given at verification.
- DRT-PAY-5 (declared meaning: shopify, salla, zid; same): the bank accounts configured for payouts. That is Salla's account linked to the store's verification, and the account Zid's merchant chooses to receive deposits.
- DRF-PAY-35, DRF-PAY-36, DRF-PAY-38 and DRS-PAY-18 (role; same): WooCommerce's and Salla's values are seen only in an instance.
- DRT-PAY-4 (declared meaning: shopify, salla; role: woocommerce; same): Shopify's payout interval and Salla's transfer cycle. WooCommerce's interval is seen in an instance.
- DRR-PAY-20 (role: salla, zid; conflict, since the review): Zid's own statements conflict: Sunday, Tuesday and Thursday (ZD-S-0549); daily from Sunday to Thursday (ZD-S-0552); and, in a quality, every 2 to 3 days (DRQ-PAY-2). Salla's Wednesday is seen in the wallet answer. The row is disputed, within one reference.
- DRR-PAY-21 (WooCommerce alone since the review): WooCommerce's minimum per currency, seen in an instance. Salla's 100 SAR minimum is the riyal market's, so it moved to a row scoped to that market (DRR-PAY-55, `market:SA`; reading the riyal amount as the Saudi market's is a reading). Zid's Kuwait page states its own one-dinar threshold (DRR-PAY-56, `market:KW`).
- DRR-PAY-23 (Salla alone; conflict, since the review): the same Kuwait page states a minimum of one dinar (SA-S-0086, L658) and, under its transfer cycle and minimum, no minimum (SA-S-0087, L727). One holder contradicting itself takes `conflict`, and the row is disputed. The first run left SA-S-0087 uncited on the ground that it did not say which market it applies to; it is on the Kuwait page, so it applies to Kuwait.
- DRR-PAY-24 (role: zid, woocommerce; same): Zid's daily move to processing and WooCommerce's delay days.
- DRR-PAY-25 (declared meaning: salla, zid; differ, since the review):
  - Salla states the days cash-on-delivery balances are transferred from the carriers in its waybills to the merchant, Sunday and Wednesday. Zid states that it transfers the total dues to the merchant's wallet twice a month: a credit to a balance, not a payout to the bank.
  - Salla's statement SA-S-0122 was added to Salla's cell in the re-base, beside the wallet answer that shows the same days. Its first phrase, which names the merchant as the recipient, is cited here too since the review.
- DRR-PAY-26 (declared meaning: salla, zid; role: woocommerce; same): Salla holds funds until verification, and Zid reviews the data before the deposit. WooCommerce's banner is seen in an instance.
- DRR-PAY-27 (declared meaning: salla, zid; differ): Salla requires the account holder's name to match the verification. Zid pays to the bank details given at registration.

## Question 4: payouts

- **Paid to:**
  - Every holder pays to a bank account: Shopify's bank account, Salla's account given at the store's verification, Zid's IBAN, and WooPayments' external account per currency (DRF-PAY-33, DRT-PAY-5).
  - Shopify's payout also names its business entity (DRF-PAY-34).
  - Salla and Zid state conditions on the bank details (DRR-PAY-27).
  - The bank account has a status of its own (DRF-PAY-38).
- **Schedule:**
  - A setting at Shopify, Salla and WooCommerce (DRT-PAY-4). At Salla, the plan decides the cycle (DRR-PAY-19).
  - Set days at Zid, whose own statements conflict on which days, and in Salla's answer (DRR-PAY-20).
  - Markets: Thursdays above 250 AED in the UAE (DRR-PAY-22), and the next working day in Kuwait, where the same page states both a one-dinar minimum and none (DRR-PAY-23), both at Salla.
  - A delay after the payment, at Zid and WooCommerce (DRR-PAY-24), and a separate schedule for cash on delivery, Salla's to the merchant and Zid's to the merchant's wallet (DRR-PAY-25).
  - A payout on request at WooCommerce (DRR-PAY-29), whose payout records whether it was automatic (DRF-PAY-64).
  - Each platform's own promise: DRQ-PAY-2, DRQ-PAY-3 and DRQ-PAY-4.
- **Conditions before a payout:**
  - a minimum amount: WooCommerce's per currency (DRR-PAY-21), Salla's 100 SAR (DRR-PAY-55), Zid's one dinar in Kuwait (DRR-PAY-56);
  - payouts blocked or restricted on the account, at WooCommerce (DRF-PAY-63);
  - the store's verification and bank account flags Salla's wallet answer shows beside the payouts, which it does not state as conditions (DRF-PAY-68);
  - Zid's deposit flags for running financing and splitting (DRF-PAY-66);
  - the store's verification or review (DRR-PAY-26);
  - a first waiting period (DRR-PAY-30);
  - a stop for large sums from abroad (DRR-PAY-28);
  - holds for suspicious payments or chargebacks, at Zid (DRR-PAY-15);
  - the payment services contract (DRR-PAY-31);
  - a movement needing action before it can be paid out (DRS-PAY-11);
  - a reserve on the balance, at Shopify and Zid (DRR-PAY-14).
- **States:** scheduled, submitted to the bank (deprecated in the schema), paid, failed, and canceled by the platform (DRS-PAY-17, DRS-PAY-28, DRS-PAY-18 to DRS-PAY-20). A failed payout carries its reason at WooCommerce (DRF-PAY-65). Zid's deposit names its invoice (DRF-PAY-67).
- Open on question 4: DRF-PAY-34, DRF-PAY-63, DRF-PAY-64, DRF-PAY-65, DRF-PAY-66, DRF-PAY-67, DRF-PAY-68, DRR-PAY-19, DRR-PAY-21, DRR-PAY-22, DRR-PAY-28, DRR-PAY-29, DRR-PAY-30, DRR-PAY-31, DRR-PAY-55, DRR-PAY-56, DRS-PAY-11, DRS-PAY-17, DRS-PAY-19, DRS-PAY-20 and DRS-PAY-28.
- Disputed on question 4: DRR-PAY-20 and DRR-PAY-23.
- BigCommerce: these rows hold nothing of its payouts. That is true of the rows, not of the platform (below).

## What BigCommerce's and WooCommerce's cells reflect

- BigCommerce's and WooCommerce's cells in this record reflect the selection, not the platform. The selection took none of BigCommerce's 339 statements on the money capabilities and 4 of WooCommerce's 767 (`select/money-PAY-misses.tsv`, `money-OMM-misses.tsv`, `money-EXT-misses.tsv`).
- So a `not held` in their cells, and any answer below that these rows hold nothing of them, says what the rows hold, not what BigCommerce or WooCommerce hold. Their statements were not read in this correction; a separate pass may read them.

## Proposed record

None beyond those in the notes of DR-PAY-2.
