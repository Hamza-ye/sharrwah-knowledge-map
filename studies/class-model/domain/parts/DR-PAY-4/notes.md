# DR-PAY-4: the charge (fees, app charges and other charges on the money's path)

## Identifiers used

- Shopify, Admin GraphQL 2026-10: `TransactionFee` (from the hop of `OrderTransaction.fees`), `AppSubscription`, `AppUsageRecord` and `AppPurchaseOneTime`, with one hop: `AppSubscriptionStatus`, `AppPurchaseStatus` and `AppSubscriptionLineItem`. From the skeleton: `AppRecurringPricing` and `AppUsagePricing`. Also four values of `ShopifyPaymentsTransactionType` and `ShopifyPaymentsBalanceTransaction.fee`.
- Salla: `GET /apps/{app_id}/subscriptions`, `POST /apps/subscriptions/{subscription_id}/renew` and `POST /apps/balance`, and the answer `GET api.salla.dev/admin/v2/marketplace/merchant/subscriptions`. `POST /admin/v2/subscriptions/{subscription_id}/charge` was selected as an app charge, but no row cites it. Its description says a charge creates a cart from the subscription's items, processes the payment through the configured gateway and creates a final order. That makes it the buyer's recurring payment on a recurring order, not an app's charge to the merchant. It belongs with the order and the payment transaction, not with this record.
- Zid: the answers `GET hermod.zid.sa/v1/managers/market/apps/active` and `GET hermod.zid.sa/v1/managers/store/zidpay/deposits`, and statements.
- WooCommerce: the WooPayments answers `accounts` (its fee table) and `deposits/overview-all` (the fee on a payout).
- BigCommerce: nothing was selected for this record in the first run. The added pass (b′) cites its statements on processing rates, its fee on outside providers and Unified Billing, by key in each row's evidence.

## cap_ids (a reading)

- CM-PAY-007: payment fees. CM-PLN-003: the platform's fee on the merchant's sales. CM-APP-003: app charges billed through the platform.
- CM-PAY-009: disputes and chargebacks. CM-PAY-026: financing repaid from sales. CM-PAY-029: the cash-on-delivery fee.
- CM-MKS-007 (added in the added pass): the fee to convert a payment's currency (DRR-PAY-81, DRR-PAY-82).

## The record's root types (a reading)

- The charge is a grouping. Each platform holds charges in different records:
  - Shopify: `TransactionFee` on an order transaction, and the app's charge records `AppSubscription`, `AppUsageRecord` and `AppPurchaseOneTime`.
  - Salla: an app subscription's price, tax and owed balance, and the electronic payment fees, stated as set by the payment services contract.
  - Zid: an app's active subscription, and the fee on each deposit.
  - WooCommerce: WooPayments' fee table per payment method, and the fee on a payout.
