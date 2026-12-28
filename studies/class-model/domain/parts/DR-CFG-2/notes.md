# DR-CFG-2, the plan and its limits (part CFG, run sheet [`DR-run-cfg.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cfg.md))

## Identifiers used

From [`select/cfg.tsv`](../../select/cfg.tsv), part CFG, the rows whose `named_in` begins with DR-CFG-2:
- Shopify `admin-graphql-schema/2026-10:ShopPlan` and `:ShopResourceLimits` (with `Shop.plan`, `Shop.resourceLimits`, `Shop.entitlements`); the lists [`plan-feature-set/admin.shopify.com@2026-09-21_2026-10-27`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/plan-feature-set/admin.shopify.com@2026-09-21_2026-10-27), [`billing-plans/2jiwxs-gr`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/billing-plans/2jiwxs-gr), [`dev-store-plans/org-239421532@store-create`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/dev-store-plans/org-239421532@store-create), [`shop-request-details/capture-grow`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/shop-request-details/capture-grow) and `capture-advanced`.
- Salla the answers `GET api.salla.dev/admin/v2/settings-center/settings/plan` and `.../marketplace/plans`; the list `com-plans-comparison`.
- Zid the answers `GET hermod.zid.sa/v1/managers/purchasables/core-packages/packages`, `.../store/license` (an empty payload in the store seen), the profile answer within `user.store.subscription` (its policies_v2 left out by the selection); the list `zid/store-plan-policies`.
- BigCommerce the list `plan-comparison`; the page `rest/admin/management/store-information/v2.md` (its extract holds only its heading); from `controlpanel/config` (selected for DR-CFG-1), its `plan_level`, `is_trial` and `trial_days_remaining`.
- WooCommerce: none selected for this record.
- Statements of [`select/cfg-CFG-statements.tsv`](../../select/cfg-CFG-statements.tsv) on CM-PLN-001, CM-PLN-002 and CM-API-005.

## cap_ids (a reading)

CM-PLN-001 (the plans: DR-CFG-2, DRF-CFG-3, DRF-CFG-4, DRF-CFG-7, DRS-CFG-1, DRS-CFG-2, DRR-CFG-10), CM-PLN-002 (term and renewal: DRF-CFG-5, DRF-CFG-6, DRS-CFG-3, DRS-CFG-4, DRR-CFG-4, DRR-CFG-5, DRR-CFG-8, DRR-CFG-9), CM-API-005 (rate limits by plan: DRR-CFG-6, DRR-CFG-7, DRQ-CFG-1 to DRQ-CFG-9), CM-ACC-010 (WooCommerce's connection to the company's account, read under DR-CFG-3: DRR-CFG-12).

## Counts

