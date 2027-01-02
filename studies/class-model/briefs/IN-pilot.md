# Brief: the inspection of the pilot's brief ([`STATE.md`](../../../STATE.md), "Resume here", step (d2))

**What this is.** A brief for one inspector, who made none of it. You read [`studies/class-model/briefs/PL-pilot.md`](PL-pilot.md) before anything in it runs, and try to break it. An inspection "also lists each thing the brief asks the step to produce, with the clause it applies and the check that shows it conforms; a product missing either, or a step whose design choices are not written down, stops the brief, and only the inspector's re-check clears the stop" ([`PLAN.md`](../../../PLAN.md#3-who-does-what), section 3, "Agents").

## 1. What you read

From [`/home/user/sharrwah-knowledge-map`](https://github.com/Hamza-ye/sharrwah-knowledge-map), by absolute path:
- the brief, whole, and [`method/pilot_select.py`](../../../method/pilot_select.py), which you run with each of its options;
- [`studies/class-model/briefs/PL-acceptance.md`](PL-acceptance.md), whole, and [`architecture/adr/0001-document-with-published-standards.md`](../../../architecture/adr/0001-document-with-published-standards.md);
- [`PLAN.md`](../../../PLAN.md#1-the-aim-and-the-safe-shore), sections 1, 3 and 8, and the parts of [`STATE.md`](../../../STATE.md) the brief links;
- [`studies/class-model/review-framework.md`](../review-framework.md), B1 to B9; [`studies/class-model/review-adr-0001.md`](../review-adr-0001.md), m4 to m8;
- [`studies/class-model/findings.tsv`](../findings.tsv): every open or part-open blocking row that bears on the pilot;
- [`studies/class-model/standards-catalog.md`](../standards-catalog.md), at the lines the brief links;
- [`method/domain_merge.py`](../../../method/domain_merge.py), [`method/check_domain.py`](../../../method/check_domain.py) and [`.githooks/pre-commit`](../../../.githooks/pre-commit), as far as section 4.7 of the brief needs;
- DR-INV-2's rows in `studies/class-model/domain/*.tsv`.

## 2. What you check

1. **Every product:** the list, with its clause and its check. Is either missing? Does the clause, at its line, say what the brief uses it for?
2. **The adopted checks, whole:** set each check of PL-acceptance section 1 beside the brief's. Which is changed, narrowed or dropped, whatever the brief says?
3. **Each rule against its source:** does each quoted or restated rule say what its source says? Is a rule added without being marked as a ruling?
4. **Does the design work on real rows?** Take at least six of DR-INV-2's rows through section 4 by hand, among them DRS-INV-6, DRE-INV-9, DRF-INV-17, DRF-INV-19, DRR-INV-4 and DRE-INV-8: restate, join, fit, compute the status, link. Say where two careful agents would write different things, or none could write anything.
5. **Can each check fail,** and is each passed only by what it claims? Look for one that passes with nothing in it, or that no result could pass.
6. **Does anything presuppose the answer,** in the brief's own words: a need, a layer, a decision, a context, an expected count?
7. **The choice of the record:** rerun it. Do the conditions follow from the adopted checks? Was one chosen to reach the result?
8. **The findings:** which of B1 to B9, m4 to m8 and the open findings does the brief claim to answer and not answer?
9. **The cost:** do the units say what the brief takes from them, and is the arithmetic right?
10. **Is it heavier than it needs to be?** Name what could go with no loss to what the pilot decides.

## 3. The cold reader's six questions

Write [`studies/class-model/pilot-cold-read.md`](../pilot-cold-read.md): six questions a senior engineer who had read only the pilot's generated documents should be able to answer, and, for each, how its answer will be judged against the domain's tables. No agent of the pilot but the cold reader and the coordinator reads that file.

## 4. Rules

Run Python with `python3 -I`, from the repository's root. Every claim is a fact traced to its source, a reading marked as one, or an assumption marked as one. Change no file but your two outputs, and don't commit. Keep working files in the scratch folder the message that starts you names. Look for what is wrong, not for what is right.

## 5. What you report

[`studies/class-model/inspection-PL.md`](../inspection-PL.md): the table of check 1; then findings PL-1 and on, each **blocking** (it stops the brief) or minor, with its evidence and its fix; then what held, in a few lines; then the verdict: stopped or not.

## 6. Cost

At most 25 tool calls, about 4 million tokens: the design's two earlier inspections took 3.2 and 3.4 million.

## 7. The re-check (28 December)

The inspection stopped the brief ([`inspection-PL.md`](../inspection-PL.md)). Its findings were taken as [`inspection-PL-taken.tsv`](../inspection-PL-taken.tsv) says, one of them in part. The brief is now three files: the design ([`DR-needs-design.md`](DR-needs-design.md)), the pilot ([`PL-pilot.md`](PL-pilot.md)) and the task sheets ([`PL-pilot-tasks.md`](PL-pilot-tasks.md)); the record changed to DR-INV-1; and four adopted checks are amended ([`PL-acceptance.md`](PL-acceptance.md), ADR-0001).

You re-check, as the inspector:
1. **Each of PL-1 to PL-26:** closed, or open with what remains. A disposition that says "taken" is checked against the text, not believed.
2. **The new text, as section 2 above asks,** the design most of all. Take six of DR-INV-1's rows through it by hand, among them DRF-INV-6, DRF-INV-9, DRS-INV-3, DRE-INV-3, DRT-INV-3 and DRR-INV-3. New findings run on from PL-27.
3. **The four amendments:** does each keep what the adopted check was for?
4. **The six questions,** written again in [`pilot-cold-read.md`](../pilot-cold-read.md) for DR-INV-1.

Add the result to [`inspection-PL.md`](../inspection-PL.md) as its section 7, with a verdict: stopped, or cleared. At most 20 tool calls, about 3 million tokens.

## 8. The second re-check (28 December)

The first re-check stopped the brief on PL-27 to PL-32 ([`inspection-PL.md`](../inspection-PL.md), section 7). All fifteen new findings were taken, as [`inspection-PL-taken.tsv`](../inspection-PL-taken.tsv) says.

You re-check only the lines that answer PL-27 to PL-41, in the design, the pilot, the task sheets, [`PL-acceptance.md`](PL-acceptance.md) and ADR-0001: is each closed, and does the new line break another? Two go beyond the fix you asked for, so read them hardest: the rule for an event that says something *becomes* a state (PL-32), and what a platform that meets only some of the unmet part does (PL-28). Change [`pilot-cold-read.md`](../pilot-cold-read.md) only if a line there no longer fits. Add the result to [`inspection-PL.md`](../inspection-PL.md) as its section 8, with a verdict: stopped, or cleared. At most 8 tool calls, about 1.5 million tokens.
