# The method, assessed: why the controls in force let the failures through, and what replaces them

**For the founder.** Setting the method is the coordinator's job; only a change to the frame needs the founder's go ([`PLAN.md`](../PLAN.md#9-keeping-it-coherent-across-sessions), section 9). So this goes ahead in the order of section 4, and the founder can stop any part of it. The frame change it serves waits on the go ([`reports/frame-reference-model.md`](frame-reference-model.md)).

How it got here:
- The first version ([`6c43b7b1`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6c43b7b1388c772762e2242a69ab929219b6703f)) drew RM-1 to RM-20 ([`studies/class-model/review-method.md`](../studies/class-model/review-method.md)).
- The second ([`c6b8d03b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/c6b8d03bac003c5251a110d2711a0e20991e1266)) drew a re-check, RC-1 to RC-9. It also drew a validation by a reader given only this report and the founder's messages of 27 December: VM-1 to VM-11 ([`studies/class-model/validation-method.md`](../studies/class-model/validation-method.md)).
- The third ([`639fad6d`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/639fad6df0cc517949fac6e22be95633c98799c3)) took the re-check. This, the fourth, takes the validation.

Each number is computed by [`method/method_measures.py`](../method/method_measures.py) and quoted with its name in brackets, so a check can recompute it (section 8). Written 27 December 2026.

## 0. In plain words: what changes for you

**Your question, "what do you think?"** Yes.
- Your messages are a stakeholder's input. What drives the work is what we find from them, measured, and checked by someone who did not write the documents already there.
- Your older notes, and the rules built on them, get the same treatment. In the frame change, each is examined and then kept, restated or retired (section 4, step 4).

**What you still do:**
- Choose, at each gate, among the options the domain's analysis lays out from the evidence, each shown with what it touches, or defer them. *Restated 28 December:* you are never asked what Sharrwah is, its scope, markets or business model before the domain's views lay out the options; scope is already the class's capabilities (16 December), with nothing the class shows ruled out (29 October).
- Give the go on a change to the frame.
- Write to us in any form, at any length. A message that something is not going well is enough: we treat it as a problem report and find the cause ourselves.

**What no longer needs your watch,** once each control is built. *At 28 December only the commit gate is built ([`PLAN.md`](../PLAN.md#9-keeping-it-coherent-across-sessions), section 9); each other row holds from the step of [`STATE.md`](../STATE.md)'s path to the baseline gate that builds it, and the gate's audit checks that it does.*

| What went wrong | What will catch it |
| --- | --- |
| Your remark absorbed by what was already written (the platform vote, 12 to 27 December) | A reader who wrote none of the existing text checks every "already addressed" against your words |
| Stale documents steering agents | Documents that are no longer current leave the folders agents read, and a test fails any that stays |
| A rule with no measure becoming method | A test fails a brief that applies a rule with no measure behind it |
| A number, or an "all", stated without being counted | Numbers are written by scripts, and a test recomputes them |
| Work done in the plan's order, not the risk's | The queue is ordered by measured risk, and a test fails an item out of order |
| A review that checks consistency, not whether the change serves the need | Reviewers get your messages word for word, and a "no" on serving the need comes to you |
| A commit landing while a check fails | The checks block the commit and the push |
| What we discussed, lost when the work outruns a session | What you raise and what we commit to are registered as they happen, one line each, and every session starts from one generated page. Raw conversation is never saved for agents to re-read |

**What you see at each checked point:** one short report. It says what changed, what was found and how it was settled, what is open, and what needs you. It replaces the separate orientation page, unless you want both.

## 1. Each failure, the control that should have caught it, and why it didn't

| # | Failure, as the record shows it | The control in force | Why it didn't catch it (the cause) |
| --- | --- | --- | --- |
| A | **The vote.** The count of platforms survived the founder's note against "equal voting" ([`founder-messages/2026-12-12-domain-foundation.md`](../founder-messages/2026-12-12-domain-foundation.md), point 3). It became row 35, a "yes" to a question that offered only two ways of counting ([`founder-decisions.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/95649b9abf43669a36d54b511638d2b1c4c37062/founder-decisions.tsv?plain=1#L36) line 36), then row 41 (line 42). Four inspections then hardened it (DR2-4, DR3-3, DR3-6, RS1-2) | "No row is applied blindly" ([`CLAUDE.md`](../CLAUDE.md)); inspection of briefs ([`PLAN.md`](../PLAN.md#3-who-does-what), section 3) | The question presupposed counting and offered no "neither" (RM-2). The rule ran on the domain's 1,960 rows [domain_rows] with no sample of its effect first. Each inspection's scope was set by the coordinator, and each checked the rule's consistency, never whether it served the need (RM-9) |
| N | **New input absorbed by what is already written.** The founder's note of 12 December became the vote it argued against (A). In their words: "what's there kept what's there like the remark never been said" ([`founder-messages/2026-12-27-frame-method-and-memory.md`](../founder-messages/2026-12-27-frame-method-and-memory.md#2-on-shopifys-reach-the-vote-and-forgetting), section 2) | [`CLAUDE.md`](../CLAUDE.md): "check what is already addressed, and route the rest" | The check is made by the party that wrote the existing text, and existing text is presumed to stand. Independence alone does not fix this: an independent reader who checks a remark against the frame still reads it back into the frame (VM-1) |
| B | **Rules with no measure became method** (R-4, R-8). "One item, one part" and "that an app could do it is not enough" were applied as written by step 6's agents | "A rule rests on a measure" ([`PLAN.md`](../PLAN.md#9-keeping-it-coherent-across-sessions), section 9) | Nothing lists the rules in force with their measures, so nothing can fail one that has none (RM-5) |
| C | **Stale documents steered agents.** 81 documents on the agents' path [path_documents] held the old frame, in all three governing files and in briefs ([`reports/agent-path-inventory.tsv`](agent-path-inventory.tsv)) | Supersession marked where it stands; the retraction register; the milestone audit ([`PLAN.md`](../PLAN.md#9-keeping-it-coherent-across-sessions), section 9) | Marks and impact lists are written by hand. The first list had no code (RM-6, RF-24). [`PLAN.md`](../PLAN.md)'s "witnesses by role" and [`domain_merge.py`](../method/domain_merge.py) had no mark while [`STATE.md`](../STATE.md) said the rule was marked (RM-7). A marked document still sits where agents read it: 45 documents are not current, and all 45 are still in the tree [not_current_documents, not_current_present] (VM-2) |
| D | **Work ran in the plan's order, not the risk's.** The clean-up sat in item 1e after its risk was measured | The risk register | No queue item states the risk it removes, and nothing tests the order (RM-8) |
| E | **Numbers and universal claims asserted** (R-13 to R-15; "81%" with no script, RM-17) | The standing "measure every number" | No number names the script that produces it (RM-5) |
| F | **Briefs named wrong paths and tools** (two in the step 7 sheet) | None | Caught only because the coordinator ran each by hand |
| G | **Steps passed their estimates**, as [`STATE.md`](../STATE.md) records them: part 1 (10.0 million against 8), part 2 (11.8 against 10.5), the access inspection (31.3 against 8 to 15), the closing pass (27.2 against 18 to 23), among others (RM-17) | The stop rule | Each overrun was detected, but nothing calibrates the next estimate on the error (RM-18) |
| H | **Findings lived in conversation.** The founder's messages of 27 December were saved only after the founder asked (RM-4). "Rules scattered everywhere are no rules" (26 December) was never saved verbatim | Messages saved when a decision cites them ([`CLAUDE.md`](../CLAUDE.md)) | Saving waits on a decision. Findings have no register beyond the inspections' own taken files, and the team's commitments have none at all (VM-4) |
| I | **Absence claimed past what the search can find.** The review reads the lookup's recall at 10 as 6 of 27 and 5 of 20. R-9 and R-12 were wrong absences (RM-11) | "Absent" only from a complete list | "Not held" carries no recall, and a list ruled complete was not (R-12) |
| J | **Status words asserted, not checked**: "in place" ([`reports/lifecycle-framing.md`](lifecycle-framing.md), rows 20 and 34), "marked" (C), and a finding taken "partly" with no queue item (RS1-7) (RM-12) | None | Nothing ties a status to a passed check |
| K | **A retraction's replacement later found wrong** (R-5's, now R-16) (RM-13) | The retraction register | It has no chain: a replacement is never re-examined |
| L | **A check refused more than its rule did:** this repository's [`evidence/`](../evidence) (RM-19) | Must-fail tests | They were written by the coordinator, who also wrote the check |
| M | **The checks don't gate.** Continuous integration reports, and "merging doesn't wait" ([`PLAN.md`](../PLAN.md#9-keeping-it-coherent-across-sessions), section 9) (RM-10). On 27 December a commit ([`639fad6d`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/639fad6df0cc517949fac6e22be95633c98799c3)) went ahead while the surface check reported a hit. The hit was in a file not yet tracked, so nothing wrong landed, but nothing stopped it | Continuous integration | Nothing blocks a commit that fails |

***A reading:*** two causes run under these failures:
- Every control is run by the party whose work it checks, by hand, after the fact.
- What is already written is presumed to stand. New input is read back into it (N), and stale text stays where agents read it, so it keeps steering (C).

The mechanisms below move control out of the coordinator's hands, and take that presumption away from existing text.

## 2. The mechanisms

Each names the cause it removes, the existing file it works in (no new format where one exists, RM-20), and its test, which blocks.

1. **The founder's input is examined, never traced as a specification** (the founder, 27 December; RM-3; ISO/IEC/IEEE 12207, stakeholder needs and problem resolution).
   - Each message is split into its points on arrival (RC-3). A message is saved whole only where a decision cites it, as now; the raw conversation stays out of the working files, so agents never re-read it (the founder, 27 December).
   - A reader who did not split the message checks that the points cover the message (VM-5).
   - Each point gets where it belongs, the practice that frames it, and a disposition.
   - An "already addressed" or "conflicts with" disposition stands only when a reader who wrote none of the existing text quotes that text and says how it meets the point's intent. Existing text carries no weight for being there (VM-1).
   - The findings, measured and reviewed, drive the work.
   - A message that things are not going well is a problem report, investigated to its root cause.
   - Earlier messages, and the rows and rules built on them, are examined the same way in the frame change. 15 of the 38 rows in force, wholly or in part, cite one [rows_in_force_on_a_message, rows_in_force] (VM-7).

   *Test:* a check fails each of these:
   - a point with no disposition;
   - an "already addressed" with no independent quote;
   - a finding whose review (mechanism 7) has not judged it against the message itself.

   Removes A, H, N.
2. **A question to the founder is inspected before it is asked** (RM-2).
   - It states what it presupposes, and its options include "neither".
   - A rule the answer creates runs first on a seeded sample, with worked examples shown, before it runs at scale.

   *Test* (RC-1): the question's inspection has a disposition for each of its findings, and the rule's first commit touches only the sample's rows. Removes A.
3. **One register of findings, and one of rules** (RM-5, RM-12, RM-20).
   - **The findings register.** The 5 files of dispositions [taken_files] become one register. It holds each finding from any review, any reader, the founder's input or the team's own commitments (mechanism 9), with its disposition and where it was taken. A finding taken in part names its queue item or an accepted risk.
   - **The rules table.** It is built in the frame change from the governing files as rewritten. Each rule has its measure or its source, or is marked a hypothesis.
   - **Statuses.** A status ("done", "in place") is a field of a register, set only with the check that passed it. Prose that states one quotes the register (VM-11).

   *Test:* a check fails each of these:
   - a finding with no disposition;
   - a brief that applies a rule the table lacks, or one it marks a hypothesis (RC-4);
   - a status field with no passed check.

   Removes B, H, J.
4. **Numbers come from scripts** (ISO/IEC/IEEE 15939; RM-5).
   - A number in a governing file, a brief or a report is computed by a script and quoted by name. This report is the first ([`method/method_measures.py`](../method/method_measures.py); VM-9).
   - A claim about how many, or about all, of something is a number like any other.

   *Test:* a check recomputes the measures and fails a quoted one that differs. There is no word list: prose that counts without quoting a measure is caught by review (mechanism 7), not by matching words, which rewording would pass (VM-11). Removes E.
5. **A change's impact is computed, and what is not current leaves** (IEEE 828; ISO 10007; RM-6, RM-7).
   - For an open change, a reader independent of its author writes the terms of the rule it changes, its replacements in [`retractions.tsv`](../retractions.tsv) among them.
   - A script finds every place those terms stand and follows the citations from each, code included. The reader reads each place found (RC-5).
   - A document no longer current leaves the working tree and stays reachable at a commit [`HISTORY.md`](../HISTORY.md) pins. That is how the work before the reset is already kept ([`CLAUDE.md`](../CLAUDE.md)).
   - A mark is allowed only inside an open change, and names the queue item that ends it (VM-2).

   *Test:* a check fails each of these:
   - a place the script finds that the change has not handled;
   - a document the inventory lists as not current that is still in the tree;
   - a mark whose queue item is closed.

   Removes C.
6. **The queue is ordered by measured risk** (Boehm 1988; Fairbanks 2010; ISO 31000; RM-8).
   - Each item states the risk it removes and that risk's exposure, from mechanism 4's measures. Exposure is how many rows or decisions the risk reaches ([`method/domain_impact.py`](../method/domain_impact.py), the agents'-path inventory) times its measured error rate.
   - An unmeasured risk ranks by its reach, and is flagged to be measured.
   - Ties go to what agents read first.
   - An independent reader reviews the ranks at each milestone (RC-6).

   *Test:* a check fails an item ranked below one of lower exposure, and an item that builds on a file a higher-ranked open change touches. Removes D.
7. **Review independent of the reviewed** (IEEE 1012; RM-9, RM-16, RM-19).
   - **When it is required:** for a change to the frame, the method, a brief agents run from, or a check. The list is fixed here, not chosen by the coordinator (VM-10).
   - **What its brief gives:** the founder's messages the change answers, verbatim, not the coordinator's findings about them, and the question whether the change serves what each message is about (RC-2). It also names the frame rules the change applies, and asks whether the frame serves the need. A "no" goes to the founder (VM-8). Another agent inspects the review's scope.
   - **The checks' tests:** a check's must-fail tests are written by an agent that didn't write the check. Every refusal a check makes names the rule it enforces, or is listed as a ruling for the founder's veto.
   - **The cold read:** it is scored against the action expected, which is written before it runs.

   *Test* (RC-1):
   - the landed diff is the reviewed commit plus the fixes its findings took;
   - every finding has a disposition;
   - the cold read's score meets the threshold set beforehand.

   Removes A, C, L.
8. **The tests gate** (RM-10, RC-8).
   - The checks run from a tracked hooks folder, set as `core.hooksPath` by a session-start hook, so a fresh session's clone has them. *(Superseded, 29 December: a session of several repositories, as this work's are, doesn't run a repository's hooks at its start. [`CLAUDE.md`](../CLAUDE.md)'s first step sets the path instead.)* `--no-verify` is never used.
   - Continuous integration fails a pushed commit that fails a check.
   - A session starts by running the checks at HEAD, and does nothing else while one fails.
   - Each check runs first in report mode on the current tree, and what it would refuse is reviewed before it blocks (VM-9).
   - A brief records the run of its tools, with the output's hash.

   *Test:* a commit that fails a check is refused, and a pushed one is marked failed. Removes F, M.
9. **What is discussed and in progress is kept across sessions** (VM-4). This follows Anthropic's "Effective context engineering for AI agents" (2025): short structured notes kept outside the context, not transcripts; work cut where it can be compacted; context loaded just in time.
   - **What is said is registered, not saved whole.** Each point of the founder's message (mechanism 1) and each commitment of the reply is one line in the findings register, with a short quote. The raw conversation stays outside the working files, read only to settle what was said (the founder, 27 December: saved messages re-read over and over consume the context the engineering needs).
   - **Commitments are registered.** What the team commits to in a reply ("we will change X") goes into the findings register with its queue item. This answers "whatever you think you gonna change, you difenitly gonna forget about it" (section 2 of the messages).
   - **Long steps are cut into parts.** A step that can outrun one context is cut into parts. Each part ends committed, checked, and with its findings registered, at a point the next session can resume from with nothing in memory.
   - **One generated page to start from.** "Resume here" is generated from the queue and the registers. It stays within 1,500 words and names one next step.
   - **The plan is read just in time.** A session starts from "Resume here" and the checks' result at HEAD, and reads the plan by the sections its step names. Today it reads 25,292 words before working, 22,587 of them [`PLAN.md`](../PLAN.md) [first_read_words, plan_words].

   *Test:* the gate fails a commit whose "Resume here" differs from what the registers generate. Commitments are not matched mechanically: at each milestone the independent reader of mechanism 6 samples the session's record against the register, and a miss is a finding. Removes H, and the loss the founder named (section 5 of the messages).

Two rules sharpen ones already in force:
- **An absence carries its search's recall** (RM-11, RC-7).
  - "Not held" names the search and its measured recall.
  - "Absent", or a product gap, stands only on a complete list, or on a search whose recall passes a threshold set before it runs.

  *Test:* a check fails "not held" with no recall, and "absent" or a gap with neither. Removes I.
- **A retraction keeps its chain** (RM-13). [`retractions.tsv`](../retractions.tsv) gains "superseded by", and its check reads a chain's last entry. Removes K.

The stop rule stays. Each estimate's error is recorded, and the next estimate is made from the measured rate (RM-18). This keeps G, and calibrates it.

## 3. What it retires, and the counts before and after (VM-6)

Each mechanism retires the prose it now enforces, in the same change. A rule a blocking test enforces keeps one line, naming its test.

| Mechanism | Retires | Keeps |
| --- | --- | --- |
| 1 | [`CLAUDE.md`](../CLAUDE.md)'s "find where each belongs ... check what is already addressed, and route the rest"; most of section 9's "The founder's messages" | One line: messages saved by the hook and examined point by point, under the test. The stated reading at the top of each reply stays |
| 3 | The 5 taken files [taken_files]; section 9's paragraph "A rule rests on a measure" | One register, and one line naming the rules table's test |
| 5 | "Supersession is marked where it stands"; the milestone audit by hand; the 45 documents not current [not_current_documents], 136,091 words [not_current_words] | One line: what is not current leaves the tree, under the impact check |
| 6 | Section 9's paragraph "Open work lives in one place" | The queue, under its test |
| 8 | "The checks run on every push ... Merging doesn't wait on them" | One line naming the hooks |
| 9 | "[`STATE.md`](../STATE.md) says where the work is ... updated and committed at every checkpoint"; "Every subject ends with a commit. Every step can resume from the repository alone"; reading the whole plan first | The generated "Resume here" |
| Reports | The orientation page, merged into the milestone report (the founder may keep both: they asked for the page, 29 and 31 October) | One report |

**The counts,** measured by the script before the change and again after it:
- **What the coordinating session reads before working:** 25,292 words [first_read_words], down to at most 4,000 ([`CLAUDE.md`](../CLAUDE.md), "Resume here", the decisions in force).
- **[`PLAN.md`](../PLAN.md#9-keeping-it-coherent-across-sessions) section 9:** 900 words in 26 bulleted lines [plan_s9_words, plan_s9_lines], down to at most half its words.
- **Documents not current where agents read:** 45 [not_current_present], down to 0.
- **Files of findings' dispositions:** 5 [taken_files], down to 1.

**What it adds:**
- one findings register and one rules table;
- the measures script;
- a tracked hooks folder with the commit hook, and a session-start hook that sets it *(superseded: see mechanism 8's note above)*;
- the checks the tests name.

The change is not done while a count after it is past its bound.

**Removing a control.** A control that refused nothing over two milestones, or whose refusals were overturned more often than upheld, is proposed for removal in the milestone report, with its cost per run (agent tokens and minutes).

## 4. The order, by measured risk (VM-3)

Each step states the risk it removes and that risk's measure. Steps 1 to 3 are method, the coordinator's (section 9), and go ahead now. Step 4 waits on the founder's go on the frame.

1. **What is no longer current leaves the agents' path.** 45 documents, 136,091 words [not_current_documents, not_current_words], leave the working tree, pinned at a commit in [`HISTORY.md`](../HISTORY.md):
   - 38 briefs written before the frame now under change;
   - the 7 GM materials built on the agreement rule.

   Working files that link to them link to the pinned commit instead.
   - *Risk removed:* an agent reading a superseded rule as current (C).
   - *Its measure:* every agent whose brief or search opens these folders. The error rate is unmeasured, so the step ranks by reach and is flagged.
   - It needs no new frame. Its check is mechanism 5's first form, on this list, in report mode.
2. **The gate**, each check in report mode first, then blocking (mechanism 8).
   - *Risk removed:* a commit or a push landing while a check fails (M), measured once on 27 December ([`639fad6d`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/639fad6df0cc517949fac6e22be95633c98799c3)); briefs naming wrong paths (F), two in the step 7 sheet.
   - It is small, and it makes step 4's landing checked.
3. **The continuity record and the findings register** (mechanism 9; mechanism 3's findings part).
   - *Risk removed:* what is discussed or committed, lost past a context (H, and section 5 of the messages). The messages of 27 December were saved only after the founder asked, and the remark of 26 December was never saved verbatim.
   - It reads no governing text as current: the register is built from dispositions already recorded, and the rules table waits for step 4.
4. **On the founder's go, the frame change, as one change** (mechanisms 1, 5, 7). It does all of this together:
   - the 15 documents to rewrite are rewritten, and the 20 to check are checked, under the new frame [to_rewrite, to_check];
   - the rules table is built from them, each rule with its measure or its source;
   - the 15 rows in force that rest on an earlier message are examined under mechanism 1, and kept, restated or retired (VM-7);
   - section 3's retirements are made, with the counts before and after;
   - the change is reviewed and cold-read.

   *Risk removed:* the old frame where every agent reads: 2 of its terms in [`CLAUDE.md`](../CLAUDE.md), which every agent loads, and 13 in [`PLAN.md`](../PLAN.md) [old_frame_hits_CLAUDE, old_frame_hits_PLAN].
5. **The domain's migration under the frame,** in parts, each ending checked. Then item 1b, the architecture plan re-derived from the pinned GM materials, and the rest of the queue.

**Why this order:**
- Step 1 removes the widest stale reach, and needs nothing first.
- Step 2 is small, and it makes step 4's landing checked.
- Step 3 keeps step 4's discussion and findings safe when step 4 outruns a context, which its size makes likely (G).
- The rules table moved from the registers into step 4, so nothing is built from the old frame's governing text (VM-3).

## 5. Its own risks

- **Machinery:** "rules scattered everywhere are no rules" (the founder, 26 December, as [`STATE.md`](../STATE.md) quotes it). *Control:* section 3's retirements are made in the same change, with the counts against their bounds and the rule for removing a control.
- **Absorption returns** (N). *Control:* mechanism 1's independent quote. Existing text carries no weight for being there.
- **The context runs out mid-step.** *Control:* mechanism 9's parts, each ending committed and checked, and the generated "Resume here".
- **A check that is wrong steers as hard as a stale rule** (L). *Control:* mechanism 7's independent must-fail tests, a named rule for every refusal, and report mode before blocking.
- **The founder's input lost in examination.** *Control:* each point is registered on arrival, and a second reader checks the split against the message.
- **The memory itself becomes the load** (the founder, 27 December). *Control:* only registers and short quotes are kept on the agents' path; the measure of what a session reads first (section 3) bounds it.

## 6. Each point of the founder's messages of 27 December, and where it is answered (VM-5)

The sections are those of [`founder-messages/2026-12-27-frame-method-and-memory.md`](../founder-messages/2026-12-27-frame-method-and-memory.md). The validation's re-check is the second reader of this split.

| # | Point | Where it is answered | Disposition |
| --- | --- | --- | --- |
| 1 | §1: was the class decision wrong? | [`reports/frame-reference-model.md`](frame-reference-model.md#2-the-frame), section 2: each need is read first as how Shopify meets it | Taken; the frame waits on the go |
| 2 | §2: Shopify's reach "through one of its surfaces", and its "maturity to accommodate" | The frame report: the fit's layer runs from core to what is buildable on Shopify's boundary resources, and an absence belongs to a mechanism, never to a need | Taken |
| 3 | §2: the vote remark, absorbed | Failures A and N; mechanism 1 | Taken |
| 4 | §2: "you difenitly gonna forget about it" | Failure N; mechanism 9, commitments registered | Taken |
| 5 | §3: whatever is wrong with the frame, "to be fixed, or go away" | The frame report; section 4, step 1 (stale documents leave) | Taken |
| 6 | §3: "mechanism comparison without maturity measurement will even make it worse" | The frame report, section 2, item 6. Needs are compared, not mechanisms. Shopify's capacity to accommodate is the fit's layer. No maturity score is claimed, because no established one was found | Taken |
| 7 | §3: "check my last draft, and what you said about it" | The draft is the brief of 26 December ([`founder-messages/2026-12-26-lifecycle-and-documentation-brief.md`](../founder-messages/2026-12-26-lifecycle-and-documentation-brief.md)), and what we said is [`reports/lifecycle-framing.md`](lifecycle-framing.md). Rows 20 and 34 were wrong and are struck. The rest is listed "check under the new frame" in the inventory | In part: the rest at step 4 |
| 8 | §3: replace "the class first" with a valid frame, "not my words taken unchecked" | The frame report: fit-gap analysis against a benchmark, in established practice | Waits on the go |
| 9 | §4: the housekeeping, earlier | Section 4: first, as step 1 | Taken |
| 10 | §5: "you couldn't realize that it should come first" | Failure D; mechanism 6 | Taken |
| 11 | §5: not "another version of same smell" | Section 3, the retirements with counts; section 5 | Taken |
| 12 | §5: "established standard, and established agentic work ... without me being the guard" | Section 2, each mechanism's standard; mechanism 9; section 0 | Taken |
| 13 | §5: parts longer than the context, and what was discussed not tracked | Mechanism 9; section 4, step 3 | Taken |
| 14 | §5: "frame the above like engineering based on what you measured ... and go" | This report, its measures (section 8); steps 1 to 3 go ahead | Taken |
| 15 | §6: the old notes are raw and stale; findings should drive the work; "what do you think?" | Section 0's answer; mechanism 1; section 4, step 4 | Taken |
| 16 | §6: "i can't follow the work ... i am bad at framing what is not going well" | Section 0; mechanism 1's problem report | Taken |

## 7. Sources

- ISO/IEC/IEEE 12207:2017, *Software life cycle processes* (stakeholder needs definition; problem resolution; validation).
- ISO/IEC/IEEE 15939:2017, *Measurement process*.
- IEEE 828-2012, *Configuration management in systems and software engineering*; ISO 10007:2017, *Guidelines for configuration management*.
- IEEE 1012-2016, *System, software, and hardware verification and validation*.
- B. W. Boehm, "A spiral model of software development and enhancement", *IEEE Computer* 21(5), 1988; G. Fairbanks, *Just Enough Software Architecture: A Risk-Driven Approach*, 2010; ISO 31000:2018.
- Anthropic, "Effective context engineering for AI agents", 2025 (structured notes outside the context, compaction, context loaded just in time: mechanism 9); "Building effective agents", 2024.

## 8. The measures this report quotes

Computed by [`python3 -I method/method_measures.py`](../method/method_measures.py) at the commit that carries this version:

| Name | Value | How |
| --- | --- | --- |
| domain_rows | 1,960 | rows with a status in the domain's eight tables |
| path_documents | 81 | rows of [`reports/agent-path-inventory.tsv`](agent-path-inventory.tsv) |
| not_current_documents | 45 | inventory rows marked as a record, or to be re-derived in item 1b |
| not_current_words | 136,091 | their words, as the inventory counts them |
| not_current_present | 45 | of those, still in the working tree |
| first_read_words | 25,292 | "Resume here", [`CLAUDE.md`](../CLAUDE.md), [`decisions-in-force.tsv`](../decisions-in-force.tsv) and [`PLAN.md`](../PLAN.md) |
| plan_words | 22,587 | words in [`PLAN.md`](../PLAN.md) |
| plan_s9_words, plan_s9_lines | 900, 26 | [`PLAN.md`](../PLAN.md#9-keeping-it-coherent-across-sessions) section 9 |
| to_rewrite, to_check | 15, 20 | inventory rows to rewrite, or to check, under the new frame |
| old_frame_hits_CLAUDE, old_frame_hits_PLAN | 2, 13 | the inventory's counts of the old frame's terms |
| taken_files | 5 | files of findings' dispositions |
| rows_in_force, rows_in_force_on_a_message | 38, 15 | rows in force, wholly or in part, and those that cite a founder message |
