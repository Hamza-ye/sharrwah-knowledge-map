# DR-STO-1, the store's owner and business entity: the money-bearing parts (part OMM, first run)

This run writes only what payments or payouts name of the owner and the business entity, and the conditions the platforms state on them before the store takes payments. Later runs extend this folder with the rest of the record.

## Identifiers used

From `select/money.tsv`, part OMM, for this record:
- Shopify `structures/shopify/admin-graphql-schema/2026-10:BusinessEntity` (hops 1, so `BusinessEntityAddress` and `ShopifyPaymentsAccount` came in) and the list `business-entity-types` (the admin's answer at `fake-demo-sharrwah@types`).
- Salla `structures/salla/kyc-schema/demo@en` (the verification workflow's answer). Its fields are cited by pointers into `source.json`, built with `domain_keys.py`'s own form, since the extract gives an instance one row per JSON path, as first seen.
- Zid `GET hermod.zid.sa/v1/managers/store/kyc-schema` (the answer of run `20261028T150740Z-settings-gaps-en`).
- BigCommerce the list `contracting-entities`.
- Statements from `select/money-OMM-statements.tsv`: Salla `SA-C-006/…` and `SA-C-110/…` (S-0054, S-0056, S-0108, S-0132, S-0133, S-0134, S-0138, S-0141); Zid `ZD-C-001/…`, `ZD-C-035/…`, `ZD-C-038/…` (S-0528, S-0529, S-0531, S-0591, S-0754, S-0755, S-0757, S-0775, S-0776, S-0777, S-0778).

`ShopifyPaymentsAccount`'s own members are left to PAY, whose identifier it is; this record holds only the relation to it (DRF-STO-6). WooCommerce has no identifier here, so its cells are not held.

## cap_ids (a reading)

`CM-ACC-001` (the store's owner: DRF-STO-4, DRF-STO-5), `CM-ACC-004` (the business entity: DRF-STO-1 to DRF-STO-3), `CM-ACC-005` (several entities: DRF-STO-8, DRR-STO-8), `CM-TRU-002` (verification of the people behind the store: DRA-STO-2, DRQ-STO-1, DRQ-STO-2), `CM-PAY-003` (verification before the store takes payments: DRR-STO-1 to DRR-STO-7, DRA-STO-1).

## Counts

- Rows: 1 record, 10 fields, 2 states, 8 rules, 3 actors, 2 qualities.
- Class items Shopify alone holds: 3 (DRF-STO-6, DRF-STO-8, DRR-STO-8).
- Extract rows of this record's identifiers: 1,887, of which 1,779 are the Salla verification answer's JSON paths, most of them its form's markup. 21 are cited here; 1,866 stay in `extract/` at their keys. The 16 rows of `ShopifyPaymentsAccount` are counted apart, as PAY's.

## Readings, for the review

- **Root types:** Shopify `BusinessEntity`, a record with its own id; Salla the verification workflow `merchants_saudi_kyc` (its answer carries `workflow_id` and `workflow_ref`); Zid the store's KYC schema. Basis `role`, meanings `differ` since the review (the row is `varies`): Salla's and Zid's are forms about the store's entity, and Shopify's is the entity itself, so the record row joins an entity and a verification form. They share a place in the flow, not a declared meaning, and the verification workflow is proposed as a record of its own (below).
- **The basis names its holders per group** (re-based on 14 December, after the tools' fix `8b1f9a0f`). A Salla or Zid holder backed by a verbatim phrase of its statement now has its own description. No `meanings` changed.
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

## The coordinator's questions

**Question 4, payouts, as far as the owner's record reaches.**
- **Paid to:** Salla's verification collects the bank account, with IBAN, holder, account type and certificate, and Zid's a bank certificate (DRF-STO-7). Shopify's business entity points to its payments account (DRF-STO-6), whose bank accounts and payouts are PAY's records. Shopify's payout names its business entity (`ShopifyPaymentsPayout.businessEntity`), a field of the payout and so PAY's.
- **Schedule:** not answered by these rows.
- **Conditions stated before the store takes payments:**
  - a verification as a condition of activating electronic payments (DRR-STO-1), its documents set by the entity's type and country (DRR-STO-2);
  - on Zid, a commercial registration only to connect payment gateways (DRR-STO-3), only those permitted to make and receive payments in their own country (DRR-STO-4), and one published product matching the activity (DRR-STO-5);
  - on Salla, the beneficial owners and the managers named (DRR-STO-6), and an individual verifying with the owner's freelance document, for Saudi citizens only (DRR-STO-7);
  - a government identity service verifies the owner (DRA-STO-2), and the platform reviews or updates the result (DRA-STO-1).
- **Conditions before a payout itself:** not answered by these rows.

Open rows: DRF-STO-5, DRF-STO-6, DRF-STO-8, DRF-STO-9, DRS-STO-1, DRS-STO-2, DRR-STO-3, DRR-STO-4, DRR-STO-5, DRR-STO-6, DRR-STO-7, DRR-STO-8, DRA-STO-3.

**Question 2, the merchant of record:** Shopify's order names the business entity responsible for it (DRF-ORD-23); this record holds the entity. Its rows state nothing else on question 2.

## What BigCommerce's and WooCommerce's cells reflect

- BigCommerce's and WooCommerce's cells in this record reflect the selection, not the platform. The selection took none of BigCommerce's 339 statements on the money capabilities and 4 of WooCommerce's 767 (`select/money-PAY-misses.tsv`, `money-OMM-misses.tsv`, `money-EXT-misses.tsv`).
- So a `not held` in their cells, and any answer below that these rows hold nothing of them, says what the rows hold, not what BigCommerce or WooCommerce hold. Their statements were not read in this correction; a separate pass may read them.

## Records proposed

- **The store's verification (KYC) workflow:** Salla holds it with its own identity (`workflow_id`, `workflow_ref`), its steps (DRS-STO-2), its actions (sync, submit, verify the OTP, start over) and its status (DRF-STO-10). Zid's statements describe a verification with a Nafath identity check (DRA-STO-2). This record now holds it as a reading of the owner's record. Its own record would keep the verification apart from the entity it verifies.

## Notes for the coordinator

- `ZD-C-035/boundary/ZD-S-0757`'s re-pinned `cite_key` (L17-L19) holds the whole statement, so DRF-STO-3 now quotes "including the Commercial Registration (CR) information".
- `SA-C-006/reason/SA-S-0118` (the e-commerce certificate from the business platform is mandatory) now has a `cite_key`. It isn't cited here: it states a mandate, not a condition on payments.
- Zid's KYC schema also asks for a VAT registration certificate "(Income greater than 375K SAR)" and an e-commerce certificate (`vat_registration_certificate`, `element_business_center_certificate`); they are left at their keys.
