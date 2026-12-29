# The pilot's run: what it is for, where it is, and what it has taught

**Who reads this:** the coordinator, at the start of a session, after every compaction and before each step. **No agent of the pilot opens it:** it says what was found and expected, which would spoil their part. It closes with the pilot; what lasts goes to [findings.tsv](findings.tsv), [retractions.tsv](../../retractions.tsv) and [STATE.md](../../STATE.md).

**How it is kept.** A decision or a finding goes in when it arrives, before the work it starts, since a compaction's summary is prepared ahead and misses the latest. Each line says what it demands and when, never an id alone. It is updated in the same commit as the step it reports. A line that turns out wrong moves to section 4 with what replaced it; it is never quietly rewritten.

**An agent's report is gone through point by point,** in [pilot-reports.tsv](pilot-reports.tsv), before the step it answers is closed: each point gets the place that took it, or the reason it is dropped, or stays `open` with what it demands. Recording a report's main point and passing over the rest is how 11 of the 12 items last lost were lost (section 4).

## 1. Direction

- **Why:** the domain's 1,960 rows were written as platforms' mechanisms and judged by agreement between platforms, which made Shopify look as if it lacked needs it meets (585 of 811 "not held" were met: [STATE.md](../../STATE.md), item 0). The frame in force states each need without a mechanism and fits it against Shopify first ([founder-decisions.tsv](../../founder-decisions.tsv) row 59).
- **What the pilot decides:** whether the new forms and this way of reading hold on real rows, and what a row costs, before the migration spends on all of them ([briefs/PL-pilot.md](briefs/PL-pilot.md)). It is a test of the design. It is not part of the model, and a poor result is a useful one.
- **Signs of drift, checked before each step:**
  - a need worded so that one platform's way passes, or platforms counted as votes;
  - a check loosened, or an expected value told to an agent, to make the run pass;
  - work on the scripts or on this record growing past what the pilot needs;
  - the domain's tables changed: `git diff --stat origin/main -- ':(glob)studies/class-model/domain/**/*.tsv'` must print nothing. The 61 notes beside them differ from `main`'s in their links alone, by the founder's rule on links, since before the pilot.

## 2. Where the run is

The founder gave the go on 28 December 2026, 22:55 UTC. The cost counts from there; it stops at 115 million tokens, or 128 with a sharpening, and at 200 thousand a row after A's first 10.

