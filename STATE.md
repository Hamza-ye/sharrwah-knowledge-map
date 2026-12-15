# State

**What this file is:** where the work is, on one page (`PLAN.md`, section 9). Updated 14 December 2026.

**The plan:** `PLAN.md`. It is the plan the founder agreed at G0, and on 25 October 2026 the founder reset the work to it, as it stood at G1, with the pilot's own changes and the coordinator's engineering choices (its section 11).

**Resume here (15 December 2026, paused for the founder's weekly usage limit, which resets in two to three days).** Everything is committed and pushed on `capability-map` (draft PR #10), with nothing in flight.
1. **Waiting on the founder:** GM. That means the go on `architecture/plan.md`, and any veto from `reports/GM-veto-list.md`. Read `reports/GM.md` with it. The pages:
   - the orientation page, https://claude.ai/artifact/8fLCxo4JGKmGgPjXSpW1BN (version 21);
   - the Knowledge Map's page, https://claude.ai/artifact/Uv3UDubxT5GhFBPPzsFiYy (version 8).
   Both are pinned to `29aaf8ac`.
2. **On the go:** architecture starts as `architecture/plan.md` page one orders it, and the one queue below ("After GM") starts with the need-first method. Its first step is a reading guide for observed-sh, written from that repository's own documents.
3. **Nothing else is open.** The queue and its sources of truth are listed under "After GM".

**Where the work is:**
- Stages 0 to 3 are done (`PLAN.md`, section 4).
- **G1 is closed.** The founder answered Decision 1 on 25 October 2026 (C, with the three defaults, in every market at launch), and its two follow-ons on 26 October: E1 and E2 are kept, so the design keeps room for A and B; and default 2's "never" holds at launch (`founder-decisions.tsv`). Since 14 December the design rests on neither: the founder's re-basing row makes which money path a store uses the store's, among the services open in its country, and whether and where Sharrwah's own company runs a payments or balances service the founder's (`PLAN.md`, section 3). On 15 December the founder decided that Decision 1, its three defaults, the pilot's Decisions 2 to 12 it settled and default 2's scope are open until launch planning: they came from the earlier frame, and no design rests on them (`architecture/variability.md`, V-PAY-1).
- **The pilot, S-01, is closed:** [`studies/subjects/S-01/register.tsv`](studies/subjects/S-01/register.tsv), and its review pack, [`reports/S-01-review.md`](reports/S-01-review.md).
- **G2 is answered:** "evidence" for all ten subjects, so each runs on the evidence, in the order of [`studies/subjects/subjects.tsv`](studies/subjects/subjects.tsv).
- **PR #7** (the reset, G1's close and S-01's review) is merged into `main` on the founder's word of 26 October.
- **The accuracy probe of the class's model** (`studies/class-model/probe/`, on the founder's go of 1 November): usable as an index by the rule fixed before results. 1 of 100 sampled cells is wrong in its strongest placement and no ruling fails; 12 of the 100 have a condition missing or wrong, 4 claim "not held" wrongly, and 8 of 70 ruling lines follow the model's conventions against a plain reading (`probe/RESULT.md`).
- **The founder's decision of 12 December** (`founder-decisions.tsv`; `PLAN.md`, Stage 4A, and section 11): before GM, the domain's records, states, rules and actors are read for the hub records and mechanisms, as rows of the class's model; the rest of the model work waits until after GM. A cheaper route that gives a weaker result comes to the founder (`PLAN.md`, section 8). The assessment behind it: `reports/domain-foundation.md`.
- **observed-sh rewrote its history on 9 November 2026** and moved its fetch archives to its release `raw-1`. Every citation of a rewritten commit now names the commit that replaced it, whose files are the same but for the archives; the checkers read a cited archive from the folder `method/observed_archive.py` fills, checked against observed-sh's `index/SHA256SUMS`. Every checker gives the same result as before.

**The founder's intent (29 October 2026).** Sharrwah is a merchant platform of the class that Shopify represents worldwide and Salla and Zid in the region. Its extent comes from the class, not from the launch, and what fills a slot in a market never defines the platform (`founder-decisions.tsv`; the handoff and the go, verbatim, in `founder-messages/`; the review, [`reports/intent-review.md`](reports/intent-review.md)).
- **The founder decides** the items on their list (`PLAN.md`, section 3). Everything else is engineering's, and each ruling is listed for the founder's veto.
- **The plan** now puts the class's model before architecture (`PLAN.md`, Stage 4A). The subjects continue beside it, as the analysis of where the class varies by market.
- **Architecture** has its own plan, written by established practice, which comes to the founder with the extent's report at gate GM. Architecture starts on the founder's go on that plan (30 October). The extent's budget is 250 million agent tokens, and the plan's about 30 million.
- **The founder's change of 30 October** (`founder-decisions.tsv`): line (3) is taken out of the intent's row. What keeping room means is stated in the architecture plan, by established practice, with S-02's D9 as its worked example.
- **The founder's answers before GM (30 October)** (`founder-decisions.tsv`; verbatim in `founder-messages/2026-10-30-before-gm.md`):
  - **S-02:** no veto on D1 to D9 or E1 to E5. RD2's plan items (how many markets a plan allows, which kinds it offers) are plans and prices, and come to the founder with plans: register row S02-M9.
  - **When the subjects' points land on the model,** a conflict is reopened with its evidence, not forced to fit. A founder's own decision isn't reopened by engineering: the conflict goes to the founder.
  - **The architecture plan** grades its sources by the Knowledge Map's source types.
  - **At GM,** the Knowledge Map's page comes too, rebuilt by script from the model's files.

## Risks now (the live register; updated at every milestone and before anything reaches the founder)

*The founder, 31 October, about 22:00 and 22:40:*
- *"if we didn't address risks, and manage them early and orient me well with what is going, this work is bound to turn into a horse shit";*
- *"fuck budget, fuck cost, I am talking about fucking risks that will drive the whole work into failure..".*

*So this register holds the risks that could make the whole work fail, and what is done about each now. Cost is measured in `studies/class-model/method-report.md`, and is not on it. Each status is the coordinator's reading, and each count is from the files.*

