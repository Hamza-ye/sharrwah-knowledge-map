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

- DR-PAY-5 (role, same): each holder keeps an amount with a currency. Zid and BigCommerce are seen only in an instance.
- DRF-PAY-49 and DRF-PAY-50 (role, same): Shopify's MoneyV2, Salla's amount and currency beside it, and Zid's amount object (instance).
- DRF-PAY-51 (standard; role, same):
  - Shopify's `CurrencyCode`, Salla's available currencies and WooCommerce's currency list each name ISO 4217, Salla as the International Organization for Standardization's three-letter code. That is the `standard` basis.
  - BigCommerce's code, OMR seen, names no list and joins by `role`.
  - Shopify's list also holds legacy and non-standard codes (USDC, XXX for an unrecognized currency).
- DRT-PAY-8, DRT-PAY-9 and DRT-PAY-10 (role, same): BigCommerce and WooCommerce are seen only in an instance, and Zid's and Salla's are statements.
- DRR-PAY-52 (role, same): Shopify's settlement rate and Zid's statement that the paid amount is converted at the active gateway's rate.

## Questions

- Questions 1, 4 and 5 are answered in the notes of DR-PAY-2, DR-PAY-3 and DR-PAY-4. This record carries the amount and currency every money row there uses.
- For question 5, two rows are on the money's path: the conversion of a payment in another currency (DRR-PAY-52), and the amount lost or gained by it (DRF-PAY-54).
- At Zid, prices shown in another currency are paid in the store's base currency (DRR-PAY-51).
- Open among these: DRF-PAY-54 and DRR-PAY-51.

## What the evidence did not allow

- Zid's statement on the store's default currency (ZD-S-0813) is cited at one line of a page where the sentence runs over two. Only its first half, the supported languages and currencies, can be quoted, so Zid's cell in DRT-PAY-9 is not held.
- Zid's statement ZD-S-0806, on where the main currency is set, has no cite key.

## Proposed record

None.
