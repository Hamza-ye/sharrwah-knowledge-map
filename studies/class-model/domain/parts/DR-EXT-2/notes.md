# DR-EXT-2 the payment provider's connection: notes

## Identifiers used

From [`select/money.tsv`](../../select/money.tsv), part EXT:
- Shopify: `payments-apps-graphql-schema/2026-10:*`, with its named types PaymentSession, CaptureSession, RefundSession and VoidSession (VerificationSession was read, not cited).
- Salla: `GET /payment/methods`.
- Zid: 040 (List Payment Methods), 029 (Get Payment Options, cited in DR-EXT-3), 012 (Payment Paid Event) and 001 (Execute Payment Request).
- WooCommerce: `WC_REST_Payment_Gateways_Controller` and the answer `POST ?rest_route=/wc/v3/payment_gateways/cod`.
- BigCommerce: the answer `.../v0/payments/profiles`; `payment-gateways` and `admin/payments/providers` were read, not cited.

Statements cited: SA-C-127/boundary/SA-S-5056, SA-C-120/where/SA-S-0099, SA-C-120/decides/SA-S-0100, SA-C-120/decides/SA-S-0130, SA-C-120/boundary/SA-S-0205, SA-C-120/decides/SA-S-3129, ZD-C-011/boundary/ZD-S-0614, ZD-C-011/boundary/ZD-S-0613, ZD-C-011/decides/ZD-S-0609, ZD-C-011/decides/ZD-S-0605, ZD-E-e4d46cdb.

Two statements on these capabilities carry no `cite_key` and are not cited:
- ZD-C-011/where/ZD-S-0604 says where other gateways are reached: Payments > other payment gateways. Its quote is on no single line of the page's captures.
- ZD-C-063/where/ZD-S-0857 says where the payment constraints are set.

Neither changes a row.

**Zid's two provider pages (012, 001).** After the tools' fix, their request and response bodies are extracted and keyed (`<op> request.<prop>`, `<op> response:<code>.<prop>`), and the rows now cite those keys: DRF-EXT-2, DRF-EXT-3, DRF-EXT-5 to DRF-EXT-8, DRS-EXT-1 to DRS-EXT-3 and DRR-EXT-7. Three citations keep their key into the page's YAML block (`L6-L312 --in <pointer>` and `L6-L446 --in <pointer>`, at sharrwah-knowledge-map@c141290b), because the extract still holds no row for them:
- the operations' `Authorization` and `ProviderUrl` parameters (DRA-EXT-1, DRX-EXT-3);
- the Payment Paid Event's summary in DRX-EXT-2. The operation's extract row is not used there because its description, which carries the page's markup, is not found by [`quote_check.py`](../../../../../method/quote_check.py); the YAML operation's own description is found.

## cap_ids (a reading)

