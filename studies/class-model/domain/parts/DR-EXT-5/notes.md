# DR-EXT-5 the app installation and its authorization: notes

## Identifiers used

From [`select/ext.tsv`](../../select/ext.tsv), part EXT-B:
- Shopify: `AppInstallation` (hop 1), `App`, `AccessScope`, `StorefrontAccessToken` (hop 1); `scopes all`, of which the Dev Dashboard's scope list is cited (the admin permission tree is STO's, read, not cited); the three `app-install-consent` pages (collabs cited; marketplace-connect and search-and-discovery read, the same headings); the delivery `app/scopes_update`; the topic `app/uninstalled` (cited at the Admin API's enum value).
- Salla: `POST /exchange-authority/v1/introspect` (two operations of one path, the first cited), `GET` and `POST /apps/{app_id}/settings`; the answers `marketplace/v2/apps/installed`, `.../statuses`, `.../e-1793945445`, its `history`, `settings` and `token/authorize`, and `apps/{id}/install`; the deliveries `app.installed`, `app.store.authorize`, `app.uninstalled`, `app.settings.updated`; the topics `app.trial.started`, `app.trial.expired`, `app.subscription.started` (DR-EXT-1's DRE-EXT-9, left).
- Zid: the pages `zid-app-activation-oauth-policy` (071) and `merchant-activation` (050, read: it is Zid Payments' provider onboarding, DR-EXT-2's subject, and is left); the answers `market/apps/`, `market/apps/16`, `install-js/16`, `uninstallation-reasons` (read, left).
- WooCommerce: the table `woocommerce_api_keys`; the answers `wc-admin/plugins/installed`, `active` and `install`.
- BigCommerce: the answers `admin/iac/apps` and `apps/58914/express_install`; the page `storefront-api-tokens/overview.md` (006).

Statements cited (DR-EXT-4's are in its notes): SH-S-0060, SH-S-0219, SH-S-0692, SH-S-0693, SH-S-0694, SH-S-0698, SH-S-0739, SH-S-0757, SH-S-7054, SH-S-7144; SA-S-0023, SA-S-0028, SA-S-0186, SA-S-1546, SA-S-1649 to SA-S-1653, SA-S-1655, SA-S-1656, SA-E-0f824681, SA-E-16d7c4df, SA-E-3ac2f784, SA-E-a10aaee7, SA-E-dc801891, SA-E-e8d99491; ZD-S-0075, ZD-S-0861, ZD-S-0863, ZD-S-0864, ZD-S-0872, ZD-S-0873, ZD-S-0875, ZD-S-0882, ZD-S-0889, ZD-S-0892, ZD-S-0893, ZD-E-2f382bec, ZD-I-0076 to ZD-I-0078, ZD-I-0082 to ZD-I-0084, ZD-I-0122, ZD-I-0124; WC-S-0583, WC-S-0887, WC-S-0922, WC-S-5340, WC-S-5342; BC-S-0303, BC-S-0306, BC-S-0324, BC-S-0325, BC-S-0327, BC-S-0328, BC-S-0329, BC-S-0462.

## The statements read, by platform (both records)

All 833 rows of [`select/ext-EXT-B-statements.tsv`](../../select/ext-EXT-B-statements.tsv) were read: 49 by identifier, 578 as regional witness, 206 under rule (b′). A statement listed under two capabilities is two rows, and is counted twice.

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
    - DRR-EXT-31, Shopify, Salla, Zid and BigCommerce: each states a review before listing; only Shopify's and Salla's also state a rejection, so the rule says so.
    - DRR-EXT-32, all five.
    - DRR-EXT-33, Shopify and WooCommerce. Salla's statement is put in a `role` group only because [check_domain.py](../../../../../method/check_domain.py) fails on it in a `declared meaning` group (below).
  - Every other multi-platform row is `role`: answers and deliveries carry no descriptions, and scopes are joined by the action they gate, never by their names. A scope's own description joins nothing here: BigCommerce's table describes each scope ("View and modify orders"), and some Zid pages do ("Full read & write access to orders"), but Shopify's list and Salla's give names only, and Zid's "Orders Read & Write" restates the key; no row holds two platforms' descriptions of the same action.
- **Meanings.**
  - `same`:
    - DRE-EXT-24, Shopify, Salla and Zid. BigCommerce's `store/app/uninstalled` (BC-S-0329) is not cited here: its own description, "Fires when a client store is cancelled and uninstalled from the platform", states the store's cancellation, and DR-STO-2's DRS-STO-7 holds it.
    - DRE-EXT-23, DRE-EXT-28, DRF-EXT-23 to DRF-EXT-25, DRF-EXT-27, DRF-EXT-31, DRS-EXT-11, DRX-EXT-12 to DRX-EXT-14, DRR-EXT-31, DRR-EXT-33, DRA-EXT-23 and DRA-EXT-26.
    - The scope rows with more than one holder: DRA-EXT-28, DRA-EXT-29, DRA-EXT-30, DRA-EXT-31, DRA-EXT-33, DRA-EXT-34, DRA-EXT-36, DRA-EXT-38, DRA-EXT-39, DRA-EXT-42, DRA-EXT-48 and DRA-EXT-50.
  - `differ`:
    - The record row.
    - DRF-EXT-29: a status name, booleans, a list of active plugins. DRF-EXT-30: Salla `private`, Zid `1`, BigCommerce `single_click`, each a type of its own platform.
    - DRE-EXT-27.
    - DRR-EXT-32: Shopify and BigCommerce at their sole discretion; Salla, Zid and WooCommerce for violations or at discretion.
    - DRT-EXT-6.
    - DRA-EXT-25: a custom app developed in the admin; a direct API integration page; a store-level API account.
    - DRA-EXT-27: Shopify one token type with scopes; BigCommerce three kinds of token.
    - DRA-EXT-40, DRA-EXT-41, DRA-EXT-49, DRA-EXT-52: different scope grains (DRA-EXT-40: Zid reads shipping methods only; DRA-EXT-41: Zid's scopes are on abandoned carts).
- **States.** DRS-EXT-11 to DRS-EXT-16 are the filters of Salla's installed-apps list (one store, seen). Its elements are different things: `all` and `private` are not states, and `renewal` (a subscription ending soon) is a notice; these three are left.
- **Zid's partner statuses** (071, section 9: Setup in progress, Connected, Service ready, Disconnected) are stated as "partner-facing meanings, not required Zid dashboard labels". They are the partner's service, not Zid's record, so no state row is written for them.
- **The scope rows' actions** name the record by id, as STO's permission rows do, from the run sheets' records (DR-CAT-, DR-INV-, DR-CUS-, DR-CFG-, DR-ORD-, DR-PAY-, DR-STO-, DR-MKS- and DR-EXT- ids). Where no record of this round holds the thing, they name it by the platform's own name (companies, discounts, payment terms, gift cards, store credit, taxes, subscriptions, the storefront's and the buyer's data).
- **Readings in the scope rows:** Zid's `orders.read_write` on the operation that creates reverse orders is read as gating returns (DRA-EXT-39); Zid's `orders.read` on the credit notes list as reading credit notes (DRA-EXT-68); Zid's `inventories.*` sit on the location operations, so they gate locations (DRA-EXT-33); BigCommerce's Account Subscriptions are read as the account's plan subscriptions (DRA-EXT-64); Salla's area Shipping names no record, so its row names the three it could gate (DRA-EXT-59).

## The app-scope rows

41 rows, DRA-EXT-28 to DRA-EXT-68, each an app scope or a group of them gating one action. After review, the four platforms' scope lists are read whole: each scope that gates an action on a record of this round (the run sheets' records, money's among them) is in a row, its record named by id; the rest stay at their keys, counted here.
- Shopify: 23 rows, 109 of the Dev Dashboard's 174 scopes. DR-EXT-3 holds 12 money scopes (DRA-EXT-4 to DRA-EXT-9). Of the 61 the run left, 8 gate this round's records and are written: purchase options (selling plans, DRA-EXT-57), legal policies, locales and checkout and customer accounts configurations (the store's settings, DRA-EXT-58). 53 stay at the list's key: the online store's content and theme, metaobjects, files, translations, marketing, analytics and reports, pixels and customer events, checkout branding, privacy settings, discovery, packing slips, payment notifications, cash tracking, resource feedback, the app proxy; `read_audit_events` and `read_rollouts` (no record of this round holds audit events or rollouts); `read_shopify_payments_provider_accounts_sensitive` (its name alone does not say whose account it reads; DR-PAY-2's nearest row is DRA-EXT-7, money's).
- Salla (the Partners portal's list, 24 areas, 48 scopes, `portal-app-scopes`, stated in a complete list): 22 scopes written, in DRA-EXT-28, DRA-EXT-29, DRA-EXT-33, DRA-EXT-34, DRA-EXT-41, DRA-EXT-42, DRA-EXT-48, DRA-EXT-49, DRA-EXT-52 and DRA-EXT-59; 6 are money's rows' (`orders.read`, `transactions.read`, `settlements.*`, `customer-wallets.*`); 20 stay at their keys: `payments.*` (money's area, whose name does not say which of its records), `taxes.*`, `specialoffers.*`, `countries.*`, `dns-records.*`, `marketing.*`, `reviews.*`, `metadata.*`, `exports.*` (no record of this round), and `subscriptions.*` (its name does not say whose subscriptions; DRA-EXT-51 keeps the delivery's `subscriptions.read`). The install delivery's scopes stay cited beside them.
- BigCommerce (the OAuth scope tables, 091-docs.bigcommerce.com L196 to L271, 60 scopes): 11 were in rows; 23 written now, in DRA-EXT-28, DRA-EXT-31, DRA-EXT-33, DRA-EXT-38, DRA-EXT-41, DRA-EXT-42, DRA-EXT-48, DRA-EXT-49 and DRA-EXT-60 to DRA-EXT-65 (the account scopes on its users, stores, apps and subscriptions among them); `store_v2_default`, which BigCommerce describes only as the webhooks' scope, moved from DRA-EXT-49 to DRA-EXT-52. 26 stay at their keys: `store_v2_orders_read_only` (reading orders is DRA-EXT-4's action, money's) and `store_payments_methods_read` (DRA-EXT-3's action, money's), which belong in those rows; the storefront token scopes (no record of this round holds a token); the read-only channel scopes, checkout content, content, fulfilment methods (its description names no record of this round), marketing, metafields, stored payment instruments, translations, themes, B2B Edition and account checkouts. Writing orders is `store_v2_orders`, DRA-EXT-4's key, so DRA-EXT-34's BigCommerce cell stays `not held`. The account scopes are also on 001-docs.bigcommerce.com (L46 to L51), which DRF-STO-34 and DRF-STO-35 cite as fields.
- Zid (no list: each API reference page states its operation's scopes; 37 distinct keys on the held pages): 3 were in DRA-EXT-52; 21 written now, each at one operation's page, in DRA-EXT-28, DRA-EXT-29, DRA-EXT-33, DRA-EXT-34, DRA-EXT-36, DRA-EXT-39 to DRA-EXT-42, DRA-EXT-49, DRA-EXT-50 and DRA-EXT-66 to DRA-EXT-68. The same key on other pages is not cited again. 13 stay at their keys: coupons and bundle offers (5, no record of this round), loyalty (3), push notifications, countries and cities, `third_payment_read` (DRA-EXT-3's action, money's), and the customer wallet scopes (DRA-EXT-8's action, money's). `orders.read` on the order list and view pages stays too: reading orders is DRA-EXT-4's action. `third_create_order` is written in DRA-EXT-36 at its scope lines; ORD's DRA-ORD-12 cites the drafts operation itself and names the scope as this part's row.
- WooCommerce: none. It has no scopes. A REST API key has a permission (DRF-EXT-34) and acts for a user (DRF-EXT-35). The labels Read, Write and Read/Write (WC-S-0277 to WC-S-0279) sit in a view the key reader cannot resolve, as DR-EXT-3's notes say.

How scopes are requested, granted, changed and revoked:
- Requested: the app declares them (DRF-EXT-25). Shopify's are required or optional. The review approves them: at Shopify, restricted scopes (DRR-EXT-19 of DR-EXT-3) and protected customer data (DRR-EXT-36); at Zid, each scope with its justification (DRR-EXT-37).
- Granted: by the merchant at install (DRA-EXT-10 of DR-EXT-3; DRF-EXT-24; the consent page, DRF-EXT-33). Shopify grants scopes only to public or custom apps (DRR-EXT-34).
- Changed: Shopify's optional scopes are requested after installation (DRF-EXT-25). A change is delivered with the scopes before and after (DRF-EXT-26, DRE-EXT-18). Salla's merchant reauthorizes an app (DRA-EXT-24).
- Revoked: by uninstalling (DRE-EXT-24). A revoke apart from uninstall is not stated in these rows.

## What the rows let a reader answer

**Question 2. How an app is installed and authorized: the authority it gets, who grants it, and which events tell it of changes.**
- *The app store.* An app is reviewed before it is listed on Shopify, Salla, Zid and BigCommerce (DRR-EXT-31, established); Shopify and Salla state that it can be rejected there, and Zid states a rejection during review in DRR-EXT-32. Every platform may suspend, disable or remove an app (DRR-EXT-32). Salla publishes an app only once its developer's identity is verified (DRR-EXT-44). Its developer supports it on Shopify, Salla and WooCommerce (DRR-EXT-33).
- *Installing.* The merchant installs or activates the app on all five (DRA-EXT-23); the staff permissions that gate it are STO's rows. At Zid, a paid plan is paid through Zid first (DRR-EXT-38), and Zid records the installation at the token exchange (DRR-EXT-39). Shopify and BigCommerce send the merchant to, or call, the app's own install and launch URLs (DRX-EXT-12). A WooCommerce plugin is installed into the store itself (the record row).
- *Authority.* The app gets the scopes the merchant grants (DRF-EXT-24), each gating an action on a record (DRA-EXT-28 to DRA-EXT-68). It calls the API with a token: Salla a bearer token with an expiry and a refresh token (DRF-EXT-27, DRF-EXT-28); Zid the store's OAuth token beside the partner's token on every call (DRF-EXT-27, DRQ-EXT-27). An app never asks the merchant for the platform's tokens or passwords (DRR-EXT-40). Its settings are kept per store (DRF-EXT-31, DRX-EXT-13), and at Salla they are replaced whole (DRR-EXT-42). Its page can be shown inside the admin, where Salla's app verifies the merchant through a short-lived token (DRX-EXT-14, established; DRQ-EXT-25). A Zid app can add a script to the store's pages (DRX-EXT-15). After uninstall, Shopify's developer deletes the merchant's data within 30 days (DRQ-EXT-24).
- *Who grants it.* The merchant, at install. For BigCommerce and WooCommerce, who grants an app's scopes is not stated in these rows. For BigCommerce, a store-level API account's scopes are fixed once created (DRR-EXT-20).
- *Events that tell the app of changes:*
  - installed (DRE-EXT-23, established; Shopify's topic enum names APP_UNINSTALLED and APP_SCOPES_UPDATE, and none for an install);
  - uninstalled (DRE-EXT-24, established: Shopify, Salla, Zid);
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
- fields: DRF-EXT-26, DRF-EXT-33, DRF-EXT-34, DRF-EXT-35, DRF-EXT-36;
- states: DRS-EXT-13, DRS-EXT-15;
- events: DRE-EXT-26;
- rules: DRR-EXT-33, DRR-EXT-34, DRR-EXT-35, DRR-EXT-36, DRR-EXT-37, DRR-EXT-39, DRR-EXT-40, DRR-EXT-42;
- actors: DRA-EXT-32, DRA-EXT-35, DRA-EXT-37, DRA-EXT-43, DRA-EXT-45, DRA-EXT-46, DRA-EXT-47, DRA-EXT-51, DRA-EXT-55, DRA-EXT-56, DRA-EXT-57, DRA-EXT-58, DRA-EXT-59, DRA-EXT-60, DRA-EXT-61, DRA-EXT-62, DRA-EXT-63, DRA-EXT-64, DRA-EXT-66, DRA-EXT-68.

All but DRR-EXT-33 are held by one platform. DRR-EXT-33's `declared meaning` group lacks Salla. Capture would close each.

## Where "not stated" is written

- Authority: DRA-EXT-22 (DR-EXT-4), DRA-EXT-24, DRX-EXT-15; Zid's and WooCommerce's in DRX-EXT-13; "not stated in these rows" in DRA-EXT-21, DRA-EXT-23 and DRA-EXT-25, whose staff permissions are STO's.
- In the answers above: who grants scopes on BigCommerce and WooCommerce; a revoke apart from uninstall; a WooCommerce plugin's install event; and, in DR-EXT-4's notes, ordering, Shopify's and Salla's retries, and how Salla's, Zid's and BigCommerce's deliveries are identified.

## Class items Shopify alone holds

18: DRF-EXT-26, DRF-EXT-33, DRF-EXT-36, DRR-EXT-34, DRR-EXT-35, DRR-EXT-36, and the scope rows DRA-EXT-32, DRA-EXT-35, DRA-EXT-37, DRA-EXT-43 to DRA-EXT-47, DRA-EXT-55 to DRA-EXT-58. Salla alone holds DRS-EXT-13, DRS-EXT-15, DRE-EXT-25, DRE-EXT-26, DRE-EXT-29, DRR-EXT-42, DRA-EXT-51, DRA-EXT-59; Zid alone DRE-EXT-30, DRR-EXT-37, DRR-EXT-39, DRR-EXT-40, DRA-EXT-66, DRA-EXT-68; WooCommerce alone DRF-EXT-34, DRF-EXT-35; BigCommerce alone DRA-EXT-60 to DRA-EXT-64. Read again for Shopify, these now have Shopify as a second holder: DRF-EXT-28, DRF-EXT-32, DRS-EXT-12, DRS-EXT-14, DRS-EXT-16, DRR-EXT-44, DRA-EXT-24 and DRA-EXT-54 beside Salla; DRX-EXT-15, DRR-EXT-41 and DRA-EXT-67 beside Zid; DRA-EXT-65 beside BigCommerce; read again later, DRR-EXT-43 beside Salla, DRR-EXT-38 beside Zid, and DRR-EXT-45, DRR-EXT-48 and DRA-EXT-53 beside BigCommerce, each meaning differing.

## Extract rows left at their keys

This record cites 69 extract rows (the two records 130 of 2,329); 2,199 stay at their keys. Of this record's:
- Shopify: `App`'s listing fields (banner, icon, screenshots, pricing, handle, title and the like), `AppCredit`, `AppPurchaseOneTime`, `AppSubscription` and `AppRevenueAttributionRecord` (money's, DR-PAY-4), and `Channel`, `Publication` and `Metafield` (other hubs'); the two other consent pages.
- Salla: the installed-app answer's listing fields; the introspect operations' error envelopes.
- Zid: the market answers' listing fields, plans and suggested apps; the uninstallation reasons; 050.
- WooCommerce: the plugin install answer's details; the API key's `consumer_key`, `consumer_secret`, `nonces`, `truncated_key` and `last_access`.
- BigCommerce: the install view's listing fields; 006's closing heading.

## What the selection, the extracts, the statements or the check got wrong

- **[check_domain.py](../../../../../method/check_domain.py) crashes** (AttributeError at `description()`, line 317) when a `declared meaning` holder's cited value has a `title` that is an object: Salla's help-centre article (SA-E-3ac2f784, `title: {en, ar}`). Run twice with the same failure. Worked around by putting Salla in a `role` group in DRR-EXT-33; with the fix, DRR-EXT-33 could be `declared meaning: shopify, salla, woocommerce`.
- **WooCommerce statements in non-PHP release files don't resolve.** WC-S-0596 (`readme.txt` L43) has a cite key, but domain_keys reads every release key as code, so it fails and is not cited (DRR-EXT-31 lacks WooCommerce). Code statements must be cited as `<Class::function> <name>` items at the same lines, not by their phrase (WC-S-0025, WC-S-0080).
- **A JSON statement's phrase**, verbatim in the statement's compact text, is compared with the cited value written with spaces: SH-S-7142 is cited by `webhooks/*` alone.
- **Masked values in observed-sa.** Salla's app webhook secret (`partners/v1/api/app/{id}/webhooks`, `secret-regenerate`) and the authorization delivery's `access_token` and `refresh_token` are held as `"[hidden field]"`. Rule 2 of the evidence repository holds such values as captured; DRF-EXT-27 and DRF-EXT-28 state that the value is withheld.
- **The selection.**
  - Salla's portal-app-scopes and Zid's scope lists are not in [`select/ext.tsv`](../../select/ext.tsv); only Shopify has `scopes all`. After review, Salla's list is read from STO's extract and Zid's scopes from their pages (above).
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

## The extension locus ([references.tsv](references.tsv))

Each value is written as its cited lines state it, status `inferred` for all five: a value is a reading of its quotes, as the other axes' rows are.
- Shopify: apps that integrate through the APIs and can subscribe to webhook topics (`App`; 126-shopify.dev L14); functions Shopify invokes within the customer journey, on payment methods, cart lines, checkout validation, delivery options and fulfilment (the keys of DRX-EXT-6, DRX-ORD-2, DRX-ORD-3, DRX-ORD-504, DRX-ORD-501); apps embedded in the admin (`App.embedded`, DRX-EXT-14).
- Salla: apps whose main and only interaction is through the APIs; an app's page rendered in the merchant dashboard (DRX-EXT-14's key).
- Zid: partners' apps, through the APIs and linking tools Zid provides; embedded apps (DRX-EXT-14's key); an app installed as a script from the app market (DRX-EXT-15's keys, seen in an instance).
- WooCommerce and BigCommerce: unchanged.
- *A reading, beyond the lines:* on Shopify, Salla, Zid and BigCommerce the app's own code runs outside the store, at the developer's, except where the platform runs it (Shopify's functions) or shows it (embedded pages, Zid's storefront script); no cited line states where an app's code runs. Salla's shipment app function (DRX-ORD-503) is a further case of the platform calling an app inside a flow, not cited in the locus value.

## Corrections after review

As [`review/sto-ext-corrections.tsv`](../../review/sto-ext-corrections.tsv) lists them:
- **Records by id:** the scope rows' actions name the run sheets' records by id (the CAT, INV, CUS and CFG records among them, as STO's rows do) instead of platform types; DRA-EXT-38 names DR-ORD-4 for the constraint rules, DRA-EXT-41 DR-ORD-2 for the cart transforms, and DRA-EXT-47 no longer names DR-PAY-2.
- **Wording:** DRA-EXT-48 reads or writes order transactions (`store_v2_transactions` is the modify scope); DRA-EXT-51 reads subscriptions; DRA-EXT-55 reads or writes the storefront's data; DRR-EXT-31 states a review, with a rejection only where stated.
- **Cells:** Zid's `third_vat_read` in DRA-EXT-50, and Salla's and Zid's scopes on writing orders in DRA-EXT-34; BigCommerce's `store_v2_default` moved to DRA-EXT-52; BigCommerce dropped from DRE-EXT-24.
- **The scope lists:** read whole, with 12 new rows (DRA-EXT-57 to DRA-EXT-68) and cells added to 15 rows (above).
- **The locus:** all five rows `inferred`, each value as its lines state it, widened by the class's own rows (above).

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- DRE-EXT-23: Shopify `APP_INSTALLED`, absent from WebhookSubscriptionTopic. Established to varies.
- DRF-EXT-27: BigCommerce's permanent access_token (BC-S-0330), `role`. DRA-EXT-26: BigCommerce's unlisted apps, only by approved partners (BC-S-0326), `role` (unlisted read as for specific stores, a reading).
- New rules, BigCommerce alone: DRR-EXT-47 (each API account's scopes limited to its tasks' needs, stated as best practice; BC-S-0307), DRR-EXT-48 (account-level credentials reach every store of the account; BC-S-0301).
- The leftover: DRA-EXT-69, `write_own_subscription_contracts`, which pausing or activating a subscription contract (DR-CAT-6) requires, beside the user's `manage_orders_information` (DRA-STO-16). It is not in the Dev Dashboard's scope list; it is cited at the two mutations' access lines (dev-access-lines), stated on a page. `read_own_subscription_contracts`, required by the subscription topics, stays at WebhookSubscriptionTopic's values, which DR-CAT-6's events cite.
- The records added this round (the custom field and the custom record type of [`DR-run-cnt.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cnt.md), DR-MKT-1, DR-MKT-2, DR-CHN-1, DR-CHN-2): DRA-EXT-44 now holds the discount and code scopes of Salla (specialoffers.*, and marketing.*, which its coupon operations require), Zid (its five coupon and bundle-offer scopes) and BigCommerce (store_v2_marketing and its read-only scope), its action naming DR-MKT-1 and DR-MKT-2; DRA-EXT-30 adds BigCommerce's two read-only channel scopes and names DR-CHN-1 and DR-CHN-2; DRA-EXT-70 (new) holds BigCommerce's three metafield scopes for the custom field record of [`DR-run-cnt.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cnt.md); DRA-EXT-71 (new) Shopify's four metaobject scopes for its custom record type record. Left at their keys still: Salla `metadata.*` (countries, currencies and languages, not custom data), and the scopes the earlier notes name, less those now written (Salla 16, Zid 8, BigCommerce 19, Shopify 49).
- New rows whose status is open: DRR-EXT-47, DRA-EXT-69, DRA-EXT-70, DRA-EXT-71.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-LOY-002`: held by DRA-EXT-47 (Q3 rows SEL-02).
