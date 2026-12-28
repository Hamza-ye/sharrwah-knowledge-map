# The pilot's run: what it is for, where it is, and what it has taught

**Who reads this:** the coordinator, at the start of a session, after every compaction and before each step. **No agent of the pilot opens it:** it says what was found and expected, which would spoil their part. It closes with the pilot; what lasts goes to [findings.tsv](findings.tsv), [retractions.tsv](../../retractions.tsv) and [STATE.md](../../STATE.md).

**How it is kept.** A decision or a finding goes in when it arrives, before the work it starts, since a compaction's summary is prepared ahead and misses the latest. Each line says what it demands and when, never an id alone. It is updated in the same commit as the step it reports. A line that turns out wrong moves to section 4 with what replaced it; it is never quietly rewritten.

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
| 1, T | two rounds done; third running | Round 2: every settlement checked; 63 of 64 deliberate faults caught, the missed one showing that check I1 could not fail as designed. Seven points more, all settled in the design (sections 7, 8 and 10): I1 now compares with the reviewer's own list, written beforehand; `check` exits 3 where a check had nothing to test. T is checking these and finishing | 2.8, then not yet counted |
| 2, K | waits for T | | |
| 3, A | running, on its first 10 rows | | |
| 4, B and M | waits for A | | |
| 5, R | waits for step 4 | | |
| 6, corrections | | | |
| 7, Q | | | |
| 8, the outcome | | | |

**Next:** when A stops at 10 rows, count its cost and put it against the 200 thousand a row; read T's third report, correct the design where a settlement fails, commit the tests on `migration/frame`, then start K, which never sees T's stub. The tests are not pushed before K's code: until then they fail the push suite.

**Where things are**
- **This session's own branch,** the only one it may push: `sharrwah-cl/clever-mccarthy-fv0y06`, draft pull request 11, checked out at [`/home/user/sharrwah-knowledge-map`](https://github.com/Hamza-ye/sharrwah-knowledge-map). This page, the registers and [STATE.md](../../STATE.md) change there.
- **`migration/frame`:** the worktree `/home/user/sharrwah-frame` (design, scripts, tests). T and K write there. **`pilot/DR-INV-1`:** the worktree `/home/user/sharrwah-pilot`, made from `migration/frame`; A, B, M and R write there. The design and the task sheets are the same text on this branch, so that a lost machine doesn't lose them. Each worktree needs the Shopify index linked in: `extract` and `lookup.sqlite` under [`studies/class-model/access/`](access).
- **A's sheet:** [`python3 -I method/pilot_select.py --sheet FILE`](../../method/pilot_select.py) writes it, 62 rows, the same each time.
- **Mermaid:** the package at `/home/user/tools/mermaid-13.0.0` (made by `npm install mermaid@13.0.0 jsdom`; `MERMAID_DIR` names another place), its parser [`method/mermaid_parse.mjs`](../../method/mermaid_parse.mjs) on `migration/frame`.
- **The cost:** [`python3 -I method/count_tokens.py --since 2026-12-28T22:55 TRANSCRIPT`](../../method/count_tokens.py), on the session's transcript and on each pilot agent's, in the `subagents` folder beside it. The agents' ids are in the session's task list, one task a step.
- **How agents are started:** by their sheet alone, with the worktree, a scratch folder, what must not be opened, and the lines on saving and compaction in section 6.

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
| This session was compacted twice | Three times, each at about 368 thousand tokens, down to about 42 thousand | The report to the founder: to correct |
| The 13,445 links of 28 December open the right file (a sample of about 80, read by their author) | Some open another file of the same name. In the pilot's own sheets, `rows.tsv` led to a file of Q3 and the reviewer's `review/` into the domain's folder, which is never written. Found by the reader who tested this page | The report to the founder that said so: to correct, with the measure ([findings.tsv](findings.tsv) F-9: 172 of 895 judged links wrong, corrected; most of the other 12,500 are full paths). The design and the task sheets: fixed before K and A started. A second fault found with it: a link to a cited line opened the version after the fix that the sentence asked for |
| About 140 wrong links may remain (told to the founder at 23:40 UTC) | Too low: the count left out names at the root and in the document's own folder, taken as right without a look. A bare `README.md` nearly always means an evidence repository's own, and opened ours: 63 of 64. The same mistake as the first count: a kind assumed right was not sampled. In all, 243 of 1,279 judged links were wrong, and are corrected; some 150 may remain ([findings.tsv](findings.tsv) F-9) | The report to the founder: to correct |
| [`domain/`](domain) equals `main`'s (step 0's result) | True of its tables. Its 61 notes had changed in their links, by the founder's rule, in [`ba2a9d55`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/ba2a9d55); no word differs | Nothing: the tables are what the pilot reads. The check in section 1 is now exact |
| The links' correction was committed and pushed (told to the founder as under way) | The gate refused the commit twice: the script named what the reset retired. It landed at the third try, [`6d132d1c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6d132d1c) | Nothing rested on it. My command printed "push done" after a refusal; it now reports the commit's own result |
| A finding registered is a finding kept | C-11, the founder's rule that every file is a link, was registered as blocking. The first summary held its id alone, the second not even that, and new documents broke it | This page's rule that a line says what it demands |

