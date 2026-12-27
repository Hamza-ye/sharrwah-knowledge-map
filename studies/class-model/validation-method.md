# Validation of the method against the stakeholder's messages of 27 December 2026

**What was read, and nothing else:** at commit `c6b8d03b`, `founder-messages/2026-12-27-frame-method-and-memory.md` (cited **[F §n]**, by its sections) and `reports/method-assessment.md` (cited **[M §n]**, by its sections, its failure rows A to M and its mechanisms 1 to 8). No other file, report or review was read. The harness showed the repository's `CLAUDE.md` when the session started. Nothing in it was used. Every claim below quotes the line it rests on. Where a judgement goes beyond the quoted lines, it is marked *a reading*.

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
- "check my last draft, and what you said about it" and "mechanism comparison without maturity measurement will even make it worse" [F §3] are not routed anywhere the method shows. The message file says it is the basis of both "the frame (`reports/frame-reference-model.md`) and the method" [F, header], so these may be answered in the frame report, which this validation was not given. The method does not say which parts it leaves to that report (VM-5).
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
- Its own record shows marks failing: "`PLAN.md`'s 'witnesses by role' and `domain_merge.py` had no mark while `STATE.md` said the rule was marked" [M §1, C].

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
- "**Done** (`ed123915`)" and "the 38 briefs marked as not current" [M §4, 1] use status words with no passed check, which mechanism 3's test fails [M §2, 3].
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
