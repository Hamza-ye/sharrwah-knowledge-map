# DR-EXT-2 the payment provider's connection: notes

## Identifiers used

From `select/money.tsv`, part EXT:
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
- the Payment Paid Event's summary in DRX-EXT-2. The operation's extract row is not used there because its description, which carries the page's markup, is not found by `quote_check.py`; the YAML operation's own description is found.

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
- **Groups with `declared meaning` on rows whose `meanings` is `differ`** (they stay `varies`): DRF-EXT-4 (`declared meaning: shopify, zid, woocommerce; role: bigcommerce`), DRX-EXT-4 (`declared meaning: shopify, salla, zid; role: woocommerce`), DRR-EXT-3 (`declared meaning: shopify, salla; role: zid`, Zid's operation description not being found by `quote_check.py`) and DRR-EXT-4 (`declared meaning: salla, zid`).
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

## What the rows let a reader answer

**Question 3: how a payment provider other than the platform connects.**

**Shopify.**
- *Setting up the connection:* the payments app configures its gateway on the merchant's store (DRX-EXT-4). The platform holds the merchant's account at the partner (DRF-EXT-2) and whether the provider is ready (DRF-EXT-4).
- *What the platform sends the provider:* the rows hold only that Shopify "sends a POST request to the payments app" on confirmation (the description of `paymentSessionConfirm`, read, not a row). DRX-EXT-1 has no Shopify cell, and DRX-EXT-1 is open.
- *What the provider reports back:* the payments app resolves, rejects or pends the payment session (DRX-EXT-2). It answers refund, capture and void sessions the same way (DRX-EXT-3). It can redirect the buyer or raise a modal (DRX-EXT-5).
- *States recorded:* DRS-EXT-1 to DRS-EXT-5.
- *Rules:* DRR-EXT-1 and DRR-EXT-2, each open.
- *Authority:* the rows name the payments app as the actor. No scope or credential for its calls is held in them.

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
- *What the rows hold:* a gateway's id, its enabled flag and its settings, which are written over REST (DRF-EXT-1, DRF-EXT-4, DRX-EXT-4).
- *Not held in these rows:* the exchange with the provider.

**BigCommerce.**
- *What the rows hold:* a payment profile's provider, currency, channels and status, seen in one instance (DRF-EXT-1, DRF-EXT-4, DRF-EXT-8, DRF-EXT-9).
- *Not held in these rows:* the exchange.

**Question 1 (where a provider's connection shows the path).**
- *Zid:* the payment is executed at the provider at Zid Payments' request, and the outcome returns to Zid Payments (DRR-EXT-3, DRX-EXT-1, DRX-EXT-2). Whose account the money then reaches is not stated in these rows.
- *Salla:* with an outside gateway, the money is collected by the gateway instead of Salla's own payments (DRR-EXT-3). For one provider, Al Rajhi Mokafaa, the payments are transferred by Mokafaa to the merchant's own account at Mokafaa (S01-SA-107, written in PAY's DRR-PAY-13 since the review; this record no longer carries it).
- *Shopify:* a partner-managed gateway is configured on the store (DRR-EXT-3). Where its money goes is not stated in these rows.

Rows whose status is open: DRX-EXT-1, DRX-EXT-5, DRF-EXT-3, DRF-EXT-6, DRF-EXT-7, DRF-EXT-9, DRF-EXT-10, DRS-EXT-4, DRS-EXT-5, DRR-EXT-1, DRR-EXT-2, DRR-EXT-5, DRR-EXT-6, DRR-EXT-7, DRA-EXT-1 (each held by one platform; capture would close them).

## Class items Shopify alone holds

6: DRX-EXT-5, DRF-EXT-10, DRS-EXT-4, DRS-EXT-5, DRR-EXT-1, DRR-EXT-2. Zid alone holds DRX-EXT-1, DRF-EXT-3, DRF-EXT-6, DRF-EXT-7, DRR-EXT-6, DRR-EXT-7 and DRA-EXT-1.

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

- BigCommerce's and WooCommerce's cells in this record reflect the selection, not the platform. The selection took none of BigCommerce's 339 statements on the money capabilities and 4 of WooCommerce's 767 (`select/money-PAY-misses.tsv`, `money-OMM-misses.tsv`, `money-EXT-misses.tsv`).
- So a `not held` in their cells, and any answer below that these rows hold nothing of them, says what the rows hold, not what BigCommerce or WooCommerce hold. Their statements were not read in this correction; a separate pass may read them.

## Records that a different party receives

- Salla's Al Rajhi Mokafaa statement is a payment to the merchant by an outside provider, not by the platform. It was written here and in PAY; since the review it is in PAY's DRR-PAY-13 only (the run sheet: one platform item in one part), not paired with any platform payout.
