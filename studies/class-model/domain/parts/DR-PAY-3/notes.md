# DR-PAY-3: the payout

## Identifiers used

- Shopify, Admin GraphQL 2026-10: `ShopifyPaymentsPayout`, with one hop: `ShopifyPaymentsBankAccount`, `ShopifyPaymentsPayoutSchedule`, `ShopifyPaymentsPayoutStatus`, `ShopifyPaymentsPayoutSummary` and `ShopifyPaymentsPayoutTransactionType`. Also `ShopifyPaymentsAccount.bankAccounts`, from `ShopifyPaymentsAccount`.
- Salla: the answer `GET api.salla.dev/admin/v2/store-wallet/wallet/summary` (its `latest_payment` and `payout_schedule_messages`), and the statements each row cites.
- Zid: the answer `GET hermod.zid.sa/v1/managers/store/zidpay/deposits`, and statements.
- WooCommerce: the WooPayments answers `* GET ?rest_route=/wc/v3/payments/deposits/overview-all` and `* GET ?rest_route=/wc/v3/payments/accounts` (the runs of 29 October; the banner of DRR-PAY-26 is from the Stripe onboarding run).
- BigCommerce: nothing was selected for this record in the first run. The added pass (b′) cites its statements on BigCommerce Payments, by key in each row's evidence.

## cap_ids (a reading)

- CM-PAY-004: settlement under the payment services contract.
- CM-PAY-005: transfers and deposits to the bank.
- CM-PAY-006: verification and holds before a payout.
- CM-PAY-015: a pay-later provider paying the merchant itself.
- CM-PAY-029: the cash-on-delivery payout schedule.
- CM-PAY-023 (added in the added pass): the platform's own money account as where payouts go (DRR-PAY-70).
- CM-MKS-007 (added in the added pass): payouts in several currencies, and conversion to the payout currency (DRT-PAY-12, DRR-PAY-72).

## The record's root types (a reading)

- Shopify: `ShopifyPaymentsPayout`, a transfer between the Shopify Payments balance and a bank account.
- Salla: the transfer of the merchant's dues to the bank account (تحويل المستحقات), as stated, with the latest electronic and cash-on-delivery payments in the wallet answer.
- Zid: the deposit (الإيداع), each with its own id, amount, fee, net amount and IBAN.
- WooCommerce: the WooPayments payout (a `po_` id), named a deposit in the answer.
- All four pay the merchant's own sales proceeds to the merchant's bank account. Salla's transfer to a dropshipping partner is a different party's record and is not here (see DR-PAY-2).

## Class items Shopify alone holds

8 rows: DRF-PAY-34, DRF-PAY-37, DRS-PAY-17, DRS-PAY-19, DRS-PAY-20 and DRS-PAY-28; and, from the added pass, DRR-PAY-67 and DRR-PAY-70.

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

## Readings of the added pass (b′)

The pass changed no other run's cell. It filled empty cells and revised `basis` and `meanings` to take the new holders in.

- DRR-PAY-21 (role: shopify, woocommerce; same): Shopify states a minimum payout amount in certain countries, without the amount; WooCommerce's minimum is seen in an instance.
- DRR-PAY-26 (unchanged): BigCommerce's help says to complete requests for documents or verification, but on a line its cite key does not name, so it is not cited. Shopify's statement that the processors may hold funds while awaiting information is written by the other part in the owner's record (DRR-STO-9), so it is not written here.
- DRR-PAY-30 (role: woocommerce, bigcommerce; same): BigCommerce holds a new account's first payments up to 21 days before payout.
- DRT-PAY-5 (declared meaning: shopify, salla, zid; role: bigcommerce; same): BigCommerce's setup step adds a bank account and payment preferences, but does not state that payouts go to it, so BigCommerce is role.
- DRR-PAY-65 (declared meaning: shopify, woocommerce; same): Shopify's settlement times vary by country and risk level, and some countries limit payout options; WooCommerce pays out as often as the business's location allows.
- DRR-PAY-66 (declared meaning: shopify, woocommerce; same): Shopify's payout account must be a checking or current account in a currency supported for the country; WooCommerce's payouts go only to banks in the country, in its currency, and not to debit cards outside the U.S.
- DRR-PAY-69 (declared meaning: shopify, bigcommerce; same): installment orders are paid out with Shopify's payouts, and BigCommerce's merchant is paid up front while the buyer owes PayPal. It is kept apart from DRR-PAY-32, where Salla's pay-later provider, not the platform, pays the merchant.
- DRT-PAY-12 (declared meaning: shopify, woocommerce; same): Shopify's Multi-Currency Payouts, not on the Basic, Grow or Shopify plans, and WooCommerce's funds in different currencies paid to separate bank accounts.
- DRR-PAY-67 and DRR-PAY-70 (Shopify alone): a new payout bank account pauses payouts for 3 to 5 business days; payouts into the Balance account arrive up to 7 days earlier than at a bank. DRR-PAY-68, DRR-PAY-71 and DRR-PAY-72 (WooCommerce alone): the balance held until a default bank account is added; the balance still paid out after leaving WooPayments; a payment in a currency no bank account takes, converted and paid to the default account. DRQ-PAY-6 (Shopify): 1 to 3 more days for the bank to show a payout.

