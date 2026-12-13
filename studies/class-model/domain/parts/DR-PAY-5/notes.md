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

4 rows: DRF-PAY-52, DRF-PAY-53, DRF-PAY-54 and DRF-PAY-55.

## Extract rows left at their keys

- 19 of the 239 extract rows counted to this record are cited.
- The other 220 stay at their keys: Shopify 168, Salla 38, WooCommerce 2 and BigCommerce 12.
- The Shopify rows are almost all the 163 values of `CurrencyCode`. BigCommerce's are the currency's display tokens, decimal places and country.

## Readings

The basis names each holder's group (re-based on 13 December). No `meanings` changed.

- DR-PAY-5 (role: all five; same): each holder keeps an amount with a currency. Salla's and WooCommerce's schemas give no description, and Zid and BigCommerce are seen only in an instance.
- DRF-PAY-49 and DRF-PAY-50 (declared meaning: shopify, salla; role: zid; same): Shopify's MoneyV2 amount and currency code, and Salla's transaction amount value and its currency value. Zid's amount object is seen in an instance.
- DRF-PAY-51 (standard: shopify, salla, woocommerce; role: bigcommerce; same):
  - Shopify's `CurrencyCode` names ISO 4217. WooCommerce's code is an ISO4217 currency code. Salla's available currency code is named as the International Organization for Standardization's three-letter code for a currency.
  - These three join by `standard`. Salla's description does not say 4217, and taking it as the same list is the row's reading.
  - BigCommerce's code, OMR seen, names no list and joins by `role`.
  - Shopify's list also holds legacy and non-standard codes (USDC, XXX for an unrecognized currency).
- DRT-PAY-8 (declared meaning: salla, zid; role: bigcommerce, woocommerce; same): Salla's currency status, enabled or disabled, and Zid's store-supported currencies. BigCommerce and WooCommerce are seen in an instance.
- DRT-PAY-9 (role: bigcommerce, zid, woocommerce; same):
  - Zid's statement on the default currency is now cited across its two lines (ZD-S-0813), and Zid's cell is held.
  - The other holders are seen only in an instance, so the row stays role.
- DRT-PAY-10 (role: salla, bigcommerce; same): BigCommerce's exchange rate is seen in an instance.
- DRR-PAY-52 (declared meaning: shopify, zid; same): Shopify's rate for converting to the settlement currency, and Zid's paid amount converted at the active gateway's rate.

## Questions

- Questions 1, 4 and 5 are answered in the notes of DR-PAY-2, DR-PAY-3 and DR-PAY-4. This record carries the amount and currency every money row there uses.
- For question 5, two rows are on the money's path: the conversion of a payment in another currency (DRR-PAY-52), and the amount lost or gained by it (DRF-PAY-54).
- At Zid, prices shown in another currency are paid in the store's base currency (DRR-PAY-51).
- Open among these: DRF-PAY-54 and DRR-PAY-51.

## What the evidence did not allow

- Zid's statement on the store's default currency (ZD-S-0813) is now cited across its two lines, and DRT-PAY-9 holds Zid's cell.
- Zid's statement ZD-S-0806, on where the main currency is set, now has a cite key. It names a dashboard path and is not used.

## Proposed record

None.
