# Inspection RS2: the run sheet for parts 2 to 9

**Inspector:** an agent that made none of the sheet, working from [`studies/class-model/briefs/IN-run-shopify-2.md`](briefs/IN-run-shopify-2.md) and the files it names, at commit [`95a14d26`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/95a14d269ff67524fe431c56f36e40f499b07d93) (branch `capability-map`). I changed no file but this one, and committed nothing.

**What I read:**
- the diff from [`studies/class-model/briefs/DR-run-shopify-not-held.md`](briefs/DR-run-shopify-not-held.md) to [`studies/class-model/briefs/DR-run-shopify-not-held-2.md`](briefs/DR-run-shopify-not-held-2.md), and the new sheet whole;
- [`studies/class-model/domain/review/shopify-not-held-run1.tsv`](domain/review/shopify-not-held-run1.tsv);
- `check_run_log` in [`method/check_domain.py`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/95a14d269ff67524fe431c56f36e40f499b07d93/method/check_domain.py#L860-L907) (lines 860 to 907), the constants it uses, and where `check` calls it (lines 982 to 984: every log matched by `review/shopify-not-held-run*.tsv`);
- the part files [`studies/class-model/domain/review/shopify-not-held-part1.tsv`](domain/review/shopify-not-held-part1.tsv) to `part9.tsv`.

To say which rows "remain", I read the domain's rows as the checker reads them (the merge of [`method/domain_merge.py`](../../method/domain_merge.py)), and only the `id` column of [`review/shopify-not-held-sample.tsv`](domain/review/shopify-not-held-sample.tsv) and [`review/shopify-not-held-population.tsv`](domain/review/shopify-not-held-population.tsv). I did not read [`DR-domain.md`](briefs/DR-domain.md), the design, part 1's inspection or its readers' files: my brief doesn't name them.

**Verdict:** no blocking finding, and seven minor ones (RS2-1 to RS2-7). The sheet can go to agents as it is. Two of the fixes change what agents write, so they are best made before the agents start: RS2-1 (one sentence) and RS2-7 (the shared reads file).

Every statement below is a fact, at [`95a14d26`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/95a14d269ff67524fe431c56f36e40f499b07d93), unless it is marked as a reading.

## Check 1: does the change presuppose an answer, or leave an agent unsure what to write?

**What held:**
- **The route is still a procedure, not an answer.** The five outcomes still follow from what Shopify's sources show. Step 3, which says how each outcome is written, is unchanged by the diff.
- **The run log says what each outcome writes under the new route** (sheet 2, lines 44 and 45):
  - `schema` is always `not read`;
  - for a held row, the step after the one that found it is `not read`;
  - `found_by` is `tree`, `lookup`, `other` or `none`.
- **Each agent's rows are named.** Line 9 names the file by `<N>`, the part the starting message gives, and says to read all of it.

**What didn't:**
- RS2-1: what to log when an item is shown absent from a schema's list.
- RS2-3: the new `declared meaning` sentence.
- RS2-4: line 3's "only".

## Check 2: does the run log pass `check_run_log`, and does the measure support dropping the schema?

**The run logs as they stand:**
- `run1` as committed passes `check_run_log`, with no problems.
- `run2` to `run9` hold only the header (`RUN_LOG_COLUMNS`). The glob that `check` reads with `--part` matches them, and they pass.

**Part 1's log, refilled as sheet 2 fills it.** I rewrote run1's 50 lines as sheet 2 says:
- `schema` is always `not read`;
- a held row the tree found: `lookup` is `not read` and `found_by` is `tree`;
- any other held row: `found_by` is `lookup`;
- `absent` and `not held` rows: `tree` and `lookup` are `missed`, and `found_by` is `none`.

I ran `check_run_log` on the rewritten log against the current cells and [`not-held-reads.tsv`](domain/review/not-held-reads.tsv), and it found no problems for any of the five outcomes:

| Outcome | Rows | Found by |
|---|---|---|
| held as itself | 20 | 17 by tree, 3 by lookup |
| held another way | 6 | 3 by tree, 3 by lookup |
| held, no kind fits | 1 | tree |
| absent | 7 | none |
| not held | 16 | none |

I also tried single lines:
- A held line found by `other` (tree and lookup both `missed`) passes, as it should.
- `found_by lookup` on a row the tree found is caught, as it should be.
- `not held` with a step that found the item is caught, as it should be.

**The measure:**
- In run1 the schema found the counterpart in 10 of the 27 held rows. In each of the 10, the tree or the lookup found it as well:
  - all three steps found it in 6 rows;
  - the schema and the lookup in 3;
  - the tree and the schema in 1.
- No row was found by the schema alone.
- The three rows with `found_by` `schema` (`DRE-CUS-19`, `DRE-ORD-527`, `DRF-ORD-572`) were each also found by the lookup.
- Every held row was found by the tree or the lookup.

So the sheet's sentence "in the first part it found no item the other two missed" is a fact of run1.

- **Reading:** the measure supports dropping the schema as a search step, within what 27 held rows can show. Finding 0 of 27 puts the share of held items that only the schema finds below about 11%, at 95% confidence (the rule of three: 3/27).
- It does not show that the schema is unneeded for `absent` (RS2-1).
- Run1's `found`/`missed` columns cannot show whether a later step would have changed a cell written at the first find (RS2-5).
- **Both remaining steps find items the other misses:** of the 27 held rows, the tree alone found 4 and the lookup alone found 6. So the measure supports keeping both.

**What didn't:** RS2-2, the checker doesn't test sheet 2's conventions.

## Check 3: do the part files hold every remaining row once, with no part folder split between two of them?

**What held:**
- **The population.** The merge of the current parts has 777 rows where Shopify's cell is `not held` and another platform holds the item (its cell's how is in `M.PRESENT`). 16 of them are part 1's: its rows that are still `not held`.
- **The part files.** `part2` to `part9` hold 761 rows: 65, 102, 93, 103, 103, 96, 107 and 92.
  - No id appears twice, within a file or across files.
  - None of part 1's rows is among them.
