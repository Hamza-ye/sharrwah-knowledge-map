# DR-CUS-1 the customer, with the customer's account and sign-in

## Identifiers used

From `select/cus.tsv`, part `CUS`, the rows whose named_in begins with DR-CUS-1:
- Shopify: admin `Customer`, `CustomerState`, `MailingAddress`, `CustomerMergeRequest`, `CustomerAccountsV2`; customer-account `Customer`; storefront `CustomerAccessToken` and `Customer`; the deliveries customers/create, customers/update, customers/enable, customers/purchasing_summary, customers_email_marketing_consent/update; the topics customers/delete, customers/disable, customers/merge, customers/data_request, customers/redact, customers_marketing_consent/update, customers_whats_app_marketing_consent/update, customer.tags_added, customer.tags_removed, customer_account_settings/update.
- Salla: `GET /customers/{customer}`, `GET /customers`, `POST /customers`, `PUT /customers/{customer}`, `PUT /customers/blacklist/{customer}`; the answers `GET api.salla.dev/admin/v2/customers`, `.../customers/{id}/`, and the settings answers `login_methods`, `whatsapp_otp`, `recaptcha`; the topics customer.created, customer.updated, customer.login, customer.otp.request.
- Zid: page 038 (List Customers); the answers `GET hermod.zid.sa/v1/managers/store/customers`, `GET gx4idm.zid.store/api/v1/account`, `.../auth/login-status`; the topics customer.create, customer.update, customer.merchant.update, customer.login.
- WooCommerce: `WC_REST_Customers_Controller`, the table `wc_customer_lookup`, the topics customer.created, customer.updated, customer.deleted.
- BigCommerce: the pages Customers V3, Storefront Customers, Customer Login (SSO), Current Customer.

Beyond the selection, from Salla's skeleton (`extract/skeleton/salla.tsv`): `DELETE /customers/blacklist/{customer}` (the unban, in DRS-CUS-5). Shopify's skeleton gave the values of `CustomerEmailAddressMarketingState` and `CustomerSmsMarketingState` (DRS-CUS-6 to DRS-CUS-11), the targets of DRF-CUS-22 and DRF-CUS-23, one hop away.

## cap_ids (a reading)