- Rows: 1 record, 5 fields, 4 states, 7 rules, 9 qualities.
- Class items Shopify alone holds: 0 (three qualities are Shopify's: DRQ-CFG-1 to DRQ-CFG-3).
- Extract rows of this record's identifiers (by the source each comes from, a reading): about 2,568, of which 33 are cited; about 2,535 stay at their keys. Most are Zid's plan policies (633) and its subscription's policy map, Shopify's plan comparison (355) and the two `shop-request-details` answers (372, entitlements and features as answered per plan), and Salla's plans answer and comparison.

## Readings, for the review

- **Root types:** Shopify `ShopPlan` ("The shop's billing plan and subscription details"); Salla the plans answer's `current_plan`; Zid the profile's `user.store.subscription`; BigCommerce the control panel's `plan_level`. `declared meaning: shopify; role: salla, zid, bigcommerce`, `same`. WooCommerce: no plan of its own is held; the WordPress.com site's plans are Jetpack's (DRF-CFG-9).
- **DRF-CFG-3** `declared meaning: shopify; role: salla, zid, bigcommerce`, `same`: each names the store's current plan (Salla `basic`, Zid `new_professional`, BigCommerce `Trial Plan Store` in the stores seen).
- **DRF-CFG-4** `role` for all four holders, meanings `same`. Shopify's price for the Basic plan paid monthly follows the store the admin answers for. The admin's comparison answers $27 in the 33 runs from 29 September to 7 October 2026, and $39 for the store signed up as located in the US (run 20261027T175456Z-journey-signup-located-us). The public pricing page gives $39. All three are cited. The admin's comparison is answered per store and country (its list's bound), so these are one item answered for different stores, not a self-contradiction. A reading: the difference follows the store's location. No description of a price field is held on any platform, so the holders are joined by role.
- **DRF-CFG-5** (`role: salla, zid, shopify`, `same`) and **DRF-CFG-6** (`role: salla, zid, shopify`, `differ`; Shopify added in step 6, from its plan checkout's texts) (instance values only; Salla's renewal date shows only when the plan is not basic, as its settings center states).
- **DRF-CFG-7** `declared meaning: shopify; role: salla, zid`, `differ`: Shopify's limits are numbers and its entitlements mostly booleans; Salla's is a count of features per plan; Zid's a map of plan policies, each a boolean.
- **DRS-CFG-1** `declared meaning: shopify, salla; role: zid, bigcommerce`, `same`: Shopify states a store started on a free trial, Salla "Salla Plus free for 14 days" and a feature flag `plan-free-trial` (neither on nor released in that store, SA-S-3452); Zid and BigCommerce hold `is_trial` booleans (BigCommerce's store seen was on a 15-day trial).
- **DRS-CFG-2** `declared meaning: salla; role: shopify`, `same`: Salla shows a previous plan `paused` and states that an annual subscription can be frozen for up to 30 days. Shopify's only item is Paused, a plan name in `ShopPlan.publicDisplayName`'s list of plan names, which describes nothing of a paused subscription: a reading by role.
- **DRS-CFG-3** and **DRS-CFG-4** (Zid; Shopify since step 6, its frozen store and its trial expiry): `is_suspended` and `is_expired` on the subscription; the answer lists `is_expired` among its deprecated keys. They are the subscription's, not the store's suspension (DRS-STO-6).
- **DRR-CFG-4** `declared meaning: salla; role: zid`, `same`: Salla states the store's balance renews its plan automatically; Zid holds a recurring-payment policy and an auto-purchase flag (off in the store seen).
- **DRR-CFG-5** `declared meaning: shopify, salla, bigcommerce; role: zid`, `same`. Shopify's cell quotes the public page's prices for the Basic plan, $39 a month paid monthly and $29 a month paid yearly. Zid's cell holds the terms only (`duration_code`), with no price.
- **DRR-CFG-6** `declared meaning: shopify, salla, bigcommerce`, `same`: each states that the rate limit varies by the store's plan.
- **DRR-CFG-7** `declared meaning: shopify, bigcommerce`, `differ`: Shopify gives each app its own bucket; BigCommerce's apps share the store's quota.
- **DRR-CFG-10** `declared meaning: shopify; role: zid, bigcommerce`, `same`: Shopify "Maximum number of locations allowed."; Zid's policy `inventory_locations.active_locations` carries a limit of 6, in a store on the Professional package (the policy's `available_in` names Elite, which no source describes); BigCommerce's plan comparison gives up to 4, 5, 8 and 50 inventory locations by plan (items.jsonl /16, read against the table's HTML). The plan comparison's descriptions are held as JSON, which the check does not read as a description, so BigCommerce is joined by role.
- **Not paired by name:** an app's charges to the store are DR-PAY-4's (DRF-PAY-43 and its neighbours); this record holds only the store's own plan with the platform. Additional staff accounts by plan are DRR-STO-18's; selling through several markets by plan is DRT-MKS-14's.

## Question 2: what a plan limits or gates, and how the records express a limit

