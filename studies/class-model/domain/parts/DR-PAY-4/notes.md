# DR-PAY-4: the charge (fees, app charges and other charges on the money's path)

## Identifiers used

- Shopify, Admin GraphQL 2026-10: `TransactionFee` (from the hop of `OrderTransaction.fees`), `AppSubscription`, `AppUsageRecord` and `AppPurchaseOneTime`, with one hop: `AppSubscriptionStatus`, `AppPurchaseStatus` and `AppSubscriptionLineItem`. From the skeleton: `AppRecurringPricing` and `AppUsagePricing`. Also four values of `ShopifyPaymentsTransactionType` and `ShopifyPaymentsBalanceTransaction.fee`.
- Salla: `GET /apps/{app_id}/subscriptions`, `POST /apps/subscriptions/{subscription_id}/renew` and `POST /apps/balance`, and the answer `GET api.salla.dev/admin/v2/marketplace/merchant/subscriptions`. `POST /admin/v2/subscriptions/{subscription_id}/charge` was read and not used. It creates a cart from the subscription's items, processes the payment through the configured gateway and creates a final order. So it reads as a customer's subscription to the store's products, not a charge on the merchant (a reading).
- Zid: the answers `GET hermod.zid.sa/v1/managers/market/apps/active` and `GET hermod.zid.sa/v1/managers/store/zidpay/deposits`, and statements.
- WooCommerce: the WooPayments answers `accounts` (its fee table) and `deposits/overview-all` (the fee on a payout).
- BigCommerce: nothing was selected for this record.

## cap_ids (a reading)

- CM-PAY-007: payment fees. CM-PLN-003: the platform's fee on the merchant's sales. CM-APP-003: app charges billed through the platform.
- CM-PAY-009: disputes and chargebacks. CM-PAY-026: financing repaid from sales. CM-PAY-029: the cash-on-delivery fee.

## The record's root types (a reading)

- The charge is a grouping. Each platform holds charges in different records:
  - Shopify: `TransactionFee` on an order transaction, and the app's charge records `AppSubscription`, `AppUsageRecord` and `AppPurchaseOneTime`.
  - Salla: an app subscription's price, tax and owed balance, and the electronic payment fees, stated as set by the payment services contract.
  - Zid: an app's active subscription, and the fee on each deposit.
  - WooCommerce: WooPayments' fee table per payment method, and the fee on a payout.
