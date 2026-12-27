# The method, assessed: how the work guards itself, so the founder decides and does not guard

**For the founder's go**, after an independent review (`STATE.md`, "Resume here", item 0). It would replace `PLAN.md` section 9's scattered rules with one set of mechanisms, each from an established practice and each with its test. Written 27 December 2026.

## 1. What failed, as the record shows it

| # | Failure | Where it shows | What caught it |
| --- | --- | --- | --- |
| A | A founder's note was built in another frame, and marked done | The brief of 12 December asked for no "equal voting"; it was built as a vote by role (rows 35 and 41 of `decisions-in-force.tsv`). The framing of 26 December marked "the evidence is the reference" "in place" (`reports/lifecycle-framing.md`, rows 20 and 34) | The founder, 15 days later |
| B | Rules with no measure became method | F2 of 31 October became three rules (R-4, R-8); "one item, one part" and "that an app could do it is not enough" were applied by step 6's agents as written | Step 6's measure: 81% of Shopify's "not held" cells wrong |
| C | Stale documents steered agents | 76 documents, about 296,000 words, on the agents' path; the old frame in all 3 governing files and 7 briefs (`reports/agent-path-inventory.tsv`) | The founder |
| D | Work ran in the plan's order, not the risk's | The agents' path clean-up sat in item 1e, after the measured risk was known | The founder |
| E | Numbers in governing files were asserted, not reproduced | "In every counterpart found", "all 27", "all 39" (R-13 to R-15) | An independent review |
| F | Briefs named wrong paths and tools | Step 7's sheet: two wrong paths; readers' notes on tools | The coordinator's run of each, before dispatch |
| G | Steps passed their estimates | Part 1 (10.0 against 8), part 2 (11.8 against 10.5), the access inspection (31.3 against 8 to 15) | The stop rule, each time |
| H | Findings lived in conversation | The founder's fear, and the measure: `STATE.md` 12,294 words, `PLAN.md` 22,571; findings spread across reports | Nothing mechanical |

G worked. F worked because the coordinator ran the check by hand. A, C, D and H needed the founder. That is the gap.

## 2. The mechanisms

Each closes one or more failures, and each has a test that runs without the founder.

1. **Risk-driven order** (Boehm 1988; Fairbanks 2010; ISO 31000). The queue is ordered by measured risk to the outcome: work that removes a risk to the frame, or to what agents read, goes before work that builds on it. *Test:* each item in the queue names the risk it removes or rests on, and a check fails an item that builds on a document marked "under change". Closes D.
2. **Every note of the founder traced to its realization, and validated against the note** (ISO/IEC/IEEE 29148, stakeholder needs; ISO/IEC/IEEE 12207, validation). A note is broken into the needs it states, each with an id and the note's words, and traced to the change that realizes it. It is done only when a reader who made none of the change compares the change with the note itself, not with the change's own description. *Test:* a check fails a need with no realization or no validation. Closes A.
3. **A rule, and every number, rests on a measure a script reproduces** (`PLAN.md` section 9; ISO/IEC/IEEE 15939). Every number a governing file states names the script that produces it, and a check recomputes it. *Test:* the check fails a number that differs from its script's. Closes B and E.
4. **Configuration management of the agents' path** (IEEE 828; ISO 10007). The governing files and the briefs agents run from are a baseline. A change carries its impact list and updates every item on it together; what it supersedes is marked where it stands; a retired rule is entered in `retractions.tsv`, whose check fails its return. *Test:* the impact list's items all change in the change's commit, and the retraction check passes. Closes C.
5. **Independent verification and validation** (IEEE 1012). Every change to the frame, the method or a brief agents run from is reviewed adversarially before it lands (`PLAN.md`, section 3), and after it lands a cold reader, given only `CLAUDE.md` and "Resume here", says what it would do. *Test:* the change's commit names its review and the cold read. Closes A and C.
6. **The repository is the memory** (context engineering for agents: structured notes outside the context, a small entry point, retrieval when needed; Anthropic 2025). One entry point, "Resume here", kept short; a work register, each item with its id, source, acceptance criterion, risk, status and evidence; a findings register, each finding of any review or reader with its disposition and where it was taken. Long work runs in parts, each ending at a committed, checked state. *Test:* a check fails a finding with no disposition, an item with no acceptance criterion, or a "Resume here" past its bound. Closes H.
7. **A brief is an interface, verified before it runs.** Every path and tool it names is run once; an important one is inspected. *Test:* the dispatch names the run and the inspection. Closes F.
8. **The founder decides; the method guards.** The founder decides the frame, the scope, the gates and costs past their estimates. At each, the work brings its measures, its reviews and its open risks. The stop rule stays as it is. Keeps G.

## 3. What it replaces, and the order

- **Replaces** `PLAN.md` section 9's scattered rules with these eight, one method in force, and cuts `STATE.md` to "Resume here" with the two registers.
- **The order, by risk:** first the registers and their checks (6), because they keep everything else from being lost; then, in one change, the frame (`reports/frame-reference-model.md`) with the agents' path made clean (4), reviewed and cold-read (5); then the domain's migration under the frame, in parts, each ending checked; then item 1b, the architecture plan re-derived, and the rest of the queue.

## 4. Its own risks

- **More machinery, which the founder warned against** ("too many rules scattered everywhere means no rules"). *Control:* these replace section 9's rules; they don't add to them. Each has one test, and a mechanism whose test never fails in two milestones is reviewed for removal.
- **The registers become prose again.** *Control:* they are tables checked by script, and "Resume here" has a bound.
- **The validation of a note is done by an agent that shares the coordinator's reading.** *Control:* the validator reads the note and the change only, never the coordinator's framing of it.

## 5. Sources

- B. W. Boehm, "A spiral model of software development and enhancement", *IEEE Computer* 21(5), 1988.
- G. Fairbanks, *Just Enough Software Architecture: A Risk-Driven Approach*, 2010.
- ISO 31000:2018, *Risk management: Guidelines*.
- ISO/IEC/IEEE 29148:2018, *Requirements engineering*; ISO/IEC/IEEE 12207:2017, *Software life cycle processes*; ISO/IEC/IEEE 15939:2017, *Measurement process*.
- IEEE 828-2012, *Configuration management in systems and software engineering*; ISO 10007:2017, *Guidelines for configuration management*.
- IEEE 1012-2016, *System, software, and hardware verification and validation*.
- Anthropic, "Effective context engineering for AI agents", 2025; "Building effective agents", 2024.
