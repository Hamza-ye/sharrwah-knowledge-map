# Brief: the pilot, one capability carried through part 3's design

**What this is.** Step (d2) of [STATE.md][S-d2]: the test of part 3's design on one capability, before the domain's migration is spent on it. The design is [`DR-needs-design.md`](DR-needs-design.md) (**D** below); the agents' task sheets are [`PL-pilot-tasks.md`](PL-pilot-tasks.md). This file is the coordinator's, the inspector's, and the founder's: no reader of the pilot gets it, since it says what is expected. **The founder's word runs it, given on 28 December 2026; the run's record is [studies/class-model/pilot-run.md](../pilot-run.md).**

**What the pilot decides:** whether these forms and this reading hold on real rows, and what a row costs. It is a test, never part of the model: "it runs on its own branch (`pilot/<record>`), never merged" ([STATE][S-pilot]).

An unmarked sentence is a fact with its source or command. *A reading* and *an assumption* are marked. Counts are at [`6d9f54b0`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6d9f54b0a8454c37646fae295e755dc52ead20d8).

## 1. The steps

| Step | Who | What | Task sheet |
| --- | --- | --- | --- |
| 0 | the coordinator | what section 6 asks before the run; the branches; A's rows, by `method/pilot_select.py --sheet` | |
| 1 | **T** | the tests, before any code | T |
| 2 | **K** | the two scripts | K |
| 3 | **A** | the needs, their fit and the searches; stops after 10 rows for the cost | A |
| 4 | **B** and **M**, at once | B: a second fit, blind. M: relations, moves, terms, context, the decision | B, M |
| 5 | **R** | the review, the expected sets, the links' verdicts | R |
| 6 | the file's own agent, then **R** | one round of corrections; R again, on what they changed; the checks again | R |
| 7 | **Q** | six questions, from the documents alone | Q |
| 8 | the coordinator | findings to [`findings.tsv`](../findings.tsv), measures to [`STATE.md`](../../../STATE.md), the report to the founder | |