| Step | State | Result | Million tokens |
| --- | --- | --- | --- |
| 0, readiness | done | Six gate checks pass at [`73f33a8b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/73f33a8bda7f7ca7ca079ff0a7752050fc31f5fe). The Shopify index's coverage: 0 problems. All 12 commits that the 62 rows cite are held. Mermaid 13.0.0 parses two good diagrams and refuses a broken one. The inspection's last stop was lifted | with the coordinator |
| 1, T | done | Three rounds. Every settlement in the design closes T's points; 103 of 103 deliberate faults caught; both test files fail for want of the scripts, as they must. The tests are in the save, not yet committed on `migration/frame` | 10.4 |
| 2, K | done, 00:40 UTC | Both scripts written, and both test files pass; no test changed. The full suite passed on `migration/frame`, and it is pushed. Run on the readers' tables as they stood, the check named the rows still to place and one wrong form, which came from the coordinator's own kit | 3.8 |
| 3, A | done, 00:52 UTC | 46 needs and two lines of another kind; Shopify meets 39 in full and 7 in part. The later 52 rows took 206 thousand tokens each. The first ten: 610 thousand tokens a row, against a stop at 200 thousand: 0.8 million to start, about 1.9 on evidence, about 3.4 on writing the tables while carrying everything read | 6.1, then 10.7 |
| 4, B and M | done, 01:12 UTC | Kappa 0.83 on 46 needs (95% interval 0.68 to 0.97), against a threshold of 0.61: the readers agree on the layer of 41. By record and sample 20 of 22 and 21 of 24; the first ten rows 9 of 9, those read by stages 32 of 37. They differ on DN-INV-8, DN-INV-17, DN-CAT-1, DN-PAY-4 and DN-ORD-11. The model: 465 links, 4 moves, 21 terms, 3 contexts, one decision; 13 checks pass, and 2 wait for the reviewer | 9.1 and 3.5 |
| 5, R | done, 01:24 UTC | The needs: 18 refusals on 15 of 46 (4 under N2, under one in ten; 8 under N3; 6 under N5). Of the five differences, three go to the second reader's call and two to the first's. Two of the seven partial fits were full. The model: 26 refusals, 20 of them before it saw the readers' questions, the heaviest that the decision's first option can sell a unit twice. 137 links judged, 10 invalid. By route: 2 refusals on 2 of the first ten rows' 9 needs, 16 on 13 of the other 37 | 8.7 |
| 6, corrections | running since 01:32 UTC | | |
| 7, Q | | | |
| 8, the outcome | | | |

**Stopped on 29 December 2026, 00:00 UTC, at the row limit; going on since 00:20, on the founder's word:** "i am not stopping here, continue with what you recommend", unless it makes the work faulty, and with a way of reading that costs less without lowering quality if there is one. The engineering call is the coordinator's. **New limits: 300 thousand tokens a row, 155 million in all.**
- **What the ten rows' tokens were:** the evidence read came to about 0.1 million of the 6.1. The rest was the same context sent again on each of 29 turns, two thirds of it fixed or already used. So the cost follows the number of turns and not the evidence, and reading less would save almost nothing.
- **The route, by stages instead of row by row:** all rows of a batch go through one stage together: word and join the needs; write every search, and run them all at once; read; fit; write the tables once, with every mistake listed at once. Scripts gather the rows' held evidence and run the searches. No limit on what is read, and a need still in doubt gets another round.
- **What shows that quality held:** keys and phrasings a need against the first ten's; the second reader's agreement on the first ten against the rest; the reviewer's refusals by route. If the new route comes out thinner or worse, its rows are read again.
- **What can't be harmed:** the pilot runs on its own branches and never writes the model's tables.
- **Batches:** first the record's own 36 rows left, worded and joined together, since they share needs, then fitted in two halves with the cost measured after the first; then the 16 of other records.

- **The first half, measured (00:32 UTC):** 18 rows fitted, and the other 18 worded and placed, for 3.8 million tokens in 15 turns: 211 thousand a row, under the limit of 300. Not thinner than the first ten, by count: new keys a need 2.2 against 1.2, 46 searches against about 30, 94 files opened against 58. The reader's context ended near its limit (360 thousand), so a fresh reader takes the other half from its drafts and notes.

- **The whole of step 3 (00:52 UTC):** the second half 3.9 million tokens for 18 rows, the 16 of other records 3.0 million. The run so far: about 74 of the 155 million, 43 of them the coordinator's.
- **What the readers' reports changed in the design before the second reader starts:** a need says what holds once it is met; what tells core from configuration is what the value says, not the wording; a missing event isn't a missing capability. Findings F-13 and F-14.

- **Before the second reader started,** the examples in the design's test were replaced: seven of them were needs of this pilot.

**Next (03:12 UTC):** the second review is done: all 18 of the needs' refusals settled, none under N2 left, so no Kill; 25 of the model's 26. C2 and A1 are still refused in part, and seven single items: by the brief that is **Recycle** for those parts, corrected and checked once more on this record. Running: one corrector (the decision, five needs, one term), and the test author and the coder on two small points (the closing question of a capability page; `none` for events alone). Then: join them; `compute`; the views; all 15 checks; the second reviewer again on the 13 faults only; then step 7 on the documents as they then stand, and step 8. The report says that these parts passed at the second try, not at the first.

**Where things are**
- **What this session may push:** its own branch, below, and since the founder's word of 28 December, 23:50 UTC, the pilot's two; no other. **Its own branch:** `sharrwah-cl/clever-mccarthy-fv0y06`, draft pull request 11, checked out at [`/home/user/sharrwah-knowledge-map`](https://github.com/Hamza-ye/sharrwah-knowledge-map). This page, the registers and [STATE.md](../../STATE.md) change there.
- **`migration/frame`:** the worktree `/home/user/sharrwah-frame` (design, scripts, tests). T and K write there. **`pilot/DR-INV-1`:** the worktree `/home/user/sharrwah-pilot`, made from `migration/frame`; A, B, M and R write there. The design and the task sheets are the same text on this branch, so that a lost machine doesn't lose them. Each worktree needs the Shopify index linked in: `extract` and `lookup.sqlite` under [`studies/class-model/access/`](access).
- **A's sheet:** [`python3 -I method/pilot_select.py --sheet FILE`](../../method/pilot_select.py) writes it, 62 rows, the same each time.
- **Mermaid:** the package at `/home/user/tools/mermaid-13.0.0` (made by `npm install mermaid@13.0.0 jsdom`; `MERMAID_DIR` names another place), its parser [`method/mermaid_parse.mjs`](../../method/mermaid_parse.mjs) on `migration/frame`.
- **The cost:** [`python3 -I method/count_tokens.py --since 2026-12-28T22:55 TRANSCRIPT`](../../method/count_tokens.py), on the session's transcript and on each pilot agent's, in the `subagents` folder beside it. The agents' ids are in the session's task list, one task a step.
- **How agents are started:** by their sheet alone, with the worktree, a scratch folder, what must not be opened, and to save as they go and read their sheet, notes and tables again after a compaction. [CLAUDE.md](../../CLAUDE.md) reaches them too, and its "After a compaction" sends the coordinator to [STATE.md](../../STATE.md) and to this page: every start message says that it isn't meant for them.
- **After an agent ends,** its transcript is searched for the files it must not open: only words keep them out, and two of its own files link there (section 5).

**If the machine is lost, or a limit stops the work**
- **The save:** `python3 -I -B studies/class-model/pilot/DR-INV-1/work/checkpoint.py`, run in the pilot's worktree, commits the pilot's tables as they stand and one archive, `work/notes.tar.gz`, and pushes `pilot/DR-INV-1`. The archive holds each agent's notes, A's sheet, the tests not committed yet, and `starts/`: every message that started or continued an agent, with the agents' ids. It runs at each step's end and every 20 minutes while an agent works; the loop stops at the first save that fails, which wakes this session. Nothing is filtered out for what it holds: the founder's name and address are public already, and the observed stores are test stores with nothing real in them (the founder, 28 December).
- **After a limit, on the same machine:** an agent that stopped is continued by its id (`starts/ids.txt`, and the task list), told to read its sheet, its notes and its tables again before going on.
- **On a new machine:** set up the evidence and the index ([STATE.md](../../STATE.md), "To resume"); make the two worktrees from `origin`, `pilot/DR-INV-1` at `/home/user/sharrwah-pilot` and `migration/frame` at `/home/user/sharrwah-frame`; link the index into both; make Mermaid's folder; unpack the archive into the session's scratch folder (its paths are inside `checkpoint.py`, and change with the session). The old agents are gone: start each again with its saved first message, its notes and its tables, and say what is already done.
- **`migration/frame` is pushed with K's code,** not before: until then it holds nothing of its own but the tests, which the archive saves and which would fail the push suite.
- **A scheduled check-in** wakes this session every two hours, so that a limit or a restart doesn't leave the run standing. It is deleted when the pilot ends. Both it and the 20-minute save are on only while an agent works.

## 3. Settled: not reopened without new evidence

| What | Why | What would reopen it |
| --- | --- | --- |
| The record is DR-INV-1 | [method/pilot_select.py](../../method/pilot_select.py): nearest the medians among the 10 records that give every check something to test | a check with nothing to test on it |
| The outcomes and limits of [PL-pilot.md](briefs/PL-pilot.md#6-ready-and-finished) section 6 | fixed before the run, so the result can't move them | the founder only |
| The 15 rulings, R1 to R15 | shown to the founder, who gave the go and vetoed none | a veto, or a row the ruling can't handle |
| Expected values stay out of every agent's files: [PL-pilot.md](briefs/PL-pilot.md#2-the-record-dr-inv-1-the-stock-of-an-item-at-a-place) section 2's floor, [pilot-cold-read.md](pilot-cold-read.md#2-how-each-is-judged) section 2, [inspection-PL.md](inspection-PL.md) | an agent that knows them can't test them | nothing |
| No hook brings this page back; [CLAUDE.md](../../CLAUDE.md) points here | a session with several repositories doesn't read a repository's hooks (Claude Code's documentation, "Settings in cloud sessions"). [CLAUDE.md](../../CLAUDE.md) is read again after each compaction, and by every agent too, so it points here and says no more | a session of this repository alone, where a hook would work |

## 4. Corrected: what was believed, what replaced it, and what rested on it

| Believed | Found | What rested on it, and its state |
| --- | --- | --- |
| DR-ORD-10 is the record nearest the medians | It stands 8th to 38th, and has no states ([findings.tsv](findings.tsv) F-4) | [STATE.md](../../STATE.md)'s candidate: replaced |
| DR-INV-2 is the choice (the brief's first draft) | With an actor row required, it is DR-INV-1 ([inspection-PL.md](inspection-PL.md), PL-12) | The cold read's six questions: rewritten for DR-INV-1 |
| The coordinator's rule for an event that says "becomes" | Wrong; replaced by the inspector's words (PL-42; ruling R15) | [DR-needs-design.md](briefs/DR-needs-design.md#5-states-and-moves) section 5: replaced, confirmed word for word |
| This session was compacted twice | Three times by the pilot's go, a fourth at 23:33 UTC, and about three more by 01:05 on 29 December, each at about 368 thousand tokens, down to 42 to 50 thousand | The report to the founder: corrected at 23:27 and 23:48 |
| The 13,445 links of 28 December open the right file (a sample of about 80, read by their author) | Some open another file of the same name. In the pilot's own sheets, `rows.tsv` led to a file of Q3 and the reviewer's `review/` into the domain's folder, which is never written. Found by the reader who tested this page | The report to the founder that said so: corrected at 23:27, with the measure ([findings.tsv](findings.tsv) F-9: 172 of 895 judged links wrong, corrected; the later sheets are below). The design and the task sheets: fixed before K and A started. A second fault found with it: a link to a cited line opened the version after the fix that the sentence asked for |
| About 140 wrong links may remain (told to the founder at 23:27 UTC) | Too low: the count left out names at the root and in the document's own folder, taken as right without a look. A bare `README.md` nearly always means an evidence repository's own, and opened ours: 63 of 64. The same mistake as the first count: a kind assumed right was not sampled. In all, 249 of 1,429 judged links were wrong, and are corrected; some 130 may remain, nearly all into the evidence repositories ([findings.tsv](findings.tsv) F-9). **No more work goes into links** | The report to the founder: corrected at 23:48 |
| The first restore test (23:54 UTC) would show that a lost machine can be resumed | It ran before anything was saved, since the gate had refused the first save, so it showed nothing. Run again at 23:59 against GitHub: the notes, the agents' first messages and the tests come back, and A's tables as they stood at the save | Nothing: the founder had been told only that it was being set up |
| A row would cost 110 to 200 thousand tokens (the brief) | 610 thousand over the first ten. The estimate came from a search for counterparts in batches of 50 to 65 rows; it worded no needs and read no other platform's cell | The run: stopped. The migration's estimate: to be made again ([findings.tsv](findings.tsv) F-12) |
| [`domain/`](domain) equals `main`'s (step 0's result) | True of its tables. Its 61 notes had changed in their links, by the founder's rule, in [`ba2a9d55`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/ba2a9d55); no word differs | Nothing: the tables are what the pilot reads. The check in section 1 is now exact |
| The run record would lower what a compaction loses | Not by the count: 22 of 69 items lost or wrong after the fourth, 18 of about 61 over the first three ([findings.tsv](findings.tsv) VM-4). What was lost was smaller: no request of the founder's, no rule, no gate, no standing risk. The main point of each report was kept and its side points were not | The rule above on reports, and its table, since 29 December. The next compaction measures it |
| T's checks of the design's settlements are independent of their writer | Less than that: T says they "often match options I had offered", so T judged its own proposals in part | R looks at them again when it writes the expected sets |
| The links' correction was committed and pushed (told to the founder as under way) | The gate refused the commit twice: the script named what the reset retired. It landed at the third try, [`6d132d1c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6d132d1c) | Nothing rested on it. My command printed "push done" after a refusal; it now reports the commit's own result |
| A name in a plan's step is the check that exists | The modeller was told to pass a check, D4, that the design doesn't have | Nothing: it ran the checks that exist |
| Two contradictions were left in the design by its inspection | At least four: the reviewer found two more, on which rows get a `names` link (sections 2 and 7) and on which rows another platform's cell may name (section 3's two clauses) | The links, the ranking and three `not read` cells: corrected in step 6. The report says what the inspection missed |
| The work was saved every 20 minutes (told to the founder at 01:33 UTC as recorded) | Not between 01:20 and 02:40: a scratch folder's name was a retired one, which a check of the gate refuses, so four saves and one commit were refused, and nobody read the loop's output | Nothing was lost: the machine stood. The loop now stops when a save fails, and a commit's result is read before the founder is told |
| The save would go on once the name was fixed | It failed again at 03:01: an agent's scratch folder held a whole copy of the repository, and the archive came to 228 MB, over GitHub's limit | Nothing was lost; the loop stopped and said so this time. Copies of the repository are left out, and an archive over 20 MB is refused before it is committed |
| A finding registered is a finding kept | C-11, the founder's rule that every file is a link, was registered as blocking. The first summary held its id alone, the second not even that, and new documents broke it | This page's rule that a line says what it demands |