- Charges whose money goes to different parties are kept apart: to the platform (processing fees, the platform's bills, its share of app charges), to an app's partner (app charges), to a carrier (labels, cash on delivery), and to a lender (financing).

## Class items Shopify alone holds

8 rows: DRF-PAY-48, DRS-PAY-23, DRS-PAY-24, DRS-PAY-25, DRS-PAY-26, DRA-PAY-8, DRR-PAY-35 and DRR-PAY-47.

## Extract rows left at their keys

- 37 of the 317 extract rows counted to this record are cited.
- The other 280 stay at their keys: Shopify 27, Salla 212 and Zid 41.
- Most of the Salla rows are the app subscription's categories, features and coupon. They appear twice, once under the subscription details and once under the renewal answer, which repeats the schema. The rest are the marketplace answer's actions and product.

## Readings

- DR-PAY-4 (role, differ): the platforms hold different charge records (above).
- DRF-PAY-39 (role, same): a fee per payment. Shopify records one per transaction, Salla and Zid state it, and WooCommerce's fee table is seen in an instance.
- DRF-PAY-40 and DRF-PAY-41 (role, same): Shopify's rate and flat fee with WooCommerce's, and Shopify's tax on the fee with Salla's statement of VAT on the total fees.
- DRF-PAY-42 (role, same): the fee on a payout, Zid's and WooCommerce's, both seen in an instance.
- DRF-PAY-43, DRF-PAY-46, DRF-PAY-47, DRS-PAY-21 and DRS-PAY-22 (role, same): Zid's and Salla's values are seen only in an instance. Salla's one-time plan type has no description. Zid's `pending_consent` flag is read as an app awaiting the merchant's consent. Salla's marketplace subscription (a Salla Team plan in the demo store) is read as the merchant's subscription to an app or service.
- DRF-PAY-45 (role, differ): Shopify records each usage charge as its own record. Salla and Zid keep an outstanding balance that the app's partner updates.
- DRA-PAY-9 (role, same): the app reports the usage it charges for, in all three.
- DRR-PAY-33, DRR-PAY-40, DRR-PAY-42, DRR-PAY-43, DRR-PAY-46 and DRR-PAY-48 (role, same): Salla and Zid state each rule in a statement. Shopify's cell is a type or status whose description is the type's name alone, except in DRR-PAY-33 and DRR-PAY-40.
- DRR-PAY-45 (role, differ): Shopify takes its bills from the payments balance. Salla takes its services from the store balance, which is not the sales balance.

## Question 5: charges on the money's path

- **A processing fee on each payment** (DRF-PAY-39):
  - It has a percentage rate and a fixed part (DRF-PAY-40) and tax on the fee (DRF-PAY-41).
  - It is collected by deduction from the proceeds before they reach the balance (DRR-PAY-40).
  - At Zid it depends on the plan (DRR-PAY-37) and may change at any time (DRR-PAY-38), and the merchant does not pass it on to the cardholder (DRR-PAY-39).
  - Salla states no platform commission on the merchant's sales (DRR-PAY-36).
- **A fee on each payout**, applied to the deposit and taken from it (DRF-PAY-42, DRR-PAY-41).
- **App charges:**
  - The kinds: recurring (DRF-PAY-43), usage (DRF-PAY-45), one-time (DRF-PAY-46), and the tax on them (DRF-PAY-44).
  - They are collected through the platform (DRR-PAY-33) after the merchant approves (DRA-PAY-8, DRS-PAY-21), with usage the app reports (DRA-PAY-9), a cap at Shopify (DRR-PAY-35), and the platform's share at Salla (DRR-PAY-34).
  - At Salla, a partner renews an externally billed add-on itself (DRA-PAY-10).
- **Cash on delivery:** a fee taken from the collected amounts before they are paid out (DRR-PAY-42). At Salla, the fee the buyer pays can be set above or below the carrier's (DRT-PAY-7).
- **Shipping labels:** their cost is taken from the merchant's balance (DRR-PAY-43, DRT-PAY-6), and Salla deducts its commission before paying the carrier (DRR-PAY-44).
- **The platform's own bills,** paid from a balance it holds (DRR-PAY-45).
- **Disputes:** a lost dispute's amount is taken from the merchant (DRR-PAY-46), and Shopify has a chargeback fee (DRR-PAY-47).
- **Financing:** a repayment is taken from the merchant's sales before payout, 25% of net sales per payment at Salla (DRR-PAY-48).
- **Pay-later providers:** their fees are set by their own agreement with the merchant (DRR-PAY-49).
- **Currency conversion:** a rate the payment side applies (DRR-PAY-52), and the gain or loss it makes on a transaction (DRF-PAY-54).
- **Shopify's other movement types:** shipping label adjustments, customs duty, import tax, referral fees and others are left at their keys.
- Open on question 5: DRF-PAY-44, DRA-PAY-8, DRA-PAY-10, DRR-PAY-34, DRR-PAY-35, DRR-PAY-36, DRR-PAY-37, DRR-PAY-38, DRR-PAY-39, DRR-PAY-41, DRR-PAY-44, DRR-PAY-47, DRR-PAY-49 and DRF-PAY-54.
- BigCommerce: these rows state nothing of its charges.

## What the evidence did not allow

- Zid's fee table on its ZidPay page (ZD-S-0575: 1% + 1 SAR, 2.3% + 1 SAR, 3.3% + 1 SAR, all fees exclude VAT) and Zid's statement that an app plan's payment is completed through Zid before activation (ZD-S-0684) both have no cite key: the quote is on no single line of the page's captures. They are named here, not cited.
- Salla's shipping label setting (SA-E-238fc01b) renders its options from translations that its cited source does not hold. DRT-PAY-6 quotes the setting's id, `shipping-label-deduction`. The options it renders are from store balance and online payments, or from store balance only.

## Proposed record

None beyond those in the notes of DR-PAY-2 (the dispute).