- Charges whose money goes to different parties are kept apart: to the platform (processing fees, the platform's bills, its share of app charges), to an app's partner (app charges), to a carrier (labels, cash on delivery), and to a lender (financing).

## Class items Shopify alone holds

10 rows: DRF-PAY-48, DRS-PAY-21, DRS-PAY-23, DRS-PAY-24, DRS-PAY-25, DRS-PAY-26, DRA-PAY-8 and DRR-PAY-35; and, from the added pass, DRR-PAY-75 and DRR-PAY-83. DRS-PAY-21 is Shopify's alone since the review dropped Zid's cell. DRR-PAY-47 is no longer Shopify's alone: the added pass found WooCommerce's dispute fee.

## Extract rows left at their keys

- 40 of the 317 extract rows counted to this record are cited. After the review, DRF-PAY-72 and DRF-PAY-73 cite four more, and DRS-PAY-21 no longer cites Zid's `pending_consent`.
- The other 277 stay at their keys: Shopify 27, Salla 211 and Zid 39. Zid's `trial_ends_at` (null seen) is among them.
- Most of the Salla rows are the app subscription's categories, features and coupon. They appear twice, once under the subscription details and once under the renewal answer, which repeats the schema. The rest are the marketplace answer's actions and product.

## Readings

The basis names each holder's group (re-based on 13 December). No `meanings` changed.

- DR-PAY-4 (declared meaning: shopify, salla; role: zid, woocommerce; differ): the platforms hold different charge records (above).
- DRF-PAY-39 (declared meaning: shopify, zid; role: salla, woocommerce; same, since the review): a fee per payment. Shopify's transaction fee and Zid's fee on the operation's total. Salla's quoted item is the tooltip of a total that includes the electronic payment fees and a purchase-experience fee, not a per-payment processing fee, so Salla is joined by role. WooCommerce's fee table is seen in an instance.
- DRF-PAY-40 (role: shopify, woocommerce; same): WooCommerce's rate and fixed part are seen in an instance. Zid's fee table (ZD-S-0575) still has no cite key.
- DRF-PAY-41 (declared meaning: shopify, salla; same): the tax charged on the fee, and Salla's VAT at 15% on the total fees.
- DRF-PAY-42 (role: zid, woocommerce; same): the fee on a payout, both seen in an instance. WooCommerce's cell cites the fee amount since the review; its percentage is beside it.
- DRF-PAY-43 (declared meaning: shopify, salla; role: zid; differ, since the review): Shopify's amount charged every billing interval, and Salla's "Original Plan Price", which is the price of any plan type, one-time included. Zid is seen in an instance.
- DRF-PAY-45 (declared meaning: shopify, salla, zid; differ): Shopify records each usage charge as its own record, but Salla and Zid keep an outstanding balance that the app's partner updates.
- DRF-PAY-46, DRF-PAY-47, DRS-PAY-21 and DRS-PAY-22 (role; same):
  - Salla's one-time plan type has no description, and the Salla and Zid statuses are seen only in an instance.
  - DRS-PAY-21 no longer holds Zid's `pending_consent`: the flag sits on the installation, not on the subscription, and nothing states it concerns a charge. Zid's subscription holds a `pending_charge` of its own (DRF-PAY-73, null seen).
  - Salla's marketplace subscription, a Salla Team plan in the demo store, is read as the merchant's subscription to an app or service.
- DRA-PAY-9 (declared meaning: salla, zid; role: shopify; same): Salla's and Zid's partners update the outstanding balance of a usage plan. Shopify's idempotency key shows the client creates the charge, but does not describe reporting usage.
- DRF-PAY-72 (role: salla, zid; same): the kind of an app's plan. Salla's plan types (free, once, recurring, on_demand) and Zid's two flags, recurring and usage-based. Whether Salla's `on_demand` is a usage plan is not stated.
- DRR-PAY-33 (declared meaning: shopify, salla, zid; same): app charges are collected through the platform. Shopify's active purchases are charged to the merchant and paid out to the partner; Salla's payment for a paid app goes through Salla; Zid keeps app charges within its plans.
- DRR-PAY-40 (declared meaning: shopify, zid; same):
  - Shopify's balance transaction carries the gross, the processing fees and the net that affects the balance. Zid deducts the fees from the collected amounts.
  - Shopify's item changed in the re-base, from the movement's fee (ShopifyPaymentsBalanceTransaction.fee) to the movement itself, whose description states the deduction.
- DRR-PAY-42 (role: salla, zid; same): Zid states the fee is taken from the collected amounts before transfer. Salla's statement says only what the fee includes, so the row stays role.
- DRR-PAY-43 and DRR-PAY-45 (role: shopify, salla): Shopify's types are described by their names alone. DRR-PAY-43's meanings are same, and DRR-PAY-45's differ: Shopify takes its bills from the payments balance, but Salla takes its services from the store balance, which is not the sales balance.
- DRR-PAY-46 and DRR-PAY-48 (declared meaning: salla, zid; role: shopify; same): Salla and Zid state that a lost dispute's amount, and a financing repayment, are taken from the merchant. Shopify's types are described by their names alone.

## Readings of the added pass (b′)

The pass changed no other run's cell. It filled empty cells and revised `basis` and `meanings` to take the new holders in.

- DRF-PAY-40 (role: shopify, woocommerce, bigcommerce; same): BigCommerce's card processing rate per plan, a percentage and 30 cents, on its BigCommerce Payments page.
- DRF-PAY-74 (declared meaning: shopify, bigcommerce; same): a fee the platform charges on sales paid through a provider other than its own payments: Shopify's third-party transaction fees, and BigCommerce's fee on providers outside its embedded list, which BigCommerce states it charges itself, apart from the provider's fees.
- DRR-PAY-73 (role: shopify, bigcommerce; same): the fee depends on the plan. BigCommerce's pricing row is labelled "Surcharge rate", 2%, 1%, 0.6% and 0% by plan, beside "No additional transaction fees to use leading payment gateways"; reading it as this fee is the row's reading.
- DRR-PAY-74 (declared meaning: shopify, bigcommerce; same): no such fee with the platform's own payments or its leading gateways; at Shopify, nor on point-of-sale orders or manual methods.
- DRR-PAY-33 (declared meaning: shopify, salla, zid, bigcommerce, woocommerce; same): BigCommerce's Unified Billing puts app charges on the BigCommerce invoice, for the partners' apps the merchant opts into; WooCommerce collects the price of its marketplace's products.
- DRR-PAY-34 (declared meaning: salla, shopify, woocommerce; same): Shopify takes 15% of app revenue above the first USD 1 million; WooCommerce pays the partner 70% of net revenue.
- DRA-PAY-15 (declared meaning: shopify, bigcommerce; same): both collect the app's charge and pay the partner. BigCommerce states it acts as the partners' collection agent, through its payment processor; Shopify does not state in what capacity.
- DRR-PAY-37 (declared meaning: zid, shopify; same): Shopify's payment rates vary by plan and market.
- DRR-PAY-40 (declared meaning: shopify, zid, woocommerce; same): WooCommerce deducts its fees from each payment.
- DRR-PAY-47 (role: shopify, woocommerce; same): WooCommerce's dispute fee, imposed by card networks and passed through the processor to the account.
- DRR-PAY-48 (declared meaning: salla, zid, woocommerce; role: shopify; same): WooCommerce's financing, through Stripe Capital, repaid by a percentage of transactions.
- DRR-PAY-76 (declared meaning: woocommerce, shopify; same): the fee varies with the business's and buyer's country, the currency and the method; Shopify's international card rates and its premium on Shop Pay and local methods.
- DRR-PAY-78 (declared meaning: shopify, woocommerce; same): the disputed amount is taken when the chargeback is made. It is kept apart from DRR-PAY-46, a lost dispute's amount.
- DRR-PAY-79 (declared meaning: shopify, woocommerce; same): an outside provider's own fees.
- A payment provider's revenue share with the platform (Shopify's payments developers, WooCommerce's partners on total payments volume) is written by the other part in the provider connection's record (DRR-EXT-12), so it is not written here; the id after DRR-PAY-79 is left unused.
- DRR-PAY-81 (declared meaning: shopify, woocommerce; same): a currency conversion fee on the merchant. Shopify charges it when selling in local currencies, calculated on the gross order amount from 6 April 2026; WooCommerce when the payment's currency matches no bank account, on the converted order total. DRR-PAY-82 (BigCommerce alone) is the buyer's conversion fee, a different party, so it is kept apart.
- DRR-PAY-84 (declared meaning: woocommerce, shopify; differ): WooCommerce refunds a marketplace purchase within 30 days; Shopify sends the merchant to the app's developer.
- DRR-PAY-75 and DRR-PAY-83 (Shopify alone): the processor collects the processing fee on Shopify's behalf; an app on the Shopify App Store must bill through Shopify. DRR-PAY-77 (WooCommerce alone): the fee is not returned on a refund.

## Question 5: charges on the money's path

- **A processing fee on each payment** (DRF-PAY-39: Shopify and Zid by their descriptions; Salla, whose stated total also includes a purchase-experience fee, and WooCommerce by role):
  - A percentage rate and a fixed part, at Shopify, WooCommerce and BigCommerce (DRF-PAY-40); Zid's fee table has no cite key.
  - Tax on the fee, at Shopify and Salla (DRF-PAY-41).
  - Collected by deduction from the proceeds before they reach the balance, as Shopify, Zid and WooCommerce state (DRR-PAY-40); at Shopify the processor collects it on Shopify's behalf (DRR-PAY-75). WooCommerce does not return it on a refund (DRR-PAY-77).
  - It depends on the plan at Zid and Shopify (DRR-PAY-37), and on the countries, the currency and the method at WooCommerce and Shopify (DRR-PAY-76). At Zid it may change at any time (DRR-PAY-38), and the merchant does not pass it on to the cardholder (DRR-PAY-39).
  - An outside provider charges its own fees, at Shopify and WooCommerce (DRR-PAY-79).
  - Salla states no platform commission on the merchant's sales. Beside it, Salla's fee statements name a purchase-experience fee in both its electronic and its cash-on-delivery fees, whose payee no row states (DRR-PAY-36).
- **A fee on each payout**, seen at Zid and WooCommerce (DRF-PAY-42), and stated by Zid as taken from the deposit (DRR-PAY-41).
- **The platform's fee on sales through an outside provider,** at Shopify and BigCommerce, a percentage of sales by plan (DRF-PAY-74, DRR-PAY-73), not charged with the platform's own payments or its leading gateways (DRR-PAY-74). How it is collected is not stated in the rows: BigCommerce's statement that it is a monthly fee (BC-C-026/decides/BC-S-0154) has no cite key.
- **A payment provider's revenue share with the platform,** at Shopify and WooCommerce (DRR-EXT-12, the provider connection's record).
- **App charges:**
  - The kinds: recurring (DRF-PAY-43, whose Salla price is of any plan type), usage (DRF-PAY-45), one-time (DRF-PAY-46), and the tax on them (DRF-PAY-44). Salla and Zid name the kind on the plan or subscription (DRF-PAY-72).
  - All five state they are collected through the platform (DRR-PAY-33): on the platform's invoice at Shopify and BigCommerce (BigCommerce for partners in Unified Billing), and as the marketplace's price at WooCommerce. Shopify requires it of App Store apps (DRR-PAY-83). The platform collects and pays the partner, BigCommerce as the partners' agent (DRA-PAY-15). At Shopify, after the merchant approves (DRA-PAY-8, DRS-PAY-21). Zid's subscription holds a pending charge (DRF-PAY-73). Usage is reported by the app (DRA-PAY-9), with a cap at Shopify (DRR-PAY-35).
  - The platform keeps a share at Salla, Shopify and WooCommerce (DRR-PAY-34).
  - A paid charge is refunded by WooCommerce within 30 days, or at Shopify on request to the developer (DRR-PAY-84).
  - At Salla, a partner renews an externally billed add-on itself (DRA-PAY-10).