## 5. Open: what each demands, and when

| What | What it demands | Bears on |
| --- | --- | --- |
| An agent's own context is compacted too, and A's 62 rows will outlast one | Each agent saves as it goes, keeps its own notes, and reads its sheet again after a compaction. A's notes hold A's calls, so B never gets them | steps 3 to 5 |
| The need Shopify meets only in some markets, VM-12.D1 | Report `region` as not tested if no need uses it, never as passed | step 8 |
| Shopify's absences rest on a search with known misses: 2 of 20 held-out rows found in the model's words | Every partial, buildable or none shows its phrasings, in Shopify's words too | steps 3 and 5 |
| 25 rows are spread on purpose over five kinds of cell | Kappa describes that mix, not the model: say so wherever the number appears | steps 4 and 8 |
| No candidate gap can be computed while another platform's cell is unsearched, and BigCommerce's mostly are (PL-44) | "No gap found" is reported as not computable, never as "no product gaps" | step 8 |
| Which records were eligible rests on a reading of their events (`MOVES` in the selection script), checked by a second reader for DR-INV-1 only | Check it for any other record before choosing it | only if the record changes |
| The coordinator's request was estimated at 500 thousand tokens and measured at about 270 thousand (F-8) | Report the pilot's own units, for the migration's estimate | step 8 |
| Three offers the founder didn't answer: the Claude line in pull request 11's text, the older commits that name Claude, watching the pull request | None blocks the work, so they are not asked again ([founder-decisions.tsv](../../founder-decisions.tsv) row 62). The rule on commits holds for every new one | nothing |
| The design was cleared by inspection with two contradictions in it, on what a changed key and a changed child do to a link, and with a check (I1) that could never fail | R looks at both settlements when it writes the expected sets, and the report says that the inspection missed them | steps 5 and 8 |
| The files an agent must not open are one link away, through [CLAUDE.md](../../CLAUDE.md) and the first lines of the design and the task sheets | After each agent ends, search its transcript for them; say in the report that words alone keep them apart | steps 1 to 7 |
| Agents are shown the founder's message to the coordinator | No expected value goes into a message to the founder while a blind agent has still to start or run | steps 3 to 7 |
| A name of a file not committed yet stays text, though the sheets tell agents to run the link script on what they write | The save adds the files and writes the links that then exist; check M's and R's documents after it | steps 4 to 6 |
| Method changes made while running can hide a failure | Each departure from the brief goes in section 6 when it is made | every step |

