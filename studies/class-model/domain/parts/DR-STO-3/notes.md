# DR-STO-3, the staff member, the owner among them (part STO, run sheet [`DR-run-sto.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-sto.md))

## Identifiers used

From [`select/sto.tsv`](../../select/sto.tsv), part STO, the rows whose `named_in` begins with DR-STO-3:
- Shopify `admin-graphql-schema/2026-10:StaffMember` (hops 1: `AccountType`, `StaffMemberPrivateData`, `Image`); the topics `finance_app_staff_member/grant`, `/revoke`, `/update`, `/delete` (not written: DR-EXT-1's DRE-EXT-20 cites their statements).
- Salla `GET /oauth2/user/info` and `GET /users` (OpenAPI); the answers `users`, `users/{id}`, `staff`, `users/invitations`, `users/accounts`, `settings-center/settings/profile`; the event `store.owner.changed`.
- Zid `027-docs.zid.sa` (the profile's `user`, outside `user.store`, `user.roles` and `user.permissions`), `049-docs.zid.sa` (Me); the answers `account/profile` (`$.user`), `moderators`, `pos-cashier-users/list`.
- WooCommerce the answer `GET ?rest_route=/wp/v2/users/me`, outside its capabilities (DR-STO-4's).
- BigCommerce the answer `internalapi/v1/auth/user`, and the page `graphql/account/overview.md` for what a user is.
- Statements of [`select/sto-STO-statements.tsv`](../../select/sto-STO-statements.tsv) on CM-ACC-001, CM-STF-001, CM-STF-005, CM-TRU-001, CM-TRU-003.

## cap_ids (a reading)

CM-ACC-001 (the store owner: DRF-STO-19, DRA-STO-7, DRR-STO-17, DRE-STO-2), CM-STF-001 (staff accounts: DRF-STO-20 to DRF-STO-25, DRS-STO-10 to DRS-STO-16, DRR-STO-18), CM-STF-005 (collaborator access: DRA-STO-8, DRA-STO-9, DRS-STO-12), CM-TRU-001 (sign-in security: DRF-STO-26, DRR-STO-19 to DRR-STO-21), CM-TRU-003 (the audit log of staff actions: its permission row is DRA-STO-103, DR-STO-4's). CM-STF-006 (sales credited to staff) is not served: what holds it is a field of the order (Shopify's staff attribution scope, SH-S-6229; Zid's `zidpos.employee_commision` feature), which is ORD's.

## Counts

- Rows: 1 record, 8 fields, 7 states, 1 event, 5 rules, 3 actors.
- Class items Shopify alone holds: 8 (DRA-STO-7, DRF-STO-20, DRR-STO-17, DRS-STO-10 to DRS-STO-14).
- Extract rows of this record's identifiers: 602, of which 30 are cited; 572 stay at their keys (personal details, avatars, Zid's profile data, Salla's profile form markup, pagination).

## Readings, for the review

- **Root types:** Shopify `StaffMember`; Salla `GET /users` `Employees`; Zid the store manager's profile (`GET /v1/managers/account/profile`: "This operation is exclusively for users with the Manager role (Store Owner, Store Moderator)"); WooCommerce the WordPress user (`users/me`, its `id`, seen in an instance); BigCommerce the control panel user ("A user is an account that can sign in to the BigCommerce control panel for an account or store."). `declared meaning: shopify, zid, bigcommerce`, `role: salla, woocommerce` (Salla's `Employees` object and WooCommerce's instance carry no description of their own), meanings `same`.
- **`declared meaning` groups:** DRF-STO-19 (`differ`: Shopify "Whether the staff member is the shop owner.", a flag on each staff member; Salla "`user` can be an admin, as a the owner of the store, while `team` can be referred to employees", the type of the user who authorized an app, which covers an admin and not only the owner; Zid by `role`, its `store.owner` slug seen in an instance); DRF-STO-21 (`same`: Shopify "Whether the staff member is active."; Salla "Value can either be `active` or `suspended`"; Zid by `role`); DRR-STO-21 (`same`: Shopify "You are responsible for keeping your password secure."; Zid ZD-S-0902, the account holder protects the account with a strong password).
- **`role` groups:** DRF-STO-22 and DRF-STO-23 (`same`: a role and a set of permissions on the user, no shared description); DRF-STO-26 (`differ` since step 6, Shopify's required secure sign-in beside Salla's `two_fa_status` and Zid's `has_authenticator`, instances); DRR-STO-18 (`differ`: Shopify and Zid bound staff accounts by plan, Salla sells more users for extra fees); DRR-STO-19 (`differ`: Shopify requires the second factor for its payments, Salla at every sign-in); DRA-STO-8 (`differ`: who sets a third party's access differs, below).
- **Not paired by name:** the platform's support team's access (DRA-STO-9, Salla; its permission row DRA-STO-100) is kept apart from a partner's access (DRA-STO-8): a different party receives it.
- Shopify's `AccountType` values `COLLABORATOR`, `COLLABORATOR_TEAM_MEMBER` and `SAML` are kinds of account, not states, and stay at their keys.

## The coordinator's questions

**Question 2, the owner, and what the owner can do that other staff can't.**
- Named as the owner: Shopify `StaffMember.isShopOwner`, and `Shop.accountOwner` on the store (DRF-STO-11); Salla the role `user` of the user who authorized an app, an admin such as the store's owner (DRF-STO-19, `differ`); Zid the role `store.owner` (DRF-STO-19, seen in an instance); BigCommerce the store's administrator or owner email (DRF-STO-11). WooCommerce: not stated (its roles are administrator, shop manager and customer, DR-STO-4).
- Shopify: the person who signs up is the store owner (DRA-STO-7), who answers for the account and for the staff's actions (DRR-STO-17), and who sets staff permissions (DRA-STO-104). Changing the owner is an organization permission, `CHANGE_STORE_OWNER` (DRA-STO-95), and an invitation to become owner is an account state (DRS-STO-11).
- BigCommerce: the store owner edits user permissions, as does a user holding Manage Users and Edit Users (DRA-STO-104); store owners stay in the Account Administrators group to keep account-level permissions (DRR-STO-35).
- Zid: the store owner has the highest level of access, creates accounts for other staff and assigns their permissions, and other staff hold the permissions the owner grants them (page 003, L21 and L22; DRA-STO-104's Zid cell).
- Salla: the owner changing is an event (DRE-STO-2). What a Salla owner can do that staff with every permission can't: not stated in these rows.

**Question 3 (the staff member's part).** Staff accounts hold an account type and states (DRF-STO-20; DRS-STO-10 to DRS-STO-16), whether active (DRF-STO-21), a role (DRF-STO-22) and permissions (DRF-STO-23), the stores they can sign in to (DRF-STO-24, Salla, Shopify), whether they count toward the user limit (DRF-STO-25, Zid; Shopify computes it from the user's type), and a second sign-in factor (DRF-STO-26). The number of accounts is bounded by plan (DRR-STO-18). Roles and permissions are answered in DR-STO-4's notes.

Open rows: DRA-STO-7, DRA-STO-9, DRF-STO-20, DRR-STO-17, DRS-STO-10, DRS-STO-11, DRS-STO-12, DRS-STO-13, DRS-STO-14, DRS-STO-15.

## Where "not stated" is written

- What a Salla owner can do that other staff can't (question 2, above). Zid's is stated on page 003 (DRA-STO-104).
- WooCommerce's owner (question 2).
- No state row names a move: none of the platforms states what moves a staff member from invited to active, or between active and suspended, so the states carry no `from → to`.

## Records proposed

- **The access request:** Shopify's collaborator request (`AccountType.REQUESTED`, the organization permissions `MANAGE_COLLABORATOR_REQUESTS` and `MANAGE_COLLABORATOR_REQUEST_PIN`), Zid's access request with approve and deny routes (ZD-E-7311adc2 and the deny route), Salla's support access requests (SA-S-5132). Each is a request with its own route or state; a record would hold its requester, its scope and its decision.
- **The log of staff actions:** Shopify's audit events (`VIEW_ALL_AUDIT_EVENTS`, the `audit_events/admin_api_activity` topic, SH-S-5938), Salla's activity history (`/logs/audit`), Zid's team logs (`settings/team/logs`), BigCommerce's staff action logs (BC-S-0331). Only their permissions are written here (DRA-STO-103).

## Statements without a cite key that matter

`SH-C-011/decides/SH-S-0246` ("A collaborator may access stores they have been given access to by an organization admin or owner."; DRA-STO-11 rests on the roles list instead); `BC-C-063/decides/BC-S-0344` ("You must be a store owner to enable MCP on a store."); `ZD-C-077/where/ZD-S-0900` (account settings' place).

## Corrections after review

As [`review/sto-ext-corrections.tsv`](../../review/sto-ext-corrections.tsv) lists them:
- DRF-STO-19's `meanings` is now `differ`: Salla's `user` is the type of the user who authorized an app and covers an admin, not a flag naming the owner on each staff member. Its shape says so.
- Question 2 now answers Zid from its page 003: the store owner creates staff accounts and grants their permissions (DRA-STO-104).

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- DRA-STO-125 (new): only the store owner enables MCP on a store (BigCommerce, BC-S-0344), which this record's notes named as uncited.
- New rows: DRA-STO-125, its Shopify cell from the agentic storefronts page (store owner, or two staff permissions).

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **cap_ids:** unchanged. The review counts CM-STF-006 among the capabilities this file says the record serves; this file says the record does not serve it (sales credited to staff are a field of the order).


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-AIA-005`: held by DRA-STO-125 (MCP placed on CM-AIA-005 by the review of the held pass, [STATE.md](../../../../../STATE.md)) (Q3 rows AIA-02).
