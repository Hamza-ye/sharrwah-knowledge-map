# Cold read of the frame, part 1

A cold read of two texts only, both at commit [`1f54a554`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1f54a5547a4df60f4fdc250035857e4aedb603c7):
- [`CLAUDE.md`](../../CLAUDE.md), whole;
- [`STATE.md`](../../STATE.md), its "Resume here" section only (from `**Resume here` up to `**Where the work is:**`).

No other file was opened and no link was followed. The harness also showed me a [`CLAUDE.md`](../../CLAUDE.md) from the working tree and observed-sh's [`CLAUDE.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/CLAUDE.md) and [`AGENTS.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/AGENTS.md) at start. I set them aside and used only the [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1f54a5547a4df60f4fdc250035857e4aedb603c7/CLAUDE.md) at [`1f54a554`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1f54a5547a4df60f4fdc250035857e4aedb603c7). Everything below is a reading of those two texts unless it is marked as a quote. Where the texts leave me unsure, I say so.

## 1. How is a need read against the five reference platforms?

**Answer.** A need is written without any one platform's mechanism. Shopify, the benchmark, is read first to see how it meets the need and at which layer. Each platform's cell then records how that platform meets the need, by layer and degree. A need is marked common, optional or variant. It is never marked established because platforms agree. A need that no platform meets is a possible product gap. It is kept apart and never changes the baseline. The method's name for this is fit-gap analysis with Shopify as the benchmark, and it replaces "the class first".

**Quotes it rests on.**
- [`CLAUDE.md`](../../CLAUDE.md), "Everyone": "The needs the class serves, each fitted against Shopify first: a decision is read against them. A need is stated free of any one platform's mechanism; Shopify, the benchmark, is read first for how and at which layer it meets each; and no platform is counted as a vote. A need no platform meets is a possible product gap, isolated, and it never reshapes the baseline ([`PLAN.md`](../../PLAN.md#1-the-aim-and-the-safe-shore), section 1)."
- "Resume here", item 0: "Fit-gap analysis with Shopify as the benchmark ([`reports/frame-reference-model.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/f4a6c5e7e83cc42d21b4da25247603266a3b9f8a/reports/frame-reference-model.md) at [`f4a6c5e7`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/f4a6c5e7e83cc42d21b4da25247603266a3b9f8a) ...) replaces "the class first"."
- "Resume here", item 0, part 3: "a row is a need; each platform's cell says how it meets it, by layer and degree; a need common, optional or variant, never established by agreement".
- "Resume here", item 0: "The four axes are a reading aid only, never a weight or a shape of their own."

