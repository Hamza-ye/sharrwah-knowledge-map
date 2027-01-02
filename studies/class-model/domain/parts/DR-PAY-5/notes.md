# DR-PAY-5: the money amount and its currency

## Identifiers used

- Shopify, Admin GraphQL 2026-10: `MoneyV2`, `MoneyBag` and `CurrencyCode`, and the currency fields of `OrderTransaction` (`settlementCurrency`, `settlementCurrencyRate`, `currencyExchangeAdjustment`, `amountRoundingSet`).
- Salla: `GET /currencies`, `GET /currencies/available`, and the amount and currency of `GET /transactions` and `PUT /transactions/{transaction_id}`.
- Zid: the amount objects of the answer `GET hermod.zid.sa/v1/managers/store/zidpay/deposits`, and statements.
- WooCommerce 11.2.1: `WC_REST_Data_Currencies_Controller`, and the WooPayments `accounts` answer's store currencies.
- BigCommerce: the answer `GET store-w5pamplexj.mybigcommerce.com/admin/services/public/stores/w5pamplexj/v2/currencies`.

## cap_ids (a reading)

- CM-MKS-005: the store's currency.
- CM-MKS-006: prices in the buyer's currency.
- CM-MKS-007: currency conversion.

## The record's root types (a reading)

- Shopify: `MoneyV2`, a decimal amount with its `CurrencyCode`. `MoneyBag` pairs the shop's currency with the buyer's (presentment) currency.
- Salla: a number with its currency beside it, as in `Transaction.total`, and the store's currency list (`Currencies`).
- Zid: an object with a value and an ISO currency, seen in an instance.
- WooCommerce: a currency list with ISO 4217 codes. Its amounts, as in the refund, are strings with no currency of their own.
- BigCommerce: a store currency with its code, exchange rate, decimal places and flags, seen in an instance.

## Class items Shopify alone holds

5 rows: DRF-PAY-52, DRF-PAY-54 and DRF-PAY-55; and, from the added pass, DRR-PAY-86 and DRR-PAY-87. DRF-PAY-53 is no longer Shopify's alone: the added pass found BigCommerce's settlement currency.

## Extract rows left at their keys

