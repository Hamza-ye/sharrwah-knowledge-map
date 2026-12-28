# Review of the frame change, part 1 ([`1f54a554`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1f54a5547a4df60f4fdc250035857e4aedb603c7))

An independent review, by a reader who wrote none of the change. Written 28 December 2026. Read: the diff of [`1f54a554`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1f54a5547a4df60f4fdc250035857e4aedb603c7); [`reports/frame-reference-model.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/f4a6c5e7e83cc42d21b4da25247603266a3b9f8a/reports/frame-reference-model.md) at [`f4a6c5e7`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/f4a6c5e7e83cc42d21b4da25247603266a3b9f8a) (below, "the report"); [`founder-messages/2026-12-27-frame-method-and-memory.md`](../../founder-messages/2026-12-27-frame-method-and-memory.md) and [`founder-decisions.tsv`](../../founder-decisions.tsv) row 59 at [`1f54a554`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1f54a5547a4df60f4fdc250035857e4aedb603c7); and [`CLAUDE.md`](../../CLAUDE.md), [`PLAN.md`](../../PLAN.md) and [`STATE.md`](../../STATE.md) ("Resume here" to "Where the work is:") at [`1f54a554`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1f54a5547a4df60f4fdc250035857e4aedb603c7). Line numbers are at [`1f54a554`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1f54a5547a4df60f4fdc250035857e4aedb603c7). Not read, so not checked: [`reports/method-assessment.md`](../../reports/method-assessment.md) (its "failure N"), [`studies/class-model/review-frame.md`](review-frame.md), [`reports/agent-path-inventory.tsv`](../../reports/agent-path-inventory.tsv), [`decisions-in-force.tsv`](../../decisions-in-force.tsv).

**Verdict: not ready to stand as part 1.** The new section 1 text is mostly faithful, and it is sourced in established practice. But part 1's own scope is "[`PLAN.md`](../../PLAN.md#1-the-aim-and-the-safe-shore) sections 1 and 6" ([`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/97f29429ccd97d55cb4cdd913caa144d6f8fec17/STATE.md?plain=1#L11) L11), and the plan still states the frame being replaced in section 6 and in Stage 4A. Three rules the founder approved with the report, each of which changes results, are carried nowhere, and the queue lost a line. Each fix is a few lines of text.

## Blocking

**B1. Step 5 still uses the old test for a product gap, and step 6 sends agents to it.**
- [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d65657e01f9280523bd667c30e988ca85411169d/PLAN.md?plain=1#L389) L389 (section 6, step 5): "a need no reference supports, wherever it comes from: a possible product gap, isolated in [`studies/class-model/product-gaps.tsv`](product-gaps.tsv)".
- L390 (step 6, as changed): "A need the decision raises that no platform meets goes to the product-gap list (step 5)."
- L22: "a product gap, where no platform meets the need after a second reader's search in Shopify's words and the need's", and a misfit is "never a product gap".
- An agent that follows step 6 to step 5 meets the old test. That test has no second reader's search and no misfit outcome. The commit replaced this phrase in [`CLAUDE.md`](../../CLAUDE.md), section 6's step 6 and risk 10, but not here.

**B2. Stage 4A still sets a status by agreement, and the plan's only "under change" marker was removed.**
- L270: "Each item states whether it is established by the references that hold it, inferred, disputed between references, or open".
- L271: "**Two platforms at least.** Each record is read from the held schemas of two or more platforms".
- L243 (new): "no count of platforms sets a need's scope, status or variability".
- The commit deleted the old L237: "*Under change (27 December): the count by role is being replaced ([`STATE.md`](../../STATE.md), "Resume here", item 0).*" No marker is left in [`PLAN.md`](../../PLAN.md). Yet [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d65657e01f9280523bd667c30e988ca85411169d/STATE.md?plain=1#L19) L19 says: "The rule stands marked "under change" where it is written."
- So the plan now states both rules, and nothing says which one holds. L271 may be meant only as a rule on how many schemas are read. As written, though, it bars a record that only one platform holds.

**B3. The rule for a need that comes from an operating model outside the class (RF-28) is lost, so WooCommerce's self-hosting can enter the model as the class's needs.**
- The report, section 2.3: "A need of an operating model outside the class (RF-28), such as a self-hosted store's server, installation or updates (WooCommerce's, [`domain/references.tsv`](domain/references.tsv)), is restated for the need behind it under a platform-operated service. Where none remains, it is recorded as outside the class, neither a gap nor a misfit."
- Nothing in the change carries this. L22 then defines the misfit: "where another platform meets what Shopify meets in part or not at all (in the model, never a product gap)". A self-hosted store's need for updates is met by WooCommerce and not by Shopify, so under L22 it enters the model.
- Row 59 brought the axes in "so that WooCommerce's vote would not flatten what Sharrwah is", and gives "WooCommerce's self-hosted operating model" as its example. The founder (section 7): "i was trying to pull away from how woocommerce is voted flattening what sharrwah actually is."
- The change carries the axes' ruling in its letter (L23). It loses the rule that actually handles the WooCommerce case. No later part in [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/97f29429ccd97d55cb4cdd913caa144d6f8fec17/STATE.md?plain=1#L12-L15) L12 to L15 names it.

**B4. How a verdict of a misfit or a partial fit is reached (RF-26) is lost. That procedure is the control for the failure the founder described.**
- The report, section 2.3: "A misfit or a partial fit is a verdict on Shopify, reached as step 6 reached its verdicts (RF-26): the repository's guides, then the help center's tree under the topic, then the lookup in Shopify's words as well as the need's, in three phrasings or more. A second reader checks a seeded 10 of each part's misfits and partial fits; where it finds Shopify meeting 2 or more of them in full, every one of the part's is read again".
- L22 gives the product gap a second reader's search. It gives the misfit verdict no procedure at all. Parts 3 and 5 ([`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d65657e01f9280523bd667c30e988ca85411169d/STATE.md?plain=1#L13) L13, L15) don't name it either.
- The failure being fixed: "of 811 needs another platform holds and Shopify was marked as not holding, Shopify meets 585 (72%) once asked how" (the report, section 1). The founder (section 1): "the moment they are asked, does shopify can meet that need ... it turns out to be yes".
- Without RF-26, a misfit at Shopify can be declared after a casual look, and the same failure returns as a misfit.

**B5. The cause step still classifies by agreement, and section 1 now lets that cause decide whether a difference is a variant.**
- L364 to L366 (step 3): "Cause, found by comparing the references (Mill's methods of agreement and difference): ... market, pattern: Salla and Zid agree with each other and differ from Shopify and BigCommerce."
- L23 (new): "A difference among the platforms is a variant only with a market cause; otherwise it is a design alternative for architecture."
- The report, section 2.4, defines the cause: "only with a market cause, a named rule or a market's practice". Section 4 of the report lists for this change "section 6's steps 2, 3 and 6, the narrowing test and the cause step, restated without agreement".
- Only step 6 was restated. Two platforms agreeing still produces a "market" cause. L384 labels it "a variation point bound per market", so it becomes a variant: a classification by count, which L23 forbids.
- Step 2 ("Absence counts only from a complete list", L363) and the narrowing test ("Narrowing what the class establishes", L393) were not restated either (minor on their own).

**B6. The line removed from the queue was not a duplicate.**
- The commit says "[STATE.md](../../STATE.md)'s duplicate plan bullet is removed". The bullet carried: "the 15 documents that direct work rewritten and the 20 others checked under the new frame ([`reports/agent-path-inventory.tsv`](../../reports/agent-path-inventory.tsv))".
- None of parts 2 to 5 ([`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/97f29429ccd97d55cb4cdd913caa144d6f8fec17/STATE.md?plain=1#L12-L15) L12 to L15) names that inventory. Neither does any other line of [`STATE.md`](../../STATE.md) or [`PLAN.md`](../../PLAN.md).
- Nor does any part name the report's section 4 items [`domain/references.tsv`](domain/references.tsv) (where the axes are recorded), [`domain/roles.tsv`](domain/roles.tsv) and "[`DR-domain.md`](briefs/DR-domain.md)'s statuses".
- The brief and the template are covered by [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d65657e01f9280523bd667c30e988ca85411169d/PLAN.md?plain=1#L251) L251 ("The brief, the template and the checker change together").
- [`STATE.md`](../../STATE.md)'s queue is "the only list of open work" ([`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/97f29429ccd97d55cb4cdd913caa144d6f8fec17/CLAUDE.md?plain=1#L7) L7). Until each row of the inventory is shown to be done, gone from the tree or in a part, that work has no home.

## Minor

**MN1. Rule 6, that no measure of maturity is claimed, is not carried.**
- The report, section 2.6: "No measure of a platform's maturity is claimed ... The fit's layer and a count of how many needs one item meets are readings, whose reliability is measured by a second reader (Cohen's kappa against 0.61)".
- L21 keeps "A fit shows where a mature platform places a need" with nothing to qualify it. Part 5's kappa covers only "the needs restated with a second reader". No second reader checks the layer readings.
- The founder (section 3): "mechanism comparison without maturity measurement will even make it worse." The frame's honest answer to that is missing from the plan.

**MN2. Two of rule 4's guards are lost.**
- Lost: "Optional or alternative means the need varies, never that it is out; leaving a need out goes through the narrowing test". Without it, an agent can read "optional" as out of scope.
- "A market cause, a named rule or a market's practice" became "a market cause", which feeds B5.

**MN3. A reading is stated as fact, and the new sources are not listed.**
- The report: "***A reading:*** this work's shape is that one". L19: "This is fit-gap analysis against a benchmark package (Rolland & Prakash 2000; Soh, Kien & Tay-Yap 2000)".
- RF-20's limit on Soh et al. ("cited for the types of misfit and their causes, not for other systems exposing them") is dropped.
- Rolland & Prakash, Soh et al., van Lamsweerde 2001 and Kang et al. 1998 are not in section 10, although L5 says "section 10 lists the sources".
- The term "boundary resources" lost its source, Ghazawneh & Henfridsson 2013.

**MN4. The coordinator's own stopping rule reads as if it came from the cited source.**
- The report: "***This work's own rule*** (RF-21): stop at the first statement that names no platform's mechanism".
- L20 puts that rule in the same sentence as "(goal refinement, van Lamsweerde 2001)". L5 says "A rule without a source is the coordinator's own", but nothing in L20 marks this one as the coordinator's.

**MN5. [`CLAUDE.md`](../../CLAUDE.md)'s line is weaker than the plan's, and the part-1 cold read depends on it.**
- L45: "A need is stated free of any one platform's mechanism". [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d65657e01f9280523bd667c30e988ca85411169d/PLAN.md?plain=1#L20) L20 says "free of any platform's mechanism", and stops at a statement that "names no platform's mechanism".
- "Any one" lets a need stop at a mechanism that two platforms share.
- L45 also leaves out the misfit outcome, and the counterweight that section 11 names as the risk's control: "never Sharrwah's design", "never copied unexamined".
- Part 1's own test is a cold read "from [`CLAUDE.md`](../../CLAUDE.md) and "Resume here" alone" ([`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d65657e01f9280523bd667c30e988ca85411169d/STATE.md?plain=1#L11) L11). That reader would never meet either control.

**MN6. The three outcomes are blurred.**
- L22 never defines "fitted". The report: "fitted: Shopify meets it, fully or in part."
- "\"Buildable\" is a layer, not a list" is dropped.
- A partial fit whose unmet part no platform meets has no stated outcome.

**MN7. Section 11's dated line names the wrong scope and the wrong risk.**
- L871: "replaced, with sections 4A, 6 and 9 where they named it". The change also edits section 1's safe shore, Stage 4 (L206) and risk 10 (L464).
- L872 gives the removed part's risk as "one platform's shape becoming Sharrwah's default". The record of 12 December (L776) says what witnessing by role controlled: "a platform of another operating model as much as one of Sharrwah's". That risk's new home, RF-28, is not named (B3).
- L872 assigns the layer condition to that risk. The report's section 5 assigns it to "A fit claimed for any need through configuration or apps".

**MN8. The axes' wording drifts from row 59.**
- Row 59: "never weigh a platform or give the model a shape of its own apart from the reference".
- [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/97f29429ccd97d55cb4cdd913caa144d6f8fec17/STATE.md?plain=1#L10) L10: "never a weight or a shape of their own". This says the axes have no shape, which isn't the point.
- [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d65657e01f9280523bd667c30e988ca85411169d/PLAN.md?plain=1#L23) L23: "never a shape of the model's own". This drops "apart from the reference".

**MN9. [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d65657e01f9280523bd667c30e988ca85411169d/CLAUDE.md?plain=1#L37) L37 no longer says where a concern goes.**
- The old line ended "and route the rest". The new line never says what happens to a concern the work has not addressed.
- The founder (section 2): "you difenitly gonna forget about it".
- "Failure N" was not checked (outside this reading).

**MN10. The plan still calls the product map a tool for scoping.**
- L264: "a product map, for scoping (Schmid 2002)". Section 10 describes Schmid as "Scoping by what will be built".
- The report: "scoping techniques are used for that ordering only (Schmid 2002)".

**MN11. Two of the founder's questions have no home in "Resume here".**
- The founder (section 3): "check my last draft, and what you said about it". The founder (section 7): "what's the status of the rest of the domain foundation, the established standards of documenting the architecture in my draft".
- "Resume here" cites only point 3 of the draft of 12 December. These are questions, so they may well be answered in a reply. If so, nothing in the files records the answer.

## 1. Faithful? Section 2's rules, one by one

| Report, section 2 | Where the change carries it | Lost or distorted |
| --- | --- | --- |
| Preamble: fit-gap analysis, a reading | L19 | The reading's mark; Soh et al.'s limit; section 10 (MN3) |
| 1. A need is a goal; the stopping rule; the mechanisms linked beneath | L20; [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d65657e01f9280523bd667c30e988ca85411169d/CLAUDE.md?plain=1#L45) L45 | RF-21 shown as sourced (MN4); "any one" (MN5). The needs' own ids (RF-13) are rightly left to part 3 |
| 2. Shopify read first, by layer and degree; the layer condition | L21 | Its examples and Ghazawneh & Henfridsson (part 3 can hold the examples); "otherwise the need is buildable, or none" is implied |
| 3. Three outcomes | L22 | "Fitted" undefined, "Buildable is a layer" (MN6); **RF-26 lost (B4); RF-28 lost (B3)** |
| 4. Scope is the whole class; variability classified, never counted | L23 | "Optional never means out", and the market cause's definition (MN2); the cause step not restated (B5). Binding and realization are carried elsewhere (section 6, steps 4 and 5; L249) |
| 5. An absence is a mechanism's | L23 | "The need behind it is read for its fit" is implied; step 2 not restated (B5) |
| 6. No measure of maturity claimed | Nowhere | MN1 |
| 7. Shopify's placement never copied unexamined | L24 | "Read and recorded" became "recorded"; acceptable |
| Section 3: rows 35, 41 and 49 | L23, L25 to L27, L51, L872; [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d65657e01f9280523bd667c30e988ca85411169d/STATE.md?plain=1#L10) L10 | None |
| Row 59 on the axes | L23; [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/97f29429ccd97d55cb4cdd913caa144d6f8fec17/STATE.md?plain=1#L10) L10 | The wording (MN8); its working consequence lost (B3) |

Added beyond the report: [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d65657e01f9280523bd667c30e988ca85411169d/CLAUDE.md?plain=1#L37) L37's rule that only a reader who wrote none of the text confirms that a concern is already addressed. It comes from the method, not the frame, and is sound.

## 2. Does it serve what the founder's messages are about?

- **Section 1, "does shopify can meet that need ... through one of its surfaces or capabilities".** Met by asking Shopify first, by layer, including what is buildable on its boundary resources (L21). Undercut by B4: the misfit side has no guard.
- **Section 2, "what's there kept what's there like the remark never been said".** Not yet met. The plan still states the old frame (B1, B2, B5, and the list in section 3 below), which is the very failure named.
- **Section 3, "the valid frame ... the proper established way, not my words taken unchecked".** Met in substance: the frame is sourced, and the founder's wording ("lighter than a lens") is not adopted. Weakened by MN3 and MN4. "Maturity measurement" has no visible answer (MN1).
- **Section 7, the architecture plan "around ... country and money", and the axes.** The first is answered by part 2 ([`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/97f29429ccd97d55cb4cdd913caa144d6f8fec17/STATE.md?plain=1#L12) L12, with its measured counts). The axes' ruling is carried in its letter, but the WooCommerce case it was for is lost (B3). The go is recorded (row 59; [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/97f29429ccd97d55cb4cdd913caa144d6f8fec17/STATE.md?plain=1#L10) L10).

## 3. Old frame left behind

All in [`PLAN.md`](../../PLAN.md). [`CLAUDE.md`](../../CLAUDE.md) has none. [`STATE.md`](../../STATE.md) from "Resume here" to "Where the work is:" has none in force: its mentions are facts or history, but see B2 on L19.

| Line | Text | |
| --- | --- | --- |
| L389 | "a need no reference supports ... a possible product gap" | B1 |
| L270 | "established by the references that hold it, inferred, disputed between references" | B2 |
| L271 | "Two platforms at least ... two or more platforms" | B2 |
| L364, L366 | "Mill's methods of agreement ..."; "market, pattern: Salla and Zid agree with each other" | B5 |
| L464 | Risk 10: "(section 1, "The class first"; the founder, 14 December)" | minor; the same row's trigger was changed |
| L145 | Stage 1: "(section 1, "The class first")" | minor; cites a heading that is gone |
| L43 | "since then each decision is read against the class instead (section 6, step 6)" | minor |
| L333 | The decision item: "the decision read against the class, Shopify first" | minor; the gates are part of the frame (section 9) |
| L30 | Safe shore 0: "how many establish it as their own" | minor; a count in the frame's own safe shore |
| L243 | "decides nothing", then "It is `class` where that count is at least one" | minor; a count decides the kind |
| L217 | "runs a light check where the references agree" | minor; agreement sets the depth, as in the failure step 6 measured |
| L279 | "which platforms establish each and where" | minor; the vocabulary of the agreement rule |
| L393 | "Narrowing what the class establishes" | minor; the report asked for it restated (also L12, the intent's own words) |

Looked at and excluded: L45 and L248 ("a join by role" is matching concepts, not platforms witnessing); section 11's history.

## 4. What would mislead an agent

- Step 6 sends the agent to step 5's old test (B1).
- Stage 4A's status by agreement sits against section 1's ban, and [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d65657e01f9280523bd667c30e988ca85411169d/STATE.md?plain=1#L19) L19 says a marker exists that doesn't (B2).
- A self-hosted platform's operational needs enter the model as misfits (B3).
- A misfit can be declared with no search procedure (B4).
- Two platforms agreeing yields a "market" cause, and so a variant (B5).
- L243 says the count decides nothing, then lets it set the kind.
- A cold reader of [`CLAUDE.md`](../../CLAUDE.md) and "Resume here" sees Shopify as "the benchmark" with neither control against copying it (MN5).
