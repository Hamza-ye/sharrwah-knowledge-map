# The findings register: counts, and what is still open

**What this is.** A summary of [`studies/class-model/findings.tsv`](findings.tsv), the one register of the findings in the review files still in the working tree. Each disposition was checked against the files at commit [`c10a2dec`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/c10a2dec2870c43581456a610a4f59951827880a) (HEAD when this was written, 28 December 2026), by a reader who wrote none of the files reviewed. Where a file claimed a finding was taken, the claim was checked against the line it points to, and the register quotes that line. No finding was left as "unverified": each one could be settled from the files.

**Sources:**
- [`review-method.md`](review-method.md): RM-1 to RM-20, and its re-check, RC-1 to RC-9;
- [`validation-method.md`](validation-method.md): VM-1 to VM-11, and its re-check of the fourth version, VM-12 to VM-19. Three of VM-12's dropped or misread points have rows of their own (VM-12.D1, VM-12.D3, VM-12.R1), because they are design work;
- [`review-frame.md`](review-frame.md): RF-1 to RF-30;
- [`review-frame-part1.md`](review-frame-part1.md): B1 to B6, MN1 to MN11;
- [`coldread-frame-part1.md`](coldread-frame-part1.md) scored against [`coldread-frame-part1-expected.md`](coldread-frame-part1-expected.md): CR-A2 for answer 2, which was met only in part, and CR-U1 to CR-U9 for the points where the reader was unsure;
- the taken files: RS1-7, the one disposition marked "partly". It also holds the four dispositions that failure A says hardened the vote (DR2-4, DR3-3, DR3-6, RS1-2), so that they are examined again (VM-3), and the country inspection's findings that were changed in part, deferred or queued (IC-1 to IC-24, 12 of them);
- one finding seen while verifying, in no review: V-1.

## How the dispositions were decided

- **taken:** the fix is in the files at HEAD.
  - A finding on a proposal's design counts as taken when the proposal's text states the fix.
  - Where the fix is a control (a check, a hook, a register, a column), it counts as taken only once the control exists. Until then it is "in part", with what is left to build.
  - RC-4, RC-5, RC-6, RC-7 and RC-9 are taken in the text. Each points to the row that tracks the build: RM-5, RM-6, RM-8, RM-11 and VM-4.
- **A frame rule built into the design, the code and the rows** is the work of the frame change's parts 3 to 5 ([`STATE.md`](../../STATE.md), item 0). That work is not a remainder, unless the finding names a file those parts don't cover. B5 does: [`method/analysis_edit.py`](../../method/analysis_edit.py) and [`method/check_subject.py`](../../method/check_subject.py).
- **Severity** is the source's own rating. For the country inspection it is the inspection's class, (a) to (d), which is not a severity. The cold read's unsure points and V-1 have no rating in their source, so they are entered as minor.
- **The register has no column for the frame a disposition was made under** (VM-3). The dispositions taken under the old frame are listed at the end.

## Counts

| Severity | taken | in part | open | superseded | total |
| --- | --- | --- | --- | --- | --- |
| blocking | 33 | 24 | 7 | 3 | 67 |
| minor | 27 | 10 | 8 | 2 | 47 |
| the country inspection's classes, (a) to (d) | 6 | 2 | 0 | 4 | 12 |
| **all** | **66** | **36** | **15** | **9** | **126** |

By source:
- [`review-method.md`](review-method.md): 12 taken, 16 in part, 1 open.
- [`validation-method.md`](validation-method.md): 3 taken, 10 in part, 9 open.
- [`review-frame.md`](review-frame.md): 29 taken, 1 in part.
- [`review-frame-part1.md`](review-frame-part1.md): 13 taken, 4 in part.
- The cold read: 3 taken, 2 in part, 4 open, 1 superseded.
- The taken files: 6 taken, 3 in part, 8 superseded.
- This verification: 1 open.

**On the baseline gate's criterion 2** ("no open or unverified blocking finding"):
- 7 blocking findings are open, so the criterion fails today.
- 24 more blocking findings are only in part, and the criterion, as worded, lets them through. That is the same gap RM-12 names: a status word that stands without a passed check.
- *A suggestion:* count "in part" blocking findings too. Exempt one only where its remainder is accepted with its risk, which is the method's own rule ("A finding taken in part names its queue item or an accepted risk", [`reports/method-assessment.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b48988ec92dbbad3fe999953ba11167d1d10b41/reports/method-assessment.md?plain=1#L88) L88).
- VM-1 and RM-14 are blocking, but what remains of each is minor. They are the obvious candidates for that acceptance.

## Open and in-part findings, by the kind of work they need

### The frame's text (11)

