# DR-PAY-2: the balance and its movements

## Identifiers used

- Shopify, Admin GraphQL 2026-10: `ShopifyPaymentsAccount` and `ShopifyPaymentsBalanceTransaction`, with one hop: `ShopifyPaymentsBalanceTransactionAssociatedPayout`, `ShopifyPaymentsBalanceTransactionPayoutStatus` (from the skeleton), `ShopifyPaymentsSourceType` and `ShopifyPaymentsTransactionType`.
- Salla: the answers `GET api.salla.dev/admin/v2/store-wallet/wallet/summary` and `GET api.salla.dev/admin/v2/store-wallet/transactions/by-source/wallet` (the merchant run of 8 October and the public demo run of 9 October). The Merchant API's `GET /settlements/instant`, `POST /settlements/instant` and `PUT /settlements/instant/{id}`.
- Zid: statements only. The answers `GET hermod.zid.sa/v1/managers/store/zidpay/details` and `.../zidpay/profile` were read and not used (see below).
- WooCommerce: the answer `* GET ?rest_route=/wc/v3/payments/deposits/overview-all` (the WooPayments extension, run of 29 October).
- BigCommerce: nothing was selected for this record.

## cap_ids (a reading)

- CM-PAY-004: settlement under the payment services contract.
- CM-PAY-005: the wallet and the transfer of dues.
- CM-PAY-006: holds, and verification before money moves.
- CM-PAY-015: pay-later providers collecting outside the balance.
- CM-PAY-029 and CM-PAY-030: cash on delivery and bank transfer as routes.
- CM-PAY-031: amounts held for a partner.

## The record's root types (a reading)

- Shopify: `ShopifyPaymentsAccount` holds the balance, one amount per currency. `ShopifyPaymentsBalanceTransaction` is each movement, with its amount, fee and net, its source and the payout it goes into.
- Salla keeps two balances, and states that they differ: the electronic payments balance, which holds sales proceeds before transfer, and the store balance, used for Salla's own services and purchases.
  - The Merchant API holds neither balance.
  - The wallet answer's `wallets[]` has a withdraw flag and a withdrawal condition that match the statement on withdrawing the store balance. Taking it for the store balance is a reading (DRF-PAY-19).
  - The movement answer (`by-source/wallet`) shows a deposit of 11,500 SAR pending review. That is a movement into the wallet.
- Salla's instant settlement (`/settlements/instant`) is an amount held from the merchant's wallet and transferred to a dropshipping partner, a different party from the merchant. It is kept here as a hold on the balance (DRF-PAY-28, DRS-PAY-13 to DRS-PAY-16, DRR-PAY-18), not paired with any payout (see the proposal below).
- Zid: the merchant's balance (رصيد التاجر), as stated. It moves daily to a balance under processing, then to the bank.
- WooCommerce (WooPayments): a balance per currency, available and pending.

## Class items Shopify alone holds

6 rows: DRF-PAY-21, DRF-PAY-24, DRF-PAY-25, DRF-PAY-26, DRS-PAY-10 and DRS-PAY-11.

## Extract rows left at their keys

- 52 of the 1391 extract rows counted to this record are cited.
- The other 1339 stay at their keys: Shopify 176, Salla 270, Zid 268 and WooCommerce 625.
- The largest groups are these:
  - the 114 values of `ShopifyPaymentsTransactionType`, of which four are cited, in DR-PAY-2 and DR-PAY-4;
  - WooPayments' `accounts` and `settings` answers, which carry per-method capability and fee tables;
  - Zid's `zidpay/details` and `zidpay/profile`, which hold the owner's identity and verification documents and belong to the owner's record. Only the payout bank and the amounts were of the grain, and those were cited in DR-PAY-3 from `zidpay/deposits` instead;
  - Salla's `store-wallet/payment-method`, the methods a merchant pays Salla with (wallet, loyalty points, a main bank account).

## Readings

The basis names each holder's group (re-based on 13 December). No `meanings` changed.

- DR-PAY-2 (declared meaning: shopify, zid; role: salla, woocommerce; differ):
  - Shopify's account and Zid's statement describe the merchant's balance.
  - Salla's cell joins its statement to two answers seen only in an instance, so Salla is role.
  - Salla keeps two balances, for different uses.
- DRF-PAY-17 (declared meaning: shopify, salla, zid; role: woocommerce; same): sales proceeds held before payout.
  - Shopify's account balances; Salla's electronic payments balance, which holds sales dues before transfer; and Zid's merchant balance, whose amount is transferred to the bank account.
  - WooCommerce is seen only in an instance.
  - Zid's phrase changed for the re-base, from the current balance (ZD-S-0545) to the balance that is transferred to the bank (ZD-S-0556), which states the meaning.