- **What a plan limits or gates.** The store's API rate limit (DRR-CFG-6: Shopify, Salla, BigCommerce; the numbers are DRQ-CFG-1 to DRQ-CFG-8); the number of inventory locations (DRR-CFG-10: Shopify, Zid, BigCommerce); the features available on the plan (DRF-CFG-9, DR-CFG-3's); BigCommerce also bounds a plan's yearly online sales and upgrades the store when they pass it (DRR-CFG-8, BigCommerce only). Earlier rows hold staff accounts (DRR-STO-18), markets (DRT-MKS-14), payment providers and webhooks by plan (DRT-EXT-1, DRT-EXT-5).
- **How a limit is expressed.** As a number (Shopify's resource limits, such as locations and variants per product; Zid's policy `config.limit`; Salla's feature `limit` and its plans' feature counts; BigCommerce's numbers per plan in its comparison), as a switch (Shopify's entitlements, Zid's plan policies, Salla's feature `enabled`), and as a list of features per plan (Shopify's, Salla's and BigCommerce's plan comparisons). DRF-CFG-7 holds the containers.
- **The plan's price and term.** A price per plan and billing term (DRF-CFG-4, inferred: Shopify's admin answers per store); a plan paid monthly or for a longer term at a lower price a month (DRR-CFG-5: Shopify, Salla and BigCommerce; Zid holds the terms only; Shopify also a 3-year term for Plus); renewal date and automatic renewal (DRF-CFG-5, DRF-CFG-6, DRR-CFG-4: Salla, Zid; Shopify DRF-CFG-5 and DRF-CFG-6 since step 6); cancellation only where the full price is refunded, the refund going to the store's balance (DRR-CFG-9: Salla; Shopify states its plans are generally non-refundable, since step 6).
- **The subscription's states.** On a free trial (DRS-CFG-1: Shopify, Salla, Zid, BigCommerce), paused (DRS-CFG-2: Shopify, Salla), suspended and expired (DRS-CFG-3, DRS-CFG-4: Zid; Shopify's store frozen for an unpaid bill and its trial expiry, since step 6). What moves a subscription into or out of them: not stated, beyond Salla's freezing of an annual subscription for up to 30 days and Shopify's free trial at opening (S02-SH-775: the trial begins at the store's opening; a reading: it states the store's opening, not an actor who moves the state).
- **Who may change the plan** (permission rows are DR-STO-4's): Shopify `BILLING_SUBSCRIPTIONS` (SH-S-5071, SH-S-5084, with an organization flag for the 3-year term); Salla `store_setting_purchase_from_salla_store` (the settings center's plan section); Zid `subscription.manage` and `manage.store.subscription` (ZD-E-ef9ba939, ZD-E-ae486551). BigCommerce: an app may read or cancel the account's subscriptions (`account_subscriptions_read`, `account_subscriptions_cancel`: DRA-EXT-64, EXT-B's row); who may change the plan is not stated (a reading: cancelling the account's subscriptions is not changing its plan). WooCommerce: not held.
- Open rows: DR-CFG-2, DRF-CFG-3, DRS-CFG-2, DRR-CFG-4, DRR-CFG-8, DRR-CFG-10.

## Where "not stated" is written

- `fired_by` of DRS-CFG-1 to DRS-CFG-4: empty, not stated on any platform. Shopify states the trial begins when the merchant opens the store (S02-SH-775); a reading, not an actor written in `fired_by`. Checked after review: the cfg statements on pause, freeze, suspension, expiry, trial, cancellation and upgrade state no other actor.
- Who may change the plan on BigCommerce: not stated; an app's scopes to read or cancel the account's subscriptions are DRA-EXT-64.
- `not held` cells, after searching this part's extract and each skeleton (plan, subscription, package, trial, renew, limit): WooCommerce throughout (no plan of its own); BigCommerce's renewal fields; Zid's rate-limit statement (none selected or held). WooCommerce's Store API rate limit is DRR-CFG-13 since the whole review.

## Records proposed

- **The store's subscription to a plan**, apart from the plan offered. Salla's `current_plan` (with `subscription_id`, `expire_date`, `renewal_method`) and Zid's `user.store.subscription` (with its own `id`, `cycle_id`, `expired_at`) carry identities of their own, distinct from the plans or packages they point to (Salla's `plans[]`, Zid's `core-packages`). This record holds both; a reviewer may split them.

## Corrections after review

From [`review/mks-cfg.tsv`](../../review/mks-cfg.tsv); each is listed in [`review/mks-cfg-corrections.tsv`](../../review/mks-cfg-corrections.tsv).

- **DRF-CFG-4:** the located-us answer of the admin's comparison is now cited beside the $27 one (features.jsonl, at `raw/runs/20261027T175456Z-journey-signup-located-us/.../7bd0c74d….json#/data/planFeatureSet/0/features/0`: Basic "$39 USD/mo"). The run's 33 captures from 29 September to 7 October 2026 answer $27 and the one located-us capture answers $39. Shopify's cell and the shape say that the admin's price is answered per store. `meanings` is `same`, and the row is inferred, not disputed. The earlier sentence "both are cited" was wrong: the located-us answer had not been cited.
- **DRS-CFG-2:** Shopify moved to `role`, and its cell says Paused is a plan name in a list of plan names. With one declared holder, DRS-CFG-2 is open, no longer established.
- **DRR-CFG-5:** Shopify's cell quotes the public page's cells ("Pay monthly" $39 USD/mo, "Pay yearly" $29 USD/mo, items.jsonl /4 and /5). The rule's text and Zid's cell say that Zid shows the terms, not a lower price. The status stays established, on Salla's and BigCommerce's items with Shopify's.
- **DRQ-CFG-9:** "the site's operator turns it on" is cut. The statement names no one who turns the limiting on.
- **DRS-CFG-1:** Salla's cell adds its `plan-free-trial` feature flag (SA-S-3452: neither on nor released in that store). Shopify's plan names "Trial" and "Plus Trial" are not added. `ShopPlan.publicDisplayName`'s key is DRS-CFG-2's, and the merge takes a state's key once. The trial's start (S02-SH-775) is in the notes, with `fired_by` left empty.
- **DRR-CFG-10 (notes):** BigCommerce's numbers corrected to 4, 5, 8 and 50 (items.jsonl /16). The 4, 5, 8 and 15 are the storefronts row (/1). Zid's limit of 6 is no longer called Elite's: the store is on the Professional package, and nothing held describes `available_in`.
- **Question 2:** BigCommerce's who-may answer names DRA-EXT-64. DRR-CFG-5's answer names Zid as holding the terms only.

## Sweep, 14 December

A sweep for three kinds of gap (absences a complete list shows, statements newly cited, the corrections' leftovers); each input and its outcome is a row of [`review/sweep-b.tsv`](../../review/sweep-b.tsv).

- **New row:** DRS-CFG-6, a change of the store's plan, from BigCommerce's Powered By (beta) operation "Create Store Plan Change" (096 L1013); who changes it is not stated.

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **DRR-CFG-13** (added, for CM-API-005): WooCommerce's Store API rate limiting "is available for Store API endpoints. This is optional and disabled by default." (`WC-C-031/where/WC-S-5358`). It is not set by a plan, so WooCommerce stays `not held` in DRR-CFG-6 and DRR-CFG-7. WooCommerce alone; the page's default numbers (25 requests in 10 seconds, L22) were not selected as statements and are left at their key.
