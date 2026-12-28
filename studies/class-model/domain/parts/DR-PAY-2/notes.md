# DR-PAY-2: the balance and its movements

## Identifiers used

- Shopify, Admin GraphQL 2026-10: `ShopifyPaymentsAccount` and `ShopifyPaymentsBalanceTransaction`, with one hop: `ShopifyPaymentsBalanceTransactionAssociatedPayout`, `ShopifyPaymentsBalanceTransactionPayoutStatus` (from the skeleton), `ShopifyPaymentsSourceType` and `ShopifyPaymentsTransactionType`.
- Salla: the answers `GET api.salla.dev/admin/v2/store-wallet/wallet/summary` and `GET api.salla.dev/admin/v2/store-wallet/transactions/by-source/wallet` (the merchant run of 8 October and the public demo run of 9 October). The Merchant API's `GET /settlements/instant`, `POST /settlements/instant` and `PUT /settlements/instant/{id}`.
- Zid: statements only. The answers `GET hermod.zid.sa/v1/managers/store/zidpay/details` and `.../zidpay/profile` were read and not used (see below).
- WooCommerce: the answer `* GET ?rest_route=/wc/v3/payments/deposits/overview-all` (the WooPayments extension, run of 29 October).
- BigCommerce: nothing was selected for this record in the first run. The added pass (b′) cites its statements on BigCommerce Payments, by key in each row's evidence.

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

12 rows: DRF-PAY-20, DRF-PAY-21, DRF-PAY-22, DRF-PAY-23, DRF-PAY-24, DRF-PAY-25, DRF-PAY-26, DRF-PAY-27, DRS-PAY-10 and DRS-PAY-11; and, from the added pass, DRR-PAY-61 and DRR-PAY-62. The first, fourth and eighth joined Salla's store wallet movement until the review; they are Shopify's alone now.

## Extract rows left at their keys

- 61 of the 1391 extract rows counted to this record are cited (nine Salla wallet rows added after the review). DRF-PAY-60 and DRF-PAY-62 also cite five values of the second and third wallets by keys built in [`domain_keys.py`](../../../../../method/domain_keys.py)'s form, since the extract keeps one path for `wallets[]` with the first wallet's value.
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

## Readings of the added pass (b′)

The pass changed no other run's cell. It filled empty cells and revised `basis` and `meanings` to take the new holders in.

- DRR-PAY-8 (declared meaning: shopify, salla, zid, woocommerce; same): WooCommerce states that the payment amount, minus its fees, is added to the account balance. That balance sits in a Stripe account connected to WooPayments (DRR-PAY-60), and Shopify's own terms put the funds with the processor (DRR-PAY-60). Reading "a balance the platform holds" as the balance of the platform's payment service, whoever keeps the funds, is this row's reading.
- DRR-PAY-13 (declared meaning: salla, shopify; same): Shopify states that providers such as PayPal have their own ways of moving funds from the customer to the merchant.
- DRR-PAY-14 (role: shopify, zid, woocommerce; differ, changed in this pass from same): WooCommerce states that Stripe, not WooPayments, applies and manages reserves, which protect the processor. Shopify and Zid name the platform's own reserve.
- DRR-PAY-15 (declared meaning: zid, shopify, woocommerce; role: bigcommerce; differ): Zid holds funds itself; Shopify's review can bring payout holds, reserves or delays; at WooCommerce, Stripe decides whether to withhold the balance; BigCommerce's help asks why funds are held or unavailable for payout. BigCommerce's cite key names the question's line, not its answer's, so only the question is cited, and BigCommerce is joined by role.
- DRR-PAY-60 (declared meaning: shopify, woocommerce; role: bigcommerce; same): the payment processor processes and settles the platform's own payments. Shopify registers the merchant for processor accounts and states the processor settles; WooCommerce opens a Stripe Express account for the merchant; BigCommerce Payments is built on PayPal's infrastructure, which does not state settlement, so BigCommerce is role.
- DRR-PAY-61 and DRR-PAY-62 (Shopify alone): Shopify's security interest over the funds, and a processor's hold on a creditor's notice. Shopify's statement that a Managed Markets order's money is held in a Global-e account is written by the other part in the market's record (DRR-MKS-4), so it is not written here; the id after DRR-PAY-62 is left unused. DRR-PAY-64 (WooCommerce alone): a negative balance recovered from the bank account.

