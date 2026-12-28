# DR-STO-4, the role and its permissions (part STO, run sheet [`DR-run-sto.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-sto.md))

## Identifiers used

From [`select/sto.tsv`](../../select/sto.tsv), part STO, the rows whose `named_in` begins with DR-STO-4:
- Shopify `admin-graphql-schema/2026-10:StaffMemberPermission`; the lists [`admin-roles/ctcbwa-r1`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-roles/ctcbwa-r1), [`admin-role-permissions/ctcbwa-r1`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-role-permissions/ctcbwa-r1), [`admin-assignable-permissions/ctcbwa-r1`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-assignable-permissions/ctcbwa-r1), [`collaborator-access-permissions/org-239421532@request-access`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/collaborator-access-permissions/org-239421532@request-access); the scopes reader ([`admin-permission-tree/use-store-options-419712be79af`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-permission-tree/use-store-options-419712be79af); its app scopes are EXT-B's).
- Salla the answers `users/roles`, `users/roles/{id}`, `users/permissions/groups`, `users/restrictions`; the list [`staff-permission-groups/demo@en`](https://github.com/Hamza-ye/observed-sa/tree/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/staff-permission-groups/demo@en) (through the scopes reader; its app scopes are EXT-B's).
- Zid the answers `permission-groups`, `permissions-grouped`; the list `store-permissions`; the profile page's `DefaultPermissionsSerializer` and `ManagerRoleObject`.
- WooCommerce the function `WC_Install::create_roles` (with `get_core_capabilities`), and the capabilities of the `users/me` answer.
- Statements of [`select/sto-STO-statements.tsv`](../../select/sto-STO-statements.tsv) on CM-STF-002, CM-STF-003, CM-STF-005.

## cap_ids (a reading)

CM-STF-002 (roles and permissions: every row here), CM-STF-003 (user groups: DRR-STO-23, DRA-STO-106, DRF-STO-33), CM-STF-005 (collaborator access: DRA-STO-99, DRA-STO-100).

## How permissions are written (a reading, for the review)

- **One row per action**, its `action` naming the record by id, or, where no record of this round holds the thing, the platform's own name (disputes, companies, store credit, discounts and coupons, gift cards, domains, taxes, payment links, Zid's wallet, tax documents, Shopify Credit, rollouts, user groups, the log of staff actions). Each platform's cell lists every permission of that platform that gates the action.
- **Which list for each platform:** Shopify, the admin's permission tree, a row at a time (its id and title), and for the organization's permissions the Administrator role's permissions (`admin-role-permissions`, seen in an instance); Salla, the permission groups; Zid, `store-permissions`; WooCommerce, the capabilities the `users/me` answer shows for an administrator (seen in an instance); BigCommerce, the permissions a statement names (S02-BC-348).
- **The basis (after review):** a permission joins under `declared meaning` only where each platform's own description states the same action on the same thing. A display name is not a description: Salla's label is its name with underscores as spaces; Zid's `name` and Shopify's tree title restate the slug or id (Zid's own `description` field is empty for 187 of its 215 permissions). So every row with two or more holders is `role`, but DRA-STO-104: `declared meaning: shopify, bigcommerce` on their statements ("the Store Owner can set permissions"; BigCommerce's Settings › Users sentence), with Zid and WooCommerce in `role`. Where a platform does describe a permission (Shopify's `StaffMemberPermission` enum, Zid's 28 descriptions, Zid's page 003), no other platform's description states the same action in the same row, so it joins nothing.
- **`meanings`:** `same` where the platforms' permissions gate the same action; `differ` where one platform's permission spans more (DRA-STO-34: labels against waybill packages; DRA-STO-49: Zid's Edit/Delete; DRA-STO-53 and DRA-STO-67: import beside export; DRA-STO-60: Zid splits request, approval, sending and receipt; DRA-STO-76: catalogs against a market's products; DRA-STO-81: three different checkout and customer account settings; DRA-STO-92: Salla's permission also deletes the store). `conflict` where one platform states two things of one permission: Shopify's tree title against its schema's `StaffMemberPermission` description (DRA-STO-12 ORDERS, DRA-STO-41 DRAFT_ORDERS, DRA-STO-48 PRODUCTS, DRA-STO-79 PREFERENCES, DRA-STO-120 MARKETING, DRA-STO-122 GIFT_CARDS), and Zid's abandoned-cart message permissions, named View or Manage Abandoned carts Automatic messages and described "Export Abandoned Carts" (DRA-STO-40). Both sides are cited in each.
- **`role` joins:** every multi-holder row but DRA-STO-104, as above.
- **Zid's virtual permissions:** the list marks ten slugs `(virtual)`; page 003 describes them (its permission table, L36 to L92). Nine gate a record of this round and are written with page 003's description: `list.store.orders` (DRA-STO-12), `create.store.orders` (DRA-STO-15), `edit.store.orders` (DRA-STO-16), `list.store.products` (DRA-STO-48), `list.store.customers` (DRA-STO-64), `manage.store.settings` (DRA-STO-79), `manage.store.subscription` (DRA-STO-86), `manage.store.account.settings` (DRA-STO-92), `manage.store.coupons` (DRA-STO-120). `manage.store.front.customization` ("Customize store front") is left, by the rule below.
- **Left at their keys, by rule:** permissions that gate no action on a record of this round or on a thing its records name: home and dashboards, reports and analytics, themes, pages and blogs, menus, files and metaobjects, marketing campaigns, automations, SEO, the platforms' add-on services (Salla's ads, Mahally, wholesale market; Zid's Mazeed, Qitaf, Mokafaa, financing, WhatsApp, growth), reviews and questions, loyalty, referrals and affiliates. And the point of sale's own permissions (Shopify's POS roles' permissions, Salla's سلة بوينت group, Zid's POS section), which gate actions in the point-of-sale channel, apart from the ones on staff (DRA-STO-102) and on an order's payment method (DRA-STO-29).
- **Money's permissions are not written again:** Shopify `REFUND_ORDERS`, `CAPTURE_PAYMENTS_FOR_ORDERS`, `PAY_ORDERS_BY_CREDIT_CARD`, `PAY_ORDERS_BY_VAULTED_CARD`, `WRITE_OFF_ORDERS`, `MARK_ORDERS_AS_PAID`, `MANAGE_PAYMENTS_SETTINGS`, `VIEW_PAYOUTS`, `BILLING_APPLICATION_CHARGES` (DRA-EXT-12, DRA-EXT-14, DRA-EXT-16, DRA-EXT-17; since the whole review `REFUND_ORDERS` is in DRA-PAY-12, `MARK_ORDERS_AS_PAID` in DRA-ORD-1 and `VIEW_PAYOUTS` in DRA-PAY-7); Salla `payment_methods_activation`, `bank_accounts_management`, `payments_rules_management`, `order_refund_payment`, `wallet_and_invoices_management` (DRA-EXT-14, DRA-EXT-16, DRA-EXT-18, DRA-PAY-12, DRA-PAY-5); Zid `zidpay.request.refunds`, `payment.options.manage`, `zidpay.manage.settings`, `zidpay.edit.iban`, `zam.app.subscriptions`, `payment.and.shipping.constraints.manage`, `orders.manage.payment.status`, `zidpay.view.deposits` (DRA-EXT-14, DRA-EXT-16 to DRA-EXT-18, DRA-ORD-1, DRA-PAY-7, and `zidpay.request.refunds` in DRA-PAY-12); WooCommerce `edit_shop_orders` (DRA-PAY-12).

## Counts

- Rows: 1 record, 7 fields, 11 rules, 113 actors (all staff permissions).
- Permission rows by platform (rows where the platform's cell is held): Shopify 72, Salla 46, Zid 58, WooCommerce 15, BigCommerce 1.
- Permissions written, and left at their keys:
  - Shopify: the tree's 131 permissions: 96 written, 9 money's, 26 left; the organization's and point of sale's permissions outside the tree (188 in the role-permission lists): 40 written, 148 left. The 124 assignable permissions and the 250 rows of the collaborator request list repeat these, and are not cited again.
  - Salla: 201 permissions: 90 written, 5 money's, 106 left.
  - Zid: 214 permissions (`view.store.dashboard` listed twice): 129 written, 8 money's, 77 left (one of them `(virtual)`, `manage.store.front.customization`). Written after review: the nine virtual permissions above, `orders.and.products.specifications.view` and `.manage` (DRA-STO-123) and `stocktaking.financial` (DRA-STO-124). `payment.and.shipping.constraints.view` is left: money wrote its `.manage` in DR-EXT-3, where the view belongs beside it, and this correction doesn't write DR-EXT-3.
  - WooCommerce: 116 capabilities in the answer: 64 written, 1 money's (`edit_shop_orders`, under another key), 51 left (WordPress's own: posts, pages, themes, plugins' code, levels, `view_woocommerce_reports`).
  - BigCommerce: 2 permissions named, Manage Users and Edit Users, in one row.
- Class items Shopify alone holds: 38 (DRA-STO-19, 24, 25, 30, 31, 33, 37, 41 to 44, 51, 52, 62, 69, 70, 72, 75, 77, 83, 87, 88, 94 to 99, 106 to 108, 111, 115, 118, 119, 122; DRR-STO-23, DRR-STO-25).
- Extract rows of this record's identifiers: 1,044, of which 302 are cited; 742 stay at their keys (the permissions left above, Salla's restriction answers' option values, Zid's grouped answer's paths).

## Readings, for the review (other rows)

- **Root types:** Shopify an `AccessRole` of the organization's roles list (`ctcbwa-r1 Customer support`, `access role (STORE, CUSTOM)`); Salla a role answer (`users/roles/{id}`); Zid `ManagerRoleObject`; WooCommerce the role `shop_manager` its install routine adds. All `role`, meanings `same`. BigCommerce: no role record is held; its statements name groups and permissions (DRR-STO-31, DRR-STO-32, DRR-STO-35).
- **`role` groups:** DRF-STO-27 (`same`), DRF-STO-30 (`differ`: Shopify's SYSTEM or CUSTOM beside a scope; Salla only `default` seen), DRF-STO-31 (`same`: Shopify's `dependencies`, read on `ADD_REMOVE_STAFF`, and Zid's `relies_on`), DRF-STO-33 (`same`), DRR-STO-32 (`same`: Shopify's role scopes STORE and ORGANIZATION, BigCommerce's targets "a specific store, or the account itself").
- **`declared meaning` with BigCommerce:** DRA-STO-104, editing a staff member's permissions: Shopify "the Store Owner can set permissions", BigCommerce "To edit user permissions, go to Settings › Users while logged in as the store owner or a user account with the Manage Users and Edit Users permissions enabled." Zid holds it (`users.permissions.edit`, and page 003's "granted to them by the store owner") in `role`. DRA-STO-104 is established since 27 December, when the Salla-or-Zid guard was removed ([briefs/DR-domain-design.md](../../../briefs/DR-domain-design.md#15-the-change-of-27-december-realization-and-three-rules-removed), section 15), and Zid's cell, in role, is read again in the migration.

## The coordinator's questions

**Question 3, what staff accounts hold, what roles and permissions can be given, by whom, and with what limits.**
- What staff accounts hold: DR-STO-3's notes.
- Roles: Shopify's organization holds roles by scope (store, point of sale, organization, partner), system or custom (DRF-STO-30), each with permissions at an access level, ALLOW, DENY or APPROVAL_REQUIRED (DRF-STO-27, DRR-STO-25); Salla holds roles, each with permissions, restrictions and users (DRF-STO-27 to DRF-STO-29); Zid's user has roles and the permissions themselves, all tied to the role (DRF-STO-22, DRF-STO-23, DRR-STO-24); WooCommerce adds the shop manager role (record cell).
- How permissions are grouped: by category, section or group on Shopify, Salla and Zid (DRF-STO-33); a permission may depend on others (DRF-STO-31: Shopify, Zid).
- Who grants: a staff member holding the permission to edit permissions or roles (DRA-STO-104, DRA-STO-105), on Shopify, Zid and BigCommerce the store owner as well (DRA-STO-104; Zid's page 003: the store owner creates staff accounts and assigns their permissions); Shopify's organization permissions for roles and their assignment (DRA-STO-105) and for user groups (DRA-STO-106). For Salla, who holds those permissions first: not stated.
- Limits: creating roles needs a plan that has it (DRR-STO-22, Salla and Shopify); custom user groups likewise (DRR-STO-23, Shopify); a permission restricted to plans (DRF-STO-32, Zid by a field; Shopify states it on a page); the number of staff (DRR-STO-18); manager approval for some actions (DRR-STO-25, Shopify); a role limited to some orders, some products, drafts only, or no control panel (DRR-STO-26 to DRR-STO-29, Salla; Shopify states a role can't be restricted within a store, DRR-STO-26, and holds POS app only staff without admin access, DRR-STO-29); the shop manager may edit only customers (DRR-STO-30, WooCommerce; Shopify limits user management to owners and administrator roles); BigCommerce's guidance, permissions limited to each user's area (DRR-STO-31; Shopify's help center gives each staff member an account of their own).
- Open rows: DRA-STO-19, DRA-STO-22, DRA-STO-24, DRA-STO-25, DRA-STO-28, DRA-STO-29, DRA-STO-30, DRA-STO-31, DRA-STO-33, DRA-STO-35, DRA-STO-36, DRA-STO-37, DRA-STO-39, DRA-STO-42, DRA-STO-43, DRA-STO-44, DRA-STO-47, DRA-STO-51, DRA-STO-52, DRA-STO-54, DRA-STO-62, DRA-STO-68, DRA-STO-69, DRA-STO-70, DRA-STO-72, DRA-STO-75, DRA-STO-77, DRA-STO-82, DRA-STO-83, DRA-STO-87, DRA-STO-88, DRA-STO-94, DRA-STO-95, DRA-STO-96, DRA-STO-97, DRA-STO-98, DRA-STO-99, DRA-STO-101, DRA-STO-106, DRA-STO-107, DRA-STO-108, DRA-STO-111, DRA-STO-112, DRA-STO-115, DRA-STO-117, DRA-STO-118, DRA-STO-119, DRA-STO-123, DRA-STO-124, DRF-STO-28, DRR-STO-23, DRR-STO-25, DRR-STO-27, DRR-STO-28.

## Where "not stated" is written

- Who holds the permission to edit roles or permissions first on Salla (question 3). Zid's is the store owner (page 003, DRA-STO-104).

## Records proposed

- **The user group:** Shopify's organization user groups (`CREATE_UPDATE_USER_GROUPS` and the role assignment to groups), Zid's team groups (`settings/team/groups` routes; `permission-groups` answered with an empty payload), BigCommerce's Account Administrators group (S02-BC-346). A group gathers users and receives roles; here it is held only through permissions and a rule (DRA-STO-106, DRR-STO-23, DRR-STO-35).

## Notes for the coordinator

- Salla's roles list names `general_manager` "مدير عام" (general manager), while a staff answer of another store names its owner's role `general_manager` "مالك المتجر" (store owner) (`users/{id}` and `staff` answers). Both are instances of different stores; the field DRF-STO-19 rests on the OpenAPI's `role` instead.
- WooCommerce's capabilities are cited from one administrator's answer; which of them the shop manager receives is in `WC_Install::create_roles`, its rows left at their keys.

## Corrections after review

As [`review/sto-ext-corrections.tsv`](../../review/sto-ext-corrections.tsv) lists them:
- **Bases:** every `declared meaning` group that rested on display names is now `role` (Salla's labels, Zid's names, Shopify's tree titles). No permission row was established before 27 December. DRA-STO-104 keeps a `declared meaning` group of Shopify and BigCommerce statements, and is established since 27 December, when the Salla-or-Zid guard was removed ([briefs/DR-domain-design.md](../../../briefs/DR-domain-design.md#15-the-change-of-27-december-realization-and-three-rules-removed), section 15).
- **Self-contradictions:** Shopify's tree against its `StaffMemberPermission` enum (DRA-STO-12, DRA-STO-41, DRA-STO-48, DRA-STO-79, DRA-STO-120), and Zid's abandoned-cart messages (DRA-STO-40), cite both sides with `meanings` `conflict`. GIFT_CARDS (DRA-STO-122) is the same case, found while applying the rule: the tree titles it View, the enum says "view, create, issue, and export".
- **Actions:** DRA-STO-81 names the customer accounts' record beside the checkout; DRA-STO-92 adds Salla's own settings item, which gates deleting the store (DR-STO-2) with this permission; DRA-STO-115 names Shopify's Balance account by Shopify's name, no record of this round.
- **Zid:** the nine virtual permissions and three left ones are written (above); the store owner grants staff permissions (page 003, DRA-STO-104). Zid's `products.edit.delete` ("Edit/Delete Products") gates deleting products too: it is DRA-STO-49's, so Zid's cell in DRA-STO-50 stays `not held`.
- **Question 3:** the count of Salla's roles and WooCommerce's customer role, which no row states, are dropped.

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- The records added this round: DRA-STO-120 and DRA-STO-121 now name DR-MKT-1 (and DR-MKT-2 for coupons), DRA-STO-110 names DR-CHN-1. New: DRA-STO-126, custom fields (the custom field record of [`DR-run-cnt.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cnt.md)): Zid `metafields.view` and `metafields.manage`, Salla `custom_fields_management` and `register_fields_management` (the registration form's fields, the customer's custom fields of DRF-CUS-30), `role`, differ; DRA-STO-127, custom record types and entries (its custom record type record): Shopify's six metaobject permissions. Left at their keys from these: Zid `use.marketplace.connect` (a marketplace integration's use, not a channel's own record), Shopify's files permissions.
- Counts now: Shopify's tree, 102 written; Salla 92; Zid 131.
- New rows whose status is open: DRA-STO-127.

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **DRA-STO-78** no longer says no record holds the domain: Shopify's `Domain` is held as the market's domain, DRF-MKS-15 (DR-MKS-3, `MarketWebPresence.domain`); no record holds the domain as its own.
- **DRA-STO-71** points to what holds the store credit or wallet: the customer's relation DRF-CUS-17, the app scopes DRA-EXT-8 and the wallet transaction event DRE-EXT-12.
- Money's permission rows moved within money (the line above): refunds in DRA-PAY-12, marking paid in DRA-ORD-1, payouts in DRA-PAY-7; DR-EXT-3's three rows for them are removed.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-TRU-003`: held by DRA-STO-103 (Q3 rows TRU-02).
- `CM-MIG-001`: held by DRA-STO-53, DRA-STO-53, DRA-STO-67, DRA-STO-21, DRA-STO-53, DRA-STO-67 (Q3 rows CAT-04, MIG-01, MIG-02).
- `CM-LOY-001`: held by DRA-STO-71, DRA-STO-30 (Q3 rows SEL-02).
- `CM-LOY-002`: held by DRA-STO-122 (Q3 rows SEL-02).
- `CM-TAX-001`: held by DRA-STO-85 (Q3 rows TAX-01).
- `CM-NTF-002`: held by DRA-STO-27, DRA-STO-101 (Q3 rows NTF-01).
- `CM-NTF-001`: held by DRA-STO-40, DRA-STO-18 (Q3 rows NTF-01, NTF-02).
- `CM-CNT-008`: held by DRA-STO-84 (Q3 rows CNT-02, CNT-04).
- `CM-POS-001`: held by DRA-STO-102, DRA-STO-45 (Q3 rows POS-01).