CM-CUS-001 (the record), CM-CUS-003 (DRA-CUS-4), CM-CUS-004 (DRF-CUS-31, DRE-CUS-6, DRR-CUS-4), CM-CUS-005 (DRS-CUS-5, DRF-CUS-8, DRR-CUS-3), CM-CUS-006 (DRS-CUS-12, DRT-CUS-22, DRF-CUS-9), CM-CUS-007 (DRF-CUS-22 to DRF-CUS-24, DRS-CUS-6 to DRS-CUS-11), CM-CUS-008 (DRF-CUS-2, DRF-CUS-3, DRE-CUS-15), CM-CUS-010 (the account's fields and states, the settings DRT-CUS-1 to DRT-CUS-15), CM-CUS-011 (DRT-CUS-4, DRT-CUS-5, DRF-CUS-14, DRX-CUS-2), CM-CUS-012 (DRT-CUS-7, DRT-CUS-8), CM-CUS-013 (DRT-CUS-2, DRT-CUS-6), CM-TRU-005 (DRT-CUS-19, DRF-CUS-25), CM-TRU-006 (DRT-CUS-16 to DRT-CUS-18, DRR-CUS-8), CM-TRU-007 (DRR-CUS-9, DRA-CUS-1, DRA-CUS-3, DRT-CUS-20, DRT-CUS-21).

## Root types (a reading)

Shopify `Customer` (Admin API); Salla `Customer` of `GET /customers/{customer}`; Zid `DefaultCustomerStorePresenter` of page 038; WooCommerce the customers controller's item schema; BigCommerce the Customers V3 page, whose fields no held source lists. The record's basis is `role` for all five: Salla's description repeats the model's name, Zid's and WooCommerce's objects have none, and BigCommerce's heading describes its endpoints.

Views, not the record: Shopify's Customer Account API `Customer` (DRX-CUS-4) and Storefront API `Customer` and `CustomerAccessToken` (DRX-CUS-5); Zid's storefront answers `account` (Unauthorized) and `login-status` (is_authenticated, browsing_country, is_turnstile_exempt, no descriptions), left at their keys.

## Pointing to other parts' rows (one item, one part)

- Staff permissions over customers: DRA-STO-64 (view), DRA-STO-65 (create, edit), DRA-STO-66 (delete), DRA-STO-67 (export, import), DRA-STO-68 (Salla's customer_block and customer_approve), DRA-STO-69 (merge), DRA-STO-70 (erase or request personal data), DRA-STO-81 (identity providers). Salla's settings pages state the permission store_setting_edit_setting; its row is STO's.
- App scopes: DRA-EXT-42 (read_customers, write_customers, the data-erasure and merge scopes; Salla customers.read and customers.read_write; Zid third_customers_read and third_customers_write; BigCommerce store_v2_customers), DRA-EXT-55 (unauthenticated customer scopes), DRA-EXT-56 (customer_ scopes of the Customer Account API), DRA-EXT-60 (store_v2_customers_login).
- The privacy topics customers/data_request and customers/redact: DRE-EXT-22. A wallet transaction's initiation: DRE-EXT-12. Saved payment methods' events: DRE-EXT-16.
- The sign-in options per market, and the market picker of the login methods: DRT-MKS-8; the markets of WhatsApp verification (Salla's whatsapp_otp scopes): DRT-MKS-9.
- Checking out as a guest: DRT-ORD-15 (Salla, WooCommerce); merging the guest's cart at sign-in: DRT-ORD-18. The order's customer: DRF-ORD-34. A subscription contract's customer: DRF-CAT-50.

## Readings

- Basis `role`: the record; DRE-CUS-1 (Shopify's delivery, WooCommerce's topic label); DRE-CUS-2 (the same); DRE-CUS-3 (all three holders: Shopify's topic, WooCommerce's label; BigCommerce's own description is its group of one); DRF-CUS-7, DRF-CUS-15, DRF-CUS-16, DRF-CUS-17 (Salla’s values seen only in an answer); DRF-CUS-27 (Zid’s array in an answer); DRF-CUS-30 (Salla’s array in an answer, and WooCommerce’s "Meta data." repeats its name); DRT-CUS-2 (Zid's plan feature card, after review); DRT-CUS-3 (Zid's plan policy is a key only); DRT-CUS-5 (Salla's sso-login is a feature name only); DRA-CUS-4 (both a route and a feature name).
- `meanings` same: DRE-CUS-1, DRE-CUS-2, DRE-CUS-3, DRE-CUS-9; DRF-CUS-3 (Salla's "The city where the customer lives." and Zid's "City information associated with the customer.": one a string, one a city object); DRF-CUS-4; DRF-CUS-5; DRF-CUS-15; DRF-CUS-16; DRF-CUS-17 (a role join, with Salla's values undescribed); DRF-CUS-18 (declared, after review: Salla's loyalty points operations and Zid's points); DRF-CUS-27; DRF-CUS-30; DRS-CUS-5 (Salla's ban and Zid's blocking both state that the block stops orders); DRT-CUS-2; DRT-CUS-3 (Salla's switches and Zid's plan policy key; how Salla's email sign-in works is not stated); DRT-CUS-5; DRT-CUS-16; DRA-CUS-4.
- `meanings` differ: DRF-CUS-2 (Shopify: a list of addresses and a default; WooCommerce: one billing and one shipping address); DRF-CUS-6 (Shopify's verified email against Zid's verified account or information); DRF-CUS-7 (Shopify's four-valued state against Zid's boolean).

## Where I looked before writing `not held`

For every platform cell written `not held`, the part's extract (`--show cus --part-name CUS`) and the platform's skeleton were searched under the platform's own names: for a block (blacklist, block, ban), for consent (consent, marketing, subscribe, opt), for deletion (delete, erase, redact), for sign-in (login, otp, sign, auth, password), for a tag (tag), for statistics (stats, count, spent, total). Where nothing held is described, the cell is `not held`, not absent. The absences are DRE-CUS-3's and, after review, DRE-CUS-9's Shopify cell (its topic enum). DRE-CUS-3's absences cite Salla's docs event list `webhooks` (customer.created, customer.updated, customer.login, customer.otp.request, and no deletion) and Zid's webhooks page, lines 47 to 54 (its four customer events). Salla's Merchant API holds `DELETE /customers/{customer}` (skeleton), an operation, not an event.

## Platform contradicting itself

None in this record. Salla holds email sign-in in two settings, `allow_email` ("Allow customers to sign in with email.") and the login methods' `email_enabled` ("Let customers create an account and sign in using their email address."); they are two settings, both cited in DRT-CUS-3, and their values were not captured.

## Shopify alone

42 of this record's class items are held by Shopify alone (after the review's corrections): DRF-CUS-1, DRF-CUS-14, DRF-CUS-19 to DRF-CUS-26, DRF-CUS-29, DRF-CUS-31, DRF-CUS-32; DRS-CUS-1 to DRS-CUS-4, DRS-CUS-6 to DRS-CUS-11; DRE-CUS-4 to DRE-CUS-8, DRE-CUS-12 to DRE-CUS-14; DRT-CUS-10, DRT-CUS-14, DRT-CUS-15, DRT-CUS-17; DRR-CUS-1, DRR-CUS-4, DRR-CUS-9, DRR-CUS-16; DRX-CUS-4, DRX-CUS-5; DRA-CUS-1.

## Extract rows left at their keys

Of the part's 3,862 extract rows, 148 are cited in DR-CUS-1 and DR-CUS-2 and 3,714 stay at their keys. Most are not the customer's own fields: types one hop away that other records hold (Shopify's Order 203 rows, CurrencyCode 163, TaxExemption 75, SubscriptionContract 51, DraftOrder 32, Market 29, Metafield 33, Image 13), the answers' envelopes, pagination and error schemas, and 1,731 rows of Salla's settings answers, which are the settings pages' interface definitions (their texts are translation keys, cited through the statements instead). Fields of the grain left: Shopify's deprecated `Customer.addresses` (its bound in DRQ-CUS-2), `email`, `phone`, `emailMarketingConsent`, `smsMarketingConsent`, `market`, `metafieldDefinitions`; `Customer.events`, `image`, `taxExemptions`, `taxSettings` (tax and media, no record of this run); Zid's `LoyalityPlayer` members; WooCommerce's `is_paying_customer` and the lookup table's other columns; the address types' members (`MailingAddress`, `CustomerAddress`, WooCommerce's billing and shipping members).

## Records proposed

- The business buyer's company: Shopify's `Company` and `CompanyContact` (a contact is a customer acting for a company, assigned to company locations with roles); DRF-CUS-21 names it. Zid holds the customer's type ("individual or business"), business name, tax number and commercial registration as values of the customer, left at their keys.
- Shopify's `CustomerMergeRequest`: a merge with its own job id and the statuses REQUESTED, IN_PROGRESS, COMPLETED and FAILED, left at their keys; DRF-CUS-31 and DRR-CUS-4 name it.
- BigCommerce's newsletter subscriber: "Manage newsletter subscribers. Use these endpoints to create, update, list, and delete subscriber records for your store." (statement BC-C-035/where/BC-S-0212), with its own events store/subscriber/created, updated and deleted; no field of it is held.

## Answers to the run sheet's questions

1. **What a customer record holds, and its relations.** Contact details: DRF-CUS-4 and DRF-CUS-5 (Shopify, Salla, Zid; WooCommerce the email). Orders: Shopify holds the customer's orders and last order (DRF-CUS-1); Shopify and Zid hold the amount spent and the order count, Salla in an answer only (DRF-CUS-15, DRF-CUS-16); the order points to its customer (DRF-ORD-34). Addresses: Shopify a list and a default, WooCommerce one billing and one shipping address (DRF-CUS-2); Salla and Zid a city (DRF-CUS-3). Groups: Salla holds the group ids on the customer (DRF-CUS-28); Shopify and Zid tags (DRF-CUS-27); Shopify holds a segment's members from the segment's side (DR-CUS-2, DRF-CUS-35), and a query of its API's root answers whether a customer belongs to the segments named (DRF-CUS-28). Zid holds the date of the customer's last order as a value (DRF-CUS-1's shape). Other relations, each one or two platforms: store credit or wallet (DRF-CUS-17), loyalty points (DRF-CUS-18: Zid's points, Salla's points operations, which need its Customer Loyalty application, DRR-CUS-18), saved payment methods (DRF-CUS-19), subscriptions (DRF-CUS-20), company contacts (DRF-CUS-21), custom fields (DRF-CUS-30). Rules: Shopify deletes a customer only before a first order (DRR-CUS-1); Salla's email and mobile are unique (DRR-CUS-2); Shopify keeps one customer after a merge (DRR-CUS-4). Cardinality: a Salla customer holds a list of group ids (DRF-CUS-28), and a BigCommerce shopper profile can be in one or more segments (DR-CUS-2's notes); beyond these, the cardinality of the customer's relations is not stated.
2. **Sign-in and accounts.** Methods, by setting: SMS code (Salla, DRT-CUS-1), WhatsApp code (Salla, DRT-CUS-2; Zid's plans offer sign-in through the customer's WhatsApp account, a feature card in its own `role` group), email (Salla, and Zid by a plan policy key, DRT-CUS-3; Shopify's customers, with sign-in links on, sign in by a one-time code sent to their email address, with no password, DRR-CUS-16), social accounts (Salla, DRT-CUS-4), the store's own identity provider (Shopify on Plus; Salla a feature name, DRT-CUS-5), an app's single sign-on (BigCommerce, DRX-CUS-2); WooCommerce's account has a login name and password (DRF-CUS-12, DRT-CUS-13). Guards: reCAPTCHA and its level (Salla, DRT-CUS-7, DRT-CUS-8), the countries a code serves (DRT-CUS-6), sign-in before browsing (DRT-CUS-9) or before checkout (DRT-CUS-10). Rules: Salla needs at least one method on (DRR-CUS-5), an SMS provider for codes (DRR-CUS-6), the WhatsApp service and the platform's social providers (DRR-CUS-7). Events: sign-in (Salla, Zid, DRE-CUS-9; absent from Shopify's topic list), a code requested (Salla, DRE-CUS-10), a customer's login access updated (BigCommerce, DRE-CUS-19). Account states: Shopify's enabled, disabled, invited, declined (DRS-CUS-1 to DRS-CUS-4, DRF-CUS-7); Zid's active flag and Salla's disabled and inactive flags (DRF-CUS-7). Which stores an account reaches: only Salla shows a record of the customer per store, with its own id and an approval status (DRF-CUS-10), and a flag set from customers' data across its stores (DRS-CUS-12, DRA-CUS-2, DRT-CUS-22); Salla's cross-store-login feature is held only as a name, not released at one store (statement SA-C-062/decides/SA-S-3367). WooCommerce's customer row points to a user account (DRF-CUS-11) with a role (DRF-CUS-13). BigCommerce states the channels of the store a customer can access, and the channel where the customer was created (DRF-CUS-41), with an event when a customer's login access is updated (DRE-CUS-19). For Shopify and Zid, which stores an account reaches is not stated.
3. **Grouping:** see DR-CUS-2's notes. On this record: DRF-CUS-27, DRF-CUS-28, DRF-CUS-29 (Shopify's RFM group and predicted spend tier, computed).
4. **Consent and removal.** Marketing consent as fields of the customer is held by Shopify, per channel (email DRF-CUS-22, SMS DRF-CUS-23, WhatsApp DRF-CUS-24), with its states (DRS-CUS-6 to DRS-CUS-11) and events (DRE-CUS-12, DRE-CUS-13); also data-sale opt-out (DRF-CUS-25) and email open tracking (DRF-CUS-26). Storefront cookie consent: Salla and BigCommerce (DRT-CUS-16); Shopify's privacy settings per country and region (DRT-CUS-17); WooCommerce's privacy text on registration and checkout (DRT-CUS-18); Salla counts registration as acceptance of the store's privacy policy (DRR-CUS-8). BigCommerce's Customers API manages a customer's "consent settings" (sharrwah-knowledge-map@7b7cc6cf `evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/026-docs.bigcommerce.com/text.txt` L9, statement `BC-C-032/where/BC-S-0197`; its fields are not held), and it keeps newsletter subscriber records with their own events (see Records proposed). Zid's dashboard has a WhatsApp opt-out settings route, `services/whatsapp/settings/opt-out` (other-product-class@0d79b794 `zid/structures/dashboard-route-manifest/items.jsonl` /143, statement `ZD-E-2c08e527`): a route only, what it holds is not stated. Salla and WooCommerce: consent is not stated in the selected sources. Removal: Shopify erases on the merchant's request (DRA-CUS-1), keeping what was sold and when (DRR-CUS-9), and its SMS consent shows a redacted state (DRS-CUS-11); the privacy topics are DRE-EXT-22; WooCommerce registers personal-data exporters and erasers for a customer's data, orders, downloads and payment tokens (DRA-CUS-5), with its erasure options, inactive-account deletion and personal data retention (DRT-CUS-20, DRT-CUS-19, DRT-CUS-23); BigCommerce forwards a shopper's request to the merchant and does not act on it (DRA-CUS-3); Salla's Merchant API lets the merchant export customers (`POST /exports/customers`, "Export Customers", observed-sa@ef100c5d `structures/salla/docs-operations/md-openapi/items.jsonl` /204) and delete a customer from the store's customers list (`DELETE /customers/{customer}`, /82), both left at their keys; a buyer-side data export and account deletion appear only as feature names (DRT-CUS-21). Deleting a customer: the events DRE-CUS-3 (Shopify, WooCommerce, BigCommerce; absent from Salla's and Zid's lists). Zid's removal: not stated in its selected statements; its privacy statements state the merchant's duty to post a policy, which is no record's shape.

