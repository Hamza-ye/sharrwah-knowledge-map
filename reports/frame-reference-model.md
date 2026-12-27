# The frame proposed in place of "the class first": a reference model, read need by need

**For the founder's go** (`STATE.md`, "Resume here", item 0). A change to the frame needs it (`PLAN.md`, section 9). Nothing here is in force until then, and it is reviewed independently first. Written 27 December 2026.

## 1. What failed, and why the old frame let it

- **Fact** (step 6, `domain/review/shopify-not-held-run1.tsv` to `run13.tsv`): of 811 needs another platform holds and Shopify was marked as not holding, Shopify meets 585 (72%) once asked how: 399 held, 186 through an item another row already holds. In every counterpart found, Shopify's words differed from the row's.
- **Fact:** a row was `established` only when two or more counted platforms agreed on its meaning (`method/domain_merge.py`, `compute_status`), and the rows were written as one platform's mechanism (a permission for working hours, a setting to show the recipient), not as the need behind it.
- **Fact:** the founder's brief of 12 December asked how the five platforms contribute "rather than assuming equal voting" (`founder-messages/2026-12-12-domain-foundation.md`, point 3). It was built as a vote by role. The framing of 26 December marked "the evidence is the reference" and product line engineering "in place" (`reports/lifecycle-framing.md`, rows 20 and 34), when what was in place was a comparison.
- ***A reading:*** "the class first" names whose evidence counts, not what the model is. Read as a census of the class, it made each platform's mechanism a row and agreement the test. In established practice several exemplars feed one domain model by their needs, and none votes (Kang et al. 1990; Pohl et al. 2005).

## 2. The frame, in established terms

1. **The unit is the need.** Each row states a stakeholder need, platform-neutral, in ISO/IEC/IEEE 29148's sense; a platform's item is evidence of a need, never a mechanism to copy. This is domain requirements engineering (Pohl et al. 2005): the domain's requirements are analysed once, for commonality and variability, from the exemplars.
2. **One reference model, read first.** Shopify's platform is the class's reference: the mature, general-purpose instance whose architecture a reference architecture is derived from, as reference architectures are derived from successful existing systems (Cloutier et al. 2010; Angelov et al. 2012). Each need is read first as how Shopify meets it, and at which layer: its core model, its configuration, its extension model (the boundary resources it offers third parties: APIs, Functions, Flow, custom data; Ghazawneh & Henfridsson 2013), a partner's app it names, or a service outside it (the four realization kinds of 27 December, with the extension model added).
3. **The other references reveal needs and variation.** Salla, Zid, WooCommerce and BigCommerce are exemplars: each item they hold is read for the need behind it, and that need is read against the reference. Where the region differs, the difference is a variant of the need. A need no reference meets is a possible product gap, isolated (unchanged).
4. **Variability, not agreement.** A need is common, optional or variant, as domain analysis classifies features (Kang et al. 1990), and its variation is documented as variation points and variants with their binding time and realization (Pohl et al. 2005, the orthogonal variability model; Svahnberg et al. 2005). No need waits on two platforms agreeing.
5. **Maturity is measured, not mechanisms counted.** A mature platform absorbs variety at its periphery, through stable interfaces, while its core stays general (Baldwin & Woodard 2009). So a platform that meets a need with a dedicated feature, and another that meets it with a general mechanism or an extension point, are not two votes: the general mechanism is the evidence for the architecture. Two measures from the records:
   - **the layer** at which each platform meets each need (core, configuration, extension point, partner's app, outside, none);
   - **the generality** of the reference's item: how many needs one item meets (step 6's 57 rows met by "a broader item" are the first measure of it; Rahm & Bernstein 2001 name this a one-to-many correspondence).

## 3. What it changes, and what it keeps

- **Changes** (the design's section 16, then the brief, template, merge and check together, every row migrated, `PLAN.md` sections 1 and 6 and `CLAUDE.md` restated): rows restated as needs where they name one platform's mechanism; the status becomes the need's variability; the realization records the layer, the extension model included; the role-weighted count and the agreement rule go; GM's counts are measured under it. The founder's row of 12 December ("the platforms witness by role") is superseded.
- **Keeps:** the evidence rules (a fact at a commit, a reading or an assumption); the product-gap list; the domain's records and their keys; the realization kinds; the second-reader measures.

## 4. Its risks, and their controls

- **Shopify's shape becomes Sharrwah's by default** (this register's F2 of 31 October named it; its rules had no measure and are removed). *Control:* the reference shows where a need is met and how general the mechanism is; where Sharrwah places it (core, configuration or extension) is decided in architecture against its own markets. Shopify meeting a need through an app is evidence that the need fits at the periphery, not a decision that Sharrwah's core leaves it out.
- **A regional need is lost because the reference meets it differently.** *Control:* every exemplar's item is read for its need, and a need the reference meets only partly keeps its variant.
- **Restating rows as needs is a reading.** *Control:* a second reader on a seeded sample, with its agreement measured (Cohen's kappa against 0.61), as for the kinds; and the meaning judgement's own measure (risk F9).

## 5. Sources

- K. C. Kang, S. G. Cohen, J. A. Hess, W. E. Novak, A. S. Peterson, *Feature-Oriented Domain Analysis (FODA) Feasibility Study*, CMU/SEI-90-TR-21, 1990.
- K. Pohl, G. Böckle, F. van der Linden, *Software Product Line Engineering*, Springer, 2005.
- M. Svahnberg, J. van Gurp, J. Bosch, "A taxonomy of variability realization techniques", *Software: Practice and Experience* 35(8), 2005.
- R. Cloutier, G. Muller, D. Verma, R. Nilchiani, E. Hole, M. Bone, "The concept of reference architectures", *Systems Engineering* 13(1), 2010.
- S. Angelov, P. Grefen, D. Greefhorst, "A framework for analysis and design of software reference architectures", *Information and Software Technology* 54(4), 2012.
- C. Y. Baldwin, C. J. Woodard, "The architecture of platforms: a unified view", in A. Gawer (ed.), *Platforms, Markets and Innovation*, Edward Elgar, 2009.
- A. Ghazawneh, O. Henfridsson, "Balancing platform control and external contribution in third-party development: the boundary resources model", *Information Systems Journal* 23(2), 2013.
- E. Rahm, P. A. Bernstein, "A survey of approaches to automatic schema matching", *The VLDB Journal* 10(4), 2001.
- ISO/IEC/IEEE 29148:2018, *Requirements engineering*.
