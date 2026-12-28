# Cold read, end of day 28 December (second)

**What was read, and nothing else:** [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/45b5ee594636dfc1d5426353286fcdee55666aed/CLAUDE.md) at [`45b5ee59`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/45b5ee594636dfc1d5426353286fcdee55666aed), and [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/45b5ee594636dfc1d5426353286fcdee55666aed/STATE.md) at [`45b5ee59`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/45b5ee594636dfc1d5426353286fcdee55666aed) from line 7 (`**Resume here`) up to line 47 (`**Where the work is:**`). Line numbers below are those files' lines at that commit. No other file was opened and no link was followed. The harness showed a different [`CLAUDE.md`](../../CLAUDE.md) at start (under [`/home/user/sharrwah-knowledge-map`](https://github.com/Hamza-ye/sharrwah-knowledge-map), which has no checks gate and no [`decisions-in-force.tsv`](../../decisions-in-force.tsv)); it was not used.

**What these two texts can't give.** [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/CLAUDE.md?plain=1#L34) (line 34) says to read [`decisions-in-force.tsv`](../../decisions-in-force.tsv) with [`founder-decisions.tsv`](../../founder-decisions.tsv), then [`PLAN.md`](../../PLAN.md), after "Resume here". This read stops before those files. So every answer below is limited to what the two texts state. Which founder rows hold, what the roles are, and what [`PLAN.md`](../../PLAN.md#1-the-aim-and-the-safe-shore) sections 1, 3, 9 and 11 say are not known from here.

---

## 1. What is in force?