## Question 4: payouts

- **Paid to:**
  - Every holder pays to a bank account: Shopify's bank account, Salla's account given at the store's verification, Zid's IBAN, and WooPayments' external account per currency (DRF-PAY-33, DRT-PAY-5). BigCommerce's setup adds a bank account (DRT-PAY-5, by role).
  - Shopify and WooCommerce state the account must be of an accepted kind and take a currency paid out in the merchant's country (DRR-PAY-66). Both can pay out in several currencies to separate accounts, Shopify not on its lower plans (DRT-PAY-12); at WooCommerce a currency no account takes is converted and paid to the default account (DRR-PAY-72).
  - Shopify can also pay into its own Balance account, earlier than a bank (DRR-PAY-70).
  - Shopify's payout also names its business entity (DRF-PAY-34).
  - Salla and Zid state conditions on the bank details (DRR-PAY-27).
  - The bank account has a status of its own (DRF-PAY-38).
- **Schedule:**
  - A setting at Shopify, Salla and WooCommerce (DRT-PAY-4). At Salla, the plan decides the cycle (DRR-PAY-19). At Shopify and WooCommerce, the country decides how often and how soon (DRR-PAY-65).
  - Installment orders are paid in full with the payouts, at Shopify and BigCommerce (DRR-PAY-69).
  - After a payout, the bank may take 1 to 3 more days, outside Shopify's control (DRQ-PAY-6).
  - Set days at Zid, whose own statements conflict on which days, and in Salla's answer (DRR-PAY-20).
  - Markets: Thursdays above 250 AED in the UAE (DRR-PAY-22), and the next working day in Kuwait, where the same page states both a one-dinar minimum and none (DRR-PAY-23), both at Salla.
  - A delay after the payment, at Zid and WooCommerce (DRR-PAY-24), and a separate schedule for cash on delivery, Salla's to the merchant and Zid's to the merchant's wallet (DRR-PAY-25).
  - A payout on request at WooCommerce (DRR-PAY-29), whose payout records whether it was automatic (DRF-PAY-64).
  - Each platform's own promise: DRQ-PAY-2, DRQ-PAY-3 and DRQ-PAY-4.
- **Conditions before a payout:**
  - a minimum amount: WooCommerce's per currency, and Shopify's in certain countries (DRR-PAY-21), Salla's 100 SAR (DRR-PAY-55), Zid's one dinar in Kuwait (DRR-PAY-56);
  - a bank account: a new one pauses Shopify's payouts while it is verified (DRR-PAY-67), and WooCommerce holds the balance until one is the default (DRR-PAY-68);
  - payouts blocked or restricted on the account, at WooCommerce (DRF-PAY-63);
  - the store's verification and bank account flags Salla's wallet answer shows beside the payouts, which it does not state as conditions (DRF-PAY-68);
  - Zid's deposit flags for running financing and splitting (DRF-PAY-66);
  - the store's verification or review, at Salla and Zid, and WooCommerce by role (DRR-PAY-26); at Shopify, the information the processors ask for (DRR-STO-9, the owner's record);
  - a first waiting period, WooCommerce's in an instance and BigCommerce's 21 days (DRR-PAY-30);
  - a stop for large sums from abroad (DRR-PAY-28);
  - holds for risk, suspicious payments or chargebacks, at Zid, Shopify and WooCommerce, and BigCommerce by role (DRR-PAY-15);
  - the payment services contract (DRR-PAY-31);
  - a movement needing action before it can be paid out (DRS-PAY-11);
  - a reserve on the balance, at Shopify and Zid, and at WooCommerce applied by Stripe (DRR-PAY-14).
