# The method, assessed: why the controls in force let the failures through, and what replaces them

**For the founder's go**, after review (`STATE.md`, "Resume here", item 0). Its first version (`6c43b7b1`) drew 16 blocking findings and 4 minor (`studies/class-model/review-method.md`, RM-1 to RM-20): it restated controls already in force without asking why they had failed. Its second (`c6b8d03b`) drew a re-check, RC-1 to RC-9, nine places where control still stayed with the coordinator or a test passed on a name. This version starts there, and takes the founder's restatement of what their notes are (`founder-messages/2026-12-27-frame-method-and-memory.md`, section 6). Written 27 December 2026.

## 1. Each failure, the control that should have caught it, and why it didn't

| # | Failure, as the record shows it | The control in force | Why it didn't catch it (the cause) |
| --- | --- | --- | --- |
| A | The count of platforms survived the founder's note against "equal voting" (`founder-messages/2026-12-12-domain-foundation.md`, point 3), as row 35, a "yes" to a question that offered only two ways of counting (`founder-decisions.tsv` line 36), then row 41 (line 42); four inspections then hardened it (DR2-4, DR3-3, DR3-6, RS1-2) | "No row is applied blindly" (`CLAUDE.md`); inspection of briefs (`PLAN.md`, section 3) | The question presupposed counting and offered no "neither" (RM-2). The rule ran on all 1,960 rows with no sample of its effect first. Each inspection's scope was set by the coordinator and checked the rule's consistency, never whether it served the need (RM-9) |
| B | Rules with no measure became method (R-4, R-8; "one item, one part" and "that an app could do it is not enough", applied as written by step 6's agents) | "A rule rests on a measure" (`PLAN.md`, section 9) | Nothing lists the rules in force with their measures, so nothing can fail one that has none (RM-5) |
| C | Stale documents steered agents (76 documents on the agents' path, the old frame in all three governing files and 7 briefs: `reports/agent-path-inventory.tsv`) | Supersession marked where it stands; the retraction register; the milestone audit (`PLAN.md`, section 9) | Marks and impact lists are written by hand: the first list had no code (RM-6, RF-24); `PLAN.md`'s "witnesses by role" and `domain_merge.py` had no mark while `STATE.md` said the rule was marked (RM-7). The audit checks the inventory, not the frame |
| D | Work ran in the plan's order, not the risk's (the clean-up sat in item 1e after its risk was measured) | The risk register | No queue item states the risk it removes, and nothing tests the order (RM-8) |
| E | Numbers and universal claims asserted (R-13 to R-15; "81%" with no script, RM-17) | The standing "measure every number" | No number names the script that produces it, and nothing checks "every" or "all" (RM-5) |
| F | Briefs named wrong paths and tools | None | Caught only because the coordinator ran each by hand |
| G | Steps passed their estimates: part 1 (10.0 million against 8), part 2 (11.8 against 10.5), the access inspection (31.3 against 8 to 15) and the closing pass (27.2 against 18 to 23), among others (RM-17) | The stop rule | Detected each time; nothing calibrates the next estimate on the error (RM-18) |
| H | Findings lived in conversation; the founder's messages of 27 December were saved only after the founder asked (RM-4) | Messages saved when a decision cites them (`CLAUDE.md`) | Saving waits on a decision; findings have no register, only the inspections' own taken files |
| I | Absence claimed past what the search can find: the review reads the lookup's recall at 10 as 6 of 27 and 5 of 20; R-9 and R-12 were wrong absences (RM-11) | "Absent" only from a complete list | "Not held" carries no recall, and a list ruled complete was not (R-12) |
| J | Status words asserted, not checked: "in place" (`reports/lifecycle-framing.md`, rows 20 and 34), "marked" (above), a finding taken "partly" with no queue item (RS1-7) (RM-12) | None | Nothing ties a status word to a passed check |
| K | A retraction's replacement later found wrong (R-5's, now R-16) (RM-13) | The retraction register | It has no chain: a replacement is never re-examined |
| L | A check refused more than its rule: this repository's `evidence/` (RM-19) | Must-fail tests | Written by the coordinator, who wrote the check |
| M | The checks don't gate: continuous integration reports and "merging doesn't wait" (`PLAN.md`, section 9) (RM-10) | Continuous integration | Nothing blocks a commit that fails |

***A reading:*** the common cause is that every control is run by the party whose work it checks, by hand, after the fact. The mechanisms below each move one control out of the coordinator's hands, into a computed test or an independent reader, before the change lands.

## 2. The mechanisms

Each names the cause it removes, the existing file it works in (no new format where one exists, RM-20), and its test, which blocks.

1. **The founder's input is examined, never traced as a specification** (the founder, 27 December; RM-3; ISO/IEC/IEEE 12207, stakeholder needs and problem resolution). Every message is saved verbatim on arrival by a hook, not by hand (`UserPromptSubmit`, writing to `founder-messages/`; RM-4, RC-3). Each is examined: where it belongs, the practice that frames it, what already addresses it, what it conflicts with. The findings of that examination, measured and reviewed, drive the work. A message that things are not going well is a problem report, investigated to its root cause. *Test:* a check fails a saved message with no finding naming it, and a finding whose review (mechanism 7) has not judged it against the message itself. Removes A, H.
2. **A question to the founder is inspected before it is asked** (RM-2). It states what it presupposes, and its options include "neither". A rule the answer creates runs first on a seeded sample, with worked examples shown, before it runs at scale. *Test* (RC-1): the question's inspection has a disposition for each of its findings, and the rule's first commit touches only the sample's rows. Removes A.
3. **One register of findings, and one of rules** (RM-5, RM-12, RM-20). The inspections' `*-taken.tsv` files become one findings register: each finding, from any review, reader or the founder's input, with its disposition and where it was taken; a finding taken in part names its queue item or an accepted risk. The design's rules become one table: each rule with its measure, or marked a hypothesis. *Test:* a check fails a finding with no disposition; a brief that applies a rule the table lacks, or one it marks a hypothesis (RC-4); and a status word ("done", "in place", "marked") with no passed check. Removes B, H, J.
4. **Numbers come from scripts** (ISO/IEC/IEEE 15939; RM-5). A number in a governing file, a brief or a report is written by the script that measures it, into a measures file the text quotes by name (RC-4). *Test:* a check recomputes the measures and fails a quoted number that differs, and fails "every", "all" or "none" in a claim that cites no measure. Removes E.
5. **A change's impact is computed, and its marks derived** (IEEE 828; ISO 10007; RM-6, RM-7). For an open change, a reader independent of its author writes the terms of the rule it changes, its replacements in `retractions.tsv` among them; a script finds every place they stand and follows the citations from each, code included; the reader reads each place found (RC-5). The marks are written from that list. *Test:* a check fails a place the script finds that the list lacks, or that carries no mark. Removes C.
6. **The queue is ordered by measured risk** (Boehm 1988; Fairbanks 2010; ISO 31000; RM-8). Each item states the risk it removes, and the risk's exposure, from mechanism 4's measures: how many rows or decisions it reaches (`method/domain_impact.py`, the agents'-path inventory) times its measured error rate; an unmeasured risk ranks by its reach and is flagged to be measured. Ties go to what agents read first. An independent reader reviews the ranks at each milestone (RC-6). *Test:* a check fails an item ranked below one of lower exposure, or one that builds on a file a higher-ranked open change touches. Removes D.
7. **Review independent of the reviewed** (IEEE 1012; RM-9, RM-16, RM-19). A review is required for a change to the frame, the method, a brief agents run from, or a check. Its brief gives the founder's messages the change answers, verbatim, not the coordinator's findings about them, and asks whether the change serves what the message is about (RC-2); it names the frame rules the change applies and asks whether the frame serves the need; its scope is inspected by another agent. A check's must-fail tests are written by an agent that didn't write the check, and every refusal a check makes names the rule it enforces, or is listed as a ruling for the founder's veto. A cold read is scored against the action expected, written before it runs. *Test* (RC-1): the landed diff is the reviewed commit plus the fixes its findings took, every finding has a disposition, and the cold read's score meets the threshold set beforehand. Removes A, C, L.
8. **The tests gate** (RM-10, RC-8). The checks run from a tracked hooks folder, set as `core.hooksPath` by a session-start hook, so a fresh session's clone has them; `--no-verify` is never used; continuous integration fails a pushed commit that fails a check; and a session starts by running the checks at HEAD and does nothing else while one fails. A brief records the run of its tools, with the output's hash. *Test:* a commit that fails a check is refused, and a pushed one is marked failed. Removes F, M.

Two rules sharpen ones in force:
- **An absence carries its search's recall** (RM-11, RC-7): "not held" names the search and its measured recall; "absent", or a product gap, stands only on a complete list, or on a search whose recall passes a threshold set before it runs. *Test:* a check fails "not held" with no recall, and "absent" or a gap with neither. Removes I.
- **A retraction keeps its chain** (RM-13): `retractions.tsv` gains "superseded by", and its check reads a chain's last entry. Removes K.

And the stop rule stays, with each estimate's error recorded and the next estimate made from the measured rate (RM-18). Keeps G, and calibrates it.

## 3. `PLAN.md` section 9, mapped (RM-14)

Each rule of section 9 goes to a mechanism, or out with its risk reassigned. The checkpoint and resume rules go to mechanisms 3 and 6, with a test (RC-9): "Resume here" stays within 1,500 words and names one next step, which is in the queue; the gate refuses a commit that breaks either. The rest: one method in force, with its migration (5); supersession and the retraction register (5, and the chain rule); open work only in the queue (6); a rule rests on a measure (3, 4); the milestone audit (5, run at each milestone); continuous integration (8); the founder's go on a frame change (stays, as section 9 has it); traceability from decisions to the domain (stays, `architecture/depends.tsv`); reports and the orientation page (stay, regenerated from the registers). The risk register stays: mechanism 6 orders by it.

## 4. The order, by risk (RM-15)

1. **Done** (`ed123915`): the clean-up that needs no new frame (the 38 briefs marked as not current, the 7 GM materials marked under change, the missing marks, R-16 and R-17).
2. **The gate and the registers** (8, then 3 and 4): they stop the rest from being lost or landing unchecked.
3. **The frame change, with the agents' path made clean** (5, 7), on the founder's go.
4. **The domain's migration under the frame,** in parts, each ending checked; then item 1b, and the rest of the queue.

## 5. Its own risks

- **Machinery** ("too many rules scattered everywhere means no rules"). *Control:* eight mechanisms replace section 9's rules and the inspections' scattered taken files; each has one test; a control whose cost outweighs its risk, measured at a milestone, is removed.
- **A check that is wrong steers as hard as a stale rule** (L). *Control:* mechanism 7's independent must-fail tests, and every refusal names the rule it enforces.
- **The founder's input lost in examination.** *Control:* the message is saved whole before it is examined, and the check fails one with no finding.

## 6. Sources

- ISO/IEC/IEEE 12207:2017, *Software life cycle processes* (stakeholder needs definition; problem resolution; validation).
- ISO/IEC/IEEE 15939:2017, *Measurement process*.
- IEEE 828-2012, *Configuration management in systems and software engineering*; ISO 10007:2017, *Guidelines for configuration management*.
- IEEE 1012-2016, *System, software, and hardware verification and validation*.
- B. W. Boehm, "A spiral model of software development and enhancement", *IEEE Computer* 21(5), 1988; G. Fairbanks, *Just Enough Software Architecture: A Risk-Driven Approach*, 2010; ISO 31000:2018.
- Anthropic, "Effective context engineering for AI agents", 2025; "Building effective agents", 2024.
