# Validation of the method against the stakeholder's messages of 27 December 2026

**What was read, and nothing else:** at commit [`c6b8d03b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/c6b8d03bac003c5251a110d2711a0e20991e1266), [`founder-messages/2026-12-27-frame-method-and-memory.md`](../../founder-messages/2026-12-27-frame-method-and-memory.md) (cited **[F §n]**, by its sections) and [`reports/method-assessment.md`](../../reports/method-assessment.md) (cited **[M §n]**, by its sections, its failure rows A to M and its mechanisms 1 to 8). No other file, report or review was read. The harness showed the repository's [`CLAUDE.md`](../../CLAUDE.md) when the session started. Nothing in it was used. Every claim below quotes the line it rests on. Where a judgement goes beyond the quoted lines, it is marked *a reading*.

**Verdict:** not yet. Moving checks out of the checked party's hands, into blocking tests and independent readers, is the right kind of change. But the method misses the stakeholder's own account of why they have had to guard the work. It keeps stale documents in place with marks. It leaves discussion and work in progress in one session's memory, and it adds controls without retiring any. 8 blocking, 3 minor.

---

## Question 1. Would it stop the stakeholder from having to be the guard, by their own account of why they have had to be?

**Partly.** Their own account gives three causes:
- what they say is absorbed by what already exists: "what's there kept what's there like the remark never been said" [F §2];
- the process and the existing documents pull everything back: "because of the fucking process and the docs that already there ... whatever we discuss, is getting framed back to not what should be done, or some issue i do not know about" [F §2];
- they cannot follow the work: "most of the times i can't follow the work, i trust your findings" and "i am bad at framing what is not going well" [F §6].

The method names a different cause: "the common cause is that every control is run by the party whose work it checks, by hand, after the fact" [M §1]. Its fixes follow that cause. Independent review (mechanism 7) and blocking gates (mechanism 8) are real changes in kind, and failure A admits the vote failure the stakeholder raised ("The count of platforms survived the founder's note against 'equal voting'" [M §1, A]).

But the stakeholder's first two causes are not in the diagnosis, and mechanism 1 keeps the step through which remarks were absorbed (VM-1). The documents that "already there" stay with marks (VM-2). And the method never says what the stakeholder's role becomes, or how they learn that something is going wrong without feeling it first (VM-8).

## Question 2. Does it keep findings and discussion from being lost when the work outruns one session's memory?

**Findings, mostly yes. Discussion and work in progress, no.**
- The stakeholder's messages are saved: "Every message is saved verbatim on arrival" [M §2, 1].
- Findings get one register: "each finding, from any review, reader or the founder's input, with its disposition" [M §2, 3].
- Commits are gated: "The checks run as a pre-commit hook that blocks" [M §2, 8].

The stakeholder asked about more than findings: "this fucking risk of not tracking all what we discussed about, and the findings into a coherent work that reach healthy spots one after another" [F §5]. The method keeps only the stakeholder's side of the discussion. Three things go unrecorded:
- the team's own commitments ("whatever you think you gonna change, you difenitly gonna forget about it" [F §2]);
- what the team said ("what you said about it" [F §3]);
- what was agreed ("we agreed on many things including the cleanup" [F §5]).

Nothing says how a session that runs out of context hands its state to the next one. Its "own risks" do not list context loss [M §5]. The context-engineering source is listed [M §6] but no mechanism uses it. That is VM-4. Also, the test's unit is the whole message, so parts of a message can drop silently (VM-5).

## Question 3. Does it treat the stakeholder's notes as section 6 asks, or does it still take their wording as a specification anywhere?

**For new input, yes. For notes already built into the work, it says nothing.**

Mechanism 1 matches section 6:
- "The founder's input is examined, never traced as a specification" and "The findings of that examination, measured and reviewed, drive the work" [M §2, 1] answer "genuine findings are framed, and that what should drive the work" [F §6].
- "A message that things are not going well is a problem report, investigated to its root cause" [M §2, 1] answers "i am bad at framing what is not going well" [F §6].

In the method's text I found no rule taken from a founder phrase. The one quoted phrase has no source (see VM-6).

But section 6 is mostly about the old notes: "most of old notes were raw, and are stale themselves, and many of them might be the results of discovery of failures, and wrong framing how to solve it" [F §6]. The method only looks forward ("on arrival"). Its own failure A shows notes becoming rows that steered the work ("row 35 ... then row 41 ... four inspections then hardened it" [M §1, A]). Yet no step re-examines what was built on old notes, and "what do you think?" [F §6] gets no direct answer (VM-7).

## Question 4. Is it the "same smell": more rules and documents, rather than fewer that work?

**Yes, in these places:**
- It claims replacement: "eight mechanisms replace section 9's rules and the inspections' scattered taken files" [M §5]. The mapping retires nothing. It says "Each rule of section 9 goes to a mechanism, or out with its risk reassigned" [M §3], and then every rule goes to a mechanism or "stays" [M §3]. "The risk register stays" [M §3]. "And the stop rule stays" [M §2]. "Two rules sharpen ones in force" [M §2].
- It adds new artifacts:
  - a findings register and a rules table [M §2, 3];
  - "a measures file" [M §2, 4];
  - a hook and "a required check on the pull request" [M §2, 8];
  - a new column in the retraction register [M §2].
- It claims "each has one test" [M §5], but mechanism 3's test has three conditions [M §2, 3].
- Stale documents get more text (marks) rather than less: "The marks are written from that list" [M §2, 5] (VM-2).
- Some checks police words: "flags 'every', 'all' and 'none'" [M §2, 4], and fails "a status word ('done', 'in place', 'marked')" [M §2, 3] (VM-11).
- The only removal clause has no measure: "a control whose cost outweighs its risk, measured at a milestone, is removed" [M §5].

The one real reduction is that the `*-taken.tsv` files "become one findings register" [M §2, 3]. That is VM-6.

## Question 5. Is anything they asked for left unanswered?

**Yes:**
- The assessment of whether housekeeping goes first [F §4] is asserted, not assessed (VM-3).
- "established agentic work" [F §5]: no mechanism applies it, and the context risk has no mechanism (VM-4).
- "check my last draft, and what you said about it" and "mechanism comparison without maturity measurement will even make it worse" [F §3] are not routed anywhere the method shows. The message file says it is the basis of both "the frame ([`reports/frame-reference-model.md`](../../reports/frame-reference-model.md)) and the method" [F, header], so these may be answered in the frame report, which this validation was not given. The method does not say which parts it leaves to that report (VM-5).
- "what do you think?" about the notes [F §6] (VM-7).
- "how it manages risks in itself" [F §5] is answered in [M §5], but without context loss (VM-4) and without the method itself turning into the smell, beyond one control that has no measure (VM-6).

"you couldn't realize that it should come first" [F §5] is answered as a cause: "Work ran in the plan's order, not the risk's" [M §1, D].

---

## Findings

### VM-1 (blocking): the diagnosis leaves out the stakeholder's own cause, and mechanism 1 keeps the path it ran through

**Rests on:**
- The stakeholder: "what's there kept what's there like the remark never been said" and "because of the fucking process and the docs that already there ... is getting framed back to not what should be done" [F §2].
- The method's cause: "every control is run by the party whose work it checks, by hand, after the fact" [M §1].
- Mechanism 1 examines each message for "what already addresses it, what it conflicts with" [M §2, 1], with no check that an "already addressed" or "conflicts" disposition is true.
- The record shows a remark absorbed exactly this way: "a 'yes' to a question that offered only two ways of counting" [M §1, A].

*A reading:* an independent reader who checks a change against the existing frame still frames the remark back to that frame. Independence alone does not stop absorption.

**Fix:**
- Add the stakeholder's cause as a failure row: new input absorbed by the existing frame and documents.
- In mechanism 1, an "already addressed" or "conflicts with" disposition stands only when a reader who wrote none of the existing text confirms, by quoting it, that the existing text meets the intent of the message.
- Existing text carries no weight just for being there.

### VM-2 (blocking): stale documents are marked, not removed from where agents read

**Rests on:**
- The stakeholder: "to be fixed, or go away" [F §3], and "the docs that already there" as a reason for resets [F §2].
- The method: "The marks are written from that list" [M §2, 5]. "Done" is "the 38 briefs marked as not current, the 7 GM materials marked under change" [M §4, 1].
- Its own record shows marks failing: "[`PLAN.md`](../../PLAN.md)'s 'witnesses by role' and [`domain_merge.py`](../../method/domain_merge.py) had no mark while [`STATE.md`](../../STATE.md) said the rule was marked" [M §1, C].

*A reading:* a document marked "not current" still sits where agents read it, and still costs them context.

**Fix:**
- A document that is not current leaves the working tree and stays reachable at a pinned commit.
- A mark is allowed only for a document under active change, with a stated expiry.
- The impact check fails any non-current document that is still on the path.

### VM-3 (blocking): the housekeeping question is answered by assertion, and the order breaks mechanism 6

**Rests on:**
- The stakeholder: "assess wither we take the housekeeping of all documents on agent's path earlier" [F §4], and "you couldn't realize that it should come first" [F §5].
- Mechanism 6: "Each item states the risk it removes, with its measure" [M §2, 6].
- None of the four steps in [M §4] states a risk with a measure. Step 2's reason, "they stop the rest from being lost or landing unchecked", is not a measure.
- Step 2 ("The gate and the registers") comes before step 3 ("The frame change, with the agents' path made clean") [M §4], while "the old frame [stands] in all three governing files and 7 briefs" [M §1, C].
- Step 2 includes "The design's rules become one table" [M §2, 3], which is work that reads the old frame.

**Fix:**
- Give each step its risk and its measure.
- Either clean the path before the registers are built, or show by measure why not.
- If the registers come first, brief their work so that it does not read the old frame's governing text as current.

### VM-4 (blocking): no mechanism keeps discussion and work in progress across sessions

**Rests on:**
- The stakeholder: "some of its part might get longer than your context ... not tracking all what we discussed about, and the findings into a coherent work that reach healthy spots one after another" [F §5]; "whatever you think you gonna change, you difenitly gonna forget about it" [F §2]; "what you said about it" [F §3].
- The method saves only the stakeholder's side ("Every message is saved verbatim" [M §2, 1]).
- Its own risks list "Machinery", "A check that is wrong", and "The founder's input lost in examination" [M §5], but not context loss.
- "Effective context engineering for AI agents" is listed [M §6] and cited by no mechanism.
- "in parts, each ending checked" applies only to step 4 [M §4], yet failure G shows steps far over their estimates ("part 1 (10.0 million against 8)" [M §1, G]).

**Fix:** add a continuity mechanism that applies the cited agentic practice:
- Each commitment the team makes in a reply ("we will change X") is registered like a finding, with its queue item.
- Any step that can outrun one context is cut into parts. Each part ends in a committed, checked state, with its findings registered. That state is the "healthy spot".
- Each session starts from one short resume record generated from the registers, and ends by updating it.
- *Test:* a session's closing commit without an updated resume record fails.

### VM-5 (blocking): the method does not show mechanism 1 applied to the message it answers, and its test lets parts drop

**Rests on:**
- Mechanism 1: "Each is examined: where it belongs, the practice that frames it, what already addresses it, what it conflicts with" [M §2, 1].
- The method cites only "section 6" of the message [M, header].
- The test is "a check fails a saved message with no finding naming it" [M §2, 1], so a message of six sections passes with one finding.
- No home is shown for "check my last draft, and what you said about it", "mechanism comparison without maturity measurement will even make it worse" [F §3], or "established agentic work" [F §5].

**Fix:**
- Add a table: each point of the 27 December message, where it is answered (this method, the frame report, or the queue), and its finding.
- Make the test's unit the point, not the file. The examination lists the points, a reader who did not write the list checks that it covers the message, and the check fails any listed point that has no disposition.

### VM-6 (blocking): it adds controls and retires none, against "the work should not become another version of same smell" [F §5]

**Rests on:**
- "Each rule of section 9 goes to a mechanism, or out with its risk reassigned" [M §3], yet none goes out.
- "The risk register stays", "the stop rule stays", "Two rules sharpen ones in force" [M §2, §3].
- New registers, a measures file, a hook and a required check [M §2, 3, 4, 8].
- The removal clause has no measure: "a control whose cost outweighs its risk, measured at a milestone, is removed" [M §5].
- "each has one test" [M §5] is not true of mechanism 3 [M §2, 3].
- The risk is named only by a quote with no source: "too many rules scattered everywhere means no rules" [M §5].

**Fix:**
- For each mechanism, list the prose rules and documents it retires, and retire them in the same change.
- A rule enforced by a blocking test keeps one line that points to its test.
- State the before and after counts of rules, governing documents and words an agent must read before working.
- Name the measure behind the removal clause.
- Give the quote's source.

### VM-7 (blocking): the old notes, and what was built on them, are not re-examined; "what do you think?" is not answered

**Rests on:**
- The stakeholder: "most of old notes were raw, and are stale themselves ... wrong framing how to solve it", "notes that their framing might not address the intent, or would steer agent to a risk", and "what do you think?" [F §6].
- The method looks forward only ("on arrival" [M §2, 1]).
- Its own record shows old notes turning into rows that were then hardened ("row 35 ... then row 41 ... four inspections then hardened it" [M §1, A]).
- No step in [M §4] re-examines them, and the method does not say whether mechanism 1's check runs on messages saved earlier.

**Fix:**
- Answer the question in one plain sentence.
- Add a step before the frame change: every decision, rule or brief that rests on an earlier note is examined under mechanism 1 (intent, the practice that frames it, the evidence), then kept, restated or retired.

### VM-8 (blocking): the stakeholder's role after the change is unstated, and the report is in identifiers they say they cannot follow

**Rests on:**
- The stakeholder: "how ... i should frame this without me being the guard" [F §5]; "most of the times i can't follow the work" and "i am bad at framing what is not going well" [F §6].
- The method is "For the founder's go" [M, header], but is written in internal identifiers ("DR2-4, DR3-3, DR3-6, RS1-2", "RM-1 to RM-20", "R-4, R-8", "item 1e", "RF-24" [M §1]).
- Its only roles for the stakeholder are "the founder's go on a frame change (stays)" [M §3] and messages treated as problem reports [M §2, 1]. Detection still waits for the stakeholder to feel that something is wrong.

**Fix:** add a short section, in plain words and without identifiers. It says:
- what the stakeholder still does (decisions, the go, any message in any form);
- what no longer needs their watch, with each named failure and the test or reader that now catches it;
- what they will see at each checked point: a short report of what changed, what was found and what is open.

Mechanism 7's question "whether the frame serves the need" [M §2, 7] goes to the stakeholder whenever the answer is no, so detection no longer waits on them.

### VM-9 (minor): the method fails its own checks and skips its own sample-first lesson

**Rests on:**
- "**Done** ([`ed123915`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/ed123915b86308d593ea86d758ffe23c64f43da5))" and "the 38 briefs marked as not current" [M §4, 1] use status words with no passed check, which mechanism 3's test fails [M §2, 3].
- "The rule ran on all 1,960 rows" [M §1, A] is a number and an "all" with no script named [M §2, 4].
- Mechanism 2 requires that "A rule the answer creates runs first on a seeded sample" [M §2, 2], but the gate is to block commits [M §2, 8] with no sample run of the checks planned [M §4, 2].

**Fix:**
- Apply mechanisms 3 and 4 to this report before the go.
- Run each new check on the current tree, and show what it would fail, before it blocks.

### VM-10 (minor): who decides that a review is "important" is still the checked party

**Rests on:** "An important review's brief names the findings ... its scope is inspected by another agent" [M §2, 7]. Nothing says who decides that a review is important, so it falls to the coordinator, the party the cause names ("run by the party whose work it checks" [M §1]).

**Fix:** list the kinds of change that require the review, for example a frame change, a governing file, a register's schema, or a rule.

### VM-11 (minor): the word checks measure wording, not claims

**Rests on:** "flags 'every', 'all' and 'none' in a claim with no script behind it" [M §2, 4], and fails "a status word ('done', 'in place', 'marked') with no passed check" [M §2, 3].

*A reading:* an agent passes these checks by rewording ("each", "complete"), and that is the steering the method itself warns of: "A check that is wrong steers as hard as a stale rule" [M §5].

**Fix:** tie the checks to the kind of claim, as the method already does for numbers (mechanism 4) and absences ("An absence carries its search's recall" [M §2]), and drop the word lists.

---

## Re-check of the fourth version ([`95649b9a`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/95649b9abf43669a36d54b511638d2b1c4c37062))

**What was read:** at [`95649b9a`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/95649b9abf43669a36d54b511638d2b1c4c37062), [`reports/method-assessment.md`](../../reports/method-assessment.md), the fourth version (cited **[A4 §n]**); the founder's messages, unchanged since [`c6b8d03b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/c6b8d03bac003c5251a110d2711a0e20991e1266) (**[F §n]**); this report, in which line 174's "restated" became "restated"; and [`reports/frame-reference-model.md`](../../reports/frame-reference-model.md), only for the rows of [A4 §6] that say a point is answered there (**[FR §n]**). [`python3 -I method/method_measures.py`](../../method/method_measures.py) was run from the worktree (**[script]**). No other file was read.