- **After leaving the platform's payments:** WooCommerce still pays out the remaining balance on schedule (DRR-PAY-71).
- **States:** scheduled, submitted to the bank (deprecated in the schema), paid, failed, and canceled by the platform (DRS-PAY-17, DRS-PAY-28, DRS-PAY-18 to DRS-PAY-20). A failed payout carries its reason at WooCommerce (DRF-PAY-65). Zid's deposit names its invoice (DRF-PAY-67).
- Open on question 4: DRF-PAY-34, DRF-PAY-66, DRR-PAY-19, DRR-PAY-29, DRR-PAY-55, DRR-PAY-56, DRR-PAY-67, DRR-PAY-70, DRS-PAY-11, DRS-PAY-17, DRS-PAY-19, DRS-PAY-20 and DRS-PAY-28.
- Disputed on question 4: DRR-PAY-20 and DRR-PAY-23.
- BigCommerce: its payouts appear only in its rules (DRR-PAY-15, DRR-PAY-30, DRR-PAY-69) and its bank account step (DRT-PAY-5). No BigCommerce payout record, schedule or state is cited; its statements on payouts in its Money Dashboard have no cite key (below).

## What the added pass read and found

- The added pass read every (b′) statement of [`select/money-PAY-statements.tsv`](../../select/money-PAY-statements.tsv): 1,343 in all, BigCommerce 204, WooCommerce 512 and Shopify 627. Of them 34, 76 and 45 have no cite key and are not cited.
- Across DR-PAY-1 to DR-PAY-5 it cited 106 statements: 30 fill a cell of an existing row (24 rows), and 76 support the 39 rows it added. The other 1,237 were left: most concern payment methods, wallets, providers' lists, point of sale, cards, credit, bill pay, accounting apps, the providers' connection, the money events and the scopes, which belong to other records or to none of this run.
- A `not held` in a BigCommerce or WooCommerce cell now says that neither the extract rows nor the (b′) statements hold the item. It still says nothing of what those platforms hold beyond both.
- For this record:
  - BigCommerce: 4 statements cited, 2 in cells (DRR-PAY-30, DRT-PAY-5) and 2 in a new row (DRR-PAY-69). Its statements on payouts and balance reporting (BC-C-025/where/BC-S-0141, BC-C-025/reason/BC-S-0149) have no cite key.
  - WooCommerce: 7 statements cited, all in new rows (DRR-PAY-65, DRR-PAY-66, DRR-PAY-68, DRR-PAY-71, DRR-PAY-72, DRT-PAY-12). Its statement that payouts pause over a problem with the bank account (WC-C-007/reason/WC-S-5289) has no cite key.
  - Shopify: 11 statements cited, 1 in a cell (DRR-PAY-21) and 10 in new rows (DRR-PAY-65 to DRR-PAY-67, DRR-PAY-69, DRR-PAY-70, DRT-PAY-12, DRQ-PAY-6). Shopify's payout schedule statement (daily, weekly or monthly) is held by DRT-PAY-4's Shopify cell and was left.

## Proposed record

None beyond those in the notes of DR-PAY-2 (among them, from the added pass, the platform's money account for the merchant).

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- Label rule: DRF-PAY-33 Shopify moves to `role`, established to inferred.

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **DRA-PAY-7** is now the one row for viewing payouts under a staff permission: Shopify's `VIEW_PAYOUTS` ("View payouts") moved here from DR-EXT-3, whose payout row is removed, beside Zid's `zidpay.view.deposits` and `list.zidpay.deposits`. `role: shopify, zid`, `same` (a reading: permission labels declare no meaning to join on).