- 19 of the 239 extract rows counted to this record are cited.
- The other 220 stay at their keys: Shopify 168, Salla 38, WooCommerce 2 and BigCommerce 12.
- The review's corrections add six citations outside these counts: Shopify's `Shop.currencySettings` (from the skeleton), `Shop.currencyCode` and three `CurrencySetting` fields (by keys built in [`domain_keys.py`](../../../../../method/domain_keys.py)'s form), and Zid's order currency code.
- The Shopify rows are almost all the 163 values of `CurrencyCode`. BigCommerce's are the currency's display tokens, decimal places and country.

## Readings

The basis names each holder's group (re-based on 13 December). No `meanings` changed.

- DR-PAY-5 (role: all five; same): each holder keeps an amount with a currency. Salla's and WooCommerce's schemas give no description, and Zid and BigCommerce are seen only in an instance.
- DRF-PAY-49 and DRF-PAY-50 (declared meaning: shopify, salla; role: zid; same): Shopify's MoneyV2 amount and currency code, and Salla's transaction amount value and its currency value. Zid's amount object is seen in an instance.
- DRF-PAY-51 (declared meaning: shopify, salla, zid, woocommerce; role: bigcommerce; same, re-based after the review):
  - Shopify's `CurrencyCode` names ISO 4217. WooCommerce's code is an ISO4217 currency code. Salla's available currency code is described as the International Organization for Standardization's three-letter code for a currency, and Zid's order currency code as an ISO currency code.
  - `standard` needs each platform to name the same external list, and Salla's and Zid's descriptions do not name 4217. All four describe a three-letter ISO currency code, so they join by `declared meaning`.
  - Zid's cell is the order's currency code (DR-ORD-1's identifier), held since the review; the deposits answer's `currencyIso` (DRF-PAY-50) is the same kind of value, seen in an instance.
  - BigCommerce's code, OMR seen, names no list and joins by `role`.
  - Shopify's list also holds legacy and non-standard codes (USDC, XXX for an unrecognized currency).
- DRT-PAY-8 (declared meaning: shopify, salla, zid; role: bigcommerce, woocommerce; same): Shopify's presentment currency settings, each enabled or not (held since the review), Salla's currency status, enabled or disabled, and Zid's store-supported currencies. BigCommerce and WooCommerce are seen in an instance.
- DRT-PAY-9 (declared meaning: shopify, zid; role: woocommerce, bigcommerce; same): Shopify's `Shop.currencyCode`, "The three letter code for the currency that the shop sells in." (held since the review), and Zid's default currency (ZD-S-0813). WooCommerce and BigCommerce are seen only in an instance.
- DRT-PAY-10 (declared meaning: shopify, salla; role: bigcommerce; same): Shopify's manual rate, applied when converting from the shop's currency, and the date its active rate, automatic or manual, was last changed (held since the review); Salla's prices set automatically by the current exchange rate. Reading both as a currency's exchange rate, set by hand or automatically, is the row's reading. BigCommerce's exchange rate is seen in an instance.
- DRT-PAY-11 (BigCommerce alone): Shopify's `CurrencySetting.enabled` makes a currency both visible to buyers and one orders are taken in, and it is cited in DRT-PAY-8. BigCommerce keeps `enabled` and `is_transactional` apart. Whether Shopify's one flag matches `is_transactional` is not stated, so Shopify's cell here stays not held.
- DRR-PAY-52 (declared meaning: shopify, zid; same): Shopify's rate for converting to the settlement currency, and Zid's paid amount converted at the active gateway's rate.

## Readings of the added pass (b′)

The pass changed no other run's cell. It filled empty cells and revised `basis` and `meanings` to take the new holders in.

- DRF-PAY-53 (declared meaning: shopify, bigcommerce; same): BigCommerce's merchant sets the settlement currency at the payment provider.
- DRR-PAY-51 (declared meaning: zid, shopify; same): at Shopify, too, the price is converted at checkout to the store's default currency and charged in it (where the buyer's currency is not taken, DRR-PAY-85).
- DRR-PAY-52 (declared meaning: shopify, zid, bigcommerce; same): at BigCommerce with Stripe's checkout, Stripe detects the shopper's currency and converts; the rate may not be BigCommerce's.
- DRR-PAY-53 (declared meaning: zid, woocommerce; differ, changed in this pass): Zid converts the prices on a change of currency; WooCommerce states that a change converts no amounts.
- DRT-PAY-10 (declared meaning: shopify, salla, woocommerce; role: bigcommerce; same): WooPayments retrieves exchange rates from its server, or takes a manual rate.
- DRR-PAY-85 (declared meaning: shopify, bigcommerce, woocommerce; same): taking the buyer's currency needs Shopify Payments or Adyen as the primary gateway at Shopify, a gateway that settles in the presentment currency at BigCommerce, and WooPayments' multi-currency at WooCommerce.
- DRR-PAY-86 and DRR-PAY-87 (Shopify alone): the rate at the moment of each capture, refund or chargeback, a mid-market rate without markup; the store currency changed after the first sale only through support. DRR-PAY-88 (WooCommerce alone): one base currency per store. DRT-PAY-13 (WooCommerce; Shopify since step 6): how amounts are shown. DRA-PAY-16 (BigCommerce; Shopify since step 6): a currency payments are taken in is added in the control panel only.

## Questions

- Questions 1, 4 and 5 are answered in the notes of DR-PAY-2, DR-PAY-3 and DR-PAY-4. This record carries the amount and currency every money row there uses.
- For question 5, these rows are on the money's path: the conversion of a payment in another currency (DRR-PAY-52), its rate at the time of each transaction at Shopify (DRR-PAY-86), the amount lost or gained by it (DRF-PAY-54), and the currency it is settled in (DRF-PAY-53). The conversion fees are in DR-PAY-4 (DRR-PAY-81, DRR-PAY-82).
- At Zid and Shopify, prices shown in another currency can be paid in the store's base currency (DRR-PAY-51); taking the buyer's own currency needs a gateway that takes it, at Shopify, BigCommerce and WooCommerce (DRR-PAY-85).
- Open among these: DRF-PAY-54 and DRR-PAY-86.

## What the evidence did not allow

- Zid's statement on the store's default currency (ZD-S-0813) is now cited across its two lines, and DRT-PAY-9 holds Zid's cell.
- Zid's statement ZD-S-0806, on where the main currency is set, now has a cite key. It names a dashboard path and is not used.

## What the added pass read and found

- The added pass read every (b′) statement of [`select/money-PAY-statements.tsv`](../../select/money-PAY-statements.tsv): 1,343 in all, BigCommerce 204, WooCommerce 512 and Shopify 627. Of them 34, 76 and 45 have no cite key and are not cited.
- Across DR-PAY-1 to DR-PAY-5 it cited 106 statements: 30 fill a cell of an existing row (24 rows), and 76 support the 39 rows it added. The other 1,237 were left: most concern payment methods, wallets, providers' lists, point of sale, cards, credit, bill pay, accounting apps, the providers' connection, the money events and the scopes, which belong to other records or to none of this run.
- A `not held` in a BigCommerce or WooCommerce cell now says that neither the extract rows nor the (b′) statements hold the item. It still says nothing of what those platforms hold beyond both.
- For this record:
  - BigCommerce: 5 statements cited, 3 in cells (DRF-PAY-53, DRR-PAY-52) and 2 in new rows (DRR-PAY-85, DRA-PAY-16). Its statement on what a transactional currency is (BC-C-074/decides/BC-S-0402) has no cite key; DRT-PAY-11's BigCommerce cell already holds the flag.
  - WooCommerce: 7 statements cited, 3 in cells (DRR-PAY-53, DRT-PAY-10) and 4 in new rows (DRR-PAY-85, DRR-PAY-88, DRT-PAY-13). Its base currency statements are held by DRT-PAY-9's WooCommerce cell and were left.
  - Shopify: 5 statements cited, 1 in a cell (DRR-PAY-51) and 4 in new rows (DRR-PAY-85 to DRR-PAY-87). Its store currency and exchange rate statements are held by DRT-PAY-9 and DRT-PAY-10's Shopify cells and were left.

## Proposed record

None.

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- DRF-PAY-53: Salla `settlement_currency`, absent; WooCommerce stays `not held` (WooPayments'). Shopify's description restates its name: `role` with BigCommerce. Established to varies.
- DRF-PAY-49 and DRF-PAY-50: WooCommerce stays `not held`: its amounts are string fields of their records, and its currency the order's (DRF-ORD-12).
- DRT-PAY-11: BigCommerce's description of a transactional currency (BC-S-0402) beside its instance. DRR-PAY-89 (new): a currency other than the default needs a multi-currency compatible gateway (BC-S-0404). BC-S-0399 (where currencies are added) is read and left.
- New rows: DRR-PAY-89 (Shopify holds it too since step 6).

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **DRR-PAY-50** now holds Zid beside Salla: Zid's "Automatically adjust currencies based on customer location for a smooth and professional buying experience.", with the plans its entry names, moved from DR-MKS-1, whose setting row for it is removed. Salla states that the store's currency shown to the customer depends on the customer's location, not on the default currency in the store's settings; Zid states that currencies adjust to the customer's location. `declared meaning: salla, zid`, `same` (a reading: both state the currency shown follows the buyer's location; Zid's is a plan-gated feature, Salla's a statement of how the store behaves). Shopify's local currencies by region (DR-MKS-1's DRT-MKS-4) are a market's setting and are not joined.
