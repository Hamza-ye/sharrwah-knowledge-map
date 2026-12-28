# DR-CFG-1, the store's setting, with its scope (part CFG, run sheet [`DR-run-cfg.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cfg.md))

## Identifiers used

From [`select/cfg.tsv`](../../select/cfg.tsv), part CFG, the rows whose `named_in` begins with DR-CFG-1:
- Shopify `admin-graphql-schema/2026-10:Shop` (its setting fields only; its identity, addresses, owner and status are DR-STO-2's), `:ShopPolicy` (read, not written: see below), and the list [`admin-settings-nav/fake-demo-sharrwah`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-settings-nav/fake-demo-sharrwah).
- Salla `GET /settings`, `GET /settings/fields/{slug}`, `PUT /settings/fields/{slug}` (OpenAPI); the answers `GET api.salla.dev/admin/v2/settings`, `.../settings-center/settings/`, `.../settings-center/settings/general`, `.../settings/basic`.
- Zid the answers `GET` and `POST hermod.zid.sa/v1/managers/store/settings/`, `GET .../account/settings`; the page `051-docs.zid.sa` (OneSignal store settings).
- WooCommerce `WC_REST_Settings_Controller`, `WC_REST_Setting_Options_Controller`; the answers `wc/v3/settings/general`, `wc-admin/options`, `wp/v2/settings`; the list `woocommerce/options`.
- BigCommerce the lists `settings-list`; the page `rest/admin/management/settings.md`; the answers `controlpanel/config` (its plan, trial and experiments are read under DR-CFG-2 and DR-CFG-3) and `v3/settings/storefront/status`.
- Outside the part's extract: Zid `GET /v1/managers/account/store StoreCorePresenter.timezone` (in [`extract/zid.tsv`](../../extract/zid.tsv), found while searching before writing `not held` for the time zone; DRT-CFG-1).
- Statements of [`select/cfg-CFG-statements.tsv`](../../select/cfg-CFG-statements.tsv) on CM-ACC-006 and CM-ACC-009.

## cap_ids (a reading)

CM-ACC-006 (the store's general settings: DR-CFG-1, DRF-CFG-1, DRF-CFG-2, DRT-CFG-1 to DRT-CFG-3, DRR-CFG-2, DRR-CFG-3, DRE-CFG-1 to DRE-CFG-3) and CM-ACC-009 (the site hidden before launch: DRT-CFG-4, DRR-CFG-1, DRX-CFG-1).

## Counts

- Rows: 1 record, 2 fields, 4 settings, 3 rules, 3 events (DRE-CFG-2 and DRE-CFG-3 added after review), 1 extension point.
- Class items Shopify alone holds: 0.
- Extract rows of this record's identifiers (by the source each comes from, a reading): about 1,729, of which 36 are cited; about 1,693 stay in [`extract/`](../../extract) at their keys. Most are WooCommerce's options table (576), BigCommerce's control panel configuration (402, most of it staff permissions, which are DR-STO-4's), Salla's settings answers and Zid's OneSignal page. The grain kept relation fields and the settings themselves; the settings' value fields (type, value, default, label) stay at their keys.

## Readings, for the review

- **Root types:** Shopify: the settings are fields of `Shop` (DR-STO-2's root type, so not cited again as this record); the cell cites the admin's settings sections (`admin-settings-nav`), a role. Salla: `GET /settings Settings` (slug, type, value), each setting by its slug. Zid: a store setting record (id, namespace `code`, `key`, `value`), as the OneSignal operation states and the store settings answer shows. WooCommerce: a setting (`WC_REST_Setting_Options_Controller`, its id and `group_id`) inside a setting group (`WC_REST_Settings_Controller`). BigCommerce: the Settings V3 resources, one per area. `declared meaning: salla, zid, woocommerce, bigcommerce; role: shopify`, meanings `differ` (one object of fields against a list of keyed settings).
- **DRF-CFG-1** `declared meaning: zid, woocommerce`, `same`: Zid "Settings namespace code" and WooCommerce "An identifier for the group this setting belongs to." both group a setting. DRF-CFG-1 is open only because WooCommerce is outside this record's role ([roles.tsv](../../roles.tsv)).
- **DRF-CFG-2** (Salla only): every setting in the settings answer carries `feature`. It is null on the orders settings and on most products settings, and names a feature on nine products settings (`products.show_sku` → `product-show-sku`, `products.default_weight` → `product-default-weight` and seven others, 0316.json). Each named feature is a key of the features map (DR-CFG-3), which lists its plans.
- **DRT-CFG-1** `declared meaning: shopify; role: zid, woocommerce, bigcommerce`, `same`: Zid's store record has a `timezone` field with no description, WooCommerce's is the WordPress site setting `timezone`, and BigCommerce's stub page names the time zone among the store's global settings without describing it.
- **DRT-CFG-2** `declared meaning: shopify; role: salla, woocommerce, bigcommerce`, `same`: BigCommerce's description ("Identifies and updates units of measurement settings.") only repeats the resource's name; Salla's is the unit of its default product weight setting, seen in an instance.
- **DRT-CFG-3** `declared meaning: shopify; role: salla, woocommerce`, `same` (WooCommerce's option seen in the test store's options table; Salla's setting `products.product_price_included_tax` in the settings answer, with no description). DRT-MKS-6 holds the market-level price inclusion; this row is the store-level one.
- **DRT-CFG-4** `declared meaning: shopify, woocommerce; role: bigcommerce`, `same`: Shopify's private mode and WooCommerce's coming-soon mode state that the storefront is hidden before launch; BigCommerce holds a pre-launch password and message on the storefront status. Salla's cell is `not held`: its onboarding has a step named launch (تدشين المتجر, pending in the store seen), but nothing held states that the storefront is hidden until it is done. Kept apart from maintenance mode, which DR-STO-2 holds as a state (DRS-STO-8).
- **DRR-CFG-1** `declared meaning: shopify, woocommerce`, `differ`: Shopify restricts a new store to private mode by default, in which all its online store's pages are hidden (DRT-CFG-4's Shopify cell); WooCommerce's install routine adds both `woocommerce_coming_soon` and `woocommerce_store_pages_only` as `yes`, so a new shop hides its store pages only.
- **DRR-CFG-2** (BigCommerce; Shopify since step 6, for its markets): the store's settings are the global defaults a channel may override. A channel is a scope the closed list of `setting_scope` does not name; it is written in the rule's text.
- **DRE-CFG-1** (BigCommerce only): `store/information/updated`. Shopify's `shop/update` is the same place in the flow, but DR-STO-2 already writes it (DRE-STO-1); since the whole review each row names the other in its text, and a join of the two is the coordinator's.

## Question 1: what settings a store holds, at which scope, and who may change them

- **What the records hold.** Each platform keeps the store's settings in its own shape (DR-CFG-1): Shopify as fields of one store object, grouped in the admin into sections (General, Plan, Billing, Users, Payments, Checkout and others); Salla as keyed settings (`orders.receive_orders` and others), each with a type and a value, and in a settings center of sections; Zid as setting records under a namespace (DRF-CFG-1); WooCommerce as settings inside setting groups (DRF-CFG-1); BigCommerce as resources per area (store profile, locale, units of measurement, SEO, storefront status and others). The general settings written here: the time zone (DRT-CFG-1: Shopify, Zid, WooCommerce, BigCommerce), units of weight and measure (DRT-CFG-2: Shopify, Salla, WooCommerce, BigCommerce; Salla's is the unit of its default product weight), whether prices include tax (DRT-CFG-3: Shopify, Salla, WooCommerce), and the storefront hidden before launch (DRT-CFG-4: Shopify, WooCommerce, BigCommerce). Earlier runs hold the store-wide settings of their own records (currencies DRT-PAY-8 to DRT-PAY-13, orders DRT-ORD-1 to DRT-ORD-23, markets DRT-MKS-*), and they are not repeated here.
- **Scope.** Every setting written here is `store`. The records state two other scopes: a market (DRT-MKS-8, Salla, an earlier run's row) and a channel, whose own settings override the store's global defaults (DRR-CFG-2: BigCommerce; Shopify's market customizations override the store's default settings, since step 6). BigCommerce reports a channel's settings changes per channel (DRE-CFG-2), and its profile event fires for changes to the global defaults a channel inherits as well as for the channel's own (DRE-CFG-3). Zid's namespace scopes which settings an operation may read: its OneSignal operation states it is "hard-scoped" to the `one_signal` namespace (DRF-CFG-1's source).
- **Who may change them** (permission rows are DR-STO-4's, app scopes DR-EXT-5's; named here by their keys from the statements read):
  - Shopify: the General settings section is gated by the staff permission `PREFERENCES` (SH-S-5131).
  - Salla: the staff permissions `store_setting_browse`, `store_setting_edit_basic_info` and `store_setting_edit_setting` (SA-S-2384 and its neighbours), and `account_setting_management` for deleting the store from the General section; an app reads and changes settings through `GET /settings` and `PUT /settings/fields/{slug}`, whose operations name the scope `offline_access`.
  - Zid: the staff permissions `manage.store.settings` and `store.info.manage` (ZD-I-0519, ZD-E-13554d3b); the app scopes `third_store_details_read` and `third_store_details_write` (ZD-S-0087, ZD-I-0091). The store settings `POST` was refused on the demo store ("This action is not allowed on demo store").
  - BigCommerce: the app scope `store_v2_information` with modify (BC-S-0268); the control panel configuration shows a staff permission `Manage_Settings`.
  - WooCommerce: the capability `manage_woocommerce` (DRA-STO-79, STO's row); the release checks it for every setting's edit through the REST API (`wc_rest_check_manager_permissions` maps `settings` to it, includes/wc-rest-functions.php L341-L352, and the setting options controller checks it before an edit, class-wc-rest-setting-options-v2-controller.php L429-L431, both at woocommerce-11.2.1).
- Rules on settings: a new store starts hidden (DRR-CFG-1, varies: Shopify's whole online store in private mode, WooCommerce's store pages only); changing the store's country requires a zero wallet balance first (DRR-CFG-3: Zid; Shopify requires the store's financial services deactivated first, a different condition). Extension: a plugin or application syncs or exempts requests from the coming-soon mode (DRX-CFG-1, WooCommerce only).
- Open rows: DRF-CFG-1, DRF-CFG-2, DRT-CFG-1, DRT-CFG-2, DRT-CFG-3, DRT-CFG-4, DRE-CFG-1, DRE-CFG-3, DRX-CFG-1.

## Where "not stated" is written

- `not held` cells, after searching this part's extract and each platform's skeleton under other names (timezone, time_zone, weight, unit, tax included, coming soon, launch, maintenance): Salla's time zone; Zid's units, price inclusion and pre-launch visibility; Salla's pre-launch visibility (after review: a setup step named launch is held, no hiding is stated); Shopify's setting group field (its admin sections are a navigation list, no field on a setting).

## Read and left

- Salla's store-country statement (SA-S-0141, the country decides the government documents asked for) is already cited by DRF-STO-2 and DRR-STO-2.
- ShopPolicy and its types (refund, shipping, privacy, terms of service and others) were read and not written: the store's published policies would be a setting of their own; DRT-ORD-511 holds Zid's refund and exchange policy.
- Shopify's order number prefix and suffix are an order's settings (DR-ORD-1's), not written here; `Shop.customerAccounts` is the customer hub's (sign-in settings, by the run sheet); the currency fields are DR-PAY-5's.
- Zid's `account/settings` (two-factor sign-in, OTP delivery, trusted devices) are the manager account's sign-in settings, left to the customer hub's sign-in record (the run sheet) or to DR-STO-3.
- Salla's `settings/basic` holds the store's identity, contacts, social accounts and default location: DR-STO-2's identity, not written here.
- The statements selected by identifier for CM-STF-005, CM-SHP-015, CM-MKT-015, CM-SFR-*, CM-PTN-*, CM-APP-*, CM-DVT-* and CM-API-008 are route patterns of Salla's partners portal and dashboard naming `/settings`; they state no setting.

## Records proposed

None.

## Corrections after review

From [`review/mks-cfg.tsv`](../../review/mks-cfg.tsv); each is listed in [`review/mks-cfg-corrections.tsv`](../../review/mks-cfg-corrections.tsv).

- **DRT-CFG-1:** BigCommerce moved to `role`. Its phrase ("including status, domain, and timezone", 043-docs.bigcommerce.com L9, a 344-byte stub page) names the time zone and describes nothing of it.
- **DRT-CFG-2:** BigCommerce moved to `role`, since its description only repeats the resource's name. Salla's cell is filled: `products.default_weight`, value `{"unit": "kg", "weight": 0.1}`, 0316.json /data/12, cited at its unit. The earlier note that Salla's units are not held is withdrawn. DRT-CFG-2 is open now, no longer established.
- **DRT-CFG-3:** Salla's cell is filled from the same answer (`products.product_price_included_tax`, /data/11, its feature `product-price-tax-included`). The earlier note that Salla's price inclusion is not held is withdrawn. DRT-CFG-3 stays open.
- **DRT-CFG-4:** Salla's cell dropped to `not held`. The join rested on the word launch. The step list also holds اغلاق and تصميم المتجر, and its launch step has an empty description. DRT-CFG-4 stays open.
- **DRR-CFG-1:** `meanings` is `differ`, and the row is varies. WooCommerce's cell now quotes both options its install routine adds (class-wc-install.php L1318-L1319) and the helper that reads them (ComingSoonHelper.php L28-L30: with both `yes`, only the store pages are coming soon).
- **DRF-CFG-2:** the shape no longer says "null in every setting seen". It names the nine products settings that name their feature in 0316.json, each cited at its `feature`, and the first feature's entry in the features map, with its plans. A reading: the setting's `feature` is the same key as the feature map's member name (`product-show-sku` in both). No source describes the member.
- **DR-CFG-1 (missed): BigCommerce's channel settings events.** The channel webhook page the rows already cite (087-docs.bigcommerce.com) lists settings events per channel at L485-L504. Two rows are added: DRE-CFG-2 (`store/channel/{channel_id}/settings/*`, L485) and DRE-CFG-3 (`.../settings/profile/updated`, L487). L487 also gives DRR-CFG-2 a second BigCommerce source, the global defaults a channel inherits. The locale events (L488-L490) are DR-MKS-3's (DRE-MKS-11 to DRE-MKS-13). The other per-area events (currency, logo, logo and favicon images, checkout, SEO, search, inventory, robots, category, product, catalog, security, search context filters, customer: L486 and L491-L504) stay at their lines, named in DRE-CFG-2's delivery terms. The review gave these lines as L481-L500; at the cited commit they are L485-L504.
- **Question 1, WooCommerce:** who may change a setting is answered from DRA-STO-79 and the release, as above.

## Sweep, 14 December

A sweep for three kinds of gap (absences a complete list shows, statements newly cited, the corrections' leftovers); each input and its outcome is a row of [`review/sweep-b.tsv`](../../review/sweep-b.tsv).

- **Regrouped by the check's new rule:** DRR-CFG-1, WooCommerce to `role` (its items are option names only).
- Statements left as they were: Storefront Status (040 L32) is DRT-CFG-4's already. Store Profile (040 L25) is the store's identity, DR-STO-2's.

## Corrections after review: statements passed on (custom data, discounts and the sales channel)

Two statements were passed to this record; each outcome is a row of [`review/cnt-mkt-chn-corrections.tsv`](../../review/cnt-mkt-chn-corrections.tsv).

- **BC-S-0099** (`BC-C-016/boundary/BC-S-0099`, 087 L494), the checkout area's topic, `store/channel/{channel_id}/settings/checkout/updated`: "Fires when checkout settings that affect a specified channel are updated. The corresponding endpoint is Update channel cart settings." No row held it; DRE-CFG-2's delivery terms named its area only. It is now cited in DRE-CFG-2's BigCommerce cell (the topic, its description and its endpoint's name), and the delivery terms say so.
- **BC-S-0407** (`BC-C-074/boundary/BC-S-0407`, 087 L486), the currency area's topic: DRE-MKS-14 (DR-MKS-1) already holds it whole, the topic and its description, at the same key. Citing it in DRE-CFG-2 would write one platform item in two parts, which the merge refuses. DRE-CFG-2's delivery terms point to DRE-MKS-14.

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **DRE-CFG-1 and DRE-STO-1** each name the other in their text. BigCommerce's `store/information/updated` is described as firing "when changes are made to store settings"; Shopify's `shop/update` is seen in a delivery and named in the CLI's topic list, with no description, on the `Shop` record (DR-STO-2's). They are not joined: a join would be by role only, across two records, and whether to hold them as one row is the coordinator's ruling.
- **DRT-CFG-6, the store's languages** (added, for CM-MKS-008): Shopify `ShopLocale` ("A locale that's been enabled on a shop.") and `ShopLocale.primary` ("Whether the locale is the default locale for the shop."); Zid `GET /v1/managers/account/store/localization` `StoreLocalizationPresenter.languages` ("List of languages supported by the store.") and `.language` ("Current language configured for the store."); WooCommerce `WC_Email::setup_locale`, whose docblock states "Set the locale to the store locale for customer emails to make sure emails are in the store language." (the statement S02-WC-423 cites the docblock's line, L427; the row cites the function's line, L429, where the check resolves the item). `declared meaning: shopify, zid; role: woocommerce`, `same` (a reading: Shopify and Zid each describe the languages a store offers and its default or current one; WooCommerce holds one store locale, so it joins by role). Salla: `not held` as a store setting; its `supported_languages` is held on the market's scope (DRT-MKS-22), and Salla's extract was searched for languages beyond the scopes and the products' translations. BigCommerce: `not held`; its locales are per channel (DRT-MKS-22, DRE-MKS-11 to DRE-MKS-13). Zid's operation description, "Retrieves the store's supported languages and currencies", is DRT-PAY-8's cell; this row cites the operation's response fields instead, at their own keys.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-TAX-001`: held by DRT-CFG-3 (Q3 rows TAX-01).
- `CM-NTF-001`: held by DRT-CFG-6 (Q3 rows NTF-02).
