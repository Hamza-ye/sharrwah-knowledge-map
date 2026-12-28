# Inspection RS1: the run sheet for Shopify's "not held" cells, the migration's first part

Brief: [`studies/class-model/briefs/IN-run-shopify.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/IN-run-shopify.md). I made none of the sheet. I read the run sheet ([`briefs/DR-run-shopify-not-held.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/09cbd9fb0f2e871553900095a18845342f61b2ba/studies/class-model/briefs/DR-run-shopify-not-held.md), at [`09cbd9fb`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/09cbd9fb0f2e871553900095a18845342f61b2ba), branch `capability-map`), [`briefs/DR-domain.md`](briefs/DR-domain.md), [`briefs/DR-domain-design.md`](briefs/DR-domain-design.md#15-the-change-of-27-december-realization-and-three-rules-removed) section 15, [`parts/_template/EXAMPLE.md`](domain/parts/_template/EXAMPLE.md) (which [`DR-domain.md`](briefs/DR-domain.md) names), [`domain/review/shopify-not-held-part1.tsv`](domain/review/shopify-not-held-part1.tsv), the merged files `domain/*.tsv`, [`domain/select/complete-lists.tsv`](domain/select/complete-lists.tsv), the run log and [`not-held-reads.tsv`](domain/review/not-held-reads.tsv) (headers only, both empty), and [`method/check_domain.py`](../../method/check_domain.py), [`method/domain_merge.py`](../../method/domain_merge.py) and [`method/domain_impact.py`](../../method/domain_impact.py). To recompute the selection I also read [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv) and [`domain/review/shopify-not-held-sample.tsv`](domain/review/shopify-not-held-sample.tsv), the earlier sample. I ran the outcome tests in a copy of [`studies/class-model/domain/`](domain) under the scratchpad. No file in the repository was changed except this report.

**Result: 4 blocking findings and 6 minor ones.** The selection is as stated. The sheet steers the agent toward an answer (RS1-1). The run log can't record one case the brief anticipates (RS1-2), and it doesn't measure what the sheet says it measures (RS1-3). The agent's check never reads the not-held lines (RS1-4).

## Check 1: does anything presuppose an answer?

**Did not hold.** See RS1-1. Nothing else I read leans toward one answer. Reading the other platforms' cells first (step 1) is the method itself, and it names no answer. Two related problems are listed separately because they are gaps, not leaning: step 4 assumes the row already has a `declared meaning` group (RS1-5), and the absent outcome is offered for every file even where no list could support it (RS1-7).

## Check 2: can the agent write each outcome?

**The sample.** I took every tenth row of the part-1 file, starting at the first (positions 1, 11, 21, 31, 41). That gives one row from each of five files:
- DRA-EXT-52, actors;
- DRE-ORD-527, events;
- DRF-PAY-56, fields;
- DRR-ORD-3, rules;
- DRT-CUS-18, settings.

**How I tested.** On DRR-ORD-3, in the scratch copy, I wrote each outcome and ran `check_domain.py --part` on DR-ORD-1. The Shopify item I used was a placeholder: `OrderTransaction`, at [`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md)'s key. The tests show what the check accepts, not what Shopify holds.

| Variant written | Check result |
| --- | --- |
| held as itself, both holders in the basis | 0 problems |
| held as itself, Shopify alone put in the basis (step 4 as worded) | 1 problem: "the basis names no group for woocommerce, which hold(s) the item" |
| held another way (`elsewhere in its model`; `an extension it names`) | 0 problems each |
| absent, evidence item = the looked-for name | 1 problem: "its key does not resolve by structure: the row at /data/__schema/types/2446 is type OrderTransaction, not setPaidNoSuch" |
| absent, a name the list holds | 1 problem: "the complete list admin schema types names 'OrderTransaction': it is not absent" |
| absent, no evidence entry | 1 problem: "shopify's cell is absent ... with no evidence entry for shopify" |
| not held, with three bad lines in [`not-held-reads.tsv`](domain/review/not-held-reads.tsv) | 0 problems under `--part` (RS1-4) |

**What held, row by row:**
- **DRA-EXT-52** (an app scope for webhook subscriptions; Salla, Zid and BigCommerce hold it, all three already in `role`).
  - Held, either way: writable. Only Shopify's group needs to be added.
  - Absent: writable against `dev-dashboard-scopes`, a list with bound `platform` that the coordinator ruled on.
  - Not held: writable, but nothing the agent runs checks the line (RS1-4).
- **DRE-ORD-527** (a shipment-cancelled webhook; only Salla holds it, and the basis is empty).
  - Held: writable only if the agent also writes Salla's group, which the sheet doesn't say (RS1-5).
  - Absent: the `WebhookSubscriptionTopic` list fits. But the check compares the looked-for string against the schema's names only, so any string that isn't an enum name passes (RS1-7).
- **DRF-PAY-56** (a movement of the store balance; Salla holds it, seen only in an instance).
  - Held: writable. Salla must go in a group of its own, because an instance has no description. [`DR-domain.md`](briefs/DR-domain.md) says so; the sheet doesn't (RS1-5).
  - Absent: the admin schema types list fits.
- **DRR-ORD-3** (WooCommerce's `set_paid` rule).
  - Held, either way: accepted, as the tests show.
  - Absent: no ruled Shopify list holds rules (RS1-7).
- **DRT-CUS-18** (WooCommerce's privacy-policy text setting).
  - Held: as for DRR-ORD-3.
  - Absent: no ruled Shopify list holds settings (RS1-7).

**Conclusion:**
- The two held outcomes can be written for all five rows, but for four of the five only if the agent goes beyond step 4 (RS1-5).
- Absent can be written only by a form the sheet doesn't state (RS1-7). It fits the actor, event and field rows, but not the rule or setting rows.
- Not held can always be written, but the agent's check never reads it (RS1-4).

**Not checked, within the cost:** whether a key printed by [`method/schema_type.py`](../../method/schema_type.py) resolves under `check_key`. Its help says it prints "the source and locator" for [`quote_check.py`](../../method/quote_check.py), taken from the introspection answer. The rows' keys cite `items.jsonl`. `sh_access.py lookup` prints keys in the rows' form (`observed-sh@<commit>:<path> L1-L3 sha256:…`).

## Check 3: does the run log measure what the sheet says?

**Partly.**
- **What holds:** the columns give a count per `route` value. The rows for the blind second reader can be found as `outcome` = `held another way`.
- **What fails:**
  - the count per route is a count of first finders under an unstated order. It is not how often each route finds the counterpart (RS1-3).
  - rows where no kind fits have no outcome value, so they drop out of the second reader's set (RS1-2).
  - the boundaries between held as itself, held another way and not a realization aren't measured (RS1-8).
  - nothing checks the log against the cells (RS1-9).
  - the design's second reader of the "not held" verdicts is missing from the sheet (RS1-8).

## Check 4: is the selection as stated?

**Held, but the sheet doesn't state the selection rule or how it was drawn (RS1-10).**

**Recomputed from the merged files at [`09cbd9fb`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/09cbd9fb0f2e871553900095a18845342f61b2ba):**
- 811 rows have Shopify's cell `not held` while another platform holds the item. The design also says 811.
- 612 of them are named in [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv), either the row itself or its record. That is [`domain_impact.py`](../../method/domain_impact.py)'s rule: "A decision resting on a record rests on each of its items."
- Leaving out the earlier sample's 50 leaves **572**, as the sheet states. Their statuses: open 465, inferred 58, varies 29, established 11, disputed 9.

**The 50 rows of [`shopify-not-held-part1.tsv`](domain/review/shopify-not-held-part1.tsv):**
- They are 50 distinct ids.
- Each is in the merged file it names, with the part and status the file gives.
- Each has Shopify `not held` and another platform holding the item.
- A decision rests on each of them.
- None is in the earlier sample.
- Statuses: open 43, inferred 5, varies 2.

**The seed:** `random.Random(20261227).sample(sorted(population), 50)` reproduces the set exactly.

## Findings

### RS1-1, blocking: the sheet's opening leans toward "held" and toward one kind

- **Evidence:**
  - The sheet, line 3, says: "A sample of such rows found a Shopify counterpart for 41 of 50, most of them held another way." This tells the agent what rate to expect (82%) and which outcome is the usual one.
  - The design's section 15, "Why", says of that sample: "The readings are one reader's, unchecked." The sheet leaves the caveat out.
  - This first part is the measure that checks the rate, and the route counts are read from it. An agent who expects held will look harder for a counterpart, and will accept weaker ones.
  - Line 17's "**still not held**" makes not held sound like a failure to find.
- **Fix:**
  - Delete the sentence about the rate. If context is needed, say only that the rows are read again under step 6a.
  - Name the outcomes neutrally: "not held", not "still not held".
  - Add [`DR-domain.md`](briefs/DR-domain.md)'s own line: "'Not stated' is an answer." Each outcome is an answer.

### RS1-2, blocking: the log has no outcome for a row where no kind fits

- **Evidence:**
  - [`DR-domain.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/500c69f6a94c4cb1ac94f23d7a3f5c8a1210eec2/studies/class-model/briefs/DR-domain.md?plain=1#L69), line 69, says: "If no kind fits, write the cell held with no third part, put that holder in a `role` group of its own … and say so in `notes.md`."
  - The run log's `outcome` takes only four values (sheet, line 29), and `kind` is defined only for `held another way` (line 30). A row where no kind fits has no third part, so it would be logged as `held as itself`. That puts it in the wrong count, and it drops out of the second reader's set, though these are exactly the boundary cases that measure needs.
  - The sheet asks for these rows in its report (line 48), so it expects them.
  - Step 4 also lets such a holder into `declared meaning`, against [`DR-domain.md`](briefs/DR-domain.md)'s "a `role` group of its own".
- **Fix:**
  - Add an outcome `held, no kind fits` (or a `kind` value `none fits`), and send those rows to the second reader.
  - In step 4, put that holder in a `role` group of its own.

### RS1-3, blocking: the `route` column doesn't measure how often each route finds the counterpart, and can't test the order

- **Evidence:** line 31 records "the step of the route that found the counterpart". The sheet doesn't say:
  - whether the agent reads the routes in order and stops at the first find;
  - which route is recorded when more than one finds the counterpart;
  - whether the reading guide that points to a schema type counts as `guide` or `schema`;
  - where [`DR-domain.md`](briefs/DR-domain.md)'s step-5 search of the part's extract and the skeleton goes (only `other` is left for it);
  - what an `absent` row records, since a list was read but nothing was found.

  The design, section 15, says: "A hypothesis until measured: the order." Testing the order needs to know, for each row, which routes were read and which found the counterpart. The log keeps one route per row, and nothing for the routes that missed. So the coordinator's count is a count of first finders under an unstated order, not a rate per route.
- **Fix:**
  - State the order and the stop rule. Either read all four routes for every row, or stop at the first find and say so.
  - Replace `route` with one column per route (`guide`, `tree`, `schema`, `lookup`), each `found`, `missed` or `not read`, plus `other` naming the place.
  - State what an `absent` row records.

### RS1-4, blocking: nothing the agent runs checks the not-held lines, and nothing checks that they are all there

- **Evidence:**
  - The test: in the scratch copy I wrote three bad lines in [`not-held-reads.tsv`](domain/review/not-held-reads.tsv):
    - a place that doesn't exist (`nowhere-real/path.md`);
    - a line for DRF-PAY-1, whose Shopify cell is held;
    - an id that doesn't exist (DRX-NOPE-1).
  - `check_domain.py --part` reported **0 problems**. `check()` calls `check_not_held_reads` only `if only is None`, that is, for the whole domain, never under `--part`.
  - Called directly, `check_not_held_reads` reports the held cell and the missing id, but accepts any non-empty string as a place.
  - `NOT_HELD_READ_PLATFORMS` is `set()`, so a not-held cell with no line passes. Set to `{shopify}`, it reports 812 problems, the 810 missing lines across all 811 cells plus the two bad lines. So switching on a whole platform can't check a 50-row part.
  - The design says "The checker requires a line for every 'not held' cell the migration writes". At this commit the checker doesn't.
  - The sheet's "fix every failure" (line 39) suggests the check covers these lines. These lines are what the second reader of the not-held verdicts reads.
- **Fix:**
  - Run `check_not_held_reads` under `--part` for the part's rows.
  - Require a line for every row of [`shopify-not-held-part1.tsv`](domain/review/shopify-not-held-part1.tsv) whose Shopify cell stays `not held`.
  - Check that each place is a path that exists or a key that resolves.
  - Correct the design's sentence until the checker does this.

### RS1-5, minor: step 4's basis instruction is incomplete

- **Evidence:**
  - 41 of the 50 rows have one holder and an empty basis.
  - Once Shopify is held, two platforms hold the item, and the check requires a group for each holder. Writing Shopify's group alone fails ("the basis names no group for woocommerce").
  - Step 4 says only "put Shopify in the basis", and it assumes a `declared meaning` group exists. Of the 50 rows, 3 have one and 8 have `role` groups.
  - It also offers only `declared meaning` or `role`, though [`DR-domain.md`](briefs/DR-domain.md) allows `standard` and `link` as well. None of the 50 has those yet.
- **Fix:** write a group for every holder, under [`DR-domain.md`](briefs/DR-domain.md)'s four bases. The other holder's group is read from its own description at its key; a holder seen only in an instance goes in a group of its own.

### RS1-6, minor: `closes_by` on a row that becomes established

- **Evidence:**
  - 46 of the 50 rows carry `closes_by` `capture`.
  - [`DR-domain.md`](briefs/DR-domain.md) says: "Leave `closes_by` empty on a row that is established."
  - The sheet doesn't mention it, and `check_row` doesn't check it.
- **Fix:** add to step 4: where the cells, basis and meanings now make the row established, empty `closes_by`.

### RS1-7, minor: the absent outcome's evidence form isn't stated, and no Shopify list can show a rule or a setting absent

- **Evidence:**
  - The sheet gives an evidence form only "where Shopify now holds the item" (step 4).
  - The check requires an evidence entry on an absent cell. That entry's item must be the list's own entry at the key cited, not the item looked for (the "row … is type OrderTransaction, not setPaidNoSuch" test). Only [`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md)'s DRE-EXT-1 shows this form.
  - *A reading of `check_absent` (not run):* for a schema list, the looked-for string is compared only with the names of types and members. Any phrase that isn't exactly a name would pass, as long as its evidence item resolves.
  - Shopify's lists with bound `platform` that the coordinator ruled on are the admin schema types (two captures), `WebhookSubscriptionTopic`, `admin-webhook-topics`, `dev-dashboard-scopes` and `admin-permission-tree`. None lists rules or settings, and 21 of the 50 rows are rules (11) or settings (10).
- **Fix:**
  - State the absent evidence entry: the list's own entry at the cited key, with the looked-for item as the cell's value.
  - State which list serves which file: events, the topics; actors, the scopes or the permissions; fields, states and records, the schema types.
  - State that a rule or a setting isn't shown absent by a list of names.
  - Include absent verdicts in a second reader's sample.

### RS1-8, minor: one second reader is missing, and the other's set is chosen by the first reader

- **Evidence:**
  - The design's section 15 says "a second reader checks a seeded sample of its 'not held' verdicts". The sheet's measures (line 35) name only the kinds' reader.
  - That reader classifies only the rows the agent wrote as `held another way`. So disagreement at the boundary with held as itself, or with not a realization, isn't measured. The 27 December measure had 3 rows of 29 that were not a realization.
- **Fix:**
  - Name both second readers in line 35.
  - Give the kinds' reader a seeded sample of `held as itself` rows as well, and allow the answer "not a realization".

### RS1-9, minor: nothing checks the run log

- **Evidence:** no script checks:
  - that the log holds each of the 50 ids once;
  - that `outcome` and `kind` match the cell written (a third part means `held another way`; `not held` means a line in [`not-held-reads.tsv`](domain/review/not-held-reads.tsv));
  - that `outcome`, `kind` and `route` take only their listed values.
- **Fix:** have a script derive `outcome` and `kind` from the cells, keeping only `route`, `shopify_words` and `note` in the log. Or add a check of the log.

### RS1-10, minor: the selection rule and how it was drawn aren't stated

- **Evidence:**
  - 49 of the 50 rows rest on a decision only through their record. DRR-PAY-53 alone is named in `depends.tsv` directly.
  - Under that rule, 612 of the 811 rows qualify, so "rows architecture's decisions rest on go first" sets few rows aside.
  - Neither the sheet nor any file in [`method/`](../../method) names how the sample was drawn. No file there holds the seed. I reproduced the set only by trying 96 combinations.
- **Fix:**
  - State the rule: an item rests on a decision where `depends.tsv` names it or its record.
  - State the procedure: population sorted by id, `random.Random(20261227).sample(…, 50)`, output sorted. Or name a script that does it.

## Re-check, 27 December

I re-checked findings RS1-1 to RS1-4 against commit [`500c69f6`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/500c69f6a94c4cb1ac94f23d7a3f5c8a1210eec2). I read the revised sheet, [`inspection-RS1-taken.tsv`](inspection-RS1-taken.tsv), and the diff of [`method/check_domain.py`](../../method/check_domain.py) from [`09cbd9fb`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/09cbd9fb0f2e871553900095a18845342f61b2ba). I ran the revised checks in a copy of [`studies/class-model/domain/`](domain) under the scratchpad. At [`500c69f6`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/500c69f6a94c4cb1ac94f23d7a3f5c8a1210eec2), [`method/test_domain_check.py`](../../method/test_domain_check.py) passes ("all domain_merge and check_domain tests pass"), and the whole check reports 0 problems.

**Result: two fixed, two partly fixed.** RS1-2 and RS1-3 are fixed. RS1-1 and RS1-4 are partly fixed. The revision also adds three new minor problems (RS1-11 to RS1-13).

| Finding | Verdict |
| --- | --- |
| RS1-1 | partly fixed |
| RS1-2 | fixed |
| RS1-3 | fixed |
| RS1-4 | partly fixed |

### RS1-1: partly fixed

**What is fixed:**
- The rate and "still not held" are gone from the sheet.
- Line 5 now says: "Each of the five outcomes below is an answer, "not held" as much as any other."
- The outcomes are named neutrally.

**What is not:** line 3 now points the agent to this inspection: "Revised after its inspection ([`studies/class-model/inspection-RS1.md`](inspection-RS1.md))". [`DR-domain.md`](briefs/DR-domain.md) tells the agent to read the files its sheet names, so the agent may read this report. RS1-1's own evidence above quotes "41 of 50", "82%" and "most of them held another way". The pointer puts back the leaning the revision took out. Line 3 also still names the design's section 15, whose "Why" gives the same rate. That was so before the revision too; I didn't raise it then.

**Fix:**
- Drop the pointer to the inspection from the sheet. The commit and the taken file already record it.
- Say that [`DR-domain.md`](briefs/DR-domain.md)'s quotes are all the agent applies from section 15, and that the agent doesn't read its "Why".

### RS1-2: fixed

**What is fixed:**
- The outcome `held, no kind fits` exists in the sheet (step 3) and in the run log.
- The sheet tells the agent to put Shopify "in a `role` group of its own".
- Those rows go to the second reader (line 58).

**What is left:** `check_run_log` can't tell that outcome from `held as itself`, since both cells have no third part. Nothing checks the `role` group of its own. In the copy, a row logged `held, no kind fits` with `declared meaning: shopify, woocommerce` passed with 0 problems. See RS1-13.

### RS1-3: fixed

**What is fixed:**
- The steps have a fixed order: `tree`, `schema`, `lookup`.
- Every step is read for every row (line 21).
- Each step's result has its own column (`found`, `missed` or `not read`), and `found_by` names the first step that found the counterpart.
- So each step's share can be counted from its own column, whatever the order.

**What is left:** see RS1-13.
- `check_run_log` doesn't check that `found_by` agrees with the step columns, or with the outcome. In the copy, these two lines passed:
  - DRT-ORD-14, `not held`, every step `missed`, `found_by` `tree`;
  - DRE-ORD-5, `not held`, every step `found`, `found_by` `none`.
- *A reading:* one `lookup` column holds both the lookup in the row's words and the lookup in Shopify's words (line 19). The design's section 15 measures those two apart.

### RS1-4: partly fixed

**What is fixed:**
- `check_not_held_reads` now runs under `--part`, on the part's rows.
- `check_run_log` refuses a row logged `not held` that has no line. Tested in the copy: "DRR-ORD-3: outcome 'not held' … (or its [not-held-reads.tsv](domain/review/not-held-reads.tsv) line is missing)".
- A mismatch between the log and the cell is caught: "DRR-ORD-12: outcome 'held as itself' … is not what its shopify cell holds".
- A place that names nothing is refused: a URL, `nowhere-real/path.md`, and `method/sh_access.py tree` each fail `place_exists`.

**What is not:**
- **Completeness still rests on the run log being whole, and nothing checks that it is.** In the copy, DRF-ORD-28, DRT-ORD-5 and DRT-ORD-9 have no run-log line and no [`not-held-reads.tsv`](domain/review/not-held-reads.tsv) line. They are rows of the 50 in DR-ORD-1, with their cells left `not held`, and `--part` reported nothing for them. `required` is `set()` under `--part`. The sheet's "Check that the run log has a line for each of the 50 rows" is left to the agent and the coordinator by hand.
- **`place_exists` takes any path in any of the five repositories, this one included,** and a folder as well as a file. Each of these passed: [`README.md`](../../README.md), [`PLAN.md`](../../PLAN.md), [`structures/shopify`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify) and [`method/sh_access.py`](../../method/sh_access.py). A line saying `README.md ; PLAN.md` passed for DRE-ORD-5. The check tests that a place exists, not that it was read for the item. Line 27 asks for "a key, or a path in observed-sh".

**Fix:**
- Under `--part`, and in the whole check, require a run-log line for each id of [`shopify-not-held-part1.tsv`](domain/review/shopify-not-held-part1.tsv) in the part. That makes a not-held line required for each of the 50.
- Accept only files, not folders, and only in the evidence repositories, not this one.

### What the revision breaks

**RS1-11, minor: line 26 understates Shopify's complete lists.**
- **Evidence:**
  - Line 26 says the lists are "the Admin API's types and its webhook topics".
  - At [`500c69f6`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/500c69f6a94c4cb1ac94f23d7a3f5c8a1210eec2), [`select/complete-lists.tsv`](domain/select/complete-lists.tsv) holds 14 Shopify lists. The ones with bound `platform` and the coordinator's ruling of 13 December include `dev-dashboard-scopes` (an app's access scopes) and `admin-permission-tree` (staff permissions).
  - 5 of the 50 rows are actors (DRA-EXT-52, DRA-MKS-2, DRA-STO-109, DRA-STO-18, DRA-STO-23), and DRA-EXT-52 is an app scope. The sheet's sentence would turn the agent away from the lists that can show such an item absent.
- **Fix:** name the lists that hold scopes and permissions, or say "the ruled lists of [`complete-lists.tsv`](domain/select/complete-lists.tsv)".

**RS1-12, minor: the schema step's place, as [`schema_type.py`](../../method/schema_type.py) prints it, fails the place check.**
- **Evidence:**
  - Line 27 says to name places "as the tools print them".
  - [`schema_type.py`](../../method/schema_type.py) prints `source: observed-sh@b22c71ed…:raw/runs/20260930T002617Z-graphql-introspection/fetch.warc.gz`, then `locator: 1029798 (type <name>)`.
  - `place_exists` returns False for both lines as printed.
  - A key that `sh_access.py lookup` prints passes.
- **Fix:** say which form the schema step's place takes (the `items.jsonl` key the extract gives), or teach `place_exists` to read the form [`schema_type.py`](../../method/schema_type.py) prints.

**RS1-13, minor: `check_run_log` checks the outcome against the cell, but not the route columns or the role group.** The evidence and fix are under RS1-2 and RS1-3 above. Fix: refuse these lines:
- a `found_by` step whose own column isn't `found`;
- `found_by` `none` where a step is `found`;
- a held outcome with `found_by` `none`;
- `held, no kind fits` where Shopify isn't alone in a `role` group.