- DRF-PAY-18 (role: zid, woocommerce; differ): Zid's balance under processing comes after the money is in the balance and before the deposit. WooCommerce's pending is money not yet available.
- DRF-PAY-20, DRF-PAY-22 and DRF-PAY-23 (role: shopify, salla; same): Shopify's movement and Salla's wallet movement, seen in an instance.
- DRF-PAY-27 (role: shopify, salla; differ): Shopify's movement status is the status of the payout it is in. Salla's is the review of a deposit into the wallet.
- DRR-PAY-8 (declared meaning: shopify, salla, zid; same): Shopify's balance transaction contributes charges to the account's balance. Salla's payment goes first to the electronic payments balance. Zid's amount due is added to the merchant's balance.
- DRR-PAY-9 (declared meaning: salla, zid; same): Salla transfers cash-on-delivery balances collected under its own shipping policies, and Zid collects for the merchant and transfers.
- DRR-PAY-12 (declared meaning: salla, zid; same): the buyer pays by bank transfer into the merchant's own account, shown at checkout.
- DRR-PAY-14 (role: shopify, zid; same): Shopify's reserved-funds type is described by its name alone.

## Question 1: the money's path from the buyer to the merchant

- **An electronic payment through the platform's own payments** (Shopify Payments, Salla Payments, ZidPay, WooPayments):
  - The payment is recorded as a transaction (DRF-PAY-1, DRF-PAY-4, DRF-PAY-9).
  - The money goes first to a balance the platform holds for the merchant (DRR-PAY-8, DRF-PAY-17), after the processing fee is deducted (DRR-PAY-40).
  - Shopify links each movement to the transaction behind it (DRF-PAY-24) and to the payout it is paid out in (DRF-PAY-26). The payout goes to a bank account (DRF-PAY-33).
  - The balance is named as the Shopify Payments account's, Salla's electronic payments balance, the merchant's balance at ZidPay, and the WooPayments account's.
- **Cash on delivery:**
  - Salla, through its own shipping policies, and Zid, through its service, collect it and pay it to the merchant (DRR-PAY-9), on a schedule of its own (DRR-PAY-25), less a fee (DRR-PAY-42).
  - Under the merchant's own carrier contract, Salla states that it is settled between the merchant and the carrier (DRR-PAY-10).
  - Under Zid's service, the merchant takes nothing directly from the carrier (DRR-PAY-11).
- **Bank transfer:** the buyer pays into the merchant's own bank account, shown at checkout, and no platform balance is named (DRR-PAY-12).
- **Pay-later and some other providers:** the provider collects, pays the merchant under its own agreement (DRR-PAY-13, DRR-PAY-32), sets its own fees (DRR-PAY-49), and takes refunds from its own side (DRR-PAY-5).
- **Holds on the path:** a reserve (DRR-PAY-14), holds for suspicious payments or chargebacks (DRR-PAY-15), and Salla's amounts held for a dropshipping partner (DRF-PAY-28).
- **Events:** these rows name none. The events that mark each step are the money events' record, kept by another part.
- **WooCommerce:** no WooPayments transaction was captured. WooCommerce's path is held only from the balance on (DRF-PAY-17, DRF-PAY-18).
- **BigCommerce:** these rows state nothing of its path.
- Open on question 1: DRR-PAY-10, DRR-PAY-11, DRR-PAY-13, DRR-PAY-15, DRF-PAY-24, DRF-PAY-26 and DRF-PAY-28.

## What the evidence did not allow

- Zid's statement that it may hold funds for repeated chargebacks (ZD-S-0581) is cited in DRR-PAY-15 by a phrase.
- Salla's statement S01-SA-161 lists the withdrawal of the store balance and the transfer of the electronic payments balance as needing verification. DRR-PAY-16 cites the first, and DRR-PAY-26 carries the condition for payouts.

## Proposed records

- **The amount held for another party** (Salla's instant settlement): it has its own id, amount, order reference and four states, and its money goes to a partner, not to the merchant. It is kept under the balance for now.
- **The payments account:**
  - Shopify's `ShopifyPaymentsAccount`, ZidPay's `zidpay/details` and WooPayments' `payments/accounts` each have an id of their own.
  - Each holds the account's country, default currency, payout settings, statement descriptors and onboarding state.
  - Its balance is here and its payout settings are in DR-PAY-3. Its owner and verification fields are the owner's record's.
- **The dispute:**
  - Shopify's `ShopifyPaymentsDispute` has an id, an amount, an evidence deadline and states.
  - Zid's `zidpay/details` answer has `chargebacks[]`, and its dashboard has a chargeback dispute route.
  - Salla shows the share of payments held by issuing banks for disputes.
  - The money a lost dispute takes is in DR-PAY-4 (DRR-PAY-46).
