# The fitness test recomputed on the domain's records

**Under change (27 December).** Built on the agreement rule and the earlier frame, both being replaced (`STATE.md`, "Resume here", item 0). Item 1b re-derives it; no new step builds on it as it stands.


**What this is.** The domain's records are done when "E3 and E4 of the fitness test are recomputed for every decision whose list meets it" (`studies/class-model/briefs/DR-domain-design.md`, sections 1 and 10). This file holds those recomputations, one section per first decision. It is on architecture's side: it judges the domain's records against what a decision needs, and the domain's rows hold nothing of it (the design, section 6).

**Who and how.** The coordinator, reading the merged rows. Each statement names its rows and the status the merge computed at the commit given. Whether an item is answered, partly answered or not answered is *a reading*. The independent review of the architecture plan, before GM, checks this file with the rest.

**The measure.** Each section goes through the decision's "what it needs" list in `architecture/fitness-test.md`, item by item. That list is itself a reading of practice, never independently reviewed (its own E1). Where the rows show that an item is practice rather than what the class does, this file says so. Where the note at the top of the fitness test (14 and 15 December) supersedes an item, the item is read as the note says: a "by market" level as the class holds a country (per-country data the platform keeps, or the store's own selling regions); "the law" as readings, not requirements; licences as gating nothing.

**How E3 and E4 are counted here** (*a reading* of the fitness test's definitions, applied the same way to all six):
- **The merge:** `06fe4449` (established 150, varies 296, inferred 193, disputed 25, open 1294, absent 1).
- **The rows a decision reads:** the records whose `cap_ids` meet the decision's capability list (the fitness test's appendix), and every row under them. A row outside that set is cited where it answers a need, and said to be outside.
- **Cited from a platform:** the platform's cell is anything other than "not held" or "absent from a complete list". E3 and E4 count citations, as the fitness test defines them, not statuses: an `open` row held by two platforms counts. Many such rows are `open` because one holder has a declared meaning and the others are `role` (DRF-CFG-3's basis, for one), so the status is given beside each.
- **E3, shapes:** an object passes when its record has field rows cited from two or more platforms, one of them Salla or Zid where either holds the record. *Under revision (27 December): the clause "one of them Salla or Zid where held" is removed from the method (`studies/class-model/briefs/DR-domain-design.md`, section 15), and `STATE.md`'s queue item 1b re-derives this test.*
- **E4, states:** a flow passes when its states are cited from two or more platforms. An event that reports a transition counts as a state's evidence. A flow held on two platforms only as rules, or with its states on one, is partly.
- **Verdicts:** passes, every object or flow on the list passes; partly, some do; fails, none does.
- The counts are by throwaway script, in the session's scratchpad, over the nine domain files and `roles.tsv`.

## Decision 1. How stores are kept apart, and where their data lives

At `06fe4449`, 11 records meet D1's list: DR-CFG-1, DR-CFG-2, DR-CHN-1, DR-CUS-1, DR-EXT-4, DR-EXT-5, DR-MKS-1, DR-MKS-3, DR-STO-2, DR-STO-3 and DR-STO-5. With their items, 436 rows: established 23, varies 72, inferred 49, disputed 3, open 289; and 30 qualities. **16 of the list's 26 capabilities meet no record:** CM-TRU-008, CM-TRU-013 to CM-TRU-018, CM-TRU-021, CM-OPS-001 to CM-OPS-003, CM-OPS-006, CM-MIG-001, CM-MIG-006, CM-DVT-006 and CM-SFR-008. Those are how stores are kept apart, where data lives, retention, card data, hosting and backup: the decision's own subject. The records that meet it do so at its edges: the store, the account above it, sign-in, apps and API limits.

### Answered by the rows

| Need (fitness test, D1) | Rows, and their status |
| --- | --- |
| The store as the unit kept apart | DR-STO-2, the store (established: Shopify, Salla, Zid, BigCommerce). Its staff (DRF-STO-13, established), owner (DRF-STO-11, varies), business entities (DRF-STO-12, varies) and status (DRF-STO-15, inferred). *A reading* (`architecture/variability.md`, V-STO-1): the store is the boundary of every commerce record. No row states that every record carries its store; two name it, the market's (DRF-MKS-5, inferred: Salla, Zid) and a delivery's (DRF-EXT-22, inferred: Salla, BigCommerce) |
| The owner or organization above stores | DR-STO-5 (varies: Shopify, Salla, WooCommerce and BigCommerce hold it; Zid not). Shopify: one owner, several stores (DRR-STO-15, open), its organization's administrator and collaborators (DRA-STO-10, DRA-STO-11, open). BigCommerce: the account's stores and users (DRF-STO-34, DRF-STO-35, open), its Account Administrators group (DRR-STO-35, open). Salla: one user's accounts merged under one email (DRR-STO-34, open). A role applies to a store or to the account above it (DRR-STO-32, inferred: Shopify, BigCommerce) |
| A store's life | The store's states: active (DRS-STO-3, inferred: Salla, Zid), inactive (DRS-STO-4, open, Salla), restricted (DRS-STO-5, open, Shopify), suspended (DRS-STO-6, varies: Shopify, Salla, Zid), cancelled or deleted (DRS-STO-7, varies: Shopify, Salla, BigCommerce), maintenance (DRS-STO-8, inferred: Salla, Zid), closed for a time (DRS-STO-9, open, Zid). The plan's: on a free trial (DRS-CFG-1, established: Shopify, Salla, Zid, BigCommerce), paused (DRS-CFG-2, open: Shopify, Salla), suspended and expired (DRS-CFG-3, DRS-CFG-4, open, Zid). The platform may restrict, suspend or remove a store (DRR-STO-16, varies: Shopify, BigCommerce) |
| Named paths across the boundary: a partner's access, an app's grant, the platform's staff, audited | A partner given access to parts of the admin (DRA-STO-8, varies: Shopify, Salla; Zid in an instance); a collaborator's request (DRS-STO-12, open, Shopify). An app's installation and the scopes granted (DR-EXT-5, varies; DRF-EXT-24, inferred: Shopify, Salla). The platform's support, with the merchant's approval (DRA-STO-9, open, Salla). The staff actions' log (DRA-STO-103, inferred: Salla, Zid; Shopify in an instance). Two paths the list doesn't name: BigCommerce's account-level credentials reach every store of the account (DRR-EXT-48, open), and Salla hides cash on delivery from a buyer blocked in other Salla stores (DRT-CUS-22, open) |
| By plan: API limits | The store's API rate limit is set by its plan (DRR-CFG-6, established: Shopify, Salla, BigCommerce); each app has its own quota or all share the store's (DRR-CFG-7, varies); the qualities DRQ-CFG-1 to DRQ-CFG-9 (Shopify, Salla, BigCommerce, WooCommerce) |

### Partly answered