- **Cash on delivery:** a fee taken from the collected amounts before they are paid out (DRR-PAY-42). At Salla, the fee the buyer pays can be set above or below the carrier's (DRT-PAY-7).
- **Shipping labels:** their cost is taken from the merchant's balance (DRR-PAY-43, DRT-PAY-6), and Salla deducts its commission before paying the carrier (DRR-PAY-44).
- **The platform's own bills,** paid from a balance it holds (DRR-PAY-45).
- **Disputes:** a lost dispute's amount is taken from the merchant (DRR-PAY-46); at Shopify and WooCommerce the disputed amount is taken when the chargeback is made (DRR-PAY-78); Shopify and WooCommerce charge a dispute fee (DRR-PAY-47).
- **Financing:** a repayment is taken from the merchant's sales before payout, 25% of net sales per payment at Salla, a percentage of transactions at WooCommerce (DRR-PAY-48).
- **Pay-later providers:** their fees are set by their own agreement with the merchant (DRR-PAY-49).
- **Currency conversion:** a rate the payment side applies (DRR-PAY-52), the gain or loss it makes on a transaction (DRF-PAY-54), a conversion fee on the merchant at Shopify and WooCommerce (DRR-PAY-81), and at BigCommerce a fee the buyer pays outside the platform (DRR-PAY-82).
- **Not a charge on the merchant:** Salla's subscription charge (`POST /admin/v2/subscriptions/{subscription_id}/charge`) is the buyer's recurring payment, so it is not among these charges.
- **Shopify's other movement types:** shipping label adjustments, customs duty, import tax, referral fees and others are left at their keys.
- Open on question 5: DRF-PAY-44, DRA-PAY-8, DRA-PAY-10, DRS-PAY-21, DRR-PAY-35, DRR-PAY-36, DRR-PAY-39, DRR-PAY-44, DRR-PAY-75, DRR-PAY-83 and DRF-PAY-54.

