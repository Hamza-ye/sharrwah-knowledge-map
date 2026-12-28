# DR-STO-2, the store (part STO, run sheet [`DR-run-sto.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-sto.md))

## Identifiers used

From [`select/sto.tsv`](../../select/sto.tsv), part STO, the rows whose `named_in` begins with DR-STO-2:
- Shopify `admin-graphql-schema/2026-10:Shop` and `:ShopAddress`; the list [`shop-request-details/capture-plus`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/shop-request-details/capture-plus); the delivery `shop/update`; the topic `shop/redact` (not written: DR-EXT-4's DRE-EXT-22 holds it).
- Salla `GET /store/info` (OpenAPI), and the answers `GET api.salla.dev/admin/v2/store/info` and `.../settings-center/settings/general/store-information`.
- Zid `060-docs.zid.sa` (Store), and the store part of `027-docs.zid.sa` and of the profile answer (`user.store`, the run sheet's split: DR-STO-2's).
- BigCommerce the pages `get-store-information.md` and `get-settings-store-profile.md`, and the store-profile answer.
- One hop: Shopify `QueryRoot.businessEntities` (skeleton), for DRF-STO-12.
- Statements of [`select/sto-STO-statements.tsv`](../../select/sto-STO-statements.tsv) on CM-ACC-007 and CM-ONB-002, and SH-S-0238 (CM-ACC-001).

## cap_ids (a reading)

CM-ACC-005 (several entities in one store: DRF-STO-12), CM-ACC-007 (maintenance mode: DRS-STO-8, DRS-STO-9), CM-ONB-002 (the store's lifecycle: DRF-STO-15 to DRF-STO-18, DRS-STO-3 to DRS-STO-7, DRR-STO-16). CM-ACC-006 (store details) is not among the part's capabilities ([`select/sto-parts.tsv`](../../select/sto-parts.tsv)), so it is not listed, though the record serves it.

## Counts

- Rows: 1 record, 8 fields, 7 states, 1 event, 2 rules; 10 references rows (the two axes, below).
- Class items Shopify alone holds: 4 (DRE-STO-1, DRF-STO-18, DRR-STO-15, DRS-STO-5).
- Extract rows of this record's identifiers: 1,356, of which 20 are cited; 1,336 stay in [`extract/`](../../extract) at their keys. Most are Zid's profile answer and page under `user.store` (settings flags, theme, subscriptions), Salla's settings-form markup, Shopify's `shop-request-details` (plan, entitlements and resource limits: DR-CFG's by the run sheet) and the `shop/update` delivery's values. The grain kept only relation and state fields, and value fields a row names.

## Readings, for the review

- **Root types:** Shopify `Shop`; Salla `GET /store/info` (the store's information); Zid `GET /v1/managers/account/store` (`StoreCorePresenter`); BigCommerce `GET /v2/store`. `declared meaning: shopify, salla, zid` (each states the store's own details), `role: bigcommerce` (its operation line has no description of its own), meanings `same`.
- **`declared meaning` groups:** DRF-STO-11 (`differ`: Shopify "Account owner information." is a StaffMember; BigCommerce's "Email address of the store administrator/owner." is an address only); DRF-STO-13 (`same`: Shopify "The paginated list of the shop's staff members."; Salla "fetch a list of your store employees").
- **`role` groups:** DRF-STO-12 (`differ`: Shopify's list of entities against Zid's one embedded object); DRF-STO-15 (`same`: a store status on Salla, BigCommerce and, since Shopify's re-read of 27 December, Shopify's admin; Salla's values listed, the others' not); DRF-STO-16 (`same`: Salla "Whether ot not the Store is verified" and Zid `is_kyc_completed`, no description); DRS-STO-3 (`same`); DRS-STO-6 and DRS-STO-7 (`differ`, as their names say: what is suspended or cancelled, and by whom, differs). DRS-STO-7's BigCommerce cell is BC-S-0329, the app webhook topic `store/app/uninstalled`, whose own description is "Fires when a client store is cancelled and uninstalled from the platform.": it is read here as the store's cancellation, delivered to apps, and only here (DR-EXT-5's DRE-EXT-24 no longer cites it); DRS-STO-8 (`same`); DRR-STO-16 (`differ`: Shopify restricts or suspends, BigCommerce removes).
- **Not paired by name:** Shopify's restricted access (DRS-STO-5) is kept apart from suspension (DRS-STO-6): Shopify states both, and in restricted access the merchant keeps limited access to the admin.
- **Store-wide settings left to CFG:** Zid's `maintenance_mode` is read as the state DRS-STO-8 (the run sheet: maintenance mode is a state of DR-STO-2), not as a setting.

## The references' place on the two axes ([references.tsv](references.tsv))

Each value is written as its cited lines state it; none ranks a platform. Status `inferred` for every row but Zid's tenancy ([references.tsv](references.tsv)).
- **Operating model:** Shopify, Salla, Zid and BigCommerce each state that the platform itself restricts, stops, suspends or removes a running store (Shopify SH-S-0660 with `Shop.myshopifyDomain`; Salla SA-S-0115; Zid the suspended-store route; BigCommerce `infrastructure_region` and BC-S-0470). WooCommerce: the merchant installs, configures and uninstalls it on its own WordPress site, whose hosting must meet WooCommerce's server requirements (026-woocommerce.com, L42 and L44).
- **Tenancy relation:** Shopify, one owner per store and several stores per owner, with an organization above (SH-S-0238; the organization's roles list); Salla, a user with a role in each of several stores, accounts merged under one email (`users/accounts`; SA-S-5150); BigCommerce, a store belongs to an account (`account_uuid`), and the account's scopes read its stores, its users and each store's users (the Account Stores and Account Users rows of 001-docs.bigcommerce.com, L47 and L49, which DRF-STO-34 and DRF-STO-35 cite); WooCommerce, one store per WordPress site, each site of a multisite network an independent store sharing only themes and plugins (026-woocommerce.com, L74 and L76). Zid: not stated beyond a stores route (its status in [references.tsv](references.tsv) says so).
- *A reading, beyond the lines:* the four hosted platforms' places read together suggest that the platform operates every store's software; the lines state only that it restricts, suspends or removes stores. WooCommerce's lines name no operator other than the merchant's own site and host.

## The coordinator's questions

**Question 1, what a store holds and its relation fields.**
- Each platform's store record holds its identity and contact details, among which the grain kept: its owner (DRF-STO-11: Shopify a StaffMember, BigCommerce an email only; Salla and Zid: no owner field on the store in the items held), its staff (DRF-STO-13: Shopify, Salla), its business entities (DRF-STO-12: Shopify a list, one primary (DRR-STO-8); Zid an embedded object; Salla and BigCommerce: not stated in the store's items), and the account above it (DRF-STO-14: BigCommerce; Shopify since step 6, its organization, stated on a page; Shopify's `Shop` names no organization).
- An owner has one store or several (DRR-STO-15, Shopify; the tenancy references for the others).

**Question 4, the store's states and what moves it between them.**
- States: active (DRS-STO-3: Salla, Zid, Shopify), inactive (DRS-STO-4: Salla; Shopify's deactivated store), restricted access (DRS-STO-5: Shopify), suspended (DRS-STO-6: Shopify, Salla, Zid), cancelled or deleted (DRS-STO-7: Shopify, Salla, BigCommerce, BigCommerce's from the topic that tells apps of a store's cancellation), in maintenance mode (DRS-STO-8: Salla, Zid), closed for a time (DRS-STO-9: Zid). Flags beside them: DRF-STO-16 (verification complete), DRF-STO-17 (selling blocked, Zid), DRF-STO-18 (setup outstanding, Shopify).
- Moves stated: into restricted access when Shopify detects activity that might not be legitimate commerce (DRS-STO-5), without prior communication (DRR-STO-16); into suspension after fees go unpaid for 28 days (Shopify) or a violation is not corrected within 24 hours (Salla) (DRS-STO-6); cancellation by the merchant through Shopify's support (DRS-STO-7); maintenance mode enabled by the merchant (Salla, DRS-STO-8); closing for a time through the working times (Zid, DRS-STO-9).
- Not stated: what moves a Salla store between active and inactive; what suspends a Zid store; who cancels a BigCommerce store; how a Shopify store leaves restricted access (the admin holds a `reactivation` path and an appeal form, SH-S-5085 and SH-S-0661, not cited here as moves).
- Open rows: DRE-STO-1, DRF-STO-17, DRF-STO-18, DRR-STO-15, DRS-STO-5, DRS-STO-9.

## Where "not stated" is written

- DRS-STO-6 `fired_by`: Zid "not stated" (only a route for a suspended store is held).
- DRS-STO-7 `fired_by`: BigCommerce "not stated".
- DRS-STO-8 `fired_by`: Zid "not stated".
- The tenancy relation of Zid ([references.tsv](references.tsv)).

## Records proposed

None for the store. See DR-STO-1's notes for the verification workflow.

## Notes for the coordinator

- `shop/redact` and the finance staff topics were selected for this part, but DR-EXT-4 (DRE-EXT-22) and DR-EXT-1 (DRE-EXT-20) already cite them; the check refuses a second writing, so they are left to those rows.
- Shopify's statements were selected only in part (rule b′: [`sto-STO-misses.tsv`](../../select/sto-STO-misses.tsv), e.g. CM-ONB-002 17 of 27); a Shopify cell `not held` here reflects that selection.

## Corrections after review

The review's findings ([`review/sto-ext.tsv`](../../review/sto-ext.tsv)) on this record were applied as [`review/sto-ext-corrections.tsv`](../../review/sto-ext-corrections.tsv) lists them:
- DRS-STO-7 keeps BC-S-0329, the one statement the two parts read two ways: its own description states the store's cancellation. Its text now says the source is an app webhook topic; DR-EXT-5's DRE-EXT-24 drops it.
- The axes: WooCommerce's operating model and tenancy relation are rewritten to what newly cited lines state (the install routine and the Blueprint import check no longer cited); BigCommerce's tenancy relation cites the Account Stores and Account Users rows beside `account_uuid`.

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **DRE-STO-1** names DR-CFG-1's DRE-CFG-1 (BigCommerce's `store/information/updated`, on the store's settings) in its text, and DRE-CFG-1 names it. They are not joined: Shopify's topic has no description held, and a join of the two is the coordinator's ruling.
- **cap_ids:** CM-ACC-006 stays out: it is CFG's in [`select/cfg-parts.tsv`](../../select/cfg-parts.tsv), not among STO's.

## Corrections after the architecture plan's review (APG-24, APG-25)

**DRF-STO-39, the store's licences (APG-25).** Two platforms hold the merchant's licences on the store, and the earlier rows did not read them.
- **Salla:** `GET /store/info` lists `licenses` among the store's properties: an object of three nullable strings, `tax_number` ("License "), a commercial number ("License Cالمحمديةercial Number") and `freelance_number` ("License Freelance Number"). The cell cites the object and the two members whose name its reference and its answer agree on.
  - The commercial member is named `cالمحمديةercial_number` in the reference (observed-sa at [`ef100c5d`](https://github.com/Hamza-ye/observed-sa/commit/ef100c5dc6274cbbdd3628d140e7c83de50257e6), [`structures/salla/docs-operations/md-openapi/items.jsonl`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl) item 218) and `commercial_number` in the store's answer ([`raw/runs/20261008T122729Z-sweep-merchant-menus-ar/responses/0830.json`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261008T122729Z-sweep-merchant-menus-ar/responses/0830.json), `/data/licenses`, all three null). *A reading:* the reference's name looks like a text substitution inside "commercial"; the two sources name one member two ways, and neither name is cited in the cell, so the row takes no side.
  - Salla's OAuth user information also states the merchant's numbers, `UserInformation.merchant.tax_number` ("Merchant tax number.") and `UserInformation.merchant.commercial_number` ("Merchant commercial number"), on an object that holds the store's plan, status and domain. They are left at their keys.
  - Its verification form holds the business's registration (DR-STO-1: DRF-STO-3), and asks a licence number and an official licence file of a government entity (`government_documents.license_number`, `official_license_file`, left at their keys). Those are the business's, given at verification; `licenses` on the store is the store's own property.
- **Zid:** the answer of `GET hermod.zid.sa/v1/managers/store/license` (other-product-class at [`0d79b794`](https://github.com/Hamza-ye/other-product-class/commit/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4), run [`20261028T150740Z-settings-gaps-en`](https://github.com/Hamza-ye/other-product-class/tree/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/zid/raw/runs/20261028T150740Z-settings-gaps-en)) holds `{"status":"object","payload":[],...}`: an empty array in the one store seen, so what a licence holds is not seen. The dashboard places it with the store's legal pages, beside its policies: the route `channels/online-store/pages/legal/licenses` ([`zid/structures/dashboard-route-manifest/items.jsonl`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/zid/structures/dashboard-route-manifest/items.jsonl#L80) line 80), the page "Licenses", "Add licenses information for your store", and the setting "Show license on the footer of the website" ([`zid/structures/dashboard-locales/items.jsonl`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/zid/structures/dashboard-locales/items.jsonl#L5974), lines 5974, 5975 and 2909). The plan policy `terms_&_conditions.license` gates it (`store-plan-policies`). Zid's KYC holds the business's commercial registration apart (DR-STO-1: DRF-STO-3).
- **Which record:** both platforms hold these licences as the store's, on the store's own operations, so the row is on this record, not DR-STO-1. The business's registration given at verification stays DR-STO-1's (DRF-STO-3, and Shopify's government identifiers, DRF-STO-38).
- **Basis `role: salla, zid`, meanings `same`** (a reading): both are the store's licences, held on the store. Salla states no description of the object itself, and Zid's answer is an instance with no description, so no `declared meaning` group can be checked. Salla names three numbers; Zid's members are not seen. The row computes `inferred`.
- **Looked for, not found, on the store or the business:**
  - Shopify: no licence or registration field on `Shop`, `BusinessEntity` or `BusinessEntityAddress` in the admin schema `2026-10`; the business entity form's government identifiers are DR-STO-1's DRF-STO-38.
  - BigCommerce: the store information page (`012-docs.bigcommerce.com`) and the store profile settings pages list no licence, registration or tax number; its extract holds a `license` only on an app's install answer.
  - WooCommerce: the release's general settings and its options table hold no registration or licence; WooPayments' onboarding structures hold business types, structures and categories, no registration number.
- **Counts:** 9 fields; class items Shopify alone holds: unchanged, 4. DRF-STO-39 computes `inferred`.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-ONB-004`: held by DRF-STO-18 (Q3 rows ONB-02).
- `CM-TAX-003`: held by DRF-STO-39 (Q3 rows TAX-01).
