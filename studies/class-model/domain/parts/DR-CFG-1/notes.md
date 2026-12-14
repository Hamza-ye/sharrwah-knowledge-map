# DR-CFG-1, the store's setting, with its scope (part CFG, run sheet `DR-run-cfg.md`)

## Identifiers used

From `select/cfg.tsv`, part CFG, the rows whose `named_in` begins with DR-CFG-1:
- Shopify `admin-graphql-schema/2026-10:Shop` (its setting fields only; its identity, addresses, owner and status are DR-STO-2's), `:ShopPolicy` (read, not written: see below), and the list `admin-settings-nav/fake-demo-sharrwah`.
- Salla `GET /settings`, `GET /settings/fields/{slug}`, `PUT /settings/fields/{slug}` (OpenAPI); the answers `GET api.salla.dev/admin/v2/settings`, `.../settings-center/settings/`, `.../settings-center/settings/general`, `.../settings/basic`.
- Zid the answers `GET` and `POST hermod.zid.sa/v1/managers/store/settings/`, `GET .../account/settings`; the page `051-docs.zid.sa` (OneSignal store settings).
- WooCommerce `WC_REST_Settings_Controller`, `WC_REST_Setting_Options_Controller`; the answers `wc/v3/settings/general`, `wc-admin/options`, `wp/v2/settings`; the list `woocommerce/options`.
- BigCommerce the lists `settings-list`; the page `rest/admin/management/settings.md`; the answers `controlpanel/config` (its plan, trial and experiments are read under DR-CFG-2 and DR-CFG-3) and `v3/settings/storefront/status`.
- Outside the part's extract: Zid `GET /v1/managers/account/store StoreCorePresenter.timezone` (in `extract/zid.tsv`, found while searching before writing `not held` for the time zone; DRT-CFG-1).
- Statements of `select/cfg-CFG-statements.tsv` on CM-ACC-006 and CM-ACC-009.

## cap_ids (a reading)

CM-ACC-006 (the store's general settings: DR-CFG-1, DRF-CFG-1, DRF-CFG-2, DRT-CFG-1 to DRT-CFG-3, DRR-CFG-2, DRR-CFG-3, DRE-CFG-1) and CM-ACC-009 (the site hidden before launch: DRT-CFG-4, DRR-CFG-1, DRX-CFG-1).

## Counts

- Rows: 1 record, 2 fields, 4 settings, 3 rules, 1 event, 1 extension point.
- Class items Shopify alone holds: 0.
- Extract rows of this record's identifiers (by the source each comes from, a reading): about 1,729, of which 36 are cited; about 1,693 stay in `extract/` at their keys. Most are WooCommerce's options table (576), BigCommerce's control panel configuration (402, most of it staff permissions, which are DR-STO-4's), Salla's settings answers and Zid's OneSignal page. The grain kept relation fields and the settings themselves; the settings' value fields (type, value, default, label) stay at their keys.

## Readings, for the review

- **Root types:** Shopify: the settings are fields of `Shop` (DR-STO-2's root type, so not cited again as this record); the cell cites the admin's settings sections (`admin-settings-nav`), a role. Salla: `GET /settings Settings` (slug, type, value), each setting by its slug. Zid: a store setting record (id, namespace `code`, `key`, `value`), as the OneSignal operation states and the store settings answer shows. WooCommerce: a setting (`WC_REST_Setting_Options_Controller`, its id and `group_id`) inside a setting group (`WC_REST_Settings_Controller`). BigCommerce: the Settings V3 resources, one per area. `declared meaning: salla, zid, woocommerce, bigcommerce; role: shopify`, meanings `differ` (one object of fields against a list of keyed settings).
- **DRF-CFG-1** `declared meaning: zid, woocommerce`, `same`: Zid "Settings namespace code" and WooCommerce "An identifier for the group this setting belongs to." both group a setting. DRF-CFG-1 is open only because WooCommerce is outside this record's role (roles.tsv).
- **DRF-CFG-2** (Salla only): every setting in the answer carries `feature`, null in every setting seen.
- **DRT-CFG-1** `declared meaning: shopify, bigcommerce; role: zid, woocommerce`, `same`: Zid's store record has a `timezone` field with no description, WooCommerce's is the WordPress site setting `timezone`.
- **DRT-CFG-2** `declared meaning: shopify, bigcommerce; role: woocommerce`, `same`.
- **DRT-CFG-3** `declared meaning: shopify; role: woocommerce`, `same` (WooCommerce's option seen in the test store's options table). DRT-MKS-6 holds the market-level price inclusion; this row is the store-level one.
- **DRT-CFG-4** `declared meaning: shopify, woocommerce; role: salla, bigcommerce`, `same`: Shopify's private mode and WooCommerce's coming-soon mode state that the storefront is hidden before launch; Salla holds a setup step named launch (pending in the store seen), BigCommerce a pre-launch password and message on the storefront status. Kept apart from maintenance mode, which DR-STO-2 holds as a state (DRS-STO-8).
- **DRR-CFG-1** `declared meaning: shopify, woocommerce`, `same`: Shopify restricts a new store to private mode by default; WooCommerce's install routine adds the coming-soon option as `yes`. DRR-CFG-1 is open only because WooCommerce is outside the role.
- **DRR-CFG-2** (BigCommerce only): the store's settings are the global defaults a channel may override. A channel is a scope the closed list of `setting_scope` does not name; it is written in the rule's text.
- **DRE-CFG-1** (BigCommerce only): `store/information/updated`. Shopify's `shop/update` is the same place in the flow, but DR-STO-2 already writes it (DRE-STO-1); a join of the two is the coordinator's.

## Question 1: what settings a store holds, at which scope, and who may change them

- **What the records hold.** Each platform keeps the store's settings in its own shape (DR-CFG-1): Shopify as fields of one store object, grouped in the admin into sections (General, Plan, Billing, Users, Payments, Checkout and others); Salla as keyed settings (`orders.receive_orders` and others), each with a type and a value, and in a settings center of sections; Zid as setting records under a namespace (DRF-CFG-1); WooCommerce as settings inside setting groups (DRF-CFG-1); BigCommerce as resources per area (store profile, locale, units of measurement, SEO, storefront status and others). The general settings written here: the time zone (DRT-CFG-1: Shopify, Zid, WooCommerce, BigCommerce), units of weight and measure (DRT-CFG-2: Shopify, WooCommerce, BigCommerce), whether prices include tax (DRT-CFG-3: Shopify, WooCommerce), and the storefront hidden before launch (DRT-CFG-4: all but Zid). Earlier runs hold the store-wide settings of their own records (currencies DRT-PAY-8 to DRT-PAY-13, orders DRT-ORD-1 to DRT-ORD-23, markets DRT-MKS-*), and they are not repeated here.
- **Scope.** Every setting written here is `store`. The records state two other scopes: a market (DRT-MKS-8, Salla, an earlier run's row) and a channel, whose own settings override the store's global defaults (DRR-CFG-2, BigCommerce only). Zid's namespace scopes which settings an operation may read: its OneSignal operation states it is "hard-scoped" to the `one_signal` namespace (DRF-CFG-1's source).
- **Who may change them** (permission rows are DR-STO-4's, app scopes DR-EXT-5's; named here by their keys from the statements read):
  - Shopify: the General settings section is gated by the staff permission `PREFERENCES` (SH-S-5131).
  - Salla: the staff permissions `store_setting_browse`, `store_setting_edit_basic_info` and `store_setting_edit_setting` (SA-S-2384 and its neighbours), and `account_setting_management` for deleting the store from the General section; an app reads and changes settings through `GET /settings` and `PUT /settings/fields/{slug}`, whose operations name the scope `offline_access`.
  - Zid: the staff permissions `manage.store.settings` and `store.info.manage` (ZD-I-0519, ZD-E-13554d3b); the app scopes `third_store_details_read` and `third_store_details_write` (ZD-S-0087, ZD-I-0091). The store settings `POST` was refused on the demo store ("This action is not allowed on demo store").
  - BigCommerce: the app scope `store_v2_information` with modify (BC-S-0268); the control panel configuration shows a staff permission `Manage_Settings`.
  - WooCommerce: not stated in anything this part holds.
- Rules on settings: a new store starts hidden (DRR-CFG-1, Shopify, WooCommerce); changing the store's country requires a zero wallet balance first (DRR-CFG-3, Zid only). Extension: a plugin or application syncs or exempts requests from the coming-soon mode (DRX-CFG-1, WooCommerce only).
- Open rows: DRF-CFG-1, DRF-CFG-2, DRT-CFG-1, DRT-CFG-3, DRT-CFG-4, DRR-CFG-1, DRR-CFG-2, DRR-CFG-3, DRE-CFG-1, DRX-CFG-1.

## Where "not stated" is written

- Who may change a setting on WooCommerce: not stated (question 1 above).
- `not held` cells, after searching this part's extract and each platform's skeleton under other names (timezone, time_zone, weight, unit, tax included, coming soon, launch, maintenance): Salla's time zone, units and price inclusion; Zid's units, price inclusion and pre-launch visibility; Shopify's setting group field (its admin sections are a navigation list, no field on a setting).

## Read and left

- Salla's store-country statement (SA-S-0141, the country decides the government documents asked for) is already cited by DRF-STO-2 and DRR-STO-2.
- ShopPolicy and its types (refund, shipping, privacy, terms of service and others) were read and not written: the store's published policies would be a setting of their own; DRT-ORD-511 holds Zid's refund and exchange policy.
- Shopify's order number prefix and suffix are an order's settings (DR-ORD-1's), not written here; `Shop.customerAccounts` is the customer hub's (sign-in settings, by the run sheet); the currency fields are DR-PAY-5's.
- Zid's `account/settings` (two-factor sign-in, OTP delivery, trusted devices) are the manager account's sign-in settings, left to the customer hub's sign-in record (the run sheet) or to DR-STO-3.
- Salla's `settings/basic` holds the store's identity, contacts, social accounts and default location: DR-STO-2's identity, not written here.
- The statements selected by identifier for CM-STF-005, CM-SHP-015, CM-MKT-015, CM-SFR-*, CM-PTN-*, CM-APP-*, CM-DVT-* and CM-API-008 are route patterns of Salla's partners portal and dashboard naming `/settings`; they state no setting.

## Records proposed

None.