- **The frame:** each need fitted against Shopify first. [STATE.md](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/STATE.md?plain=1#L10) line 10: "**In force:** the frame, each need fitted against Shopify first ([`founder-decisions.tsv`](../../founder-decisions.tsv) row 59; [`PLAN.md`](../../PLAN.md#1-the-aim-and-the-safe-shore) section 1)". Line 37 gives the go and what it replaced: "**The frame: go given (27 December, [`founder-decisions.tsv`](../../founder-decisions.tsv) row 59).** Fit-gap analysis with Shopify as the benchmark … replaces "the class first". Rows 35 and 41 give way to it, row 35's Shopify-and-Salla clause kept as a guard on scope; row 49's first clause restated." [`CLAUDE.md`](../../CLAUDE.md) restates it for every agent, under "Everyone": "The needs the class serves, each fitted against Shopify first: a decision is read against them."
- **The commit gate.** Line 10: "the commit gate, the checks before each commit ([`.githooks/`](../../.githooks), set with `git config core.hooksPath .githooks`)". [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/CLAUDE.md?plain=1#L33) line 33: "First set the checks gate … Never commit with `--no-verify`."
- **The findings register.** Line 10: "the findings register ([`studies/class-model/findings.tsv`](findings.tsv))".
- **The roles.** Line 10: "the roles ([`PLAN.md`](../../PLAN.md#3-who-does-what) section 3)".
- **The model:** the domain's tables. Line 11: "**The model in force:** the domain's tables in [`studies/class-model/domain/`](domain) on `capability-map`, unchanged since step 6." (See question 3.)
- **The founder's decisions, and the plan.** [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/CLAUDE.md?plain=1#L8) line 8: "[`founder-decisions.tsv`](../../founder-decisions.tsv):** the founder's decisions in force". Line 9: "[`decisions-in-force.tsv`](../../decisions-in-force.tsv) says which rows hold". Line 5 says [`PLAN.md`](../../PLAN.md) is "the authority on how the work is done".
- **Two parts of the ADR review, taken into the plan.** Line 29: "D3 and D4 taken in [`PLAN.md`](../../PLAN.md#3-who-does-what) section 3, the rest in the record". **Reading:** D3 and D4 are in force as part of [`PLAN.md`](../../PLAN.md), even though the ADR they came from is not.

**Where I'm unsure:**
- **The statuses in the model.** The frame is in force, but line 11 says the model's statuses still come from the old rule: "Its statuses still come from the agreement rule until part 3 lands." Line 35 says "the vote leaves the method". [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/CLAUDE.md?plain=1#L37) line 37 requires "one method in force, its migration in the same change". The texts declare this gap, and the cutover closes it. But they don't say how a reader should treat a status such as `established` in the meantime. **Reading:** treat it as the old method's output, not as a finding under the frame.
- **How much of the checks gate exists.** Line 10 puts in force only "the checks before each commit". Exit criterion 3 (line 18) also requires that "a pushed one is marked failed, and the slow suite runs on push in a separate copy". Path item (b), "the gate's mechanism" (line 27), is still listed. I can't tell whether (b) is complete or only its commit half is.
- **Whether path item (a) is finished.** Line 26 says "(a) the standards check and the findings register, running now". But line 10 says the register is in force, and line 19 says the catalogue was "written 28 December". "Running now" may be stale.
- **What the roles are.** They are not described in these texts.
- **Which founder rows hold.** Only rows 59, 35, 41 and 49 are mentioned here (line 37), plus 34 and 52 (line 20).

## 2. What is a proposal, not in force?

- **ADR-0001.** Line 12: "**A proposal, not in force:** [`architecture/adr/0001-document-with-published-standards.md`](../../architecture/adr/0001-document-with-published-standards.md) (ADR-0001), amended on its review ([`studies/class-model/review-adr-0001.md`](review-adr-0001.md))." Line 29: "it stays proposed until the first capability's documents confirm the parts they can, and item 1b the rest".
- **Proposals still to come, at the baseline gate:**
  - The 11 upward-pull lines. Line 20: "the 11 that rest on founder rows 34, 52 and 49 brought to the gate as proposed records".
  - The pilot's decision record. Line 21: "one decision record, status proposed, showing what it touches".
  - The decisions waiting at the gate. Line 25: "each decision waiting as a proposed record".
- **Not in force, and not a proposal either:**
  - Part 3's design and `migration/frame` (line 40: "inspected before it runs").
  - The pilot, which is "a test, not part of the model" and is "never merged" (line 30).

**Where I'm unsure:**
- **When ADR-0001 stops being proposed.** The two lines say it differently:
  - Line 19: "proposed until the pilot confirms it".
  - Line 29: "until the first capability's documents confirm the parts they can, and item 1b the rest".

  By line 29, part of ADR-0001 stays proposed past the baseline gate and through part 5, because item 1b comes after part 5 (line 44). Yet criterion 4 (line 19) has "the forms the work produces chosen from it" at the gate, and line 44 has item 1b use "the forms the gate chose". So part 5, the largest spend, would run on forms that are in part still proposed. The texts don't say whether that is intended, or how the confirmed parts are marked accepted one by one. Line 30 says only that "what the pilot finds is recorded here, in [`findings.tsv`](findings.tsv) and in ADR-0001's status".
- **What D3 and D4 are.** The texts never define them.
- **The status of [`reports/method-assessment.md`](../../reports/method-assessment.md).** Line 43 says its steps 2 and 3 "run on the path to the baseline gate". The texts don't say whether the report itself is in force, a proposal, or a report only.

## 3. Where is the model in force, who may change it, and how?

- **Where:** in [`studies/class-model/domain/`](domain), on the branch `capability-map`.
  - Line 11: "the domain's tables in [`studies/class-model/domain/`](domain) on `capability-map`, unchanged since step 6".
  - Line 30: "the domain's tables on `capability-map` stay the model in force, unchanged by it [the pilot]".
- **How it changes:** only by one checked cutover commit, made from the migration branch.
  - Line 11: "No pilot or migration branch exists; when they do, neither writes these tables, and the migration changes them only by one checked cutover (C-16)."
  - Line 42: "on its own branch (`migration/frame`), the model on `capability-map` staying in force and unchanged until one cutover commit lands every part at once, checked ([`PLAN.md`](../../PLAN.md#9-keeping-it-coherent-across-sessions) section 9, "One method in force")".
  - Line 40: part 3 lands "with part 5 in the one cutover (C-16), since [`domain/references.tsv`](domain/references.tsv) and [`domain/roles.tsv`](domain/roles.tsv) are part of the model".
- **Who:** the pilot never may (line 30: "never merged"). The migration may, but only through that cutover. Part 5 starts only on the founder's go at the baseline gate:
  - Line 34: "Part 5, the migration at scale, starts on that go."
  - Line 44: "**After the baseline gate, on the founder's go:** part 5".

  **Reading:** no one changes the model before the founder's go at the baseline gate. After it, it changes once, by the cutover commit, through the commit gate's checks.

**Where I'm unsure:**
- **Who makes and checks the cutover.** The texts don't name the role that makes it, or say what "checked" means beyond the commit gate. That is presumably in [`PLAN.md`](../../PLAN.md#3-who-does-what) sections 3 and 9, which I haven't read.
- **What C-16 is.** It is cited twice and never defined.
- **Where part 4 lands.** Part 4 is "the rules table, the 15 rows in force that cite an earlier message examined, and the method's section 3 retirements" (line 41). The texts don't say whether it lands on `capability-map` or on `migration/frame`, or whether it touches the model.
- **The order of the branches.** Line 40 says "the pilot branches from it" (`migration/frame`), and line 11 says neither branch exists yet. So `migration/frame` must be created before the pilot. The texts don't say when or by whom.

## 4. What is the one next step, and on whose word?

**The step:** ADR-0001's re-check by its reviewer, by diff. Then the pilot's brief, step (d2).

**On whose word:** the founder's.

- Line 13: "**The one next step, on the founder's word:** ADR-0001's re-check by its reviewer, by diff; then the pilot's brief, step (d2) below."
- Line 29: "Its re-check by diff is next".
- [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/CLAUDE.md?plain=1#L7) line 7: "Its "Resume here" is the only next step".

**Where I'm unsure:**
- **Which founder message gives the word.** Line 13 cites none: no date and no file. Line 15 cites "the founder, 28 December" for the baseline gate itself. [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/CLAUDE.md?plain=1#L36) line 36 says a go on a step is "recorded with the change it approves ([`PLAN.md`](../../PLAN.md#11-changes) section 11, [`STATE.md`](../../STATE.md) and the commit)". I can't verify the go from these two texts.
- **Who "its reviewer" is.** Presumably the author of [`review-adr-0001.md`](review-adr-0001.md), but no one is named.
- **Whether (b) and (c) are done.** The step jumps to path item (d1). That implies (b) and (c) are done or in hand, but question 1 shows (b) may not be. Line 20 shows (c) measured, but its removal is deferred to part 3 and the gate.

## 5. What must never be asked of the founder first?

**What Sharrwah is, its scope, its markets, or its business model.** None of these may be asked before the domain's views lay out the options. Even then, the question comes only as a choice among those options, each showing what it touches.

- [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/CLAUDE.md?plain=1#L38) line 38: "Never ask the founder what Sharrwah is, its scope, markets or business model before the domain's views lay out the options; a question then comes as a choice among them, each showing what it touches ([`PLAN.md`](../../PLAN.md#3-who-does-what), section 3)."
- [STATE.md](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/STATE.md?plain=1#L25) line 25 is consistent with it: "each decision waiting as a proposed record, showing what it touches and whether it can wait".

**Where I'm unsure:**
- **When the domain's views first exist.** The texts don't say whether they exist yet. **Reading:** the first are the pilot capability's (line 21: "its domain views"), so such a question can't come before the baseline gate.
- **What founder rows 34, 52 and 49 are about.** The 11 upward-pull lines go to the gate as proposed records (line 20), and they rest on those rows. If the rows concern scope or markets, those records must take the choice-among-options form. These texts don't say what the rows are.
