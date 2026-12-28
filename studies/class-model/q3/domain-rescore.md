# Q3's rows scored again against the domain's records

**What this is.** The check that the domain's records are done asks for ([`studies/class-model/briefs/DR-domain-design.md`](../briefs/DR-domain-design.md#10-done-when), section 10; [`reports/domain-foundation.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/domain-foundation.md), section 8, "Comprehension"): how many of Q3's 260 rows the domain's merged rows now answer with their *how* and evidence. Each row's scores are in [`domain-rescore.tsv`](domain-rescore.tsv), beside its earlier result. Every score is a reading, and its `why` names the rows it rests on.

Two scores are kept, so both counts can be read:
- **`matched_only`:** each row read against the records whose `cap_ids` meet its capabilities. This is a floor.
- **`domain_result`:** the same, except for the 49 rows `matched_only` scored `not by the domain` as outside the hubs' records or silent. Those were searched across all the domain's rows. `beyond_match` is `yes` where the answering rows sit on a record the row's capabilities don't meet (27 rows).

## What was read, at which commit

All at [`06fe4449`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/06fe444959050615bc86a39bc3703a25c2ed9ee9) (branch `capability-map`, "Merged after the store's two gaps").
- **Q3's rows:** the 14 batch files [`check-Q-01.tsv`](check-Q-01.tsv) to [`check-Q-14.tsv`](check-Q-14.tsv) (260 rows), read for `set`, `row_id`, `result`, `rest` and `cap_ids`. The questions' text is from [`rows.tsv`](rows.tsv), which holds each row's id, `needed_by` and question. The Knowledge Map's 179 come from [`studies/class-model/seed/km-questions.tsv`](../seed/km-questions.tsv) (the seed at [`e4d5cee`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/e4d5cee3aaea9a12b3e27c1e641075a01d88052c); [`seed/README.md`](../seed/README.md)). The 81 payment rows are read only through [`rows.tsv`](rows.tsv) ([`briefs/Q3-check.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/Q3-check.md): the rows' original files are not opened).
- **The domain's merged rows:** [`studies/class-model/domain/records.tsv`](../domain/records.tsv) (51 records), with their `fields`, `states`, `events`, `extensions`, `settings`, `rules` and `actors` (1,908 rows, each with its merged `status`), and `qualities.tsv` (67 rows, which carry no status).
- **The capabilities' names,** for the gaps: [`studies/class-model/merged/capabilities.tsv`](../merged/capabilities.tsv).
- **What "answer with their *how* and evidence" means:** [`reports/domain-foundation.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/domain-foundation.md), section 8. A row's status is the one [`method/domain_merge.py`](../../../method/domain_merge.py) computed ([`DR-domain-design.md`](../briefs/DR-domain-design.md#3-what-a-row-holds), section 3).

## How each row was scored

1. **The mechanical step**, by script: a record meets a Q3 row when the record's `cap_ids` share a capability with the row's `cap_ids`. Records separate their `cap_ids` with `;` or, in money's five, with `, `; both were read. 166 rows meet at least one record. 94 meet none: 63 are rows Q3 placed beyond the class, which name no capability, and 31 name capabilities that are on no record.
2. **The reading, matched records only (`matched_only`)**, for the 166, of each question against the rows of the records it meets:
   - **`answered`:** the question's central *how* (a shape, the states, a rule, who may act) is held by rows whose status is other than `open`. Listed examples that only `open` rows hold are named in `why` and don't lower the score. A further clause of the question ("and how is it presented", "and when is it asked") held only by `open` rows, or by nothing, does.
   - **`partly`:** some of the *how* is held by rows other than `open`, the rest only by `open` rows or by nothing; or only `open` rows hold it. A row Q3 had found `partly` because a part is beyond the class can be `partly` at best.
   - **`not by the domain`**, with its why: outside the hubs' records (its capabilities are on no record, though the model covers it); beyond the class; or the rows are silent (records meet it, but none of their rows gives the *how*).
3. **The search of all rows (`domain_result`)**, for the 49 rows outside the hubs' records or silent. The search was by script over every row's own words (an actor's action included) and the qualities. It used the question's own terms (tax, gift card, store credit, wallet, loyalty, notification, email, SMS, WhatsApp, theme, policy, SEO, point of sale, MCP, workflow, import, export, audit, report and the like), and the rows `matched_only` had already named. Each row found was read against the question, under the same rules. The 63 rows beyond the class keep their score.
4. **Qualities** hold one platform's commitment, bound or data keeping, and carry no status. They are named where they add to a row's *how*, and never make a row `answered`.
5. **Checked by script** (in the scratchpad): every id a row names exists and has the status its `why` states. In `matched_only`, every id belongs to a record the row meets. For each cap_ids gap, the record's `cap_ids` lack the capability, the row names it, and each item cited is on that record.

**The earlier result and the new one measure different things.** Q3's `covered` meant a capability exists for everything the row asks; its detail (states, fields, rules) was left to "the model's detail at that area" ([`briefs/Q3-check.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/Q3-check.md), step 1). The domain's records are that detail. So `covered` → `partly` isn't a loss: the capability is still there; the domain holds only part of its *how*, or holds it only in `open` rows.

## The counts

| Set | Q3 before: covered / partly / beyond | Matched records only: answered / partly / not | All rows: answered / partly / not |
| --- | --- | --- | --- |
| Knowledge Map (179) | 128 / 20 / 31 | 28 / 75 / 76 | 28 / 98 / 53 |
| Payment rows (81) | 35 / 14 / 32 | 10 / 35 / 36 | 10 / 39 / 32 |
| Both (260) | 163 / 34 / 63 | 38 / 110 / 112 | 38 / 137 / 85 |

**From Q3's result to the matched-only score:**

| Before → matched only | Knowledge Map | Payment rows | Both |
| --- | ---: | ---: | ---: |
| covered → answered | 28 | 10 | 38 |
| covered → partly | 60 | 23 | 83 |
| covered → not by the domain | 40 | 2 | 42 |
| partly → partly | 15 | 12 | 27 |
| partly → not by the domain | 5 | 2 | 7 |
| beyond the class → not by the domain | 31 | 32 | 63 |

Reading `answered` as matching `covered`, `partly` as `partly` and "not by the domain, beyond the class" as `beyond the class`, 128 rows keep their level and 132 change. No row moved up.

**From matched only to all rows:** 27 rows move from `not by the domain` to `partly`, all with `beyond_match` `yes`: 23 of the Knowledge Map's, and 4 payment rows. 17 had been outside the hubs' records and 10 silent. None becomes `answered`. 11 of the 27 are held only in `open` rows: ONB-02, MKT-02, MKT-03, MKT-04, NTF-03, SFR-01, CNT-03, AUT-01 and AIA-02, and payment rows PAY-12 and PAY-36.
- Knowledge Map: ONB-02, TRU-02, CAT-04, SEL-02, CHK-06, TAX-01, MKT-02, MKT-03, MKT-04, LOY-01, ANL-01, NTF-01, NTF-02, NTF-03, SFR-01, CNT-02, CNT-03, CNT-04, POS-01, AUT-01, AIA-02, MIG-01, MIG-02;
- payment rows: PAY-10, PAY-12, PAY-36, PAY-80.

**`not by the domain`, by why:**

| Why | Matched only: Knowledge Map | payment rows | All rows: Knowledge Map | payment rows |
| --- | ---: | ---: | ---: | ---: |
| outside the hubs' records | 30 | 1 | 14 | 0 |
| beyond the class | 31 | 32 | 31 | 32 |
| the rows are silent | 15 | 3 | 8 | 0 |

**`partly` (matched only), by what is missing** (from each row's `why`):

| What is held | Knowledge Map | Payment rows |
| --- | ---: | ---: |
| some of the *how* is held; the rest only open, or silent | 58 | 21 |
| only `open` rows hold it | 6 | 5 |
| the class's part is held; the rest beyond the class (Q3's earlier rest) | 7 | 7 |
| the class's part is held; the rest is a choice that isn't the domain's | 4 | 2 |

## The questions the domain now answers

These 38 were `covered` before: a capability existed. Now the domain's rows give their *how*, with evidence and a status other than open. The search of all rows adds none. No row Q3 found `partly` is now answered.

- **Knowledge Map (28):** STF-02 (the permission vocabulary), PLN-01 (plans, prices, terms), PLN-03 (gates besides plan), TRU-05 (fraud and risk), CAT-01 (the product), INV-01 (the inventory model), INV-04 (choosing the fulfilling place), INV-05 (stock history), CHK-04 (abandoned carts), ORD-02 (what an order contains), ORD-07 (order events lined up), PAY-01 (how a payment method plugs in), PAY-03 (balance, payouts and fees), SHP-01 (shipping rates), SHP-02 (a carrier's contract), RET-03 (refunds), CUS-03 (groups and what depends on them), B2B-02 (catalogs and price lists), MKT-01 (discounts and combining), CHN-01 (the sales channel), MKS-01 (the market), MKS-02 (prices per currency), APP-01 (what an app can do), APP-02 (an app's access), APP-03 (an app's lifecycle), APP-04 (app charges), API-02 (webhook delivery), API-04 (how the APIs line up).
- **Payment rows (10):** PAY-01 (the roles in money and who fills them), PAY-06 (obligations outside the order), PAY-08 (the dimensions arrangements differ on), PAY-14 (who establishes an outcome), PAY-22 (currency and rates), PAY-24 (who holds the money), PAY-26 (the path to payout), PAY-33 (the provider's contract), PAY-34 (the two verification gates), PAY-35 (payment properties by country).

Most still name parts that only `open` rows hold, in their `why`: the record DR-CFG-2 behind PLN-01 is itself `open`, and PLN-03's region gate rests on a `disputed` rule (DRR-CFG-11).

## The ones it still doesn't answer (all rows)

**Outside the hubs' records, and no row anywhere holds them (14):** OPS-01, TAX-02, SUP-01, SUP-02, SUP-03, SFR-03, SFR-04, CHN-03, CHN-04, DVT-01, PTN-03, AUT-02, AIA-01, SRF-03. These areas have no record and no row: reliability, the tax engine, support and reviews, the theme editor and theme store, the platform's own buyer channels, developer tools, the experts' marketplace, automation templates, the built-in AI assistant and the management app.

**The rows are silent (8):** STF-04 (how a missing permission shows itself), ONB-04 (what onboarding branches on), SFR-02 (page types and URLs), APP-05 (the app stores' categories), SRF-01, SRF-02 and SRF-04 (the admin's sections, routes and conventions), EVO-01 (what changed when). The domain holds records, not the admin's surface or its history.

**Beyond the class (63).** Q3 placed them so, and they name no capability: Knowledge Map STF-07, PLN-06, PLN-07, TRU-06, LNG-01, PAY-07, ANL-02, SFR-07, POS-03, AIA-03, SRF-05, MIG-03, EVO-03, WLD-03, WLD-05, INT-01, INT-02, INT-04, INT-05, ENG-01 to ENG-08 (except ENG-03), MTH-01 to MTH-05; payment rows PAY-37 to PAY-40, PAY-42 to PAY-47 and PAY-51 to PAY-72.

**Partly (137).** Each row's `why` says what is held and what is only open or silent. Where most of a question sits in `open` rows: the fulfilment order (DR-ORD-4, every row open), the return's lifecycle (DR-ORD-6's states and events), the selling plan and subscription contract (DR-CAT-5, DR-CAT-6), the order's fulfilment axis (DRS-ORD-31 to -38), the balance's movement entries (DRF-PAY-20 to -27), and the customer's consent and sign-in settings (DR-CUS-1).

## The cap_ids gaps

Each gap is a capability a question asks, held in the rows of a record whose `cap_ids` don't list it. Each line gives the capability's name and the rows that hold it, with their status, and the Q3 rows that found it. The domain's files are not edited.

There are 51 gaps on 25 records. 23 rest on at least one row with a status other than `open`; 28 only on `open` rows. 7 are marked "a reading", where joining the row to the capability is itself a reading. DR-STO-4's own actor rows say, for several of these, that "no record of this round holds" the thing they act on (DRA-STO-85 tax settings, DRA-STO-103 the log of staff actions, DRA-STO-122 gift cards). Those rows point to records the domain doesn't have yet, beyond the gap in `cap_ids`.

- **DR-CAT-4**:
  - CM-CNT-007 (SEO): DRR-CAT-37 open; rows CNT-03.
- **DR-CAT-7**:
  - CM-CNT-005 (Navigation menus, a reading): DRT-CAT-6 open; rows CNT-02.
- **DR-CFG-1**:
  - CM-NTF-001 (Notifications): DRT-CFG-6 established; rows NTF-02;
  - CM-TAX-001 (Taxes on the store's sales): DRT-CFG-3 open; rows TAX-01.
- **DR-CHN-1**:
  - CM-MKT-010 (Advertising on ad platforms, a reading): DRX-CHN-2 open, DRR-CHN-11 open; rows MKT-02, MKT-04;
  - CM-POS-001 (Point of sale, a reading): DRS-CHN-2 open, DRS-CHN-3 open, DRS-CHN-7 open, DRS-CHN-8 open; rows POS-01.
- **DR-CNT-2**:
  - CM-AUT-001 (Workflow automation): DRX-CNT-1 open; rows AUT-01;
  - CM-CNT-007 (SEO): DRT-CNT-6 open; rows CNT-03;
  - CM-SFR-001 (Online store and its theme): DRX-CNT-3 open; rows SFR-01.
- **DR-CUS-1**:
  - CM-ANL-001 (Analytics and reports, a reading): DRF-CUS-15 established, DRF-CUS-16 established, DRF-CUS-29 open; rows ANL-01;
  - CM-CNT-008 (Store policies): DRT-CUS-18 open, DRR-CUS-8 open; rows CNT-02, CNT-04;
  - CM-LOY-001 (Store credit and customer wallet): DRF-CUS-17 open; rows SEL-02;
  - CM-LOY-004 (Loyalty programmes and rewards): DRF-CUS-18 varies, DRR-CUS-18 open; rows LOY-01;
  - CM-MKT-007 (Email and SMS marketing campaigns): DRF-CUS-22 open, DRF-CUS-23 open, DRF-CUS-24 open, DRE-CUS-12 open, DRE-CUS-13 open; rows MKT-02;
  - CM-NTF-004 (Message delivery by SMS, email and WhatsApp): DRR-CUS-6 open, DRR-CUS-7 open; rows NTF-03.
- **DR-CUS-2**:
  - CM-AUT-001 (Workflow automation): DRX-CUS-6 open; rows AUT-01.
- **DR-EXT-1**:
  - CM-LOY-001 (Store credit and customer wallet): DRE-EXT-12 varies; rows SEL-02.
- **DR-EXT-2**:
  - CM-PAY-001 (Payment methods and providers, a reading): DRF-EXT-9 open, DRF-EXT-1 varies, DRF-EXT-4 varies, DRX-EXT-4 varies; rows pay PAY-12, pay PAY-80.
- **DR-EXT-3**:
  - CM-LOY-001 (Store credit and customer wallet): DRA-EXT-8 varies; rows SEL-02.
- **DR-EXT-5**:
  - CM-LOY-002 (Gift cards): DRA-EXT-47 open; rows SEL-02.
- **DR-INV-1**:
  - CM-NTF-001 (Notifications): DRT-INV-3 established, DRT-INV-13 inferred, DRT-INV-2 open, DRT-INV-7 open; rows NTF-01, NTF-02.
- **DR-INV-2**:
  - CM-POS-001 (Point of sale): DRF-INV-17 open; rows POS-01.
- **DR-INV-3**:
  - CM-INV-001 (Inventory tracking): DRR-INV-7 varies; rows CHK-06.
- **DR-MKS-1**:
  - CM-CNT-008 (Store policies): DRF-MKS-9 open; rows CNT-04;
  - CM-LOY-006 (Gifting): DRT-MKS-9 open; rows LOY-01;
  - CM-NTF-004 (Message delivery by SMS, email and WhatsApp): DRT-MKS-9 open; rows NTF-03;
  - CM-TAX-001 (Taxes on the store's sales): DRT-MKS-6 open, DRT-MKS-12 open; rows TAX-01;
  - CM-TAX-003 (Tax registrations): DRF-MKS-8 open; rows TAX-01.
- **DR-MKS-3**:
  - CM-SFR-001 (Online store and its theme): DRT-MKS-24 open; rows SFR-01.
- **DR-MKT-1**:
  - CM-ANL-001 (Analytics and reports, a reading): DRF-MKT-23 established; rows ANL-01;
  - CM-MKT-014 (Affiliate marketing run by the store): DRF-MKT-24 open; rows MKT-03.
- **DR-ORD-1**:
  - CM-PAY-016 (Manual payment methods): DRR-ORD-6 varies; rows pay PAY-80;
  - CM-PAY-020 (Payment transactions on an order): DRF-ORD-17 inferred; rows pay PAY-10;
  - CM-TAX-001 (Taxes on the store's sales): DRF-ORD-5 established; rows TAX-01;
  - CM-TRU-003 (Audit log of admin activity, a reading): DRF-ORD-50 open, DRF-ORD-51 varies; rows TRU-02.
- **DR-ORD-2**:
  - CM-TAX-001 (Taxes on the store's sales): DRF-ORD-65 established; rows TAX-01.
- **DR-ORD-5**:
  - CM-NTF-001 (Notifications): DRT-ORD-507 open; rows NTF-01.
- **DR-ORD-6**:
  - CM-CNT-008 (Store policies): DRT-ORD-511 open; rows CNT-02, CNT-04.
- **DR-PAY-1**:
  - CM-PAY-016 (Manual payment methods): DRR-PAY-59 open; rows pay PAY-80.
- **DR-STO-2**:
  - CM-ONB-004 (Store setup in the admin): DRF-STO-18 open; rows ONB-02;
  - CM-TAX-003 (Tax registrations): DRF-STO-39 inferred; rows TAX-01.
- **DR-STO-3**:
  - CM-AIA-005 (Agentic commerce): DRA-STO-125 open; rows AIA-02.
- **DR-STO-4**:
  - CM-CNT-008 (Store policies): DRA-STO-84 inferred; rows CNT-02, CNT-04;
  - CM-LOY-001 (Store credit and customer wallet): DRA-STO-71 inferred, DRA-STO-30 open; rows SEL-02;
  - CM-LOY-002 (Gift cards): DRA-STO-122 disputed; rows SEL-02;
  - CM-MIG-001 (Import and export of store data): DRA-STO-53 varies, DRA-STO-67 varies, DRA-STO-21 inferred; rows CAT-04, MIG-01, MIG-02;
  - CM-NTF-001 (Notifications): DRA-STO-40 disputed, DRA-STO-18 inferred; rows NTF-01, NTF-02;
  - CM-NTF-002 (Staff notifications): DRA-STO-27 open, DRA-STO-101 open; rows NTF-01;
  - CM-POS-001 (Point of sale): DRA-STO-102 inferred, DRA-STO-45 open; rows POS-01;
  - CM-TAX-001 (Taxes on the store's sales): DRA-STO-85 inferred; rows TAX-01;
  - CM-TRU-003 (Audit log of admin activity): DRA-STO-103 inferred; rows TRU-02.

## What couldn't be scored, and the limits of these scores

- **The search of all rows is by terms.** A row worded unlike any term searched may be missed. The search reached every row's own words, an actor's action, and the qualities, but not the platforms' cells or the evidence keys.
- **A judgement call on the boundary.** Where a question lists many examples, whether the held part is its central *how* is a reading. The boundary cases, named in `why`, are PLN-01, PLN-03, CHN-01, APP-02 and APP-03 (scored `answered`), and STF-01, CAT-03, ACC-04 and PAY-09 (scored `partly`). Among the 27 moved rows, ANL-01's metrics are fields on records, not reports, and MKT-04 and POS-01 rest on channel rows whose kind is BigCommerce's or WooCommerce's: both readings are marked in their gaps.
- **Rows that ask a choice.** Some rows ask what Sharrwah should do (APP-06, PAY-41, PAY-49, PAY-50; the single source of truth in PAY-35). The domain holds what the platforms do, never a product's choice ([`DR-domain-design.md`](../briefs/DR-domain-design.md#3-what-a-row-holds), section 3). Those rows were scored on what the platforms do, and `why` says the choice isn't the domain's.
- **Payloads aren't rows.** CAT-05 and ORD-07 ask for events' payloads. An event row names its topics and delivery terms, not the payload's fields, so payloads count as not held.
- **PAY-36's test gateway has no gap to record:** no capability the row names is a test mode, which Q3 found as a held candidate miss.
- **Nothing was left unscored:** all 260 rows have both scores.
