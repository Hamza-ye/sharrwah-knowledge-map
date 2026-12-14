# DR-CFG-2, the plan and its limits (part CFG, run sheet `DR-run-cfg.md`)

## Identifiers used

From `select/cfg.tsv`, part CFG, the rows whose `named_in` begins with DR-CFG-2:
- Shopify `admin-graphql-schema/2026-10:ShopPlan` and `:ShopResourceLimits` (with `Shop.plan`, `Shop.resourceLimits`, `Shop.entitlements`); the lists `plan-feature-set/admin.shopify.com@2026-09-21_2026-10-27`, `billing-plans/2jiwxs-gr`, `dev-store-plans/org-239421532@store-create`, `shop-request-details/capture-grow` and `capture-advanced`.
- Salla the answers `GET api.salla.dev/admin/v2/settings-center/settings/plan` and `.../marketplace/plans`; the list `com-plans-comparison`.
- Zid the answers `GET hermod.zid.sa/v1/managers/purchasables/core-packages/packages`, `.../store/license` (an empty payload in the store seen), the profile answer within `user.store.subscription` (its policies_v2 left out by the selection); the list `zid/store-plan-policies`.
- BigCommerce the list `plan-comparison`; the page `rest/admin/management/store-information/v2.md` (its extract holds only its heading); from `controlpanel/config` (selected for DR-CFG-1), its `plan_level`, `is_trial` and `trial_days_remaining`.
- WooCommerce: none selected for this record.
- Statements of `select/cfg-CFG-statements.tsv` on CM-PLN-001, CM-PLN-002 and CM-API-005.

## cap_ids (a reading)

CM-PLN-001 (the plans: DR-CFG-2, DRF-CFG-3, DRF-CFG-4, DRF-CFG-7, DRS-CFG-1, DRS-CFG-2, DRR-CFG-10), CM-PLN-002 (term and renewal: DRF-CFG-5, DRF-CFG-6, DRS-CFG-3, DRS-CFG-4, DRR-CFG-4, DRR-CFG-5, DRR-CFG-8, DRR-CFG-9), CM-API-005 (rate limits by plan: DRR-CFG-6, DRR-CFG-7, DRQ-CFG-1 to DRQ-CFG-9), CM-ACC-010 (WooCommerce's connection to the company's account, read under DR-CFG-3: DRR-CFG-12).

## Counts