| Need | What is missing |
| --- | --- |
| Erasure on request | Held for a buyer's data, not a store's: Shopify's privacy topics, including a shop's data to be erased (DRE-EXT-22, open), its erasure on the merchant's request (DRA-CUS-1, open) and what an erasure keeps (DRR-CUS-9, open); WooCommerce's exporters and erasers (DRA-CUS-5, DRT-CUS-20, open); Salla's feature names only (DRT-CUS-21, open). An app erases a customer's data under a scope (DRA-EXT-42, inferred: Shopify, Salla, Zid, BigCommerce), and an app must answer data requests (DRR-EXT-30, open, Shopify). What a developer keeps after uninstall: DRQ-EXT-24 (Shopify) |
| What happens to a store's data at each stage of its life | Only Salla's deletion, "Permanently delete your store and all its data" (DRS-STO-7's Salla cell, seen in an instance) |
| One store's load can't starve another | The rows hold per-store request limits (above) and that the platform may lower them for a time (DRQ-CFG-3, Shopify) or restrict access past them (DRQ-CFG-4, Salla). *A reading:* none states that the limits exist to protect other stores |
| Card data stays inside a certified boundary | Outside D1's rows: BigCommerce's DRQ-PAY-5 and DRQ-PAY-7 (on DR-PAY-1), its responsibility "only … while the payment is en route" and a separate payments server for raw card data. Nothing from Salla or Zid |
| By store: its home region | Not a domain row. The lens row for BigCommerce's operating model, "in an infrastructure region of its own" (`studies/class-model/domain/references.tsv`, inferred), cites `infrastructure_region`. WooCommerce's tenancy row: each site of a multisite network keeps its data in separate tables (inferred) |
| By market, read as the note says | The store's own selling regions: Shopify's customer privacy settings per country and region sold to (DRT-CUS-17, open). Data held in a country by its law is a product gap (PG-3), not a need here |

### Not answered, and why

| Need | Why not | Where it goes |
| --- | --- | --- |
| Stores grouped into cells, each in one region; each store's home region | No row on any platform. Shopify's pods are in its engineering writing (the fitness test, D1), not in a record. Not to be confused with DRR-MKS-11, the markets' backup region (open, Shopify), which is a selling region | S-08 (the filter keeps it on the model's path); the qualities pass for isolation |
| Kinds of data, each with where it may live and how long it is kept | No record. Retention appears for orders and draft orders only (DRQ-ORD-1 to DRQ-ORD-3, WooCommerce; DRQ-ORD-5, Shopify) | The qualities pass (retention, location) |
| Export at closing; moving a store between cells or regions; backup and restore; a legal request for data | No row on any platform | The qualities pass; no capture request names them |
| The qualities (isolation tests, a surge's effect, data lost on a cell's failure, deletion schedule, export time) | No row measures any of them | Each stays an assumption, as the fitness test marks it |

### Practice, not the class

- **Cells, and a home region per store,** are Shopify's engineering and BigCommerce's hosting region, not a record any platform's domain rows hold *(a reading)*. A WooCommerce store is apart by being its own installation (the tenancy row).
- **One store life from trial to deletion** is two tracks in the rows: the store's operating state (DR-STO-2) and the plan's subscription (DR-CFG-2). The platform moves the first; the store moves only whether its storefront is open (`variability.md`, V-STO-3, *a reading*).
- **Export at closing** is held on no platform.

### E3 and E4, recomputed