## 5. Open: what each demands, and when

| What | What it demands | Bears on |
| --- | --- | --- |
| An agent's own context is compacted too, and A's 62 rows will outlast one | Each agent saves as it goes, keeps its own notes, and reads its sheet again after a compaction. A's notes hold A's calls, so B never gets them | steps 3 to 5 |
| The pilot's branches are only on this machine, which is discarded when idle | The founder's word on pushing `migration/frame` and `pilot/DR-INV-1`: this session may push only its own branch | now |
| The need Shopify meets only in some markets, VM-12.D1 | Report `region` as not tested if no need uses it, never as passed | step 8 |
| Shopify's absences rest on a search with known misses: 2 of 20 held-out rows found in the model's words | Every partial, buildable or none shows its phrasings, in Shopify's words too | steps 3 and 5 |
| 25 rows are spread on purpose over five kinds of cell | Kappa describes that mix, not the model: say so wherever the number appears | steps 4 and 8 |
| No candidate gap can be computed while another platform's cell is unsearched, and BigCommerce's mostly are (PL-44) | "No gap found" is reported as not computable, never as "no product gaps" | step 8 |
| Which records were eligible rests on a reading of their events (`MOVES` in the selection script), checked by a second reader for DR-INV-1 only | Check it for any other record before choosing it | only if the record changes |
| The coordinator's request was estimated at 500 thousand tokens and measured at about 220 thousand (F-8) | Report the pilot's own units, for the migration's estimate | step 8 |
| Unanswered by the founder: the Claude line in pull request 11's text; the older commits that name Claude; whether to watch the pull request | Ask again in the next report, briefly | the next report |
| The design was cleared by inspection with two contradictions in it, on what a changed key and a changed child do to a link, and with a check (I1) that could never fail | R looks at both settlements when it writes the expected sets, and the report says that the inspection missed them | steps 5 and 8 |
| Method changes made while running can hide a failure | Each departure from the brief goes in section 6 when it is made | every step |

## 6. Departures from the brief, for the report

- **Step 0's results** are in section 2 here, not in [STATE.md](../../STATE.md), which points here.
- **Two extra readers, outside the pilot's cost:** one compared the session's transcript with the records (18 of about 61 items lost or wrong), one resumed from the records alone (eight of eight questions right; what it lacked is now in section 2).

- **The base of `migration/frame`** is this branch at [`73f33a8b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/73f33a8bda7f7ca7ca079ff0a7752050fc31f5fe), not `main`: the design it must carry is in pull request 11, which isn't merged. The domain's tables are the same.
- **The design was changed after its inspection** (section 7, two sentences, and a new section 10 on forms), because the test author found it silent or contradictory. The two rules: an item's version leaves out its `evidence` cell, so that a source read again marks the row and nothing beyond it until the row itself changes; and a link whose child changed loses its verdict and is new again, rather than keeping a verdict given on other words. The test author, not their writer, checks them.
- **A starts while T finishes its third round,** instead of after K. A uses none of K's scripts, and what T still checks is in the design's sections 7 to 10, not in the forms A writes, which T has already closed.
- **Added to each agent's starting message:** where Mermaid is installed, and to save as it goes and read its sheet again after a compaction.
