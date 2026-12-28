# Review of the domain's records as a whole: notes

The independent review of the 51 records across hubs, before GM, made under [`briefs/DR-review.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-review.md) against the worktree at [`f7c31ae4`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/f7c31ae4b33e93ff39ae47a04db29192e1d58de6). Each hub's own review was not redone: its findings and corrections in [`review/`](.) were read only so as not to repeat them. The findings are in [`review/whole.tsv`](whole.tsv), one row per finding. The `check` column keeps the brief's closed values; each finding's evidence opens with the check of this review it belongs to (`[check 1]` to `[check 5]`).

## What was read

- The rules: [`briefs/DR-review.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-review.md), [`briefs/DR-domain.md`](../../briefs/DR-domain.md), [`briefs/DR-domain-design.md`](../../briefs/DR-domain-design.md#3-what-a-row-holds) section 3, and [`domain/roles.tsv`](../roles.tsv). The run sheets were read only where a finding turns on who owns an item ([`DR-run-chn.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-chn.md), [`DR-run-mks.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-mks.md), [`DR-run-cfg.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cfg.md), [`DR-run-sto.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-sto.md), [`DR-run-cat.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cat.md)).
- The rows: the eight merged files (1,957 rows: 51 records, 576 fields, 236 states, 227 events, 48 extension points, 161 settings, 379 rules, 279 actors) and every part's `notes.md`.
- The evidence, through the rows' keys: `extract/<platform>.tsv`, each part's extract (`method/domain_extract.py --show`, all fourteen parts), [`select/complete-lists.tsv`](../select/complete-lists.tsv), and, where a key's full text was needed, the source at its commit (Zid's permissions page 003 at [`8df2a239`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/8df2a239678b58e04bf6516e701e533296f1a014); the Admin API 2026-10 schema at observed-sh [`b22c71ed`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6)).
- The capability map: [`merged/cells.tsv`](../../merged/cells.tsv), [`merged/capabilities.tsv`](../../merged/capabilities.tsv) and `domain/select/*-parts.tsv`.

## What was checked, and how much

**1. One item, one part, by meaning.** Searched six ways across hubs, on held cells only:
- the same evidence locator (file and line or row, commit ignored): 10 groups;
- the same cited item text: 8 groups;
- the same identifier token in a cell (type members, option names, topics, scopes, permission keys): 40 groups;
- row text similarity across hubs (tf-idf cosine ≥ 0.6): 268 pairs, all read;
- overlapping line ranges of one source: 9 pairs;
- the same setting key or API item in two records: 6 groups.

Most hits are different items on one page or one type, or a pointer the run sheet asks for. Six pairs are one platform item, or one class item, written twice: the WooCommerce download-access setting (DRT-CAT-1, DRT-ORD-12); three staff-permission actions split between DR-EXT-3 and PAY or ORD after money's corrections (payouts, marking paid, refunds); the currency shown by the buyer's location (DRR-PAY-50, DRT-MKS-18); and the store-details event (DRE-CFG-1, DRE-STO-1), whose join DR-CFG-1's notes leave to the coordinator. The late case the brief names (a per-market offer priority) is now held once, in DRT-MKT-1, and DRF-MKS-10 points to it. Missed by the money review's correction: taking one platform out of a shared row leaves two single-holder rows for one action, neither naming the other.

**2. Pointers between hubs.** Every pointer that names an item id of another hub: 166 in rows' text and shapes, 351 in notes (257 distinct note-to-target pairs). Pointers to records (`DR-XXX-n`) were read for the obvious mismatch only. Every target id exists. Each pointer's context was read against the target's text and holders. Seven don't hold: one is stale, one names a row that doesn't cite what it says, two say "no record of this round holds it" where a row does, and three overstate what the target holds.

