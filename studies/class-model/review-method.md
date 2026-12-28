# Review of the method's assessment ([`reports/method-assessment.md`](../../reports/method-assessment.md))

**What this is.** The independent review that [`studies/class-model/briefs/IN-method-assessment.md`](briefs/IN-method-assessment.md) asks for, by a reviewer who made none of what it reviews. Reviewed at commit [`6c43b7b1`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6c43b7b1388c772762e2242a69ab929219b6703f). Written 27 December 2026. 16 tool calls.

**What I read:** the brief; [`reports/method-assessment.md`](../../reports/method-assessment.md); [`PLAN.md`](../../PLAN.md#9-keeping-it-coherent-across-sessions) section 9, and the lines of sections 3 and 4 the assessment or section 9 cite; [`decisions-in-force.tsv`](../../decisions-in-force.tsv) rows 35 and 41, and the same rows in [`founder-decisions.tsv`](../../founder-decisions.tsv), which hold their text; [`reports/lifecycle-framing.md`](../../reports/lifecycle-framing.md); [`retractions.tsv`](../../retractions.tsv); [`reports/agent-path-inventory.tsv`](../../reports/agent-path-inventory.tsv); [`STATE.md`](../../STATE.md)'s "Resume here" and its risk register; the four `studies/class-model/inspection-*-taken.tsv`. I also read [`founder-messages/2026-12-12-domain-foundation.md`](../../founder-messages/2026-12-12-domain-foundation.md), which "Resume here" item 0 cites as failure A's source.

**The tree moved while I read it (fact).** During the review HEAD went to [`032b7f31`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/032b7f31c2bc9ea9a4ceeb34056e4cd13d2ba687), which saves the founder's messages of 27 December. Three files were left with uncommitted edits: [`reports/agent-path-inventory.tsv`](../../reports/agent-path-inventory.tsv), [`reports/frame-reference-model.md`](../../reports/frame-reference-model.md) and [`studies/class-model/review-frame.md`](review-frame.md). Where these files matter, I read them at [`6c43b7b1`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6c43b7b1388c772762e2242a69ab929219b6703f) with `git show`. [`PLAN.md`](../../PLAN.md), [`STATE.md`](../../STATE.md), [`CLAUDE.md`](../../CLAUDE.md), [`retractions.tsv`](../../retractions.tsv) and the taken files are the same at both.

## Check 1. The failures

**What held (facts, at [`6c43b7b1`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6c43b7b1388c772762e2242a69ab929219b6703f)):**
- The inventory's 76 documents and about 296,000 words reproduce: 76 rows, 295,809 words.
- The old frame's terms are counted in all 3 governing files (`class_first`: [`CLAUDE.md`](../../CLAUDE.md) 2, [`PLAN.md`](../../PLAN.md) 9, [`STATE.md`](../../STATE.md) 2).
- R-4 names three places for F2's rules (the reading rule, the naming rule, the status guard), so "three rules" holds.
- R-13 to R-15 are quoted as [`retractions.tsv`](../../retractions.tsv) has them.
- G's three overruns match [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/f4a6c5e7e83cc42d21b4da25247603266a3b9f8a/STATE.md?plain=1#L97) lines 97, 146 and 166.
- 12 to 27 December is 15 days.
- Lifecycle row 20 says "In place", struck on 27 December.
- I did not recompute "7 briefs".

**What failed:** RM-1, RM-2, RM-17 and RM-18. Failures the record shows that section 1 leaves out: RM-11, RM-12, RM-13 and RM-19.

## Check 2. The mechanisms, against this record

| # | Claims to close | Would its test have caught it? | Finding |
| --- | --- | --- | --- |
| 1 | D | No. The test checks that an item names a risk, not where it sits. On 26 December nothing was marked "under change" | RM-7, RM-8 |
| 2 | A | No. Row 35 meets the note's words, and the later row governs | RM-2, RM-3 |
| 3 | B, E | No for B (its rules hold no numbers). Partly for E (quantifiers such as "every" name no script) | RM-5 |
| 4 | C | No. The impact list is written by hand and missed the code. The markers it relies on are absent. The retraction check can't read a chain | RM-6, RM-7, RM-13 |
| 5 | A, C | No. The inspections on record took and hardened the frame's rules | RM-9 |
| 6 | H | Partly. A finding taken "partly" passes. The founder's notes have no home. There is no bound | RM-4, RM-12 |
| 7 | F | Yes, for wrong paths: it is what the coordinator already did by hand | RM-10 (its test is a name) |
| 8 | keeps G | It has no test | RM-18, RM-20 |

None of them gates anything (RM-10). Failures none of them catches: RM-11, RM-12, RM-13 and RM-19.

**What held:** mechanism 7 would catch F as described. Mechanism 1's rule, as worded, is Boehm's and Fairbanks's. *A reading:* mechanism 6's outline matches Anthropic's guidance on notes outside the context.

## Check 3. Invention and machinery

**What held:** risk-driven order, configuration management, IV&V and 29148 traceability are established practices, not formats of this work.

**What failed:** RM-14 and RM-20.

## Check 4. The order

**What held:** frame, then the domain's migration, then item 1b follows mechanism 1.

**What failed:** RM-15. Putting the registers first is not the order mechanism 1 asks for.

## Findings

### RM-1 (blocking). There is no analysis of why the controls already in force failed

**Evidence (facts):** most of the eight mechanisms are already in force, with the same sources, and the failures passed through them.
- **Already in section 9:**
  - configuration management (IEEE 828, ISO 10007), line 488;
  - supersession marked where it stands, line 489;
  - open work in one place, line 490;
  - the retraction register, line 491;
  - "a rule rests on a measure", line 492, added on 26 December for F2;
  - the checks in continuous integration, line 493;
  - an audit at each milestone, line 494.
- **Already in section 3:** a pre-run inspection of every brief (Fagan) and an independent review of every result (IEEE 1012), line 82.
- **How the failures passed:**
  - C happened under section 9's configuration management, the day after the configuration audit was done ("Resume here", item 1).
  - A's rules passed four inspections (RM-9).
- **What the table asks:** section 1 has "What caught it", but not "what should have caught it, and why it didn't".

*A reading:* without that cause, mechanisms 3, 4, 5 and 7 adopt again the controls that failed, under new names. That is the founder's "same smell".

**Fix:** add a column to section 1: the control in force that should have caught the failure, and why it didn't. The established form is a post-incident review's analysis of contributing factors. The causes this review finds:
- the reviewer's scope is set by the brief;
- the impact list is written by hand;
- the markers are placed by hand;
- the checks don't gate.

Each mechanism then names the cause it removes.

### RM-2 (blocking). A is misdiagnosed, and mechanism 2 would not have caught it

**Evidence:**
- **The note (fact).** Point 3 of the 12 December note ([`founder-messages/2026-12-12-domain-foundation.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/founder-messages/2026-12-12-domain-foundation.md?plain=1#L106), line 106): "Distinguish the reference class, relevant capabilities, evidence quality and architectural differences rather than assuming equal voting."
- **Its realization (fact).** Row 35 ([`founder-decisions.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/founder-decisions.tsv?plain=1#L36), line 36) is the founder's "yes" to the coordinator's closed question, "Do you approve replacing the architecture plan's equal-count ruling with platforms witnessing by role …?". Row 41 (line 42) is a second "yes" of the same kind.
- **A reading.** A count weighted by role meets "rather than assuming equal voting" word for word. A reader comparing the change only with the note would pass it.
- **The later row governs (fact).** By [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/CLAUDE.md?plain=1#L9) line 9, a later row holds over an earlier one, so the validator has a rule that tells it row 35 is right.
- **The note, misquoted (fact).** Section 1 says the note "asked for no 'equal voting'". "None votes" is the founder's statement of 27 December ("Resume here", item 0), not the note's.
- **Where it went wrong (a reading).** The question offered the founder two counting schemes and no third. The rule's effect on real rows was never shown before it ran at scale, and step 6's measure showed it only afterwards.
- **Verification, not validation.** In 12207 and 29148, comparing a change with a text is verification. Validation is evidence that the result in use meets the stakeholder's need, confirmed with the stakeholder.

**Fix:**
1. A question put to the founder for a decision is inspected like a brief, for what it presupposes (section 3, line 82). It lists the options considered, "neither" among them, as an ADR does.
2. Before a frame rule or method rule runs at scale, its effect is measured on a seeded sample of real rows and shown to the founder as worked examples (Boehm's risk resolution by prototype). That is the founder deciding, not guarding.
3. Mechanism 2's comparison is renamed verification, and this validation is added to it.

### RM-3 (blocking). Mechanism 2 takes the founder's words as the requirement, against this repository's rule

**Evidence (facts):**
- [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/CLAUDE.md?plain=1#L37) line 37: "find where each belongs, frame it in established practice, check what is already addressed … Never adopt the founder's wording as the method's vocabulary ([`founder-decisions.tsv`](../../founder-decisions.tsv), 15 December)". Line 10: "No row is applied blindly".
- "Resume here", item 0: the frame is to be "validated in established practice, not their wording taken unchecked".
- Mechanism 2 keeps each need "with … the note's words" and validates the change "against the note itself". It has no analysis step, though 29148 analyses stakeholder needs and resolves their conflicts before they are baselined.

*A reading:* the mechanism would realize a wrong note faithfully, and the founder has just asked whether their own decision on the class was wrong.

**Fix:** add an analysis step, recorded for each need, between breaking the note into needs and tracing them. It states:
- where the need belongs, and the established practice that frames it;
- what already addresses it;
- any conflict with a decision in force;
- its merits.

The change is then validated against the analysed need and the note together.

### RM-4 (blocking). The founder's notes have no home, so H stays open

**Evidence (facts):**
- [`founder-messages/`](../../founder-messages) holds only the messages that decisions cite ([`CLAUDE.md`](../../CLAUDE.md)).
- At [`6c43b7b1`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6c43b7b1388c772762e2242a69ab929219b6703f) it holds no message of 27 December (`git ls-tree`: 0). The founder's messages of 27 December, behind this assessment and the frame, were saved after it, in [`032b7f31`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/032b7f31c2bc9ea9a4ceeb34056e4cd13d2ba687).
- Mechanism 6 registers the findings "of any review or reader"; the founder's notes are not among them. Mechanism 2 gives its needs no file.

**Fix:** save every message of the founder verbatim when it arrives, mechanically (for example a hook on the prompt), not by the coordinator's choice. The needs register then names every saved message ("no need" counts as an entry), and a check fails a saved message with no entry.

### RM-5 (blocking). Mechanism 3's test catches neither B nor most of E

**Evidence (facts):**
- B is rules with no measure ("one item, one part"; "that an app could do it is not enough"). Neither holds a number, and the test only recomputes numbers.
- E is quantifiers ("in every counterpart found", "all 27", "all 39"). A quantifier names no script.
- The rule half, "a rule rests on a measure", is section 9's line 492 already, with no test, and the assessment adds none.

**Fix:**
- **A register of method rules.** Each rule in [`PLAN.md`](../../PLAN.md), the briefs and the checks has an entry: its measure, or "hypothesis: steers nothing". A check fails a brief that applies a rule whose entry is a hypothesis.
- **Numbers and quantifiers.** The number check also fails any number or universal quantifier (every, all, none, always, never) in a governing file or brief that names no script and is not marked as a reading.

### RM-6 (blocking). Mechanism 4's impact list is written by hand, and its test inherits what the list misses

**Evidence:**
- **The list at [`6c43b7b1`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6c43b7b1388c772762e2242a69ab929219b6703f) (fact).** [`reports/agent-path-inventory.tsv`](../../reports/agent-path-inventory.tsv) has 76 rows, and the only [`method/`](../../method) file among them is [`method/README.md`](../../method/README.md). "Resume here" calls it "the change's own impact list".
- **The code it misses (fact).** R-4 ([`retractions.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/retractions.tsv?plain=1#L5), line 5) names [`method/domain_merge.py`](../../method/domain_merge.py) and [`method/check_domain.py`](../../method/check_domain.py) as places of the retired rule. The role rule is computed in [`domain_merge.py`](../../method/domain_merge.py)'s `establishing_group` (lines 333 and 366).
- **Caught by review (fact).** After [`6c43b7b1`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6c43b7b1388c772762e2242a69ab929219b6703f), an uncommitted edit adds 5 rows for code, citing [`review-frame.md`](review-frame.md), RF-24. The list missed the code, and only an independent review caught it.
- **Counted by terms (a reading).** The inventory's columns count terms with no named script. [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/PLAN.md?plain=1#L237) line 237 writes the rule as "The count decides nothing by vote: … each witnesses by role". A count of "vote" lands on the sentence that denies a vote, and misses the rule, written as "witness".
- **The test (a reading).** "The impact list's items all change in the change's commit" passes with every one of these omissions.

**Fix:** compute the impact list, as IEEE 828's impact analysis does from configuration items that are traced:
- every file that cites the changed item, by its ids, paths and section names (`git grep`);
- every place the rule is applied, code included, found by the change's reviewer reading the files, not by counting terms.

The test fails when the computed set holds an item the list lacks.

### RM-7 (blocking). The "under change" marks are missing, and mechanism 1's test rests on them

**Evidence (facts):**
- [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/f4a6c5e7e83cc42d21b4da25247603266a3b9f8a/STATE.md?plain=1#L16) line 16: "The rule stands marked 'under change' where it is written."
- `git grep -i 'under change'` finds the mark only in [`CLAUDE.md`](../../CLAUDE.md):45, [`STATE.md`](../../STATE.md):16, [`DR-domain-design.md`](briefs/DR-domain-design.md):93 and [`DR-domain.md`](briefs/DR-domain.md):88.
- [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/PLAN.md?plain=1#L237) line 237, the role rule in Stage 4A, has no mark, and neither has [`method/domain_merge.py`](../../method/domain_merge.py).
- [`review-frame.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/studies/class-model/review-frame.md?plain=1#L62) (lines 62 and 72) had already found two unmarked places of the same kind.
- So mechanism 1's check would pass item 1's work that builds on [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/PLAN.md?plain=1#L237) line 237.

**Fix:**
- **Derive the mark.** An open change is a register entry with the items it affects (IEEE 828's status accounting), and "under change" is derived from it. A check fails an affected item (RM-6's computed list) that lacks the mark at its line.
- **Mark them now:** [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/PLAN.md?plain=1#L237) line 237 and [`domain_merge.py`](../../method/domain_merge.py).

### RM-8 (blocking). Mechanism 1's test doesn't test the order, so D could happen again

**Evidence:**
- **D's case (fact).** On 26 December, D was lifecycle row 6 ("Now, item 1e, last"), while risk F5 already named a cold agent's lost way. Nothing was marked "under change" before 27 December.
- **The test passes it (a reading).** Item 1e would name F5 and still sit last, and the test would pass.

**Fix:** each queue item states its risk with its measure. A check fails:
- an item that removes a higher-ranked risk but sits after a lower-ranked one;
- an item that builds on a file that a higher-ranked open item changes.

### RM-9 (blocking). Mechanism 5 would not have caught A or C on this record; the inspections hardened the frame

**Evidence:**
- **The inspections took the frame's rules (facts).** All were taken, and none questioned the role rule or the exclusion of extensions (B's "that an app could do it is not enough"):
  - [`inspection-DR2-taken.tsv`](inspection-DR2-taken.tsv), DR2-4: "A holder realized through an extension it names … is not counted toward established, as a holder outside its role isn't";
  - DR3-3 and DR3-6, the role group;
  - RS1-2.
- **Who sets the scope (fact).** Reviewers read only their brief ([`CLAUDE.md`](../../CLAUDE.md)), and the coordinator writes it. Section 3 line 82 exempts review briefs from inspection.
- **Independence (a reading).** IEEE 1012's independence is technical, managerial and financial. Here the reviewed party sets the reviewer's scope, so managerial independence is missing.
- **The cold read** has no pass criterion.

**Fix:**
- **What a review brief names:** the founder's notes the change realizes (from mechanism 2), and the frame rules the change applies.
- **The question it always asks:** does the frame serve the need as the note states it, or only as the brief restates it?
- **Its scope:** a second agent inspects it for omissions before it runs.
- **The cold read:** scored against an expected action written before it runs. The test fails on a mismatch.

### RM-10 (blocking). The tests don't gate, so the founder is still the guard

**Evidence:**
- **Nothing waits (fact).** Section 9 line 493: "Merging doesn't wait on them; a failure is fixed at the next step." The assessment doesn't say when its tests run or what a failure stops.
- **Tests on self-written names.** Mechanism 5's test and mechanism 7's test pass when a commit or a dispatch "names" a review, a run or an inspection. The coordinator writes those names, and a dispatch is a message no script reads.

*A reading:* a check that doesn't block, and is met by writing a name, detects at best.

**Fix:**
- **Gate the commit.** The checks on governing files and briefs run as a pre-commit hook and as a required status check on the PR, and block.
- **Mechanism 5's test** reads the review file, which names the commit it reviewed. It fails when the landed files differ from that commit beyond the fixes the review's findings took.
- **Mechanism 7's run** is recorded in the brief's file (the command and its output's hash) and checked at dispatch.

### RM-11 (blocking). Missing failure: absence claimed beyond what the search could find

**Evidence (facts):**
- **The search's recall.** The access layer's recall at 10, by path, is 6 of 27 in development and 5 of 20 held out ([`STATE.md`](../../STATE.md), queue item 1). The coordinator's own reading there: "the domain's words are not Shopify's, so a lookup by them finds few of Shopify's counterparts".
- **Absences already retracted:** R-9 (Shopify "prints" rather than issues invoices) and R-12 (a dialog taken as Shopify's complete list of scopes).
- **The scale.** Most of the 811 "not held" cells were met once asked ("Resume here", item 0).
- **The new frame relies on it.** Every product gap is a claim of absence ([`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/CLAUDE.md?plain=1#L45) line 45). None of the eight mechanisms tests one.

**Fix:** a claim of absence (not held, absent, product gap) is recorded as "not found by" a named search, with that search's recall measured on a set of known answers. It counts as an absence only where one of two things shows it:
- Shopify's own complete list, in Shopify's terms;
- a search whose recall passes a threshold fixed in advance.

A check fails a gap with neither. This is the established rule that evidence of absence needs a search of known sensitivity.

### RM-12 (blocking). Missing failure: status words asserted, not checked

**Evidence (facts):**
- R-7: "The domain's records before GM are done" was retracted.
- Lifecycle rows 20 and 34 said "In place", wrongly.
- [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/f4a6c5e7e83cc42d21b4da25247603266a3b9f8a/STATE.md?plain=1#L16) line 16 says the rule is "marked … where it is written", which is false at this commit (RM-7).
- RS1-7 was taken only "partly". Its open part is not in [`STATE.md`](../../STATE.md) (grep: no RS1-7), against section 9 line 490. Mechanism 6's test passes it, since it has a disposition.

**Fix:**
- **A status word stands only on a passing item.** In a governing file or brief, done, in place, marked, taken, fixed and closed stand only on a register item whose acceptance check passes (definition of done; status accounting).
- **An open remainder points somewhere.** A finding taken "partly", or left as it is, names a queue item or an accepted risk.
- **The check** fails both cases.

### RM-13 (blocking). Missing failure: a retraction whose replacement is itself wrong

**Evidence:**
- **R-5 (fact).** On 16 December, R-5 ([`retractions.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/retractions.tsv?plain=1#L6), line 6) retracted "need-first" in favour of "the comparison at the feature level, with each platform's realization recorded".
- **Its replacement is now wrong (fact).** At [`6c43b7b1`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6c43b7b1388c772762e2242a69ab929219b6703f), that comparison is the frame found wrong (lifecycle row 20), and the proposed frame makes the need the unit. R-5 is unchanged.
- **Not registered (fact).** Rows 20 and 34 were struck through in their file, but not entered in [`retractions.tsv`](../../retractions.tsv).
- **The check either way (a reading).** If the retraction check matches the text, it fails the new frame wherever it says "need-first". If it doesn't, R-5 still sends agents to the comparison.
- **The churn.** The frame has turned over in 12 days: R-5, then R-4 and R-8, then rows 20 and 34, then the new frame.

**Fix:**
- **A chain in the register.** [`retractions.tsv`](../../retractions.tsv) gains a "superseded by" column, so an entry whose replacement was later retracted points to the later entry. The check reads the chain's last entry.
- **In the frame change:** enter R-5's replacement and rows 20 and 34 as retracted, and state whether "need-first" returns, and in which sense.

### RM-14 (blocking). The assessment drops controls without the list section 9 requires

**Evidence (facts):**
- **The rule it skips.** [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/PLAN.md?plain=1#L484) line 484: a change "lists what it removes or weakens, with the risk that part controlled, and whether that risk is reassigned or accepted". The assessment replaces section 9's rules and lists nothing it removes.
- **Section 9 rules no mechanism keeps:**
  - the audit at each milestone (line 494); IEEE 828's configuration audit is missing from mechanism 4;
  - continuous integration (line 493);
  - the founder's go on a change to the frame (line 485);
  - one method in force, with its migration (line 488);
  - the trace of every result to its source (Gotel and Finkelstein);
  - the reports, and the orientation page;
  - the rules on the founder's messages.
- **The risk register dropped.** Section 3 cuts [`STATE.md`](../../STATE.md) to "'Resume here' with the two registers", which drops "Risks now" ([`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/f4a6c5e7e83cc42d21b4da25247603266a3b9f8a/STATE.md?plain=1#L57) line 57). Mechanism 1 needs that register to rank by, and "Resume here" item 0 keeps it ("the queue and the risks").

**Fix:** a table that maps each of section 9's rules to the mechanism that keeps it, or to its removal with the risk reassigned or accepted. Keep the risk register as the ranking mechanism 1 reads.

### RM-15 (blocking). Section 3's order is not the order mechanism 1 asks for

**Evidence:**
- **The rule (fact).** Mechanism 1: work that removes a risk "to the frame, or to what agents read, goes before work that builds on it".
- **The registers remove neither (a reading),** and section 1 shows no lost item. H's measure is the files' size.
- **The measured risks are the frame and the path (facts):**
  - 585 of 811 needs met (72%);
  - about 296,000 words on the agents' path;
  - [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/PLAN.md?plain=1#L237) line 237 unmarked.
- **What needs no new frame (fact; inventory at [`6c43b7b1`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6c43b7b1388c772762e2242a69ab929219b6703f)).** Part of the clean-up doesn't depend on the frame:
  - the 38 briefs of finished work to be marked as records (86,623 words);
  - the 8 GM materials to be marked superseded now (50,586 words).

  Together they hold 137,209 words, 46% of the path.

**Fix:**
1. Now: the marks of RM-7, and the part of the clean-up that needs no new frame.
2. Then the registers.
3. Then the frame change, with the rest of the clean-up.

Name each step's risk and its measure.

### RM-16 (blocking). The assessment was not validated against the note it realizes

**Evidence (facts):**
- At [`6c43b7b1`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6c43b7b1388c772762e2242a69ab929219b6703f) the founder's messages of 27 December are not saved (RM-4).
- The assessment cites "the founder's fear" with no source.
- This review's brief doesn't name the note.
- So no reader who made none of the assessment has compared it with the note itself, which is its own mechanism 2.

**Fix:** before the founder's go, give a validator only [`founder-messages/2026-12-27-frame-method-and-memory.md`](../../founder-messages/2026-12-27-frame-method-and-memory.md) and the assessment. It checks each need of the note against section 2. Section 1 cites the note.

### RM-17 (minor). The assessment's own numbers are not reproduced at its own commit

**Evidence:**
- **81%:** "81% of Shopify's 'not held' cells wrong" has no script. "Resume here" gives 585 of 811 (72%), and the F2 sample gives 82%. *A reading:* 81% is (399 + 186 + 71) / 811. That counts the 71 cells absent from a complete list as wrong, though absent is not met, and R-12 shows a complete list can itself be wrong.
- **12,294 words (fact):** [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6c43b7b1388c772762e2242a69ab929219b6703f/STATE.md) at [`6c43b7b1`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6c43b7b1388c772762e2242a69ab929219b6703f) has 12,733 words (`wc -w`). 12,294 is the inventory's figure, measured on an earlier [`STATE.md`](../../STATE.md).
- **G (fact):** section 1 lists 3 overruns where [`STATE.md`](../../STATE.md) shows 5. The other two are the corrections, 28.1 against 10 to 18, and OMX-b, 28.0 against 10 to 18.

**Fix:** name each number's script, use 72% (or give both measures with their definitions), and complete G.

### RM-18 (minor). Section 1's citations, and "G worked"

**Evidence (facts):**
- **A's citations.** A cites [`decisions-in-force.tsv`](../../decisions-in-force.tsv), which holds one-line notes, not the decisions' text or their questions ([`founder-decisions.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/founder-decisions.tsv?plain=1#L36), lines 36 and 42). Lifecycle row 34 is product line engineering, not "the evidence is the reference".
- **Rows with no evidence.** D cites nothing; its evidence is lifecycle row 6 and F5. F's evidence (step 7's sheet, readers' notes) can't be traced from what the assessment cites.
- **"G worked".** The overruns continued after the estimates were changed to count requests ([`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/f4a6c5e7e83cc42d21b4da25247603266a3b9f8a/STATE.md?plain=1#L110) line 110). Nothing calibrates estimates against measured ratios (reference-class forecasting).

**Fix:** cite the decisions' rows and the notes the failures rest on. State G as "detected, not prevented", and give mechanism 8 a calibration rule.

### RM-19 (minor). Missing failure: a fix's check narrowed the evidence beyond its rule

**Evidence:**
- **The check (fact).** [`inspection-RS1-taken.tsv`](inspection-RS1-taken.tsv), RS1-4 (re-check): "A place read must be a file … of an evidence repository, or a key; this repository's files fail."
- **The governing rules (fact).** [`CLAUDE.md`](../../CLAUDE.md) counts [`evidence/`](../../evidence) as evidence. Lifecycle row 15 retires [`evidence/`](../../evidence) citations only "where a home repository holds the source".
- **The conflict (a reading).** The check refuses what the governing files admit, and no mechanism tests a check against the rule it enforces.

**Fix:** each refusal a check makes cites the governing rule it enforces. A refusal with no source is a ruling, listed for the founder's veto. Mechanism 5's scope includes checks and tools, with tests that must fail, written by an agent who made none of the check (observed-sh's independent test author).

### RM-20 (minor). Invention and machinery

**Evidence and fix:**
- **(a) Parallel registers.** The needs register (with no home), the work register and the findings register would stand beside files that already exist:
  - [`studies/class-model/discovery.tsv`](discovery.tsv) already tracks "a review's missed finding", checked by `check_discovery` ([`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/ed352953e56ab2858ea4d42bc5a4088256047f5d/PLAN.md?plain=1#L65) line 65);
  - 5 `*-taken.tsv` files;
  - [`retractions.tsv`](../../retractions.tsv), [`decisions-in-force.tsv`](../../decisions-in-force.tsv) and the inventory.

  These are the parallel artifacts that section 9's configuration management names as a risk. Fix: name the existing file that becomes each register, and migrate the others into it in the same change.
- **(b) Formats of this work's own.** "Every number names its script" and the "under change" mark placed by hand are this work's formats. The established forms are generated content (lifecycle row 10's header for generated files) and status accounting (RM-7).
- **(c) Mechanism 8 has no test,** though section 2 says each has one. It is a role, not a mechanism.
- **(d) The removal rule is backwards.** "A test that never fails in two milestones is reviewed for removal" reads a preventive control's success as its uselessness. Review a control by its cost against the risk it treats (ISO 31000, monitoring and review).
- **(e) "Resume here" has no bound,** and it holds 1,017 words at this commit. Set one.
- **(f) The cold read** has no source. The established form is task-based usability testing of documentation, with outcomes set in advance.

## Re-check (27 December 2026, at [`c6b8d03b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/c6b8d03bac003c5251a110d2711a0e20991e1266))

**What I read:** [`reports/method-assessment.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c6b8d03bac003c5251a110d2711a0e20991e1266/reports/method-assessment.md) at [`c6b8d03b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/c6b8d03bac003c5251a110d2711a0e20991e1266), with this review. To test what it cites, I also read:
- [`ed123915`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/ed123915b86308d593ea86d758ffe23c64f43da5), its step 1;
- [`retractions.tsv`](../../retractions.tsv), the inventory, [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/639fad6df0cc517949fac6e22be95633c98799c3/STATE.md?plain=1#L66) line 66 and [`.github/workflows/checks.yml`](../../.github/workflows/checks.yml);
- [`founder-messages/2026-12-27-frame-method-and-memory.md`](../../founder-messages/2026-12-27-frame-method-and-memory.md), which its line 3 names.

The line numbers below are the assessment's at [`c6b8d03b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/c6b8d03bac003c5251a110d2711a0e20991e1266). 6 tool calls.

**The bar:**
- as written, the method would let one of its own section 1 failures happen again; or
- a mechanism's test would not block what it claims to.

### Each finding, and how it is taken

| Finding | How it is taken | The line that shows it, and what remains |
| --- | --- | --- |
| RM-1 | Taken | Lines 7–21 give the control in force and why it failed; line 23 gives the common cause |
| RM-2 | Taken in part | Line 9 corrects the diagnosis. Line 30 adds the inspected question, "neither" and the seeded sample with worked examples. Its test, "the question's record names its inspection and the sample", is a name (RC-1) |
| RM-3 | Taken | Line 29: the founder's input is examined, never traced as a specification |
| RM-4 | Taken in part | Line 29: "saved verbatim on arrival", but by hand, and the test sees only saved messages (RC-3) |
| RM-5 | Taken in part | Line 31 adds the table of rules; line 32 flags quantifiers. A rule marked a hypothesis can still be applied; a flag is not a failure; numbers are checked in governing files only (RC-4) |
| RM-6 | Taken in part | Line 33 computes the places from the terms, but the change's author names the terms (RC-5) |
| RM-7 | Taken | Lines 33 and 50. Verified at [`c6b8d03b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/c6b8d03bac003c5251a110d2711a0e20991e1266): [`PLAN.md`](../../PLAN.md):237 and [`method/domain_merge.py`](../../method/domain_merge.py):345 carry the mark |
| RM-8 | Taken in part | Line 34 adds the test of order, but the ranks are the coordinator's reading (RC-6) |
| RM-9 | Taken in part | Line 35. "An important review" is not defined; the brief gets the findings, not the message; the test is a name (RC-1, RC-2) |
| RM-10 | Taken in part | Line 36 makes the checks gate. The name tests remain (RC-1), and the hook's installation is not stated (RC-8) |
| RM-11 | Taken in part | Line 39 states the rule but gives it no test, though line 27 says each test blocks (RC-7) |
| RM-12 | Taken | Line 31: a status word fails with no passed check, and a finding taken "partly" names a queue item or an accepted risk |
| RM-13 | Taken | Lines 19 and 40. R-16 and R-17 are in [`retractions.tsv`](../../retractions.tsv). The "superseded by" column is proposed |
| RM-14 | Taken in part | Line 46 maps section 9. Not mapped: "[`STATE.md`](../../STATE.md) says where the work is", "every subject ends with a commit" and "every step can resume from the repository alone" ([`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/639fad6df0cc517949fac6e22be95633c98799c3/PLAN.md?plain=1#L495) lines 495–496) (RC-9); also the rules on the founder's messages (line 502) and how the plan changes (line 483) (minor) |
| RM-15 | Taken | Lines 48–53. Step 1 verified: [`ed123915`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/ed123915b86308d593ea86d758ffe23c64f43da5) touches all 38 records and 7 of the inventory's 8 GM rows. The 8th is [`reports/frame-reference-model.md`](../../reports/frame-reference-model.md), the proposal itself, rightly unmarked |
| RM-16 | Taken in part | Line 3 cites the message. No reader who made none of the assessment has compared the two, and no finding naming the message is recorded. This concerns the process of this change, so it is not blocking by the bar. It is worth doing before the go |
| RM-17 | Taken | Line 13 names the 81% as an instance of E; line 15 completes G; 12,294 is gone. New numbers with no source: "27.2 against 18 to 23" (line 15) and "all 1,960 rows" (line 9) (minor) |
| RM-18 | Taken in part | Line 9 cites [`founder-decisions.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/639fad6df0cc517949fac6e22be95633c98799c3/founder-decisions.tsv?plain=1#L36) lines 36 and 42; line 42 calibrates. D (line 12) and F (line 14) still cite nothing (minor) |
| RM-19 | Taken in part | Lines 20, 35 and 58. "A refusal with no source is a ruling listed for veto" is not taken (minor) |
| RM-20 | Taken in part | Lines 27, 31 and 57; mechanism 8 now has a test. [`studies/class-model/discovery.tsv`](discovery.tsv) is not merged into the findings register (line 31 names only the `*-taken.tsv` files), and the cold read has no source (minor). The bound on "Resume here" is dropped altogether (RC-9) |

### What still fails the bar

Line 23 diagnoses the common cause: "every control is run by the party whose work it checks, by hand". Measured against that diagnosis, three mechanisms leave their control with the coordinator (RC-2, RC-5, RC-6), and three tests are met by writing a name (RC-1).

**RC-1 (blocking; RM-2, RM-9 and RM-10 continued). Three tests are met by writing a name.**
- **The tests (fact):**
  - mechanism 1 (line 29): "a finding naming it";
  - mechanism 2 (line 30): "the question's record names its inspection and the sample";
  - mechanism 7 (line 35): "the change's commit names the review, the commit it reviewed, and the cold read's score".
- **What passes them (a reading):** a cold read that failed, since its score is recorded but never compared with a threshold; a change edited after its review; an inspection with no dispositions. The gate of line 36 blocks only what the test fails, so A, C and L can happen again with every test green.
- **Fix:** test the content.
  - The landed diff equals the reviewed commit, plus the fixes the review's findings took.
  - The cold read's score is at or above a threshold set before it runs.
  - The named inspection file exists, and each of its findings has a disposition in the findings register.

**RC-2 (blocking; new). No independent reader compares the examination with the message, so A's path is still open.**
- **Who examines (a reading).** In mechanism 1 the coordinator examines each message and writes the findings. Mechanism 7's brief names "the findings the change realizes" (line 35), not the message.
- **A's path.** Row 35 was the coordinator's framing of point 3. A finding that misframes a message would pass every test, as that one did.
- **Fix:** the reviewer of mechanism 7 is given, verbatim, every saved message the change's findings name. It judges whether each finding answers what the message is about: its intent, not its wording, which keeps line 29's rule. The test fails a finding not reviewed this way before work builds on it.

**RC-3 (blocking; RM-4 continued). Saving the founder's messages is still by hand.**
- **The rule (fact).** Line 29: "saved verbatim on arrival", with no means named. [`c6b8d03b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/c6b8d03bac003c5251a110d2711a0e20991e1266) has no hook (no `.claude/` and no hooks directory). The test fails only a message already saved.
- **What recurs.** H happens again exactly as line 16 describes it: a message not saved is never checked.
- **Fix:** a prompt hook (`UserPromptSubmit`) writes each message to [`founder-messages/`](../../founder-messages) verbatim, so saving is not the coordinator's act. The check then runs on what the hook saved.

**RC-4 (blocking; RM-5 continued). B and E can happen again past mechanisms 3 and 4.**
- **The rules (fact).** Line 31's test fails "a rule a brief applies that the table lacks". A rule that is in the table, marked a hypothesis, can still be applied, and B's rules would be entered exactly so.
- **Quantifiers (fact).** Line 32 "flags" "every", "all" and "none"; a flag is not a failure.
- **Where numbers are checked (fact).** Line 32 checks numbers only "in a governing file". R-14's numbers stood in briefs ([`DR-domain.md`](briefs/DR-domain.md), [`DR-domain-design.md`](briefs/DR-domain-design.md)) and the "81%" in a report.
- **Fix:**
  - the check fails a brief that applies a rule marked a hypothesis;
  - a flagged quantifier fails unless it has its script or is marked as a reading;
  - the scope is governing files, briefs and reports to the founder.

**RC-5 (blocking; RM-6 continued). The change's author names the terms the impact search uses.**
- **The mechanism (fact).** Line 33: "An open change names its rule's terms, ids and paths; a script finds every place they stand … an independent reader reads each."
- **What recurs (a reading).** The reader reads only what the script finds. A place where the rule stands in other words is missed by both. That is C's first failure, a list written by hand, one level up: [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/639fad6df0cc517949fac6e22be95633c98799c3/PLAN.md?plain=1#L237) line 237 wrote the rule as "witnesses by role" in a sentence that denies a "vote".
- **Fix:**
  - the independent reader writes or extends the terms, from the rule's own text and its retraction;
  - the script follows citations, so a file that cites a found file, id or function is found too, code included;
  - the search covers [`retractions.tsv`](../../retractions.tsv)'s replacements, so K's re-examination has a trigger.

**RC-6 (blocking; RM-8 continued). The risk ranks are the coordinator's reading, so D can happen again.**
- **The ranks (fact).** [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/639fad6df0cc517949fac6e22be95633c98799c3/STATE.md?plain=1#L66) line 66: "Each status is the coordinator's reading". The statuses are Red or Amber.
- **What recurs (a reading).** Line 34's test fails "an item ranked below one of lower risk", which never fires between two Ambers. D was F5 against F2, both Amber.
- **Fix:** rank by a measure in the measures file of mechanism 4, such as the rows, decisions or words on the agents' path that the risk exposes. Break ties by "a risk to what agents read goes first". Mechanism 7's reader reviews the ranks at each milestone.

**RC-7 (blocking; RM-11 continued). The absence rule has no test, so I can happen again.**
- **The rule (fact).** Line 39 states it, and line 27 says every test blocks, but nothing fails a "not held" with no recall, or an "absent" with neither a complete list nor a search past its threshold.
- **Fix:** add that check. It also fails a product gap whose absence has neither.

**RC-8 (blocking; new). The gate, as stated, doesn't reach where the work happens.**
- **Where the hook lives (a reading).** A pre-commit hook lives in each clone's `.git/hooks`. It is absent from a fresh session's clone, and `--no-verify` bypasses it.
- **Where the check applies (a reading).** A required check on the pull request guards merges into `main`, while agents commit to and read `capability-map`.
- **The workflow file (fact).** [`.github/workflows/checks.yml`](../../.github/workflows/checks.yml) still says "Merging doesn't wait on it". Line 36 doesn't say how any of this changes.
- **Fix:**
  - keep the hooks in a tracked directory, set `core.hooksPath` from a session-start hook or the environment's setup script, and forbid `--no-verify` in [`CLAUDE.md`](../../CLAUDE.md);
  - CI on every push fails a commit that fails a check;
  - each session starts by running the checks at HEAD, and does no other work while they fail.

**RC-9 (blocking; new). The rules for checkpoints and resuming are dropped.**
- **What is dropped (fact).** The first version's mechanism 6 had a bounded "Resume here" and "long work runs in parts, each ending at a committed, checked state". The rewrite drops it. Line 46 doesn't map section 9's "[`STATE.md`](../../STATE.md) says where the work is … committed at every checkpoint" or "every step can resume from the repository alone" ([`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/639fad6df0cc517949fac6e22be95633c98799c3/PLAN.md?plain=1#L495) lines 495–496).
- **Why it matters.** The founder's message names this risk (section 5, third point: parts "longer than your context"). With it unmapped, H's loss through the context can happen again.
- **Fix:** map these rules to mechanisms 3 and 6, with a test. "Resume here" stays within a set number of words and names one next step that is in the queue. The gate refuses a commit that breaks either.

### The verdict

**Not ready for the founder's decision, by this bar.** Of the 20 findings, 8 are taken, 12 are taken in part and none is left untaken. Nine defects still let a section 1 failure happen again, or leave a test that doesn't block what it claims to. All but one of them (RC-2, RC-5, RC-6) are each a sentence or two:
- tests on content in place of names (RC-1);
- the hook for saving (RC-3);
- the scope of the checks (RC-4);
- the absence check (RC-7);
- how the gate is installed (RC-8);
- the checkpoint rules mapped (RC-9).

RC-2, RC-5 and RC-6 each need a design choice: who reads the examination against the message, who writes the search terms, and what measure ranks the risks. Without them the method keeps its own diagnosed cause in three places.