**Two files changed in the worktree while this re-check ran.** Neither change was committed, and this re-check made neither:
- [`method/method_measures.py`](../../method/method_measures.py) gained three measures of citations and changes none of the existing ones.
- The founder's messages file gained 10 lines. They were not read: this re-check works from that file as it stands at [`95649b9a`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/95649b9abf43669a36d54b511638d2b1c4c37062).

To be sure of the values, the script as committed at [`95649b9a`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/95649b9abf43669a36d54b511638d2b1c4c37062) was also run on the same data, and it gives the same 17 values.

**Verdict:** much closer, not yet. VM-1, VM-2, VM-4, VM-10 and VM-11 are taken, and VM-3 and VM-5 to VM-9 are taken in part. The fourth version brings four new blocking findings:
- a remark the founder repeats can still be absorbed (VM-13);
- section 0 says "now" of controls that are not yet built (VM-14);
- the additions land before the retirements (VM-15);
- the split into 16 points fails its second reading (VM-12).

### The measures

All 17 values the report quotes match the script's output:
- domain_rows 1960; path_documents 81;
- not_current_documents 45, not_current_words 136091, not_current_present 45;
- first_read_words 25292, plan_words 22587, plan_s9_words 900, plan_s9_lines 26;
- to_rewrite 15, to_check 20;
- old_frame_hits_CLAUDE 2, old_frame_hits_PLAN 13;
- taken_files 5; rows_in_force 38, rows_in_force_on_a_message 15.