## Question 1: the money's path from the buyer to the merchant

- **An electronic payment through the platform's own payments** (Shopify Payments, Salla Payments, ZidPay, WooPayments):
  - The payment is recorded as a transaction: Shopify and Salla describe it, and Zid's is seen in an instance (DRF-PAY-1, DRF-PAY-4, DRF-PAY-9). No WooPayments transaction is held.
  - Shopify, Salla, Zid and WooCommerce state that the money goes first to a balance for the merchant (DRR-PAY-8). The balance is held for the first three by their descriptions, and for WooCommerce in an instance (DRF-PAY-17).
  - Shopify, WooCommerce and BigCommerce name a payment processor behind their own payments: Shopify's processors settle, in processor accounts opened for the merchant; WooCommerce's is a Stripe account; BigCommerce's is built on PayPal (DRR-PAY-60). Shopify routes each payment to a processor, as the merchant's agent (DRA-PAY-13), and in some countries acts as payment facilitator for the acquirer (DRA-PAY-14).
  - Shopify, Zid and WooCommerce state that the processing fee is deducted before the money reaches the balance (DRR-PAY-40); Shopify states the processor collects it on Shopify's behalf (DRR-PAY-75). Salla holds nothing on it in these rows.
  - Shopify links each movement to the transaction behind it (DRF-PAY-24) and to the payout it is paid out in (DRF-PAY-26); Zid's transaction names its deposit (DRF-PAY-69). The payout goes to a bank account (DRF-PAY-33).
  - The balance is named as the Shopify Payments account's, Salla's electronic payments balance (a wallet of its own in the answer, with fees and tax counted, DRF-PAY-61, and frozen in the instance, DRS-PAY-27), the merchant's balance at ZidPay, and the WooPayments account's.
- **Cash on delivery:**
  - Under the platform's own shipping service, Salla and Zid transfer it to the merchant (DRR-PAY-9); Zid states that it collects it. It moves on a schedule of its own, Salla's to the merchant and Zid's to the merchant's wallet (DRR-PAY-25), less a fee (DRR-PAY-42).
  - Salla's answer holds the cash-on-delivery balance as a wallet of its own (DRF-PAY-60).
  - Under the merchant's own carrier contract, Salla states that it is settled between the merchant and the carrier (DRR-PAY-10).
  - Under Zid's service, the merchant takes nothing directly from the carrier (DRR-PAY-11).
