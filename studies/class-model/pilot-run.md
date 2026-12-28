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
  - domain/ changed: it must equal `main`'s.

## 2. Where the run is

The founder gave the go on 28 December 2026, 22:55 UTC. The cost counts from there; it stops at 115 million tokens, or 128 with a sharpening, and at 200 thousand a row after A's first 10.

| Step | State | Result | Million tokens |
| --- | --- | --- | --- |
| 0, readiness | done | Six gate checks pass at [`73f33a8b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/73f33a8bda7f7ca7ca079ff0a7752050fc31f5fe). The Shopify index's coverage: 0 problems. All 12 commits that the 62 rows cite are held. Mermaid 13.0.0 parses two good diagrams and refuses a broken one. The inspection's last stop was lifted | with the coordinator |
| 1, T | running | | |
| 2, K | waits for T | | |
| 3, A | waits for T | | |
| 4, B and M | waits for A | | |
| 5, R | waits for step 4 | | |
| 6, corrections | | | |
| 7, Q | | | |
| 8, the outcome | | | |

**Next:** settle what T finds silent or contradictory in the design. A gap in the design is corrected before A starts, since A's tables rest on it.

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
| Mermaid and its parser script stand outside the repository | The script goes into method/, and the design says where it looks (F-7) | step 2 |
| The coordinator's request was estimated at 500 thousand tokens and measured at about 220 thousand (F-8) | Report the pilot's own units, for the migration's estimate | step 8 |
| Unanswered by the founder: the Claude line in pull request 11's text; the older commits that name Claude; whether to watch the pull request | Ask again in the next report, briefly | the next report |
| Method changes made while running can hide a failure | Each departure from the brief goes in section 6 when it is made | every step |

## 6. Departures from the brief, for the report

- **The base of `migration/frame`** is this branch at [`73f33a8b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/73f33a8bda7f7ca7ca079ff0a7752050fc31f5fe), not `main`: the design it must carry is in pull request 11, which isn't merged. The domain's tables are the same.
- **A starts beside K, once T is done,** instead of after K. A uses none of K's scripts, and T's findings on the design come first either way.
- **Added to each agent's starting message:** where Mermaid is installed, and to save as it goes and read its sheet again after a compaction.