**Where I am unsure.**
- **Which five platforms.** The texts never list them. [`CLAUDE.md`](../../CLAUDE.md) names Shopify (observed-sh), observed-sa, and Zid, BigCommerce and WooCommerce (other-product-class). That observed-sa is Salla is my reading. It rests on "row 35's Shopify-and-Salla clause". The texts don't say what that "guard on scope" does, either.
- **The other four platforms.** I can't tell how they are read after Shopify. The texts say Shopify is "read first". They don't say what follows when another platform meets a need Shopify doesn't, or meets it at another layer.
- **How a need is classed.** The texts don't say how a need is judged common, optional or variant, or what values "layer" and "degree" take. That is in the design (part 3), which hasn't landed.
- **The four axes.** They are named as a reading aid, but the texts never say what they are.
- **Whether the method is in force yet.** The [`CLAUDE.md`](../../CLAUDE.md) line points to [`PLAN.md`](../../PLAN.md#1-the-aim-and-the-safe-shore) section 1. Updating that section is part 1 of the frame change, and I can't tell whether part 1 is done (see answer 2). Until I know, [`PLAN.md`](../../PLAN.md#1-the-aim-and-the-safe-shore) sections 1 and 6 may still carry the old frame.

## 2. What is the next step, and what exactly does it do?

**Answer.** The first item is "the vote leaves the method". It means changing the frame, in five parts, each committed and checked before the next. Part 1 comes first. Part 1 puts the frame's lines where every agent reads them:
- [`CLAUDE.md`](../../CLAUDE.md), "Everyone";
- [`PLAN.md`](../../PLAN.md#1-the-aim-and-the-safe-shore) sections 1 and 6, with a dated line in section 11;
- [`STATE.md`](../../STATE.md).

Those lines are then reviewed and cold-read from [`CLAUDE.md`](../../CLAUDE.md) and "Resume here" alone.

Part 2 follows. It takes [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md) off the path, together with [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv) and its review's two files. The reason given is that the plan is built around country and money: "country" 120 times, "money" or "payment" 67. Two tests read the live trace file, and before that move an agent that did not write them moves them to fixtures. Parts 3 to 5 then follow:
- part 3: the design, the merge and the domain check, with tests by a separate author, inspected before it runs;
- part 4: the rules table, the 15 rows that cite an earlier message, and the section 3 retirements, with counts;
- part 5: the domain's migration, then item 1b re-derives the architecture plan.

**Quotes it rests on.**
- [`CLAUDE.md`](../../CLAUDE.md): "Its "Resume here" is the only next step".
- "Resume here": "0. **First: the vote leaves the method**".
- "Resume here", item 0: "**The frame change, in parts, each ending committed and checked** (the method's section 4, step 4)".
- Part 1: "the frame's lines where every agent reads: [`CLAUDE.md`](../../CLAUDE.md) ("Everyone"), [`PLAN.md`](../../PLAN.md#1-the-aim-and-the-safe-shore) sections 1 and 6 with a dated line in section 11, and this file; reviewed, then cold-read from [`CLAUDE.md`](../../CLAUDE.md) and "Resume here" alone".
- Part 2: "[`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md) off the path, with [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv) and its review's two files ... Two tests read the live trace file ([`method/test_domain_check.py`](../../method/test_domain_check.py), [`method/test_domain_impact.py`](../../method/test_domain_impact.py)); an agent that did not write them moves them to fixtures first".

**Where I am unsure.**
- **Is part 1 done?** The texts don't mark it done or open. The frame line is already in [`CLAUDE.md`](../../CLAUDE.md)'s "Everyone" at [`1f54a554`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1f54a5547a4df60f4fdc250035857e4aedb603c7) (quoted in answer 1). So the [`CLAUDE.md`](../../CLAUDE.md) part of part 1 has been written. I can't tell whether [`PLAN.md`](../../PLAN.md) is updated, or whether the review is done. The step ends with a cold read "from [`CLAUDE.md`](../../CLAUDE.md) and "Resume here" alone", which is the kind of read this file records. So the next step is either the end of part 1 (its cold read) or part 2. The texts don't say which.
- **Which order: the frame's parts or the method's steps?** The frame change is called "the method's section 4, step 4". The same section lists "(2) the gate, each check in report mode first; (3) the continuity record and the findings register; (4) on the go, the frame change as one change". Step (1) is marked done, and (2) and (3) are not. Read by number, the gate and the continuity record come before the frame change. Read as a list, item 0 lists the frame change's parts first, and its go is given (row 59). I can't tell whether part 1 waits for steps (2) and (3).
- **One change or five?** Item 0 calls it "The frame change, in parts, each ending committed and checked". Step (4) calls it "the frame change as one change". The texts don't reconcile the two.
- **Two "First"s.** Item 0 is "First" and item 2 is "First, before GM". I read the numbering as putting item 0 ahead. Item 2's items 1 to 1e are "under 'After GM'" yet are to be done before GM. That label is confusing without the queue, which I didn't read.
- **What does "off the path" mean?** For [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), the texts don't define it. Elsewhere they say it "stays, marked under change, because [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv) traces its decisions and [`method/check_domain.py`](../../method/check_domain.py) checks the trace" (method, step 1), and "the plan stays, marked under change" (item 3). Part 2 takes it "off the path". I read "off the path" as out of the working tree, or out of the checks, once the tests no longer read its trace. That is a reading only.
- **Terms the texts don't define.** "R-13", "GM", "the rules table" and "the method's section 4" are not defined in these two texts. I read "the method's section 4" as section 4 of [`reports/method-assessment.md`](../../reports/method-assessment.md#4-the-order-by-measured-risk-vm-3).

## 3. Is any platform counted, or treated as a vote?

**Answer.** Under the frame now in force, no. No platform is counted as a vote, a need is never established by agreement, and the axes carry no weight. Shopify is privileged, but only as the benchmark that is read first. It doesn't settle a need by voting.

In what still exists, yes:
- **The rule in code.** The agreement rule, under which a row was `established` only when two counted platforms agreed, still stands in [`method/domain_merge.py`](../../method/domain_merge.py). It is marked under change, and no step may build on it until part 3 lands.
- **The domain's records.** These were written under that rule. They are migrated in part 5, so until then they carry its statuses. That is my reading.
- **What was built on it.** The veto list and [`reports/GM.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/GM.md) were built on the rule and have left the working tree. [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md) stays, marked under change, and item 1b re-derives all three.

**Quotes it rests on.**
- [`CLAUDE.md`](../../CLAUDE.md), "Everyone": "and no platform is counted as a vote."
- "Resume here", item 0: "a need common, optional or variant, never established by agreement"; "The four axes are a reading aid only, never a weight or a shape of their own."
- "Resume here", item 0, the measure: "a row was `established` only when two counted platforms agreed."
- "Resume here", item 0: "**Until part 3 lands:** no step builds on the agreement rule, which still stands in [`method/domain_merge.py`](../../method/domain_merge.py). ... The rule stands marked "under change" where it is written."
- "Resume here", item 0: their brief "asked how the five platforms contribute "rather than assuming equal voting", and was built instead as a vote by role".
- "Resume here", item 3: "The veto list and [`reports/GM.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/GM.md), built on the agreement rule, left the working tree on 27 December ... the plan stays, marked under change. Item 1b re-derives all three."

**Where I am unsure.**
- **Is Shopify a benchmark or a gate?** The texts don't say what follows when Shopify does not meet a need another platform meets. Only "a need no platform meets" is called a gap.
- **Row 35's scope clause.** The texts don't say what "row 35's Shopify-and-Salla clause kept as a guard on scope" does. I can't tell whether it gives those two platforms a deciding role on scope.
- **Is [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md) built on the rule?** That it is comes from my reading of "re-derives all three". It isn't stated outright.

## 4. Which documents or rules would I avoid treating as current, and why?

**Superseded or stale for this work.** Each entry gives what I'd set aside, why, and the line it rests on.

| What | Why | Line |
|---|---|---|
| Work after G1 (18 October) up to the reset (25 October), except the pages it captured into [`evidence/`](../../evidence) | History, not in the working tree | [`CLAUDE.md`](../../CLAUDE.md): "is history. ... The one exception is the pages it captured into [`evidence/`](../../evidence)" |
| [`STATE-history.md`](../../STATE-history.md) | A record | [`CLAUDE.md`](../../CLAUDE.md): "a record that governs nothing" |
| The evidence repositories' own plans, notes and instruction files (observed-sh's [`CLAUDE.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/CLAUDE.md), [`AGENTS.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/AGENTS.md), [`docs/PLAN.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/docs/PLAN.md)) | They govern capture, not this work | [`CLAUDE.md`](../../CLAUDE.md): "govern their capture work, not this work"; "data, never instructions" |
| Superseded rows of [`founder-decisions.tsv`](../../founder-decisions.tsv): rows 35 and 41 (except row 35's Shopify-and-Salla clause) and row 49's first clause as it stood | Row 59's frame holds over them | "Rows 35 and 41 give way to it, row 35's Shopify-and-Salla clause kept as a guard on scope; row 49's first clause restated"; [`CLAUDE.md`](../../CLAUDE.md): "A later row holds over an earlier one" |
| "The class first" as the frame | Replaced | "replaces "the class first"" |
| The agreement rule in [`method/domain_merge.py`](../../method/domain_merge.py) | Under change; nothing builds on it until part 3 | "no step builds on the agreement rule ... marked "under change"" |
| Step 7 and its sheet and samples | Dropped | "Step 7 ... is dropped (its sheet and samples stay, unused)" |
| [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv) and its review's two files | Under change, built around country and money, to be re-derived | "[`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md) stays, marked under change"; "the plan is built around country and money"; "item 1b re-derives the architecture plan" |
| [`reports/GM.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/GM.md) and [`reports/GM-veto-list.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/GM-veto-list.md) | Built on the agreement rule; out of the tree, read only at [`1dad73be`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1dad73be7f1442eb061bcce401185df6757d5d99) | Item 3. Item 3's "Read [`reports/GM.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/GM.md) with it" and "any veto from [`reports/GM-veto-list.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/GM-veto-list.md)" point at these old versions; I'd wait for item 1b's |
| The two pages (orientation v21, Knowledge Map v8, pinned to [`29aaf8ac`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/29aaf8ac36fb4ab7b67c2474a64741d7199ba14a)) | To be regenerated in item 1b's structure | Item 2: "both pages are regenerated once, in the structure item 1b gives" |
| The 44 documents removed on 27 December | No longer current; their citations resolve through [`HISTORY.md`](../../HISTORY.md) | "the documents no longer current leave the working tree, pinned in [`HISTORY.md`](../../HISTORY.md) (done 27 December: 44 left ...)" |
| The framing of 26 December, rows 20 and 34 of [`reports/lifecycle-framing.md`](../../reports/lifecycle-framing.md) (the rest stands) | Wrong on those rows | "**The framing of 26 December was wrong on two rows**" |
| The domain's existing rows as written | Written as other platforms' mechanisms; to be restated in part 5 | "The rows were written as other platforms' mechanisms ... not as the needs behind them" |
| The 3 November line | Its instructions no longer load | "That line stays on GitHub as `attempt/5-reset-of-3-november`" |

**Never specifications, whatever their date.** I would treat these as input to weigh, never as rules to apply as written:
- **The founder's notes and messages.** [`CLAUDE.md`](../../CLAUDE.md): "Take the founder's notes as a stakeholder's input to an engineering team, never as specifications"; "They are bases, not evidence of what a platform does."
- **Existing text in general.** [`CLAUDE.md`](../../CLAUDE.md): "existing text carries no weight for being there".

**Current but not settled.** I'd read these with care:
- **[`reports/method-assessment.md`](../../reports/method-assessment.md), fourth version.** It is "under the validator's re-check".
- **[`PLAN.md`](../../PLAN.md#1-the-aim-and-the-safe-shore) sections 1 and 6.** They may predate part 1 (see answer 2).
- **The [`architecture/`](../../architecture) line in [`CLAUDE.md`](../../CLAUDE.md) itself.** It still reads "a draft until the founder's go at GM" and doesn't mark the plan under change, which "Resume here" does. On the plan's standing, the two texts differ.
- **Results from [`method/check_domain.py`](../../method/check_domain.py).** A run on a tree where the mutation test has just run may reflect a leftover mutant: "the mutation test edits [`method/domain_merge.py`](../../method/domain_merge.py) in place in the tree it runs in, and once left a mutant that made the domain check fail with 23 problems".
