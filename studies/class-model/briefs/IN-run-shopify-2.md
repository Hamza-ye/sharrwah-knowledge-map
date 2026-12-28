# Brief: the inspection of the run sheet for parts 2 to 9 (Stage 4A; [`STATE.md`](../../../STATE.md)'s queue, item 1, step 6)

**What this is.** A brief for one inspector, who made none of the sheet. Read only this brief and the files it names. The sheet for parts 2 to 9 is the first part's inspected sheet, changed where that part's measure showed a cheaper route. You check only the changes, before agents read with it ([`PLAN.md`](../../../PLAN.md#3-who-does-what), section 3).

## 1. What you read

- The change: `diff studies/class-model/briefs/DR-run-shopify-not-held.md studies/class-model/briefs/DR-run-shopify-not-held-2.md`, from `/home/user/capability-map`.
- The measure behind it: [`studies/class-model/domain/review/shopify-not-held-run1.tsv`](../domain/review/shopify-not-held-run1.tsv) (its `tree`, `schema` and `lookup` columns).
- The check of the run logs: `check_run_log` in [`method/check_domain.py`](../../../method/check_domain.py), and the parts' row files [`studies/class-model/domain/review/shopify-not-held-part2.tsv`](../domain/review/shopify-not-held-part2.tsv) to `part9.tsv`.

## 2. What you check

1. Does the change presuppose an answer, or leave an agent unsure what to write?
2. Does the run log, as the changed sheet fills it (`schema` always `not read`, a step after the find `not read`), pass `check_run_log` for each outcome? Does the measure in the first part's log support dropping the schema as a search step?
3. Do the parts' row files hold every remaining row once, with no part file split between two of them?

## 3. Rules

Run Python with `python3 -I`, from `/home/user/capability-map`. The evidence repositories are read-only. Change no file but your report, and don't commit.

## 4. What you report

Write [`studies/class-model/inspection-RS2.md`](../inspection-RS2.md): each check, what held, and the findings with ids (RS2-1 and so on), each blocking or minor, with its evidence and its fix.

## 5. Cost

At most 6 tool calls, about 1.5 million tokens.