## What the evidence did not allow

- Zid's fee table on its ZidPay page (ZD-S-0575: 1% + 1 SAR, 2.3% + 1 SAR, 3.3% + 1 SAR, all fees exclude VAT) and Zid's statement that an app plan's payment is completed through Zid before activation (ZD-S-0684) still have no cite key after the re-pin: the quote is on no line, nor one run of lines, of the page's captures. They are named here, not cited.
- Salla's shipping label setting (SA-E-238fc01b) is now cited through its translations. DRT-PAY-6 quotes its first option, From store balance and online payments; the other option is from store balance only.

## What the added pass read and found

- The added pass read every (b′) statement of [`select/money-PAY-statements.tsv`](../../select/money-PAY-statements.tsv): 1,343 in all, BigCommerce 204, WooCommerce 512 and Shopify 627. Of them 34, 76 and 45 have no cite key and are not cited.
- Across DR-PAY-1 to DR-PAY-5 it cited 106 statements: 30 fill a cell of an existing row (24 rows), and 76 support the 39 rows it added. The other 1,237 were left: most concern payment methods, wallets, providers' lists, point of sale, cards, credit, bill pay, accounting apps, the providers' connection, the money events and the scopes, which belong to other records or to none of this run.
- A `not held` in a BigCommerce or WooCommerce cell now says that neither the extract rows nor the (b′) statements hold the item. It still says nothing of what those platforms hold beyond both.
- For this record:
  - BigCommerce: 8 statements cited, 2 in cells (DRF-PAY-40, DRR-PAY-33) and 6 in new rows (DRF-PAY-74, DRR-PAY-73, DRR-PAY-74, DRR-PAY-82, DRA-PAY-15). Its plan-row rates for outside providers (BC-C-026/decides/BC-S-0152) and its statement that embedded providers carry no BigCommerce fee while the provider's own fees still apply (BC-C-026/responsible/BC-S-0159) have no cite key.
  - WooCommerce: 11 statements cited, 4 in cells (DRR-PAY-33, DRR-PAY-34, DRR-PAY-40, DRR-PAY-47, DRR-PAY-48) and 7 in new rows. Its statement on transaction and dispute fees (WC-C-012/responsible/WC-S-0649) has no cite key.
  - Shopify: 17 statements cited, 2 in cells (DRR-PAY-34, DRR-PAY-37) and 16 in new rows (one statement in both). Its plan table's card rates are held by DRF-PAY-40's Shopify cell and were left; its Shopify Credit fee and Balance earnings rate are not charges on the money's path and were left.

## Proposed record

None beyond those in the notes of DR-PAY-2 (the dispute).

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- DRF-PAY-74: Salla stays `not held`: the Merchant API's operations do not list the platform's fees to the merchant.
- Label rule: Shopify moves to `role` in DRF-PAY-39 (established to inferred) and DRF-PAY-45.
- DRR-PAY-90 (new): Unified Billing needs a partner with approved status (BC-S-0174).
- New row DRR-PAY-90 now has a Shopify holder; the merge computes its status.
