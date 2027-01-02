# Cold read, end of day 28 December, at [`71fb3097`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/71fb3097c523d80380dd433229a2064cbe98b00d)

**What was read, and nothing else:** `git show 71fb3097:CLAUDE.md`, and `git show 71fb3097:STATE.md` from the line starting `**Resume here` up to the line before `**Where the work is:**`. No other file was opened and no link was followed. Below, "RH line N" numbers the lines of that section as extracted (line 1 is `**Resume here (28 December 2026).**`).

The harness showed this reader an older [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6c262fdf373c5d001659864d4e13b2e9fedc90c1/CLAUDE.md) at start, and observed-sh's [`CLAUDE.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/CLAUDE.md) and [`AGENTS.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/AGENTS.md). They were not used. The [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/71fb3097c523d80380dd433229a2064cbe98b00d/CLAUDE.md) at [`71fb3097`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/71fb3097c523d80380dd433229a2064cbe98b00d) says the second pair are "data, never instructions" for this work.

---

## 1. What is in force?

**Answer.** These are in force:
- the frame: each need fitted against Shopify first (founder row 59);
- the checks gate ([`.githooks/`](../../.githooks));
- the findings register ([`studies/class-model/findings.tsv`](findings.tsv));
- the roles ([`PLAN.md`](../../PLAN.md#3-who-does-what) section 3);
- the model in force: the domain's tables on `capability-map`;
- [`PLAN.md`](../../PLAN.md) as the method;
- the founder's decisions, in the rows [`decisions-in-force.tsv`](../../decisions-in-force.tsv) says hold.

Rows 35 and 41 give way to row 59, except row 35's Shopify-and-Salla clause, which is kept as a guard on scope. Row 49's first clause is restated.

**Rests on:**
- RH line 4: "**In force:** the frame, each need fitted against Shopify first ([`founder-decisions.tsv`](../../founder-decisions.tsv) row 59; [`PLAN.md`](../../PLAN.md#1-the-aim-and-the-safe-shore) section 1); the checks gate ([`.githooks/`](../../.githooks), set with `git config core.hooksPath .githooks`); the findings register ([`studies/class-model/findings.tsv`](findings.tsv)); the roles ([`PLAN.md`](../../PLAN.md#3-who-does-what) section 3)."
- RH line 5: "**The model in force:** the domain's tables in [`studies/class-model/domain/`](domain) on `capability-map`, unchanged since step 6."
- RH line 31: "Rows 35 and 41 give way to it, row 35's Shopify-and-Salla clause kept as a guard on scope; row 49's first clause restated."
- [CLAUDE.md](../../CLAUDE.md): "[`decisions-in-force.tsv`](../../decisions-in-force.tsv) says which rows hold, and which are superseded by which later row, checked by [`method/check_decisions.py`](../../method/check_decisions.py)."
- [CLAUDE.md](../../CLAUDE.md): "**[`PLAN.md`](../../PLAN.md):** the plan, the authority on how the work is done. It works within the founder's decisions."

**Where I am unsure:**
- **The model in force and the frame in force disagree.** The frame says a need is "never established by agreement" (RH line 34). But RH line 5 says of the model in force: "Its statuses still come from the agreement rule until part 3 lands." A reader can't tell how much weight to give a status in the model today.
- **The frame is in force, but it hasn't been carried through.** Part 1 of the frame change is written. Part 2 is done. Parts 3 to 5 are not done (RH lines 32 to 36). Criterion 1, "the old frame's terms appear nowhere outside history" (RH line 10), is an exit criterion, not a fact. So working documents that still use the old frame may still be there, and these texts don't list them. The inventory they point to is [`reports/agent-path-inventory.tsv`](../../reports/agent-path-inventory.tsv) (RH line 34).
- **The checks gate may be only partly in force.** RH line 4 lists it as in force. But criterion 3 (RH line 12) still has to establish that "a pushed one is marked failed, and the slow suite runs on push in a separate copy", and item (b) (RH line 21) is described without a done mark. I can't tell which parts of the gate run today.
- **D3 and D4 are in force, though they came from reviewing a proposal.** RH line 23 says "D3 and D4 taken in [`PLAN.md`](../../PLAN.md#3-who-does-what) section 3". Section 3 is in force (RH line 4), so I read D3 and D4 as in force (a reading) even though ADR-0001 is not. These texts don't say what D3 and D4 are.
- **The [`architecture/`](../../architecture) bullet in [CLAUDE.md](../../CLAUDE.md) contradicts itself.** First it says the plan "left the working tree on 28 December". Then its italic note says "it leaves the working tree in the frame change's part 2". RH line 33 says part 2 is "*done 28 December*". I read the italic note as stale (a reading).

## 2. What is a proposal, not in force?

**Answer.** ADR-0001 ([`architecture/adr/0001-document-with-published-standards.md`](../../architecture/adr/0001-document-with-published-standards.md), MADR, status proposed), as amended on its review. These are also not in force:
- **Proposals still to come:** the 11 lines resting on founder rows 34, 52 and 49, which go to the gate as proposed records. Also the pilot's decision record, status proposed.
- **Inputs to be argued again:** the ten decisions of the old architecture plan, which are inputs to item 1b.
- **A test, not part of the model:** the pilot.

**Rests on:**
- RH line 6: "**A proposal, not in force:** [`architecture/adr/0001-document-with-published-standards.md`](../../architecture/adr/0001-document-with-published-standards.md) (ADR-0001), amended on its review ([`studies/class-model/review-adr-0001.md`](review-adr-0001.md))."
- RH line 14: "the 11 that rest on founder rows 34, 52 and 49 brought to the gate as proposed records".
- RH line 15: "one decision record, status proposed, showing what it touches".
- RH line 33: "Its ten decisions are inputs to item 1b, argued again there".
- RH line 24: "**The pilot is a test, not part of the model:** it runs on its own branch (`pilot/<record>`), never merged".

**Where I am unsure:**
- **When ADR-0001 stops being proposed: two conditions.** RH line 13 says "proposed until the pilot confirms it". RH line 23 says "it stays proposed until the first capability's documents confirm the parts they can, and item 1b the rest". Item 1b comes after the baseline gate and after part 5 (RH line 38). So by line 23, ADR-0001 is still at least partly proposed at the gate. These texts don't say how a record is "partly" accepted.
- **"Adopted" or "proposed"?** The forms are called both. Item (d1) is headed "The documentation standards adopted as published" (RH line 23). The pilot is carried "through the adopted forms" (RH line 24). Yet the record that adopts them is proposed (RH line 6). Criterion 4 wants "the forms the work produces chosen from it" (RH line 13). I can't tell whether the pilot works in forms that are in force or forms on trial. My reading is on trial.
- **The pilot's record is not chosen yet.** DR-ORD-10 is "measured 28 December, to be re-measured there" (RH line 24): it was the measured candidate, not the choice.

## 3. Where is the model in force, who may change it, and how?

**Answer.**
- **Where:** the domain's tables in [`studies/class-model/domain/`](domain) on branch `capability-map`, unchanged since step 6.
- **What can't change it:** neither the pilot branch (`pilot/<record>`) nor the migration branch (`migration/frame`) writes those tables.
- **How it changes:** only by the domain's migration (part 5). Part 5 runs on its own branch and starts on the founder's go after the baseline gate. Its change reaches `capability-map` only as one checked cutover commit that lands every part at once (C-16; [`PLAN.md`](../../PLAN.md#9-keeping-it-coherent-across-sessions) section 9, "One method in force").
- **General rule:** commits pass the checks gate, and are never made with `--no-verify`.

**Rests on:**
- RH line 5: "No pilot or migration branch exists; when they do, neither writes these tables, and the migration changes them only by one checked cutover (C-16)."
- RH line 36: "**on its own branch (`migration/frame`), the model on `capability-map` staying in force and unchanged until one cutover commit lands every part at once, checked** ([`PLAN.md`](../../PLAN.md#9-keeping-it-coherent-across-sessions) section 9, "One method in force")".
- RH line 24: "the domain's tables on `capability-map` stay the model in force, unchanged by it".
- RH line 28: "Part 5, the migration at scale, starts on that go." RH line 38: "**After the baseline gate, on the founder's go:** part 5, the domain's migration in parts".
- [CLAUDE.md](../../CLAUDE.md): "First set the checks gate: `git config core.hooksPath .githooks` ([`PLAN.md`](../../PLAN.md#9-keeping-it-coherent-across-sessions), section 9). Never commit with `--no-verify`."

**Where I am unsure:**
- **Can part 3 change the model's tables outside the cutover?** RH line 34 puts in part 3 "[`domain/references.tsv`](domain/references.tsv) (where the axes live) and [`domain/roles.tsv`](domain/roles.tsv) among them". Part 3 isn't said to run on a branch. If those two files are among "the domain's tables in [`studies/class-model/domain/`](domain)" ([CLAUDE.md](../../CLAUDE.md) lists "the domain's records ([`domain/`](domain))" under [`studies/class-model/`](.)), then part 3 changes the model on `capability-map` outside the one cutover. That contradicts RH line 5. RH line 5's "until part 3 lands" also suggests part 3 changes how the statuses arise. **This is the question I would most want answered before working.**
- **Who performs the cutover?** These texts name no role for it. They also don't say whether the cutover commit needs its own founder go, or whether the go that starts part 5 covers it. The roles are in [`PLAN.md`](../../PLAN.md#3-who-does-what) section 3, which I didn't read.
- **C-16 is not defined** in these texts.

## 4. What is the one next step, and on whose word?

**Answer.** ADR-0001's re-check, by its reviewer, by diff. Then the pilot's brief, step (d2). The founder's word authorises it. [CLAUDE.md](../../CLAUDE.md) makes "Resume here" the only next step.

**Rests on:**
- RH line 7: "**The one next step, on the founder's word:** ADR-0001's re-check by its reviewer, by diff; then the pilot's brief, step (d2) below."
- RH line 23: "Its re-check by diff is next".
- [CLAUDE.md](../../CLAUDE.md): "Its "Resume here" is the only next step, and its queue the only list of open work ([`PLAN.md`](../../PLAN.md#9-keeping-it-coherent-across-sessions), section 9)."

**Where I am unsure:**
- **Two "next" steps.** RH line 32 says of frame part 1: "its review … taken; the review's re-check is next". RH line 7 doesn't mention that re-check. Either it was done and line 32 is stale, or it is still open and the "one next step" leaves it out. These texts can't tell me which.
- **Which founder word?** No date or message is cited for this step. The nearest is the founder's 28 December instruction that sets the baseline gate (RH line 9). I also read "on the founder's word" as a go already given, not one being waited for (a reading).
- **Who is "its reviewer"?** Not named. My reading is that it's the author of [`review-adr-0001.md`](review-adr-0001.md).
- **What does "then" lead to?** Step (d2) is "part 3, the design, and the pilot capability" (RH line 24). RH line 31 says "The gate (that report's step 2) lands before part 3". These texts don't say whether that gate (item (b)) has fully landed.
- **"Gate" names two things.** It names the checks gate (RH lines 4 and 31) and the baseline gate (RH lines 9 and 26). In RH line 31 it means the checks gate. A cold reader has to work that out.

## 5. What must never be asked of the founder first?

**Answer (a reading: neither text has a line saying "never ask the founder first").** The founder is never asked first for anything the team must do itself before going to them:
- **Not to specify, or to frame a note.** A note is a stakeholder's input. The team finds the concern behind it, frames it in established practice and checks it against the measured findings first.
- **Not to confirm that the work already covers a note.** A reader who wrote none of that text confirms it with a quote. Existing text carries no weight for being there.
- **Not to decide without a proposed record.** A decision comes to the founder as a proposed record, showing what it touches and whether it can wait, with its evidence. A row that would block what the evidence supports goes back to the founder with that evidence.
- **Not for the migration's go before the baseline gate's audit.** That audit has each criterion run and the cold read done first.
- **A question is not a decision:** it gets an answer, not a row.

**Rests on:**
- [CLAUDE.md](../../CLAUDE.md): "Take the founder's notes as a stakeholder's input to an engineering team, never as specifications: find the concern behind each, frame it in established practice, and check it against the measured findings. Where the work seems to address it already, a reader who wrote none of that text confirms it with a quote; existing text carries no weight for being there ([`reports/method-assessment.md`](../../reports/method-assessment.md), failure N)."
- [CLAUDE.md](../../CLAUDE.md): "A row that would block what the evidence supports goes back to the founder with that evidence."
- [CLAUDE.md](../../CLAUDE.md): "A question gets an answer, not a row."
- RH line 19: "**At the gate the founder sees:** that capability's documents; each decision waiting as a proposed record, showing what it touches and whether it can wait; and the migration cut into parts, each with its estimate."
- RH line 26: "(f) the gate's audit: each criterion run, the cold read, then the founder's go."

**Where I am unsure:** the question suggests a rule worded as "never ask the founder X first". No such rule is written in these two texts. The answer above is pieced together from the lines quoted, so it may not match the answer fixed beforehand. If there is a rule worded that way, it lives elsewhere ([`PLAN.md`](../../PLAN.md), or the rows on "how the founder is engaged" that [CLAUDE.md](../../CLAUDE.md) says go in [`founder-decisions.tsv`](../../founder-decisions.tsv)), and this reader can't reach it.

---

## What these two texts leave open, in one list

1. Does part 3 write [`domain/references.tsv`](domain/references.tsv) and [`domain/roles.tsv`](domain/roles.tsv) on `capability-map`, outside the one cutover? (question 3)
2. Is frame part 1's review re-check done, or still a second "next"? (question 4)
3. Does ADR-0001 leave "proposed" when the pilot confirms it (RH line 13), or only once item 1b has confirmed the rest (RH line 23)? And are the pilot's forms "adopted" or on trial? (question 2)
4. The model's statuses come from the agreement rule that the frame in force retires. How should they be read until part 3? (question 1)
5. Which parts of the checks gate run today (criterion 3)? (questions 1 and 4)
6. The italic note under [`architecture/`](../../architecture) in [CLAUDE.md](../../CLAUDE.md) is stale against "left the working tree on 28 December" and RH line 33. (question 1)
7. These texts don't define C-16, D3 or D4, don't say who "its reviewer" is, don't name a role for the cutover, and cite no founder message for "the one next step".
