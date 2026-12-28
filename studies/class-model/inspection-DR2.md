# Inspection of the domain design's change of 27 December (DR2)

*An inspection by an agent that made none of the design or its change, from [`briefs/IN-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/IN-domain-design.md). Repository at [`b07272f6`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/b07272f68c40f4db80f7e5b920e28611de67fb94) (branch `capability-map`), diff base [`1772f750`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1772f7509eada79feab2f0052c10bf5ce077b72d). Evidence: observed-sh at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6). This inspection changes no file but this one, and commits nothing. 25 tool calls.*

**How it was read.** I read the change (`git diff 1772f750 -- studies/class-model/briefs/DR-domain-design.md`), the whole design, the measures it cites, and the code and brief it changes. I recomputed the statuses from [`method/domain_merge.py`](../../method/domain_merge.py) on all 1,960 merged rows, with and without the Salla-or-Zid clause, and I ran [`method/test_domain_check.py`](../../method/test_domain_check.py) and [`method/test_domain_roles.py`](../../method/test_domain_roles.py) with the clause removed in both `establishing_group` and `check_domain.established_ok` (monkeypatched in a scratch runner; no file was changed). Scratch: `/tmp/claude-0/s/175695490003/scratchpad/inspection-dr2/`.

## The checks

### 1. Each change rests on its measure: partly

- **Held.** The realization column rests on the sample: 29 of 50 "held differently", Wilson 95% 44% to 71% ([`domain/review/shopify-not-held-sample.md`](domain/review/shopify-not-held-sample.md)). The 82% (69% to 90%), the 12 direct misses and "8 of the 12 in the help center only" match the sample's text.
- **Held.** Removing the three rules for want of a measure follows [`PLAN.md`](../../PLAN.md#9-keeping-it-coherent-across-sessions) section 9: "Without one it is a hypothesis to measure, and it steers nothing."
- **Not held: some claims go further than their measure** (DR2-6, DR2-7):
  - "Words are the cause" generalizes a lookup tool's recall to how the cells were filled;
  - the sample's one-reader caveat and its sensitivity check (76%) are dropped;
  - "3 of 27 development rows" isn't in the file it cites;
  - "the measure taken since points the other way" is said of the status guard, which the sample doesn't measure.
- **Not held: step 6a's order has no measure that is independent of the answer** (DR2-5).

### 2. The realization kinds against the 29 rows: not held

- **Held.** Each of the 29 ids is in the table exactly once (2+5+5+2+1+2+7+1+1+2+1 = 29).
- **Not held.** At least 12 of the 29 fit two kinds or none, or contradict the sample's own grouping. Two kinds aren't realizations, and one pattern the sample shows has no kind (DR2-3).

### 3. The cell's third part: not held

- **Parsing.** Today's parser rejects a three-part cell: `cell("Order.taxLines | stated in a complete list | another field")` returns `None`, the status becomes `undecided:cells`, and [`check_domain.py`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/245b54222c2edfcd24694624d857cc967d41bf7a/method/check_domain.py#L746-L748) (lines 746 to 748) fails the cell. 36 existing cells already hold " | " inside their value (DR2-2).
- **Presence.** A realized cell counts as held. So realization changes the status, and a partner's app counts as the platform holding the item (DR2-4).
- **Consistency with the basis rules.** Aligning `an app` and `an outside party` by `role` agrees with "role can't establish". It contradicts "Realization doesn't decide the status", and no rule says how the other kinds set `meanings` (DR2-4).

### 4. Step 6a: partly

- **Held.** "Absent stays what a complete list shows" keeps absence to a complete list, and a miss in the domain's words is not an absence.
- **Held.** The tools exist: [`method/sh_access.py`](../../method/sh_access.py) has `tree`, `lookup` and `newer`, and [`access/reading-guide.md`](access/reading-guide.md) exists.
- **Not held.**
  - The measure for "Shopify's words find" took those words from each row's evidence, that is, from the answer.
  - The tree-first order is unmeasured.
  - For the other four platforms there is no route and no measure (DR2-5).
  - The step 4 outcome "not held with what was read" has no place in the row (DR2-11).

### 5. The migration: partly

- **The 9 rows: held exactly.** Statuses recomputed from the code equal the stored ones on all 1,960 rows (0 differ). Without the clause, exactly the 9 named rows move from open to established: DRF-CAT-24, DRF-CAT-30, DRF-ORD-33, DRF-ORD-73, DRF-ORD-74, DRF-ORD-76, DRF-ORD-551, DRF-ORD-554, DRA-STO-104.
  - In every one of them, Salla and/or Zid is a counted holder aligned only by `role`.
  - In DRA-STO-104, WooCommerce is outside its role.
- **Counts: held.**
  - Shopify "not held": 811, all with another holder. The 813 became 811 because DRF-INV-6 and DRS-CAT-6 left; no sampled row left.
  - Salla 1,059, Zid 1,312, BigCommerce 1,647 and WooCommerce 1,562 "not held" while another platform holds the item. With no such condition, BigCommerce has 1,648 and WooCommerce 1,563.
  - [`newer-captures.tsv`](access/newer-captures.tsv): 1,103 keys in 759 rows; same 947, moved 48 (34 rows), changed 108 (95 rows). No key is "not there" or "unjudged", and every row has a `newer_key`.
  - 777 rows cite 19 runs in [`evidence/product-class/runs/`](../../evidence/product-class/runs).
- **A row under a removed rule: not held.**
  - The reading rule's clause stays in [`PLAN.md`](../../PLAN.md), Stage 4A, and the migration never touches it.
  - An existing test enforces the clause: with the clause removed, [`test_domain_check.py`](../../method/test_domain_check.py) fails one test, "MUST NOT establish: the aligning group holds neither Salla nor Zid, though Salla holds it: got 'established', want 'open'". [`test_domain_roles.py`](../../method/test_domain_roles.py) passes either way. I didn't capture [`test_domain_check.py`](../../method/test_domain_check.py)'s own result with the clause in place.
  - The fitness test's E3 states the same clause (DR2-1).
  - Item names made under the removed naming rule are neither re-read nor declared kept (DR2-12).
- **Matching by sha256: partly** (DR2-8). Nothing is lost when a key can't be matched: it stays cited here. But the match is undefined against the key's form, and it narrows "same source" to "same bytes".
- **The order: not held.** Step 6 (parser, checker, brief) must come before step 4, but it is listed after it (DR2-2). Putting the rows decisions rest on first, through [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv) and [`method/domain_impact.py`](../../method/domain_impact.py), can be done: both exist, and `depends.tsv` has 266 lines.
- **Outside section 15's files.** [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/245b54222c2edfcd24694624d857cc967d41bf7a/PLAN.md?plain=1#L265) line 265, [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/245b54222c2edfcd24694624d857cc967d41bf7a/architecture/fitness-test.md?plain=1#L622) line 622, [`architecture/fitness-recomputed.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/245b54222c2edfcd24694624d857cc967d41bf7a/architecture/fitness-recomputed.md?plain=1#L13) line 13, [`method/test_domain_check.py`](../../method/test_domain_check.py), and the reason given for rule (b) of [`method/domain_statements.py`](../../method/domain_statements.py) (DR2-1). The merge script's docstring (lines 52 to 56), its template text (line 682) and [`check_domain.py`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/245b54222c2edfcd24694624d857cc967d41bf7a/method/check_domain.py#L23) lines 23, 113 and 779 also state the clause; section 15 covers them only as "the template" and "the checker" (DR2-10).

### 6. What the change weakens: not held

The named risk, "a need only another reference serves is lost", comes from the realization column. The risk the removal creates is different: a row established on Shopify plus WooCommerce or BigCommerce, while the regional holders' sameness is a `role` reading. All 9 rows are of that kind (DR2-7).

### 7. Cost: partly

- **Arithmetic: held.** 811 × 116,000 ≈ 94 million; 200 × 116,000 ≈ 23 million; the total is about 140 million.
- **Not held.**
  - The base rate has no source: the sample itself estimates 1.5 to 2.5 million, unmeasured.
  - Steps 1 to 3 are not derived.
  - Some work is not costed: the reviews and re-reads the steps create.
  - The stop rule is ambiguous (DR2-9).

## Findings

### DR2-1 (blocking). The migration misses the reading rule in [`PLAN.md`](../../PLAN.md), and an existing test, and it counts a different "three rules" from [`STATE.md`](../../STATE.md)'s

- **Evidence.**
  - [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/b07272f68c40f4db80f7e5b920e28611de67fb94/PLAN.md?plain=1#L265) line 265, at [`b07272f6`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/b07272f68c40f4db80f7e5b920e28611de67fb94): "Each record is read from the held schemas of two or more platforms, one of them Salla or Zid where held … *Under revision (26 December):* … [`STATE.md`](../../STATE.md)'s queue item 1 removes it with its migration."
  - [`STATE.md`](../../STATE.md)'s three rules (line 59, risk F2; lines 124 to 127): the reading rule ([`PLAN.md`](../../PLAN.md), Stage 4A), the naming rule with its count, and the status guard, with E3 routed to item 1b.
  - Section 15's three rules (and section 12, item 8): the status guard, the naming rule and the count. None of the seven steps changes [`PLAN.md`](../../PLAN.md).
  - The same clause is enforced by a test: removing it fails [`method/test_domain_check.py`](../../method/test_domain_check.py)'s "MUST NOT establish … though Salla holds it" (run). Step 1 asks for "a test that must fail if the clause comes back", but doesn't say this test exists and must be inverted.
  - The fitness test's E3 states the clause: [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/245b54222c2edfcd24694624d857cc967d41bf7a/architecture/fitness-test.md?plain=1#L622) line 622 and [`architecture/fitness-recomputed.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/245b54222c2edfcd24694624d857cc967d41bf7a/architecture/fitness-recomputed.md?plain=1#L13) line 13. The design doesn't mention it.
  - The design's step 4 still justifies taking every Salla and Zid statement because "the rule of two needs them" ([`method/domain_statements.py`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/245b54222c2edfcd24694624d857cc967d41bf7a/method/domain_statements.py#L13), lines 13 and 145, rule b). That is a rule on where agents look, and the reason it gives is the clause being removed.
- **Fix.**
  - Name [`PLAN.md`](../../PLAN.md) Stage 4A's clause in section 15, and remove it in the same change (one method in force, [`PLAN.md`](../../PLAN.md#9-keeping-it-coherent-across-sessions) section 9).
  - Name the existing test, and invert it.
  - Say that E3 goes to item 1b.
  - Restate rule (b)'s reason on a measure, or mark it a hypothesis.

### DR2-2 (blocking). The order: a three-part cell breaks the parser and the check until step 6, which comes after step 4; the grammar is unspecified

- **Evidence.**
  - [`method/domain_merge.py`](../../method/domain_merge.py) `cell()` splits from the right once (`v.rsplit(" | ", 1)`). It returns `None` unless the last part is a how held, and the three-part example returns `None` (run). `presence()` then returns `None`, `compute_status` gives `undecided:cells`, and [`check_domain.py`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/245b54222c2edfcd24694624d857cc967d41bf7a/method/check_domain.py#L746-L748) lines 746 to 748 report the cell.
  - 36 cells already hold " | " inside their value, for example DRE-CAT-1's BigCommerce cell, `store/product/created | Fires when a new product is created. | stated on a page`. A plain three-way split from the right would read the description as the how held, and the how held as a realization.
  - Section 15 lists step 6 after step 4, while it also says "The brief is inspected before step 4 runs".
- **Fix.**
  - Put step 6 before step 4.
  - Specify the parse: the last part is a realization only when it is on the closed list and the part before it is a how held.
  - Test the parse on the 36 cells.

### DR2-3 (blocking). The closed list doesn't sort the 29 rows one to one

The cited wording below is the sample's `shopify_way` column, and its "Patterns" section. Each placement is *a reading*.

- **(a) The design's own definitions.**
  - DRF-CUS-3, "Customer.defaultAddress.city (a city on each address)", is stored on a relation of the same record. That is `another field`, not `derived` ("computed from other items, not stored").
  - DRF-ORD-106, "shows on the order status page (Order.statusPageUrl)", fits `another field` as well.
- **(b) `an app` against `another record`.**
  - DRF-CHN-19, "ProductResourceFeedback a sales-channel app reports", and DRX-CHN-2, "MarketingActivity records", are records that an app writes.
  - The sample puts DRF-CHN-19 under "A different record or status axis".
- **(c) `an app` against `a setting` against `another field`.** DRT-INV-5 reads "an app setting (Search & Discovery …) plus the variant's inventoryPolicy". The sample puts it under "A setting, template or plan assignment".
- **(d) A row put under `an app` with no app in it.**
  - DRA-STO-125 reads "the store owner or staff with Products view and the Agentic permission", a gate.
  - The sample puts it under "The same need with different values, gates or states".
- **(e) Two realizations in one cell.** DRR-ORD-16 reads "apps; Shopify's own feature is self-serve cancellation of unfulfilled items".
- **(f) Two kinds fit.**
  - DRT-MKS-16, "Markets: a market's regions; Shop.shipsToCountries", fits `another record` and `a setting` ("a store or market setting").
  - DRS-CFG-4, "store plan states: frozen, paused, deactivated", fits `a plan` and `another status axis`.
- **(g) Two kinds that aren't "another way than as the item itself".**
  - `stated only` (DRS-PAY-27) repeats the how held, "stated on a page".
  - `another bound` (DRR-CAT-36: 250 media against Salla's 10 images) is the same bound with another value. Section 3 handles that as `meanings` or `shape`.
- **(h) A pattern left out.**
  - The sample's pattern 4, "Shopify does it itself, by another mechanism" (DRR-PAY-54, DRA-PAY-11, DRA-EXT-20, DRA-STO-3), has no kind. Its four rows are spread over four kinds.
  - DRR-PAY-54, "Shopify converts itself … (MoneyBag)", as `another field` is a reading that the row doesn't state.
- **The count.** The design's placement contradicts the sample's own grouping for 4 rows: DRF-ORD-106, DRF-CHN-19, DRT-INV-5 and DRA-STO-125. 8 more fit two kinds or none: DRF-CUS-3, DRX-CHN-2, DRR-ORD-16, DRT-MKS-16, DRS-CFG-4, DRS-PAY-27, DRR-CAT-36 and DRR-PAY-54.
- **The readers.** Both placements are one reader's each. No agreement between readers was measured.
- **Fix.**
  - Give each kind a test that decides it, and an order among the kinds (for example: what holds the value first, then who writes it).
  - Allow a primary kind with others listed.
  - Drop `stated only`, and send `another bound` to `meanings` or `shape`.
  - Add a kind for "the platform does it itself where another hands it to a partner", or rule that case held directly.
  - Before step 4, have a second reader place the 29 rows blind, and report the agreement.

### DR2-4 (blocking). Realization changes presence and the status; a partner's app makes the platform a holder

- **Presence.**
  - Section 3 says a platform holds an item "when its cell is anything other than 'not held'", and `presence()` counts any how held but "not held" and "absent".
  - A realized cell has a how held, so it is a holder. It can turn a row `varies` (a holder beside an absence), it needs `meanings` and a basis wherever two hold, and it keeps a row from being `absent`.
  - "Realization doesn't decide the status" is therefore not true as written. The design also sets `role` for `an app` and `an outside party`, which makes a row of only `role` groups `inferred`.
- **Partner apps.**
  - `an app` includes "a partner's". A partner's app can serve almost any need, so Shopify would hold nearly every item, and could never be `absent`.
  - That is the mirror of F2, over-reading Shopify, and the design doesn't name it.
  - `counted_holders()` counts by platform, not by who realizes the item. Within its role, a partner's app counts toward established like the platform's own field.
- **Meanings.**
  - No rule says whether `another bound`, `another status axis` or `a plan` gives `meanings` `differ` or `same`.
  - The sample reads its pattern 5 as "the same need with different values, gates or states", while section 3 sends shape differences to `shape`.
  - So a re-read row's status depends on a choice nobody stated.
- **Fix.**
  - State each kind's default for `meanings` and basis.
  - Decide whether a partner's app is held and counted, or is a separate how held, or falls outside its role's witnesses.
  - Correct the sentence to say what realization does decide.

### DR2-5 (blocking). Step 6a's order and words rest on a measure that presupposes the answer; for the other four platforms it has neither route nor measure

- **The measure.**
  - [`inspection-access.md`](inspection-access.md), "Held-out recall", reads: "asked in Shopify's own words, taken from each row's evidence, 16 of the 18 missed places rank in the top 20".
  - Those words came from the known answer. Whether an agent reaches them by reading `sh_access.py tree` first was never measured.
  - IA-12: the tree's top level is "the tool's order, not Shopify's", with three menus merged by union.
  - The sample supports reading the help center (8 of 12 direct misses), not the tree-first order.
- **The other platforms.**
  - Step 6a's "their reference's own navigation" has no tool and no measure.
  - WooCommerce's reference is a release's source code (section 2), which has no navigation to read.
  - Step 5 reads its samples "as step 4 reads Shopify's".
- **The rule.** [`PLAN.md`](../../PLAN.md#9-keeping-it-coherent-across-sessions) section 9: a rule that changes where agents look rests on a measure.
- **Fix.**
  - Measure 6a's recall on step 4's first part against known answers, with agents given only the item and the tree, before the 811 run.
  - Scope 6a to Shopify, and mark it a hypothesis for the others until step 5 measures it.
  - Name each platform's route.

### DR2-6 (minor). Claims stronger than their measure

- **The cause.** "Words are the cause" rests on recall of [`sh_access.py`](../../method/sh_access.py), which was built on 26 and 27 December. That is not how the 811 cells were filled. The sample says: "I haven't checked how the cells were built". 29 of the sample's 41 counterparts are realizations, a structural cause.
- **What the design leaves out of the sample.**
  - The sample reads: "Every classification is a reading by one reader. Nobody else has checked them, and [`check_report.py`](../../method/check_report.py) has not been run on the quotes".
  - Its sensitivity check gives 76% (63% to 86%).
  - Section 15 and the risk table give 82% "measured" without either.
- **A figure.** "3 of 27 development rows": [`inspection-access.md`](inspection-access.md) gives the development set at @10 as 8/27 by path and 4/27 by path and type (line 136). The held-out "2 of 20" matches; 3/27 is not in the cited file. I didn't open [`recall-development.tsv`](access/recall-development.tsv).
- **Fix.** Mark the cause a reading, carry the caveat and the sensitivity, and correct or source 3/27.

### DR2-7 (minor). The risk named is not the one the removal creates

- **Evidence.**
  - Recomputed: in all 9 rows that become established, Salla and/or Zid hold the item and are aligned only by `role`. Example: DRF-CAT-24, the variant's price, of kind money, with basis `declared meaning: shopify, woocommerce; role: salla, zid`, and both regional cells "stated in a complete list".
  - "The measure taken since points the other way" can't apply to this guard: the sample measures Shopify's not-held cells only.
- **What exists today.**
  - The 8 fields among the 9 are of kind money (2), relation (5) and state (1). Section 3 sends every such join to independent review.
  - None of the 9 is in [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv) (grep).
  - Section 15 doesn't route the 9 there; step 7 only samples.
- **Fix.** Name the created risk, and route every row the removal establishes to the join review before it counts at GM.

### DR2-8 (minor). Step 3's "same bytes, by sha256" is undefined against the key's form, and narrows the brief

- **The key's form.** Keys read `<path> L6-L3910 --in <pointer> sha256:…` ([`rules.tsv`](domain/rules.tsv)): the sha256 is of the cited value, not of the file.
- **The cited files.** There are 336 distinct cited files: 279 `text.txt` and 57 `raw.txt`. Both are this repository's renderings, kept beside `fetch.json` and `rendered.html`. The evidence repositories hold pages in their own shapes, so file-level matches may be rare *(a reading; the design measures the count first)*.
- **A narrowing.** [`STATE.md`](../../STATE.md) item 1 says "holds the same source"; the design says "the same bytes", and doesn't say it narrowed the wording.
- **No source check.** 31 of the 336 files share a sha256 with another cited file (a page's `raw.txt` equal to its `text.txt`): the same bytes in two roles. The smallest file is 388 bytes, so a short file could match one from a different source.
- **The target's tier.** A target held only in a release tier (observed-sh's rule 8) wouldn't resolve as a tracked file.
- **What is lost.** Nothing: an unmatched key stays cited here.
- **Fix.**
  - Define the match: the file's bytes, then the key's lines and pointer resolved again, with the value's sha256 checked.
  - Require the same URL from `fetch.json`, and a tracked target.
  - State the narrowing.

### DR2-9 (minor). Cost: the base rate has no source; some work isn't costed; the stop rule is ambiguous

- **The base rate.**
  - Section 15 reads "the sample read 50 rows for 5.8 million".
  - The sample itself: "about 33 tool calls", and "total input was probably 1.5 to 2.5M tokens. That figure is an estimate; [`count_tokens.py`](../../method/count_tokens.py) was not run".
  - [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/245b54222c2edfcd24694624d857cc967d41bf7a/STATE.md?plain=1#L117) line 117 repeats 5.8 million without a source, and no working file I searched holds it.
  - So the rate of 116,000 a row, and the 94 and 23 million built on it, have no source.
- **Not derived.** "Steps 1 to 3: a few million".
- **Not costed.**
  - The re-read of the 95 rows with a changed capture, where they fall outside the 811 (not checked).
  - The independent review of every new money, state or relation join that step 4's new holders create (section 3).
  - DR2-3's second reader.
- **The stop rule.** "If that part passes this estimate" doesn't say whether the estimate is a rate a row or a total, or what "passes" means. Step 5's samples and step 7 have no stop rule.
- **Fix.**
  - Measure the rate with [`count_tokens.py`](../../method/count_tokens.py), or take it from step 4's first part.
  - Derive steps 1 to 3, and cost the reviews.
  - State the stop as a number of tokens a row.

### DR2-10 (minor). Lines left stale or ambiguous

- **Stale.**
  - Section 2's table still names [`admin-graphql-schema/2026-10`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10) as the reference ("which the model cites 79 times").
  - Step 2's check still reads "the difference between `2026-10` and observed-sh's default is read by script, so that a later version is read only where a record changed". That is against section 13's new answer.
- **Ambiguous.**
  - "The registry's default" names two folders: observed-sh's [`index/structures.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structures.tsv), at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6), marks both `2026-10@2026-11-10` and `2027-01` with `default` "yes".
  - [`newer-captures.tsv`](access/newer-captures.tsv) maps all 1,096 schema keys to `2026-10@2026-11-10`.
- **Not named.** The clause stands in the merge script's docstring and template text, and in [`check_domain.py`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/245b54222c2edfcd24694624d857cc967d41bf7a/method/check_domain.py#L23) lines 23 and 779.
- **Fix.** Correct section 2 and step 2, name the API version, and list these lines.

### DR2-11 (minor). "Not held with what was read" has no place in the row

- **Evidence.**
  - Section 15, step 4, asks for it.
  - The cell is `<value> | not held`.
  - [`DR-domain.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/245b54222c2edfcd24694624d857cc967d41bf7a/studies/class-model/briefs/DR-domain.md?plain=1#L41) line 41 puts where the agent looked in `notes.md`, which the check doesn't read.
- **Fix.** Say where it is recorded, by row id, and whether a script checks it.

### DR2-12 (minor). The naming rule's effect on existing rows is neither migrated nor declared kept

- **Evidence.**
  - [`STATE.md`](../../STATE.md)'s F2 reads: "items named beside Salla's and Zid's terms are one cause of the 29 counterparts held another way" (a reading).
  - Step 4 re-reads Shopify's cells but not the items' names or grain.
  - "Done when" covers only "the removed clause's effect".
  - The parts' `notes.md` still carry the count of items Shopify alone holds, for example [`parts/DR-CAT-1/notes.md`](domain/parts/DR-CAT-1/notes.md).
- **Fix.**
  - State that the names stand, and why: the realization column now reads them across platforms. Or add a step that re-reads them.
  - Mark the counts as history.
