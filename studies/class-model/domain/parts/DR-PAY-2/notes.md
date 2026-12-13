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
  - The wallet answer (1722.json) names three wallets by type and name: `default` (المحفظة), `salla_pay` (المدفوعات الإلكترونية, the electronic payments) and `salla_cod` (cash on delivery).
  - The default wallet has a withdraw flag and a withdrawal condition that match the statement on withdrawing the store balance. Taking it for the store balance is a reading (DRF-PAY-19).
  - The `salla_pay` wallet is the electronic payments balance the statement describes (DRF-PAY-17 cites the statement; the wallet, at `/data/wallets/1`, is not cited there, since an instance carries no description). The `salla_cod` wallet is the cash-on-delivery balance (DRF-PAY-60). Both count fees and tax (DRF-PAY-61), and the electronic payments wallet was frozen in the instance (DRS-PAY-27, DRF-PAY-62).
  - The movement answer (`by-source/wallet`) shows deposits into the wallet named المحفظة (11,500 SAR pending review) and into the loyalty points wallet (نقاط الولاء). These are movements of the store balance, which Salla states is for its own subscriptions, services and purchases. They are written as the store balance's own movements (DRF-PAY-56 to DRF-PAY-59), not joined to Shopify's movements of the sales balance.
- Salla's instant settlement (`/settlements/instant`) is an amount held from the merchant's wallet and transferred to a dropshipping partner, a different party from the merchant. It is kept here as a hold on the balance (DRF-PAY-28, DRS-PAY-13 to DRS-PAY-16, DRR-PAY-18), not paired with any payout (see the proposal below).
- Zid: the merchant's balance (رصيد التاجر), as stated. It moves daily to a balance under processing, then to the bank.
- WooCommerce (WooPayments): a balance per currency, available and pending.

## Class items Shopify alone holds

10 rows: DRF-PAY-20, DRF-PAY-21, DRF-PAY-22, DRF-PAY-23, DRF-PAY-24, DRF-PAY-25, DRF-PAY-26, DRF-PAY-27, DRS-PAY-10 and DRS-PAY-11. The first, fourth and eighth joined Salla's store wallet movement until the review; they are Shopify's alone now.

## Extract rows left at their keys

- 61 of the 1391 extract rows counted to this record are cited (nine Salla wallet rows added after the review). DRF-PAY-60 and DRF-PAY-62 also cite five values of the second and third wallets by keys built in `domain_keys.py`'s form, since the extract keeps one path for `wallets[]` with the first wallet's value.
- The other 1330 stay at their keys: Shopify 176, Salla 261, Zid 268 and WooCommerce 625.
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
- DRF-PAY-20, DRF-PAY-22, DRF-PAY-23 and DRF-PAY-27: Shopify's alone since the review. Salla's movement in them was a deposit into the store wallet, not a movement of the sales balance, so it moved to DRF-PAY-56 to DRF-PAY-59. DRF-PAY-27 is renamed for what Shopify's value is: the status of the payout the movement is in.
- DRR-PAY-8 (declared meaning: shopify, salla, zid; same): Shopify's balance transaction contributes charges to the account's balance. Salla's payment goes first to the electronic payments balance. Zid's amount due is added to the merchant's balance.
- DRR-PAY-9 (declared meaning: salla, zid; same), reworded after the review to what both state: under the platform's own shipping service, cash on delivery is transferred to the merchant. Salla states the days the COD balance is transferred from the carriers in its waybills to the merchant; Zid states that it collects on the merchant's behalf and transfers. That the platform collects is Zid's statement alone.
- DRR-PAY-12 (declared meaning: salla, zid; same): the buyer pays by bank transfer into the merchant's own account, shown at checkout.
- DRR-PAY-14 (role: shopify, zid; same): Shopify's reserved-funds type is described by its name alone.

## Question 1: the money's path from the buyer to the merchant