- **Coverage.** Each of the 711 remaining rows that are neither part 1's nor the earlier sample's is in exactly one file. The appendix tests what the other 50 are.
- **The `file` and `part` columns** are each row's own: no mismatch.
- **No part folder is split.** Each of the 47 part folders in parts 2 to 9 is in exactly one part file, and so is each pair of part folder and file.
- **Folders shared with part 1.** 22 of these folders also hold part 1's rows. Reading: part 1 is done, so no two agents write one folder at once.

**What didn't:**
- RS2-6: the earlier sample and the rows no architecture decision rests on are now included, and the sheet doesn't say so.
- RS2-7: every agent writes the same [`not-held-reads.tsv`](domain/review/not-held-reads.tsv).

## Findings

### RS2-1 (minor): an `absent` row shown from a schema's list. What does the agent log, and does it read the schema?

**Evidence:**
- Sheet 2, line 18: the schema "is not a search step"; "use [`method/schema_type.py`](../../method/schema_type.py) to cite a schema item a step found, and log `schema` as `not read`".
- Line 23 keeps the schemas' types, and the Admin API's webhook topic enum, among the lists an `absent` cell cites.
- In run1, 7 rows are `absent`. Their notes cite:
  - the topic enum: 4 rows (`DRE-CFG-2`, `DRE-CUS-10`, `DRE-MKS-6`, `DRE-ORD-5`);
  - the permission tree: 2 rows;
  - the Dev Dashboard's scopes: 1 row.
- An agent that shows an item absent from a schema's list reads the schema. The sheet doesn't say whether that read is the `schema` step. Line 18 also covers only "a schema item a step found", so it doesn't say that a list's entry is cited with [`method/schema_type.py`](../../method/schema_type.py).

**Reading:** an agent might:
- log `schema` as `found` or `missed` (the checker accepts both: RS2-2); or
- take "not a search step" to mean "don't read the schema", and leave `not held` a row that a schema's list shows absent. That would shift the outcome shares the coordinator measures.