The script also prints `resume_here_words: 824`, which the report doesn't quote.

What this re-check did not verify:
- The script's inputs.
- Whether its row numbering matches [`decisions-in-force.tsv`](../../decisions-in-force.tsv).
- One gap between label and code: `rows_in_force` tests `d["standing"].startswith("in")`, but its label says "whose standing is 'in force'". The two agree only if no other standing begins with "in".

### 1. VM-1 to VM-11

**VM-1: taken.**
- Failure N adds the stakeholder's cause: "existing text is presumed to stand. Independence alone does not fix this" [A4 §1, N].
- Mechanism 1: "An 'already addressed' or 'conflicts with' disposition stands only when a reader who wrote none of the existing text quotes that text and says how it meets the point's intent" [A4 §2, 1].
- *Remains (minor):* the test names only "an 'already addressed' with no independent quote" [A4 §2, 1], so a "conflicts with" disposition is not tested.
- On re-check, the fix I proposed is not enough for a remark the founder repeats: see VM-13.

**VM-2: taken.**
- "A document no longer current leaves the working tree and stays reachable at a commit [`HISTORY.md`](../../HISTORY.md) pins", and "A mark is allowed only inside an open change, and names the queue item that ends it" [A4 §2, 5].
- It is not done yet: "not_current_present: 45 (of those, still in the working tree)" [script]. That is step 1 [A4 §4, 1].
- *Remains:* the frame report disagrees (VM-18).

