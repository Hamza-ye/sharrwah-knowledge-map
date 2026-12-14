# DR-EXT-5 the app installation and its authorization: notes

## Identifiers used

From `select/ext.tsv`, part EXT-B:
- Shopify: `AppInstallation` (hop 1), `App`, `AccessScope`, `StorefrontAccessToken` (hop 1); `scopes all`, of which the Dev Dashboard's scope list is cited (the admin permission tree is STO's, read, not cited); the three `app-install-consent` pages (collabs cited; marketplace-connect and search-and-discovery read, the same headings); the delivery `app/scopes_update`; the topic `app/uninstalled` (cited at the Admin API's enum value).
- Salla: `POST /exchange-authority/v1/introspect` (two operations of one path, the first cited), `GET` and `POST /apps/{app_id}/settings`; the answers `marketplace/v2/apps/installed`, `.../statuses`, `.../e-1793945445`, its `history`, `settings` and `token/authorize`, and `apps/{id}/install`; the deliveries `app.installed`, `app.store.authorize`, `app.uninstalled`, `app.settings.updated`; the topics `app.trial.started`, `app.trial.expired`, `app.subscription.started` (DR-EXT-1's DRE-EXT-9, left).
- Zid: the pages `zid-app-activation-oauth-policy` (071) and `merchant-activation` (050, read: it is Zid Payments' provider onboarding, DR-EXT-2's subject, and is left); the answers `market/apps/`, `market/apps/16`, `install-js/16`, `uninstallation-reasons` (read, left).
- WooCommerce: the table `woocommerce_api_keys`; the answers `wc-admin/plugins/installed`, `active` and `install`.
- BigCommerce: the answers `admin/iac/apps` and `apps/58914/express_install`; the page `storefront-api-tokens/overview.md` (006).

Statements cited (DR-EXT-4's are in its notes): SH-S-0060, SH-S-0219, SH-S-0692, SH-S-0693, SH-S-0694, SH-S-0698, SH-S-0739, SH-S-0757, SH-S-7054, SH-S-7144; SA-S-0023, SA-S-0028, SA-S-0186, SA-S-1546, SA-S-1649 to SA-S-1653, SA-S-1655, SA-S-1656, SA-E-0f824681, SA-E-16d7c4df, SA-E-3ac2f784, SA-E-a10aaee7, SA-E-dc801891, SA-E-e8d99491; ZD-S-0075, ZD-S-0861, ZD-S-0863, ZD-S-0864, ZD-S-0872, ZD-S-0873, ZD-S-0875, ZD-S-0882, ZD-S-0889, ZD-S-0892, ZD-S-0893, ZD-E-2f382bec, ZD-I-0076 to ZD-I-0078, ZD-I-0082 to ZD-I-0084, ZD-I-0122, ZD-I-0124; WC-S-0583, WC-S-0887, WC-S-0922, WC-S-5340, WC-S-5342; BC-S-0303, BC-S-0306, BC-S-0324, BC-S-0325, BC-S-0327, BC-S-0328, BC-S-0329, BC-S-0462.

## The statements read, by platform (both records)

All 833 rows of `select/ext-EXT-B-statements.tsv` were read: 49 by identifier, 578 as regional witness, 206 under rule (b′). A statement listed under two capabilities is two rows, and is counted twice.

| Platform | Rows | Filled a cell of a row resting on extract rows | Added a row | Left |
| --- | --- | --- | --- | --- |
| Shopify | 70 | 3 | 18 | 49 |
| Salla | 528 | 5 | 17 | 506 |
| Zid | 90 | 7 | 15 | 68 |
| WooCommerce | 82 | 4 | 3 | 75 |
| BigCommerce | 63 | 5 | 10 | 48 |

What was left:
- Salla:
  - 27 rows of one Partners-portal route pattern (SA-E-63fbb433), read by their label;
  - the portal's and admin's route, menu and navigation lists;
  - the help-centre articles with nothing beyond a link;
  - the store's webhook topic labels, which are DR-EXT-1's lists;
  - the conditional-webhook event table, which states which events take conditions but says no "only" (DRR-EXT-28 stays Zid's);
  - terms that name a party's responsibility but no rule of these records.
- Zid: the dashboard's page and route keys, the plan-feature flags, the staff permissions (STO's), and the topics already written in DR-EXT-1 (DRE-EXT-9) and DR-EXT-3 (DRE-EXT-18).
- WooCommerce: the topic map (DR-EXT-1's), the settings controllers, the marketplace flags, and the API key's permission labels.
- BigCommerce: the 21 app-marketplace categories, by label.
- Shopify: the admin's app-section buttons, by label; DRA-EXT-10, DRR-EXT-18 and DRR-EXT-19 already cite SH-S-0754, SH-S-0755 and SH-S-0756.

## cap_ids (a reading)

CM-APP-001 (apps a store installs), CM-API-002 (app authorization), CM-API-003 (access scopes), CM-API-004 (protected customer data: DRR-EXT-36), CM-APP-004 (app lifecycle events: DRE-EXT-23 to DRE-EXT-30), CM-APP-010 (app settings: DRF-EXT-31, DRX-EXT-13, DRR-EXT-42), CM-APP-009 (custom apps: DRA-EXT-25, DRA-EXT-26, DRR-EXT-41, DRT-EXT-6), CM-API-001 (the developer API: DRQ-EXT-27), CM-APP-002 (the app store and its review: DRR-EXT-31, DRR-EXT-32, DRR-EXT-44).

## Root types (a reading)

- Shopify `AppInstallation`, with `App` and `AccessScope`.
- Salla the installed app as the merchant admin answers it (`marketplace/v2/apps/installed/<id>`), seen. No installation record is in the merchant API reference selected.
- Zid the installation Zid records at token exchange, as its OAuth policy states it (071, section 9). No installation answer is held; the market answer `market/apps/16` describes an app not installed.
- WooCommerce a plugin installed in the merchant's own installation (`wc-admin/plugins/installed`), seen; and, for authorization apart from a plugin, the REST API key (`woocommerce_api_keys`).
- BigCommerce the store's apps (`admin/iac/apps`, seen empty) and one app's install view (`express_install`).

The record row is `role` for all five, `differ`: Shopify's and Zid's are records of an authorization, Salla's an installed app with a status and a subscription, WooCommerce's a plugin in the store's own code, BigCommerce's an app the store lists.

## Readings to review

- **Bases.**
  - `declared meaning`:
    - DRE-EXT-23, Salla and Zid: "an app is installed on a merchant store", "the installation of the application".
    - DRE-EXT-24, Shopify and Salla.
    - DRX-EXT-14, Salla and Zid: Salla's request.token is "The short-lived token from the URL when the Salla render your App in the dashboard"; Zid's policy says embedded apps are shown inside its Merchant Dashboard.
    - DRR-EXT-31, Shopify, Salla, Zid and BigCommerce.
    - DRR-EXT-32, all five.
    - DRR-EXT-33, Shopify and WooCommerce. Salla's statement is put in a `role` group only because check_domain.py fails on it in a `declared meaning` group (below).
  - Every other multi-platform row is `role`: answers and deliveries carry no descriptions, and scopes are joined by the action they gate, never by their names.
- **Meanings.**
  - `same`:
    - DRE-EXT-24. BigCommerce's topic is "Fires when a client store is cancelled and uninstalled from the platform"; these notes read it as the app's uninstall from that store.
    - DRE-EXT-23, DRE-EXT-28, DRF-EXT-23 to DRF-EXT-25, DRF-EXT-27, DRF-EXT-31, DRS-EXT-11, DRX-EXT-12 to DRX-EXT-14, DRR-EXT-31, DRR-EXT-33, DRA-EXT-23 and DRA-EXT-26.
    - The scope rows with more than one holder: DRA-EXT-28, DRA-EXT-30, DRA-EXT-31, DRA-EXT-33 and DRA-EXT-42.
  - `differ`:
    - The record row.
    - DRF-EXT-29: a status name, booleans, a list of active plugins. DRF-EXT-30: Salla `private`, Zid `1`, BigCommerce `single_click`, each a type of its own platform.
    - DRE-EXT-27.
    - DRR-EXT-32: Shopify and BigCommerce at their sole discretion; Salla, Zid and WooCommerce for violations or at discretion.
    - DRT-EXT-6.
    - DRA-EXT-25: a custom app developed in the admin; a direct API integration page; a store-level API account.
    - DRA-EXT-27: Shopify one token type with scopes; BigCommerce three kinds of token.
    - DRA-EXT-49, DRA-EXT-52: different scope grains.
- **States.** DRS-EXT-11 to DRS-EXT-16 are the filters of Salla's installed-apps list (one store, seen). Its elements are different things: `all` and `private` are not states, and `renewal` (a subscription ending soon) is a notice; these three are left.
- **Zid's partner statuses** (071, section 9: Setup in progress, Connected, Service ready, Disconnected) are stated as "partner-facing meanings, not required Zid dashboard labels". They are the partner's service, not Zid's record, so no state row is written for them.
- **The scope rows' actions** name the record by id where one is in this round's merged files (DR-ORD-1, DR-ORD-3 to DR-ORD-7, DR-ORD-9, DR-ORD-10, DR-PAY-1, DR-PAY-2, DR-MKS-1, DR-EXT-4). Elsewhere they name the thing by the platform's own name (Product, InventoryLevel, Location, Customer, Company, PaymentTerms, discounts, taxes, subscriptions), because no record of this round holds it in the files these rows can read.

## The app-scope rows

29 rows, DRA-EXT-28 to DRA-EXT-56, each an app scope or a group of them gating one action:
- Shopify: 21 rows, 101 of the Dev Dashboard's 174 scopes. DR-EXT-3 holds 12 money scopes (DRA-EXT-4 to DRA-EXT-9). Left at the list's key: 61 scopes that gate the online store's content and theme, metaobjects, files, translations and locales, legal policies, marketing, analytics and reports, pixels and customer events, checkout branding and configurations, privacy settings, discovery, purchase options, packing slips, payment notifications, cash tracking, resource feedback, rollouts, the app proxy, audit events and the payments provider's sensitive accounts (a reading: none is a record of this round's merged files).
- Salla: 9 rows. 10 scopes come from one private app's install delivery, and `customers` from the portal's scope areas (SA-S-1546). The delivery's `orders.read`, `transactions.read`, `settlements.read_write`, `customer-wallets.read` and `payments.read` are money's (DRA-EXT-3, DRA-EXT-4, DRA-EXT-6, DRA-EXT-8) and are left. `dns-records.read`, `marketing.read`, `reviews.read`, `metadata.read` and `exports.read_write` are left at the delivery's key. Salla's scope list (portal-app-scopes) is not in this selection.
- BigCommerce: 9 rows, from 10 of the 11 scopes one app's install view requests (`store_v2_orders` is DRA-EXT-4's), the default scope (BC-S-0306) and `store_app_extensions_manage` (BC-S-0328).
- Zid: 1 row (DRA-EXT-52), from three webhook scopes. Zid states its scopes per operation, and only the webhook operations are in this part's extract. ORD's DRA-ORD-12 names Zid's `third_create_order` as this part's row. It is stated on `POST /v1/managers/store/drafts`, whose key DRA-ORD-12 already cites, so it is not written again here.
- WooCommerce: none. It has no scopes. A REST API key has a permission (DRF-EXT-34) and acts for a user (DRF-EXT-35). The labels Read, Write and Read/Write (WC-S-0277 to WC-S-0279) sit in a view the key reader cannot resolve, as DR-EXT-3's notes say.

How scopes are requested, granted, changed and revoked:
- Requested: the app declares them (DRF-EXT-25). Shopify's are required or optional. The review approves them: at Shopify, restricted scopes (DRR-EXT-19 of DR-EXT-3) and protected customer data (DRR-EXT-36); at Zid, each scope with its justification (DRR-EXT-37).
- Granted: by the merchant at install (DRA-EXT-10 of DR-EXT-3; DRF-EXT-24; the consent page, DRF-EXT-33). Shopify grants scopes only to public or custom apps (DRR-EXT-34).
- Changed: Shopify's optional scopes are requested after installation (DRF-EXT-25). A change is delivered with the scopes before and after (DRF-EXT-26, DRE-EXT-18). Salla's merchant reauthorizes an app (DRA-EXT-24).
- Revoked: by uninstalling (DRE-EXT-24). A revoke apart from uninstall is not stated in these rows.

## What the rows let a reader answer

**Question 2. How an app is installed and authorized: the authority it gets, who grants it, and which events tell it of changes.**
- *The app store.* An app is reviewed before it is listed, and can be rejected, on Shopify, Salla, Zid and BigCommerce (DRR-EXT-31, established). Every platform may suspend, disable or remove an app (DRR-EXT-32). Salla publishes an app only once its developer's identity is verified (DRR-EXT-44). Its developer supports it on Shopify, Salla and WooCommerce (DRR-EXT-33).
- *Installing.* The merchant installs or activates the app on all five (DRA-EXT-23); the staff permissions that gate it are STO's rows. At Zid, a paid plan is paid through Zid first (DRR-EXT-38), and Zid records the installation at the token exchange (DRR-EXT-39). Shopify and BigCommerce send the merchant to, or call, the app's own install and launch URLs (DRX-EXT-12). A WooCommerce plugin is installed into the store itself (the record row).
- *Authority.* The app gets the scopes the merchant grants (DRF-EXT-24), each gating an action on a record (DRA-EXT-28 to DRA-EXT-56). It calls the API with a token: Salla a bearer token with an expiry and a refresh token (DRF-EXT-27, DRF-EXT-28); Zid the store's OAuth token beside the partner's token on every call (DRF-EXT-27, DRQ-EXT-27). An app never asks the merchant for the platform's tokens or passwords (DRR-EXT-40). Its settings are kept per store (DRF-EXT-31, DRX-EXT-13), and at Salla they are replaced whole (DRR-EXT-42). Its page can be shown inside the admin, where Salla's app verifies the merchant through a short-lived token (DRX-EXT-14, established; DRQ-EXT-25). A Zid app can add a script to the store's pages (DRX-EXT-15). After uninstall, Shopify's developer deletes the merchant's data within 30 days (DRQ-EXT-24).
- *Who grants it.* The merchant, at install. For BigCommerce and WooCommerce, who grants an app's scopes is not stated in these rows. For BigCommerce, a store-level API account's scopes are fixed once created (DRR-EXT-20).
- *Events that tell the app of changes:*
  - installed (DRE-EXT-23, established; Shopify's topic enum names APP_UNINSTALLED and APP_SCOPES_UPDATE, and none for an install);
  - uninstalled (DRE-EXT-24, established);
  - scopes authorized or changed (DRE-EXT-18, money's);
  - settings updated, Salla (DRE-EXT-25);
  - trial started, Salla (DRE-EXT-26);
  - trial or subscription ended (DRE-EXT-27);
  - the app's charges (DRE-EXT-9, money's);
  - rated (DRE-EXT-28);
  - updated, Salla (DRE-EXT-29);
  - a private plan requested, Zid (DRE-EXT-30).
  - For WooCommerce, no event of a plugin's install is in these rows.

**Question 3. Authorization apart from an installed app.**
- WooCommerce: the merchant generates a REST API key with a permission, for a user, and enters it in the outside service (DRA-EXT-20 of DR-EXT-3; DRF-EXT-34, DRF-EXT-35).
- BigCommerce: the merchant creates a store-level API account in the control panel (DRA-EXT-25), whose token and scopes can't be changed (DRR-EXT-20).
- Shopify: custom apps developed in the admin (DRA-EXT-25), on every plan, with limited data access on the first (DRT-EXT-6).
- Zid: a direct API integration page in the dashboard (DRA-EXT-25), and private apps on the Professional or Enterprise plan or with API Access (DRT-EXT-6), installed only by the stores granted access (DRR-EXT-41).
- Partners build apps for specific stores on Shopify, Salla and Zid (DRA-EXT-26).
- Storefront tokens let an outside client read the storefront's data: Shopify's `StorefrontAccessToken` with its unauthenticated scopes (DRA-EXT-27, DRA-EXT-55, DRF-EXT-36), BigCommerce's storefront, private and customer impersonation tokens (DRA-EXT-27). Shopify's customer account scopes let an app act for the signed-in buyer (DRA-EXT-56).

Rows whose status is open:
- fields: DRF-EXT-26, DRF-EXT-28, DRF-EXT-32 to DRF-EXT-36;
- states: DRS-EXT-12 to DRS-EXT-16;
- events: DRE-EXT-25, DRE-EXT-26, DRE-EXT-29, DRE-EXT-30;
- extensions: DRX-EXT-15;
- rules: DRR-EXT-33 to DRR-EXT-45;
- actors: DRA-EXT-24, DRA-EXT-29, DRA-EXT-32, DRA-EXT-34 to DRA-EXT-41, DRA-EXT-43 to DRA-EXT-48, DRA-EXT-50, DRA-EXT-51, DRA-EXT-53 to DRA-EXT-56.

All but DRR-EXT-33 are held by one platform. DRR-EXT-33's `declared meaning` group lacks Salla. Capture would close each.

## Where "not stated" is written

- Authority: DRA-EXT-22 (DR-EXT-4), DRA-EXT-24, DRX-EXT-15; Zid's and WooCommerce's in DRX-EXT-13; "not stated in these rows" in DRA-EXT-21, DRA-EXT-23 and DRA-EXT-25, whose staff permissions are STO's.
- In the answers above: who grants scopes on BigCommerce and WooCommerce; a revoke apart from uninstall; a WooCommerce plugin's install event; and, in DR-EXT-4's notes, ordering, Shopify's and Salla's retries, and how Salla's, Zid's and BigCommerce's deliveries are identified.

## Class items Shopify alone holds

22: DRF-EXT-26, DRF-EXT-33, DRF-EXT-36, DRR-EXT-34, DRR-EXT-35, DRR-EXT-36, and the scope rows DRA-EXT-32, DRA-EXT-34 to DRA-EXT-41, DRA-EXT-43 to DRA-EXT-47, DRA-EXT-55, DRA-EXT-56. Salla alone holds DRF-EXT-28, DRF-EXT-32, DRS-EXT-12 to DRS-EXT-16, DRE-EXT-25, DRE-EXT-26, DRE-EXT-29, DRR-EXT-42 to DRR-EXT-44, DRA-EXT-24, DRA-EXT-29, DRA-EXT-50, DRA-EXT-51, DRA-EXT-54; Zid alone DRE-EXT-30, DRX-EXT-15, DRR-EXT-37 to DRR-EXT-41; WooCommerce alone DRF-EXT-34, DRF-EXT-35; BigCommerce alone DRR-EXT-45, DRA-EXT-48, DRA-EXT-53.

## Extract rows left at their keys

This record cites 69 extract rows (the two records 130 of 2,329); 2,199 stay at their keys. Of this record's:
- Shopify: `App`'s listing fields (banner, icon, screenshots, pricing, handle, title and the like), `AppCredit`, `AppPurchaseOneTime`, `AppSubscription` and `AppRevenueAttributionRecord` (money's, DR-PAY-4), and `Channel`, `Publication` and `Metafield` (other hubs'); the two other consent pages.
- Salla: the installed-app answer's listing fields; the introspect operations' error envelopes.
- Zid: the market answers' listing fields, plans and suggested apps; the uninstallation reasons; 050.
- WooCommerce: the plugin install answer's details; the API key's `consumer_key`, `consumer_secret`, `nonces`, `truncated_key` and `last_access`.
- BigCommerce: the install view's listing fields; 006's closing heading.

## What the selection, the extracts, the statements or the check got wrong

- **check_domain.py crashes** (AttributeError at `description()`, line 317) when a `declared meaning` holder's cited value has a `title` that is an object: Salla's help-centre article (SA-E-3ac2f784, `title: {en, ar}`). Run twice with the same failure. Worked around by putting Salla in a `role` group in DRR-EXT-33; with the fix, DRR-EXT-33 could be `declared meaning: shopify, salla, woocommerce`.
- **WooCommerce statements in non-PHP release files don't resolve.** WC-S-0596 (`readme.txt` L43) has a cite key, but domain_keys reads every release key as code, so it fails and is not cited (DRR-EXT-31 lacks WooCommerce). Code statements must be cited as `<Class::function> <name>` items at the same lines, not by their phrase (WC-S-0025, WC-S-0080).
- **A JSON statement's phrase**, verbatim in the statement's compact text, is compared with the cited value written with spaces: SH-S-7142 is cited by `webhooks/*` alone.
- **Masked values in observed-sa.** Salla's app webhook secret (`partners/v1/api/app/{id}/webhooks`, `secret-regenerate`) and the authorization delivery's `access_token` and `refresh_token` are held as `"[hidden field]"`. Rule 2 of the evidence repository holds such values as captured; DRF-EXT-27 and DRF-EXT-28 state that the value is withheld.
- **The selection.**
  - Salla's portal-app-scopes and Zid's scope lists are not in `select/ext.tsv`; only Shopify has `scopes all`.
  - BigCommerce's scope list and its webhook subscription resource are not selected.
  - WooCommerce's delivery code (`class-wc-webhook.php`) is not in the extract.
  - Zid's page bullets (failure thresholds' moves, 429 not counted as a failure) are not extracted as items.
- **Zid's and Salla's own sources disagree.** See DR-EXT-4's notes (DRF-EXT-20, DRR-EXT-26, DRR-EXT-29). Also, Salla's docs list describes `order.shipment.created` as "an order shipment return has been created", a topic DR-EXT-1 holds. Salla's `Webhook.version` enum calls version 1 "not used currently", while the create operation says to name it to use it.
- **Statements without a cite key that would matter**, not cited: BC-S-0318 (deactivation after 48 hours of retries), BC-S-0330 (a permanent access token once granted), BC-S-0326 (only approved partners create unlisted apps), BC-S-0307 (limit an account's scope), WC-S-0662 (two ways to authenticate), SH-S-1114 (`read_all_orders`).

## Proposed records

- **The API credential or token.** DR-EXT-3's notes proposed one, for WooCommerce's REST API key and BigCommerce's API accounts. This part adds:
  - Shopify's `StorefrontAccessToken`, with an id of its own (DRF-EXT-36, DRA-EXT-27);
  - BigCommerce's storefront, private and customer impersonation tokens (DRA-EXT-27);
  - WooCommerce's `woocommerce_api_keys` fields (DRF-EXT-34, DRF-EXT-35).
  These rows would move to it.
- **The app (the listing), apart from its installation.** Shopify's `App` and the market answers of Salla, Zid and BigCommerce each carry an id, a developer, pricing and a review. DRF-EXT-25, DRF-EXT-30, DRX-EXT-12 and DRR-EXT-31 to DRR-EXT-35 rest on the app rather than on one store's installation.
