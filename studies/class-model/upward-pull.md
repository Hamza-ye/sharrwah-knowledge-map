# The upward pull, measured (28 December 2026)

**What this is:** the measures [`STATE.md`](../../STATE.md)'s baseline gate asks for in its criterion 5, made by an agent from its brief: how far architecture-level work has set the domain's analysis. The intended direction is the evidence, then the domain, then requirements, then architecture, with architecture sending only questions back. It measures three things and proposes nothing. Its list of suspect rows is [`upward-pull-suspects.tsv`](upward-pull-suspects.tsv), beside this file.

**Marks.** A number is a fact, with the command that made it. *A reading* is marked as one. The inputs are this worktree at [`7b48988e`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/7b48988ec92dbbad3fe999953ba11167d1d10b41), whose line numbers below also hold at [`032f8c41`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/032f8c418e05d4a2a58305cd06e758bf1987c447) (that commit changed [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/STATE.md?plain=1#L10) line 10 in place and added the standards catalog); observed-sh at [`b22c71ed1065dea228b12ab9a43aa02d9eabaae6`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6), read by absolute path from [`/home/user/observed-sh`](https://github.com/Hamza-ye/observed-sh); and the architecture plan's trace at [`3c157cb6`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2), which is out of the working tree. Every command runs from the repository root.

**The background, as measured** ([`python3 -I method/method_measures.py | grep -E 'trace_|domain_'`](../../method/method_measures.py)): money and country (hubs PAY and MKS) hold 319 of the domain's 1,960 rows (16.3%), but 119 of the 240 trace rows that name a domain item (49.6%). That is 3.05 times their share.

## 1. Text that scopes the domain by architecture

**How it was searched.** Each file the brief names was searched for an architecture decision, the fitness test, GM or the filter, and each hit was read in its context:

```sh
P='architect|fitness|\bGM\b|before GM|after GM|the filter|\bE3\b|\bE4\b|first decision|depends\.tsv|veto|consumer|binding time|a module|T6a|decision needs|Depth by risk|could change|riskiest'
grep -n -i -E "$P" CLAUDE.md method/README.md studies/class-model/briefs/*.md
awk 'NR<568' PLAN.md | grep -n -i -E "$P"                       # section 11 starts at line 568
awk '(NR>=7&&NR<=42)||(NR>=95&&NR<=279){print NR": "$0}' STATE.md | grep -i -E "$P"   # "Resume here"; the queue
grep -rn -i -E "$P" --include='*.md' studies/class-model/domain
```

A line is a hit where it sets what the domain reads, how deep, in what order, or when the domain is complete. A line that only describes architecture, or that runs from the domain to architecture, is not a hit. Whether a line sets one of these is *a reading* in each case.

**The count.** 29 hits set the domain's own reading: 15 in [`PLAN.md`](../../PLAN.md), 4 in [`STATE.md`](../../STATE.md), 1 in [`method/README.md`](../../method/README.md), 8 in the briefs, 1 in the domain's notes, and none in [`CLAUDE.md`](../../CLAUDE.md). Four more set the subjects' reading or order, whose variation points land in the model. Three more set the requirements by architecture's decisions, one level up.

**The domain's reading.** "Basis" is what the line itself cites. Where it is a founder's row, restating the line goes back to the founder with the evidence ([`CLAUDE.md`](../../CLAUDE.md): "No row is applied blindly").

| # | Where | What it says | Sets | By | Basis | As if scope came from the class's evidence |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L11) L11 | "architecture and the model's detail grow together beside the subjects" | depth, order | architecture's go | the intent, 29 October | The model's detail grows from what the evidence holds, area by area, and architecture reads it as it grows. |
| 2 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L33) L33 | "The filter stays: a question is researched where its answer changes a record's shape or states, whether a module exists, or a binding time" | what | the filter | founder row 49 (in part, in force) | A question is researched where its answer changes what the model states of the class: a need, a record, its states, or how a platform realizes it. |
| 3 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L36) L36 | the safe shore: "and the areas whose architecture has been written grow from it" | complete | architecture written | none on the line | *A reading:* the model's areas beyond the hub are complete when their records hold what their evidence holds, not when their architecture is written. |
| 4 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L77) L77 | discovery "weighs it by the filter (does it change a record's shape or states, a module, or a binding time) and routes it before GM, after GM or to application engineering" | what, when | the filter, GM | founder row 47 (the routing; it names no filter) | Discovery routes each candidate by what the evidence holds of it and what is still unread. |
| 5 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L252) L252 | "The domain's comparison corrected, before GM (...; GM's go waits for it)" | when | GM | founder row 52 | The domain's comparison is corrected before anything reads its cells (as L257 already says). |
| 6 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L260) L260 | the held pass: "This second stage runs after GM; the domain's records read their own areas first" | order | GM | founder row 34 | The model's empty cells are read in order of their weight in what is held. |
| 7 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L261) L261 | "The qualities of the hub records and mechanisms are read with the domain's records, before GM; the rest after GM" | order | GM | founder row 34 | Each area's qualities are read with the records they bear on. |
| 8 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L269) L269 | "What isn't held becomes a capture request only where it could change an architecture decision." | what | an architecture decision | none on the line | What isn't held becomes a capture request where it could change what the model states. |
| 9 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L270) L270 | the domain's records exist because "[`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-test.md): E3 and E4 fail for decisions 2, 3 and 5", and "are read before GM for the records most of the class refers to, and the mechanisms every area runs through" | what, why, when | the fitness test, GM | founder row 34 for the list; the fitness test is the plan's own reason | The model states what the class does but almost none of how its records hold it, so the records are read, the most referred-to first. |
| 10 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L272) L272 | the mechanisms include "the store's markets, its selling regions and the values they set, whose first part is S-02's rulings" | what | a subject's rulings | founder row 34 says only "the market-parameter mechanism" | The store's markets, as each platform's own records hold them. |
| 11 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L284) L284 | the omission review runs "after GM (the founder, 12 December)" | complete | GM | founder row 34 | The omission review runs before the model's extent is called complete. |
| 12 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L285) L285 | the independent review: "before GM, of the domain's records ...; after GM, of the rest of the extent" | complete | GM | founder row 34 | Each part of the extent is reviewed before anything is built on it. |
| 13 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L300) L300 | the architecture plan's first part "is drafted with the dry run's conventions, so the extent records what architecture will need before the other domains run" | what | architecture's needs | none on the line | The extent records what the class's evidence holds, and what architecture needs comes back to it as questions. |
| 14 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L301) L301 | "architecture and the rest of the model's detail, in the order the plan sets" | order | the architecture plan | the founder's go of 30 October; the order is the plan's | The rest of the model's detail is read in the order of the evidence's weight and what is unread, with architecture beside it. |
| 15 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L462) L462 | risk 1: "The analysis grows past what decisions need" | complete | decisions | none on the line | The analysis grows past the class: a row tied to no area of its model (the risk's own sign). |
| 16 | [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/032f8c418e05d4a2a58305cd06e758bf1987c447/STATE.md?plain=1#L95) L95, L269 to L272 | "After GM: the one queue, in order", whose items 2 to 5 are the held pass's second stage (620 empty cells), the rest of the qualities pass, the omission review and the independent review of the rest of the extent | order, complete | GM | founder row 34 | The model's empty cells, its qualities, its omission review and its review are read in order of risk, before the extent is called complete. |
| 17 | [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/032f8c418e05d4a2a58305cd06e758bf1987c447/STATE.md?plain=1#L96) L96 | "The domain's comparison corrected, before GM" | when | GM | founder row 52 | As 5. |
| 18 | [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/032f8c418e05d4a2a58305cd06e758bf1987c447/STATE.md?plain=1#L216) L216 | "the fitness test's E3, 'one of them Salla or Zid where held', which item 1b re-derives" | what (a reading rule) | the fitness test | a record: the rule was removed on 27 December ([`STATE.md`](../../STATE.md), risk F2) | *A reading:* a residue, still under "Where they stand (26 December)". |
| 19 | [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/032f8c418e05d4a2a58305cd06e758bf1987c447/STATE.md?plain=1#L223) L223 | "Then GM's counts measured again" | complete | GM | founder row 52 | Then the model's counts measured again. |
| 20 | [`method/README.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/method/README.md?plain=1#L81) L81 | [`check_domain.py`](../../method/check_domain.py) checks "the decision links of [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv) ... and completeness (`--complete`), on the whole domain's check" | complete | the trace | none | The trace's completeness is checked on architecture's side, apart from the domain's check. With the trace out of the tree, the check reads no rows ([`method/check_domain.py`](../../method/check_domain.py), `read_depends`). |
| 21 | [`briefs/DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/briefs/DR-domain-design.md?plain=1#L24) L24 | "In what order. Money first, ... Together these answer the founder's T6a (Decision 1)." | order | a subject's decision | T6a, which gave way to founder row 49 on 14 December; Decision 1, open until launch planning since 15 December ([`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/032f8c418e05d4a2a58305cd06e758bf1987c447/STATE.md?plain=1#L45) L45) | In what order: the records the class refers to most, first. |
| 22 | [`briefs/DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/briefs/DR-domain-design.md?plain=1#L25) L25 | "Done when. ... E3 and E4 of the fitness test are recomputed for every decision whose list meets it" | complete | the fitness test | none; [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-test.md) left the tree at [`9fb17e1e`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/9fb17e1eaf0f3b247c32294895332c5c82479898) | Done when each record passes its check and each cell is read through its platform's own organization. |
| 23 | [`briefs/DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/briefs/DR-domain-design.md?plain=1#L81) L81 | a row's "`vp_id` and `binding_time`, where a subject's variation point lands on it (Stage 4A; [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), 'binding time')" | what (two columns) | architecture's term | none; both columns are empty in all 1,960 rows | How each platform binds the item, as its sources state. |
| 24 | [`briefs/DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/briefs/DR-domain-design.md?plain=1#L153) L153, L159 | money first: "This is the evidence T6a needs"; "The record names which of T6a's questions this step answers" | what, order | a subject's decision | T6a, given way (as 21) | The money records each platform holds, read from its own organization. |
| 25 | [`briefs/DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/briefs/DR-domain-design.md?plain=1#L163) L163 | "The market-parameter mechanism. S-02's statements of what the platforms do land here, with their `vp_id`s." | what | a subject | none | The store's markets, as each platform's own records hold them. |
| 26 | [`briefs/DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/briefs/DR-domain-design.md?plain=1#L242) L242 | section 10, done when: "E3 and E4 of the fitness test are recomputed for each decision whose capability list meets it" | complete | the fitness test | as 22 | As 22. |
| 27 | [`briefs/DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/briefs/DR-domain-design.md?plain=1#L266) L266 | ruling 3: "Money ... first, because T6a waits on them." | order | a subject's decision | as 21 | As 21. |
| 28 | [`briefs/DR-run-shopify-not-held.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/briefs/DR-run-shopify-not-held.md?plain=1#L10) L10 | the first part's rows were drawn where "an architecture decision rests on the row or on its record ([`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv))": 572 rows; the later parts read "the whole remainder: rows no decision rests on" ([`DR-run-shopify-not-held-2.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/briefs/DR-run-shopify-not-held-2.md?plain=1#L19) L19) | order | architecture's trace | none | The rows are drawn at random from every row where Shopify's cell is not held and another platform holds the item. |
| 29 | [`domain/review/whole-notes.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/domain/review/whole-notes.md?plain=1#L84) L84 | "I read the records as fit for GM on what they join." | complete | GM | the review's own words | I read the records as consistent with their sources on what they join. |

**The subjects' reading,** whose variation points land in the model's areas ([`PLAN.md`](../../PLAN.md), Stage 4A):

| # | Where | What it says | Sets | As if scope came from the class's evidence |
| --- | --- | --- | --- | --- |
| S1 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L162) L162 | the pilot was chosen because "holding money is the first of the concerns Q1 names as shaping the architecture in every market" (a done stage; its reason stands in the text) | order | The pilot was chosen where matching by words had failed (U-027, its other reason). |
| S2 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L196) L196 | "Ranked by cost of change. A subject ranks high when getting it wrong would mean changing money flows, the legal structure, the data model or partner contracts after launch." | order | Subjects ranked by where the references differ most and what is least read. |
| S3 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L214) L214 | "New reading happens where a decision needs it" (the founder, 27 October, for its cost clause) | what | New reading happens where a variation point's evidence is unread. |
| S4 | [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L223) L223 | "Depth by risk. The analysis goes deep where a decision is both expensive to change and uncertain" | depth | Deep where the references' realizations differ or a cell is unread; light where the fit is full and the variability common. |

**One level up: requirements scoped by architecture's decisions.** [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L114) L114 ("The requirements the first decisions rest on"), L290 ("the requirements each first decision rests on"), and [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/032f8c418e05d4a2a58305cd06e758bf1987c447/STATE.md?plain=1#L243) L243 ("Requirements, for the first decisions"). They rest on founder row 55 ("for the first decisions only"). In the intended direction, the requirements come from the domain, and the first decisions are then traced to them.

**Not hits, though they name architecture.** These run in the intended direction:
- Architecture's questions sent back and answered from the evidence: "Corrections after the architecture plan's review (APG-24, APG-25)" ([`domain/parts/DR-STO-1/notes.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/domain/parts/DR-STO-1/notes.md?plain=1#L104) L104, [`DR-STO-2/notes.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/domain/parts/DR-STO-2/notes.md?plain=1#L77) L77).
- The trace runs one way, and "The domain's views show no decision" ([`briefs/DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/briefs/DR-domain-design.md?plain=1#L170-L191) L170 to L191).
- An area's architecture waits for a subject that has not run ([`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L298) L298).
- The clean-room re-derivation works from the domain to the decisions ([`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/032f8c418e05d4a2a58305cd06e758bf1987c447/STATE.md?plain=1#L249) L249).

**Readings on the hits:**
- *A reading:* the largest group is about time. 11 of the 29 hits order or close the domain's work by GM (hits 4 to 7, 9, 11, 12, 16, 17, 19 and 29). Of those, 9 cite founder row 34 ("the rest of the model work waits until after GM") or row 52. Restating them is the founder's to approve.
- *A reading:* two completeness criteria (hits 22 and 26) need a test that is no longer in the tree: [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-test.md) left it at [`9fb17e1e`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/9fb17e1eaf0f3b247c32294895332c5c82479898). As written, the records' "done when" can't be met.
- *A reading:* the money-first order (hits 21, 24 and 27) rests on T6a and Decision 1. T6a gave way to row 49 on 14 December, and Decision 1 has been open until launch planning since 15 December. The order stands with no reason in force.

**Outside the searched files, the same pull at work** (context, not counted):
- [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/032f8c418e05d4a2a58305cd06e758bf1987c447/STATE.md?plain=1#L88) L88, the path to GM's table. "Money tested against its consumer ([`architecture/fitness-recomputed.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-recomputed.md)) ... the one lifecycle the rows can't assemble is cash on delivery's, given to the order's run as its question 7": the fitness test gave the order's reading a question. On 14 December the records' "done when" was found to need E3 and E4 recomputed.
- [`studies/class-model/discovery.tsv`](discovery.tsv)'s `when` column. 17 of its 24 rows are routed "after GM", 3 "before GM" and 4 to "application engineering" (`cut -f6 studies/class-model/discovery.tsv | tail -n +2 | sort | uniq -c`).
- [`domain/select/money.tsv`](domain/select/money.tsv)'s header: the first record's selection follows "section 5, item 1" of the design, the money-first order of hit 24.

## 2. Depth per area against Shopify's own organization

**Shopify's organization.** The manual's menu, as each help-center page's loader data states it: 34 top-level entries, each with Shopify's own title, in Shopify's order. The menu is at [`observed-sh@b22c71ed10:structures/shopify/help-center/help.shopify.com@en-ar/routes-en.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/routes-en.jsonl), the row `https://help.shopify.com/en/manual/ai-powered-tools#37884-55035|/state/loaderData/routes~1($locale)._assistant.manual.$`, `--in /menu`, sha256 `87381500d087c42732d956d04b657a7bf345baac6fa8336bb063d39b4f7065f1`. It was found through observed-sh's [`README.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/README.md) ("By question": the Help Center) and [`docs/READING.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/docs/READING.md) ("A published page"). This repository's [`method/sh_access.py`](../../method/sh_access.py) reads the same `menu` (its `manual_tree`).

**Shopify's pages.** Shopify's own list of its English pages, `sitemap-en.xml`, in the same folder's `sitemap-leaves.jsonl`: 2,606 manual pages. As a check, the English pages held with loader data (`routes-en.jsonl`): 2,629. The menu's 34 sections account for every manual page in both.

**The mapping rule.** A section maps to a hub only where its title names the hub's name, or a term of the hub's own description. The hubs' names are in [`method/domain_merge.py`](../../method/domain_merge.py) (`HUBS`); their descriptions are in [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/PLAN.md?plain=1#L271-L273) L271 to L273. Ten sections map. The other 24 are unmapped.

| Shopify's section (its menu's title) | Path | Pages (sitemap) | Pages (held) | Hub |
| --- | --- | --- | --- | --- |
| Payments | `/en/manual/payments` | 320 | 321 | PAY ("money: payments, ...") |
| Order management and fulfillment | `/en/manual/fulfillment` | 216 | 221 | ORD ("the order, from checkout through fulfilment ...") |
| Shopify Checkout | `/en/manual/checkout-settings` | 64 | 73 | ORD (checkout) |
| Products | `/en/manual/products` | 125 | 125 | CAT ("products and variants") |
| Inventory and locations | `/en/manual/inventory-and-locations` | 36 | 36 | INV |
| Customers | `/en/manual/customers` | 35 | 36 | CUS |
| Markets | `/en/manual/markets` | 29 | 29 | MKS ("the store's markets") |
| Custom data | `/en/manual/custom-data` | 37 | 37 | CNT |
| Discounts | `/en/manual/discounts` | 16 | 16 | MKT ("discounts") |
| Sales channels | `/en/manual/online-sales-channels` | 175 | 176 | CHN ("the sales channel") |
| **Unmapped:** POS 320; Shopify Flow 230; Marketing and promotions 148; Your account 114; Online Store 109; Finance 92; Intro to Shopify 83; Taxes 77; International sales tools 70; Analytics 48; Domains 45; Shopify B2B 44; Shopify admin 36; AI-powered tools 33; Privacy and security 27; Compliance 25; Shopify Inbox 14; Migrate to Shopify 12; Apps 9; Organization settings 8; Shopify Catalog 4; Partner Directory 2; Shopify Community 2; Custom shopping experiences 1 | | 1,553 (59.6%) | | none |

**The two side by side.** The domain's rows per hub are counted from the eight tables (records, fields, states, events, extensions, settings, rules, actors; 1,960 rows), with the hub as the middle part of each id. "Within mapped" compares the 1,467 rows on the nine mapped hubs with the 1,053 pages of the ten mapped sections. The ratio is the domain's share within mapped divided by Shopify's.

| Hub | Domain rows | Share of 1,960 | Shopify pages | Share of 2,606 | Domain share within mapped | Shopify share within mapped | Ratio |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ORD | 508 | 25.9% | 280 | 10.7% | 34.6% | 26.6% | 1.30 |
| PAY | 226 | 11.5% | 320 | 12.3% | 15.4% | 30.4% | 0.51 |
| STO | 226 | 11.5% | no section | | | | |
| EXT | 223 | 11.4% | no section | | | | |
| CAT | 172 | 8.8% | 125 | 4.8% | 11.7% | 11.9% | 0.99 |
| CUS | 129 | 6.6% | 35 | 1.3% | 8.8% | 3.3% | 2.65 |
| INV | 127 | 6.5% | 36 | 1.4% | 8.7% | 3.4% | 2.53 |
| MKS | 93 | 4.7% | 29 | 1.1% | 6.3% | 2.8% | 2.30 |
| MKT | 91 | 4.6% | 16 | 0.6% | 6.2% | 1.5% | 4.08 |
| CNT | 71 | 3.6% | 37 | 1.4% | 4.8% | 3.5% | 1.38 |
| CHN | 50 | 2.6% | 175 | 6.7% | 3.4% | 16.6% | 0.21 |
| CFG | 44 | 2.2% | no section | | | | |

**Sensitivity.** With the held pages in place of the sitemap, no mapped share moves by more than 1 point (ORD 26.6% to 27.5%). With Finance mapped to PAY, Shopify's PAY share within mapped is 36.0% (412 of 1,145).

**Readings** (thresholds of 0.67 and 1.5 are *an assumption*, chosen for this note):
- *A reading:* thin against Shopify's own weight are CHN (0.21) and PAY (0.51). Deep are MKT (4.08), CUS (2.65), INV (2.53) and MKS (2.30). ORD (1.30), CNT (1.38) and CAT (0.99) are near Shopify's weight. STO, EXT and CFG can't be compared: no section of Shopify's manual names them.
- *A reading:* by this proxy, the domain's depth on money and country is about Shopify's own. PAY and MKS hold 319 rows (16.3%), against Payments and Markets' 349 pages (13.4%). Counting EXT's three money records too (DR-EXT-1 to DR-EXT-3, 89 rows) gives 408 rows (20.8%), against 588 pages (22.6%) that also count Finance, Taxes and International sales tools. So the three-fold weight measured in the architecture trace does not appear in the depth of the domain's rows. It was the trace's.
- *A reading:* the channel is thin twice over. Shopify places POS (320) and the Online Store (109) as sales channels, and neither maps by name. CHN holds 50 rows, 9 of them resting on one capture made for S-02 (section 3).

**Where the proxy fails:**
- **A page is not a row.** A help page explains a task to a merchant. A domain row is one field, state, rule or actor. The largest sections weigh Shopify's own services and catalogues, not records. Of Payments' 320 pages, 241 are Shopify Payments, a service Shopify runs. Of POS's 320, 137 are hardware. Of Flow's 230, 202 are its reference, one page a trigger, condition or action. Themes take 63 of the Online Store's pages, and marketplaces 59 of Sales channels'. (The second level of each section: `python3 -I` over `sitemap-leaves.jsonl`, the sixth path segment, as in the command below.)
- **The mechanisms aren't in the merchant's manual.** Staff permissions (DR-STO-4: 134 rows), webhooks, app installs and scopes (EXT), and plan limits (CFG) are documented for developers on shopify.dev. Their 493 rows (25.2%) have no section to compare with. [`STATE.md`](../../STATE.md)'s criterion 5 names "the size of the same area in Shopify's own schema" as the measure. That measure is not made here: the brief set the help center.
- **Names miss where Shopify cuts differently.** Finance (Balance 38, Bill Pay 21, Capital 17, Credit 10) bears on PAY's balance. International sales tools (managed markets 22, pricing 15, duties 9) bears on MKS. Your account holds billing (42, which bears on plans) and users (33, staff). None maps by name, so the mapped shares under-weight Shopify on PAY, MKS, STO and CFG.
- **Six in ten of Shopify's pages have no hub at all** (1,553 of 2,606): Flow, Analytics, Inbox, Taxes, B2B, Online Store and others. They are not thin hubs. They are areas the domain's records don't read before GM (section 1, hit 9).

**The command** (prints both tables, the sensitivity and the money rows):

```sh
python3 -I - /home/user/observed-sh <<'EOF'
import csv, json, sys, collections
csv.field_size_limit(10**9)
HC = f"{sys.argv[1]}/structures/shopify/help-center/help.shopify.com@en-ar"
T = ["actors", "events", "extensions", "fields", "records", "rules", "settings", "states"]
dom, rec = collections.Counter(), collections.Counter()
for t in T:
    for r in csv.DictReader(open(f"studies/class-model/domain/{t}.tsv", newline=""), delimiter="\t"):
        dom[r["id"].split("-")[1]] += 1
        rec[r["id"] if t == "records" else r["record"]] += 1
menu = None
for line in open(f"{HC}/routes-en.jsonl"):
    r = json.loads(line); m = r.get("menu")
    if isinstance(m, list) and m and str(m[0].get("url", "")).startswith("/en/manual/"):
        menu, at = [(nd["title"], nd["url"]) for nd in m], r["at"]; break
site = {r["textContent"] for r in map(json.loads, open(f"{HC}/sitemap-leaves.jsonl"))
        if r["nodeName"] == "loc" and r["at"].startswith("https://help.shopify.com/sitemap-en.xml#")}
held = {json.loads(l)["at"].split("#")[0] for l in open(f"{HC}/routes-en.jsonl")}
cnt = lambda urls, p: sum(1 for u in urls if u == "https://help.shopify.com" + p or u.startswith("https://help.shopify.com" + p + "/"))
MAP = {"Payments": "PAY", "Order management and fulfillment": "ORD", "Shopify Checkout": "ORD", "Products": "CAT",
       "Inventory and locations": "INV", "Customers": "CUS", "Markets": "MKS", "Custom data": "CNT",
       "Discounts": "MKT", "Sales channels": "CHN"}
man = sum(1 for u in site if u.startswith("https://help.shopify.com/en/manual/"))
print("menu row:", at, "| entries", len(menu), "| manual pages: sitemap", man,
      "held", sum(1 for u in held if u.startswith("https://help.shopify.com/en/manual/")))
sec = [(t, u, cnt(site, u), cnt(held, u), MAP.get(t, "")) for t, u in menu]
for s in sec: print(*s, sep="\t")
sh, shh = collections.Counter(), collections.Counter()
for t, u, s, h, hub in sec:
    if hub: sh[hub] += s; shh[hub] += h
ms, md, tot = sum(sh.values()), sum(dom[h] for h in sh), sum(dom.values())
print("mapped pages", ms, "of", man, "| rows on mapped hubs", md, "of", tot)
for h, n in dom.most_common():
    if h in sh:
        print(h, n, f"{100*n/tot:.1f}", sh[h], f"{100*sh[h]/man:.1f}", f"{100*n/md:.1f}", f"{100*sh[h]/ms:.1f}",
              f"{(n/md)/(sh[h]/ms):.2f}", sep="\t")
    else:
        print(h, n, f"{100*n/tot:.1f}", "no section", sep="\t")
print("held instead:", {h: round(100*shh[h]/sum(shh.values()), 1) for h in shh})
fin = next(s for t, u, s, h, hub in sec if t == "Finance")
print("Finance under PAY:", sh["PAY"] + fin, "of", ms + fin, f"{100*(sh['PAY']+fin)/(ms+fin):.1f}")
print("EXT money records:", {r: rec[r] for r in ("DR-EXT-1", "DR-EXT-2", "DR-EXT-3")}, "| DR-STO-4:", rec["DR-STO-4"])
sub = collections.defaultdict(collections.Counter)
for u in site:
    p = u.split("/")
    if len(p) > 6 and p[4] == "manual": sub[p[5]][p[6]] += 1
for s in ("payments", "sell-in-person", "shopify-flow", "online-store", "online-sales-channels", "finance",
          "international", "your-account"):
    print(s, sub[s].most_common(4))
EOF
```

## 3. Domain rows resting on an early subject's decision

**The result.** None of the 1,960 rows cites a subject's decision or a register: no S-01 to S-11, no register row such as S01-D1 or S02-E3, no "Decision <n>", no [`decision-1.md`](../subjects/S-01/decision-1.md), and no path under [`studies/subjects/`](../subjects). That holds for every column of the eight tables (the platform cells read without their evidence) and for every line of the parts' and reviews' notes.

*A reading, and where this measure fails:* the zero is enforced, so it is no sign that subjects shaped no row. [`method/check_domain.py`](../../method/check_domain.py) (`OUTSIDE`, L502 to L509) fails any row's own text or `notes.md` that names a subject's id, "a Decision <n>" or the plan's gates, and [`briefs/DR-domain.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/briefs/DR-domain.md?plain=1#L101) L101 tells the agents so. A citation search can't see a decision's influence on a row by construction. What it can see is the subjects' evidence that reached the rows.

**What the rows do cite of the subjects: 50 rows (2.6%).** None cites a decision. 40 cite in their `evidence` a capture run made for S-01 or S-02 in this repository's [`evidence/product-class/runs/`](../../evidence/product-class/runs). 14 are discussed in notes that cite a statement S-01 or S-02 collected; 4 rows do both. The fact in each is the platform's. The route to it was a subject's question. Each row is a suspect link, as the brief defines one: to be checked again against the evidence, not removed. They are listed in [`upward-pull-suspects.tsv`](upward-pull-suspects.tsv), one line per row and citation.

| Hub | Rows | Through a capture run | Through a statement | Ids |
| --- | --- | --- | --- | --- |
| STO | 11 | 8 | 4 | DR-STO-2, DRA-STO-4, DRA-STO-104, DRA-STO-106, DRF-STO-11, DRF-STO-14, DRF-STO-15, DRR-STO-23, DRR-STO-31, DRR-STO-32, DRR-STO-35 |
| CHN | 9 | 9 | 0 | DRF-CHN-1, DRF-CHN-2, DRF-CHN-3, DRF-CHN-5, DRF-CHN-8, DRF-CHN-9, DRR-CHN-1, DRR-CHN-2, DRS-CHN-4 |
| EXT | 8 | 8 | 0 | DRA-EXT-1, DRF-EXT-2, DRF-EXT-3, DRF-EXT-5, DRF-EXT-6, DRS-EXT-1, DRS-EXT-2, DRX-EXT-2 |
| MKS | 7 | 5 | 4 | DR-MKS-1, DRF-MKS-12, DRF-MKS-13, DRR-MKS-2, DRR-MKS-8, DRR-MKS-18, DRT-MKS-2 |
| PAY | 7 | 4 | 3 | DRR-PAY-1, DRR-PAY-13, DRR-PAY-15, DRR-PAY-16, DRR-PAY-26, DRR-PAY-30, DRR-PAY-69 |
| ORD | 5 | 5 | 1 | DR-ORD-6, DRF-ORD-536, DRR-ORD-530, DRT-ORD-509, DRT-ORD-510 |
| CFG | 3 | 1 | 2 | DRS-CFG-1, DRT-CFG-6, DRX-CFG-1 |
| CAT, CUS, INV, MKT, CNT | 0 | | | |

By subject: S-01 is cited by 21 rows and S-02 by 30 (DR-MKS-1 cites both). The runs cited, by rows: [`20261027T082631Z-s02-a3-bigcommerce-sources`](../../evidence/product-class/runs/20261027T082631Z-s02-a3-bigcommerce-sources) 12, [`20261012T104936Z-s01-sources`](../../evidence/product-class/runs/20261012T104936Z-s01-sources) 10, [`20261013T053949Z-s01-bigcommerce-help-founder-machine`](../../evidence/product-class/runs/20261013T053949Z-s01-bigcommerce-help-founder-machine) 9, [`20261027T111455Z-s02-a2-sources-batch-1`](../../evidence/product-class/runs/20261027T111455Z-s02-a2-sources-batch-1) 4, [`20261027T121854Z-s02-a2-sources-batch-3`](../../evidence/product-class/runs/20261027T121854Z-s02-a2-sources-batch-3) 3, [`20261027T115127Z-s02-a2-sources-batch-2`](../../evidence/product-class/runs/20261027T115127Z-s02-a2-sources-batch-2) 2, [`20261027T135846Z-s02-a2-sources-batch-4`](../../evidence/product-class/runs/20261027T135846Z-s02-a2-sources-batch-4) 1.

- *A reading:* all nine CHN rows rest for BigCommerce on one capture made for S-02, "what a market is", and S-02's reading takes BigCommerce's market as its storefront channel ([`domain/parts/DR-MKS-1/notes.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/domain/parts/DR-MKS-1/notes.md?plain=1#L31) L31). If that framing carried into the channel's rows, it would show there.
- **Which row a notes line is about** is *a reading*, made line by line, and the command holds it as a table. Six notes lines cite a subject's statement but name no row. Two concern a whole part's reading: [`DR-STO-4/notes.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/domain/parts/DR-STO-4/notes.md?plain=1#L19) L19, where BigCommerce's permissions are read from one statement, S02-BC-348 (3 of the part's 134 rows hold a BigCommerce cell), and [`DR-STO-5/notes.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/domain/parts/DR-STO-5/notes.md?plain=1#L9) L9, S02-BC-346. The other four record a statement left unused or routed to another hub: [`DR-MKS-1/notes.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/domain/parts/DR-MKS-1/notes.md?plain=1#L52) L52, [`DR-ORD-6/notes.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/domain/parts/DR-ORD-6/notes.md?plain=1#L54) L54 and L55, and [`DR-PAY-1/notes.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/00b9df1b485a3aa18001c5291ff7f5b91c448142/studies/class-model/domain/parts/DR-PAY-1/notes.md?plain=1#L143) L143.
- **The overlap with the planned migration:** these rows' runs are among the 19 runs of this repository whose 777 citing rows the domain's migration moves to their home repositories ([`STATE.md`](../../STATE.md), queue item 1).

**Where a subject's decisions do meet the rows: the other direction, outside the brief's columns.** The trace at [`3c157cb6`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2) (out of the tree) holds 188 rows for S-01's and S-02's register rows. 24 of them state "none". The other 164 are links (S-01 60, S-02 104) to 109 domain ids. By hub, these are PAY 47, MKS 22, STO 16, ORD 8, CFG 8, EXT 5, CUS 2 and INV 1, so money and country are 69 of the 109. Of the links, 24 are `binds`, on 21 ids (MKS 8, PAY 4, ORD 4, STO 4, EXT 1), from S01-E3, S01-E4, S02-D1 to S02-D7 and S02-E1 to S02-E4. 9 of the 109 are among the 50 above. These are decisions resting on rows, not rows resting on decisions, so they are not in the suspects' file. Where a decision has changed, requirements tools mark exactly these links suspect: Decision 1 has been open since 15 December, and S-02's D9 has been a product gap since 14 December. They are listed by this command:

```sh
git show 3c157cb6:architecture/depends.tsv | python3 -I -c "
import sys, csv, collections
a = [x for x in csv.DictReader(sys.stdin, delimiter='\t') if x['decision_key'].startswith(('S01', 'S02'))]
r = [x for x in a if x['domain_id'].startswith('DR')]
ids = {x['domain_id'] for x in r}; b = {x['domain_id'] for x in r if x['rests_as'] == 'binds'}
print(len(a), 'rows,', len(a) - len(r), 'none')
print(len(r), collections.Counter(x['decision_key'][:3] for x in r), len(ids), collections.Counter(i.split('-')[1] for i in ids))
print(len([x for x in r if x['rests_as'] == 'binds']), len(b), collections.Counter(i.split('-')[1] for i in b))
print(sorted({x['decision_key'] for x in r if x['rests_as'] == 'binds'}))
for x in sorted(r, key=lambda x: (x['domain_id'], x['decision_key'])): print(x['domain_id'], x['decision_key'], x['rests_as'], sep='\t')"
```

**Where the subjects' statements enter the reading:** the selections. The distinct S-01 and S-02 statement ids in each `domain/select/*-statements.tsv`, against its lines, are MKS 26 of 382, PAY 25 of 2,221, CUS 13 of 561, CFG 8 of 466, ORD-B 8 of 1,353, STO 6 of 560, OMM 5 of 797 and money's EXT 1 of 859. None are in CAT, CHN, CNT, EXT-B, INV, MKT or ORD-A (`for f in studies/class-model/domain/select/*-statements.tsv; do echo "$f $(grep -v '^#' $f | tail -n +2 | wc -l) $(grep -oE '\bS0[12]-[A-Z]{2}-[0-9]+' $f | sort -u | wc -l)"; done`).

**The command** (writes [`upward-pull-suspects.tsv`](upward-pull-suspects.tsv), and prints the counts and the notes lines that name no row):

```sh
python3 -I - > studies/class-model/upward-pull-suspects.tsv <<'EOF'
import csv, glob, re, sys, collections
csv.field_size_limit(10**9)
T = ["actors", "events", "extensions", "fields", "records", "rules", "settings", "states"]
D = "studies/class-model/domain"
PLAT = {"shopify", "salla", "zid", "woocommerce", "bigcommerce"}
DECISION = re.compile(r"(?<![\w-])S-?(?:0[1-9]|1[01])(?![\w]|-[A-Z]{2}-)|\bS0\d-(?:D|E|F|M|R)\d+\b|\b[Dd]ecision \d+\b|"
                      r"decision-1\.md|studies/subjects/|register(?:-reread)?\.tsv")
RUN = re.compile(r"evidence/product-class/runs/(\d{8}T\d+Z-(s0\d)-[^/\s]*)")
STMT = re.compile(r"\bS0\d-(?:SH|SA|ZD|WC|BC)-\d+\b")
# which rows a notes line's citation is about (a reading, line by line); [] where the line names none
NOTES = {("parts/DR-CFG-1/notes.md", 97): ["DRT-CFG-6"], ("parts/DR-CFG-2/notes.md", 45): ["DRS-CFG-1"],
         ("parts/DR-CFG-2/notes.md", 51): ["DRS-CFG-1"], ("parts/DR-CFG-2/notes.md", 67): ["DRS-CFG-1"],
         ("parts/DR-EXT-2/notes.md", 123): ["DRR-PAY-13"], ("parts/DR-MKS-1/notes.md", 31): ["DR-MKS-1"],
         ("parts/DR-MKS-1/notes.md", 33): ["DRR-MKS-2"], ("parts/DR-MKS-1/notes.md", 52): [],
         ("parts/DR-MKS-2/notes.md", 26): ["DRF-MKS-12"], ("parts/DR-MKS-2/notes.md", 27): ["DRF-MKS-13"],
         ("parts/DR-ORD-6/notes.md", 54): [], ("parts/DR-ORD-6/notes.md", 55): [],
         ("parts/DR-ORD-6/notes.md", 68): ["DRR-ORD-530"], ("parts/DR-PAY-1/notes.md", 143): [],
         ("parts/DR-PAY-2/notes.md", 105): ["DRR-PAY-16", "DRR-PAY-26"], ("parts/DR-STO-1/notes.md", 47): ["DRA-STO-4"],
         ("parts/DR-STO-4/notes.md", 19): [], ("parts/DR-STO-4/notes.md", 62): ["DRA-STO-106", "DRR-STO-23", "DRR-STO-35"],
         ("parts/DR-STO-5/notes.md", 9): []}
ids, out, unplaced = {}, [], []
for t in T:
    for r in csv.DictReader(open(f"{D}/{t}.tsv", newline=""), delimiter="\t"):
        ids[r["id"]] = t
        for k, v in r.items():
            v = v or ""
            v = v.split(" | ")[0] if k in PLAT else re.sub(r"%[0-9A-F]{2}", "", v) if k == "evidence" else v
            for m in DECISION.finditer(v):
                out.append((r["id"], t, f"a decision or register: {m.group(0)}", f"{D}/{t}.tsv, column {k}"))
        for run in sorted({m.group(1) for m in RUN.finditer(r["evidence"] or "")}):
            out.append((r["id"], t, f"{'S-01' if '-s01-' in run else 'S-02'}'s capture run {run}", f"{D}/{t}.tsv, column evidence"))
for p in sorted(glob.glob(f"{D}/parts/*/notes.md") + glob.glob(f"{D}/review/*.md")):
    rel = p[len(D) + 1:]
    for n, line in enumerate(open(p, encoding="utf-8"), 1):
        dec, st = [m.group(0) for m in DECISION.finditer(line)], sorted(set(STMT.findall(line)))
        rn = sorted({m.group(1) for m in RUN.finditer(line)})
        if not (dec or st or rn):
            continue
        if (rel, n) not in NOTES:
            sys.exit(f"unadjudicated notes line: {rel} L{n}")
        cites = [f"a decision or register: {d}" for d in dec]
        if st:
            cites.append(f"{'S-01' if st[0].startswith('S01') else 'S-02'}'s statement{'s' if len(st) > 1 else ''} " + ", ".join(st))
        cites += [f"{'S-01' if '-s01-' in x else 'S-02'}'s capture run {x}" for x in rn]
        if not NOTES[(rel, n)]:
            unplaced.append((rel, n, "; ".join(cites)))
        out += [(rid, ids[rid], c, f"{D}/{rel} L{n}") for rid in NOTES[(rel, n)] for c in cites]
key = lambda o: (o[0].split("-")[1], o[0].split("-")[0], int(o[0].split("-")[2]), o[3], o[2])
w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
w.writerow(["id", "hub", "table", "cites", "where"])
for o in sorted(set(out), key=key):
    w.writerow([o[0], o[0].split("-")[1], o[1], o[2], o[3]])
rows = {o[0] for o in out}
kind = collections.defaultdict(set)
for o in out:
    kind["decision" if o[2].startswith("a decision") else "run" if "run" in o[2] else "statement"].add(o[0])
print(f"rows {len(rows)} of {len(ids)}; by hub {dict(sorted(collections.Counter(r.split('-')[1] for r in rows).items()))}; "
      f"a decision {len(kind['decision'])}, a capture run {len(kind['run'])}, a statement {len(kind['statement'])}", file=sys.stderr)
for u in unplaced:
    print("notes line naming no row:", *u, file=sys.stderr)
EOF
```
