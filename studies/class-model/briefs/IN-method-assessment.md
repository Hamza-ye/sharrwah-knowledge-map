# Brief: the independent review of the method's assessment ([`STATE.md`](../../../STATE.md), "Resume here", item 0)

**What this is.** A brief for one reviewer, who made none of it. Read only this brief and the files it names. The coordinator proposes eight mechanisms by which the work guards itself, so the founder decides and does not guard ([`reports/method-assessment.md`](../../../reports/method-assessment.md)). The founder decides it, after your review.

## 1. What you read

From `/home/user/capability-map`: the assessment, [`reports/method-assessment.md`](../../../reports/method-assessment.md); the method it would replace, [`PLAN.md`](../../../PLAN.md#9-keeping-it-coherent-across-sessions) section 9; the evidence its section 1 cites ([`decisions-in-force.tsv`](../../../decisions-in-force.tsv) rows 35 and 41, [`reports/lifecycle-framing.md`](../../../reports/lifecycle-framing.md) rows 20 and 34, [`retractions.tsv`](../../../retractions.tsv), [`reports/agent-path-inventory.tsv`](../../../reports/agent-path-inventory.tsv)); and [`STATE.md`](../../../STATE.md)'s "Resume here" and its risk register ("What could make the whole work fail").

## 2. What you check

1. **The failures.** Does each row of section 1 rest on the evidence it cites? Is a failure the record shows missing from it? Look in [`retractions.tsv`](../../../retractions.tsv), the risk register and the inspections' taken files (`studies/class-model/inspection-*-taken.tsv`).
2. **The mechanisms.** For each, is it what the cited practice holds, and would its test have caught the failures it claims to close, on this record? Name any failure none of them would catch.
3. **Invention.** Is any mechanism a format of this work's own making, where an established practice would do? Is any of them more machinery than its failure warrants?
4. **The order.** Is section 3's order the risk order the first mechanism asks for?

## 3. Rules

Run Python with `python3 -I`, from `/home/user/capability-map`. Every claim you make is a fact traced to its source, a reading marked as one, or an assumption marked as one. Change no file but your report, and don't commit. Be adversarial: find what is wrong, not what is right.

## 4. What you report

Write [`studies/class-model/review-method.md`](../review-method.md): each check, what held, and the findings with ids (RM-1 and so on), each blocking or minor, with its evidence and its fix.

## 5. Cost

At most 20 tool calls, about 4 million tokens.