- **Bank transfer:** the buyer pays into the merchant's own bank account, shown at checkout, and no platform balance is named (DRR-PAY-12).
- **Pay-later and some other providers:** at Salla, the provider collects, pays the merchant under its own agreement (DRR-PAY-13, DRR-PAY-32), sets its own fees (DRR-PAY-49), and takes refunds from its own side (DRR-PAY-5). Shopify states that providers such as PayPal move the funds by their own means (DRR-PAY-13).
- **Installments through the platform's own payments:** Shopify and BigCommerce pay the merchant the full amount, in Shopify's payouts, while the buyer owes the lender (DRR-PAY-69).
- **An order sold through a cross-border partner:** Shopify's payments hold the money in Global-e's account (DRR-MKS-4, the market's record).
- **Holds on the path:** a reserve, at Shopify and Zid, and at WooCommerce by Stripe (DRR-PAY-14); holds for risk, chargebacks or suspicious payments, at Zid, Shopify and WooCommerce, and BigCommerce by role (DRR-PAY-15); a processor's hold on a creditor's notice, at Shopify (DRR-PAY-62); Shopify's security interest over the funds (DRR-PAY-61); Salla's amounts held for a dropshipping partner (DRF-PAY-28); and, at WooCommerce, a negative balance recovered from the bank account (DRR-PAY-64).
- **Not on the path of sales proceeds:** Salla's store balance, which Salla states is for its own services (DRF-PAY-19), with its deposits (DRF-PAY-56 to DRF-PAY-59).
- **Events:** these rows name none. The events that mark each step are the money events' record, kept by another part.
- **WooCommerce:** no WooPayments transaction was captured. WooCommerce's path is held from the Stripe account and the balance on (DRR-PAY-60, DRR-PAY-8, DRF-PAY-17, DRF-PAY-18).
- **BigCommerce:** its own payments are built on PayPal (DRR-PAY-60), first payments wait up to 21 days before payout (DRR-PAY-30), and payments taken outside it are recorded as transactions (DR-PAY-1). No BigCommerce balance is cited: its statements that balance and payout reporting are in its Money Dashboard (BC-C-025/where/BC-S-0141, BC-C-025/reason/BC-S-0149) have no cite key.
- Open on question 1: DRR-PAY-11, DRF-PAY-24, DRF-PAY-26, DRF-PAY-60, DRR-PAY-61, DRR-PAY-62 and DRA-PAY-13. Shopify's cells read again in part 5 of the not-held reading now hold DRR-PAY-10, DRF-PAY-28, DRF-PAY-61, DRS-PAY-27 and DRR-PAY-64 (below).

## What the evidence did not allow

- Zid's statement that it may hold funds for repeated chargebacks (ZD-S-0581) is cited in DRR-PAY-15 by a phrase.
- Salla's statement S01-SA-161 lists the withdrawal of the store balance and the transfer of the electronic payments balance as needing verification. DRR-PAY-16 cites the first, and DRR-PAY-26 carries the condition for payouts.

## What the added pass read and found

- The added pass read every (b′) statement of [`select/money-PAY-statements.tsv`](../../select/money-PAY-statements.tsv): 1,343 in all, BigCommerce 204, WooCommerce 512 and Shopify 627. Of them 34, 76 and 45 have no cite key and are not cited.
- Across DR-PAY-1 to DR-PAY-5 it cited 106 statements: 30 fill a cell of an existing row (24 rows), and 76 support the 39 rows it added. The other 1,237 were left: most concern payment methods, wallets, providers' lists, point of sale, cards, credit, bill pay, accounting apps, the providers' connection, the money events and the scopes, which belong to other records or to none of this run.
- A `not held` in a BigCommerce or WooCommerce cell now says that neither the extract rows nor the (b′) statements hold the item. It still says nothing of what those platforms hold beyond both.
- For this record:
  - BigCommerce: 2 statements cited, 1 in a cell (DRR-PAY-15) and 1 in a new row (DRR-PAY-60).
  - WooCommerce: 6 statements cited, 4 in cells (DRR-PAY-8, DRR-PAY-14, DRR-PAY-15) and 2 in new rows (DRR-PAY-60, DRR-PAY-64). Its statement that a negative balance from fraud or chargebacks is the merchant's to bear (WC-C-007/responsible/WC-S-0650) has no cite key.
  - Shopify: 7 statements cited, 2 in cells (DRR-PAY-13, DRR-PAY-15) and 5 in new rows (DRR-PAY-60 to DRR-PAY-62). Its Global-e statements are the market's record's (DRR-MKS-4). Shopify's statements on the reserve's terms (an expiry date, terms sent by email, no interest on held funds) are held by DRR-PAY-14's Shopify cell and were left.

## Proposed records

- **The amount held for another party** (Salla's instant settlement): it has its own id, amount, order reference and four states, and its money goes to a partner, not to the merchant. It is kept under the balance for now.
- **The payments account:**
  - Shopify's `ShopifyPaymentsAccount`, ZidPay's `zidpay/details` and WooPayments' `payments/accounts` each have an id of their own.
  - Each holds the account's country, default currency, payout settings, statement descriptors and onboarding state.
  - Its balance is here and its payout settings are in DR-PAY-3. Its owner and verification fields are the owner's record's.
- **The platform's money account for the merchant** (Shopify Balance): Shopify states it is a money management account the merchant receives on activating Shopify Payments, where payouts arrive earlier than at a bank (DRR-PAY-70), from which Capital repayments are withdrawn, and which closes if Shopify Payments is deactivated. It is not the payments balance (DRF-PAY-17).
- **The dispute:**
  - Shopify's `ShopifyPaymentsDispute` has an id, an amount, an evidence deadline and states.
  - Zid's `zidpay/details` answer has `chargebacks[]`, and its dashboard has a chargeback dispute route.
  - Salla shows the share of payments held by issuing banks for disputes.
  - The money a lost dispute takes is in DR-PAY-4 (DRR-PAY-46), and the amount taken when the chargeback is made (DRR-PAY-78).
  - The added pass found WooCommerce's statements on disputes too: a dispute is a cardholder contesting a payment, the card issuer decides it, and the amount and a fee are withdrawn at once.

## Shopify's not-held cells read again (part 5 of the not-held reading)

Each row's outcome, steps and note are in [`studies/class-model/domain/review/shopify-not-held-run5.tsv`](../../review/shopify-not-held-run5.tsv); where each row left `not held` was looked for, in [`studies/class-model/domain/review/not-held-reads-part5.tsv`](../../review/not-held-reads-part5.tsv). Every basis and `meanings` below is a reading, for the review.

- **Held as itself:** DRA-PAY-5 (a staff member with permission to view payouts; the permission's own row is STO's), DRF-PAY-19 (the billing account's balance, used against Shopify's own bills: `declared meaning: salla, shopify`, `differ`), DRF-PAY-57 (the types of billing account credits), DRF-PAY-61 (the fee on each balance transaction), DRR-PAY-10 (a manual payment method, arranged outside Shopify), DRR-PAY-12 (Bank Deposit, its details shown at checkout; Shopify in a `role` group beside Salla's and Zid's declared meaning, `same`), DRR-PAY-64 (a negative balance cleared by a debit of the bank account: `declared meaning: woocommerce, shopify`, `same`; the country pages that state no debit are read as a narrower scope, not a contradiction), DRS-PAY-27 (the Shopify Payments account on hold). Each other basis is `role`; `meanings` `differ` except DRS-PAY-27 (`same`).
- **Held another way:** Shopify Collective's debits and payments to suppliers are balance transaction types, `elsewhere in its model`: DRF-PAY-28 (SHOPIFY_COLLECTIVE_DEBIT, `same`), DRS-PAY-15 (SHOPIFY_COLLECTIVE_CREDIT, `same`), DRS-PAY-16 (SHOPIFY_COLLECTIVE_DEBIT_REVERSAL, `differ`: its cause is not stated); DRS-PAY-13 is the Collective order's payment status Payment pending (`differ`: not yet debited); DRR-PAY-17 is a Shopify Balance account's daily transfer limit (`differ`). DRA-PAY-4 is held as itself: installing Shopify Collective, Shopify's own app, turns on its automatic payments, a difference of meaning from a partner's app (settled after step 6's second reader; it was logged as an extension it names). All `role`.
- **Held in another row:** DRF-PAY-18 (DRF-PAY-17: Shopify states no pending part of the balance apart), DRF-PAY-62 (DRS-PAY-27: payouts stop while the account is on hold).
- **Not held, a reading:** DRF-PAY-59 and DRS-PAY-12 are movements of the store balance kept for the platform's own services (DRF-PAY-19). DRF-PAY-56's pointer, ShopifyPaymentsBalanceTransaction.amount, was read: it is a movement of the Shopify Payments balance of sales (DRF-PAY-20), so it is not joined; read again, DRF-PAY-56 is held by a credit to Shopify's billing account, the balance for its own services. DRR-PAY-16 is not held for the same reason. Also not held: DRF-PAY-60, DRR-PAY-9, DRR-PAY-11, and DRR-PAY-18, whose Shopify item is DRF-PAY-28's. Read again, DRA-PAY-3 is held through Shopify Collective, Shopify's own app.