These are lines on the agents' path that still carry the old frame, or that state it unclearly.
- **RF-1** (blocking, in part): [`STATE.md`](../../STATE.md) item 0, part 3 still says "common, optional or variant". FODA's third term is "alternative".
- **RM-13** (blocking, in part):
  - [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b48988ec92dbbad3fe999953ba11167d1d10b41/PLAN.md?plain=1#L252-L259) L252 to L259 still state R-16's retracted replacement in other words, unmarked: "The comparison moves to the feature".
  - [`retractions.tsv`](../../retractions.tsv) has no "superseded by" column, and [`check_retractions.py`](../../method/check_retractions.py) matches the exact string only.
- **MN6** (minor, in part): an insertion broke [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b48988ec92dbbad3fe999953ba11167d1d10b41/PLAN.md?plain=1#L21) L21: "'Buildable' is a layer, not a list. and its degree".
- **MN8** (minor, in part): [`STATE.md`](../../STATE.md) says the axes are "never a weight or a shape of their own". The point of row 59 is that the model takes no shape of its own from them.
- **VM-18** (minor, open): [`reports/frame-reference-model.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b48988ec92dbbad3fe999953ba11167d1d10b41/reports/frame-reference-model.md?plain=1#L45) L45 still says the GM materials are "marked for item 1b". They have left the tree.
- **CR-U1** (minor, open): the five platforms are never named where every agent reads. "Salla" does not appear in [`CLAUDE.md`](../../CLAUDE.md).
- **CR-U3** (minor, open): "Resume here" doesn't say what row 35's Shopify-and-Salla clause does.
- **CR-U4** (minor, open): "Resume here" mentions the four axes but never names them.
- **CR-U7** (minor, in part): [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b48988ec92dbbad3fe999953ba11167d1d10b41/CLAUDE.md?plain=1#L19) L19 keeps a closed "under change" mark beside the sentence that says the plan has left.
- **CR-U9** (minor, open): "Resume here" uses R-13, GM and "the rules table" without defining them.
- **V-1** (minor, open): [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b48988ec92dbbad3fe999953ba11167d1d10b41/STATE.md?plain=1#L275-L282) L275 to L282 name [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), [`reports/GM-veto-list.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/GM-veto-list.md) and [`reports/GM.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/GM.md) as current, and say "the class first". The gate's criterion 1 would fail on L276.

### The method's mechanisms (22)

These are designed in [`reports/method-assessment.md`](../../reports/method-assessment.md), and are to be built or redesigned.
- **RM-4** (blocking, in part): the founder's points are registered by hand. The 28 December messages are split into points nowhere and cited by no working file.
- **RC-3** (blocking, open): nothing but the coordinator's own act registers what the founder says. The saving hook was dropped on the founder's instruction, so the fix needs another trigger, or a check that fails an unregistered turn.
- **RM-5** (blocking, in part): not built:
  - the rules table, due in part 4;
  - a check that recomputes the numbers the reports quote.
- **RM-6** (blocking, in part): no script computes a change's impact from its terms and citations. The inventory, made by hand, misses [`analysis_edit.py`](../../method/analysis_edit.py) and [`check_subject.py`](../../method/check_subject.py).
- **RM-7** (blocking, in part): no check derives a mark from an open change, or fails a mark whose change is closed. [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b48988ec92dbbad3fe999953ba11167d1d10b41/CLAUDE.md?plain=1#L19) L19 has such a mark.
- **RM-8** (blocking, in part): neither the queue nor the gate's path (a) to (f) states an exposure, and there is no check of the order.
- **RM-9** (blocking, in part): nothing on record shows that another agent inspected the scope of the part-1 review.
- **RM-11** (blocking, in part): "not held" carries no recall, and there is no absence check.
- **RM-12** (blocking, in part): no check ties a status to a passed check. RS1-7's remainder is in no queue item.
- **RM-14** (blocking, minor remainder, in part): the retirements table maps only what it retires. Five of section 9's rules are mapped nowhere.
- **RM-19** (minor, in part): no check names the rule behind each refusal it makes.
- **RM-20** (minor, in part):
  - this register's relation to [`discovery.tsv`](discovery.tsv) is not stated;
  - the removal rule reads refusals only;
  - the bound on "Resume here" is met, but nothing enforces it;
  - the cold read cites no source.
- **VM-1** (blocking, minor remainder, in part): a "conflicts with" disposition is not tested.
- **VM-2** (blocking, in part): no check fails a closed mark ([`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b48988ec92dbbad3fe999953ba11167d1d10b41/CLAUDE.md?plain=1#L19) L19; the frame report's L45).
- **VM-3** (blocking, in part):
  - no exposure is stated as a number;
  - "Step 1 removes the widest stale reach" is still claimed;
  - the dispositions migrated here carry no record of the frame they were made under.
- **VM-4** (blocking, in part): not built:
  - no commitments are registered;
  - "Resume here" is written by hand, not generated;
  - there is no threshold for a step that can outrun one context.
- **VM-6** (blocking, in part): no retirement has been made. What is read first is 27,245 words against a bound of 4,000, and there are 5 taken files against a target of 1.
- **VM-7** (blocking, in part): no independent reader has listed the rows that rest on the founder's words. The measure gives 16 rows where the texts say 15.
- **VM-13** (blocking, open): a point the founder repeats is not matched against earlier findings.
- **VM-15** (blocking, in part): mechanism 8's retirement landed with it at [`c10a2dec`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/c10a2dec2870c43581456a610a4f59951827880a). But the assessment's text still defers the retirements to step 4, and the retirements for mechanism 9 and this register are not made.
- **VM-16** (minor, open): a rule whose source is a founder message passes with no examination named.
- **VM-19** (minor, open): a control that refuses nothing has no way out, and no control reports its cost.

### The domain's design (4)

- **VM-12.D1** (blocking, open): it is not stated how a need is fitted when Shopify meets it in some markets only.
- **VM-12.D3** (blocking, open): nothing claims or tests that the model is easy to analyse and to grow.
- **VM-12.R1** (blocking, open): it is not stated how architecture weighs the other platforms' placements with no measure of maturity.
- **RS1-7** (minor, in part): the evidence form for an absent outcome.
  - The schema check accepts a phrase that is no type or member name.
  - The readers don't read the evidence entries.
  - It bears on part 5's re-read of the 71 absences.

### Documents (8)

This is the text of the method assessment, and what the founder was answered.
- **VM-12** (blocking, open): the 16-point split of the messages of 27 December is uncorrected:
  - D1 to D5 are missing;
  - MQ1 to MQ6 are still misstated;
  - R1 and R2 still read "Taken".
- **VM-5** (blocking, in part): the same, seen from the mechanism's side. The split failed its second reading and was not redone.
- **VM-14** (blocking, open): of the rows in section 0's "What catches it now", only the commit gate holds today.
- **VM-8** (blocking, in part): section 0 states controls that are not built as if they were in place (VM-14).
- **VM-9** (minor, in part): numbers with no script behind them. `old_frame_hits_*` reads the counts the inventory stored, not the files: [`CLAUDE.md`](../../CLAUDE.md) measures 2, and holds 0.
- **RM-17** (minor, in part): G's figures come from no script.
- **RM-18** (minor, in part): failures D and F cite nothing.
- **MN11** (minor, in part): of the 12 December brief's points, 1, 2 and 9 have no recorded status, and 5, 6, 7 and 10 have one only in the founder's quote of a reply.

### Checks and tests (5)

- **RM-10** (blocking, in part): the commit gate exists ([`c10a2dec`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/c10a2dec2870c43581456a610a4f59951827880a)). What remains:
  - the hooks path is set by each session's own act;
  - continuous integration doesn't block;
  - no session runs the checks at HEAD before it starts;
  - the checks were never run in report mode first;
  - briefs don't record the runs of their tools.
- **RC-8** (blocking, in part): nothing fails when a session doesn't set the hooks path. No session-start hook or setup script sets it.
- **B5** (blocking, in part):
  - [`method/analysis_edit.py`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b48988ec92dbbad3fe999953ba11167d1d10b41/method/analysis_edit.py#L194-L195) L194 to L195 still computes "market, pattern" from Salla and Zid agreeing.
  - [`check_subject.py`](../../method/check_subject.py) keeps that label, while [`PLAN.md`](../../PLAN.md) says "market, practice".
  - Neither file is in part 3, and the minor half, step 2's absence rule ([`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b48988ec92dbbad3fe999953ba11167d1d10b41/PLAN.md?plain=1#L370) L370), is not restated.
- **IC-10** ((c), in part): the same cause labels. Their queue line ([`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b48988ec92dbbad3fe999953ba11167d1d10b41/STATE.md?plain=1#L276) L276) names the replaced frame.
- **IC-13** ((b), in part): [`check_scenario_walk.py`](../../method/check_scenario_walk.py) and its brief still require the old three scenarios.

### Other (1)

- **CR-A2** (blocking, in part): the text is fixed, but the cold read has not been run again against fixed answers. The part-1 review's re-check, which [`STATE.md`](../../STATE.md) names as next, is not on record.

## Superseded, and still in the code

DR2-4, DR3-3, DR3-6 and RS1-2 were taken under the role rule that row 59 replaced. What they put in place still enforces it, and part 3 has to undo it:
- [`method/domain_merge.py`](../../method/domain_merge.py): `NOT_COUNTED_REALIZED` at L110, and `counted_holders` at L318;
- [`studies/class-model/domain/parts/_template/EXAMPLE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b48988ec92dbbad3fe999953ba11167d1d10b41/studies/class-model/domain/parts/_template/EXAMPLE.md?plain=1#L7) L7;
- [`method/check_domain.py`](../../method/check_domain.py): L860, and L951 to L954.

## What this register does not cover

- **The other "taken" rows of the five taken files.** Several rest on `established`: DR2-1, DR2-7, DR3-4, DR3-10, DR3-11 and RS1-6, among others. They were made under the old frame and are not examined again here. VM-3 asks that they be.
- **The country inspection's findings "not changed" by a ruling.** IC-16, IC-17, IC-18, IC-22 and IC-23 were judged not stale, not deferred.
- **The cold read's answers 1, 3 and 4.** They were met, so they are not findings.
- **The part-1 review's table of old frame left behind.** It is covered by B1 to B6, except [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b48988ec92dbbad3fe999953ba11167d1d10b41/PLAN.md?plain=1#L12) L12, which is recorded under B5.
- **[`studies/class-model/standards-catalog.md`](standards-catalog.md).** It is untracked in the working tree, another session's, and was not read.