- **E3, shapes: partly.** It passes for the store (fields cited from Shopify, Salla, Zid and BigCommerce: DRF-STO-11, DRF-STO-13, DRF-STO-15, DRF-STO-16). The organization above the store is held on four platforms, but its fields on BigCommerce only (DRF-STO-34, DRF-STO-35): it fails as a shape. It fails for the cell, the region and the kinds of data: nothing is held in the rows, and no capture request names them.
- **E4, states: partly.** It passes for the store's life as states (DRS-STO-6 and DRS-STO-7, each three platforms; DRS-CFG-1, four), and partly for what happens to data at each state (Salla's deletion only). It fails for erasure (the one state, DRS-CUS-11, is Shopify's), for moving a store, and for backup and restore.

*A reading, for the decision side:* the rows confirm the fitness test's verdict of 31 October. D1 is decided from practice and Shopify's engineering writing, with each store's home region a value per store; the domain's records add the store, the layer above it and the named paths in, but nothing of isolation or placement.

## Decision 2. Identity and permissions: staff, customers, apps and partners

At `06fe4449`, 7 records meet D2's list: DR-CUS-1, DR-EXT-3, DR-EXT-5, DR-STO-1, DR-STO-3, DR-STO-4 and DR-STO-5. With their items, 441 rows: established 17, varies 47, inferred 82, disputed 7, open 288; and 12 qualities. 8 of the list's 26 capabilities meet no record: CM-AIA-004, CM-API-013, CM-B2B-002, CM-DVT-003, CM-PTN-001, CM-PTN-002, CM-PTN-010 and CM-TRU-004.

### Answered by the rows

| Need (fitness test, D2) | Rows, and their status |
| --- | --- |
| A membership in a store, with a role and its permissions | DR-STO-3, the staff member (established: Shopify, Salla, BigCommerce; Zid on a page, WooCommerce in an instance): whether active (DRF-STO-21, established), the owner's mark (DRF-STO-19, varies), the role (DRF-STO-22, inferred), the permissions (DRF-STO-23, inferred). DR-STO-4, the role (inferred): its permissions (DRF-STO-27, inferred), whether the platform's or the merchant's (DRF-STO-30, varies), the group a permission is listed under (DRF-STO-33, inferred). 115 permission rows, each an action on a named record (DRA-STO-*: open 63, inferred 35, varies 10, disputed 7) |
| Narrowed further | Salla's role restrictions (DRF-STO-28, open) and its limits on orders, products and the control panel (DRR-STO-26 to DRR-STO-29, open) |
| An app's grant of scopes per store, with its tokens | DR-EXT-5 (varies): the app installed (DRF-EXT-23, inferred), the scopes granted and requested (DRF-EXT-24, DRF-EXT-25, inferred), the access token (DRF-EXT-27, inferred: Salla, Zid, BigCommerce). The merchant grants the scopes asked (DRA-EXT-10, established: Shopify, Salla, Zid). Scopes authorized or changed (DRE-EXT-18, varies) |
| Buyers' accounts | DR-CUS-1 (inferred, all five): email (DRF-CUS-4, established), phone (DRF-CUS-5, established: Shopify, Salla, Zid), verified (DRF-CUS-6, varies), the account's state (DRF-CUS-7, varies), signed in (DRE-CUS-9, varies: Salla, Zid; Shopify absent) |
| The verification of the people and business behind a store | DR-STO-1 (varies): legal type (DRF-STO-1, varies), country (DRF-STO-2, inferred), registration (DRF-STO-3, inferred), the owner's identity number (DRF-STO-4, inferred: Salla, Zid), the status (DRF-STO-10, inferred). A condition of electronic payments (DRR-STO-1, established: Shopify, Salla, Zid, WooCommerce); requirements by the entity's type and country (DRR-STO-2, inferred); the verifiers (DRA-STO-4, established; DRA-STO-2, inferred) |
| An app's install and uninstall | Installed (DRE-EXT-23, varies: Salla, Zid; Shopify absent from its list), uninstalled (DRE-EXT-24, established: Shopify, Salla, Zid) |
| Permissions that depend on others | DRF-STO-31 (inferred: Shopify, Zid) |
| By plan: how many staff | DRR-STO-18 (varies: Shopify, Salla, Zid) |
| By market, read as the note says | The onboarding requirements set for the store's country inside the platform's verification (DRR-STO-2, inferred; `studies/class-model/country/reading.md`, section 2) |

### Partly answered

| Need | What is missing |
| --- | --- |
| A person, with one sign-in, who may work in many stores | Salla: the stores a user can sign in to (DRF-STO-24, open) and one email over the user's accounts (DRR-STO-34, open); BigCommerce: the account's users (DRF-STO-35, open); Shopify: the organization (DRA-STO-10, open). Zid: not stated |
| Groups | Shopify's user groups only (DRA-STO-106, DRR-STO-23, open) |
| A partner's access, requested and granted per store | DRA-STO-8 (varies), DRS-STO-12 (open, Shopify), DRA-STO-11 (open, Shopify). No field of the grant is held |
| Sign-up, invitation and acceptance, two steps | The signer-up is the owner (DRA-STO-7, open, Shopify); invitations (DRS-STO-10, DRS-STO-11, open, Shopify; buyers' DRS-CUS-3, DRS-CUS-4, open, Shopify). A second factor (DRF-STO-26, inferred: Salla, Zid; DRR-STO-19, varies: Shopify, Salla) |
| Sessions and tokens that expire or are revoked | The token's expiry (DRF-EXT-28, open, Salla) and DRQ-EXT-6 (Salla's token validity); reauthorizing an app (DRA-EXT-24, open, Salla); revoking staff tokens (DRA-STO-96, open, Shopify); signing out after 30 minutes idle (DRR-STO-20, open, Zid) |
| Transfer of ownership | Salla's event (DRE-STO-2, open) and Shopify's invitation to become owner (DRS-STO-11, open) |
| A change of scope, and uninstall with its data deletion | Scopes before and after (DRF-EXT-26, open, Shopify in a delivery); subscriptions deleted at uninstall (DRR-EXT-24, open, BigCommerce); what a developer keeps after uninstall (DRQ-EXT-24, Shopify) |
| Verification: submitted, pending, approved, rejected, expired | Salla's pending and its steps (DRS-STO-1, DRS-STO-2, open, in instances); Zid's status field (DRF-STO-10, inferred). No platform's rejected or expired |
| Permissions a plan restricts | Zid's (DRF-STO-32, open); creating roles by plan (DRR-STO-22, open, Salla); user groups by plan (DRR-STO-23, open, Shopify) |
| Least privilege | BigCommerce's guidance, "not … a requirement" (DRR-STO-31, DRR-EXT-47, open); Shopify's protected data approved "only as the minimum" (DRR-EXT-36, open) |
| The owner can't be removed | Shopify: one owner (DRR-STO-15, open); BigCommerce: owners stay in the Account Administrators group (DRR-STO-35, open) |
| By market: how buyers get their codes | Salla's countries a sign-in method's codes serve (DRT-CUS-6, open) and its markets' WhatsApp verification (DRT-MKS-9, open) |

### Not answered, and why

| Need | Why not | Where it goes |
| --- | --- | --- |
| Partners and their organizations | No record: CM-PTN-001, CM-PTN-002 and CM-PTN-010 meet none. Partners appear only as actors (DRA-EXT-26, inferred; DRR-EXT-44, open, Salla) | A decision pack from the held schemas (the fitness test, D2) |
| Business buyers with company roles | CM-B2B-002 meets no record; Shopify's companies appear only as a permission (DRA-STO-72, open) | The second stage, as the fitness test says |
| A partner's request for access, and its approval, as states | Shopify's only (DRS-STO-12) | The held Salla partner access (the fitness test, D2) |
| The qualities: a removed role stops within a minute; every operation checked; audit kept a year | No row measures them. The audit log exists (DRA-STO-103), its retention isn't held | The qualities pass (identity, audit) |
| Dates in a calendar | No row holds the Hijri field the fitness test found held | Read into the verification record's fields when S-07's values are taken |

### Practice, not the class

- **Least privilege** is stated as guidance, by BigCommerce, and as a minimum for protected data, by Shopify; no platform states it as a rule of its permissions *(a reading)*.
- **A membership as a record apart from the person** is held only where an account or organization sits above stores (Shopify, BigCommerce). Salla holds the user's stores on the user; Zid states neither (V-STO-1).
- **Groups of staff** are Shopify's alone in the rows.

### E3 and E4, recomputed

- **E3, shapes: partly.** It passes for the staff member (DRF-STO-19, DRF-STO-21: Shopify, Salla, Zid), the role and its permissions (DRF-STO-27, DRF-STO-31, DRF-STO-33), the app's grant (DRF-EXT-24, DRF-EXT-25, DRF-EXT-27), the buyer's account (DRF-CUS-4, DRF-CUS-5, DRF-CUS-7) and the verification (DRF-STO-1 to DRF-STO-4, DRF-STO-10). It fails for the person across stores (BigCommerce's fields only), a partner's access (no field), partners and their organizations, and business buyers (no record). The fitness test of 31 October failed D2 here, "names only"; the identity records now have shapes.
- **E4, states: partly.** It passes for an app's install and uninstall (DRE-EXT-23, DRE-EXT-24, DRE-EXT-18: Shopify, Salla, Zid). It is partly met for verification (states from Salla, the status from Salla and Zid), the transfer of ownership (Salla's event, Shopify's state) and the staff member's state (DRF-STO-21, established, as a field; DRS-STO-13 to DRS-STO-16 one platform each). It fails for invitations, sessions and tokens, and a partner's request.

## Decision 3. Money records and currency

At `06fe4449`, money's eleven records as this section first read them at `622bbd2f` (DR-EXT-1 to DR-EXT-3, DR-MKS-1, DR-ORD-1, DR-PAY-1 to DR-PAY-5, DR-STO-1): 571 rows with a computed status (11 records and 560 items): established 61, varies 94, inferred 71, disputed 5, open 339, absent 1; and 26 qualities. At `622bbd2f` they were 407 rows, established 73. Since then four more records meet D3's capability list: DR-MKS-2, DR-ORD-2 (the line item), DR-ORD-6 (the return) and DR-ORD-8 (the invoice or credit note). The fifteen together: 681 rows (established 64, varies 113, inferred 75, disputed 5, open 423, absent 1), 29 qualities. 15 of the list's 35 capabilities meet no record, among them store credit and gift cards (CM-LOY-001, CM-LOY-002), tax (CM-TAX-001, CM-TAX-005, CM-TAX-007, CM-TAX-008) and Sharrwah's own plans' records (CM-PLN-004 to CM-PLN-007).

### Answered by the rows

| Need (fitness test, D3) | Rows, and their status |
| --- | --- |
| An amount with its currency (as the note re-rules it: its ISO 4217 code) | DRF-PAY-49, the amount's value (established); DRF-PAY-50, the currency carried with it (established); DRF-PAY-51, ISO 4217 codes on all five platforms (established). **The list's "smallest unit" is practice, not the class:** the platforms keep decimal values (DRF-PAY-49's cells) |
| The order's money, in the buyer's and the store's currency, with the rate | Established: DRF-ORD-1, total; DRF-ORD-5, tax; DRF-ORD-6, discounts; DRF-ORD-10, the refunds on the order; DRF-ORD-12, the currency the order was placed in. Varies: DRF-ORD-3, subtotal; DRF-ORD-7, fees; DRF-ORD-8, received; DRF-ORD-9, outstanding; DRF-ORD-13, the store's currency on the order (WooCommerce absent from its list); DRF-ORD-14, the rate (Salla and Zid; Shopify's `Order.exchangeRate` and WooCommerce absent from their lists). Disputed: DRF-ORD-4, shipping. The lines now read: DR-ORD-2 (inferred), with the line's tax (DRF-ORD-65, established), unit price and total (DRF-ORD-62, DRF-ORD-63, varies) and discount (DRF-ORD-64, varies) |
| Payment records, with their provider and state | DRF-PAY-1, amount, and DRF-PAY-4, status (each inferred: Shopify, Salla, Zid); DRF-PAY-9, provider (established). DRF-PAY-3, the kind (authorization, capture, sale, void, refund): inferred only (Shopify, Zid) |
| The balance held for the merchant, and the fee | DRF-PAY-17, the balance (established, four platforms); DRR-PAY-8, payments go to it first (established); DRF-PAY-39, the processing fee (inferred), and DRR-PAY-40, deducted before the balance (established); DRR-PAY-60, a processor, not the platform, settles the funds (established) |
| The order's payment state, as a lifecycle | States: DRS-ORD-1 awaiting payment (established), DRS-ORD-4 paid and DRS-ORD-6 refunded (each inferred). The order's payment status field: DRF-ORD-19 (varies). What moves it: DRE-EXT-2, the payment event (varies); DRR-ORD-1, marking paid and its preconditions (open, Shopify); DRR-ORD-2, paid in full when received reaches the total (open, Shopify); DRR-ORD-6, a manual method starts not yet paid (varies). *A reading:* the common lifecycle is awaiting payment, then paid, then refunded, assembled from these rows |
| A bank transfer, from the order to its confirmation | DRR-PAY-12, paid into the merchant's own account (established); DRF-ORD-26, the account (varies); DRF-ORD-27, the receipt (inferred); then marking paid (DRR-ORD-1, DRR-ORD-6) |
| Instalments, which the provider pays | DRR-PAY-13, collected and paid by the provider, outside the balance (established); DRR-PAY-69, paid in full with the platform's payouts (established, Shopify and BigCommerce). *A reading:* this is a variation point, not a contradiction |
| A refund, back to its method | DRR-PAY-1, what happens to a refund the balance can't cover (varies since 15 December: Salla and Zid require the balance, Shopify debits the bank and holds a refund pending past its limit, DRS-PAY-29); DRR-PAY-4 (Zid), DRR-PAY-5 (Salla) and DRR-PAY-7 (WooCommerce), how it returns (each open, one platform) |
| By the store's country, and by store | DRR-PAY-65, payout timing by country (established); DRR-PAY-76, the fee by country, currency and method (established); DRR-EXT-6, gateways by country (established); DRT-PAY-9, the store's default currency (established) |

### Partly answered

| Need | What is missing |
| --- | --- |
| The payout's lifecycle | DRS-PAY-17, DRS-PAY-19, DRS-PAY-20 and DRS-PAY-28 are Shopify's alone (open); DRS-PAY-18, paid, is inferred (Shopify, WooCommerce). No platform's event list has a payout topic (DRE-EXT-8, absent) |
| Refunds and returns as records | DRF-PAY-2, DRF-PAY-13 and DRF-PAY-14 (each varies: Shopify and WooCommerce; Salla absent from its list). Zid holds a refund status on the transaction (DRF-PAY-70, open). The return (DR-ORD-6, varies): its order and shipment back (DRF-ORD-533, DRF-ORD-538, varies: Shopify, Salla, Zid) and status (DRF-ORD-537, varies: Shopify, Zid); its states are Shopify's (DRS-ORD-527 to DRS-ORD-531, open) |
| App charges | DRF-PAY-47 and DRS-PAY-22, the subscription's status: inferred |
| Currencies' decimals and rounding | DRF-PAY-55, cash rounding (open, Shopify); DRT-PAY-13, decimals shown (open, WooCommerce). *A reading:* each currency's decimals are ISO 4217's, a standard, not a platform's choice |
| The invoice and the credit note | DR-ORD-8 (varies: Salla and Zid; Shopify, WooCommerce and BigCommerce hold none in the rows): the order, the number and the lines (DRF-ORD-95, DRF-ORD-96, DRF-ORD-105, each open, cited from Salla and Zid); Zid's credit notes on the order (DRF-ORD-11, open) and the invoice they amend (DRF-ORD-97, open). Created at the order's completion (DRR-ORD-31, open, Salla); Salla's invoice event (DRE-EXT-13, open). No state of an invoice is held, and its submission to an authority is S-05's |
| Money is never changed in place | Zid: the original invoice stays unchanged, its notes linked to it (DRR-ORD-33, open); refunds are records on the order (DRF-ORD-10, established). *A reading* (V-ORD-6): this is the practice the list names, held at Zid |
| Totals equal their lines, rounded by a stated rule | The lines are read (above). No platform's rounding rule is held as a row |

### Not answered, and why

| Need | Why not | Where it goes |
| --- | --- | --- |
| Cash on delivery, from the order to the courier's settlement | The order's run has read it. Its rules are held (DRR-PAY-9, established; DRR-PAY-10 and DRR-PAY-11, open; DRR-PAY-25, varies; DRR-PAY-42, inferred; DRR-ORD-15 and DRR-ORD-35, open, Salla), and its fields: Salla's balance (DRF-PAY-60), the shipment's amount and how it is paid (DRF-ORD-528, DRF-ORD-529, open, Salla), Zid's confirmation (DRF-ORD-56, open), the carrier's and the zone's offer (DRF-ORD-569, DRF-ORD-556, DRF-ORD-557, open). No platform states a state of the collection, the remittance or the settlement (V-ORD-5) | Left to the decision side, from no evidence (V-ORD-5, *a reading*) |
| Store credit and gift cards | No record: CM-LOY-001 and CM-LOY-002 meet none. They appear only as an app's or staff's action and an event: DRA-EXT-8 (varies: Shopify's store credit and gift cards, Salla's and Zid's customer wallet), DRE-EXT-12 (varies, Salla), DRA-STO-122 (disputed, Shopify), DRA-STO-72 (open, Shopify) | Reported at GM as not read |
| The qualities: paid equals the sum of successful transactions; each payment event takes effect once; invoice numbers without gaps | DRR-ORD-2 holds the first for Shopify. The event qualities are DR-EXT-1's (DRQ-EXT-7 to DRQ-EXT-9). No platform states gapless numbering; Shopify's order number "is not guaranteed to be consecutive" (DRR-ORD-10, open) | The qualities pass |

### The statuses that changed since `622bbd2f`

| Row | At `622bbd2f` | At `06fe4449` | Why, from the row |
| --- | --- | --- | --- |
| DRF-ORD-8, received | established | varies | WooCommerce's `amount_received` absent from its complete list |
| DRF-ORD-13, the store's currency on the order | established | varies | WooCommerce absent from its complete list |
| DRF-ORD-14, the rate | established | varies | Shopify's `Order.exchangeRate` and WooCommerce absent from their complete lists (APG-15) |
| DRF-PAY-1, the transaction's amount | established | inferred | its basis is now `role: shopify, salla, zid`, where it was `declared meaning: shopify, salla` |
| DRF-PAY-4, the transaction's status | established | inferred | the same |
| DRF-PAY-39, the processing fee | established | inferred | its basis is now `role` for all four holders |
| DRS-ORD-4, paid | established | inferred | its basis is now `role` for Shopify, Salla, Zid and WooCommerce |
| DRS-ORD-6, refunded | established | inferred | its basis is now `role` for Shopify, Zid and WooCommerce |
| DRF-PAY-2, DRF-PAY-13, DRF-PAY-14, the refund's amount, lines and shipping | established (not quoted here then) | varies | Salla absent from its complete list |

Every other status this section quotes is as it was.

### E3 and E4, recomputed

- **E3, shapes: partly.** It passes for the transaction, the balance, the fee, the amount and its currency, the order's money and, since `622bbd2f`, the order's lines (DR-ORD-2: Shopify, Salla, Zid, WooCommerce), the return (DR-ORD-6) and the invoice (DR-ORD-8: Salla and Zid). It passes partly for the refund (no Salla or Zid field cited) and the payout (DRF-PAY-30, DRF-PAY-33, DRF-PAY-35: Salla and Zid in instances). Store credit and gift cards have no record.
- **E4, states: partly.** It passes for the order's payment and the transaction (DRS-PAY-2, DRS-PAY-3: Shopify, Salla). It passes partly for the payout, the refund, the return and app charges. It fails for cash on delivery, which no platform states (V-ORD-5), and for the invoice, which holds no state; its submission is S-05's.
- **What changed:** the statuses change no verdict, because E3 and E4 count citations, and every row that moved is still cited from the same platforms. The rows that landed since `622bbd2f` move two items: the invoice's fields now pass E3, and cash on delivery fails E4 for a new reason, read and not stated rather than not yet read.

*A reading, for the decision side:* money's rows serve the core of decision 3. The order's payment lifecycle, the transaction, the balance and the bank transfer can be assembled from what is held. Fewer of those rows are established than at `622bbd2f`: the transaction's amount and status, the fee, and the order's paid and refunded states are now inferred, joined by role, and the order's rate is held by Salla and Zid, not Shopify (APG-15).

## Decision 4. Markets and the seller's country

At `06fe4449`, 9 records meet D4's list: DR-CFG-3, DR-CUS-1, DR-MKS-1, DR-MKS-3, DR-ORD-1, DR-ORD-9, DR-PAY-1, DR-STO-1 and DR-STO-2. With their items, 489 rows: established 30, varies 82, inferred 43, disputed 4, open 330; and 14 qualities. 10 of the list's 22 capabilities meet no record: CM-ACC-002, CM-CNT-008, CM-CUS-009, CM-MKS-002, CM-PAY-001, CM-PAY-017, CM-SRF-003, CM-TAX-003, CM-TRU-009 and CM-TRU-010.

### Answered by the rows

| Need (fitness test, D4) | Rows, and their status |
| --- | --- |
| The business entity: its country, its legal form, its registrations | DR-STO-1 (varies): country (DRF-STO-2, inferred: Shopify, Salla), legal type (DRF-STO-1, varies: Shopify, Salla, Zid in instances), commercial registration (DRF-STO-3, inferred: Salla, Zid), Shopify's government identifiers (DRF-STO-38, open). Salla's freelance document for Saudi individuals (DRR-STO-7, open) |
| One per store, with more allowed | The store's entities (DRF-STO-12, varies: Shopify, Zid); Shopify's primary entity and others for legal presence elsewhere (DRF-STO-8, DRR-STO-8, open), several in one store (DRT-STO-1, open). The others hold the store's country as one value or setting (the country reading, "What all five share") |
| The contracting company, a table by region | DRF-STO-9, the platform's contracting entity by the merchant's country (inferred: Shopify, BigCommerce) |
| Markets as sets of conditions | DR-MKS-1 (inferred: Shopify, Salla; Zid and BigCommerce on pages): its countries, regions or cities (DRF-MKS-1, varies), its status (DRF-MKS-3, varies), active and draft (DRS-MKS-1, varies; DRS-MKS-2, inferred) |
| The store's default market | DRF-MKS-4 (varies: Shopify, Salla, Zid; WooCommerce absent) |
| Reference data: addresses, cities, languages, currencies | The order's shipping address (DRF-ORD-36, established); the customer's city (DRF-CUS-3, established: Salla, Zid); outside D4's rows, the store's languages (DRT-CFG-6, established) and currencies (DRT-PAY-8, established); the market's languages and currency (DRT-MKS-22, DRT-MKS-2, varies) |
| By the store's country: the services open to it and the onboarding requirements | Gateways offered by the merchant's country (DRR-EXT-6, established: Zid, BigCommerce; DRR-EXT-16, inferred); payout timing and the fee by country (DRR-PAY-65, DRR-PAY-76, established); verification by the entity's type and country (DRR-STO-2, inferred) |
| By plan: how many markets | Selling through several markets, by plan (DRT-MKS-14, varies: Shopify, Salla, BigCommerce; Zid in an instance); how many (DRR-MKS-10, varies: Salla, Zid) |

### Partly answered

| Need | What is missing |
| --- | --- |
| Markets that nest, and conditions beyond places | Shopify's alone: other conditions (DRF-MKS-2), parent and child (DRF-MKS-6), matching (DRR-MKS-6), inheriting a parent's shipping (DRR-MKS-14), each open. Salla's market is a country, a region or a city (DRR-MKS-9, open) |
| The buyer's market, matched from their context | Shopify's conditions (DRR-MKS-6, open); Salla's chosen or set from the IP address (DRT-MKS-10, DRA-MKS-2, open) and restricted to the buyer's country (DRT-MKS-11, open); WooCommerce's default location (DRT-MKS-17, open); the currency shown follows the buyer's location (DRR-PAY-50, established: Salla, Zid) |
| A seller's move to another country | Shopify: financial services deactivated before the entity changes (DRR-STO-12, open); Zid: the wallet zeroed first (DRR-CFG-3, open). BigCommerce's and WooCommerce's silent save, and Salla's silence, are in the country reading, not in rows |
| A platform-run service opening in a country | Held as lists: Salla's feature countries (DRF-CFG-10, open) and the gateway lists by country (DRR-EXT-6). The change of a list is in the country reading (`country/evidence.tsv` L33 to L35), not in rows |
| The countries served | DRR-CFG-11 (disputed: Shopify, Salla, Zid, BigCommerce; its meanings conflict, serving a list or refusing one) |
| Tax registrations | Salla holds a tax number on the market's tax profile (DRF-MKS-8, open), not on the entity |

### Not answered, and why

| Need | Why not | Where it goes |
| --- | --- | --- |
| Sign-up with a country | No row. Held in S-02's statements from H-007 (Shopify) and H-002 (Salla), both done (`handoffs/README.md`) | Read from those statements into DR-STO-1 if a decision needs it |
| Districts and address forms per country | No row. Held in the evidence (the fitness test, D4: BigCommerce's `standard-formats`, WooCommerce's `countries-states`, Salla's `dashboard-countries`) | Each country's data, the platform's |
| The quality: a new market set up by settings and slot fillers, with no change to the core | No row measures it | Section 5's scenario |

### Practice, not the class

- **"Every rule keyed on the seller's country reads the business entity's country, through one interface"** is S-02's E2, an engineering ruling. The rows key on different countries: Shopify's entity (DRR-MKS-1, DRR-STO-13, open), BigCommerce's default country, WooCommerce's per-user business location, Salla's and Zid's store country (the country reading, "Where they differ"). *A reading:* the one entry point is a design choice over a class that keys on several.
- **A move to another country adds an entity** is Shopify's shape (DRR-STO-12), which S-02's D2 takes.
- **Markets as typed sets that nest** are Shopify's shape; the others' markets are made of places (DRF-MKS-1).

### E3 and E4, recomputed

- **E3, shapes: partly.** It passes for the business entity (DRF-STO-1 to DRF-STO-3: Shopify, Salla, Zid) and the market with its default (DRF-MKS-1, DRF-MKS-3, DRF-MKS-4: Shopify, Salla, Zid). It passes partly for the contracting company (Shopify and BigCommerce; Salla's and Zid's single companies are in their terms, not in rows), the countries served (a rule, disputed) and the reference data (addresses and cities held; address forms not in rows). The fitness test of 31 October passed D4 here through S-02's register; on the domain's rows it is partly.
- **E4, states: partly.** No flow on the list has states on two platforms. The move to another country is held as Shopify's and Zid's preconditions, and a service's opening as lists: each partly. Sign-up with a country fails in the rows, though H-007 and H-002 hold it in S-02's statements.

## Decision 5. Events and extension points

At `06fe4449`, 13 records meet D5's list: DR-CFG-2, DR-CNT-1, DR-CNT-2, DR-EXT-1 to DR-EXT-5, DR-ORD-2, DR-ORD-3, DR-ORD-9, DR-ORD-10 and DR-PAY-4. With their items, 494 rows: established 40, varies 95, inferred 64, disputed 3, open 291, absent 1; and 42 qualities. 11 of the list's 34 capabilities meet no record: CM-ANL-007, CM-API-007, CM-APP-006 to CM-APP-008, CM-AUT-001, CM-NTF-004, CM-OPS-007, CM-SFR-004, CM-SFR-012 and CM-TAX-004. Across all records, `events.tsv` holds 227 events, each a transition of a named record with each platform's topic: 57 are cited from two or more platforms, 50 of them with Salla or Zid (established 11, varies 49, inferred 3, disputed 5, open 158, absent 1).

### Answered by the rows

| Need (fitness test, D5) | Rows, and their status |
| --- | --- |
| An event: its topic and its record | `events.tsv`, above; the event a delivery names and the store it is about (DRF-EXT-21, DRF-EXT-22, inferred: Salla, BigCommerce) |
| Its version | The version that shapes a delivery (DRF-EXT-17, varies: Shopify, Salla, WooCommerce); how it is set (DRR-EXT-27, varies); versions released and retired (DRQ-EXT-20 to DRQ-EXT-23: Shopify, Salla, WooCommerce) |
| A subscription per store, with conditions | DRX-EXT-10, told of events at a URL (established, all five); the event and the destination (DRF-EXT-11, DRF-EXT-12, established: Shopify, Salla, WooCommerce; Zid on a page); the condition (DRF-EXT-18, varies: Shopify, Salla, Zid); who registered it (DRF-EXT-19, varies); set up by the merchant (DRA-EXT-21, inferred) or declared in the app's configuration (DRX-EXT-11, inferred) |
| Delivery and retry, and shutting off after failure | Active (DRS-EXT-6, varies), stopped by a person (DRS-EXT-7, varies), suspended after failures (DRS-EXT-8, varies: Zid, WooCommerce, BigCommerce); failing deliveries reported (DRE-EXT-21, varies); the failed count (DRF-EXT-15, varies). The terms: DRQ-EXT-12 and DRQ-EXT-13 (Zid), DRQ-EXT-16 (WooCommerce), DRQ-EXT-9 and DRQ-EXT-29 (BigCommerce), DRQ-EXT-18 (Salla) |
| Signed | The secret or credential a delivery is verified with (DRF-EXT-16, varies: Salla, Zid, WooCommerce); DRQ-EXT-1, DRQ-EXT-7, DRQ-EXT-8, DRQ-EXT-14 (Salla, Shopify, WooCommerce, Zid) |
| App installations and grants | As decision 2 (DR-EXT-5, varies) |
| App screens in the admin | DRX-EXT-14, the app's page in the merchant's admin (established: Shopify, Salla, Zid) |
| The payments slot | DR-EXT-2 (varies): the provider's identifier (DRF-EXT-1, varies), the merchant's account there (DRF-EXT-2, varies), whether it can take payments (DRF-EXT-4, varies), the platform's reference (DRF-EXT-5, inferred); the platform asks, the provider reports, refunds, captures and voids (DRX-EXT-1, inferred; DRX-EXT-2, established; DRX-EXT-3, inferred); resolved, rejected and pending (DRS-EXT-1 to DRS-EXT-3, inferred: Shopify, Zid) |
| The couriers' slot | DR-ORD-10 (varies): a carrier's service quotes rates (DRX-ORD-506, established: Shopify, WooCommerce, BigCommerce); a shipping app integrates a carrier (DRX-ORD-507, established: Salla, Zid); the store's carrier priority (DRT-ORD-532, established: Salla, Zid); a carrier's services, prices and durations (DRF-ORD-568, open: Shopify, Salla, Zid) and its cash on delivery (DRF-ORD-569, open: Salla, Zid) |
| An app sees only what it was granted | The merchant grants the scopes asked (DRA-EXT-10, established); a topic needs its scope (DRR-EXT-25, open, Shopify); what the authorization protects (DRQ-EXT-26, Salla) |
| By the store's country: which providers | DRR-EXT-6 (established), DRR-EXT-16 (inferred) |
| By plan: limits, and which extensions | DRR-CFG-6 (established); gateways by plan (DRT-EXT-1, inferred: Salla, Zid); custom apps by plan (DRT-EXT-6, varies); webhooks by plan (DRT-EXT-5, open, Salla) |

### Partly answered

| Need | What is missing |
| --- | --- |
| An id to drop duplicates | Shopify's `X-Shopify-Webhook-Id` (DRQ-EXT-7) and WooCommerce's delivery id (DRQ-EXT-15), qualities only |
| A delivery attempt as a record | Held only as fields on the subscription (DRF-EXT-13 to DRF-EXT-15: Zid, WooCommerce) and Salla's failed-delivery log (DRQ-EXT-18) |
| Functions the platform calls and waits on | Shopify's: payment methods (DRX-EXT-6, varies: Shopify, WooCommerce), checkout validation (DRX-ORD-3), fulfilment (DRX-ORD-501, DRX-ORD-502), delivery (DRX-ORD-504, varies: Shopify, BigCommerce), discounts (DRX-MKT-1, DRX-MKT-2, DRX-MKT-5), each open unless stated. Salla's one: an app changes a shipment before it is created (DRX-ORD-503, open) |
| App screens in the checkout, the storefront and buyers' accounts | BigCommerce's checkout step (DRX-ORD-7, open), Zid's script (DRX-EXT-15, open), Shopify's theme block and customer API (DRX-CNT-3, DRX-CUS-4, open) |
| The identity checks' slot | A government identity service verifies the owner (DRA-STO-2, inferred: Salla, Zid); the request in the provider's name (DRA-STO-3, open, Zid). No field of the contract |
| The messages' slot | Salla: an app sends the one-time code (DRX-CUS-1, open), from an SMS provider in the app store (DRR-CUS-6, open). CM-NTF-004 meets no record |
| A call to a provider, its time limit and its fallback | Shopify's: the session's expiry (DRF-EXT-10, open), its retries (DRQ-EXT-10, DRQ-EXT-11), a finalized session stays finalized (DRR-EXT-1, DRR-EXT-2, open), the wind-down (DRR-EXT-13, open); Zid's error codes (DRR-EXT-7, open). A courier's fallback: Salla assigns by the store's priority (DRR-ORD-517, open); no row holds a move to the next courier on failure |
| An app's uninstall with its privacy requests | Shopify's privacy topics (DRE-EXT-22, open) and duty to answer (DRR-EXT-30, open); BigCommerce deletes an app's subscriptions (DRR-EXT-24, open) |

### Not answered, and why

| Need | Why not | Where it goes |
| --- | --- | --- |
| When an event happened | No row | A decision pack from the held payloads (the fitness test, D5) |
| The tax and e-invoicing slot; the maps slot | No record: CM-TAX-004 meets none; an app reads VAT settings (DRA-EXT-50, inferred) | S-05 for e-invoicing's states, on the model's path |
| A function's time and size budget | No row | A decision pack (shopify.dev, held) |
| Delivered at least once; possibly out of order | No row states either. "Ordering: stated by none" (V-EXT-1) | Left as the fitness test's practice; consumers rely on the record's state (V-EXT-1, *a reading*) |
| A provider's failure never loses an order; 95% of events within 5 seconds; an hour's outage | No row measures them | Each stays an assumption |

### Practice, not the class

- **"Retries for at least 48 hours"** is BigCommerce's (DRQ-EXT-29). Zid retries three times, after 1, 5 and 15 minutes, and discards pending events once a webhook is broken (DRQ-EXT-12, DRQ-EXT-13); WooCommerce disables after more than 5 failures (DRQ-EXT-16). The class's retry terms vary, and each platform fixes its own (V-EXT-1).
- **Delivery at least once, possibly out of order,** is stated by no platform in the rows *(a reading)*.
- **Functions the platform waits on** are Shopify's shape in the rows, with one point of Salla's; the fitness test's "Salla's App Functions" have one row here (DRX-ORD-503).

### E3 and E4, recomputed

- **E3, shapes: partly.** It passes for the subscription (DRF-EXT-11, DRF-EXT-12, DRF-EXT-18), the app's grant, the event's topic and version, the payments slot (DRF-EXT-1, DRF-EXT-2, DRF-EXT-4, DRF-EXT-5: Shopify, Salla, Zid, WooCommerce) and the couriers' slot (DRF-ORD-566, DRF-ORD-568 to DRF-ORD-570: Shopify, Salla, Zid; each open). It passes partly for the event's duplicate id, the delivery attempt, the extension points and the identity slot. It fails for the tax, e-invoicing, messages and maps slots: no record. The fitness test of 31 October failed D5 here, "names only".
- **E4, states: partly.** It passes for delivery and shutting off after failure (DRS-EXT-6, DRS-EXT-8: Zid, WooCommerce, BigCommerce; DRS-EXT-7: Salla, WooCommerce) and for an app's install and uninstall (DRE-EXT-23, DRE-EXT-24). It passes partly for a call to a provider: the payment session's states pass (DRS-EXT-1 to DRS-EXT-3: Shopify, Zid), its time limit and fallback are Shopify's alone, and a courier's fallback is not held. The fitness test of 31 October failed D5 here on delivery attempts; their states now pass.

## Decision 6. Configuration: a setting held for a store, varied by its selling regions and limited per plan

At `06fe4449`, 11 records meet D6's list: DR-CFG-1 to DR-CFG-3, DR-CNT-1, DR-CNT-2, DR-EXT-4, DR-EXT-5, DR-MKS-1, DR-ORD-1, DR-PAY-4 and DR-STO-2. With their items, 544 rows: established 40, varies 108, inferred 63, disputed 7, open 326; and 32 qualities. 6 of the list's 18 capabilities meet no record: CM-CHK-003, CM-DVT-006, CM-MIG-006, CM-MKS-002, CM-ONB-004 and CM-SFR-015. Across all records, `settings.tsv` holds 161 settings, each with its scope (store 134, market 13, plan 14) and, for 29, its plan gate: 39 are cited from two or more platforms, 34 of them with Salla or Zid (established 14, varies 9, inferred 6, open 132).

### Answered by the rows

| Need (fitness test, D6) | Rows, and their status |
| --- | --- |
| Each setting, with its key and its levels | DR-CFG-1 (varies): each platform keeps its settings in its own shape (V-CFG-1). Its group or namespace (DRF-CFG-1, open: Zid, WooCommerce); the levels held: the store (every setting), a market at Salla (DRT-MKS-8, open) and a channel at BigCommerce, whose settings override the store's defaults (DRR-CFG-2, open) |
| Entitlements per store, from its plan | The limits and switches the plan sets (DRF-CFG-7, varies: Shopify, Salla, Zid); the store's current plan (DRF-CFG-3, open, held by Shopify, Salla, Zid and BigCommerce); the plan's price by term (DRF-CFG-4, inferred). What a plan bounds: API rate (DRR-CFG-6, established), staff (DRR-STO-18, varies), markets (DRT-MKS-14, varies), locations (DRR-CFG-10, open) |
| Trials | On a free trial (DRS-CFG-1, established: Shopify, Salla, Zid, BigCommerce) |
| Feature switches | Whether a feature is on (DRF-CFG-8, open, held by all five); the plans it is on (DRF-CFG-9, inferred); turning optional features on or off (DRT-CFG-5, varies); not released or experimental (DRS-CFG-5, varies) |
| App settings and custom data | The app's settings per store (DRF-EXT-31, inferred: Salla, Zid; DRX-EXT-13, inferred); the custom field (DR-CNT-1, varies: all five) |
| By plan: entitlements; by store: its own values | Above; a setting is the store's by definition (V-CFG-1) |
| By market, read as the note says | The store's selling regions: the market's currency, shipping and languages (DRT-MKS-2, DRT-MKS-7, DRT-MKS-22, varies). Per-country data the platform keeps: a feature's countries (DRF-CFG-10, open, Salla) |

### Partly answered

| Need | What is missing |
| --- | --- |
| A setting's level for a group of customers | Salla's default customer group, whose payment and shipping methods alone can change (DRR-CUS-12, open); price lists by customer group (DRR-MKS-17, varies: Shopify, BigCommerce) |
| One value or a set, and how values resolve | A channel's settings override the store's (DRR-CFG-2, open, BigCommerce); a market inherits its parent's shipping (DRR-MKS-14, open, Shopify); what a market sets apart from the store (DRR-MKS-8, varies); a market's sign-in options or the store's defaults that every market inherits (DRT-MKS-8, open, Salla). No row holds how sets combine, or a limit applied after values resolve |
| Staged rollouts | Shopify's rollouts permission only (DRA-STO-77, open) |
| A change, its audit, and how it spreads | A setting's change: BigCommerce's (DRE-CFG-1 to DRE-CFG-3, open); Shopify's shop update is on the store (DRE-STO-1, open). The staff actions' log (DRA-STO-103, inferred). How a change spreads: no row |
| A change of plan, and a downgrade below what the store uses | BigCommerce's change of plan (DRS-CFG-6, open); a carrier service deactivated on a plan that no longer meets its requirements (DRR-ORD-519, open, Shopify); an upgrade past a sales ceiling (DRR-CFG-8, open, BigCommerce). The subscription's paused, suspended and expired (DRS-CFG-2 to DRS-CFG-4, open) |
| Add-ons and exceptions | An app add-on renewed by its partner (DRA-PAY-10, open, Salla); a rate plan with no request limit for some clients (DRQ-CFG-7, BigCommerce) |
| Custom record types | DR-CNT-2 (varies): Shopify's alone, WooCommerce absent from its list |

### Not answered, and why

| Need | Why not | Where it goes |
| --- | --- | --- |
| When each setting is fixed, its default, and who may change it | No platform states a setting's binding time; defaults are not a column. Who may change one is a staff permission (STO's rows, V-CFG-1) | Engineering, as it designs (the fitness test, D6) |
| Export and import of a configuration; a staging copy | No row: CM-MIG-006 and CM-DVT-006 meet no record | The second stage, as the fitness test says |
| The qualities: a change reaches every read within 30 seconds; each resolution tested; an entitlement changed with no release | No row measures them | Each stays an assumption |

### Practice, not the class

- **A setting declared once, with its levels and its binding time,** is the list's design; the class keeps settings in five shapes and states no binding time (V-CFG-1) *(a reading)*.
- **Sets that combine across markets, and limits after resolution,** are S-02's E1, an engineering ruling; no platform's row states them.
- **Configuration export and staging copies** are held on no platform.

### E3 and E4, recomputed

- **E3, shapes: partly.** It passes for the plan and its limits (DRF-CFG-3 to DRF-CFG-7: Shopify, Salla, Zid, BigCommerce), the feature (DRF-CFG-8, DRF-CFG-9), the app's settings (DRF-EXT-31) and the custom field (DR-CNT-1: 6 of its 13 fields cited from two or more platforms). It passes partly for the setting itself: one field of DR-CFG-1, and 39 of 161 settings, are cited from two or more platforms. It fails for custom record types (Shopify's alone). The fitness test of 31 October passed D6 for plan limits; that stands.
- **E4, states: partly.** It passes for the subscription's trial (DRS-CFG-1, four platforms) and paused (DRS-CFG-2: Shopify, Salla). It passes partly for a change of plan (BigCommerce's state, Shopify's downgrade rule) and a setting's change (BigCommerce's events; Shopify's on the store). It fails for export, import and staging.

## Across the six

| Decision | E3, shapes | E4, states | What would close a "partly" or a "fails" |
| --- | --- | --- | --- |
| 1. Stores kept apart, where data lives | partly | partly | E3: the cell, the region and the kinds of data, which no row holds and no capture request names; the organization's fields beyond BigCommerce's. E4: erasure, moving a store, backup and restore. The qualities pass (isolation, location, retention) and S-08; the fitness test's verdict, from practice and Shopify's engineering writing, stands |
| 2. Identity and permissions | partly | partly | E3: partners and their organizations, business buyers, a partner's access, the person across stores. E4: invitations, sessions and tokens, a partner's request, verification's states beyond Salla's. A decision pack from the held schemas, and Salla's partner access |
| 3. Money records and currency | partly | partly | E3: the refund's fields from Salla or Zid, the payout's beyond instances, store credit and gift cards. E4: the payout, the refund and the return beyond Shopify; the invoice's states (S-05); cash on delivery's, which no platform states (V-ORD-5) |
| 4. Markets and the seller's country | partly | partly | E3: the contracting company beyond Shopify and BigCommerce, the countries served (disputed), address forms. E4: the move to another country and a service's opening as states; sign-up with a country, held in S-02's statements (H-007, H-002), read into the rows |
| 5. Events and extension points | partly | partly | E3: the tax, e-invoicing, messages and maps slots; the duplicate id and a delivery attempt as fields; functions beyond Shopify's. E4: a provider call's time limit and fallback beyond Shopify, a courier's fallback. S-05 for e-invoicing; a decision pack from the held payloads |
| 6. Configuration | partly | partly | E3: the setting's own fields and levels, custom record types. E4: a change of plan and of a setting on two platforms; export, import and staging |

*A reading:* no decision passes E3 or E4 whole, and none fails whole. Against the fitness test of 31 October, E3 moves from failing to partly for D2, D3 and D5, and E4 from failing to partly for D2, D3 and D5. What stays open is mostly what no platform's rows hold: D1's placement and isolation, cash on delivery's and the invoice's states, the slots no record reaches, and the qualities. Where no platform states a flow, a subject can't find it in the class either; the rows leave it to the decision side, as V-ORD-5 says of cash on delivery.

**`architecture/plan.md`, section 3's third column, checked against these rows:**
- Decision 4: "the contracting entity by country (DRF-STO-9, open, BigCommerce's)" is wrong. DRF-STO-9 is inferred, held by Shopify and BigCommerce, each on a page.
- Decision 6: "They leave open the store's current plan (DRF-CFG-3, open)" is right on its status, but the row is held by Shopify, Salla, Zid and BigCommerce; it is open because only Shopify's holder has a declared meaning.
- Decision 1: BigCommerce's `infrastructure_region` is cited from `references.tsv`, whose operating-model row is inferred and is a lens row, not a domain record; no domain record holds a home region.
- Every other status the column quotes matches the merge at `06fe4449`.
