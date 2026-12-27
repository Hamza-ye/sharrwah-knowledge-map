# Review of the proposed frame (`reports/frame-reference-model.md`), at `c9097585`

An independent review under `studies/class-model/briefs/IN-frame-reference-model.md`. The reviewer made none of the proposal. 25 tool calls. Counts were run with `python3 -I` from `/home/user/capability-map`. Scripts were in the scratchpad, and no repository file other than this one was changed.

**Verdict.** The direction holds: the measure does show that Shopify was under-read, and that both the mechanism-shaped rows and the agreement rule played a part. The frame as written does not yet remove the cause. Its central step, one platform as "the reference model", is not what its sources say. "Met" has no bound once the extension model counts. Its maturity measures can't be computed from the records. And it keeps three mechanism- and agreement-shaped rules it doesn't name. Eight findings are blocking and five are minor.

## Check 1. The sources

| Source | Could I check it? | What the proposal says it says | What holds |
| --- | --- | --- | --- |
| Kang et al. 1990, FODA | **Checked**, from the SEI's public PDF (text extracted; the line numbers are the extract's) | Exemplars feed one model and none votes; needs are "common, optional or variant" | Partly. Features are "user-visible aspects or characteristics" (L73, L231), which supports a need-level unit, and the word "vote" never appears. But FODA's classes are "common (i.e., mandatory), alternative, and optional" (L1302), and "variant" never appears. Its commonality is presence across the domain's systems: "features that are common to all window managers" (L3254); "exploitation of commonality across related software systems" (L129). See RF-1. |
| Pohl, Böckle & van der Linden 2005 | Not checked against a copy. This is from my own knowledge, *a reading* | Domain requirements engineering, the OVM and binding time, applied to the exemplars' differences | The OVM documents the variability of the product line's own applications (here, Sharrwah's stores and markets), not the differences between competing vendors. See RF-2. |
| Svahnberg, van Gurp & Bosch 2005 | Not checked, from my own knowledge | Realization techniques and binding time | Holds. |
| Cloutier et al. 2010; Angelov et al. 2012 | Not checked, from my own knowledge, *a reading* | A reference architecture is derived from "the mature, general-purpose instance" | Not as stated. Both derive a reference architecture from several existing architectures in a domain (Cloutier: it "captures the essence of existing architectures", plural; Angelov: "classical" reference architectures are practice-proven across systems). Neither names one vendor's system as the reference. See RF-3. |
| Baldwin & Woodard 2009 | Not checked, from my own knowledge, *a reading* | A mature platform absorbs variety at its periphery, so maturity can be measured by layer and generality | Their claim is that a platform is a stable core with complements that vary. They define no maturity measure. The two measures are the proposal's own constructs. See RF-4. |
| Ghazawneh & Henfridsson 2013 | Not checked, from my own knowledge | Boundary resources: "APIs, Functions, Flow, custom data" | Boundary resources are the tools and rules a platform offers third-party developers. Flow and custom data are mostly merchant-facing configuration. See RF-12. |
| Rahm & Bernstein 2001 | Not checked, from my own knowledge | One-to-many correspondence | Holds as match cardinality (1:1, 1:n, n:1, n:m). It is a property of a match, not a measure of generality or maturity (RF-4, RF-6). |
| ISO/IEC/IEEE 29148:2018 | Not checked, from my own knowledge | A stakeholder need, platform-neutral | Broadly holds: requirements are to be implementation-free. But 29148 elicits needs from stakeholders. Here they are inferred from vendors' solutions, which the proposal rightly marks as a reading. |

## Check 2. The failure, and the counts

- **The counts agree** (fact, from the 13 run logs): 811 rows. 399 are held: 295 `held as itself`, 103 `held another way` and 1 `held, no kind fits`. 186 are `held in another row`. That makes 585, or 72.1%. 57 rows carry the kind `a broader item`. The rest are 155 `not held` and 71 `absent`.
- **The 57 is a floor, not a measure.** Only 95 of the 186 `held in another row` rows carry a kind (57 broader, 38 same item). The 91 in runs 2 to 6 carry none.
- **"In every counterpart found, Shopify's words differed from the row's" is false as stated.** I joined the run logs to the domain files by id. DRS-STO-3 has "active" against Shopify's "Active", and DRS-ORD-16 has "delivered" against "Delivered". 20 more overlap as substrings, such as DRF-PAY-70 ("the transaction's refund status" against "refund status"). The claim carries over the design's 27 rows of the migration's first part (`DR-domain-design.md`, section 15) to all 585.
- **The measure shows more causes than the frame treats** (fact: the `found_by`, `tree`, `schema` and `lookup` columns):
  - `found_by` is tree 250, lookup 237, none 232, other 89 and schema 3. In 227 rows the tree missed and the lookup found. In 250 rows Shopify's own held tree had the item and the row was still marked not held. *A reading:* that is a failure to match items, and a narrow search, besides the wording of the rows;
  - the 186 `held in another row` are the domain's own rows splitting one need into several;
  - the 71 `absent` are mostly a mechanism missing from a complete list while the capability exists. For example, DRA-STO-23: "names no order-assignment permission, though Order.staffMember and the admin's Assign staff member action exist".

  The frame removes the mechanism as the unit and the agreement rule. It names neither the matching and search procedure nor the absence rule (RF-8).
- **"Meets" includes partial meets.** `held as itself` takes a narrower scope, so it can hold "a difference of meaning" (design, section 15). Examples:
  - DRR-STO-26: "but not within a store by order";
  - DRT-ORD-11: "a fixed period, no setting";
  - DRA-MKS-2: "no setting of how the first selection is made is stated".

  A keyword pass (*a reading*) finds about 59 such notes among the 585. The logs have no column for a partial meet (RF-9).
- **What the second reader shows** (fact, from my join of `*-reader2.tsv` to the runs, *a reading* of what each task means):
  - re-reads of verdicts: 89 `agree` and 23 `found` out of 112;
  - kinds: 162 of 178 agree;
  - another row: 58 of 70 agree, and 3 are read `not held`, among them DRA-STO-36 and DRA-STO-82, which the runs log as `a broader item`.

  I didn't trace whether the runs took in the 23 `found`. If they didn't, the pool of needs not met still holds misses (RF-10).

## Check 3. Its own risks

- **Met has no bound** (RF-5). Once custom data and apps count, nearly any need is "met". The current guard, "That an app could do it is not enough" (`DR-domain-design.md` section 15; `DR-domain.md` L66), is neither kept nor replaced. The product-gap list would empty and regional needs would be absorbed.
- **Shopify's shape becomes the default** (RF-3). The control is "decided in architecture against its own markets", with no measure. That is the defect the 27 December change removed F2's rules for (design, section 15: a method rule rests on a measure). Naming Shopify's implementation "the reference model" makes its shape the model by definition.
- **Regional needs** (RF-2, RF-11). Two problems:
  - every difference in the region becomes "a variant of the need", which conflates vendor choice with what varies across markets;
  - the founder's clause "with what Shopify and Salla share always kept" is dropped without being named.
- **Restating rows as needs is a reading** (RF-7). There is no procedure for it and no rule for when to stop. Kappa on an undefined task measures little. The kinds' measure already fell to 0.52 on the first part.
- **The maturity measures can't be computed** (RF-4, RF-6):
  - no record splits core from configuration;
  - `an extension it names` puts Shopify's own Flow together with partners' apps;
  - for the other four platforms, "the layer at which each platform meets each need" needs their extension models read, at a cost the proposal doesn't state.

## Check 4. What is left of the old frame

The places that would keep agreement among platforms as the test, or one platform's mechanism as the unit, after the change. All are facts at `c9097585`.
- **`PLAN.md`:**
  - L11 and the narrowing test: "what the class establishes";
  - L19, "The class first": unlike `CLAUDE.md` L45, it is not marked as under change;
  - the safe shore: item 0, "how many establish it as their own"; item 1, "the variants the five references show"; item 2;
  - L37 and L200;
  - section 6, step 2: "Absence counts only from a complete list" (mechanism as the unit);
  - section 6, step 3: "Mill's methods of agreement and difference … Salla and Zid agree with each other and differ from Shopify and BigCommerce";
  - section 6, step 6 (L384): "which of the five hold each option".
- **`DR-domain-design.md`, section 3:**
  - one cell per platform for one item;
  - alignment as "both platforms";
  - `meanings` over two or more holders;
  - `varies` ("presence differs") and `absent`, both unmarked: only `established` carries "under change".

  **Section 15:** "That an app could do it is not enough", and holders realized by extension are not counted.
- **`DR-domain.md`:** L58 to L60 (absence), L66, and L84 to L93 (basis, meanings, established). Only L88 is marked.
- **`method/domain_merge.py`:**
  - `compute_status`: the `varies` and `absent` branches as well as `established`;
  - `establishing_group` (`>= 2`);
  - `counted_holders` (`NOT_COUNTED_REALIZED`, roles);
  - `roles.tsv`, and `EXCEPTIONS` (woopayments).
- **`architecture/plan.md`:**
  - L83: "how many establish it";
  - L99: "one more vote … witness by role";
  - L269, L273 and L274;
  - decisions that rest on an `established` status or on a count (L12, L164, L228, L233, L281, L294: "four platforms … DRR-PAY-8, established").
- **`architecture/fitness-test.md`** L622 to L623, E3 and E4 ("two or more platforms"), and **`fitness-recomputed.md`** L13 to L14.
- **`founder-decisions.tsv`** (file lines; in `decisions-in-force.tsv` these are rows 35, 41 and 49, all `in force`):
  - L36 (12 December), the one row the proposal names;
  - L42 (14 December: the merge counts a holder only within its role);
  - L50 (14 December: "The baseline (frame), re-based on the class"), whose frame it replaces. Neither L42 nor L50 is named.
- `reports/GM.md`: my patterns found nothing there. I didn't read it whole.

## Check 5. A better-established frame

*A reading, with sources from my own knowledge, not checked against copies.* This problem is one mature package against which a class's needs are checked, with regional exemplars. The practice that fits it is **fit-gap analysis against a reference package**, from requirements engineering for ERP:
- Rolland & Prakash 2000, "Bridging the gap between organisational needs and ERP functionality", *Requirements Engineering* 5(3);
- Soh, Kien & Tay-Yap 2000, "Cultural fits and misfits: is ERP a universal solution?", *CACM* 43(4). It finds misfits of data, process and output when a global package meets regional practice.

Three more established practices complete it:
- **FORM's layers** (Kang et al. 1998, *Annals of Software Engineering* 5): capability features kept apart from implementation-technique features, linked by the relation "implemented by";
- **goal refinement by WHY and HOW questions** (van Lamsweerde 2001, RE'01), for climbing from a mechanism to its need;
- **scoping** (Schmid 2002, already in `PLAN.md`), for what is common to Sharrwah.

What this would change:
1. Each need gets a fit class against Shopify: fits as it stands; fits by configuration; fits by an extension Shopify names for it; buildable on its boundary resources only; partial fit (a misfit, with its type); or gap.
2. The exemplars become the misfit detectors.
3. Shopify is the *benchmark*, and the reference model is the implementation-free need model.
4. What is common is a scoping decision, never a count.
5. Mechanisms stay as linked evidence under each need, so no row's evidence is lost.

## Findings

**RF-1 (blocking): "Common" is undefined, and FODA's own "common" is presence across exemplars.**
- *Evidence:* FODA L1302 and L3254 (above); "variant" has 0 hits. The proposal says "No need waits on two platforms agreeing", but gives no rule for when a need is common.
- *Fix:* define common, optional and alternative (FODA's terms) as the scope of Sharrwah's product line, decided by scoping (Schmid 2002), with presence across exemplars recorded as evidence and never computed into the class. Correct the terms and the citation.

**RF-2 (blocking): Exemplars' differences are made into variants of Sharrwah's need.**
- *Evidence:* proposal 2.3 and 2.4 against Pohl et al. (the OVM models the product line's own variability). `PLAN.md` section 6, step 3 already separates a market cause from vendor choice.
- *Fix:* a difference becomes a variant only with a market cause (a named rule, or a market's practice). Otherwise it is a design alternative for architecture to weigh. Keep the cause step, restated without agreement (RF-8).

**RF-3 (blocking): One vendor's implementation is named "the reference model", and its sources don't support that.**
- *Evidence:* Cloutier et al. and Angelov et al. derive from several systems. The control on Shopify's shape has no measure, the defect F2's rules were removed for.
- *Fix:* rename Shopify the benchmark, read first. Keep the model implementation-free. Give the control a measure: for each need, record whether Shopify's placement is copied, and list each copy with an exemplar's differing placement, for architecture's decision.

**RF-4 (blocking): "Maturity is measured" rests on measures that are not established and can't be computed from the records.**
- *Evidence:* Baldwin & Woodard define no measure. The records have no split between core and configuration. `an extension it names` mixes Flow and partners' apps. The other four platforms have no layer recorded.
- *Fix:* mark the layer and generality as readings, which they are, until they are measured. Add the layer as a field, with a second-reader measure. State what it costs to read the four exemplars' extension models, or limit the layer to Shopify.

**RF-5 (blocking): "Met through the extension model" has no bound.**
- *Evidence:* the guard "That an app could do it is not enough" is neither kept nor replaced. Custom data and apps can meet nearly anything.
- *Fix:* "meets" requires Shopify's own page naming the mechanism for this need, or a capture showing it. "Buildable on its boundary resources" is a layer of its own: it counts as a slot, not a meet, and doesn't take a need off the gap list.

**RF-6 (minor): The generality measure is a floor, and it depends on how the rows are split.**
- *Evidence:* 91 of the 186 carry no kind. A one-to-many count rises with however finely the domain split its rows.
- *Fix:* classify the 91 before the measure is used, and count generality on the restated needs, not on the old rows.

**RF-7 (blocking): Restating rows as needs has no procedure and no rule for when to stop.**
- *Evidence:* proposal section 4 gives only a kappa. The kinds already fell to 0.52.
- *Fix:* restate by asking why of each mechanism (van Lamsweerde 2001). Stop at the first platform-neutral statement that covers every exemplar's item for it. Keep the mechanism linked beneath (FORM). Measure kappa on that defined task.

**RF-8 (blocking): The absence rule, and the agreement-based cause test, remain.**
- *Evidence:* the 71 `absent` rows, among them DRA-STO-23. `PLAN.md` section 6, steps 2 and 3. The `varies` and `absent` branches in `compute_status`. The search and matching causes (227 found only by the lookup) are not named.
- *Fix:* absence applies to a mechanism, never to a need. Re-read the 71 for the need. Restate the cause step and `varies`. Make the route from Shopify's tree to the lookup part of reading each need.

**RF-9 (blocking): "Meets 585" counts partial meets, and nothing records them.**
- *Evidence:* about 59 notes (above). There is no partial column, so the control for risk 2 has nothing to read.
- *Fix:* add a partial-fit outcome (fit-gap's misfit), re-read the `held as itself` rows for it, and restate the 72% with it.

**RF-10 (minor): Gaps can be misses.**
- *Evidence:* the second reader called 23 of 112 re-reads `found`.
- *Fix:* a need goes on the product-gap list only after a second reader's search, in the platform's own words as well as the domain's, finds no counterpart.

**RF-11 (blocking): Founder rows are dropped without being named.**
- *Evidence:* `founder-decisions.tsv` L36, "with what Shopify and Salla share always kept". L42 and L50 are not named either. All three are `in force` in `decisions-in-force.tsv` (rows 35, 41 and 49). L26 and L3 frame Salla and Zid as the region, "with the maturity of the best".
- *Fix:* list each row the change supersedes or restates, with its `decisions-in-force.tsv` entry (`superseded` by the new row). Say what happens to the clause on what Shopify and Salla share. Show how the frame holds L26 and L3.

**RF-12 (minor): Boundary resources are misattributed.**
- *Evidence:* Flow and custom data are mostly merchant configuration.
- *Fix:* cite Ghazawneh & Henfridsson for APIs, Functions and app extensions only, and put Flow and custom data under configuration.

**RF-13 (minor): The frame keeps "the domain's records and their keys", but its unit is the need.**
- *Evidence:* the 186 `held in another row` rows would merge. The prefixes (DRA, DRE, DRT) encode kinds of mechanism.
- *Fix:* give the needs ids of their own, and keep the old keys as the evidence items linked under each need, so no key changes its meaning.

**RF-14 (minor): The claim that Shopify's words differed in every counterpart is false.**
- *Evidence:* DRS-STO-3 and DRS-ORD-16, with 20 more overlapping.
- *Fix:* restate it as the 27 rows of the first part, or drop it.
