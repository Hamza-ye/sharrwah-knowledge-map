# DR-STO-1, the business entity and its verification (named, until 13 December, the store's owner and business entity; the owner is DR-STO-3): the money-bearing parts (part OMM, first run; part OMX-b, the added pass)

This run writes only what payments or payouts name of the owner and the business entity, and the conditions the platforms state on them before the store takes payments. Later runs extend this folder with the rest of the record.

## Identifiers used

From [`select/money.tsv`](../../select/money.tsv), part OMM, for this record:
- Shopify `structures/shopify/admin-graphql-schema/2026-10:BusinessEntity` (hops 1, so `BusinessEntityAddress` and `ShopifyPaymentsAccount` came in) and the list `business-entity-types` (the admin's answer at `fake-demo-sharrwah@types`).
- Salla [`structures/salla/kyc-schema/demo@en`](https://github.com/Hamza-ye/observed-sa/tree/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/kyc-schema/demo@en) (the verification workflow's answer). Its fields are cited by pointers into [`source.json`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/kyc-schema/demo@en/source.json), built with [`domain_keys.py`](../../../../../method/domain_keys.py)'s own form, since the extract gives an instance one row per JSON path, as first seen.
- Zid `GET hermod.zid.sa/v1/managers/store/kyc-schema` (the answer of run [`20261028T150740Z-settings-gaps-en`](https://github.com/Hamza-ye/other-product-class/tree/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/zid/raw/runs/20261028T150740Z-settings-gaps-en)).
- BigCommerce the list `contracting-entities`.
- Statements from [`select/money-OMM-statements.tsv`](../../select/money-OMM-statements.tsv): Salla `SA-C-006/…` and `SA-C-110/…` (S-0054, S-0056, S-0108, S-0132, S-0133, S-0134, S-0138, S-0141); Zid `ZD-C-001/…`, `ZD-C-035/…`, `ZD-C-038/…` (S-0528, S-0529, S-0531, S-0591, S-0754, S-0755, S-0757, S-0775, S-0776, S-0777, S-0778).

`ShopifyPaymentsAccount`'s own members are left to PAY, whose identifier it is; this record holds only the relation to it (DRF-STO-6). WooCommerce has no identifier here, so its cells are not held.

## cap_ids (a reading)

`CM-ACC-001` (the store's owner: DRF-STO-4, DRF-STO-5), `CM-ACC-004` (the business entity: DRF-STO-1 to DRF-STO-3), `CM-ACC-005` (several entities: DRF-STO-8, DRR-STO-8), `CM-TRU-002` (verification of the people behind the store: DRA-STO-2, DRQ-STO-1, DRQ-STO-2), `CM-PAY-003` (verification before the store takes payments: DRR-STO-1 to DRR-STO-7, DRA-STO-1).

## Counts

- Rows: 1 record, 10 fields, 2 states, 14 rules, 6 actors, 1 setting, 4 qualities. The added pass added DRR-STO-9 to DRR-STO-14, DRA-STO-4 to DRA-STO-6, DRT-STO-1, DRQ-STO-3 and DRQ-STO-4, and filled Shopify's and WooCommerce's cells of DRR-STO-1, and Shopify's of DRR-STO-2 and DRA-STO-1.
- Class items Shopify alone holds: 13 (DRF-STO-6, DRF-STO-8, DRR-STO-8, DRR-STO-9 to DRR-STO-14, DRA-STO-5, DRA-STO-6, DRT-STO-1; and the quality DRQ-STO-4).
- Extract rows of this record's identifiers: 1,887, of which 1,779 are the Salla verification answer's JSON paths, most of them its form's markup. 21 are cited here; 1,866 stay in [`extract/`](../../extract) at their keys. The 16 rows of `ShopifyPaymentsAccount` are counted apart, as PAY's.

## Readings, for the review

- **Root types:** Shopify `BusinessEntity`, a record with its own id; Salla the verification workflow `merchants_saudi_kyc` (its answer carries `workflow_id` and `workflow_ref`); Zid the store's KYC schema. Basis `role`, meanings `differ` since the review (the row is `varies`): Salla's and Zid's are forms about the store's entity, and Shopify's is the entity itself, so the record row joins an entity and a verification form. They share a place in the flow, not a declared meaning, and the verification workflow is proposed as a record of its own (below).
- **The basis names its holders per group** (re-based on 14 December, after the tools' fix [`8b1f9a0f`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/8b1f9a0f4421edb2c196a387e113c895215ab895)). A Salla or Zid holder backed by a verbatim phrase of its statement now has its own description. No `meanings` changed.
- **`declared meaning` groups:**
  - DRR-STO-1, `declared meaning: salla, zid`, meanings `same`. Salla: "مطلوب توثيق المتجر لتفعيل طريقة الدفع هذه." (store verification is required to activate this payment method). Zid: "لتفعيل زد باي و استقبال عمليات الدفع الإلكتروني يشترط لمالك المتجر اجتياز التحقق من نفاذ." (to activate Zid Pay and receive electronic payments, the owner must pass the Nafath check). Both declare a verification as a condition of activating electronic payments, and the rule is worded as that now. What is verified differs: the store on Salla, the owner's identity on Zid. The row is now established on this group.
  - DRA-STO-1, `declared meaning: salla, zid`, meanings `differ`: Salla's team reviews the verification and the payments activation with it; Zid's dashboard updates the status and creates the Zid Pay account itself after the identity check.
- **`role` groups:**
  - DRF-STO-1 (`differ`: Shopify's types are individual, company and non-profit; Salla's single establishment, company, institution, charity and government; Zid's individual, establishment, corporate and ngo; all seen in instances).
  - DRF-STO-2 (`same`: Shopify's address country and Salla's country of registration don't declare the same thing).
  - DRF-STO-3, DRF-STO-4 and DRF-STO-10 (`same`: Salla is seen only in an instance).
  - DRF-STO-7 (`differ`: Salla collects the IBAN, the account holder, the account type, personal or business, and an IBAN certificate; Zid only a bank certificate file).
  - DRR-STO-2 (`same`: Salla states that the country sets the documents, Zid that the type and the country do).
  - DRA-STO-2 (`same`: Salla states that Absher sends a text to the owner's number, Zid that the owner verifies with Nafath; neither declares the other's step).
- **Records not paired by name:** BigCommerce's contracting entity (DRF-STO-9) is the platform's own company that a merchant in each country contracts with. It isn't the merchant's business entity, and it isn't paired with Shopify's `BusinessEntity`.

## The added pass: readings, for the review

- **DRR-STO-1**, now `declared meaning: shopify, salla, zid, woocommerce`, `same`: Shopify "Before you can use the Payment Services, you need to pass our identity and KYC checks." (`SH-C-068/decides/SH-S-0132`); WooCommerce "we must gather certain information from you before you’ll be able to use WooPayments." (`WC-C-009/decides/WC-S-0516`). Both state a verification as a condition of the platform's own payments, as Salla's and Zid's do.
- **DRR-STO-2**, Shopify added by `role` beside Salla and Zid, `same`: "it determines the information that you need to provide for financial services such as Shopify Payments" (`SH-C-004/responsible/SH-S-0248`). The business entity, not its type and country by name, is what Shopify says determines it.
- **DRA-STO-1**, Shopify added to the `declared meaning` group, `differ` as before: Shopify evaluates the business when it applies and monitors risk throughout (`SH-C-068/decides/SH-S-0331`).
- **DRA-STO-4**, `declared meaning: shopify, woocommerce`, `same` (computes established; neither Salla nor Zid holds it in these rows): an outside processor verifies the merchant's identity and business before the platform's payments are active. Shopify in China, through a WorldFirst account (`S02-SH-582`); WooCommerce, through a Stripe Express account (`WC-C-009/where/WC-S-0504`). DRA-STO-2 (a government identity service, Salla and Zid) is a different outside party, and is not joined to it.
- **Seen, not cited:** WooCommerce's WooPayments onboarding answer lists a step `business_verification` (`WC-E-1ef364aa`, an instance); DRA-STO-4 rests on the statement.
- **Statements with no `cite_key`:** Shopify's business entity form requires `legalEntity.registeredBusinessName` and `legalEntity.governmentIdentifiers` (`SH-C-004/decides/SH-S-7186`, `SH-S-7187`), and its entity types (`SH-S-7189` to `SH-S-7191`); DRF-STO-1 holds the types from the admin's answer.
- **Left to PAY:** `SH-C-068/decides/SH-S-0332` (payout holds, reserves or payout delays after a review) and `SH-C-063/decides/SH-S-6120` (the scope of `ShopifyPaymentsMerchantCategoryCode`, a member of the payments account's records).

## The coordinator's questions

**Question 4, payouts, as far as the owner's record reaches.**
- **Paid to:** Salla's verification collects the bank account, with IBAN, holder, account type and certificate, and Zid's a bank certificate (DRF-STO-7). Shopify's business entity points to its payments account (DRF-STO-6), whose bank accounts and payouts are PAY's records. Shopify's payout names its business entity (`ShopifyPaymentsPayout.businessEntity`), a field of the payout and so PAY's.
- **Paid to, by entity (Shopify):** each business entity has its own payments account, payout currency and bank account (DRR-STO-14); selling from several entities needs Shopify Payments and the Plus or Enterprise plan (DRT-STO-1), with a market for each entity (DRR-MKS-3).
- **Schedule:** not answered by these rows.
- **Conditions stated before the store takes payments:**
  - a verification as a condition of activating electronic payments (DRR-STO-1), its documents set by the entity's type and country (DRR-STO-2);
  - on Zid, a commercial registration only to connect payment gateways (DRR-STO-3), only those permitted to make and receive payments in their own country (DRR-STO-4), and one published product matching the activity (DRR-STO-5);
  - on Salla, the beneficial owners and the managers named (DRR-STO-6), and an individual verifying with the owner's freelance document, for Saudi citizens only (DRR-STO-7);
  - a government identity service verifies the owner (DRA-STO-2), and the platform reviews or updates the result (DRA-STO-1);
  - Shopify and WooCommerce state the same condition for their own payments (DRR-STO-1); an outside processor verifies the business before they activate (DRA-STO-4: WorldFirst for Shopify in China, Stripe for WooPayments);
  - on Shopify, the owner completes the identity verification, in most cases (DRA-STO-6), and account features may be restricted until it is complete (DRR-STO-11); neither the merchant nor its owners may be subject to sanctions (DRR-STO-10); all financial services are deactivated before the business entity changes (DRR-STO-12).
- **Conditions before a payout itself:** Shopify states that its payments account is put on hold, and its funds may be held, while its banking partners or processors await information on the business (DRR-STO-9). Payout holds as such are PAY's (above). Otherwise not answered by these rows.

Open rows: DRF-STO-6, DRF-STO-8, DRR-STO-3, DRR-STO-5, DRR-STO-8, DRR-STO-9, DRR-STO-10, DRR-STO-11, DRR-STO-12, DRR-STO-13, DRR-STO-14, DRA-STO-5, DRA-STO-6, DRT-STO-1.

**Question 2, the merchant of record:** Shopify's order names the business entity responsible for it (DRF-ORD-23); this record holds the entity. Its rows state nothing else on question 2. BigCommerce's contracting entity (DRF-STO-9) is the platform's own company, not a merchant of record.

## What BigCommerce's and WooCommerce's cells reflect

- The first run read no BigCommerce statement and none of WooCommerce's for this record. The added pass read the 269 statements of [`select/money-OMM-statements.tsv`](../../select/money-OMM-statements.tsv) selected by rule (b′): BigCommerce 30, WooCommerce 101, Shopify 138. Their counts across DR-ORD-1, DR-STO-1 and DR-MKS-1 are in DR-ORD-1's notes.
- In this record:
  - WooCommerce: 3 statements were used (WC-S-0516 filled DRR-STO-1; WC-S-0504 added DRA-STO-4; WC-S-0558 added DRQ-STO-3). The others on these capabilities were reasons (regulation, trust) or onboarding steps seen in an instance.
  - BigCommerce: none of its 30 states anything on the owner's or the business entity's records that payments name. The nearest, "You are solely responsible for your Stores and Your Materials." and that a store owner enables MCP (no `cite_key`), are not about payments. Its cells here stay `not held`, now as what its statements hold, within the selection; DRF-STO-9 comes from its contracting-entities list.
  - Shopify: 18 statements were used: 3 filled cells, 15 added rows.

## Records proposed

- **The store's verification (KYC) workflow:** Salla holds it with its own identity (`workflow_id`, `workflow_ref`), its steps (DRS-STO-2), its actions (sync, submit, verify the OTP, start over) and its status (DRF-STO-10). Zid's statements describe a verification with a Nafath identity check (DRA-STO-2). This record now holds it as a reading of the owner's record. Its own record would keep the verification apart from the entity it verifies.

## Notes for the coordinator

- `ZD-C-035/boundary/ZD-S-0757`'s re-pinned `cite_key` (L17-L19) holds the whole statement, so DRF-STO-3 now quotes "including the Commercial Registration (CR) information".
- `SA-C-006/reason/SA-S-0118` (the e-commerce certificate from the business platform is mandatory) now has a `cite_key`. It isn't cited here: it states a mandate, not a condition on payments.
- Zid's KYC schema also asks for a VAT registration certificate "(Income greater than 375K SAR)" and an e-commerce certificate (`vat_registration_certificate`, `element_business_center_certificate`); they are left at their keys.

## The store's part (part STO, 14 December): added rows

This pass, under [`DR-run-sto.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-sto.md), adds to this folder and rewrites none of its rows.

- **Identifiers used:** Zid `012-docs.zid.sa` (Business: the store's KYC details) and the answer `GET hermod.zid.sa/v1/managers/store/business-place`; Shopify `BusinessEntity` and `business-entity-types` were money's, read again for what they hold beyond money.
- **Rows added:** DRF-STO-36 (Shopify `BusinessEntity.archived`, whether the entity is archived from the shop) and DRF-STO-37 (Zid's `business_place_status`, "Status of the business place or business location."). Both are single-platform, so both are open: DRF-STO-36, DRF-STO-37. Class items Shopify alone holds among them: 1 (DRF-STO-36).
- **Extract rows of the two Zid identifiers:** 90, of which 1 is cited; 89 stay at their keys. Zid's business location (country and city, in the business-place answer) would add a Zid cell to DRF-STO-2, which this pass does not rewrite.
- **The store's verification as a record of its own (the run sheet's question):** Salla keeps it as a workflow with its own identity (`workflow_id`, `workflow_ref`, its steps DRS-STO-2 and status DRF-STO-10). Zid exposes it through operations of its own (the KYC schema answer, and `GET /v1/managers/account/store/business`, which "Retrieves the KYC (Know Your Customer) verification details of the current store"), with a status, but no id of its own in what is held. Shopify's held schema has no verification object: its payments account states only whether it is `onboardable` and `activated` (PAY's). The record proposed in this folder's earlier notes, the store's verification, is proposed again here on that basis. The finance KYC update event is money's, DRE-EXT-17 in DR-EXT-1.
- **Related rows in other folders:** the store's relation to its business entities is DRF-STO-12 (DR-STO-2); the organization's permissions over business entities are DRA-STO-108 and DRA-STO-75 (DR-STO-4); business entities are managed from the organization (DRR-STO-36, DR-STO-5); on Zid, an app reads the store's business and legal data with `third_store_business_read` (DRA-EXT-66, DR-EXT-5).
- **The role rule and DRA-STO-4 (the coordinator, 14 December):** WooCommerce's evidence on DRA-STO-4 is WooPayments' own documentation, a service WooCommerce runs itself, so it counts under [`roles.tsv`](../../roles.tsv) and the row stays established.

## Corrections after review (the store's part)

No finding named DRF-STO-36 or DRF-STO-37; they stand. The scope-list correction in DR-EXT-5 adds Zid's scope on this record (DRA-EXT-66).

## Corrections after the architecture plan's review (APG-24, APG-25)

**DRF-STO-9, the platform's contracting entity (APG-24).**
- **Shopify's cell added.** Its terms of service, Section 13, as held in observed-sh's `legal-documents` view ([`structures/shopify/legal-documents/20260930T050139Z-shopify-com-pages/items.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/legal-documents/20260930T050139Z-shopify-com-pages/items.jsonl), at `https://www.shopify.com/legal/terms#/loaderData/($locale)~1legal~1$article/contentMd`): "You are contracting with the Shopify Contracting Party or Parties below, based on the billing address of your Store.", then a table of three regions of the merchant's billing address, each with its company or companies: United States or Canada (Shopify Inc.; Shopify Technology (USA) Inc.; Shopify Payment Activities Inc., for Regulated Payment Services), Asia Pacific (Shopify Commerce Singapore Pte. Ltd), and all other jurisdictions (Shopify International Limited). The key was built with `domain_keys.key()` and resolves (`--cite`: held, not measured).
- **Basis `role: shopify, bigcommerce`, meanings `same`** (a reading): both state the platform's own company that a merchant contracts with, chosen by where the merchant is. What selects it differs, and is in `shape`: the store's billing address, by region, on Shopify; the merchant's country of residence, five jurisdictions, on BigCommerce. As DRR-STO-2 reads Salla's and Zid's different selectors as `same`, this row does too. The row computes `inferred`, and its `closes_by` is cleared.
- **Why `role`, not `declared meaning`.** The check reads a description of a terms page only from a statement's `cite_key` in `select/*-statements.tsv`. Shopify's statements of this table (`SH-C-002/decides/SH-S-0001`, `SH-C-002/responsible/SH-S-0002` to `SH-S-0009`) and BigCommerce's own definition ("“Commerce” means the Commerce entity with which you are entering into this Agreement.", `BC-C-079/responsible/BC-S-0427`) are on CM-ACC-002, a capability in no part's selection: a scratch run of [`domain_statements.py`](../../../../../method/domain_statements.py) (`--caps CM-ACC-002`, `--out`) gives them `cite_key`s, but they are not in this domain's selection files. Were they selected, a `declared meaning` group of the two could be checked.
- **Salla, Zid and WooCommerce: no such table found; their cells stay `not held`.**
  - Salla: its terms (observed-sa [`structures/salla/com-policies/terms/text.txt`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/com-policies/terms/text.txt#L16) L16 and L19, at [`ef100c5d`](https://github.com/Hamza-ye/observed-sa/commit/ef100c5dc6274cbbdd3628d140e7c83de50257e6)) name one company that owns the platform, with its commercial registration, and no company by the merchant's country. Its partners' terms name its company with two registration numbers (`SA-C-230/responsible/SA-S-0015` to `SA-S-0019`); they are terms for partners, not for merchants, and are not cited.
  - Zid: both Zid Pay terms documents, the general one and Kuwait's, state "تمثل الشروط والأحكام المذكورة أدناه العقد المبرم بين مستخدمي زد باي وشركة زد." ([`evidence/product-class/runs/20261027T112044Z-zid-rerender/items/004-zid.sa/text.txt`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/cda5558923adf4d71496705c113f99613b9372b8/evidence/product-class/runs/20261027T112044Z-zid-rerender/items/004-zid.sa/text.txt#L19) L19 and [`005-zid.sa/text.txt`](https://005-zid.sa/text.txt) L19, `ZD-C-030/responsible/ZD-S-0733`): one party for both countries, and the contract of a payments service, not of the platform. Zid's platform terms name its owning company (`ZD-S-0730`, no `cite_key`), and a help page states that Zid Egypt operates under its own commercial registration (`ZD-C-031/responsible/ZD-S-0737`), without naming it as a merchant's contracting party. None is a company chosen by the merchant's country.
  - WooCommerce: WooPayments' terms are not held. Both captures of the WordPress.com terms ([`20261010T235357Z-q1-woocommerce-sources/items/101-wordpress.com`](../../../../../evidence/product-class/runs/20261010T235357Z-q1-woocommerce-sources/items/101-wordpress.com), [`20261019T020959Z-proposals-Q6-woocommerce/items/001-wordpress.com`](../../../../../evidence/product-class/runs/20261019T020959Z-proposals-Q6-woocommerce/items/001-wordpress.com)) hold only a browser check page, and the statements read from them (`WC-C-026/…`) have no `cite_key`. WooPayments' onboarding structures in other-product-class hold business types and categories, no contract. Automattic's privacy notice names a controller of personal data by residence (WooCommerce, Inc. or WooCommerce Ireland Ltd., `002-automattic.com` L270-L276): a data controller, not a contracting party, so it is not paired with this row.

**DRF-STO-38, the business entity's government identifiers (APG-25, the merchant's registration).** Looked for in Shopify after Salla's and Zid's licences (DR-STO-2's DRF-STO-39):
- Shopify's admin GraphQL schema (`2026-10`) holds no registration or licence field on `BusinessEntity` (address, archived, companyName, displayName, id, legalEntityId, primary, shopifyPaymentsAccount) or `BusinessEntityAddress`. Its tax registrations are a B2B company location's (`CompanyLocation.taxRegistrationId`, CUS's), not the merchant's; `FinanceKycInformation.taxIdentification` (an SSN or EIN) is the payments account's KYC, PAY's.
- The admin's business entity form does take them: its required `legalEntity.governmentIdentifiers` (`SH-C-004/decides/SH-S-7187`, no `cite_key`), whose types the admin reads by country and category (`GovernmentIdentifierTypes`). The answer of run [`20260930T002940Z-sweep-trial`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20260930T002940Z-sweep-trial) for the category BUSINESS lists Business ID and Tax ID. DRF-STO-38 cites it, as seen in an instance, at observed-sh's raw answer (`--cite`: ok).
- It is on this record because Shopify holds it as the business entity's, not the store's. It is not joined to DRF-STO-3 (Salla's and Zid's commercial registration): Shopify's types carry a name and no description, and a join would rest on the label alone. Shopify alone holds it, so DRF-STO-38 is open. Shopify's re-read of 27 December adds Shopify to DRF-STO-3 by a page statement (its payments verification documents must show the business registration number); DRF-STO-38's identifier types stay apart, not joined to it.

- **Question 4's list of rows** (above) no longer names DRF-STO-9, which now computes `inferred`.

**Counts after this pass:** 13 fields. Class items Shopify alone holds: 15, the 14 above (13 of the money parts, and DRF-STO-36) and DRF-STO-38. Open rows now: DRF-STO-6, DRF-STO-8, DRF-STO-36, DRF-STO-37, DRF-STO-38, DRR-STO-3, DRR-STO-5, DRR-STO-8, DRR-STO-9, DRR-STO-10, DRR-STO-11, DRR-STO-12, DRR-STO-13, DRR-STO-14, DRA-STO-5, DRA-STO-6, DRT-STO-1. DRF-STO-9 now computes `inferred`.