**VM-3: taken in part.**
- Taken: housekeeping now comes first ("1. **What is no longer current leaves the agents' path.**" [A4 §4]), and "The rules table moved from the registers into step 4, so nothing is built from the old frame's governing text" [A4 §4].
- *Remains (minor):*
  - **The order can't be tested by its own rule.** Mechanism 6 defines exposure as "how many rows or decisions the risk reaches ... times its measured error rate" [A4 §2, 6]. Step 1's measure is "every agent whose brief or search opens these folders", and step 3 gives none [A4 §4]. So the test "an item ranked below one of lower exposure" can't be run on this order.
  - **The "widest reach" claim is wrong.** "Step 1 removes the widest stale reach" [A4 §4], yet step 4's own risk is "the old frame where every agent reads: 2 of its terms in [`CLAUDE.md`](../../CLAUDE.md), which every agent loads" [A4 §4, 4], which is wider.
  - **Old dispositions migrate unexamined.** Step 3's register "is built from dispositions already recorded" [A4 §4, 3]. Those include the dispositions of the "Four inspections [that] then hardened it (DR2-4, DR3-3, DR3-6, RS1-2)" [A4 §1, A], and nothing marks them to be examined again in step 4.
- *Fix:*
  - Each migrated disposition carries the frame it was made under, and those that rest on the old frame are reopened in step 4.
  - State the exposures as numbers, or stop calling this order measured.

