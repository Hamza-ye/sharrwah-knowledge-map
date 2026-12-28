# The frame proposed in place of "the class first": the class's needs, each fitted against Shopify as the benchmark

**Go given on 27 December** (`founder-decisions.tsv` row 59; the four axes a reading aid only). In force from that row; the change runs in parts (`STATE.md`, "Resume here", item 0). Reviewed independently: the first version (`c9097585`) drew RF-1 to RF-14, the second (`6c43b7b1`) a re-check, RF-15 to RF-25, and the third (`246037e4`) a second re-check, RF-26 to RF-30 (`studies/class-model/review-frame.md`). This version takes each, and names where. Written 27 December 2026.

## 1. What failed

- **Fact** (step 6's run logs, `domain/review/shopify-not-held-run1.tsv` to `run13.tsv`): of 811 needs another platform holds and Shopify was marked as not holding, Shopify meets 585 (72%) once asked how: 399 held, 186 through an item another row already holds. Some of the 585 are partial: a reading of the notes finds about 59, and nothing records them yet (RF-9). In 534 of the 585 (91%), Shopify's words differ from the row's (R-13).
- **Fact:** a row was `established` only when two or more counted platforms agreed on its meaning (`method/domain_merge.py`, `compute_status`), and rows were written as one platform's mechanism (a permission for working hours, a setting to show the recipient), not as the need behind it. ***A reading*** (RF-25): most of the 71 rows shown absent are a mechanism's absence (a permission, a topic) where the capability exists; they are read again for the need.
- **Fact:** the founder's brief of 12 December asked how the five platforms contribute "rather than assuming equal voting" (`founder-messages/2026-12-12-domain-foundation.md`, point 3). It was built as a vote by role. The framing of 26 December marked "the evidence is the reference" and product line engineering "in place" when they were not (`reports/lifecycle-framing.md`, rows 20 and 34, corrected).

## 2. The frame

Requirements engineering for systems built on a mature package checks the organisation's needs against the package, need by need, and records each fit and gap (Rolland & Prakash 2000); where a package was built for another context, its misfits have known types and causes (Soh, Kien & Tay-Yap 2000). ***A reading:*** this work's shape is that one, with Shopify as the package and the other platforms showing where the region's needs differ.

1. **A need is a goal, free of any platform's implementation.** A row naming one platform's mechanism is restated by asking why the mechanism exists (goal refinement, van Lamsweerde 2001). ***This work's own rule*** (RF-21): stop at the first statement that names no platform's mechanism and covers every platform's item for it. The mechanisms stay linked beneath the need, as how it is met, apart from what it is (FORM's split, Kang et al. 1998). Needs get ids of their own; the old rows and keys stay as linked evidence (RF-13).
2. **Shopify is the benchmark, read first.** Each need gets its fit against Shopify in two fields (RF-22):
   - **the layer:** its core model; its configuration (settings, Flow, custom data, themes); an extension it names (an app of its own or a partner's); buildable on its boundary resources (APIs, Functions, app extensions; Ghazawneh & Henfridsson 2013); or none;
   - **the degree:** full, or partial with the part not met recorded.

   Every layer but "buildable" and "none" holds only where Shopify's own pages, or a capture, show that mechanism serving this need (RF-19); otherwise the need is buildable, or none. A fit is evidence of where a mature platform places a need, never Sharrwah's design.
3. **Three outcomes, kept apart** (RF-15):
   - **fitted:** Shopify meets it, fully or in part. In the model, its fit recorded. Where a partial fit's unmet part is met by another platform, that part is a misfit (RF-29);
   - **a misfit at Shopify:** Shopify meets it in part or not at all, and another platform meets it. In the model, as the class's need, with the platforms that meet it; never a product gap;
   - **a product gap:** no platform meets it, after a second reader's search in Shopify's words as well as the need's (RF-10). Isolated, as the founder's row of 14 December has it, and it never reshapes the baseline.

   "Buildable" is a layer, not a list.

   **A misfit or a partial fit is a verdict on Shopify, reached as step 6 reached its verdicts** (RF-26): the repository's guides, then the help center's tree under the topic, then the lookup in Shopify's words as well as the need's, in three phrasings or more. A second reader checks a seeded 10 of each part's misfits and partial fits; where it finds Shopify meeting 2 or more of them in full, every one of the part's is read again, as step 6 ruled.

   **A need of an operating model outside the class** (RF-28), such as a self-hosted store's server, installation or updates (WooCommerce's, `domain/references.tsv`), is restated for the need behind it under a platform-operated service. Where none remains, it is recorded as outside the class, neither a gap nor a misfit. This rests on the intent and the scope rows (lines 26 and 55: the class Shopify, Salla and Zid stand for), not on the four axes.