## Corrections after review

From `review/inv-cus.tsv`; the corrections, one per finding, are in `review/inv-cus-corrections.tsv`. Each was verified at its key first.
- **DRF-CUS-10:** Zid is out of the row. `pivotEmail` and `pivotMobile` ("Email value associated with the customer through a related pivot record, if applicable.") state no store, and the join rested on the word pivot. They stay at their keys on page 038, so the row is Salla's alone.
- **DRT-CUS-2:** Zid's item is a plan feature card, sign-in through the customer's WhatsApp account. It is not a one-time-code setting, so it is in its own `role` group.
- **DRT-CUS-3, DRR-CUS-16:** Shopify's help text on how its passwordless sign-in works (`SH-S-0743`, 008-help.shopify.com L13) is a rule, not an email sign-in switch. It moves to DRR-CUS-16 and points to its setting, sign-in links (DRT-CUS-15). DRT-CUS-3 keeps Salla's two switches and Zid's plan policy key.
- **DRE-CUS-9:** Shopify's `WebhookSubscriptionTopic` (b22c71ed) holds no sign-in topic, so its cell is absent. The enum's customer topics are create, delete, disable, enable, merge, update, purchasing summary, the consent topics, tags added and removed, joined and left segment, payment methods, account settings and customer groups.
- **DRF-CUS-18, DRR-CUS-18:** Salla's cell cites its described Merchant API operations, `GET /customers/loyalty/points` (a customer's points history) and `POST /customers/loyalty/points` (adds points). Their condition, the Customer Loyalty application, is DRR-CUS-18. The `total_points` value of one store's customer answer stays at its key: observed-sa@ef100c5d `raw/runs/20261008T133523Z-sweep-demo-store-en/responses/1784.json` /data/total_points.
- **DRF-CUS-1:** Zid's `last_order_date` ("Date and time of the customer’s most recent order.") is a value. It is named in the shape and left at its key.
- **DRF-CUS-8, DRF-CUS-40:** these are split by how each item is held. `is_blocked` was seen in one store's answer (DRF-CUS-8); the ban's `reason` is stated in the Merchant API (DRF-CUS-40).
- **DRF-CUS-41, DRE-CUS-19:** both are BigCommerce's, cited at its pages' own lines.
  - DRF-CUS-41 holds `channel_ids` and `origin_channel_id`, from the customer created and updated payloads (088 L341). It is a field read from a webhooks page, since the Customers API's fields are not held.
  - DRE-CUS-19 holds `store/customer/channel/login/access/updated` (087 L202). Statement `BC-S-0204` is uncited only because its quote drops the endpoint's link text.