**3. One platform item read two ways.** The same object, field or topic cited in rows of different hubs:
- Shopify types across hubs: `Order`, `Shop`, `Product`, `ProductVariant`, `InventoryItem`, `FulfillmentService`, `Operation`, `ShopResourceLimits` and `WebhookSubscriptionTopic`. Each type's members fall where the run sheets put them, and no two rows give one member two meanings.
- BigCommerce's channel in the markets', the channel's, configuration's and other hubs' rows: 42 rows read. The run sheet makes the channel the root of both DR-MKS-1 and DR-CHN-1, and the rows follow it, except for the archived and deleted statuses (DRS-MKS-7, DRS-MKS-8).
- The currency rows across PAY, MKS, ORD, INV, STO and EXT: 46 rows read.
- Merchant of record across ORD and MKS: DR-ORD-1's notes state that no row joins Shopify's order field to Managed Markets, so they are not counted as a finding.

Three findings: BigCommerce's `store/order/statusUpdated` (held as a payment event, missing from the order-status event); WooCommerce's topic map, read as a complete list in CAT and as not complete everywhere else; and the BigCommerce channel statuses.

**4. Established rows, one in four.** 157 rows are established. The sample is 40, drawn by `random.Random(20261214).sample(sorted(ids), 40)`:

DRA-ORD-5, DRA-ORD-510, DRA-ORD-8, DRA-PAY-15, DRE-CAT-19, DRE-CAT-20, DRE-CAT-6, DRE-CUS-2, DRF-CAT-11, DRF-CAT-23, DRF-CAT-28, DRF-CAT-32, DRF-CAT-5, DRF-CUS-4, DRF-INV-13, DRF-INV-16, DRF-MKT-10, DRF-MKT-16, DRF-MKT-3, DRF-MKT-9, DRF-ORD-60, DRF-ORD-65, DRF-ORD-79, DRF-PAY-41, DRF-PAY-74, DRF-PAY-9, DRR-CFG-5, DRR-PAY-13, DRR-PAY-34, DRR-PAY-46, DRR-PAY-60, DRR-PAY-65, DRS-ORD-4, DRS-PAY-3, DRT-INV-5, DRT-MKS-22, DRT-MKS-7, DRT-PAY-10, DRX-ORD-506 and DRX-ORD-507.

Each row was checked four ways against the descriptions its keys resolve to:
- the declared group's descriptions state the same thing;
- no holder is an instance or a label that only repeats a name;
- no platform marked `not held` is lacking from a complete list that covers it;
- the role rule.

33 of the 40 held. Seven did not:
- three joins rest on a description that doesn't state the item: DRF-CAT-11, DRS-ORD-4, DRS-PAY-3;
- one cites a Salla field whose own description says the opposite of its name: DRF-MKT-10;
- three have a platform `not held` where a complete list lacks the item: DRF-MKT-9, DRT-MKS-7, DRT-MKS-22.