- Rows: 1 record, 5 fields, 4 states, 7 rules, 9 qualities.
- Class items Shopify alone holds: 0 (three qualities are Shopify's: DRQ-CFG-1 to DRQ-CFG-3).
- Extract rows of this record's identifiers (by the source each comes from, a reading): about 2,568, of which 33 are cited; about 2,535 stay at their keys. Most are Zid's plan policies (633) and its subscription's policy map, Shopify's plan comparison (355) and the two `shop-request-details` answers (372, entitlements and features as answered per plan), and Salla's plans answer and comparison.

## Readings, for the review

- **Root types:** Shopify `ShopPlan` ("The shop's billing plan and subscription details"); Salla the plans answer's `current_plan`; Zid the profile's `user.store.subscription`; BigCommerce the control panel's `plan_level`. `declared meaning: shopify; role: salla, zid, bigcommerce`, `same`. WooCommerce: no plan of its own is held; the WordPress.com site's plans are Jetpack's (DRF-CFG-9).
- **DRF-CFG-3** `declared meaning: shopify; role: salla, zid, bigcommerce`, `same`: each names the store's current plan (Salla `basic`, Zid `new_professional`, BigCommerce `Trial Plan Store` in the stores seen).
- **DRF-CFG-4** `role` for all four holders, meanings `conflict`: Shopify's own sources state two prices for the Basic plan paid monthly, $27 in one capture of the admin's plan comparison and $39 on the public pricing page. The admin's comparison is answered per store and country (its list's bound), and another capture of the same comparison also shows $39; both are cited. No description of a price field is held on any platform, so the holders are joined by role.
- **DRF-CFG-5** and **DRF-CFG-6** `role: salla, zid`, `same` (instance values only; Salla's renewal date shows only when the plan is not basic, as its settings center states).
- **DRF-CFG-7** `declared meaning: shopify; role: salla, zid`, `differ`: Shopify's limits are numbers and its entitlements mostly booleans; Salla's is a count of features per plan; Zid's a map of plan policies, each a boolean.
- **DRS-CFG-1** `declared meaning: shopify, salla; role: zid, bigcommerce`, `same`: Shopify states a store started on a free trial, Salla "Salla Plus free for 14 days"; Zid and BigCommerce hold `is_trial` booleans (BigCommerce's store seen was on a 15-day trial).
- **DRS-CFG-2** `declared meaning: shopify, salla`, `same`: Shopify lists Paused among its plan names; Salla shows a previous plan `paused` and states that an annual subscription can be frozen for up to 30 days.
- **DRS-CFG-3** and **DRS-CFG-4** (Zid only): `is_suspended` and `is_expired` on the subscription; the answer lists `is_expired` among its deprecated keys. They are the subscription's, not the store's suspension (DRS-STO-6).
- **DRR-CFG-4** `declared meaning: salla; role: zid`, `same`: Salla states the store's balance renews its plan automatically; Zid holds a recurring-payment policy and an auto-purchase flag (off in the store seen).
- **DRR-CFG-5** `declared meaning: shopify, salla, bigcommerce; role: zid`, `same`.
- **DRR-CFG-6** `declared meaning: shopify, salla, bigcommerce`, `same`: each states that the rate limit varies by the store's plan.
- **DRR-CFG-7** `declared meaning: shopify, bigcommerce`, `differ`: Shopify gives each app its own bucket; BigCommerce's apps share the store's quota.
- **DRR-CFG-10** `declared meaning: shopify; role: zid, bigcommerce`, `same`: Shopify "Maximum number of locations allowed."; Zid's policy `inventory_locations.active_locations` carries a limit of 6 (Elite); BigCommerce's plan comparison gives up to 4 to 15 by plan. The plan comparison's descriptions are held as JSON, which the check does not read as a description, so BigCommerce is joined by role.
- **Not paired by name:** an app's charges to the store are DR-PAY-4's (DRF-PAY-43 and its neighbours); this record holds only the store's own plan with the platform. Additional staff accounts by plan are DRR-STO-18's; selling through several markets by plan is DRT-MKS-14's.

## Question 2: what a plan limits or gates, and how the records express a limit

- **What a plan limits or gates.** The store's API rate limit (DRR-CFG-6: Shopify, Salla, BigCommerce; the numbers are DRQ-CFG-1 to DRQ-CFG-8); the number of inventory locations (DRR-CFG-10: Shopify, Zid, BigCommerce); the features available on the plan (DRF-CFG-9, DR-CFG-3's); BigCommerce also bounds a plan's yearly online sales and upgrades the store when they pass it (DRR-CFG-8, BigCommerce only). Earlier rows hold staff accounts (DRR-STO-18), markets (DRT-MKS-14), payment providers and webhooks by plan (DRT-EXT-1, DRT-EXT-5).
- **How a limit is expressed.** As a number (Shopify's resource limits, such as locations and variants per product; Zid's policy `config.limit`; Salla's feature `limit` and its plans' feature counts; BigCommerce's numbers per plan in its comparison), as a switch (Shopify's entitlements, Zid's plan policies, Salla's feature `enabled`), and as a list of features per plan (Shopify's, Salla's and BigCommerce's plan comparisons). DRF-CFG-7 holds the containers.
- **The plan's price and term.** A price per plan and billing term (DRF-CFG-4, disputed: Shopify's two sources differ); a plan paid monthly or for a longer term at a lower price a month (DRR-CFG-5: Shopify, Salla, Zid, BigCommerce; Shopify also a 3-year term for Plus); renewal date and automatic renewal (DRF-CFG-5, DRF-CFG-6, DRR-CFG-4: Salla, Zid); cancellation only where the full price is refunded, the refund going to the store's balance (DRR-CFG-9, Salla only).
- **The subscription's states.** On a free trial (DRS-CFG-1: Shopify, Salla, Zid, BigCommerce), paused (DRS-CFG-2: Shopify, Salla), suspended and expired (DRS-CFG-3, DRS-CFG-4: Zid only). What moves a subscription into or out of them: not stated, beyond Salla's freezing of an annual subscription for up to 30 days and Shopify's free trial at opening.
- **Who may change the plan** (permission rows are DR-STO-4's): Shopify `BILLING_SUBSCRIPTIONS` (SH-S-5071, SH-S-5084, with an organization flag for the 3-year term); Salla `store_setting_purchase_from_salla_store` (the settings center's plan section); Zid `subscription.manage` and `manage.store.subscription` (ZD-E-ef9ba939, ZD-E-ae486551). BigCommerce: not stated. WooCommerce: not held.
- Open rows: DR-CFG-2, DRF-CFG-3, DRS-CFG-3, DRS-CFG-4, DRR-CFG-4, DRR-CFG-8, DRR-CFG-9, DRR-CFG-10.

## Where "not stated" is written

- `fired_by` of DRS-CFG-1 to DRS-CFG-4: empty, not stated on any platform.
- Who may change the plan on BigCommerce: not stated.
- `not held` cells, after searching this part's extract and each skeleton (plan, subscription, package, trial, renew, limit): Shopify's term end date and automatic renewal; WooCommerce throughout (no plan of its own); BigCommerce's renewal fields; Zid's rate-limit statement (none selected or held).

## Records proposed

- **The store's subscription to a plan**, apart from the plan offered. Salla's `current_plan` (with `subscription_id`, `expire_date`, `renewal_method`) and Zid's `user.store.subscription` (with its own `id`, `cycle_id`, `expired_at`) carry identities of their own, distinct from the plans or packages they point to (Salla's `plans[]`, Zid's `core-packages`). This record holds both; a reviewer may split them.