**VM-4: taken.**
- Mechanism 9 covers both sides of the conversation, commitments, long steps and the starting page: "Both sides are saved as they happen", "Commitments are registered", "Long steps are cut into parts", "'Resume here' is generated ... within 1,500 words" [A4 §2, 9].
- The source is now applied: "(structured notes outside the context, compaction, context loaded just in time: mechanism 9)" [A4 §7].
- *Remains (minor):*
  - "A step that can outrun one context" [A4 §2, 9] has no threshold and no test.
  - Commitments made before the hook existed are not recovered: the register is built "from dispositions already recorded" [A4 §4, 3].
  - The hooks themselves: see VM-17.

**VM-5: taken in part.**
- Taken: "Each message is split into its points. A reader who did not split it checks that the points cover the message" [A4 §2, 1], and section 6 gives the split.
- *Remains:* as the second reader, I find that the split doesn't cover the messages (VM-12).

**VM-6: taken in part.**
- Taken: there is a retirements table, and the counts have bounds: "25,292 words [first_read_words], down to at most 4,000" and "The change is not done while a count after it is past its bound" [A4 §3].
- The word lists are gone, and the quote now has its source: "(the founder, 26 December, as [`STATE.md`](../../STATE.md) quotes it)" [A4 §5].
- *Remains:* the retirements are made after the additions (VM-15); the hooks are undercounted (VM-17); and the removal rule reaches only controls that refuse (VM-19).