## 6. Departures from the brief, for the report

- **The pilot's branch holds one folder more, `work/`:** the save of the work in progress. No agent opens it.
- **Step 0's results** are in section 2 here, not in [STATE.md](../../STATE.md), which points here.
- **Four extra readers, outside the pilot's cost:** two compared the session's transcript with the records, after the third compaction and after the fourth; one resumed from the records alone (eight of eight questions right; what it lacked is now in section 2); one judged links.
- **The base of `migration/frame`** is this branch at [`73f33a8b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/73f33a8bda7f7ca7ca079ff0a7752050fc31f5fe), not `main`: the design it must carry is in pull request 11, which isn't merged. The domain's tables are the same.
- **The design was changed after its inspection** (section 7, two sentences, and a new section 10 on forms), because the test author found it silent or contradictory. The two rules: an item's version leaves out its `evidence` cell, so that a source read again marks the row and nothing beyond it until the row itself changes; and a link whose child changed loses its verdict and is new again, rather than keeping a verdict given on other words. The test author, not their writer, checks them.
- **A starts while T finishes its third round,** instead of after K. A uses none of K's scripts, and what T still checks is in the design's sections 7 to 10, not in the forms A writes, which T has already closed.
- **The design's sections 3 and 4 were settled further after A's first ten rows,** before the second reader sees them: what separates core from configuration, extension points, countries not stated, a `Not shown:` mark; and again after its last rows, when three readers had found that a need's wording could decide its layer: the test now turns on what the value says, and the first reader went over all 46 needs by it. So kappa tests the settled words, not those the inspection cleared.
- **A's rows are read by more than one reader, and by record, not in the sheet's order,** for the cost and so that rows of one record can share needs.
- **The second reader is two agents,** 23 needs each in the drawn order, for the cost: a context half as long is sent again on each turn. Kappa is computed on the two files joined, and each half's agreement is reported too.
- **The reviewer is two agents:** the needs with their fit, and the model with the decision. Each has a list of the readers' open questions, without an expected answer, which it opens after its own refusals are written; what it finds after is marked.
- **The design was changed again after the review** (29 December, 01:28 UTC; sections 1 to 3 and 5 to 9), before the corrections, since they rest on it. Two of its lines change what is done, and not only how it is said: the first decision is the one, among the highest ranked, whose delay loses something that can't be got back; and a need stated as a promise no platform can be judged by is refused. The layer's test gained one line, for a value that could be read as both; of the needs known to turn on it, it changes DN-CAT-1 only, no status, and not the agreement measured before it.
- **The second review is one fresh reader,** not the two who wrote the refusals: each of their contexts had ended full, and a third reader also tests the calls they settled.
- **Two correctors and a new test author and coder,** not the agents that wrote the first versions: their contexts had ended full, and a fresh one costs less than half. The test author is again not the coder.
- **M starts beside B,** on the first reader's tables, as the brief has it; the scripts run from `migration/frame`'s worktree until the branches are merged at the end.
- **The limits were raised by the founder** on 29 December: 300 thousand a row and 155 million, from 200 and 115.
- **Added to each agent's starting message:** where Mermaid is installed, and to save as it goes and read its sheet again after a compaction.