Each runs at `high` or above, at most four at once ([PLAN][P-effort]). The pilot's folder is [`studies/class-model/pilot/DR-INV-1/`](../pilot/DR-INV-1). `migration/frame` is made from `main` (in the run, from this brief's branch: [pilot-run.md](../pilot-run.md#6-departures-from-the-brief-for-the-report), section 6) and receives the design, the scripts and the tests; [`pilot/DR-INV-1`](../pilot/DR-INV-1) is made from it. **[`studies/class-model/domain/`](../domain) is never written,** and the coordinator checks before each commit that it equals `main`'s.

## 2. The record: DR-INV-1, the stock of an item at a place

Chosen by [`python3 -I method/pilot_select.py --measures`](../../../method/pilot_select.py), which prints this section's numbers.

**The conditions.** Seven come from the adopted checks and the review that carries terms into this brief ([m6][m6]): a relation, two states, an event that moves one of them, an actor row, a capability with a parent, a row whose meanings differ, and a row Shopify is not shown to hold. The eighth is this brief's own: no row that rests on a suspect source. 10 of the 51 records meet all of them.

**The choice** is the one nearest the medians of all 51, over 13 measures: DR-INV-1, 14th of 51 and first of the 10.

| | rows | fields | states | events | settings | rules | actors | meanings differ | not shown at Shopify |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| median of 51 | 28 | 10 | 3 | 3 | 1 | 5 | 2 | 7 | 6 |
| DR-INV-1 | 36 | 10 | 3 | 6 | 10 | 4 | 3 | 14 | 15 |

**What to hold against it:**
- **It is a harder record than most.** Its rows differ in meaning, and are missing at Shopify, about twice as often as the median's. That tests the fit well, and makes a row's cost here a high estimate for the rest.
- **The choice depends on the measures.** It is first under 7 of 15 orders; DR-EXT-4 is first in 5 and DR-INV-3 in 3.
- **Two readings decide it.** Without the actor condition the choice is DR-INV-2, the location, which this brief first took: its page would have had no People ([PL-12][insp]). DR-ORD-7, the draft order, stands nearer the medians (9th) and is out only because its events are created, updated and deleted, read as moving none of its three states.
- **The conditions were first written after a look at the ranking.**
- **It is light on relations:** three of its own, and few that point at it.
- **[STATE.md](../../../STATE.md)'s candidate, DR-ORD-10, does not hold.** No command for its measure was kept, it stands between 8th and 38th over those orders, and it has no states.

**The capability** is CM-INV-001, inventory tracking, with the two beneath it that this record serves: CM-INV-004 (low stock) and CM-INV-008 (stock held for unpaid orders). Two other records serve CM-INV-001 (DR-INV-3 and DR-INV-4), so its page shows what a page looks like while some of its records are not restated. The record's fourth capability, notifications (CM-NTF-001), belongs to another area.

**The coordinator's floor, not told to M or R:** the fields known to point at this record are DRF-INV-22 and DRF-INV-41; the rows that name it by id are DRA-EXT-31 and DRA-STO-58; and DRF-INV-21 names its row DRR-INV-2. A set that misses one of them is wrong; more are expected.

## 3. The adopted checks, and five that are amended

[PL-acceptance section 1][A-1] is ADR-0001's confirmation, taken whole. The inspection and its re-check found five of its checks that can't be met, or can't be judged, as written ([PL-1 and PL-32][insp]). They are amended there and in ADR-0001 in the same change as this brief:

| Adopted | Amended | Why |
| --- | --- | --- |
| a capability's "parent is in the map" | or the map holds it as a top one | 132 of the 367 capabilities have no parent |
| "one StRS entry per row" | one a need, and every row under exactly one need or a stated reason | two rows can state one need |
| each need is "well-formed" | by D's four points | the catalog holds 29148's word, not its characteristics |
| "each relation is typed by a pattern" | each relation that crosses two contexts | a pattern describes the contact between contexts |
| "each event that moves a state names both states" | or says `not stated` for an end its source leaves open, with a question; at least one move must be complete | a source can leave an end open, and a guess would be worse |

Every product, its clause and its check are in **D, section 9**. PL-acceptance section 2 is input, taken as follows:
- the goal restatement: N2;
- the reading's reliability: section 5 here;
- the impact set: I1;
- the cost: section 7 here;
- the page's three headings: C2. The list of stakeholders is item 1b's.

## 4. What the checks can't judge, measured beside them

- **Can a newcomer use the documents** ([VM-12.D3][F-D3], in part): Q answers six questions, fixed by the inspector before the run ([`pilot-cold-read.md`](../pilot-cold-read.md)). Fewer than five right is a failure (section 6). *That the model grows easily is not claimed.*
- **What the trace costs to keep** ([m8][m8]): links a need; links made suspect by each change of L2; R's requests to clear them.
- **Fits by region** ([VM-12.D1][F-D1]): how many needs used `region`. If none, it is reported as not tested.

## 5. How reliably the layer is read

- **The measure** is Cohen's kappa between A and B on Shopify's layer, at least 0.61 ([PLAN][P-mat]), counted on needs.
- **One record can't measure it.** 37 rows give fewer needs, and they may fall mostly in one layer, where kappa is unstable or undefined. So 25 rows of other records are read too, five from each of five kinds of Shopify cell, drawn by a seed (`--layers`) (**R10**). A sees them mixed into the sheet; B sees needs alone.
- **What is reported,** by `needs_model.py kappa`: A's calls against B's as a table; kappa on all; agreement on DR-INV-1's needs apart; the number of needs; the 95% interval, about 0.2 either side at this size. **The 25 are spread on purpose, so kappa on all describes that mix, not the model's.** A pass meets the plan's threshold; it doesn't prove the true value is above it.
- **Below 0.61,** the disagreements sharpen D's layer definitions once, and a new reader fits every need, blind. If every call falls in one layer, the result is "not tested".
- **A misfit or a partial fit stands** only where B met the same outcome, or R settled it. Where B finds two or more of A's met in full, all of A's are read again ([PLAN][P-route]).

## 6. Ready, and finished

**Before step 1,** each checked, with its result in [`STATE.md`](../../../STATE.md):
- the inspection has no open stop, and the founder has said go;
- the hooks path is set, and the gate's checks pass at HEAD;
- the Shopify extract and index are built by `method/sh_access.py build`, and its `coverage` passes. A new container starts without them, and the build takes about 5 minutes and 7 GB;
- the evidence repositories hold every commit the 62 rows cite;
- `mermaid` 13.0.0 installs and parses a diagram.

**The outcomes,** fixed now, by Stage-Gate's names ([catalog][C-414]) (**R11**):

Where two apply, the lower one in the table holds.

| Outcome | When | Then |
| --- | --- | --- |
| **Go** | every check of D section 9 passes, kappa is at least 0.61, Q has five right, and the cost is within its top | ADR-0001's confirmed parts are recorded as confirmed; the migration's parts are estimated from the measured units and brought to the gate |
| **Recycle** | a check fails or is "not tested", or Q has fewer than five right, after step 6's corrections | that form is corrected and its checks run once more on this record; ADR-0001 is amended in that part only. A "not tested" may instead go to the gate as a named risk, by the founder's word |
| **Hold** | a part fails again, kappa stays below 0.61 after one sharpening, or the cost passes its top | the work stops and comes to the founder with the measure |
| **Kill** | after corrections, R still refuses more than one need in four under N2 | the need, not the form, is in doubt; the frame comes to the founder before anything more is built on it |

**What a pass doesn't show:**
- a capability whose records are all restated: CM-INV-001's other two are not;
- extension points, money and qualities, which this record lacks, and records several times its size (DR-ORD-1 has 161 rows);
- how much the route to "Shopify doesn't meet it" misses on this topic;
- that the ranking of decisions orders them well: it is tested for being computed, on one record's links. How deeply an area was read may still lean on it ([B2][B2]);
- the architecture forms, the BRS and founder decisions, which are item 1b's.

**The documents that still direct work under the old rule** ([inventory][inv]) are rewritten after the pilot, since it may change the design, and land before the cutover (**R12**). The cutover's own brief lists what it retires, by a search for every caller of the agreement rule.

## 7. Cost

**Units,** measured on this work: a row read at Shopify, 110 to 200 thousand tokens, and an agent's request, 130 to 296 thousand ([design, section 15][dd]); a coordinator's request, about 500 thousand ([method report][mr]). The numbers of requests are *assumptions*.

| Step | Basis | Million tokens |
| --- | --- | --- |
| T | 20 to 30 requests | 2.6 to 8.9 |
| K | 40 to 70 requests | 5.2 to 20.7 |
| A | 62 rows | 6.8 to 12.4 |
| B | up to 62 needs, at a row's rate | 6.8 to 12.4 |
| M | 25 to 40 requests | 3.3 to 11.8 |
| R | 30 to 45 requests | 3.9 to 13.3 |
| Q | 5 to 10 requests | 0.7 to 3.0 |
| Corrections, R's second look, and the checks again | 20 to 35 requests | 2.6 to 10.4 |
| The coordinator | 30 to 45 requests | 15.0 to 22.5 |
| **Total** | | **47 to 115** |
| Only if the layers are sharpened | up to 62 needs again | 6.8 to 12.4 more |

- **It stops** at 115 million, or 128 with a sharpening. After A's first 10 rows [`method/count_tokens.py`](../../../method/count_tokens.py) measures the row's cost; above 200 thousand, the run stops and comes back ([PLAN][P-stop]).
- **Other costs:** of the founder's attention, one go and one report; captures, none; running time, not estimated, since no unit was measured. If the design fails here, what is redone is two scripts and one record; after the migration it would be 1,960 rows.
- **Routes weighed:** *scripts first:* links, checks and views are scripts; restating and fitting can't be. *Without the 25 extra rows:* 5.5 to 10 million less, but the plan's measure would rest on one record. *One reader:* cheaper, and it removes that measure. Both are weaker, so refused. *All three records of CM-INV-001:* it would test a whole capability, for 49 more rows, more than double the reading; the migration's first part can test that instead.

## 8. The rulings, for the founder's veto

| | What it decides | Why | What it risks | The alternative |
| --- | --- | --- | --- | --- |
| R1 | Needs get their own table, and each existing row sits under exactly one | a need recorded once can't contradict itself | a row that serves two needs shows one | restate each row in place, repeating needs |
| R2 | An event is filed under the need its change serves, or lets someone meet | otherwise every event states one need: "tell another system" | the message itself gets less attention | one need for all messages |
| R3 | What each layer means, and the order they are tried | the plan names the layers without defining them | the order favours what Shopify does by itself | let each reader judge |
| R4 | A need Shopify meets only in some countries is partly met, with the countries listed | the founder raised it, and nothing recorded it | long lists; only Shopify's own is copied | a fit for each country |
| R5 | "Someone could build it on Shopify" counts as not met; and where another platform meets only some of what Shopify misses, only that much is a misfit, and the rest is asked as a question | nothing shows Shopify meeting it | more misfits | count it as met |
| R6 | How common, optional and alternative are told apart, a market's rule first | the standard names them without a test | "common" is what is left over, and may be too wide | leave them until architecture |
| R7 | Decisions are ranked by the records, capabilities and needs they reach, never by rows | rows show how deeply an area was read | small numbers, so ties | the author's judgement, which the plan refuses |
| R8 | New scripts stand beside the old until the cutover | the commit check stays on throughout | two sets for a time | edit the old and suspend the check |
| R9 | A check with nothing to test is not a pass | several adopted checks pass on an empty document | more results to explain | accept them |
| R10 | 25 rows of other records test the reading | one record is too few | 5.5 to 10 million tokens | this record alone |
| R11 | The four outcomes and their limits | they must be fixed before the run | "one need in four" and "five of six" are judgements with no source | decide after the result |
| R12 | The other documents are rewritten after the pilot | it may change what they say | they describe the old rule a little longer | rewrite them first |
| R13 | The record is DR-INV-1, not DR-ORD-10 | section 2 | the choice leans on two readings | DR-INV-3, the next |
| R14 | Five adopted checks are amended | section 3 | the bar moves before the test | keep them, and fail on wording |
| R15 | An event that says 'becomes' starts from the other states its own platform names | the words say it was not in that state before | a start is inferred, not stated | leave every such start open, as a question |

[S-d2]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/STATE.md?plain=1#L30
[S-pilot]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/STATE.md?plain=1#L30
[P-effort]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/PLAN.md?plain=1#L107
[P-route]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/PLAN.md?plain=1#L26
[P-mat]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/PLAN.md?plain=1#L30
[P-stop]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/PLAN.md?plain=1#L494
[A-1]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/briefs/PL-acceptance.md?plain=1#L3
[F-D1]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/findings.tsv?plain=1#L43
[F-D3]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/findings.tsv?plain=1#L44
[C-414]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L414
[dd]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/briefs/DR-domain-design.md?plain=1#L367
[mr]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/method-report.md?plain=1#L605
[inv]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/reports/agent-path-inventory.tsv
[m6]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/review-adr-0001.md?plain=1#L430
[m8]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/review-adr-0001.md?plain=1#L435
[B2]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/review-framework.md?plain=1#L49
[insp]: ../inspection-PL.md