CM-PAY-011 (third-party payment providers: how they connect), CM-API-001 (the developer API the provider calls), CM-CHK-004 (checkout extensions, for the payments app's redirect and modal, DRX-EXT-5).

## Root types (a reading)

- Shopify: `PaymentsAppConfiguration`, with the sessions of the Payments Apps API.
- Salla: `GET /payment/methods Payment`.
- Zid:
  - the merchant API's payment methods (`GET /v1/managers/store/payment-methods`);
  - the provider API: `POST /{ProviderUrl}/payments`, which Zid sends, and `POST /api/webhook/v1/thirdpartywebhook`, which the provider sends.
- WooCommerce: the payment gateway resource (`WC_REST_Payment_Gateways_Controller::get_item_schema`).
- BigCommerce: the payment profile seen in `.../v0/payments/profiles`.

The record row's meanings are `differ`. Shopify's and Zid's connections are an exchange between the platform and a provider. Salla's, Zid's merchant-API and WooCommerce's are a payment method or gateway the store lists. BigCommerce's is a profile per currency and channel.

## Readings to review

Bases were re-based per platform after the tools' fix of 13 December. A `declared meaning` group is written only where two or more holders' own descriptions state the meaning. Where only one holder's description does, the join between them is by role, and the row's basis is `role` for every holder. No `meanings` changed.

- **DRF-EXT-1, `declared meaning: salla, zid; role: woocommerce, bigcommerce`, `same` (now computes `established`).** Salla's `Payment.slug` ("A short identifier for a payment option.") and Zid's `payload[].code` ("A unique identifier code for the payment method, which can be used for reference in other parts of the system."). WooCommerce's `id` ("Payment gateway ID.") names a gateway, not a method, so it joins by role, as does BigCommerce's `provider_id`, seen only in an instance. That a payment option and a payment method are the same thing is the reading the review should check.
- **DRF-EXT-2, `declared meaning: shopify, zid`, `same` (computes `established`).** Shopify's `externalHandle` ("A username or identifier associated with the account that the merchant has used with the partner") and Zid's `merchantId` ("Merchant's ID on the provider side.").
- **DRX-EXT-2, `declared meaning: shopify, zid`, `same` (computes `established`).** Shopify's resolve, reject and pending mutations, and Zid's Payment Paid Event ("used to notify Zid Payments system of any updates regarding the status of a payment"). Both are the provider reporting the payment's outcome to the platform.
- **Groups with `declared meaning` on rows whose `meanings` is `differ`** (they stay `varies`): DRF-EXT-4 (`declared meaning: shopify, zid, woocommerce; role: bigcommerce`), DRX-EXT-4 (`declared meaning: shopify, salla, zid; role: woocommerce`), DRR-EXT-3 (`declared meaning: shopify, salla; role: zid`, Zid's operation description not being found by [`quote_check.py`](../../../../../method/quote_check.py)) and DRR-EXT-4 (`declared meaning: salla, zid`).
- **`role` for every holder, each a reading:** the record row, DRF-EXT-5, DRF-EXT-8, DRS-EXT-1 to DRS-EXT-3, DRX-EXT-3, DRT-EXT-1 and DRA-EXT-2.
  - DRF-EXT-5: Shopify's `PaymentSession.id` is described only as "A globally-unique ID.", so only Zid's description states the meaning.
  - DRF-EXT-8: Zid names ISO 4217; BigCommerce's `currency_code` is seen only in an instance and names no list, so the row cannot be `standard`.
  - DRX-EXT-3: Zid's `ProviderUrl` description states that refunds are sent to the provider, not that the provider answers, so the join stays by role.
  - DRT-EXT-1 and DRA-EXT-2: the statements are a feature flag, a plan policy, and two steps that differ (Salla's credentials, Zid's identity check through Nafath), so no statement declares the row's meaning for both.
  - DRS-EXT-1 to DRS-EXT-3 join Shopify's session state codes to Zid's status values (`paid`, `failed`, `pending`) by their place in the exchange. Zid's values have no description of their own.
  - DRF-EXT-4 is `differ`: Shopify's `ready` is whether the provider is ready to process; Zid's and WooCommerce's `enabled` is a flag on a method or gateway.
  - DRF-EXT-8 is `differ`: Zid's currency is the payment's, while BigCommerce's is the profile's.
  - DRR-EXT-4 is `differ`: Zid states an exception (Tamara and Tabby), while Salla's statement names Tap alone.
- **The exchange's states are recorded here, not in PAY.** The session states (DRS-EXT-1 to DRS-EXT-5) are the states of the exchange with the provider, which question 3 asks of this part. The order's transaction states stay PAY's. If the review moves the sessions to a record of their own (below), these rows move with them.

## The added pass (part OMX-b): readings, for the review

- **DRA-EXT-1**, Shopify joins: "Using mTLS in these scenarios allows payments apps to verify that the client initiating the request is Shopify" (`SH-C-076/boundary/SH-S-0450`). Basis `declared meaning: shopify, zid`, meanings `differ`: Zid's calls in both directions use Basic authentication with the provider's secret key; Shopify's statement covers the platform's calls to the app, by mutual TLS.
- **DRA-EXT-2**, Shopify by `role`, `same`: the merchant activates or changes a payment provider in the admin (`SH-C-076/decides/SH-S-0374`). The action's text now says Salla and Zid enter credentials; Shopify's statement doesn't say how.
- **DRA-EXT-19** (Shopify): the payments app's own scopes: `write_payment_sessions` for the session mutations, `write_payment_gateways` for configuring, their read scopes, "automatically granted through the payment extension" (`SH-S-6262`). The pages each line is on were read through the keys: `captureSessionReject`, `paymentsAppConfigure`, `CaptureSession`, `PaymentsAppConfiguration`.
- **DRX-EXT-1**, BigCommerce by `role`, `same`: "The Payments API lets you process payments through the store’s connected payment gateways." (`BC-C-026/boundary/BC-S-0160`); the platform passes the payment to the gateway, as Zid Payments does. Only compatible gateways (DRR-EXT-17).
- **DRX-EXT-5**, WooCommerce by `role`, `same`: a form gateway redirects the buyer "to the payment processor on the gateway's own website" (`WC-C-001/where/WC-S-0624`).
- **DRX-EXT-8** (WooCommerce): gateways are classes added by plugins, loaded through the filter `woocommerce_payment_gateways` in `WC_Payment_Gateways::init`. Since part 10, Shopify holds it: an additional payment method app, installed from the Payments settings (`role: woocommerce, shopify`, `differ`: one is code loaded into the store, the other an app the platform calls).
- **DRR-EXT-6**, now `declared meaning: zid, bigcommerce`, `same` (computes established): Zid's Paymob is offered to merchants in three countries; BigCommerce's PayPal Braintree requires a United States-based business (`BC-C-026/decides/BC-S-0157`).
- **DRR-EXT-12**, `declared meaning: shopify, woocommerce`, `same` (computes established; neither Salla nor Zid holds it in these rows): a provider offered through the platform enters a separate agreement with it on payments revenue: Shopify's revenue share for every payments app (`SH-C-076/responsible/SH-S-0292`), WooCommerce's for a payments solution in its marketplace and for revenue on payments volume (`WC-C-005/responsible/WC-S-0578`, `WC-S-0579`). That a revenue share and an agreement "for any revenue collection related to Total Payments Volume" are the same is a reading. The same statements are in PAY's selection; PAY-b's notes leave the item to this row (DR-PAY-4's notes).
- **DRR-EXT-15**, `role: shopify, bigcommerce`, `differ`: Shopify names five types of payments extensions (its list of the five is on the next lines, not in the statement); BigCommerce's gateway table has three sections, named in the cell. Their kinds aren't the same.
- **DRR-EXT-16**, `role: woocommerce, bigcommerce`, `same`: the providers suggested depend on the store's country. WooCommerce's are seen in its providers answer per country (`WC-E-39d08e06`, YE; `WC-E-4708be16`, OM; `WC-E-6be25837`, SA; 42 statements in all list each country's providers and suggestions); BigCommerce lists providers by region (`BC-S-0151`). It is kept apart from DRR-EXT-6: a suggestion is not a condition.
- **Shopify alone:** DRR-EXT-11 (payments apps approved by the platform), DRR-EXT-13 (a wind-down of at most six months), DRR-EXT-14 (sales go through the platform's checkout; no alternative payment processing without written authorization), DRT-EXT-3 (a custom payments extension on Shopify Plus only), DRQ-EXT-10 and DRQ-EXT-11 (retries in each direction).
- **Statements with no `cite_key`, not cited:** BigCommerce's embedded payment provider list and its note that it may change (`BC-S-0142`, `BC-S-0155`); WooCommerce's that third-party services such as Stripe or PayPal may collect payment, that WooPayments is powered by Stripe, and that data passes to them under their own terms (`WC-S-0651`, `WC-S-0475`, `WC-S-0652`, `WC-S-0487`).
- **Not citable by the check:** WooCommerce's gateway classes `WC_Payment_Gateway`, `WC_Payment_Gateway_CC` and `WC_Payment_Gateway_ECheck` (`WC-S-0434`, `WC-S-0436`, `WC-S-0437`) are cited at their class lines, which no function encloses; [`domain_keys.py`](../../../../../method/domain_keys.py) resolves a code key only inside a function.
- **Left to PAY:** WooCommerce's "The fees for each transaction are determined exclusively by Stripe themselves." (`WC-S-0901`), a charge.

## What the rows let a reader answer

**Question 3: how a payment provider other than the platform connects.**

**Shopify.**
- *Setting up the connection:* the payments app configures its gateway on the merchant's store (DRX-EXT-4). The platform holds the merchant's account at the partner (DRF-EXT-2) and whether the provider is ready (DRF-EXT-4).
- *What the platform sends the provider:* the rows hold only that Shopify "sends a POST request to the payments app" on confirmation (the description of `paymentSessionConfirm`, read, not a row). DRX-EXT-1 has no Shopify cell.
- *Who may connect:* only approved partners build payments extensions, and every payments app is reviewed and approved (DRR-EXT-11); each enters a revenue share agreement (DRR-EXT-12), and a wind-down of at most six months follows if it stops supporting the app (DRR-EXT-13). The store's sales go through the platform's checkout (DRR-EXT-14). A custom payments extension is for Plus merchants only (DRT-EXT-3). The extensions are of five types (DRR-EXT-15).
- *What the provider reports back:* the payments app resolves, rejects or pends the payment session (DRX-EXT-2). It answers refund, capture and void sessions the same way (DRX-EXT-3). It can redirect the buyer or raise a modal (DRX-EXT-5).
- *States recorded:* DRS-EXT-1 to DRS-EXT-5.
- *Rules:* DRR-EXT-1 and DRR-EXT-2, each open.
- *Authority:* the payments app's scopes, `write_payment_sessions` and `write_payment_gateways`, granted automatically through the payments extension (DRA-EXT-19); the platform's calls to the app use mTLS (DRA-EXT-1). The merchant activates or changes the provider in the admin (DRA-EXT-2).
- *Retries:* the app retries up to 18 times over 24 hours when the platform is unavailable (DRQ-EXT-10); the platform retries when the app doesn't answer in time (DRQ-EXT-11).

**Zid.**
- *What the platform sends the provider:* Zid Payments sends the provider an execute request (DRX-EXT-1). It carries:
  - the amount in the currency's smallest unit (DRF-EXT-7);
  - an ISO 4217 currency (DRF-EXT-8);
  - a reference in its metadata (DRF-EXT-5).
- *What the provider reports back:* the provider answers with its own payment id (DRF-EXT-6) and a status of `paid` or `pending` (DRS-EXT-1, DRS-EXT-3). It reports the outcome, `paid` or `failed`, through the Payment Paid Event (DRX-EXT-2, DRS-EXT-2). That event carries the provider's id at Zid (DRF-EXT-3) and the merchant's id at the provider (DRF-EXT-2).
- *Refunds:* Zid sends refunds and other requests to the provider's URL (DRX-EXT-3).
- *Authority:* the calls in both directions use Basic authentication with the secret key the provider gives at the merchant's onboarding (DRA-EXT-1).
- *Errors:* a gateway error answers with a code from Zid's list (DRR-EXT-7).
- *On the merchant's side:*
  - the merchant enters the connection keys, and for Tap verifies an ID through Nafath (DRA-EXT-2, DRX-EXT-4);
  - ZidPay and other gateways exclude each other (DRR-EXT-4);
  - gateways are offered by country (DRR-EXT-6) and by plan (DRT-EXT-1).

**Salla.**
- *What the rows hold:*
  - the merchant enters credentials from the gateway account (DRA-EXT-2, DRX-EXT-4);
  - payments are then collected through the gateway instead of Salla's own payments (DRR-EXT-3);
  - Salla Payments and a Tap link exclude each other (DRR-EXT-4);
  - K net tap requires Tap (DRR-EXT-5);
  - gateways are gated by plan (DRT-EXT-1).
- *Not held in these rows:* what Salla sends a provider, what the provider reports back, and any state of that exchange.

**WooCommerce.**
- *What the rows hold:* a gateway's id, its enabled flag and its settings, which are written over REST (DRF-EXT-1, DRF-EXT-4, DRX-EXT-4). A gateway is a class added by a plugin and loaded through a filter (DRX-EXT-8). A form gateway sends the buyer to the processor's own website (DRX-EXT-5). A payments solution offered in its marketplace needs a separate agreement with the platform (DRR-EXT-12). The providers suggested depend on the store's country (DRR-EXT-16).
- *Not held in these rows:* what the platform sends the provider, what the provider reports back, and any state of that exchange.

**BigCommerce.**
- *What the rows hold:* a payment profile's provider, currency, channels and status, seen in one instance (DRF-EXT-1, DRF-EXT-4, DRF-EXT-8, DRF-EXT-9). Its Payments API processes payments through the store's connected gateways (DRX-EXT-1), compatible ones only (DRR-EXT-17). Its gateway table sorts providers into three sections (DRR-EXT-15). A gateway can be limited by the merchant's country (DRR-EXT-6), and providers are listed by region (DRR-EXT-16).
- *Not held in these rows:* what the gateway reports back, and any state of the exchange.

**Question 1 (where a provider's connection shows the path).**
- *Zid:* the payment is executed at the provider at Zid Payments' request, and the outcome returns to Zid Payments (DRR-EXT-3, DRX-EXT-1, DRX-EXT-2). Whose account the money then reaches is not stated in these rows.
- *Salla:* with an outside gateway, the money is collected by the gateway instead of Salla's own payments (DRR-EXT-3). For one provider, Al Rajhi Mokafaa, the payments are transferred by Mokafaa to the merchant's own account at Mokafaa (S01-SA-107, written in PAY's DRR-PAY-13 since the review; this record no longer carries it).
- *Shopify:* a partner-managed gateway is configured on the store (DRR-EXT-3). The store's sales go through the platform's checkout (DRR-EXT-14). Where a provider's money goes is not stated in these rows.
- *BigCommerce:* the Payments API passes the payment to the store's connected gateway (DRX-EXT-1). Where the money goes is not stated in these rows.

Rows whose status is open: DRF-EXT-3, DRF-EXT-6, DRF-EXT-7, DRF-EXT-9, DRF-EXT-10, DRS-EXT-4, DRS-EXT-5, DRR-EXT-1, DRR-EXT-2, DRR-EXT-11, DRR-EXT-13, DRR-EXT-14, DRT-EXT-3, DRA-EXT-19 (each held by one platform; capture would close them).

## Class items Shopify alone holds

10, and 2 qualities: DRF-EXT-10, DRS-EXT-4, DRS-EXT-5, DRR-EXT-1, DRR-EXT-2, DRR-EXT-11, DRR-EXT-13, DRR-EXT-14, DRT-EXT-3, DRA-EXT-19; DRQ-EXT-10, DRQ-EXT-11. DRX-EXT-5 is no longer Shopify's alone (WooCommerce holds it since the added pass). DRX-EXT-8 is WooCommerce's and, since part 10, Shopify's; DRR-EXT-17 is BigCommerce's and, since part 10, Shopify's: the gateways a store must use for third-party subscription apps (`role: bigcommerce, shopify`, `differ`, a narrower scope than the Payments API's). Zid alone holds DRX-EXT-1, DRF-EXT-3, DRF-EXT-6, DRF-EXT-7, DRR-EXT-6, DRR-EXT-7 and DRA-EXT-1.

## The grain, and extract rows left at their keys

This record cites 54 extract rows. The rest stay at their keys:
- Shopify payments-apps: 585 of 613. These include the user-error types, the 3-D Secure inputs, the verification sessions and the redirect, modal and next-action payloads, which are value fields that no rule, state, event or actor row names.
- Zid's four pages: 5 of 6 (029), 13 of 17 (040), and 53 of the 65 rows of 012 and 001, which now include their request and response bodies.
- WooCommerce's gateway schema: 26 of 29.
- WooCommerce's `cod` answer: 69 of 70.
- BigCommerce's answers: 11 of 16.
- BigCommerce's payment-gateways list: 57 of 57, which gives each gateway's features (manual capture, 3-D Secure, multicurrency and others).

## Proposed records

- **The payment session.** Shopify's PaymentSession, CaptureSession, RefundSession, VoidSession and VerificationSession, each with an ID and states, and Zid's payment at the provider, with its own id and status. This exchange could be a record of its own, beside the connection. DRS-EXT-1 to DRS-EXT-5, DRF-EXT-5, DRF-EXT-6, DRF-EXT-10 and DRX-EXT-1 to DRX-EXT-3 would move to it.

## What BigCommerce's and WooCommerce's cells reflect

- The added pass read the 345 statements of [`select/money-EXT-statements.tsv`](../../select/money-EXT-statements.tsv) selected by rule (b′); its counts across DR-EXT-1 to DR-EXT-3 are in DR-EXT-1's notes.
- In this record:
  - BigCommerce: 62 statements on providers (`CM-PAY-011`), 51 of them rows of its payment gateway table. 4 of the other 11 filled or added rows (DRX-EXT-1, DRR-EXT-6, DRR-EXT-16, DRR-EXT-17), and 3 rows of the table give DRR-EXT-15 its sections. The table's per-gateway features (manual capture, 3-D Secure, multicurrency, stored methods, recurring payments, multi-storefront) stay at their keys, as in the first run. A PayPal Braintree account application not guaranteeing approval (`BC-S-0156`) is the provider's own review of the merchant, and is left.
  - WooCommerce: 76 statements on providers (`CM-PAY-011`). 8 were used (DRX-EXT-5, DRX-EXT-8, DRR-EXT-12, DRR-EXT-16). The rest are the per-country suggestion rows of the same kind as the three cited, marketplace names, the checkout block's extensibility links, and statements with no `cite_key` (above).
  - Shopify: 27 statements on providers (`CM-PAY-011`). 16 were used in this record, and 2 statements of the OMM file on the platform's checkout (DRR-EXT-14).
- So BigCommerce's and WooCommerce's cells here say what their statements hold within the selection. What either sends a provider and receives back is still not held: no statement read describes it.

## Records that a different party receives

- Salla's Al Rajhi Mokafaa statement is a payment to the merchant by an outside provider, not by the platform. It was written here and in PAY; since the review it is in PAY's DRR-PAY-13 only (the run sheet: one platform item in one part), not paired with any platform payout.

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- DRF-EXT-1: Shopify `PaymentGateway`, absent from the admin schema (PaymentSettings cited): no store-level list of providers; `PaymentMethods` and `OrderTransaction.gateway` name what a transaction used. Established to varies.
- DRF-EXT-2: Salla `provider_account` and WooCommerce `merchant_account`, absent (the payment methods operation; the gateways controller). No `src/` REST controller holds one either (WooCommerce's payments settings controller holds `account_connected`, whether an account is connected). Established to varies.
- DRR-EXT-46 (new, BigCommerce alone): the payment access token is created by the platform, not the provider (BC-S-0128).
- Statements read and left: BC-S-0122 (the Payments API's endpoint; DRX-EXT-1 holds it); WooPayments' per-method settings options (16 option rows: one store's values; DRF-EXT-1 and DRF-EXT-4 hold WooCommerce's method identifier and enabled flag).
- New rows whose status is open: DRR-EXT-46.

Read again in part 10 ([`studies/class-model/domain/review/shopify-not-held-run10.tsv`](../../review/shopify-not-held-run10.tsv); reading lines in [`not-held-reads-part10.tsv`](../../review/not-held-reads-part10.tsv)): DRR-EXT-17 and DRX-EXT-8 held as themselves (above; each basis and `meanings` a reading). DRF-EXT-3 and DRR-EXT-46 stay not held. The pointer CustomerPaymentMethodRemoteInput (the remote gateways a customer payment method is imported from) is left at its key: a narrower item than DRR-EXT-17's.
