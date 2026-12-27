# The frame proposed in place of "the class first": needs fitted against a benchmark, need by need

**For the founder's go** (`STATE.md`, "Resume here", item 0). A change to the frame needs it (`PLAN.md`, section 9). Nothing here is in force until then. Its first version (commit `c9097585`) was reviewed independently (`studies/class-model/review-frame.md`: 8 blocking findings and 6 minor, RF-1 to RF-14); this version takes each, and names where. Written 27 December 2026.

## 1. What failed

- **Fact** (step 6's run logs, `domain/review/shopify-not-held-run1.tsv` to `run13.tsv`): of 811 needs another platform holds and Shopify was marked as not holding, Shopify meets 585 (72%) once asked how: 399 held, 186 through an item another row already holds. Some of the 585 are partial (RF-9): a reading of the notes finds about 59, and nothing records them yet. In 534 of the 585 (91%), Shopify's words differ from the row's (R-13, RF-14).
- **Fact:** a row was `established` only when two or more counted platforms agreed on its meaning (`method/domain_merge.py`, `compute_status`), and rows were written as one platform's mechanism (a permission for working hours, a setting to show the recipient), not as the need behind it. An absence was shown for a mechanism (no permission, no topic) and read as the need's (RF-8).
- **Fact:** the founder's brief of 12 December asked how the five platforms contribute "rather than assuming equal voting" (`founder-messages/2026-12-12-domain-foundation.md`, point 3). It was built as a vote by role. The framing of 26 December marked "the evidence is the reference" and product line engineering "in place" when they were not (`reports/lifecycle-framing.md`, rows 20 and 34, corrected).

## 2. The frame

The problem has a known shape: one mature package against which a class's needs are checked, with other systems that reveal what it misses. Requirements engineering for package-based systems treats it as fit-gap analysis (Rolland & Prakash 2000), and names the region's misfits as what other exemplars expose (Soh, Kien & Tay-Yap 2000). The frame takes it whole (RF-3, the review's check 5).

1. **A need is a goal, free of any platform's implementation.** Each row of another platform's mechanism is restated by asking why it exists, and stopping at the first statement that names no platform's mechanism and covers every exemplar's item for it (goal refinement, van Lamsweerde 2001). The mechanisms stay linked beneath the need, as how it is met, apart from what it is (FORM's split between a capability and its implementation, Kang et al. 1998). Needs get ids of their own; the old rows and keys are kept as linked evidence (RF-7, RF-13).
2. **Shopify is the benchmark, read first.** Each need gets a fit class against Shopify (RF-3, RF-5, RF-9, RF-12):
   - **fits as it stands:** its core model holds it;
   - **fits by configuration:** a setting, Flow, custom data, a theme;
   - **fits by an extension it names:** an app of its own or a partner's, named on its own pages for this need, or shown in a capture;
   - **partial fit:** it meets part of the need; the part it doesn't meet is recorded;
   - **buildable only:** no fit, but its boundary resources (APIs, Functions, app extensions; Ghazawneh & Henfridsson 2013) give the slot. It counts as a slot, not a fit, and the need stays on the gap list;
   - **gap:** none of these, after a second reader's search in Shopify's words as well as the need's (RF-10).

   A fit is evidence of where a mature platform places a need, never Sharrwah's design.
3. **The other platforms reveal needs and misfits.** Each item they hold is read for its need, and each need against the benchmark. Where Shopify's fit is partial or a gap, they show what the region needs. Which platforms hold a need is recorded as evidence, never computed into a status (RF-1).
4. **What is common is Sharrwah's scoping decision, never a count.** A need is common (mandatory), optional or alternative in Sharrwah's product line, FODA's terms (Kang et al. 1990), decided as product line scoping decides it (Schmid 2002). A difference among the platforms becomes a variant of Sharrwah's need only with a market cause, a named rule or a market's practice; otherwise it is a design alternative for architecture to weigh (RF-1, RF-2). Variants are documented with their binding and realization (Pohl et al. 2005; Svahnberg et al. 2005).
5. **Absence is a mechanism's, never a need's.** A complete list shows a mechanism absent; the need behind it is read for its fit. The 71 rows shown absent are read again for the need (RF-8).
6. **No maturity measure is claimed** (RF-4). What the records can hold is the fit class of each need against Shopify, read for Shopify only, which bounds the cost; its reliability is measured by a second reader (Cohen's kappa against 0.61), as the kinds were. How general Shopify's items are (one item meeting several needs) is counted on the restated needs, not the old rows, and classified for the 91 rows logged before the kind was asked (RF-6).

## 3. The founder's rows it changes, and keeps (RF-11)

- **Superseded:** the row of 12 December, "the platforms witness by role" (`decisions-in-force.tsv`, row 35), and the row of 14 December that counts a holder only within its role (row 41). The clause "what Shopify and Salla share always kept" needs no rule: anything Shopify fits is in scope, whatever the others hold.
- **Restated:** the row of 14 December, the baseline re-based on the class (row 49): "A decision is read against the needs the class serves, each fitted against Shopify first." Its other clauses stand: a need no reference meets is a possible product gap, isolated; a country is held as the class holds it.
- **Kept, read under this frame:** the intent of 29 October, Sharrwah growing into the class's full maturity, its extent from the class: "what the class establishes" reads as the needs the class serves, scoped by Sharrwah, and its slots as the fits by extension and the buildable ones; and G0's answer of 12 October, the business model let come from the evidence.

## 4. What changes, in one change (`STATE.md`, "Resume here", item 0)

The agents' path made clean first (`reports/agent-path-inventory.tsv`), every place the review lists (`review-frame.md`, check 4): `CLAUDE.md` and `PLAN.md` (section 1's "class first" and safe shore, section 6's steps 2, 3 and 6 and the narrowing test); the design's sections 3 and 15 and `DR-domain.md`'s statuses; `method/domain_merge.py`'s status functions with `roles.tsv`; the plan's cause step, restated without agreement; the GM materials where they rest on `established` (`architecture/plan.md`, `fitness-test.md` and `fitness-recomputed.md`'s E3 and E4), marked for item 1b. Then the design, the brief, the merge and the check together; the needs restated, with a second reader on the restatement; every row migrated; GM's counts measured under it. Inspected before it runs (`PLAN.md`, section 3).

## 5. Its risks, and their controls

- **Shopify's placement taken as Sharrwah's by default.** *Control, measured:* for each need, whether Sharrwah's design copies Shopify's placement is recorded, and every copy is listed beside any exemplar's different placement, for architecture to decide (RF-3).
- **A regional need lost because Shopify meets it differently or in part.** *Control:* the partial-fit class records the part not met; the exemplars' items are read for it.
- **Restating rows as needs done unreliably.** *Control:* the stopping rule of section 2.1, and a second reader on a seeded sample, kappa against 0.61, before the migration runs on all rows.
- **"Buildable" read as met.** *Control:* it is a slot, not a fit, and keeps the need on the gap list.

## 6. Sources

Checked by the review against a public copy: FODA. The others are from the reviewer's and the coordinator's knowledge of them, without a copy here.
- K. C. Kang, S. G. Cohen, J. A. Hess, W. E. Novak, A. S. Peterson, *Feature-Oriented Domain Analysis (FODA) Feasibility Study*, CMU/SEI-90-TR-21, 1990.
- K. C. Kang, S. Kim, J. Lee, K. Kim, E. Shin, M. Huh, "FORM: A feature-oriented reuse method with domain-specific reference architectures", *Annals of Software Engineering* 5, 1998.
- A. van Lamsweerde, "Goal-oriented requirements engineering: a guided tour", *Proceedings of the 5th IEEE International Symposium on Requirements Engineering*, 2001.
- C. Rolland, N. Prakash, "Bridging the gap between organisational needs and ERP functionality", *Requirements Engineering* 5(3), 2000.
- C. Soh, S. S. Kien, J. Tay-Yap, "Cultural fits and misfits: is ERP a universal solution?", *Communications of the ACM* 43(4), 2000.
- K. Schmid, "A comprehensive product line scoping approach and its validation", *Proceedings of the 24th International Conference on Software Engineering*, 2002.
- K. Pohl, G. Böckle, F. van der Linden, *Software Product Line Engineering*, Springer, 2005.
- M. Svahnberg, J. van Gurp, J. Bosch, "A taxonomy of variability realization techniques", *Software: Practice and Experience* 35(8), 2005.
- A. Ghazawneh, O. Henfridsson, "Balancing platform control and external contribution in third-party development: the boundary resources model", *Information Systems Journal* 23(2), 2013.
- ISO/IEC/IEEE 29148:2018, *Requirements engineering*.