**VM-7: taken in part.**
- Taken: "**Your question, 'what do you think?'** Yes." [A4 §0], and "the 15 rows in force that rest on an earlier message are examined under mechanism 1, and kept, restated or retired" [A4 §4, 4].
- *Remains:* the measure counts rows that *cite a file*, "rows of [founder-decisions.tsv](../../founder-decisions.tsv) that cite a file in founder-messages/" [script], not rows that rest on a note.
  - A row resting on a remark that was never saved goes unexamined: "the remark of 26 December was never saved verbatim" [A4 §4, 3].
  - Section 0 promises more than the measure covers: "Your older notes, and the rules built on them ... each is examined" [A4 §0].
- *Fix:* a reader independent of the coordinator lists the rows and rules that rest on the founder's words, saved or not.
- See also VM-16.

**VM-8: taken in part.**
- Taken: section 0 exists and carries no internal identifiers. It says "What you still do", "What no longer needs your watch", and "What you see at each checked point: one short report" [A4 §0]. And "A 'no' goes to the founder" [A4 §2, 7].
- *Remains:* section 0 states, as present, controls that are not yet in place (VM-14).

**VM-9: taken in part.**
- Taken: the measures script exists, and its values match (above). "Each check runs first in report mode on the current tree" [A4 §2, 8].
- *Remains (minor):*
  - The report says "Each number is computed by [`method/method_measures.py`](../../method/method_measures.py)" [MQ4, header], and mechanism 4 says "A number in ... a report is computed by a script and quoted by name. This report is the first" [A4 §2, 4]. Yet these numbers are not from the script:
    - "Four inspections" [A4 §1, A];
    - "two in the step 7 sheet" [A4 §1, F; §4, 2];
    - "part 1 (10.0 million against 8), part 2 (11.8 against 10.5) ..." [A4 §1, G];
    - "6 of 27 and 5 of 20" [A4 §1, I];
    - "measured once on 27 December" [A4 §4, 2].
  - "81 documents on the agents' path [path_documents] held the old frame" [A4 §1, C] claims more than its measure, which counts "rows of [reports/agent-path-inventory.tsv](../../reports/agent-path-inventory.tsv)" [script]. The inventory's own groups add up to 80 (45 not current, 15 to rewrite, 20 to check), and no measure says which documents hold the old frame.
- *Fix:* compute those numbers with the script, or narrow the claim.

**VM-10: taken.** "The list is fixed here, not chosen by the coordinator" [A4 §2, 7].

**VM-11: taken.**
- "There is no word list" [A4 §2, 4].
- "A status ('done', 'in place') is a field of a register, set only with the check that passed it" [A4 §2, 3].

### 2. The split into 16 points, read a second time

**It does not cover the messages.** Five points are dropped, six are merged or misstated, and three rows marked "Taken" are answered only in part.

**Dropped:**
- **D1:** "or on some regions meets those" [F §2], that is, Shopify meeting a need in some markets. No row takes it. The frame's two fields, "the layer" and "the degree" [FR §2.2], don't say how a need that Shopify meets only in some markets is fitted. For a regional product, that is a central case.
- **D2:** "or some issue i do not know about" [F §2]. Row 4 takes only the forgetting.
- **D3:** "whatever problem frame that is validated to settle sharrwah for the model that can even be easy to analyse and grow" [F §3]. Row 8 takes "a valid frame", but nothing in the frame report claims or tests that the model is easy to analyse and to grow.
- **D4:** "and we turn to do this discussion again" [F §5], that is, the same discussion coming back. No row takes it (see VM-13).
- **D5:** "i make a note that might possibly already addressed, or that is narrow" [F §6]. A narrow note is to be read for the wider problem it is one case of. Rows 15 and 16 don't take "narrow".

