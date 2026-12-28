# DR-STO-5, the organization above the store (part STO, run sheet [`DR-run-sto.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-sto.md))

## Identifiers used

From [`select/sto.tsv`](../../select/sto.tsv), part STO, the rows whose `named_in` begins with DR-STO-5:
- Shopify the lists [`account-organization/accounts.shopify.com@security`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/account-organization/accounts.shopify.com@security) and [`admin-roles/org-239421532`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-roles/org-239421532) (an organization's roles).
- Salla the answer `settings-center/settings/stores` (the owner's other stores).
- BigCommerce the page `graphql/account/overview.md` (the account above the stores).
- Statements of [`select/sto-STO-statements.tsv`](../../select/sto-STO-statements.tsv) on CM-ACC-003, and SH-S-0249 (CM-ACC-004), S02-BC-346 (CM-STF-002).
- Zid and WooCommerce had no identifier for this record. [`sto-STO-misses.tsv`](../../select/sto-STO-misses.tsv) counts no Zid evidence row on CM-ACC-003 at all, so Zid's cell rests on nothing selected; WooCommerce's rests on its code statements (WC-S-5450).

## cap_ids (a reading)

CM-ACC-003 (several stores under one owner: every row).

## Counts

- Rows: 1 record, 2 fields, 4 rules, 2 actors.
- Class items Shopify alone holds: 4 (DRA-STO-10, DRA-STO-11, DRR-STO-33, DRR-STO-36).
- Extract rows of this record's identifiers: 349, of which 8 are cited; 341 stay at their keys (Salla's settings-form markup for its stores page, BigCommerce's page headings and examples, Shopify's account navigation).

## Readings, for the review

- **Root types, not paired by name:** Shopify's organization (the admin's "Organization" section, SH-S-1481), holding users, roles, stores and business entities; Salla's organization application (`ui-merchant-organization`, at `/organization`); BigCommerce's account ("Account details", with its stores, apps and users); WooCommerce's multisite network, above whose sites a super admin stands (`RestApi::check_import_permission`). `role: shopify, salla, woocommerce, bigcommerce`, meanings `differ`: each is a different thing above the store, joined only by its place. Zid: not held in the items read (a `:lang/stores` route lists a user's stores; it is cited in DR-STO-2's references, not as a record).
- **Not paired by name:** Shopify's organization roles (DRA-STO-10, DRA-STO-11) are the organization's, and Shopify's organization permissions are written as staff permissions in DR-STO-4 (DRA-STO-94, DRA-STO-105 to DRA-STO-108).

## The coordinator's questions

**Question 1, the organization above the store, where there is one.**
- Shopify: an organization above the stores, managing their users and roles (DRA-STO-10), giving collaborators access to its stores (DRA-STO-11), managing and adding business entities (DRR-STO-36), and managing its stores (DRA-STO-107); free expansion stores depend on the plan (DRR-STO-33).
- Salla: the user's accounts are merged under one email (DRR-STO-34); on Shopify, one Shopify ID's email address and password sign in to all stores that use that email (DRR-STO-34); the stores a user can sign in to are DR-STO-3's (DRF-STO-24).
- BigCommerce: a store belongs to an account (DRF-STO-14), which holds its stores and its users and each store's users (DRF-STO-34, DRF-STO-35), with an Account Administrators group (DRR-STO-35); an app's account scopes read the account and its stores (DRA-EXT-62) and read, add, update or remove its users (DRA-EXT-65), both of DR-EXT-5.
- Zid: not stated. WooCommerce: a multisite network (record cell).
- Open rows: DRA-STO-10, DRA-STO-11, DRR-STO-33, DRR-STO-35, DRR-STO-36.

## Where "not stated" is written

- Zid's organization above the store (question 1).

## Records proposed

None.

## Statements without a cite key that matter

`SH-C-003/decides/SH-S-0245` ("The organization administrator has full access to all organization settings and can manage all users and roles."; DRA-STO-10 rests on the roles list's own description); `BC-C-055/boundary/BC-S-0301` ("Account-level API credentials provide direct access to all the account's stores, not just the store that was signed in at the time of creation.").

## Corrections after review

No finding named this record's rows. The scope-list correction in DR-EXT-5 adds BigCommerce's account scopes, which question 1 now points to (DRA-EXT-62, DRA-EXT-65).

## Shopify's not-held cells read again (part 13 of the not-held reading)

Each row's outcome, steps and note are in [`studies/class-model/domain/review/shopify-not-held-run13.tsv`](../../review/shopify-not-held-run13.tsv); where each row left `not held` was looked for, in [`studies/class-model/domain/review/not-held-reads-part13.tsv`](../../review/not-held-reads-part13.tsv). Every basis and `meanings` below is a reading, for the review.

- **Held as itself:** DRR-STO-34 (one Shopify ID's email address and password sign in to all stores that use that email; signing in to the last store visited is not stated: `declared meaning: shopify, salla`, `differ`).
- **Held in another row:** DRR-STO-35 (DRA-STO-10, the Organization administrator role).
