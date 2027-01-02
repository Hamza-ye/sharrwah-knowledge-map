# DR-CFG-3, the feature and its gate (part CFG, run sheet [`DR-run-cfg.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cfg.md))

## Identifiers used

From [`select/cfg.tsv`](../../select/cfg.tsv), part CFG, the rows whose `named_in` begins with DR-CFG-3:
- Shopify `admin-graphql-schema/2026-10:ShopFeatures` (with `Shop.features`).
- Salla the answer `GET api.salla.dev/admin/v2/user/features`.
- Zid the answer `GET hermod.zid.sa/v1/managers/store/feature-flags` (its flag `must_use_markets_pricing` is DR-MKS's: DRT-MKS-21).
- WooCommerce the answer `GET public-api.wordpress.com/rest/v1.1/sites/258291858/features` (the WordPress.com site's features).
- Also read for this record: BigCommerce's `controlpanel/config` experiments and its settings list's Early access section; WooCommerce's `woocommerce_feature_*_enabled` options; Zid's plan policies (`zid/store-plan-policies`, selected for DR-CFG-2).
- Statements of [`select/cfg-CFG-statements.tsv`](../../select/cfg-CFG-statements.tsv) on CM-EVO-001, CM-ACC-008 and CM-ACC-010.

## cap_ids (a reading)

CM-EVO-001 (features turned on or off: DR-CFG-3, DRF-CFG-8, DRF-CFG-9, DRF-CFG-11, DRS-CFG-5, DRT-CFG-5, DRX-CFG-2), CM-ACC-008 (the countries the platform serves: DRF-CFG-10, DRR-CFG-11), CM-ACC-010 (a service that needs the platform company's account: DRR-CFG-12).

## Counts

- Rows: 1 record, 4 fields, 1 state, 1 setting, 2 rules, 1 extension point.
- Class items Shopify alone holds: 0.
- Extract rows of this record's identifiers (by the source each comes from, a reading): about 906, of which 11 are cited; about 895 stay at their keys: Salla's 573 feature rows (each feature one row, its plans and countries in its value), Zid's 80 flags, the WordPress.com site's features, and ShopFeatures' members.

## Readings, for the review

- **Root types:** Shopify `ShopFeatures` ("Represents the feature set available to the shop"); Salla the features map of `user/features`; Zid the `feature_flags` map; WooCommerce the feature definitions of `FeaturesController::init_feature_definitions`; BigCommerce the `experiments` map of the control panel configuration. `declared meaning: shopify; role: salla, zid, woocommerce, bigcommerce`, `same`. Zid's plan policies are read as the plan's switches (DRF-CFG-7) and as a feature's plan (DRF-CFG-9), not as a second root here.
- **DRF-CFG-8** `declared meaning: shopify; role: salla, zid, woocommerce, bigcommerce`, `same`: each holds, per feature, whether it is on.
- **DRF-CFG-9** `role` for all five, `same`: Shopify's and BigCommerce's plan comparisons give each plan's value; Salla's features list the plan types; Zid's policies name the package they are available in; the WordPress.com site maps each feature to the Jetpack plans that hold it. The last is a reading: those plans are the WordPress.com service's, not WooCommerce's.
- **DRF-CFG-10** (Salla; Shopify since step 6, by a statement of its pricing page, with no list on each feature): a list of country codes on each feature (the KYC workflow's six Gulf countries; a shipping pricing system's Saudi Arabia and the UAE).
- **DRF-CFG-11** (Salla only): a feature of type `app` names its app.
- **DRS-CFG-5** `role: salla, woocommerce`, `differ`: Salla's `released` false marks a feature not released; WooCommerce's `is_experimental` shows a feature under the Experimental heading of its Features screen (FeaturesController.php L206-L208). They place a feature differently, and the row's label names both.
- **DRT-CFG-5** `declared meaning: salla, bigcommerce; role: shopify, woocommerce`, `differ`: Salla's settings list is for enabling, disabling, showing or hiding store features; BigCommerce's Early access is for trying beta and upcoming features; Shopify's plan comparison offers testing new features before launch on Plus only; WooCommerce adds a Features section to its settings.
- **DRR-CFG-11** `declared meaning: shopify, salla, zid; role: bigcommerce`, meanings `conflict`: Zid's own pages differ. One help page, last updated August 30, 2023 (175-help.zid.sa L74), states it serves merchants in Saudi Arabia and the Gulf only (L76). Another, last updated March 30, 2026 (080-help.zid.sa L74), states it expanded to Egypt (L78). Zid's site also lists other countries' sites: Egypt, UAE, Kuwait, Oman and Syria (ZD-S-0741, 201-zid.sa L137-L141, undated). All are cited, and the cell gives each page's date, so a reader sees which statement is later. Salla names the countries it serves (Saudi Arabia and the UAE). Shopify names unsupported regions whose businesses may not create an account. BigCommerce's terms have the merchant represent that it and its customers are not nationals or residents of the regions they name (BC-S-0437). A reading, joined by role: it is a representation in the terms, not a statement of where the platform serves.
- **DRR-CFG-12** (WooCommerce only): its services (shipping, tax, WooPayments) need a WordPress.com account, and WooPayments stops taking payments when disconnected.
- **DRX-CFG-2** (WooCommerce only): a plugin declares itself compatible or incompatible with a feature.

## Question 3: how the records tie a feature to a plan, a country or a flag, and the states they give a feature

- **To a plan:** Salla lists the plan types on each feature; Zid's policies name the package each is available in; Shopify and BigCommerce give each plan's value in their plan comparisons; the WordPress.com site maps features to Jetpack plans (DRF-CFG-9). Shopify's ShopFeatures and Zid's flags carry no plan of their own (DRF-CFG-8).
- **To a country:** only Salla's features carry countries (DRF-CFG-10; Shopify's pricing page states only that some features vary by country). At the platform's level, Shopify, Salla and Zid state the countries they serve or refuse (DRR-CFG-11, disputed for Zid). Markets gated by country are DR-MKS's (DRT-MKS-1, DRT-MKS-9).
- **To a flag:** each platform holds, per feature, whether it is on (DRF-CFG-8): a boolean on Shopify, Salla, Zid and BigCommerce, an option `yes` or `no` on WooCommerce. A Salla setting names the feature it depends on (DRF-CFG-2: `products.show_sku` → `product-show-sku`, `products.default_weight` → `product-default-weight` and seven other products settings; null on the orders settings), and that feature carries its plans (DRF-CFG-9); a Salla feature may belong to an app (DRF-CFG-11).
- **The states the records give a feature:** on or off (DRF-CFG-8); not released (Salla), experimental (WooCommerce) or in a feature preview (Shopify), which differ (DRS-CFG-5); on by default (WooCommerce's `enabled_by_default`, Salla's `defaultValue`, left at their keys); for Shopify, eligible or not, with a reason (`BundlesFeature.ineligibilityReason`, left at its key). Moves between them: not stated.
- **Who turns a feature on or off:** WooCommerce states admin users do (its FeaturesController's docblock, WC-S-5433, read and not cited because a class docblock has no function the check can read it in); BigCommerce's Early access and Salla's settings are the merchant's settings (DRT-CFG-5), without a stated permission. For the markets feature, Salla's dashboard tells the merchant "Contact your account manager to enable this feature." ([`structures/salla/dashboard-translations/en/settings.json`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-translations/en/settings.json) `/markets#feature.tooltip` at observed-sa [`b0bd0b16`](https://github.com/Hamza-ye/observed-sa/commit/b0bd0b16355f5a7de0358db4895f3e77c2e1fc96); a reading: the platform turns it on). Shopify: none of its 18 statements on CM-EVO-001 was selected ([`select/cfg-CFG-misses.tsv`](../../select/cfg-CFG-misses.tsv)), so its cells say what its extract rows hold, and none states who. Zid: not stated; no Zid statement on CM-EVO-001 is in the selection, and no Zid permission names a feature. On Shopify, testing new features before launch is a Plus feature (DRT-CFG-5's plan gate).
- Open rows: DR-CFG-3, DRF-CFG-8, DRF-CFG-11, DRR-CFG-12, DRX-CFG-2.

## Where "not stated" is written

- `fired_by` of DRS-CFG-5: empty, not stated.
- Who turns a feature on: Zid, not stated. Shopify: none of its statements on CM-EVO-001 was selected; nothing in its extract rows states it.
- `not held` cells, after searching this part's extract and each skeleton (feature, flag, experiment, beta, countries, available_in): Shopify's and Zid's released state; the countries of a feature on every platform but Salla.

## Read and left

- WooCommerce's statements on US sanctions (WC-S-0490, WC-S-0491, WC-S-0648, WC-S-0493, WC-S-0657, WC-S-0492, WC-S-0470) have no cite key; they bear on DRR-CFG-11 and are not cited, so WooCommerce's cell there is `not held`.
- BigCommerce's statement on sanctioned regions (BC-S-0437) was left by the run, as nearer DRR-STO-10. After review it is cited in DRR-CFG-11 by role, beside Shopify's refusal of unsupported regions, which is the same kind of statement.
- Zid's statement "Currently in Saudi Arabia and Kuwait" (ZD-S-0743) has no cite key: its quote is on no line of the page's captures. It stays named here, beside DRR-CFG-11.
- The individual features of WooCommerce's list (analytics, wishlists, back-in-stock notifications and others) stay at their keys; the order fulfilment and order withdrawal features are DRT-ORD-508 and DRT-ORD-512.

## Records proposed

None.

## Corrections after review

From [`review/mks-cfg.tsv`](../../review/mks-cfg.tsv); each is listed in [`review/mks-cfg-corrections.tsv`](../../review/mks-cfg-corrections.tsv).

- **DRS-CFG-5:** `meanings` is `differ`, and the row is varies, no longer inferred. The label "not yet released (experimental)" joined the two by name. It now reads "not released (Salla) or experimental (WooCommerce)".
- **DRR-CFG-11:** `conflict` is kept, since Zid's own pages disagree. Each page's date is added to Zid's cell. ZD-S-0741 (Zid's list of other countries' sites) is cited beside them. BigCommerce's BC-S-0437 is cited by role.
- **Question 3, to a flag:** corrected with DRF-CFG-2. A Salla setting names its feature on nine products settings, and the feature lists its plans.
- **Question 3, who turns a feature on:** Shopify's answer now says none of its statements on CM-EVO-001 was selected. Salla's markets tooltip is added. Zid's "not stated" holds.