**Fix:** add to line 18: "Reading a complete list to show an item absent, a schema's types or an enum included, is not a route step: cite the list's entry with [`method/schema_type.py`](../../method/schema_type.py), and still log `schema` as `not read`."

### RS2-2 (minor): `check_run_log` doesn't test sheet 2's conventions

**What it checks** ([`method/check_domain.py`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/95a14d269ff67524fe431c56f36e40f499b07d93/method/check_domain.py#L880-L902), lines 880 to 902):
- the closed values;
- the outcome against the cell;
- the kind;
- for held outcomes, that `found_by` is the first step that found the item;
- for `not held`, that `found_by` is `none` and no step found it.

**What it doesn't check:**
- that `schema` is `not read`;
- that a step after the find is `not read`;
- an `absent` line's steps and `found_by` (line 901 tests only outcomes that start with "held").

**Shown by test:** two lines that break sheet 2 both pass:
- a held line with tree, schema and lookup all `found`, and `found_by` `tree`;
- an `absent` line with the tree `found` and `found_by` `tree`.

Also, `seen` is kept per file, so an id logged in two parts' logs is not caught.

**Effect (a reading):** lines in part 1's style can mix into the coordinator's measure unnoticed: each step's share, and the cost per row.

**Fix:** in `check_run_log`, for `run2` and later:
- `schema` is `not read`;
- for a held row, every step after `found_by` is `not read`;
- for `absent`, `found_by` is `none` and no step is `found`;
- an id in two run logs is a problem.

Then confirm that run1 refilled as above still passes. The refilled file I tested is temporary, at `/tmp/claude-0/s/175695490003/scratchpad/run1-as-sheet2.tsv`.

### RS2-3 (minor): the new `declared meaning` sentence is a rule, not a cheaper route, and its source isn't cited

**Evidence:**
- Sheet 2, line 30, added by the diff: "A sentence of Shopify's help center, cited by its lines, is Shopify's own description."
- This changes which basis a holder gets. Where a sentence of the help center states the purpose and the party, the basis becomes `declared meaning` rather than `role`. That holds for parts 2 to 9 only, unless part 1 already applied it.
- I did not read [`DR-domain.md`](briefs/DR-domain.md)'s "The bases" (my brief doesn't name it), so I cannot say whether it agrees.

**Fix:**
- Cite where the rule comes from.
- If [`DR-domain.md`](briefs/DR-domain.md) doesn't already say it, make the change there, where the bases are defined, and check part 1's rows against it, so all parts apply one rule.

### RS2-4 (minor): line 3 says the sheet changed "only where that part's measure showed a cheaper route". It changed more.

**Evidence:** beyond the route, the diff also changes:
- the population (line 9): no architecture-decision filter, and the earlier sample is no longer left out (RS2-6);
- the `declared meaning` rule (RS2-3);
- the scope of the second reading (line 51, RS2-5);
- the cap, from 60 calls to 70 (line 61).

**Fix:** replace "only" with the list of changes, each with its source.

### RS2-5 (minor): the blind second reading is narrowed without cited evidence, and it is now the only guard on the stop-at-first-find rule

**Evidence:**
- **The old sheet** had a reader, blind to the agent's calls:
  - read the kind of every `held another way` and `held, no kind fits` row, and of a seeded 10 `held as itself` rows;
  - read a seeded sample of the `not held` rows again.
- **Sheet 2, line 51:** "a seeded sample of each part's rows", with no size or seed.
- **The kinds rows are few.** In run1 they were 7 of 50 rows (6 `held another way` and 1 `held, no kind fits`).
- **What run1 shows about stopping.** Sheet 2 stops at the first step that finds the item. Run1 shows only that, in 17 of the 27 held rows, a later step found something too.

**Reading:** run1's columns cannot show whether reading on would have changed the value or the kind written.

**Fix:**
- Keep the blind reading of the kind for every `held another way` and `held, no kind fits` row (at part 1's rate, a handful per part), or cite the agreement in part 1 that supports sampling them.
- State each part's sample size and seed, as part 1's sheet did.

### RS2-6 (minor): parts 2 to 9 include the earlier sample's 50 rows and the rows no architecture decision rests on, and the sheet doesn't say so

**Evidence:**
- **Part 1's population** was the rows an architecture decision rests on, less the earlier sample's 50: 572 rows (old sheet, lines 9 to 11).
- **Parts 2 to 9** hold 761 rows. That is the 777 rows now `not held` with another holder, less part 1's 16. The appendix tests that the 761 are exactly those rows.
- **The 50 rows beyond the 711.** The first 10 of them that I printed are ids in [`shopify-not-held-sample.tsv`](domain/review/shopify-not-held-sample.tsv), and each is still `- | not held` in Shopify with another platform holding the item.
- **Lines of reads.** [`not-held-reads.tsv`](domain/review/not-held-reads.tsv) has 16 lines, all part 1's.

**Reading:**
- Including these rows is what line 9 of sheet 2 says, and what complete reads need, so the files are right.
- The risk is in the measure. Parts 2 to 9 are the whole remainder, not a seeded sample like part 1, and some of their rows carry no decision. Their outcome shares are therefore not comparable with part 1's.

**Fix:**
- In line 9, say that the rows include the earlier sample's 50 and the rows no architecture decision rests on.
- In line 51, say that the shares are reported per part, and not pooled with part 1's as one sample.

### RS2-7 (minor): all eight agents write one [`not-held-reads.tsv`](domain/review/not-held-reads.tsv)

**Evidence:**
- `NOT_HELD_READS = "review/not-held-reads.tsv"` in [`method/check_domain.py`](../../method/check_domain.py): one file.
- Sheet 2, line 24, tells each agent to write its `not held` lines there.
- Line 9 splits the parts "so no two agents write one part file".

**What that means:**
- If the agents run at once in one working tree, their edits to this file can overwrite each other's.
- If they run in separate trees, the coordinator merges eight sets of appended lines.
- A lost line is caught: `check_run_log` fails a `not held` line that has no line of reads (line 891). Reading: only a check run after the last write catches it.

**Fix:** any one of these:
- one reads file per part, such as `review/not-held-reads-part<N>.tsv`, read by the checker as one set;
- the coordinator appends the lines from each agent's report;
- the sheet says the agents work in separate trees and the coordinator merges the file.

## For the coordinator, not findings

- **The cap.** Parts 2 to 9 hold 65 to 107 rows each, against part 1's 50 rows under 60 calls. Sheet 2 allows 70 calls and says the starting message gives each part's estimate. I didn't have part 1's cost per row, so whether 70 calls cover about 100 rows is the coordinator's estimate to state. If an agent reaches the cap, the sheet's "stop and report" keeps it safe.
- **The population file.** Its ids are compared with the current rows in the appendix.

## Appendix: computed by the call that wrote this report (`python3 -I`, the merge of the current parts at [`95a14d26`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/95a14d269ff67524fe431c56f36e40f499b07d93))

- Rows now `not held` in Shopify with another platform holding the item: 777. Of them, part 1's: 16; the earlier sample's: 50. The sample file has 50 ids, 0 of them shared with part 1.
- Parts 2 to 9 are exactly those rows less part 1's: True (761 rows; 0 missing, 0 extra).
- The rows of parts 2 to 9 beyond the 711 are exactly the earlier sample's: True (50 rows).
- [`shopify-not-held-population.tsv`](domain/review/shopify-not-held-population.tsv): 813 ids. 36 of them are no longer `not held` with another holder, and 34 of those are part 1's rows. The others:
  - `DRF-INV-6` (fields, DR-INV-1): shopify `ProductVariant.availableForSale; Product.hasOutOfStockVariants | stated in a complete list`; holders: salla not held, zid not held, woocommerce stated in a complete list, bigcommerce stated on a page
  - `DRS-CAT-6` (states, DR-CAT-1): shopify `ProductStatus.OUT_OF_STOCK | absent from a complete list at its commit`; holders: salla stated in a complete list, zid not held, woocommerce not held, bigcommerce not held
- Of those others, in parts 2 to 9: 0. Reading: they are not remaining rows by line 9's definition, so their absence from parts 2 to 9 is right, but why their cells changed since the population was drawn is not shown here.