**Merged or misstated:**
- **MQ1, row 2:** it quotes "maturity to accommodate". The founder wrote "the model as a whole have the ability to accommodate it through its maturity of how to fit wide range of needs" [F §2].
- **MQ2, row 3:** it routes the vote only to the method. The substance is answered in the frame report ("never a vote: no count of platforms decides it" [FR §2.4]), and the row should name both.
- **MQ3, row 4:** it folds the cause the founder gives, "because of the fucking process and the docs that already there" [F §2], into "forget". Its answer, mechanism 9, doesn't reach the documents: step 1 and mechanism 5 do.
- **MQ4, row 11:** it folds "how it manages risks in itself" [F §5] into "same smell". Section 5 answers it, but it is a point of its own.
- **MQ5, row 14:** it leaves out "along with what you suggested" [F §5]. Nothing says which of the team's earlier suggestions are carried or dropped, and commitments are registered only from now on.
- **MQ6, row 1:** it states only the question. §1 also gives the cause ("they spent too much time reading other platforms") and a claim ("it turns out to be yes, definitely, and it can go further"). The frame report implies an answer to "was that decision wrong?" (row 49: "its first clause restated" [FR §3]) but never gives it, so row 1 should give it in one sentence.

**Rows marked "Taken" that are answered only in part:**
- **R1, row 6** says "Needs are compared, not mechanisms." But the frame still hands architecture comparisons of mechanisms with no measure of maturity:
  - "the other platforms' placements are read and recorded beside it, for architecture to decide" [FR §2.7];
  - "otherwise it is a design alternative for architecture" [FR §2.4];
  - and both stand next to "No measure of a platform's maturity is claimed" [FR §2.6].

  So the warning "mechanism comparison without maturity measurement will even make it worse" [F §3] goes unanswered for architecture's later work.
- **R2, row 9** says "Section 4: first, as step 1." Only the 45 documents that are not current go first. The founder asked about "all documents on agent's path" and "the agreed on docs organization" [F §4]. The trim of the governing files and section 3's retirements wait until step 4 [A4 §4, 4] (see VM-15).
- **R3, row 7:** "not sure whether it still on our path or not" [F §3] is answered "the rest at step 4". That step "waits on the founder's go", so the founder would give the go before hearing whether their draft is still on the path.

### 3. New findings

**VM-12 (blocking): the split fails its second reading.**
- *Rests on:* D1 to D5, MQ1 to MQ6 and R1 to R3 above. By mechanism 1's own test, "a point with no disposition" fails, so D1 to D5 would fail it.
- *Fix:* add D1 to D5 as points, correct MQ1 to MQ6, and change R1 to R3 to "in part", saying what remains. A reader who did not split the messages then checks the split again.

**VM-13 (blocking): a remark the founder repeats can still be absorbed.**
- *Rests on:*
  - The stakeholder: "i think days ago, i've said that, and you were supposed to got it in the method" [F §2], and "we turn to do this discussion again" [F §5].
  - Mechanism 1 checks existing text against "the point's intent" [A4 §2, 1].
  - *A reading:* the vote met the wording of 12 December, "rather than assuming equal voting", because "It was built as a vote by role" [FR §1], and a vote by role is not an equal vote. A reader quoting the rule on roles could have found the remark "already addressed". What showed it was not addressed was the founder saying it again.
  - Nothing in v4 matches a new point against earlier findings.
  - An "already addressed" disposition changes nothing, so it gets no review: mechanism 7 is required only "for a change to the frame, the method, a brief agents run from, or a check" [A4 §2, 7].
- *Fix:*
  - The findings register matches each new point against earlier findings.
  - A match reopens the earlier finding as a failure of its disposition: a problem report, investigated to its cause.
  - "Already addressed" is not available for a point the founder repeats.
  - The independent reader judges against the message itself, not against the splitter's statement of the point.

**VM-14 (blocking): section 0 says "now" of controls that are not in place.**
- *Rests on:*
  - Its table's heading is "What catches it now" [A4 §0]. But:
    - "Documents that are no longer current leave the folders agents read, and a test fails any that stays" stands against "not_current_present: 45" [script], and step 1's check runs "in report mode" [A4 §4, 1].
    - "The checks block the commit and the push" is step 2.
    - "Both sides of the conversation are saved as they happen" is step 3.
    - The guard against absorption comes at step 4 "(mechanisms 1, 5, 7)", which "waits on the founder's go" [A4 §4].
  - Section 4 doesn't say when mechanisms 1, 2, 4, 6 and 7 are built or start to block.
  - This reader says "i trust your findings" [F §6], so the present tense reads as done. That is failure J, "Status words asserted, not checked" [A4 §1], in plain words. It is also the pattern the stakeholder named: "continue exactly like nothing changed" [F §2].