| # | What could make the whole work fail | Status | What shows it now | What is done, now |
| --- | --- | --- | --- | --- |
| F1 | **The model names what the class does, but not how.** Architecture decides on records' shapes, states, rules and qualities. | Red, now measured | The fitness test (`architecture/fitness-test.md`, 31 October): of architecture's six first decisions, five can be decided now with named gaps kept open, and money records can't be decided yet. The model names the records, events and permissions, but holds almost none of their shapes or states. Those are held unread: Shopify's admin schema, Salla's 409 data schemas, both platforms' webhook samples. 574 of the 1,215 cells holding statements have no data or events of their own platform. | Decided by the founder, 12 December: the hub records and mechanisms are read before GM, from two or more platforms' held schemas, as rows of the model (`PLAN.md`, Stage 4A). Money is read, reviewed independently (54 findings, taken) and widened to the five platforms' statements (`622bbd2f`). Its records now hold shapes and states from two or more platforms. For decision 3, money's core passes E3 and E4 (`architecture/fitness-recomputed.md`): holding funds is a layer added beside the order and the transaction, which the class keeps independent of any balance; the operational and legal risk of holding funds stays with Decision 1, outside the model. Not yet: the lifecycles assembled per record (the moves between states are spread across events, rules and actors: 44 states, 20 events naming the transition each reports, rules holding preconditions), and the test of whether the rows serve their consumer (the design's "done when", E3 and E4 recomputed), run on money before the seven records. |
| F2 | **Shopify's shape becomes Sharrwah's,** against the founder's advantage, regional fit. | Red, now measured | On the six decisions' capabilities, Zid's evidence is 15% of Shopify's and Salla's 44%. Of the 29 of these capabilities that count for the global platforms but for neither Salla nor Zid, 24 hold nothing for either. Regional practices are held but unread: identity checks through the state (Absher, Nafath) with a Hijri birth date for Saudi citizens; cash on delivery set per courier; buyer sign-in by phone or WhatsApp. Nothing is scoped to Morocco, Algeria, Tunisia, Jordan or Lebanon; since 14 December a need a target country shows that no reference supports is a product gap, assessed on its own (`studies/class-model/product-gaps.tsv`). | The second stage is re-pointed to the six decisions' 89 Salla and Zid cells first. The decision packs read the regional shapes. |
| F3 | **Architecture locks in before the market and legal questions are answered.** | Amber, narrowed (14 December) | Only two subjects' answers change the model's shape or binding times: where data lives (S-08) and the invoice record and its submission (S-05). Neither has run. The rest is per-country data the platform reads, or a store's choice, as the class holds a country (`studies/class-model/country/reading.md`). | By the filter the founder's re-basing row keeps (14 December): S-08, then S-05, stay on the model's path; the shape parts of S-03, S-04, S-07, S-09, S-10 and S-11 are read in the domain's records; the rest are per-country data, a store's choice or the founder's (`architecture/plan.md`, section 3, "A country, as the class holds it"); S-06 shapes no part, since no class row holds a licence. |
| F7 | **The costliest decision rests on almost nothing: how stores are kept apart, and where data lives.** | Red | The only evidence on isolation is two Shopify statements and one from BigCommerce, and the model has no capability for it. Salla's data-location cell is empty, though Salla's own answers place store files in AWS Frankfurt (observed-sa, `docs/LOG.md`). Data held in a country by its law is a product gap (PG-3), not a requirement (14 December). | It is decided from practice and Shopify's engineering writing, with each store's home region kept open, set when the store is created, until S-08 has run. The qualities pass reads it first. |
| F8 | **The invoice record takes Shopify's shape and must be redone.** | Amber | Sending invoices to the tax authority (ZATCA) is held only through Salla and Zid, and S-05 hasn't run. Shopify prints an invoice from an order rather than issuing one as a record of its own (a reading). | Money records (decision 3) aren't accepted before S-05 has run and the decision pack has read the held shapes. |
| F4 | **The work never reaches building.** | Amber, controlled by a test | 26 days in, architecture hasn't started. | 'Enough to start architecture' is now a test of eight checks per decision, E1 to E8 (`architecture/fitness-test.md`, last section). What waits until after GM is the founder's decision of 12 December (`PLAN.md`, Stage 4A). Architecture starts on the founder's go on its plan (the founder, 30 October). The test isn't proposed as a gate: as written, it can't pass at GM, since E2 needs the second stage, which now runs after GM. Its checks are reported at GM as measures. |
| F5 | **Nobody can steer, and the work drifts.** | Amber, being fixed | The founder's messages tonight. | The orientation page carries only these risks and what needs the founder. Each risk's sign is a measure. |
| F6 | **One wrong ruling spreads to hundreds of placements.** | Amber | Fourteen rulings each place 100 or more held lines (the accuracy probe's count, `probe/rulings.tsv`); in the probe's sample of their lines, none fails. | The final review samples each such ruling's lines, weighted to the six decisions' 146 capabilities. Its inspection's 25 findings (`inspection-R2.md`) are taken with that re-pointing. |

**The path to GM** (the founder's decision of 12 December). Each step's brief states its cost factors and the routes it weighed, and is measured on its first part (`PLAN.md`, section 8):

| Step | State |
| --- | --- |
| The domain's records: the hub records and mechanisms, from two or more platforms' held schemas | Money read and merged (`dc2224f7`): 11 records. Its three reading agents took 58.8 million tokens, within the 30 to 80 estimate; with the tools and inspections, about 204 million. The founder's go to continue (13 December). Money reviewed independently (54 findings) and corrected (`ae697aa3`): absent 1, disputed 4, established 52, inferred 47, open 189, varies 42. The tools fixed (`91592623`). The seven records' selections, run sheets and brief fixed after inspection DRC (`c548009e`). The founder's go on widening the statements read (13 December); money's added pass under it (`622bbd2f`): absent 1, disputed 5, established 73, inferred 53, open 223, varies 52. The extractor's size cuts (`c9d72540`). The added pass measured: PAY-b 15.7 million tokens (estimate 15 to 25), OMX-b 28.0 million (estimate 10 to 18: past its top; it wrote in six records, against PAY-b's five, and changed or added a row for one statement in six, against one in thirteen). Money tested against its consumer (`architecture/fitness-recomputed.md`): E3 and E4 pass for the money decision's core; the one lifecycle the rows can't assemble is cash on delivery's, given to the order's run as its question 7. No general brief change. The run sheets' changes since inspection DRC checked independently (`studies/class-model/inspection-DRD.md`: 18 findings, all taken, `d6e65a76`; among them, staff permissions are now STO's and app scopes EXT-B's, and every question that invited a guess names its "not stated" fallback). ORD-A and ORD-B measured (`a5c859ad`): ORD-B 25.0 million tokens, within its 22 to 41; ORD-A 55.0 million, past its top of 54 (it wrote 206 rows, against ORD-B's 81, and read its statements whole, where ORD-B read most by their first 220 characters). Merged with money: 20 records, 832 rows with a status, 0 problems. The founder's go on route B (14 December: the remaining seven parts and every hub's review and corrections, about 310 to 470 million more, the small hubs' reviews paired), and on counting a holder toward "established" only within its role (`studies/class-model/domain/roles.tsv`). Spent on route B so far: 252.5 million (the tool fixes 20.6, 11.8 and 27.6; the order's review 24.0 and corrections 34.7; EXT-B 39.2, STO 32.9, MKS 34.4, each past its estimate's top because each wrote more rows than estimated; the store's and the app installation's review 27.3, `3b402dc8`). Merged and checked (`d3f75d77`): money, the order, the store, the app installation, the markets: 28 records; the four axes recorded. Projected to the end of route B: about 470 to 600 million, against its top of 470. The founder's go (14 December): route B is finished, nothing deferred until after GM; products, inventory and customers are read, about 330 million more with their reviews and corrections. The store's and the app installation's corrections (`281fb501`): 56 findings taken and 10 in part, 25.3 million; money's app rows given the scopes they left. Configuration read (`1ce61bd0`, 36.4 million), inventory (`7724f6fe`, 27.7 million) and products (`e082600c`, 32.5 million), the last two across the usage-limit pause of 14 December. The variability reading for the store and the app installation (`61cacf4f`). Customers read (`43fc3122`, 32.0 million). The three reviews: the markets with configuration (`9f834cbb`, 40 findings, 31.1 million), products (`448f5643`, 39, 28.1 million), inventory with customers (`cf26775c`, 46, 27.5 million); their corrections (`895badea` 24.5, `e72af9b2` 25.8, `bd8aad36` 27.2 million). Spent on route B: 570.6 million. Every hub is read, reviewed and corrected. The reviews found two faults that reach the hubs corrected earlier: BigCommerce's statements quoted from Markdown pages got no cite key (the tool fixed, `fabca6d8`; the statements regenerated), and established rows that skipped an absence a complete list shows. Next: the checker's instance rule (running), then one sweep over every part: the absences, the statements newly cited, and the corrections' leftovers; then the full merge, and the variability readings of the markets, configuration, products, inventory and customers. The founder's go (14 December): custom data, discounts and the sales channel are read before GM, as two parts with one paired review (about 110 to 130 million); and the coordinator, not the founder, tracks and routes what discovery finds (`studies/class-model/discovery.tsv`). Checked by `method/check_discovery.py` (`3a261fc5`): every one of the model's 367 capabilities is read in a part (173) or routed by one of 24 rows; the nine rows added there name 60 capabilities by id (its commit message's 79 was not measured). Done since: the three new hubs' selections, statements and run sheets (`d82312ab`; selection 26.9 million); tool fix 3, an instance has no description (`2f93c6ac`, 3.5 million; no row fails); the hubs CNT, MKT and CHN in the tools and under the commerce-concepts role (`2284b541`); the sweep's 120 absence candidates (`c0335453`, `review/sweep-absences.tsv`) and 107 newly cited statements (`review/sweep-statements.tsv`). Spent on route B and the discovered records: 601.0 million. Done since: inspection DRE, 20 findings taken (`c23cf68c`, 12.5 million); tool fix 4, a description that only repeats its item's name is no description (`5acf8112`, 9.9 million); sweep B (`b053bddb`, 33.0 million) and sweep A (`a8fdcc6f`, 54.9 million): 68 absences written that complete lists show, 59 established rows become varies, 30 holders moved to role under the label rule; WooCommerce's REST list widened to the wc/v3 controllers in src/, every part re-checked against it (`5d3115b7`); discounts and the sales channel read (`00329349`, 50.5 million), custom data read (`79e8bae4`, 17.5 million). Merged (all 51 records, 0 problems): established 159, varies 296, inferred 185, disputed 24, open 1273, absent 1. Established fell from 202: the sweeps corrected rows that had claimed the class agrees where a platform's own complete list lacks the item, or where a holder's description only repeated a name. Spent on route B and the discovered records: 779.3 million, before the paired review. The paired review of custom data, discounts and the sales channel (`d68964fb`, 38 findings, 19.7 million) and its corrections (`dfd52f67`, 27.9 million). The variability reading covers every hub and the three discovered records (`3978c4c4`, `f4f1e856`, `fd194791`). Merged (all 51 records, 0 problems, `fd194791`): established 157, varies 292, inferred 185, disputed 25, open 1297, absent 1. `discovery.tsv`: SC-1 to SC-3 read; 367 capabilities, 179 read in a part, the rest routed. Spent on route B and the discovered records: 826.9 million. The domain's records are read, reviewed and corrected. *Corrected on 14 December:* STATE called them done, but their "done when" (`briefs/DR-domain-design.md`, section 10) also needs E3 and E4 recomputed for each decision whose list they meet (only decision 3's is, `architecture/fitness-recomputed.md`), Q3's rows scored again against the domain's views, and, by the measures it cites (`reports/domain-foundation.md`, section 8), every register row and architecture decision linked to domain items. The architecture plan's review found it (APG-10). Done since, on the founder's word that a country is read as the class holds it: inspection-country, where the old country framing shaped the work (`studies/class-model/inspection-country.md`, 24 findings, 8.8 million); how the five hold a country (`studies/class-model/country/`, 120 rows, 45.3 million); the review of the whole domain (`review/whole.tsv`, 33 findings, 31.6 million; its corrections running); the founder's re-basing row (`6457aa13`), applied to the plans (`eeabab64`, 16.9 million), with the scenario walk's checker and brief (`method/check_scenario_walk.py`, `studies/subjects/S-02/briefs/F-scenario-walk.md`) and the cause labels `method/check_subject.py` holds still to follow before the next subject runs. The whole review's corrections (`61b64ae9`, 30.7 million): 27 findings taken, 3 in part, 3 not, the three being capability-map cells, listed for the held pass's second stage (`review/cells-held-in-domain.tsv`). Merged (all 51 records, 0 problems): established 150, varies 296, inferred 191, disputed 25, open 1294, absent 1. Spent since 826.9 million: 133.3 million; in all, 960.2 million. The decision links are written (`architecture/depends.tsv`, 48 links: every required architecture decision, and Decision 1), with the impact check (`method/domain_impact.py`, tested) and the veto list (`method/veto_list.py`): one ruling binds domain items, every amount carrying its ISO 4217 code (DRF-PAY-50, DRF-PAY-51, both established). The architecture plan's independent review is running (`briefs/AR-plan-review.md`; estimate 20 to 35 million). The architecture plan's review (`architecture/plan-review-GM.md`, 26 findings, 13.8 million) is taken (`a0f5e86a`, 8.7 million; `plan-review-GM-taken.tsv`): section 7 holds four rulings, three of them binding domain items. Spent in all: 982.7 million. The store's two gaps read (APG-24, APG-25): Shopify's contracting table in DRF-STO-9, the business entity's government identifiers (DRF-STO-38, Shopify's) and the store's licences (DRF-STO-39, Salla and Zid); 19.6 million, against an estimate of 5 to 10, because Salla's and Zid's terms and every platform's store and business records were searched for a contracting table and a licence field. Spent in all: 1,002.3 million. Done since: every register row linked (81 of 81, 8.2 million); S-02's 11 binding rows, S01-E3 and S01-E4 re-read on the class (`studies/subjects/register-reread.tsv`, 10.7 million): none reopened, 6 stand, 5 with clauses of the earlier frame given way, S01-E3 and S01-E4 re-ruled without C; E3 and E4 recomputed for every decision (`architecture/fitness-recomputed.md`, 12.4 million): each partly met on both; Q3's 260 rows rescored on the domain's rows (`q3/domain-rescore.md`, 14.1 million): the Knowledge Map's 179 now 28 answered, 98 partly, 53 not, and the 81 payment rows 10, 39, 32; 44 capability links added to 22 records from that rescoring, 7 left as readings. Merged: established 150, varies 296, inferred 193, disputed 25, open 1294, absent 1; every check passes. Spent in all: 1,047.7 million. The domain's records meet their "done when" (`briefs/DR-domain-design.md`, section 10). The extent's report is written (`reports/GM.md`), with the veto list (`reports/GM-veto-list.md`, 16 rulings). The Knowledge Map's page is rebuilt from the model and republished (https://claude.ai/artifact/Uv3UDubxT5GhFBPPzsFiYy: version 6 at `a28648d8`, version 7 at `0ec1ab63` after the refund correction), and the orientation page is updated for GM (https://claude.ai/artifact/8fLCxo4JGKmGgPjXSpW1BN: version 19, version 20 with the overnight note). The report is with the founder for GM. Then, on the founder's question of 15 December (why the capture stores' Shopify refunds named no balance), DRR-PAY-1 was corrected from each platform's pages: what happens to a refund the platform-run balance can't cover varies (Salla and Zid require the balance; Shopify debits the bank or later payouts and, past a negative-balance limit, holds the refund pending, DRS-PAY-29; WooPayments goes negative; BigCommerce Payments fails it). 14.4 million. `method/domain_impact.py` listed the five decisions resting on it; the three texts quoting it are corrected; no ruling changes. Merged: established 149, varies 297, inferred 193, disputed 25, open 1295, absent 1; every check passes. The report, the veto list and both pages are regenerated. Spent in all: 1,062.1 million. The same night the founder noticed Shopify's stock status marked not held: Shopify derives availability from named quantities. The four stock-status rows are corrected (8.1 million). A sample of 50 of the 813 rows where Shopify is "not held" while another platform holds the item found 41 with a Shopify counterpart, 82% (69% to 90%): 12 held directly, 29 held differently (`domain/review/shopify-not-held-sample.md`, 5.8 million). Merged: established 149, varies 299, inferred 193, disputed 25, open 1293, absent 1. Spent in all: 1,076.0 million. The founder's notes: Shopify serves needs at a higher level of abstraction, so a vocabulary absence must not read as a capability absence, nor a name-based pairing as an equivalence; maturity of variability is a measure, not a decision; observed-sh is read through its own structure, not by search. |
| Capture requests for Zid's and BigCommerce's schemas, where one could change a row | With the brief |
| The file linking each decision to the domain items it rests on (`architecture/depends.tsv`, written from the decision side), its impact check, and the veto list | Written (`61b64ae9`): 48 links; `method/domain_impact.py` and `method/veto_list.py`, tested. The Knowledge Map page's domain views (per area, and what is open) are built (`642b987b`) |
| The independent review of the domain's records and their areas' cells | Done: every hub's, and the whole's (`review/whole.tsv`), each taken; E3 and E4 recomputed, and Q3 rescored |
| The architecture plan finished, and reviewed by an agent that made none of it | Re-based on the class (`eeabab64`), reviewed (26 findings) and the review taken (`a0f5e86a`). Decision 1 is open until launch planning (the founder, 15 December; APG-11) |
| GM: the report, stating what is read and what isn't with the accuracy probe's rates; the Knowledge Map's page; the veto list, generated from `architecture/depends.tsv` (only the rulings that bind a domain item); the orientation page | |

**After GM: the one queue, in order** (the founder, 15 December: one method, no parallel artifacts, nothing left behind). Each item names its source of truth, and nothing else is open:
1. **The need-first method.**
   - A reading guide for observed-sh, written from its own documents and structure.
   - The domain's brief (`briefs/DR-domain.md`), template and checker changed together: a row's need is read before its item, and a cell may say the need is served another way and name the way.
   - Every existing row migrated under it, so no row stays under the old rule: Shopify's 813 "not held" cells first (`domain/review/shopify-not-held-sample.md`, 82% measured held), then the other platforms' "not held" cells, sampled first.
   - Then GM's counts measured again, and the variability readings' "how served" counted as a measure.
2. **The held pass's second stage,** under the same method: the cells still holding nothing (620 in `merged/cells.tsv`; Zid's first part measured at 59.3 million, about two and a half times its estimate's top), with the three cells the domain shows held (`domain/review/cells-held-in-domain.tsv`) and Q3's seven capability links left as readings (`q3/domain-rescore.md`).
3. **The rest of the qualities pass.**
4. **The omission review.**
5. **The independent review of the rest of the extent.**

- **Beside the queue:**
  - architecture, on the founder's go, in the order `architecture/plan.md` page one sets;
  - before S-08 runs, the scenario walk's checker and brief (`method/check_scenario_walk.py`, `studies/subjects/S-02/briefs/F-scenario-walk.md`) and the cause labels in `method/check_subject.py`, brought into line with the class first.
- **Held apart:** the product gaps (`studies/class-model/product-gaps.tsv`), each assessed on its own when the founder takes one up.
- **Superseded, and marked so:** `reports/GM-rulings.md`, by `reports/GM-veto-list.md`.

**Open gate:** GM, after the class's model's extent and the domain's records at its hub: its report with the Knowledge Map's page rebuilt from the model, and the founder's go on the architecture plan. S-02 has reached its end; the founder vetoed none of its rulings.

**Waiting on the founder, as of 15 December:** GM: the go on the architecture plan, and any veto from `reports/GM-veto-list.md` (`reports/GM.md`). The need-first method comes first after GM (the founder, 15 December), at the head of the one queue below. Everything below is decided or applied, and kept here for the founder's veto (the founder may veto any ruling at any time). The founder raised these changes on 12 December:
- **T6a and T6b, applied on the founder's go of 14 December, then replaced the same day by the founder's row re-basing the baseline on the class** (`founder-decisions.tsv`; applied to `PLAN.md`, `architecture/plan.md`, the fitness test and `subjects.tsv`; the needs no reference supports isolated in `studies/class-model/product-gaps.tsv`, PG-1 to PG-4). As they stood:
  - **T6a.** Decision 1's "C in every market at launch" is deferred to an arrangement per country, under the guard. The model is unchanged: an order's payment record is the same whoever holds the money, and a holder's ledger is a separate part (G3, S-01), as money's records show.
  - **T6b.** A subject stays on the model's path only where its answer changes a record's shape or states, a module, or a binding time: S-08, then S-05. The rest of the subjects' shape parts are read in the domain's records; their fillers, and S-06, are arrangements made when a country is entered (`studies/subjects/subjects.tsv`; `architecture/plan.md`, section 3).
- **T6c. The founder's other decisions.** Each row was reviewed for what it changes today (12 December). The fixes that needed no decision are made:
  - the effort and concurrency rows are stated in `PLAN.md`, section 3;
  - B1 to B8's routing is carried in `subjects.tsv`;
  - the start test is no longer proposed as a gate;
  - the 6.04 billion threshold is no longer credited to the founder.

  Decided on 12 December: the references witness by role, classified on the founder's four axes, with what Shopify and Salla share always kept. That replaces the architecture plan's equal-count ruling (`founder-decisions.tsv`). Also decided: cost reaches the founder per step, and nothing is added or widened without the founder's go (`PLAN.md`, section 8). The two rules credited to the founder with no row behind them (the gap rule, how a ruling is listed for veto) are the coordinator's method. The rows aren't re-marked: a later row holds, and each row is assessed on its merits before anything builds on it (`CLAUDE.md`). T6c is closed.
- **T7. Durable citations,** measured and settled as method on 12 December (`PLAN.md`, section 6, Evidence; section 11): new citations of observed-sh take its own form, and earlier ones are re-made as the decisions resting on them are read again. Kept here for the founder's veto.

*Settled on 28 October:*
- **The founder's evidence is in.** The founder's local agent took Salla and Zid as far as they can be taken:
  - Salla's runs are in observed-sa at `b0bd0b16`;
  - Zid's, BigCommerce's and WooCommerce's are in `other-product-class`, read from the founder's own repository (`CLAUDE.md`).
- **The rule for what remains** (method): a gap is pursued only if closing it could change the class's model or a decision (widened on 29 October), and a proportionate route exists. [`gap-assessment.tsv`](studies/subjects/S-02/gap-assessment.tsv) gives each gap's verdict.
- **The scope:** MENA is the target, and Yemen is one market among those. Neither Yemen's circumstances nor today's capacity becomes a permanent constraint without a justified reason (`founder-decisions.tsv`).

**Stage 4, S-02, what a market is.**
- **Its frame:** [`studies/subjects/S-02/frame.md`](studies/subjects/S-02/frame.md).
  - **Three root decisions,** from the platforms' own top-level statements: the store's own country; the markets a store sells into; and what binds per market, and who sets it.
  - **What it starts from:** 36 concerns of the concern map, and the pilot's statements on where each way of holding money is offered, copied into each platform's `recorded.tsv` by `method/seed_subject.py`.
  - **Its steps:** the pilot's five steps under Stage 4's changes; the Yemen row (step 6) and the scenario walk (step 7) for each root decision; an independent review; the quote check (`method/check_report.py`); and a short report for G3, with its cost against the budget.
- **Budget:** 700 million agent tokens, counted by `method/count_tokens.py` (the founder, 27 October). The first, 200 million, was passed by a quarter in phase A; the founder said to continue, and that the budget never costs evidence about the references (`founder-decisions.tsv`).
- **How its agents run** ([`method-report.md`](studies/subjects/S-02/method-report.md), what each run taught): no more than two at once, and since 30 October up to four (the founder, `founder-decisions.tsv`: fewer again if agents are stopped mid-run); each writes as it goes; a long reading list is split into parts, each read by a fresh agent that continues from the files, so no context grows large.
- **The founder's decisions of 10 October, F-00 to F-06 and O-01,** bind nothing (`founder-decisions.tsv`, the reset). What they raise comes with its evidence when a subject reaches it: O-01, which company contracts with sellers, in S-03; F-01, the company's ties, was routed to S-07's sanctions and screening; since 14 December it is a product gap, isolated and assessed on its own (`studies/class-model/product-gaps.tsv`, PG-4).

**For the founder:** the Knowledge Map's page, generated from the model by `method/km_page.py` (a draft until GM): https://claude.ai/artifact/Uv3UDubxT5GhFBPPzsFiYy. The orientation page, outside the repository: https://claude.ai/artifact/8fLCxo4JGKmGgPjXSpW1BN. It is updated at each milestone, and before anything reaches the founder. Version 16 (31 October, about 22:30) is rebuilt around the risk register above: what needs the founder, the path to GM, and cost against plan.

**Phase A is finished** for all five platforms (`method/count_tokens.py`; [`method-report.md`](studies/subjects/S-02/method-report.md), sections 2 to 4):

| Platform | Statements | How read | Agent tokens |
| --- | --- | --- | --- |
| Shopify | 588 | in full, in four agents: the help pages, the observed runs, the structures and the leads | 232 million |
| Salla | 310 | in full, in two agents | 126 million |
| Zid | 172 | from what is recorded, and the held pages a gap needed | 75 million |
| WooCommerce | 227 | from what is recorded, and the release's files on countries | 48 million |
| BigCommerce | 161 | from what is recorded | 23 million |

At phase A's end, the checker found every quote, 3,193 of them, and no error. With the briefs' inspections (30 million), S-02 had then spent about 534 million of its 700 million. The latest measure of its cost is under **Cost**, below ([the frame's budget](studies/subjects/S-02/frame.md#budget)).

**Since the evening of 27 October** ([`method-report.md`](studies/subjects/S-02/method-report.md), sections 9 to 11):
- **The second pass's parts are done:** RD1-S1 to RD1-S4, RD2-S1, RD3-S1 to RD3-S8. The coordinator ruled on the parts' candidates for a new point: two `who sets` points raised (S02-VP-91, S02-VP-92), and the rest left noted ([`b/second-pass.md`](studies/subjects/S-02/b/second-pass.md)).
- **Held evidence first.** The founder's local agent showed that the search tool had never read Shopify's admin and sign-up code, held in tracked archives. The tool now reads code bundles. Three parts read held files before any run:
  - **Shopify (A2-SH-H):** 35 statements, and its five gaps narrowed to what the runs in progress can show.
  - **Salla (A2-SA-H, A2-SA-S):** the dashboard's own definitions show which of its settings take a value per market. Seven sections do, each behind the feature `multi-countries`, on the Special and Pro plans.
  - **WooCommerce (A2-T):** its settings code.
- **Phase B is complete:** 75 points and 904 rows, every statement placed or noted, and the full check finds no error. The audit of the late parts' absences (A3-2) confirmed five and partly contradicted two.
- **Phase C compares the platforms on each answer of a point, one at a time,** after two dry runs ([`briefs/C-analysis.md`](studies/subjects/S-02/briefs/C-analysis.md)). Its parts are in [`c/parts.tsv`](studies/subjects/S-02/c/parts.tsv):
  - RD2 and RD3 are done: 56 points, 247 keys;
  - RD1's two parts wait for the founder's word on the handoffs.

  Most founder items ask one question, setting by setting: does it take a value per market, or once for the whole store? The register asks it once.
- **The usage limit stopped two parts at about 20:40 UTC;** their work was saved. The founder moved to Max x20, and both were resumed.

**The capture round (27 and 28 October)** ([`method-report.md`](studies/subjects/S-02/method-report.md), section 12). The founder's local agent ran H-006, H-007 and H-008, and observed-sh holds the runs at `f02a9da9f`. The founder relayed its notes, which went to the parts as leads. The parts recorded only what the run files and pages show:
- **Gap-closing, two parts (A2-SH-R1, A2-SH-R2):** 125 Shopify statements.
  - G10 and G11 are answered. A sign-up that chose the United States from a network traced to Yemen made an American store. The checkout's address form is held for five more countries.
  - G09, G12 and G13 are narrowed to G14 to G16, which only Shopify can answer: whether a change of country is checked after it saves; markets per plan; business types for Managed Markets. Shopify Payments stops at a valid SSN or ITIN.
  - The local agent's five pointers to held evidence are recorded.
- **Phase B's capture round, three parts:** every new statement placed or noted, 906 rows, and the full check finds no error.
- **A method ruling:** a key that every platform lacks or doesn't state is `no difference`, a commonality the references don't carry (the local agent's recommendation, and C-RD2's problem 3).
- **Phase C again on the touched keys (part C-R), done.** Four keys changed: two `the whole store` keys (S02-VP-57, S02-VP-63) and S02-VP-26's `a group of customers` became commonalities, and an app's value per market became a founder item (S02-VP-86). RD2 and RD3 hold 247 keys. 72 founder items, 61 of them S-02's own, in 46 wordings; 20 keys are kept open.
- **Handoffs:** H-006 to H-008 are marked done, at the commit, in [`handoffs/README.md`](handoffs/README.md).

**Salla and Zid (28 October).** Two gap-closing parts read the founder's local agent's captures, recording only what the files show:
- **Salla (A2-SA-R):** 75 statements, from the runs for H-001 to H-005 at observed-sa `b0bd0b16`.
  - **Answered:** G03 and G04.
  - **Narrowed:** G01, G05 and G07, into G16 to G18.
  - **Left:** seven. Salla refused the multi-market activation, and the UAE verification waits on Salla's review.
- **Zid (A2-ZD-R):** 39 statements and 13 absences, from a public demo store and a development store, both without Zid's markets screens.
  - **Answered:** 10 gaps. Seven of those answers rest on absences from the dashboard's complete route list: it holds no page under a market for those settings.
  - **Narrowed:** 10 gaps, into G24 to G33. Only G30 (who checks a store's country after it changes) stays open, for RD1's analysis. The others can't change an S-02 decision, or belong to a later subject (S-03, S-05, S-07).
  - **Closed:** 3, which can't change a decision.
- **The audit of Zid's absences (A3-ZD-R):**
  - **Confirmed: 12.** The market's own page and its code hold only its name, countries, currency and publication, and no setting's page names a market.
  - **Contradicted: 1, on countries.** Zid's cities answer covers 173 countries, more than the 162 a store's address offers.
- **Phase B's round is done,** in five parts ([`b/second-pass/parts.tsv`](studies/subjects/S-02/b/second-pass/parts.tsv), [`method-report.md`](studies/subjects/S-02/method-report.md), section 13). The full check finds no error and nothing unplaced: 75 points, 923 rows. The coordinator's rulings are in [`b/second-pass.md`](studies/subjects/S-02/b/second-pass.md).
- **Phase C is complete** ([`method-report.md`](studies/subjects/S-02/method-report.md), section 14). The full check finds no error.
  - **Keys:** 361.
  - **What follows:** 53 commonalities; 17 bound per market; 33 kept open; 116 left to the build; 142 founder items, in 90 wordings (143 after BigCommerce's and WooCommerce's round).
- **Two container restarts on 28 October** stopped two parts each time. Both resumed from their transcripts, and nothing was lost.
  - **What the logs show:** the platform moved the idle session onto a new VM. It wasn't memory, and it wasn't the disk.
  - **The disk** is now at 76% of the allowance, from 86%, after 4.2 GB of obsolete copies and caches were deleted.

**S-02's end (29 October, overnight; [`method-report.md`](studies/subjects/S-02/method-report.md), section 15).** Agents drafted each step from its brief, and the coordinator checked each before the next built on it. Nothing was decided for the founder.
- **The register** ([`register.tsv`](studies/subjects/S-02/register.tsv)):
  - the founder items, 143 after BigCommerce's and WooCommerce's round, asked as nine decisions: 85 items in D1 to D7, and D8 and D9 from the Yemen row's product gaps;
  - 58 items moved to the subjects that own them;
  - five engineering constraints.

  Both checks are clean: every item answered or moved once, and 803 citations.
- **The Yemen row** ([`yemen-row.tsv`](studies/subjects/S-02/yemen-row.tsv)): 49 rows, each fact checked against its quote and read with `corrections.md`.
- **The scenario walk** ([`scenario-walk.tsv`](studies/subjects/S-02/scenario-walk.tsv)): 51 scenarios. 41 cost a setting and 9 one module. 1 is a redesign: data held in-country, a hypothesis for S-08 (since 14 December a product gap, PG-3).
- **Designs beyond the references,** for D8 and D9 ([`designs.tsv`](studies/subjects/S-02/designs.tsv)): 11 sources, captured in `evidence/designs/`. They changed both recommendations.
- **The independent review** ([`review.md`](studies/subjects/S-02/review.md)): 24 findings, 9 of them must fix. All are resolved after its re-checks.
- **No container restart while the session worked overnight.** A third restart came at 05:00 UTC on 29 October, while the session sat idle with nothing running. It lost nothing.
- **BigCommerce and WooCommerce (05:00 to 06:40 UTC; [`method-report.md`](studies/subjects/S-02/method-report.md), section 16):** the founder's local agent pushed them (other-product-class at `3f2438f3`). Gap-closing read the ten gaps that could change a decision: 2 answered, 7 narrowed, 1 left ([`gap-assessment.tsv`](studies/subjects/S-02/gap-assessment.tsv)). Phase B placed the 43 statements, and phase C ran again on the 20 points they touched. No decision changed. S-05's question on the tax on Sharrwah's fees takes five options, and Avalara's item is now bound per market: 143 founder items, 85 asked and 58 moved. The round cost 45.5 million.
- **WooPayments with an account (10:45 to 11:15 UTC):** the founder's local agent pushed test and live WooPayments accounts (other-product-class at `0d79b794`). They qualify D2's confirmed fact: an account's country can't change, and a move makes a new account. D2's recommendation stands, and only its wording changed. G09 is answered and G10 narrowed into G13, for S-03. The round cost 10.5 million.

**Earlier:**
- **Phase B's first pass is complete** ([`method-report.md`](studies/subjects/S-02/method-report.md), section 7): 73 variation points, each with a row for every platform, 671 rows, in [`variation-points.tsv`](studies/subjects/S-02/variation-points.tsv) and [`variants.tsv`](studies/subjects/S-02/variants.tsv). The full check gives no error.
- **The absence audit is complete** (section 8): 24 claims; 19 confirmed, 3 partly contradicted, 2 contradicted; 122 statements added. Two capture requests are narrowed ([H-002](handoffs/H-002-observed-sa-onboarding-countries.md), [H-007](handoffs/H-007-observed-sh-store-country-sign-up.md)), and three tools fixed to see held evidence they had missed.
- **Gap-closing (phase A2) is complete** ([`method-report.md`](studies/subjects/S-02/method-report.md), section 9; [`a2-parts.tsv`](studies/subjects/S-02/a2-parts.tsv)): 22 parts, 121 rows, 118 of them given statements and 83 with no gap left; 1,165 statements; 337 million. Its live pages are captured, and every quote is found; twelve are ruled on after review. 49 gaps remain: 15 for the local agent, in H-008 (new) and H-002 and H-005 (extended); 34 for the founder.
- **The render fault:** the browser in this session failed some sites' scripts, so BigCommerce's Help Center and Zid's sites rendered empty or as an error text; agents read zid.eg's Terms from a source that held the Saudi Terms. The tools now fetch each request outside the browser, open what a click shows, and tell a page's source from what it shows. 32 pages are held again as they render; Zid's audit of G03 was redone (for Egypt, the contract is with Zid Egypt, under Egyptian law). Every capture run now has its README.
- **Cost:** 1,638 million agent tokens at 11:15 UTC on 29 October, with the WooPayments round's 10.5. That is 1,582 at the end of the night, inside the projection of 1,500 to 1,600, and 45.5 for BigCommerce's and WooCommerce's round. The coordinating session's own tokens since S-02 began: 975 million ([the frame's budget](studies/subjects/S-02/frame.md#budget)).

**The intent's own work (29 October, from 11:15 UTC):**
- **The plan change** was read by an agent that made none of it ([`reports/plan-change-check.md`](reports/plan-change-check.md)): 26 findings, 15 of them must fix. All 15 are fixed, and 10 of the 11 optional ones; the eleventh, that S-02's re-status ran in the session that folded the change, is said to the founder.
- **S-02's register** is re-statused under the intent: its nine decisions and five constraints are engineering's rulings, listed for the founder's veto; E5 is ruled. [`reports/S-02.md`](reports/S-02.md) is replaced by [`reports/intent-review.md`](reports/intent-review.md).
- **Cost:** agents 19.0 million (the extent brief's inspection 4.2, the plan-change reading 9.6, the register's re-status 5.2); the coordinating session 64.5 million. The coordinating session's own tokens since S-02 began: 1,052 million.
- **PR #8** (S-02 and the intent) is ready to merge on the founder's word. The work continues on the same branch. Once PR #8 is merged, the branch restarts from `main` and Stage 4A goes in a new pull request.

**Stage 4A, in the fresh coordinating session (from 23:41 UTC on 29 October):**
- **The evidence is set up** as "To resume" says: observed-sh and observed-sa cloned since 5 October, with `b46731d0` and `145f137` present; other-product-class cloned whole from the founder's repository, at `0d79b794`, so the mirror branch is no longer needed here (said to the founder); the WooCommerce release checked against its sha256 and unpacked. `method/check_surface.py` exits 0.
- **The orientation page** is rebuilt for the intent and the work's place now, and published to the same URL (version 4); then updated for the founder's change of 30 October, folded at `7ad5cfda` by the session that folded the intent (version 5: GM brings the architecture plan for the founder's go, and line (3) is out). Its 241 links resolve at their commits, and its 41 quotes are found on their pinned lines (`method/check_report.py`, on a markdown rendering of the page).
- **The brief's inspection** ([`inspection-B.md`](studies/class-model/inspection-B.md)): 19 findings, 13 must fix. The coordinator re-ran its counts, which all hold, and took all 19. The brief is rewritten:
  - **a scope step** first: every concern of the five platforms in one domain (`studies/class-model/scope.tsv`);
  - **per domain:** the anchor, then the mapping parts onto the model so far, then a back-fill;
  - **per-statement evidence,** with fixed tokens, keys and placement tests;
  - **rulings** on Q1's unclear candidates.
  Two scripts go with it: `method/class_slice.py`, which prints what a part reads, and `method/check_class_part.py`, which checks a part and derives each cell's places, scopes and gaps. The same inspector is re-inspecting the rewrite before anything runs.
- **The re-inspection** (same file, "Re-inspection (30 October)"): 17 of the 19 findings resolved, 16 new (R1 to R16). The coordinator fixed the seven it set before the dry run, and four of those it set before the full run (R3, R6, R7, R13), and tested each fix on the inspector's own fixtures. Open before the full run: R10, splitting domain C's anchor by area.
- **The scope part is done and checked** (`studies/class-model/scope.tsv`, with its notes): A 110, B 40, C 218, D 98, E 98, F 72, G 16 concerns; one match split by intent (M-055). Domain C will need its anchor split by area: its 218 concerns hold payments' 112.
- **The review brief's inspection** (`studies/class-model/inspection-R.md`): 15 findings, 10 must fix, all applied. On the way:
  - Arabic searches read ة as ه and ى as ي, and take singular and broken plural;
  - `own-service` needs a statement naming the maker, since a brand in a product's name doesn't;
  - the checker flags joins not made;
  - `class_slice.py uncited` lists what no cell cites.
- **The architecture plan's draft** (`architecture/plan.md`), with its first part to confirm with the dry run's review.
- **The dry run's parts are done** (`studies/class-model/parts/`): `B-anchor` (25 capabilities from 22 concerns), `B-woocommerce` (8 concerns, 3 capabilities added) and `B-backfill-woocommerce` (six cells). All pass their checks. Domain B now holds 28 capabilities: 27 `class`, 1 `slot`. What each run taught is in [`method-report.md`](studies/class-model/method-report.md).
- **The dry run's review** in two parts: the cells (62.1 million) and the structure (26.7 million). 24 findings, 6 must fix, and 12 conventions. The coordinator's rulings, every finding taken, are in [`review-dry-run-rulings.md`](studies/class-model/review-dry-run-rulings.md). The conventions are in the extent's brief, and the checker carries the new tests.
- **The corrections** (22.0 million) applied the rulings to domain B's three parts, which all pass. `method/class_merge.py` merges them into `studies/class-model/merged/`: 29 capabilities, 27 `class` and 2 `slot` (NFTs and token-gating; memberships), with 0 problems. It also derives architecture's index, exact where cited and by landing otherwise.
- **The orientation page** is updated for this milestone (version 7): the dry run's result, the cost and its projection, and engineering's rulings since the last report, for veto.
- **The cost is well past the budget's pace.** 213.9 million of 250 spent, and a projection of about 700 million to a billion for the whole extent ([`method-report.md`](studies/class-model/method-report.md), section 7). By the founder's standing decision of 27 October, the work goes on, re-planned to read the same evidence at less cost:
  - parts small enough that no context passes about 200,000 tokens;
  - candidate statements listed by script;
  - the final review by risk.

  Re-measured after the next two domains. Told to the founder on the orientation page.
- **Since the dry run:** all seven domains are complete for all five platforms, and merged with no problem (`9d204b46`; method report, section 15): 347 capabilities (A 48, B 33, C 93, D 70, E 43, F 47, G 13), every one of the 652 concerns landed once, and 1,735 cells. 328 are `class`, 16 `slot` and 3 `open: unplaced`. The merge leaves 175 flags for the final review. Concerns were moved to the domain that holds the same thing: Zid's bundle offers to B; Native Hosting to G; Zid's wallet, its wallet deduction and Zid Assurance to A; WooCommerce's address autocomplete and Zid Voice to D. Where a cell rests alone on a statement counted in two domains, it stays `core` where the statement's words belong and `shows` elsewhere, unless the statement names several things, which count in each (method report, sections 11 to 15). An anchor searches every domain before adding a capability. The Knowledge Map's page has its generator and a draft of the whole merged model for the founder (https://claude.ai/artifact/1xSBe65ac2YACpBmNx6xLS), and the orientation page is at version 9: the merge, the cost and projection, and the rulings since version 8 for veto. Q3's check and the final review have their briefs and scripts, inspected (`inspection-Q3R.md`). The subjects' points are placed, all 98 (`studies/class-model/points/`; method report, section 16): 61 landed, and 50 conflicts settled by the coordinator as 43 model amendments, 4 dismissed and 3 kept open, none for the founder; the amendments cite the subjects' own statements, and moved 21 capabilities' kind or count. Q3's check runs next. About 790 million agent tokens spent by 12:45 UTC. The projection is about 1.1 billion for the whole extent (method report, section 15).
- **Q3's check is done, and it exposed a gap in what the model read (30 October, 13:00 to 15:15 UTC):**
  - **The check:** all 260 rows placed with 0 problems (`studies/class-model/q3/`, 14 batches). The Knowledge Map's 179 questions: 128 covered, 20 partly, 31 beyond the class. The 81 payment rows: 35 covered, 14 partly, 32 beyond the class. No whole row is a miss. 13 parts of rows are candidate misses: 3 held (tipping, a payment test mode, an agent's identity linking) and 10 not held. 59 of the 347 capabilities are asked by no row (`q3.py unasked`). The checker now:
    - cites a decision as `founder-decisions <date> <gate>`, with `#k` where several rows share them;
    - gives a row answered whole by a decision in force the `when` `decided`;
    - has a subject that has run answer only through its register.
  - **The gap:** Q3's batches had searched the concern map only. A first search of observed-sh found Shopify's return rules held, though the concern map has no statement on them. On the founder's decision of 30 October (what is held is read through the repositories' guides and indexes first), the coordinator measured what the model read against what is held (`studies/class-model/held-vs-read.md`):
    - the model reads the concern map, finished on 12 October, and nothing captured since;
    - it never read Zid's, BigCommerce's or WooCommerce's admin structures in other-product-class, nor 78 of Shopify's 125 structures and 106 of Salla's 137;
    - 658 of its 1,735 cells hold nothing.

    The coordinator's miss: the extent's plan built the model from the concern map without checking it against what the repositories hold today.
  - **The held pass closes it** (`studies/class-model/briefs/H-held.md`; `held/selection.tsv`). Its inspection (`inspection-H.md`: 16 must fix, 21 should fix, 9 notes) was taken whole, and the selection, the builder, the brief and the checker were rebuilt. It now holds 16,368 entries in 135 batches of 47 to 195: Shopify 7,614, with Editions, Salla 6,310, Zid 1,551, WooCommerce 745 and BigCommerce 148. Help titles, single app listings and the developer changelog go to the second stage, by cell, on every platform. A dry run of two batches (BC-1, ZD-1) runs first, reviewed against its sources by an agent that made neither; the other batches' effort is set from that review. Earlier wording, kept for the record: Every entry of each platform's unread self-descriptions is listed by script (14,889 entries in 22 batches: Shopify 8,880, Salla 4,207, Zid 1,403, WooCommerce 257, BigCommerce 142) and placed by agents on a capability, as new, or out of scope. The coordinator amends the cells' evidence from the placements (`method/held_amend.py`), makes the new capabilities, and merges again.
  - **Then:** a second stage reads the cells still holding nothing against the held pages: the admin as captured, then help and docs. Q3's 13 candidate misses are checked against everything held (`briefs/Q3-misses.md`, under inspection). Q3's rows the amendments touch are placed again.
  - **The evidence map** (`studies/class-model/evidence-map.md`) is every reader's entry point: one page pointing to each repository's own guides and ledgers, with their coverage counts (`held-vs-read.tsv`, kind `ledger`) and the tools' known faults. Capture stays the exception, only where a gap could change the model or a decision.
  - **The dry run** ran at `high` (BC-1, 147 entries, 7.9 million tokens; ZD-1, 153 entries, 13.8 million; `held/<platform>/placements-*.tsv`). Its review runs in six parts and a join, at `max`, by agents that made neither batch, on a brief inspected first (`briefs/H-review.md`; `inspection-HR.md`: 7 must fix, 8 should fix, 6 notes, all taken). Each line is refuted against the strongest other placement, and each miss gets a cause and an effect. BigCommerce's three parts are in (`held/review-H-R1` to `R3`, 54.4 million):
    - **R1, the channel catalog and contracting entities:** 50 misses on 22 of 36 lines, 40 of them the brief's. The held terms page names Feedonomics Holdings, LLC among Commerce's affiliates and subsidiaries, so the Feedonomics cards are `own-service`. Three of the model's cells had read this as a gap. BigCommerce's "Extensions" are services a third party develops and Commerce provides, not apps its company makes: a homonym on CM-APP-011.
    - **R2, the payment gateways:** 50 of 59 lines miss something. The 44 gateway rows are `core`, since the article calls them "BigCommerce gateway integrations"; BigCommerce Payments is `shows`; 15 rows also hold recurring payments, whose cell held nothing; 22 readings misquote.
    - **R3, the plan table, settings and tax services:** 71 of 84 rows stand; 4 misses change a count. MCP belongs on CM-AIA-005, and file access on CM-CNT-001, not new.
    - **Zid's parts and the join** (`held/review-H-R4` to `R5b`, `review-H.md`): ZD-1 far better than BC-1, with 57 misses in 167 rows; Zid Ads and Zid Voice are `shows`, and the store conditions pages are listed under are scope. In all, 458 rows on 318 lines: 186 lines stand whole; the misses are 55% the brief's, 40% care, 5% the evidence; 92 rows are important details. The review cost 119.6 million.
    - **Settled:** the coordinator's rulings M-1 to M-14, each for the founder's veto (`held/review-H-rulings.md`); both batches corrected (`b107cb2b`); the checker catches most of the recurring misses; H-held.md rewritten (`657cd861`), now under inspection (`inspection-H2.md`).
    - **Effort,** by the join: `xhigh` for entries whose own words name what they are, where care missed an important detail on about 10% of lines in both batches; `high` for fields of rows and cards and for routes by name. A calibration tests it before the other 68 batches run: 82 such entries placed again with the rewritten brief at `high` and at `xhigh`, compared with the corrected batches (`method/held_calibrate.py`; baseline, the dry run itself: 31 of Zid's 42 entries whole, 33 of BigCommerce's 40). The model stays unchanged until it finishes, then takes BC-1's placements, four new capabilities (display settings, social sharing, URL structure, customer referrals) and the review's cell corrections.
  - **The calibration** (`held/calibration.md`): 82 entries placed again under the rewritten brief, at `high` and at `xhigh`. `xhigh` cost 1.6 times as much on Zid's pages and 2.4 times on BigCommerce's settings, and missed the same details, or others like them, each a capability whose cell holds nothing that no lead showed: effort isn't the lever, search is. The batches run at `high`. H-held.md's third version (`71d4f013`) takes the rewritten brief's inspection whole (`inspection-H2.md`: 8 must fix, 15 should fix). Its leads also come from capabilities' own names and print in a stable order, its lookups always run, and M-6 is narrowed: a child takes its parent's line only where it is a kind of the parent's thing.
  - **BigCommerce is in the model** (`0814b925`): BC-1's corrected placements, 193 evidence rows for 76 cells. 14 cells that held nothing are held, and 15 changed placement. Four capabilities are new from held entries: display settings (CM-SFR-015), social sharing (CM-SFR-016), URL structure (CM-CNT-010) and Zid's customer referrals (CM-LOY-008). Four cells are corrected from the rulings M-1 and M-2. Zid's ZD-1 is amended with Zid's other batches.
  - **Coverage, measured again** (the plan's new rule, 30 October): observed-sh advanced to `d6418cdc2` with Shopify Editions, whose 1,530 feature headings joined the pass. The founder's local agent is capturing eight more kinds of Shopify evidence over about four hours, starting with a corrected Editions structure: Editions by area, the merchant changelog's 1,341 posts not held, the product taxonomy, payments and trust documents, localised pricing, shopify.dev at API 2027-01, shopify.engineering and open-source repositories. Shopify's batches touched by them (Editions SH-50 to SH-57, the changelog SH-30 and SH-31, the plan pages SH-39 to SH-41, the developer docs SH-21 to SH-25) wait for the pushes; the measure runs again when they land, and each new structure is routed by what it is: the held pass for the platform's self-descriptions, the architecture plan for engineering writing and code.
  - **The running order,** by where cells hold nothing most often: Zid (ZD-4 to ZD-13), WooCommerce (WC-1 to WC-7), Salla (63 batches), then Shopify (57) after the pushes. The batches not yet run were cut again at about 100 entries, at most 130 (`held_entries.py batches --size 100 --min 0.8`), since a batch's context grows with each entry it places and every request reads it again: Salla's 63 run from 80 to 130 entries; Shopify's are cut again after the pushes. The first two batches under the third version are checked and committed:
    - **ZD-4,** 195 of Zid's routes: 7.5 million tokens, about 38,000 an entry. Beyond ZD-1, 5 cells would change, 4 of them from holding nothing: local delivery and pickup in store, from the pages' own words, WhatsApp opt-out as marketing consent, and the chargeback dispute response, the last two settled by the dashboard's locale strings. Its one new thing, Similar products, is CM-MKT-023, product recommendations;
    - **WC-1,** WooCommerce's free extensions for three countries, 75 entries: 5.7 million, about 76,000 an entry. 7 cells would change, one from holding nothing, and 3 new things (speed, backups, scheduled posts) wait for WC-2 and WC-3. The coordinator corrected two of its calls: Jetpack's 'Keep your store online' is no reliability line, and ShipStation's labels and fulfilment are `extension-point`, a third party's feature through WooCommerce's extension (M-8).

    Each check found something: the routes had no leads at all, since the leads no longer read a route's path; the checker's quote test didn't reach the files a reading cites; and the two corrections above. All are fixed, and H-held.md is at 3.1 (`a10fb447`), with a compact view of a lead's cell (`held_entries.py cells`). Under it, WC-2 followed WC-1's lines at about 55,000 an entry, and found that the structure's item labelled EG is the YE store's list again, since the run's request to set Egypt was refused (`evidence-map.md`). ZD-5 cost about 74,000 an entry, since more of its routes' pages were read, and made three more of Zid's cells held. The batches not yet run were cut again at about 100 entries.
  - **The projection, measured** (method report, section 18): about 1,320 million spent by 21:30 UTC; the held pass's other 15,245 entries at 650 to 1,150 million by the kind of list; the extent in all about 2.3 to 3.0 billion, against a budget of 250 million. That is above the 1.8 to 2.4 billion the coordinator gave at 19:25, whose re-planned held pass of 250 to 500 million the batches under the rewritten brief disproved. The work goes on, re-planned to cost less, by the founder's standing decision of 27 October. No higher plan is needed so far.
  - **Since then** (section 18, re-measured at about 22:00 UTC): WC-3, ZD-6, ZD-7, WC-4 and ZD-8 are checked and committed, each the first of its kind: settings about 94,000 an entry, plans 90,000, flags and permissions 50,000 to 56,000, payment providers read with the release's code 180,000. About 1,374 million spent; the extent about 2.4 to 3.1 billion. Each check found something: WooCommerce's providers' selection rule missed two lists (56 entries added, WC-5 to WC-8 cut again); saved payment methods were on the wrong capability; a maker tag no merchant sees isn't a maker statement (ruling); and permission lines read from another structure's code were dropped. Since then, up to four at once (the founder's decision of 30 October): ZD-9 to ZD-11, WC-5 to WC-8, SA-1 and SA-7 are checked and committed. **WooCommerce's batches are all placed** (801 entries). Each check found something:
    - the leads read a plan's name as a policy's words (fixed), and a policy's key now leads by its words;
    - the build's WooCommerce settings parser took a neighbour's fields (95 entries rebuilt, placed lines mapped by file and line);
    - WooPayments is `shows` where its onboarding says it isn't supported (EG, OM, SA, YE), and an empty suggestion category is `shows` (rulings);
    - a released flag off by default with no toggle is `shows` (ruling);
    - the quote test reads archive records a reading cites, so Salla's bundle quotes are tested.

    **Zid's batches are all placed too** (1,551 entries; ZD-12 and ZD-13 since). Salla's SA-2, SA-3, SA-5, SA-6, SA-8, SA-9 and SA-32 are checked and committed since: its App Store routes, changelog and plans pages, more dashboard routes and the first plan gates. They cost 45,000 to 149,000 an entry and changed one cell each at most, since the concern map had read most of what Salla's pages say. Each check found something:
    - a heading of salla.com's public site over several capabilities' pages is `out`, and the changelog is CM-ONB-003 (rulings);
    - a store's llms.txt is CM-CNT-007's and `shows` on agentic commerce, so Zid's three llms.txt lines are corrected (ruling);
    - a line that only one market's plans page holds takes that market as its scope: the Saudi pages hold a yearly discount and four comparison rows the UAE pages don't (ruling);
    - Salla Chat is `shows`, since its page says it is closed to new subscribers; its cell, and two others, are read again at Salla's amendment;
    - an entry of Salla's route structures stands for every item with its app and path, and the brief now says how to find them; the brief's account of the plan gates' columns is corrected;
    - `canvas`, proposed as new, is Mushammir Studio, a landing-page builder, by its own code.

    New things to decide with every platform's since: Bullet Delivery, Product certificates and Custom Product Fields (Salla), and Zid POS's employee attendance and commission.

    **Zid's and WooCommerce's amendments wait** until Salla's and Shopify's batches are placed: several of their new things may be held by other platforms too (speed and caching, a payment service's test account, direct debit, a dashboard's search and demo store), and are decided once, with every platform's entries. No later batch reads their cells. Since then, to about 00:50 UTC on 31 October: SA-4, SA-11 to SA-13, SA-20 to SA-22, SA-24 to SA-27 and SA-33 to SA-36 are checked and committed. Salla's plans pages, plan gates, export columns, invoice settings and store verification are placed whole.
    - **Cells changed:**
      - Salla's sales attribution and product cost gain `core`, from its export and importer fields;
      - custom apps gain `extension-point`, from the partners' portal's private apps;
      - identity verification gains `core`, from its own owner check by an Absher code;
      - so do taxes on its own charges;
      - the AI connector and product feeds to TikTok gain `extension-point`.
    - **Rulings** (`held/review-H-rulings.md`):
      - a card line in a page's two languages is one thing;
      - a services marketplace's category is CM-PTN-005's;
      - an export's column or an importer's field is `core` on the data it holds;
      - a container over the whole admin, or over several of its sections with no title of its own, is `out`;
      - a second line on an address is for a page that is itself two things.
    - **Tools** (`method/held_entries.py`):
      - `show` prints each route entry's items, their bundle record and the code at their path: SA-11 cost 262,000 tokens an entry, SA-12 91,000 with it;
      - the build keeps a nested list's named parents, which adds 21 Salla entries to batches not yet run;
      - the quote test opens `.jsonl` files and paths with `@`.
    - **Running at 00:50:** SA-14, SA-23, SA-28 and SA-37, all checked since.
  - **Since 00:50 UTC on 31 October, to about 03:10:**
    - **Salla:** SA-1 to SA-42 and SA-44 to SA-48 are placed and checked.
      - Rulings since:
        - things a page names only in a list take no line;
        - a second line follows the page, not the link's words;
        - a portal permission is a gate on the user, so SA-30's three group lines that rested on one are dropped.
      - The settings centre is rebuilt with `nodes:section`. Each entry now carries its section's answer: links, gates, plan gates, controls and options. A setting held in each store's answer is one entry, so the centre has 715 entries, not 1,298. SA-48 is re-keyed, and SA-49 to SA-57 are cut again.
    - **Shopify's selection** for the founder's eight new kinds of evidence:
      - Editions from each page's data;
      - every merchant changelog post;
      - pricing on the 18 English-language and 3 Arabic sites, since the other 40 state the same lines in their own languages, as measured;
      - the CLI and extension targets in their latest words.

      Shopify has 10,286 entries in 103 batches. A structure of 300 entries or more has batches of its own (`batches --alone 300`), and its later batches run side by side once its first is checked.
    - **Tools:**
      - `held_entries.py earlier` prints the lines earlier batches gave an entry's own keys;
      - the rules `files:`, `label:`, `prune:`, `wrap:`, `pick:`, `name:`, `merge:`, `latest:`, `group:`, `long:` and `nodes:`;
      - the quote test reads Arabic vowel marks.
    - **The projection, re-measured at about 02:45** (method report, section 18): about 2,360 million spent and 11,110 entries left, so the extent is about 4.0 to 5.0 billion.
    - **Running:**
      - SA-43, the rest of the portal's menus;
      - SA-49, the settings centre after Orders and Products;
      - SH-8, the admin router's first batch;
      - SH-34, the changelog's first.
    - **Next:**
      - SA-50 to SA-56 side by side once SA-49 is checked, then SA-57;
      - each of Shopify's large structures' first batch (SH-50 Editions' page data, SH-68 pricing, SH-1, SH-5, SH-19 and the other starts), then their later batches side by side, four agents at a time;
      - then the new things, decided across platforms, and the amendments.
  - **Since 20:00, to about 21:00 UTC on 31 October: the inspections, and the qualities pass.**
    - **The second stage's inspection** (`inspection-S2.md`, `38e7501f`) found 25 things and 7 notes.
      - The 4 must-fix findings were confirmed by the coordinator against the code and the evidence:
        - a capture's passage held outside its `text.txt` can't be cited as the brief said;
        - `not-held` took a gap row that names a whole surface;
        - two rows on one passage landed with the first row's support only;
        - a miss landed with its agent's own reading.
      - A build agent is taking every finding as the inspector wrote it, tested on the inspector's fixtures, with the coordinator's decisions on S2I-5, S2I-11, S2I-19, S2I-21 and S2I-30.
      - The stage now also reads the 85 held cells whose statements state no placement, so it covers 705 cells. S2-R2 is rewritten for it, in plain words.
    - **The architecture plan's review** (`architecture/plan-review.md`, `58b26cbe`) found 21 things, 4 must fix. The main one: the plan decides two things (every amount points to a currency entry, decided before S-09; each part owns its records) and listed neither for veto.
      - An agent is taking every fix into the plan, with a section 7 of its decisions in plain words, and `PLAN.md`'s rule on subjects not yet run gains an exception for the cheapest step that keeps a variation point open.
    - **The founder asked what defines a quality and how qualities were inventoried.** The coordinator's answer found that they never were, as such: they were a by-product of the capabilities, under a definition closed to four kinds, and most of the 3,881 rows are prices, fees and plan allowances.
      - `PLAN.md` now has a qualities pass, by ISO/IEC 25010:2023, with isolation between stores, where data lives and identity named (`e8f3a78f`). It is listed for the founder's veto.
      - Its brief is being drafted (`briefs/QL-qualities.md`).
    - **The omission review's brief** is being drafted (`briefs/O-omission.md`).
    - **Since about 21:00:**
      - **The architecture plan is revised** with every finding of its review (`afa4f0b8`). Its section 7 lists its three decisions in plain words, for the founder's veto:
        - every amount points to a currency entry, decided now;
        - each part owns its records;
        - Zid, BigCommerce and WooCommerce are graded as three of the five references.

        `PLAN.md` gains the exception for the cheapest step before its subject runs. Its risk 5 is brought up to date: Zid, BigCommerce and WooCommerce have 20, 15 and 14 observed runs.
      - **The extent is re-measured** (`method-report.md`, section 18): about 5,420 million spent, and about 6.3 to 6.9 billion projected. That passes 6.04 billion, so it went to the founder.
      - **The omission review's and the qualities pass's designs are decided** (`O-omission-design.md` section 11, `QL-qualities-design.md` section 12). Their tools wait for the second stage's fixes, since they share scripts.
      - **The qualities pass reads the held cells' qualities** the second stage doesn't: Shopify's `compliance-reports`, `status-page`, `legal-documents` and `dev-changelog`, and Salla's `com-policies` and `partners-legal`.
      - **Running:**
        - the second stage's fixes;
        - the final review's brief and selection, brought up to the held pass (`briefs/R-extent.md`, `R-extent-design.md`, `method/review_select.py`).
    - **Since about 21:30:**
      - **The second stage's fixes are committed** (`3391c0ec`). They were tested on the inspector's fixtures, and the coordinator's own runs on the real repository were unchanged where they should be.
      - **The part list is written** (`held/s2-parts.tsv`, `29608133`): 9 parts, 705 cells.
      - **The final review's brief and selection are brought up to the held pass** (`589c6930`), and its open questions are decided (`R-extent-design.md`, section 8).
        - It selects 1,599 items in 55 batches.
        - Its estimate is 220 to 500 million tokens with the coordinator's checks and corrections, an assumption. Before the review runs, it is re-projected with the second stage's measured rate and brought to the founder, with the lean selection beside it.
      - **GM's veto list now holds every ruling made since its draft,** in plain words:
        - what a quality is, and the qualities pass;
        - the cheapest step before its subject;
        - S2-R3 to S2-R7, QL-R1 to QL-R9, O-R1 to O-R5 and R-R1 to R-R5.

        It points to the architecture plan's section 7 for the plan's own three.
      - **Running:**
        - S2-ZD-1 (Zid A to C, 72 cells, 9 misses), alone, at `high`;
        - the qualities pass's tools, by one build agent;
        - the final review's inspection (`inspection-R2.md`).
    - **Next:**
      1. S2-ZD-1 checked, landed end to end, and its cost per row measured; then the extent re-projected;
      2. the other eight parts, four at a time;
      3. the qualities pass's tools checked, then inspected; then the omission review's tools built and inspected.
  - **Since 18:40, to about 20:00 UTC on 31 October: the second stage's brief and tools.**
    - **The brief** `briefs/S2-held.md` and its design `briefs/S2-held-design.md` are drafted (`d91379ee`), with the coordinator's decisions on the design's open questions.
    - **Its two rulings are written in plain words** for the founder's veto (`cc4434f0`): what each decides, why, what it risks and its alternative. The founder asked on 31 October that no ruling be listed by its code alone, so every ruling at GM is written this way.
    - **The tools are built and tested on fixtures** (`3d0f032f`, `method/README.md`): `method/s2_held.py` (the parts, each cell's reading, the leads and misses, the check of every quote at its locator, and the landing), and the second stage's changes to `class_slice.py`, `held_entries.py`, `held_amend.py` and `q3_misses.py`. Run read-only on the real repository, they give what they gave before: ZD-4 195 of 195 placed, SH-90 75 of 75, the merge 0 problems and 3,467 flags. The parts: 9, for 620 cells (`s2_held.py parts`).
    - **Running:**
      - the inspection of the brief, the design and the tools, by an agent that made none of them (`inspection-S2.md`);
      - beside it, for GM, the architecture plan's review, by an agent that made none of it (`architecture/plan-review.md`; the plan's status refreshed at `d9524f74`).
    - **GM's veto list is drafted** ([`reports/GM-rulings.md`](reports/GM-rulings.md), `b337e3cf`). It is every engineering ruling in force, in plain words, each with what it decides, why, what it risks and its alternative:
      - 41 rulings before the held pass and 85 from it on;
      - its tables: Q1's 84 unclear pairs, the subjects' 50 settled conflicts, the new things and the Shopify digests' rules;
      - the 37 that could move the most come first.

      Two agents drafted it on `briefs/V-veto.md`, and the coordinator joined and checked it: all 58 quotes are found at their pinned lines, and one of its counts was re-run (51 cells count on their own service alone). The second stage's, the omission review's and the final review's rulings are added before GM. Its draft found two errors in the record, corrected above, and two inconsistencies for the final review (`held/shopify/amendment-notes.md`).
    - **Next:** the inspection's findings taken; then Zid A to C (S2-ZD-1) alone, landed end to end and its cost per row measured; then the other parts, four at a time.
  - **Since 17:20, to about 18:40 UTC on 31 October: the held pass is in the model.**
    - **The new things are decided** across the five platforms (`held/new.tsv`, from `held/new-proposals.tsv` and `.md`, brief `briefs/N-new.md`): 84 things in 71 groups: 29 things in 16 new capabilities, 39 onto existing ones, 16 out, counted from `held/new.tsv` (with BigCommerce's and Zid's 7 rows of 30 October, it holds 91). The coordinator changed three proposals (Timeline events a capability of its own; Sandbox organizations onto CM-DVT-003; gifting a plan onto CM-PLN-001), and kept Bug Bounty a capability, as proposed. *Corrected at about 20:30: this line had said 52 onto existing ones, counting each new capability as one thing, and four changed proposals; the commit `baaea59e` says the same, and stands as written.*
    - **16 capabilities are made** in A-, B-, C-, F- and G-amend (brief `briefs/M-amend.md`), each with a cell for every platform, among them search in the admin, the admin's interface language, store speed and caching, record timelines, order limits, tipping, 3D Secure and app versions; 7 capabilities are widened to hold theirs.
    - **Shopify's lines resting on a maker not held** are aligned (48 lines, `held/shopify/align-no-maker.md`), and **its names take their Arabic** by key (`names-ar.tsv`, `method/shopify_arabic_names.py`: 225 of its 550 names).
    - **The amendments are applied** with `method/held_amend.py`, each part checked with no problem: Shopify 14,646 evidence rows for 294 cells (32 newly held), Salla 6,504 for 253 (23), Zid 1,839 for 180 (34), WooCommerce 1,172 for 124 (15); BigCommerce's was applied on 30 October.
    - **The model, merged complete** (`class_merge.py --complete`): 367 capabilities, 1,835 cells, 31,927 evidence rows, 0 problems, 3,467 flags for the final review. Cells holding nothing: Shopify 56, Salla 86, Zid 138, WooCommerce 161, BigCommerce 179.
    - **The projection, re-measured at about 18:40** (method report, section 18): about 5,170 million spent, the extent about 5.4 to 5.6 billion.
    - **Next:** the second stage reads the cells still holding nothing against the held pages (the admin as captured, then help and docs), with Q3's candidate misses; then the omission review, the final review by risk (`briefs/R-extent.md`, `method/review_select.py`) and its corrections; the Knowledge Map's page (`method/km_page.py`) and the architecture plan's review; then GM.
    - **The second stage, from about 18:50:** its brief, `briefs/S2-held.md`, is being drafted by an agent with its design note `briefs/S2-held-design.md`, taking every finding of `inspection-Q3M.md` (as `briefs/Q3-misses.md`, superseded, says it must). The design: an agent reads each cell holding nothing and writes a row, `found` with the passage quoted exactly at its source and commit, `not-found` with what it read at the commit, or `not-held` with the run that could capture it; the coordinator's script turns each `found` row into a held entry and a placement in a new batch, so `held_entries.py check` checks the quote and `held_amend.py`, given an option to apply a later batch, puts it in the model. Q3's 13 candidate misses are read the same way. Then the brief is inspected by an agent that made none of it, its findings taken, and the agents run, four at a time.
  - **Since 16:05, to about 17:20 UTC on 31 October:**
    - **Shopify's held pass is placed whole:** SH-25, SH-99, SH-88, SH-22, SH-100, SH-26, SH-103, SH-89, SH-90 and SH-27 checked since, and SH-91 by script (`method/held_plan_frame.py`). All 104 batches are checked, counted from the files, so **every platform's held pass is placed and checked.**
    - **Aligned on the way:** the admin's plan identifiers to the pricing lines' plan names (SH-88, SH-22); Hyperwallet's widget to the payout routes' line, and Partner ads to CM-APP-002 (SH-86); the admin's top-bar search to `new:Admin search` (SH-90).
    - **The projection, re-measured at about 17:20** (method report, section 18): about 5,080 million spent, the extent about 5.5 to 5.7 billion.
    - **Running:** the new things' proposals across the five platforms (`briefs/N-new.md`, writing `held/new-proposals.tsv` and `.md`) and the alignment of Shopify's lines resting on a maker not held (`held/shopify/align-no-maker.md`).
    - **Next:** the coordinator decides the new things in `held/new.tsv`; the amendment parts make the new capabilities, each platform's cells searched; `method/held_amend.py` amends Shopify, Zid, WooCommerce and Salla, with Shopify's amendment items and its names in Arabic; the parts are checked and merged; then the second stage, the omission review and the final review.
  - **Since 14:00, to about 16:05 UTC on 31 October:**
    - **Shopify, checked since:** SH-48, SH-49 and SH-67 (so Editions is placed whole), SH-97, SH-20, SH-23, SH-28, SH-80, SH-85, SH-82, SH-98, SH-86, SH-29, SH-83, SH-24, SH-87 and SH-21, and SH-81, SH-84 and SH-104 by script. 93 of its 104 batches are checked, counted from the files; 11 are left, with 922 entries.
    - **Scripts that place later batches from an agent's lines** (the re-plan): `method/held_mobile_repeats.py` gives the mobile app's repeated nodes their first occurrence's lines (SH-81 placed, SH-84 next), and `method/held_scope_apis.py` gives the scope picker's API labels their heading's (SH-104, cut from SH-24).
    - **Aligned across batches:** the carriers of the platform's own labels to CM-SHP-015 `shows` (the Editions digest's rule 42, the changelog digest's C47); Marketplace Connect to `own-service`, its developer named on its install page (SH-20's R20.6); the App Events API to CM-DVT-001.
    - **Shopify's words in Arabic** (the founder's note of 31 October; observed-sh at `07c5d8131`): three vocabularies, the admin's, checkout's and shopify.com's, each paired with English by Shopify's own keys. They join the held pass's selection as vocabularies, read through the model's Shopify names at Shopify's amendment, each name's Arabic by its key, and searched by the omission review; the admin's language list (49 languages, Arabic as a beta) is evidence for the new thing Admin languages (`held/shopify/amendment-notes.md`). Coverage is measured again at the new commit (`held-vs-read.tsv`): only Shopify's rows change, by the three vocabularies and the Saudi site's pages.
    - **The projection, re-measured at about 16:00** (method report, section 18): about 4,840 million spent, the extent about 5.4 to 5.7 billion, its top back under the 6.04 given to the founder at 14:00.
    - **Running:** SH-22, SH-25, SH-88 and SH-99. Next: SH-26 and SH-27 after SH-25, SH-89 to SH-91 after SH-88, SH-100 and SH-103; then Shopify's amendment, with its words in Arabic, and the new things decided across platforms.
  - **Since 11:40, to about 14:00 UTC on 31 October:**
    - **Shopify, checked since:** SH-14 to SH-19 (the router whole, and its changes between versions, 50 of them by script), SH-32, SH-33 (help notes whole), SH-43 to SH-46 (the changelog whole), SH-47 (the rendered Fall 2026 Edition's first batch), SH-61 to SH-66 (Editions' page data), and SH-101 (the Tinker catalog, by script).
    - **Rulings since** (`held/review-H-rulings.md`):
      - the corrections after SH-45: the Google app is Shopify's own and the Buy Button channel `own-service`;
      - a possessive on a part of the platform names its own feature.
    - **Found on the way:**
      - `method/held_router_gates.py` skipped an ancestor whose id stood inside a longer id. It is fixed, and three missed gates are added.
      - The build reads a citation 'from line N (one option per line)' as line N alone, so three lists the concern map read whole became entries (`shopify/amendment-notes.md`).
    - **The projection, re-measured at about 14:00** (method report, section 18): about 4,460 million spent, 2,975 entries left, the extent about 5.4 to 6.0 billion. Its top, about 6.04, has just passed the band's 6.0, so it goes to the founder. The work goes on, re-planned to cost less.
    - **Running:** SH-48 and SH-49 (the rendered Fall 2026 page), SH-67 (Editions' page data, the last) and SH-97.
  - **Since 09:45, to about 11:40 UTC on 31 October:**
    - **Shopify, checked since:** SH-14 (the router, with its digest), SH-30 to SH-32 (help notes), SH-42 and SH-43 (the changelog, with its digest), SH-58 to SH-61 (Editions' page data, with its digest), SH-79 and SH-92 to SH-94. So `pricing-page-data` and `plan-page-public` are placed whole, 57 of Shopify's 103 batches in all, with 4,462 entries left.
    - **Digests:** the changelog's and the router's are written and settled, and each digest's section 6 adds the rules its batches set.
    - **Rulings since** (`held/review-H-rulings.md`):
      - the corrections with the changelog digest: Managed Markets `core`, POS Terminal and the Combined Listings app `own-service`, unit pricing on CM-CAT-001, a country's address fields on CM-CUS-008;
      - a help page's plan requirement is a condition, not a plan line;
      - an app or separate product with no maker statement held is `shows`, its admin page, routes and plan lines `core`, and the platform's possessive counts as a maker statement.

      About forty earlier lines that rest on the old wording are aligned at Shopify's amendment (`coord/for-new-things.md` lists them with the other items to read again there).
    - **The selection** reads the public pricing page's table, its row headings and its mobile copy as the model's own (rule `read-as`), so 197 entries leave.
    - **The projection, re-measured at about 11:40** (method report, section 18): about 4,080 million spent, 4,462 entries left, the extent about 5.3 to 6.0 billion.
    - **Running:** SH-15 (router), SH-33 (help notes and adjustment reasons), SH-44 (changelog) and SH-62 (Editions).
  - **Since 06:55, to about 09:45 UTC on 31 October:**
    - **Shopify, checked since:** SH-2 to SH-7 (SH-5 by script), SH-11 to SH-13 (the router), SH-39 to SH-41 (the changelog), SH-55 to SH-57 (Editions' page data), SH-75 to SH-79 (pricing, so all 1,056 entries of `pricing-page-data` are placed), SH-30 (help notes), SH-95 and SH-96 (the Play apps, the POS settings) and SH-102 (the tracking carriers, by script). That makes 49 of Shopify's 103 batches.
    - **Rulings since** (`held/review-H-rulings.md`):
      - a store listing naming the platform's company is a maker statement;
      - an admin section the platform's own words call part of its admin is `core`;
      - a first-party app's own features are `own-service`, and its plan lines are `core`, as are the online store and POS;
      - a first-party app's feature takes another capability's line only where the app provides that thing itself;
      - the same rule holds for a separate product (Shopify Credit, Fraud Control);
      - a help page's plan requirement is a condition, not a plan line.
    - **Re-planned to cost less:**
      - rules digests per structure (`held/rules/`): Editions' page data's is written, and the changelog's is being written;
      - scripts for exact repeats (`method/held_role_permissions.py`, `method/held_tracking_carriers.py`);
      - `earlier` ranks an entry's twins and prints their words, and `makers` prints an app's maker statements;
      - the selection reads the public pricing page's row headings, which the concern map cites from the same record, as read (rule `read-as`), so 99 entries leave.
    - **The projection, re-measured at about 09:45** (method report, section 18): about 3,780 million spent, 5,546 entries left, the extent about 5.3 to 6.0 billion. That is at the top of the band brought to the founder, not past it.
    - **Running:** SH-31 (help notes), SH-58 and SH-59 (Editions' page data, with the digest), and the changelog's digest.
    - **Next:** Shopify's remaining 54 batches, four agents at a time, each checked; then the new things, decided across the platforms, and the amendments.
  - **Since 03:10, to about 06:55 UTC on 31 October:**
    - **Salla is placed whole:** 57 batches, 5,750 entries, each checked. Its amendment waits for the new things, decided across the platforms once Shopify's batches are placed, as Zid's and WooCommerce's do.
    - **Shopify:** SH-1, SH-8 to SH-10 (the admin router), SH-34 to SH-38 (the changelog), SH-50 to SH-54 (Editions' page data; SH-52 by script) and SH-68 to SH-74 (pricing) are placed and checked.
      - Cells held for the first time, among others: store setup in the admin (the Home's setup tasks and guides), shipping complaints (claims on the platform's labels) and automatic discounts (through apps).
      - Rulings since (`held/review-H-rulings.md`):
        - nested gates are joined with ` and `; ` and ` joins two lists, and a source's own words that hold 'and' are quoted;
        - an app whose maker the platform names in any held post is `own-service` on every line about it, and a post is about the app its own link opens;
        - the platform's own free themes are `core`;
        - a paid add-on's offer takes its site, and what comes with it the add-on;
        - a line takes its own scope where its thing is stated under its own condition.
    - **Tools:**
      - `held_entries.py earlier` prints an entry's twins, with their own words: by place where their name keys agree, and by name key;
      - `show --meta` reads the entries' own label;
      - the quote test reads a page's title;
      - the router's ancestors' gates are added by script (`method/held_router_gates.py`).
    - **Found on the way:** Shopify's admin Home capture drops the ARIA lines whose names hold a colon. Their parts are entries, so no cell loses a thing (`evidence-map.md`).
    - **The projection, re-measured at about 06:55** (method report, section 18): about 3,170 million spent; 8,114 entries left, all Shopify's; the extent about 5.0 to 5.8 billion, within the 5.0 to 6.0 brought to the founder at 04:05.
    - **Running:** SH-2 (the admin Home's last entries and the main navigation), SH-11 (the router), SH-39 (the changelog) and SH-55 (Editions).
    - **Next:**
      - Shopify's remaining batches, four agents at a time: pricing SH-75 to SH-79, the changelog SH-40 to SH-46, Editions SH-56 to SH-67, the router SH-12 to SH-18, SH-3 after SH-2, and the other starts;
      - then the new things, decided across the platforms, and the amendments.
  - **The projection, re-measured at about 23:45 UTC** (method report, section 18): about 1,690 million spent; 12,846 entries left, Salla's 5,232 and Shopify's 7,614; the extent about 3.3 to 4.5 billion. Salla's lists cost 45,000 to 156,000 an entry and, after SA-1, change almost no cell, and the coordinator's checks cost about a third of the agents' tokens at this context. The work goes on, re-planned to cost less, by the founder's standing decision of 27 October.
  - **Found on the way:** BigCommerce's `settings-list` structure pairs each section with the next one's address, and its source step holds the right ones (handoff H-009). Its `contracting-entities` holds 5 of its page's 7 rows; the concern map holds the other two, so no cell loses them. Zid's page index holds 119 of its source's 137 pages: the routes of the others are in the route manifest, but their titles are not, the charity store's among them, and the second stage reads them for the cells that hold nothing (`evidence-map.md`).
- **Domain C's notes from D, now settled:** C's anchor landed Shopify's and Salla's abandoned checkouts and carts in CM-CHK-007, beside D's CM-MKT-022, recovery: the merge flags them as `one capability?` for the final review. SH-S-0097, Shopify's PCI responsibility, stays `core` in A's CM-TRU-018, and no C cell cites it.
- **The running order from here:** finish D's anchor and F's mapping (Zid, BigCommerce, back-fills), then D's mapping; then E and A's anchors in batches (`class_slice.py batches`), then C's (eleven batches), each domain's mapping after its anchor. Two parts at a time. After every part: commit, check, correct what the part reports on earlier rows, then the next.
- **A quarter past the budget:** 316.9 million spent at about 04:55 UTC on 30 October. Re-measured projection: about 890 million for the whole extent, within 750 to 1,000 (method report, section 10). Brought to the founder, with the orientation page updated. The work goes on (`PLAN.md`, section 8; the standing decision of 27 October).
- **Next:**
  1. domain B's Zid and BigCommerce parts, with their back-fills (done);
  2. large domains split into units of a few areas each (C, A), so no part grows past the cap;
  3. the domains G, F, D, E, A and C, two parts at a time.
- **Cost so far:** 213.9 million agent tokens of the extent's 250 million: the brief's inspection 19.8 and re-inspection 21.7, the scope part 3.8, the review brief's inspection 9.1, `B-anchor` 33.9, `B-woocommerce` 12.8, `B-backfill-woocommerce` 2.0, the reviews 88.8, the corrections 22.0. The coordinating session's own: about 107 million by 01:00 UTC.

**Next:**
1. **The brief for the domain's records** (`PLAN.md`, Stage 4A), inspected by an agent that made none of it before it runs. It states:
   - what a row holds;
   - the status of each item, and its evidence keys;
   - which held schemas each platform gives, and what scripts extract;
   - which record runs first;
   - its cost factors, and the routes it weighed (`PLAN.md`, section 8).
2. **The first record,** read and measured; then the rest of the hub records and mechanisms, with capture requests where Zid's or BigCommerce's shape could change a row.
3. **The links and views:** the file linking decisions to domain items, its impact check, and the Knowledge Map page's views. Then the independent review, the architecture plan finished and reviewed, and GM.
4. **On the founder's go on the architecture plan:** architecture and the rest of the model's detail, in the order the plan sets, beside the subjects.

**For later:** "depth over speed" isn't decided. It was the coordinator's reading, not the founder's decision, and it comes back when a second market is near (`founder-messages/2026-10-29-intent-handoff.md`).

**To resume:** read `PLAN.md`, this file and `founder-decisions.tsv`. A fresh container first sets up the evidence `CLAUDE.md` names, read-only:
- **observed-sh and observed-sa,** each added to the session and cloned at `/home/user/observed-sh` and `/home/user/observed-sa` with its history since 5 October 2026 (`git clone --shallow-since=2026-10-05`). The checkers read evidence at the commits the records cite, back to observed-sh `b46731d0` and observed-sa `145f137`, both of 9 October.
- **other-product-class,** added to the session and cloned whole at `/home/user/other-product-class`.
- **observed-sh's fetch archives:** observed-sh holds them in its release `raw-1`, not in git, since 9 November 2026. `python3 -I method/observed_archive.py` fetches the ones the work cites into `/home/user/observed-sh-archive`, each checked against observed-sh's `index/SHA256SUMS` (it needs `gh`, signed in).
- **The WooCommerce release:** `https://downloads.wordpress.org/plugin/woocommerce.11.2.1.zip`, checked against `evidence/product-class/woocommerce-11.2.1/woocommerce.11.2.1.zip.sha256` and unpacked at `/home/user/woocommerce-release/11.2.1`. The scripts read `/home/user/woocommerce-release/11.2.1/woocommerce`.