- **DRA-CUS-5, DRT-CUS-23:** WooCommerce's exporters and erasers (`class-wc-privacy.php` L65-L68 and L71-L74, statements `WC-S-0357` to `WC-S-0364`). Its personal data retention settings are `WC-E-3a6a7a41`, `WC-E-f6fd8fb4` and `WC-E-bfb1c05a`. Who submits an erasure request is not stated in these lines, so DRA-CUS-1 (Shopify's, on the merchant's request) is left as it is.
- **cap_ids (a reading):** DRF-CUS-41 and DRE-CUS-19 serve CM-CUS-010; DRA-CUS-5 serves CM-TRU-007; DRT-CUS-23 serves CM-TRU-005; DRF-CUS-40 serves CM-CUS-005; DRR-CUS-16 serves CM-CUS-010; DRR-CUS-18 serves CM-CUS-001.
- **Questions 2 and 4:** the answers name the BigCommerce, Zid, Salla and WooCommerce items above.
  - Salla's Merchant API holds customer export and delete. They are operations, so no row writes them here, and they are named at their keys.
  - Zid's WhatsApp opt-out is a dashboard route only.

## Sweep, 14 December

A sweep for three kinds of gap (absences a complete list shows, statements newly cited, the corrections' leftovers); each input and its outcome is a row of `review/sweep-b.tsv`.

- **Absent from a complete list:** DRF-CUS-18 (Shopify, WooCommerce: no loyalty points); DRS-CUS-5 (Shopify's `CustomerState` and the WC REST controllers hold no blocked customer). Both now vary.
- **Filled:** DRF-CUS-15 and DRF-CUS-16, WooCommerce's `total_spent` and `orders_count`, in the wc/v2 customer schema (`WC_REST_Customers_V2_Controller`), which wc/v3's overrides and leaves out; by role.
- **Not changed, noted in shape:** DRF-CUS-3 (Shopify, WooCommerce) and DRF-CUS-5 (WooCommerce) hold the city or phone only inside the customer's addresses, DRF-CUS-2.
- **Regrouped by the check's new rule:** Shopify to `role` in DRF-CUS-4 and DRF-CUS-5.
- **Added:** DRA-CUS-6, the shopper's cookie consent set through BigCommerce's REST Storefront API with no scope (064 L11); DRX-CUS-5, BigCommerce's server-side sign-in with a private token (020 L25, sources-2), by role beside Shopify's.
- DRE-CUS-19 is cited by statement BC-S-0204 now; BigCommerce was its only holder until Shopify's re-read of 27 December added CUSTOMERS_ENABLE and CUSTOMERS_DISABLE (`role: bigcommerce, shopify`, `differ`: two topics on an account enabled or disabled, against one on any change of a channel's login access).

## Corrections after the whole review (`review/whole.tsv`, `review/whole-corrections.tsv`)

- **DRF-CUS-17:** the shape no longer says the wallet's movements are DRE-EXT-12. DRE-EXT-12 is one event, a customer wallet transaction initiated (Salla only); the movements themselves are not held in these rows.


## Capabilities added after Q3's rescoring (`studies/class-model/q3/domain-rescore.md`)

- `CM-LOY-001`: held by DRF-CUS-17 (Q3 rows SEL-02).
- `CM-MKT-007`: held by DRF-CUS-22, DRF-CUS-23, DRF-CUS-24, DRE-CUS-12, DRE-CUS-13 (Q3 rows MKT-02).
- `CM-LOY-004`: held by DRF-CUS-18, DRR-CUS-18 (Q3 rows LOY-01).
- `CM-NTF-004`: held by DRR-CUS-6, DRR-CUS-7 (Q3 rows NTF-03).
- `CM-CNT-008`: held by DRT-CUS-18, DRT-CUS-18, DRR-CUS-8 (Q3 rows CNT-02, CNT-04).

## Shopify's not-held cells read again (part 13 of the not-held reading)

Each row's outcome, steps and note are in `studies/class-model/domain/review/shopify-not-held-run13.tsv`; where each row left `not held` was looked for, in `studies/class-model/domain/review/not-held-reads-part13.tsv`. Every basis and `meanings` below is a reading, for the review.

- **Absent from WebhookSubscriptionTopic:** DRE-CUS-15 (no customer-address topic).
- **Held another way:** DRF-CUS-28 (`elsewhere in its model`: QueryRoot.customerSegmentMembership: `role: shopify, salla`, `differ`).
- **Held in another row:** DRT-CUS-8 (DRT-CUS-7, the one hCaptcha setting for the login pages), DRX-CUS-1 (DRR-CUS-6, the store's own identity provider).
- **Not held:** DRR-CUS-18, DRR-CUS-3, DRR-CUS-5, DRR-CUS-8, DRT-CUS-11, DRT-CUS-2, DRT-CUS-22, DRT-CUS-23, DRT-CUS-6.