- **An electronic payment through the platform's own payments** (Shopify Payments, Salla Payments, ZidPay, WooPayments):
  - The payment is recorded as a transaction: Shopify and Salla describe it, and Zid's is seen in an instance (DRF-PAY-1, DRF-PAY-4, DRF-PAY-9). No WooPayments transaction is held.
  - Shopify, Salla and Zid state that the money goes first to a balance the platform holds for the merchant (DRR-PAY-8). The balance is held for those three by their descriptions, and for WooCommerce in an instance (DRF-PAY-17).
  - Shopify and Zid state that the processing fee is deducted before the money reaches the balance (DRR-PAY-40). Salla and WooCommerce hold nothing on it in these rows.
  - Shopify links each movement to the transaction behind it (DRF-PAY-24) and to the payout it is paid out in (DRF-PAY-26); Zid's transaction names its deposit (DRF-PAY-69). The payout goes to a bank account (DRF-PAY-33).
  - The balance is named as the Shopify Payments account's, Salla's electronic payments balance (a wallet of its own in the answer, with fees and tax counted, DRF-PAY-61, and frozen in the instance, DRS-PAY-27), the merchant's balance at ZidPay, and the WooPayments account's.
- **Cash on delivery:**
  - Under the platform's own shipping service, Salla and Zid transfer it to the merchant (DRR-PAY-9); Zid states that it collects it. It moves on a schedule of its own, Salla's to the merchant and Zid's to the merchant's wallet (DRR-PAY-25), less a fee (DRR-PAY-42).
  - Salla's answer holds the cash-on-delivery balance as a wallet of its own (DRF-PAY-60).
  - Under the merchant's own carrier contract, Salla states that it is settled between the merchant and the carrier (DRR-PAY-10).
  - Under Zid's service, the merchant takes nothing directly from the carrier (DRR-PAY-11).
- **Bank transfer:** the buyer pays into the merchant's own bank account, shown at checkout, and no platform balance is named (DRR-PAY-12).
- **Pay-later and some other providers:** the provider collects, pays the merchant under its own agreement (DRR-PAY-13, DRR-PAY-32), sets its own fees (DRR-PAY-49), and takes refunds from its own side (DRR-PAY-5).
- **Holds on the path:** a reserve, at Shopify and Zid (DRR-PAY-14); holds for suspicious payments or chargebacks, at Zid (DRR-PAY-15); and Salla's amounts held for a dropshipping partner (DRF-PAY-28).
- **Not on the path of sales proceeds:** Salla's store balance, which Salla states is for its own services (DRF-PAY-19), with its deposits (DRF-PAY-56 to DRF-PAY-59).
- **Events:** these rows name none. The events that mark each step are the money events' record, kept by another part.
- **WooCommerce:** no WooPayments transaction was captured. WooCommerce's path is held only from the balance on (DRF-PAY-17, DRF-PAY-18).
- **BigCommerce:** these rows hold nothing of its path. That is true of the rows, not of the platform: the selection took none of BigCommerce's statements (below).
- Open on question 1: DRR-PAY-10, DRR-PAY-11, DRR-PAY-13, DRR-PAY-15, DRF-PAY-24, DRF-PAY-26, DRF-PAY-28, DRF-PAY-60, DRF-PAY-61 and DRS-PAY-27.

## What the evidence did not allow

- Zid's statement that it may hold funds for repeated chargebacks (ZD-S-0581) is cited in DRR-PAY-15 by a phrase.
- Salla's statement S01-SA-161 lists the withdrawal of the store balance and the transfer of the electronic payments balance as needing verification. DRR-PAY-16 cites the first, and DRR-PAY-26 carries the condition for payouts.

## What BigCommerce's and WooCommerce's cells reflect

- BigCommerce's and WooCommerce's cells in this record reflect the selection, not the platform. The selection took none of BigCommerce's 339 statements on the money capabilities and 4 of WooCommerce's 767 (`select/money-PAY-misses.tsv`, `money-OMM-misses.tsv`, `money-EXT-misses.tsv`).
- So a `not held` in their cells, and any answer below that these rows hold nothing of them, says what the rows hold, not what BigCommerce or WooCommerce hold. Their statements were not read in this correction; a separate pass may read them.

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