4. **Scope is the whole class; variability is classified, never counted** (RF-16, RF-17). Every need any platform meets is in scope: "Sharrwah rules out nothing the class shows" (the intent, 29 October), and "Scope is the class's capabilities" (16 December). Each need's variability is common, optional or alternative, FODA's terms (Kang et al. 1990), classified by engineering from the platforms' evidence, as the intent has it ("Engineering establishes from the references' evidence what is common"), under the founder's veto. Optional or alternative means the need varies, never that it is out; leaving a need out goes through the narrowing test (`PLAN.md`). Which platforms meet a need is evidence for the classification, never a vote: no count of platforms decides it, and the five are never counted alike. What Shopify and Salla share is always in scope, as every need the class serves is; its variability is classified from the evidence like any other need's (RF-27). A difference among the platforms is a variant of the need only with a market cause, a named rule or a market's practice; otherwise it is a design alternative for architecture (RF-2). Variants are documented with their binding and realization (Pohl et al. 2005; Svahnberg et al. 2005). Release order stays engineering's, from dependencies and risk (16 December); scoping techniques are used for that ordering only (Schmid 2002).
5. **Absence is a mechanism's, never a need's.** A complete list shows a mechanism absent; the need behind it is read for its fit (RF-8).
6. **No measure of a platform's maturity is claimed** (RF-4, RF-23). None established was found for this. The fit's layer and a count of how many needs one item meets are readings, whose reliability is measured by a second reader (Cohen's kappa against 0.61); the count is made on the restated needs (RF-6). "The class's full maturity" stays the intent's aim, the extent the class reaches, not a measure.
7. **Shopify's placement is never copied unexamined** (RF-3, RF-18). For every need whose design copies Shopify's placement, the other platforms' placements are read and recorded beside it, for architecture to decide. The cost falls in item 1b's estimate, a need at a time.

## 3. The founder's rows it changes, and keeps (RF-11, RF-17)

- **Row 35** (`decisions-in-force.tsv`; `founder-decisions.tsv` line 36, 12 December): "the platforms witness by role" is superseded. Its clause "what Shopify and Salla share always kept" stays, as a guard on scope: such a need is never left out (section 2.4; RF-27). The architecture plan's ruling it replaced, which counted the five alike, stays gone. **Its four axes** (operating model, tenancy relation, market scope, extension locus; `domain/references.tsv`), which it used to weigh the witnesses: whether they stay, as a lens for reading where and why the platforms differ, is the founder's.
- **Row 41** (line 42, 14 December), counting a holder only within its role: superseded.
- **Row 49** (line 50, 14 December), the baseline re-based on the class: its first clause restated as "A decision is read against the needs the class serves, each fitted against Shopify first, the benchmark." Its other clauses stand, each as written (RF-30): a need no platform meets is a possible product gap, isolated, never reshaping the baseline; a country is held as the class holds it; which money path a store uses is the store's, among the services open in its country; whether Sharrwah's own company operates a payments or balances service is the founder's; and the filter on what is researched stays. A misfit at Shopify that another platform meets is not a product gap.
- **Kept:** the intent of 29 October (line 26), whose "Engineering establishes from the references' evidence what is common" is section 2.4's classification, and "the class's full maturity" its aim; the scope of 16 December (line 55); and G0's answer of 12 October (line 3), the business model let come from the evidence. *Read as (28 December, `studies/class-model/findings.tsv` C-5): no business model was fixed in advance; the evidence shows the class's business models as options, each with what it needs from the platform, and the founder chooses among them when a decision would bind one.*

## 4. What changes, in one change (`STATE.md`, "Resume here", item 0)

The agents' path made clean first (`reports/agent-path-inventory.tsv`, with the method's files added: `method/domain_merge.py`, `check_domain.py`, `test_domain_check.py`, `domain/roles.tsv`, `domain/references.tsv`; RF-24), every place the review lists (`review-frame.md`, check 4): `CLAUDE.md` and `PLAN.md` (section 1's "class first" and safe shore; section 6's steps 2, 3 and 6, the narrowing test and the cause step, restated without agreement); the design's sections 3 and 15 and `DR-domain.md`'s statuses; the merge's status functions with `roles.tsv`; the GM materials where they rest on `established` (`architecture/plan.md`, `fitness-test.md` and `fitness-recomputed.md`'s E3 and E4), which left the working tree on 27 and 28 December (`HISTORY.md`) for item 1b to re-derive. Then the design, the brief, the merge and the check together; the needs restated, with a second reader on a seeded sample before the migration runs on all; every row migrated; GM's counts measured under it. Inspected before it runs (`PLAN.md`, section 3).

## 5. Its risks, and their controls

- **Shopify's placement taken as Sharrwah's by default.** *Control:* section 2.7, recorded and listed for architecture.
- **A regional need lost.** *Control:* the misfit outcome (section 2.3) keeps it in the model; the partial fit records the part not met.
- **Restating rows as needs done unreliably.** *Control:* the stopping rule, and a second reader on a seeded sample, kappa against 0.61, before the migration runs on all rows.
- **A fit claimed for any need through configuration or apps.** *Control:* section 2.2's condition: Shopify's pages or a capture must show the mechanism serving this need.

## 6. Sources

Checked by the review against a public copy: FODA. The others are from the reviewer's and the coordinator's knowledge of them, without a copy here; Soh et al. studied one package's misfits in one country's hospitals, and are cited for the types of misfit and their causes, not for other systems exposing them (RF-20).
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