Six of the seven would compute another status (DRF-MKT-10's would not). The third failure was then searched across all established rows: for every (record, platform) with an absent cell, the record's established rows leaving that platform `not held`. That found two more of the same kind outside the sample, DRT-MKS-2 and DRR-CUS-13. Other hits of that search are absences of one item (an event, an enum value), not of the record, and were not taken as findings.

Two notes on the role rule and on borderline items:
- **Role rule.** It held in all 40. DRR-PAY-34 names WooCommerce's marketplace revenue share, which is outside WooCommerce's role in PAY-4, beside two in-role holders, so the status stands. DRR-PAY-60 and DRR-PAY-65 rest on WooPayments' own pages, which are inside the role's exception.
- **DRR-CFG-5 passes, borderline.** Its Shopify items are plan labels and prices ("Pay monthly", "$39 USD/mo", "Pay yearly", "$29 USD/mo"). The lower monthly price is shown by the numbers, not described.

**5. The capability map's cells.** Each capability of `select/*-parts.tsv` was mapped to the records whose `cap_ids` name it. For each (capability, platform) cell, the rows of those records were compared:
- 179 capabilities and 895 cells. 155 cells, of 31 capabilities, fall on no record's `cap_ids`.
- Of the other 740 cells, 14 say the platform holds the capability (statements, placed core or extension point) while the records' rows hold nothing for it. All 14 were read.
- 150 cells, of 68 capabilities, say `none-held` while the records hold the platform somewhere. The record-level test is coarse, since a record serves several capabilities, so this set was sampled by capability: one in four, 17 capabilities and 36 cells, drawn by `random.Random(20261214).sample(sorted(caps), 17)`:

  CM-ACC-007, CM-ACC-010, CM-API-004, CM-API-005, CM-API-011, CM-APP-004, CM-APP-005, CM-CAT-007, CM-CHK-004, CM-INV-002, CM-INV-008, CM-MKS-003, CM-MKT-004, CM-SHP-002, CM-SHP-012, CM-SHP-017 and CM-TRU-003.

  For each, the rows on that capability (by its subject in the row text) were read.

Results:
- **The 14 cells.** Four are explained by records' `cap_ids` that omit capabilities their own notes name (CM-MKS-004 for Zid and WooCommerce, CM-ORD-005 for BigCommerce, CM-ORD-008 for Shopify). Three are covered by the record row alone (CM-CAT-005 for WooCommerce and BigCommerce, CM-SEL-005 for Zid). CM-SEL-001's Zid cell places the capability as an extension point (an app category), which the absent Zid subscription events don't contradict. Four are rows the domain lacks (CM-MKS-008 for Zid and WooCommerce, CM-ORD-009 for Shopify, CM-API-005 for WooCommerce). CM-ORD-002's BigCommerce cell is a reading no row carries. The missing rows and the reading are in [`whole.tsv`](whole.tsv).
- **The sample.** Of its 36 cells, 35 are consistent: the rows that hold the platform are on the record's other capabilities. One is not: CM-INV-008 for Salla, against DRA-INV-2.
- **Outside the sample**, two further `none-held` cells are contradicted by rows read for checks 1 to 4: CM-CAT-012 for BigCommerce (DRF-INV-40) and CM-ACC-009 for BigCommerce (DRT-CFG-4).

## Counts per check and verdict

| check | findings | wrong | unsupported | missing |
| --- | --- | --- | --- | --- |
| 1. one item, one part | 6 | 5 | 0 | 1 |
| 2. pointers between hubs | 7 | 4 | 2 | 1 |
| 3. one item read two ways | 3 | 3 | 0 | 0 |
| 4. established sample (7 in the sample, 2 outside it) | 9 | 5 | 4 | 0 |
| 5. capability map's cells | 8 | 0 | 1 | 7 |
| total | 33 | 17 | 7 | 9 |

By the brief's `check` column: value 13, missed 5, absent 5, basis 4, held 4, answer 2.

## A reading of how far the records can be relied on (a reading)

- **The hubs' joins mostly hold, as the hub reviews left them.** 33 of 40 sampled established rows held on every test, and the cross-hub type and topic readings agree almost everywhere. I read the records as fit for GM on what they join.
- **The status column is less reliable where a platform lacks a whole record.** The weak point is how `not held` and `absent` are chosen when a platform lacks the record altogether. The same hub writes WooCommerce absent on most of a record's rows and `not held` on others (markets, customer groups), and the second set computes established. With six of forty sampled established rows changing status on correction, I'd expect about one established row in seven to be overstated in this way or by a join on a bare label. The direction is always towards established, never away from it.
- **Cross-hub ownership leaks where corrections removed a platform from a shared row.** Each correction removed one platform without moving the others, which leaves one class item split across hubs, unjoined. Staff permissions on money are the clearest case. The merge's key test can't see these, since the keys differ by line or by list.
- **The capability map and the domain don't yet meet cleanly.** Records' `cap_ids` omit capabilities that the notes say the rows serve, and a few map cells say `none-held` where a row now holds the platform. Neither affects a row's status. Both affect any reading that goes from a capability to its rows.