- *Otherwise section 0 works for a reader who can't follow internal identifiers.* It has none. It names the failures in the founder's terms ("Your remark absorbed by what was already written (the platform vote, 12 to 27 December)"), and it says what they still do.
- *Fix:*
  - Each row of the table states the step from which it holds, and until then "as before".
  - Section 4 names the step at which each mechanism is built and its test starts to block.
  - The report at each checked point lists which rows hold, each with its passed check.

**VM-15 (blocking): the additions land before the retirements, and two rules that contradict each other stand in between.**
- *Rests on:*
  - "Each mechanism retires the prose it now enforces, in the same change" [A4 §3], against "section 3's retirements are made" in the step that "waits on the founder's go on the frame" [A4 §4, 4].
  - The gate blocks commits from step 2, while the prose it retires, "Merging doesn't wait on them" [A4 §3], stands until step 4.
  - Steps 1 to 3, which add the hooks, the register and the gate, "go ahead now" [A4 §4]. The trim of what is read first, the halving of section 9 and the retirements in [`CLAUDE.md`](../../CLAUDE.md) all wait on the go.
  - The retirements for mechanisms 8 and 9 are method, which is "the coordinator's job" [MQ4, header], so nothing requires them to wait.
  - If the go is slow, the work carries old and new rules together: the "same smell", by order though not by design.
- *Fix:*
  - Each retirement lands in the commit that lands its mechanism: mechanism 8's at step 2, mechanism 9's and the findings register's at step 3.
  - Step 4 keeps only the retirements of mechanism 1, mechanism 3's rules table and mechanism 5.
  - The counts are measured at every step.

**VM-16 (minor): the rules table accepts "its source" without checking that a founder source was examined.**
- *Rests on:* "Each rule has its measure or its source, or is marked a hypothesis", and the test fails only a rule "the table lacks, or one it marks a hypothesis" [A4 §2, 3]. A rule whose source is a founder message passes without any examination behind it, against "not my words taken unchecked" [F §3].
- *Fix:* a rule whose source is a founder message names the mechanism-1 finding that examined it, and the test fails one that doesn't.

**VM-17 (minor): the hooks are miscounted, and they would save prompts that are not the founder's.**
- *Rests on:*
  - The report lists "three hooks (commit, message, reply)" [A4 §3], but mechanism 8 also needs "a session-start hook" [A4 §2, 8].
  - Messages are saved "by a hook (`UserPromptSubmit`, into [`founder-messages/`](../../founder-messages))" [A4 §2, 1], and "the reply by a `Stop` hook, both in [`founder-messages/`](../../founder-messages)" [A4 §2, 9].
  - *A reading:* a prompt hook tracked in the repository fires in every session that loads it. A coordinator's brief to a session it starts, or a message from another session (as this re-check request arrived), would then be saved as the founder's, and the team's replies would sit among the founder's words.
- *Fix:* save only the coordinating session's human turns as the founder's, marked with their origin; keep the replies apart and marked as the team's; count the hooks as they are.

**VM-18 (minor): the two reports disagree on the GM materials.**
- *Rests on:* the frame report has them "marked for item 1b" [FR §4], while the method says "the 7 GM materials built on the agreement rule" leave the working tree [A4 §4, 1].
- *Fix:* make the two agree. Under mechanism 5, a mark needs an open change and the queue item that ends it.

**VM-19 (minor): the rule for removing a control reaches only controls that refuse.**
- *Rests on:* "A control that refused nothing over two milestones, or whose refusals were overturned more often than upheld, is proposed for removal" [A4 §3]. The costliest controls refuse nothing:
  - splitting each message and checking the split with a second reader;
  - a quote from an independent reader for each "already addressed";
  - cold reads;
  - sampling the replies at each milestone.

  They have no bound on their cost and no way out.
- *Fix:* every control reports its cost at each milestone. The milestone report proposes removing any control that costs more than the measured loss it prevents.

**Question 4, the "same smell": passes in design, not yet in order.** The design now retires named prose with bounded counts, removes the 45 documents, merges the 5 taken files into one and drops the word lists. But the order adds before it retires (VM-15), the hooks are undercounted (VM-17), and the controls that don't refuse have no way out (VM-19).
