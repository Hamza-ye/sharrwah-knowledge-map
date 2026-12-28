# Review of the proposed frame ([`reports/frame-reference-model.md`](../../reports/frame-reference-model.md)), at [`c9097585`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/c9097585a8a43fe95b8ba742b445a07de6d8769e)

An independent review under [`studies/class-model/briefs/IN-frame-reference-model.md`](briefs/IN-frame-reference-model.md). The reviewer made none of the proposal. 25 tool calls. Counts were run with `python3 -I` from `/home/user/capability-map`. Scripts were in the scratchpad, and no repository file other than this one was changed.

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
- **"In every counterpart found, Shopify's words differed from the row's" is false as stated.** I joined the run logs to the domain files by id. DRS-STO-3 has "active" against Shopify's "Active", and DRS-ORD-16 has "delivered" against "Delivered". 20 more overlap as substrings, such as DRF-PAY-70 ("the transaction's refund status" against "refund status"). The claim carries over the design's 27 rows of the migration's first part ([`DR-domain-design.md`](briefs/DR-domain-design.md#15-the-change-of-27-december-realization-and-three-rules-removed), section 15) to all 585.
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

- **Met has no bound** (RF-5). Once custom data and apps count, nearly any need is "met". The current guard, "That an app could do it is not enough" ([`DR-domain-design.md`](briefs/DR-domain-design.md#15-the-change-of-27-december-realization-and-three-rules-removed) section 15; [`DR-domain.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/95e31e2362604f25ef5060ef5de9e8aaff29248c/studies/class-model/briefs/DR-domain.md?plain=1#L66) L66), is neither kept nor replaced. The product-gap list would empty and regional needs would be absorbed.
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

The places that would keep agreement among platforms as the test, or one platform's mechanism as the unit, after the change. All are facts at [`c9097585`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/c9097585a8a43fe95b8ba742b445a07de6d8769e).
- **[`PLAN.md`](../../PLAN.md):**
  - L11 and the narrowing test: "what the class establishes";
  - L19, "The class first": unlike [`CLAUDE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/95e31e2362604f25ef5060ef5de9e8aaff29248c/CLAUDE.md?plain=1#L45) L45, it is not marked as under change;
  - the safe shore: item 0, "how many establish it as their own"; item 1, "the variants the five references show"; item 2;
  - L37 and L200;
  - section 6, step 2: "Absence counts only from a complete list" (mechanism as the unit);
  - section 6, step 3: "Mill's methods of agreement and difference … Salla and Zid agree with each other and differ from Shopify and BigCommerce";
  - section 6, step 6 (L384): "which of the five hold each option".
- **[`DR-domain-design.md`](briefs/DR-domain-design.md#3-what-a-row-holds), section 3:**
  - one cell per platform for one item;
  - alignment as "both platforms";
  - `meanings` over two or more holders;
  - `varies` ("presence differs") and `absent`, both unmarked: only `established` carries "under change".

  **Section 15:** "That an app could do it is not enough", and holders realized by extension are not counted.
- **[`DR-domain.md`](briefs/DR-domain.md):** L58 to L60 (absence), L66, and L84 to L93 (basis, meanings, established). Only L88 is marked.
- **[`method/domain_merge.py`](../../method/domain_merge.py):**
  - `compute_status`: the `varies` and `absent` branches as well as `established`;
  - `establishing_group` (`>= 2`);
  - `counted_holders` (`NOT_COUNTED_REALIZED`, roles);
  - [`roles.tsv`](domain/roles.tsv), and `EXCEPTIONS` (woopayments).
- **[`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md):**
  - L83: "how many establish it";
  - L99: "one more vote … witness by role";
  - L269, L273 and L274;
  - decisions that rest on an `established` status or on a count (L12, L164, L228, L233, L281, L294: "four platforms … DRR-PAY-8, established").
- **[`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-test.md)** L622 to L623, E3 and E4 ("two or more platforms"), and **[`fitness-recomputed.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-recomputed.md)** L13 to L14.
- **[`founder-decisions.tsv`](../../founder-decisions.tsv)** (file lines; in [`decisions-in-force.tsv`](../../decisions-in-force.tsv) these are rows 35, 41 and 49, all `in force`):
  - L36 (12 December), the one row the proposal names;
  - L42 (14 December: the merge counts a holder only within its role);
  - L50 (14 December: "The baseline (frame), re-based on the class"), whose frame it replaces. Neither L42 nor L50 is named.
- [`reports/GM.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/GM.md): my patterns found nothing there. I didn't read it whole.

## Check 5. A better-established frame

*A reading, with sources from my own knowledge, not checked against copies.* This problem is one mature package against which a class's needs are checked, with regional exemplars. The practice that fits it is **fit-gap analysis against a reference package**, from requirements engineering for ERP:
- Rolland & Prakash 2000, "Bridging the gap between organisational needs and ERP functionality", *Requirements Engineering* 5(3);
- Soh, Kien & Tay-Yap 2000, "Cultural fits and misfits: is ERP a universal solution?", *CACM* 43(4). It finds misfits of data, process and output when a global package meets regional practice.

Three more established practices complete it:
- **FORM's layers** (Kang et al. 1998, *Annals of Software Engineering* 5): capability features kept apart from implementation-technique features, linked by the relation "implemented by";
- **goal refinement by WHY and HOW questions** (van Lamsweerde 2001, RE'01), for climbing from a mechanism to its need;
- **scoping** (Schmid 2002, already in [`PLAN.md`](../../PLAN.md)), for what is common to Sharrwah.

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
- *Evidence:* proposal 2.3 and 2.4 against Pohl et al. (the OVM models the product line's own variability). [`PLAN.md`](../../PLAN.md#6-the-rules-this-plan-adopts) section 6, step 3 already separates a market cause from vendor choice.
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
- *Evidence:* the 71 `absent` rows, among them DRA-STO-23. [`PLAN.md`](../../PLAN.md#6-the-rules-this-plan-adopts) section 6, steps 2 and 3. The `varies` and `absent` branches in `compute_status`. The search and matching causes (227 found only by the lookup) are not named.
- *Fix:* absence applies to a mechanism, never to a need. Re-read the 71 for the need. Restate the cause step and `varies`. Make the route from Shopify's tree to the lookup part of reading each need.

**RF-9 (blocking): "Meets 585" counts partial meets, and nothing records them.**
- *Evidence:* about 59 notes (above). There is no partial column, so the control for risk 2 has nothing to read.
- *Fix:* add a partial-fit outcome (fit-gap's misfit), re-read the `held as itself` rows for it, and restate the 72% with it.

**RF-10 (minor): Gaps can be misses.**
- *Evidence:* the second reader called 23 of 112 re-reads `found`.
- *Fix:* a need goes on the product-gap list only after a second reader's search, in the platform's own words as well as the domain's, finds no counterpart.

**RF-11 (blocking): Founder rows are dropped without being named.**
- *Evidence:* [`founder-decisions.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/95e31e2362604f25ef5060ef5de9e8aaff29248c/founder-decisions.tsv?plain=1#L36) L36, "with what Shopify and Salla share always kept". L42 and L50 are not named either. All three are `in force` in [`decisions-in-force.tsv`](../../decisions-in-force.tsv) (rows 35, 41 and 49). L26 and L3 frame Salla and Zid as the region, "with the maturity of the best".
- *Fix:* list each row the change supersedes or restates, with its [`decisions-in-force.tsv`](../../decisions-in-force.tsv) entry (`superseded` by the new row). Say what happens to the clause on what Shopify and Salla share. Show how the frame holds L26 and L3.

**RF-12 (minor): Boundary resources are misattributed.**
- *Evidence:* Flow and custom data are mostly merchant configuration.
- *Fix:* cite Ghazawneh & Henfridsson for APIs, Functions and app extensions only, and put Flow and custom data under configuration.

**RF-13 (minor): The frame keeps "the domain's records and their keys", but its unit is the need.**
- *Evidence:* the 186 `held in another row` rows would merge. The prefixes (DRA, DRE, DRT) encode kinds of mechanism.
- *Fix:* give the needs ids of their own, and keep the old keys as the evidence items linked under each need, so no key changes its meaning.

**RF-14 (minor): The claim that Shopify's words differed in every counterpart is false.**
- *Evidence:* DRS-STO-3 and DRS-ORD-16, with 20 more overlapping.
- *Fix:* restate it as the 27 rows of the first part, or drop it.

## Re-check (the revision at [`6c43b7b1`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6c43b7b1388c772762e2242a69ab929219b6703f))

This re-check covers the revised [`reports/frame-reference-model.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6c43b7b1388c772762e2242a69ab929219b6703f/reports/frame-reference-model.md) at [`6c43b7b1`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6c43b7b1388c772762e2242a69ab929219b6703f), where the revision came in with [`95e31e23`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/95e31e2362604f25ef5060ef5de9e8aaff29248c). It takes each of RF-1 to RF-14 in turn, then reads the proposal's section 3 against [`founder-decisions.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/246037e447f73676086cdc9f4ae5ed1a140ac682/founder-decisions.tsv?plain=1#L3) lines 3, 26, 36, 42 and 50 and [`decisions-in-force.tsv`](../../decisions-in-force.tsv) rows 35, 41 and 49 (all three `in force`). 6 tool calls. The line numbers (L) are the revised proposal's unless another file is named.

**Verdict.** 9 findings are taken and 5 are taken in part. None is left untaken. The revision brings 5 new blocking defects and 6 minor ones. Two of the blocking defects (RF-16 and RF-19) come from fixes this review proposed, and are mine as much as the revision's.

### RF-1 to RF-14

| Id | Verdict | The line that shows it |
| --- | --- | --- |
| RF-1 | taken | L25: which platforms hold a need is "recorded as evidence, never computed into a status". L26 uses FODA's terms. Its replacement, scoping, brings RF-16. |
| RF-2 | taken | L26: a variant "only with a market cause … otherwise it is a design alternative for architecture to weigh". |
| RF-3 | taken in part | L16 and L24 make Shopify the benchmark, and L42 gives the control a measure. The measure needs the exemplars' placements, which L28 doesn't record (RF-18). |
| RF-4 | taken | L28: "No maturity measure is claimed". See RF-23. |
| RF-5 | taken in part | L19 requires the extension to be named for this need, and L21 and L45 make "buildable" a slot, not a fit. But L18 puts custom data and Flow under configuration, with no such condition (RF-19). |
| RF-6 | taken | L28: generality is counted on the restated needs, and the 91 rows are classified. |
| RF-7 | taken | L15 gives a stopping rule, and L44 a second reader before the migration. The attribution is RF-21. |
| RF-8 | taken in part | L8, L27 and L38 ("the plan's cause step, restated without agreement"). The second reader's search is required only for a gap verdict (L22). A fit or a partial fit can be under-read the same way the 227 rows found only by the lookup were, and nothing requires that route for them. The checker and its test are not on the list (RF-24). |
| RF-9 | taken in part | L20 and L43 add the partial fit, and L7 states the caveat. L7 still leads with "Shopify meets 585 (72%)", which isn't restated until the migration (L38). The partial fit is a sibling of the layers (RF-22). |
| RF-10 | taken | L22. |
| RF-11 | taken in part | L32 to L34 name rows 35, 41 and 49, the intent and G0. Three of the readings are wrong (RF-15, RF-16, RF-17). |
| RF-12 | taken | L18 and L21. My fix led to RF-19. |
| RF-13 | taken | L15: needs have ids of their own, with the old rows kept as linked evidence. |
| RF-14 | taken | L7, with retraction R-13: 534 differ, 23 share a word and 28 give none, which sums to 585. My own count found 22 sharing a word (2 equal, 20 as substrings): it agrees within one row. |

G0 (line 3: "None taken: let it come from the evidence") is read correctly at L34.

### New defects

**RF-15 (blocking): the benchmark's gap and the product gap are one list.**
- *Evidence:*
  - L21 and L22 define the gap against Shopify alone: the need "stays on the gap list".
  - Row 49 (line 50), restated at L33, defines a product gap as "A need no reference supports … isolated … it never reshapes the baseline". Its basis says the same: "Only genuinely divergent concerns that have no support in the reference class".
  - So a need that Salla or Zid meets and Shopify doesn't would land on the gap list. Those are the regional needs L25 says the exemplars reveal. Once isolated, they never reshape the baseline: the regional loss returns, and row 49 is misread.
  - L34 also reads the "buildable" needs as the class's slots, which belong to the platform (line 26), while L21 keeps the same needs on the gap list.
- *Fix:* keep three outcomes apart:
  - a misfit at Shopify that an exemplar meets: a need the class serves, held in the model with the exemplar's evidence;
  - a product gap: no reference meets it after a second reader's search, isolated as row 49 says;
  - "buildable": a layer, not a list.

**RF-16 (blocking): no owner decides what is common, and scoping as written can exclude.**
- *Evidence:*
  - L26 makes common, optional or alternative "Sharrwah's scoping decision … as product line scoping decides it (Schmid 2002)". L34 reads the class's extent as "scoped by Sharrwah".
  - Line 26 (the intent) says: "Engineering establishes from the references' evidence what is common"; "Sharrwah rules out nothing the class shows"; "narrowing what the class establishes needs a decision of mine or an engineering reason with evidence".
  - [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/246037e447f73676086cdc9f4ae5ed1a140ac682/STATE.md?plain=1#L234) L234, quoting the founder's row "Scope and release order", says: "Scope is the whole class". I didn't read that row itself.
  - *A reading, from my knowledge:* Schmid's scoping includes or excludes features by economic benefit.
  - The Schmid citation came from this review's RF-1 fix, and that fix was wrong here.
- *Fix:*
  - the classification is engineering's, from the evidence, under the founder's veto (line 26);
  - optional and alternative mean "varies by store, plan or market", never "out";
  - leaving out a need the class serves goes through the narrowing test;
  - Schmid is cited only for ordering and asset scoping.

**RF-17 (blocking): row 35 is misread, and part of it is dropped.**
- *Evidence:* L32 says "The clause … needs no rule: anything Shopify fits is in scope, whatever the others hold." This has four problems:
  - it contradicts L26, where scope is a scoping decision;
  - it answers a guard on what Shopify and Salla share by making Shopify alone the test of scope. That is the risk of Shopify's shape becoming Sharrwah's, at the level of scope, and it is silent on what Salla meets and Shopify doesn't;
  - row 35 (line 36) also classifies the references "on the founder's four axes", which its note calls "re-viewable … not a requirement, or a statement that sharrwah leave what's specifically shopify, and salla have in common". Superseding the whole row drops the four-axes lens ([`domain/references.tsv`](domain/references.tsv)) without saying so;
  - row 35 "replaces the architecture plan's ruling that counts the five alike", and L32 doesn't say whether that ruling stays gone.
- *Fix:*
  - supersede only "witness by role";
  - keep the clause as a guard on RF-16's classification: nothing Shopify meets, or Shopify and Salla share, is classified out without the narrowing test;
  - ask the founder whether the four-axes lens stays;
  - state that the equal count does not return.

**RF-18 (blocking): the control on Shopify's placement can't run.**
- *Evidence:* L42 lists each copy of Shopify's placement "beside any exemplar's different placement", but L28 reads the fit class "for Shopify only".
- *Fix:* record the exemplars' placement for every need whose design copies Shopify's placement (a bounded set), and state the cost.

**RF-19 (blocking): the configuration layer has no bound.**
- *Evidence:*
  - L18 lists "a setting, Flow, custom data, a theme". Custom data can hold any field and Flow can run on any trigger, so "fits by configuration" takes in nearly every need.
  - The naming condition stands only at L19.
  - My RF-12 fix moved these two under configuration without carrying RF-5's bound with them.
- *Fix:* the condition of L19 applies to every fit class: Shopify's own pages, or a capture, show that mechanism serving this need. A generic custom-data field, or Flow, with nothing that names this need is "buildable only".

**RF-20 (minor): Soh et al. are misdescribed.**
- *Evidence:*
  - L13 says they name "the region's misfits as what other exemplars expose".
  - *A reading, from my knowledge* (the ACM's copy returned 403): Soh et al. studied one ERP package as implemented in Singapore's hospitals. They classed its misfits (data, functional, output) by their cause in local organizational and national practice. They didn't use other exemplars to expose them.
  - Exemplars as the detectors of misfits is this work's reading, and was mine in check 5.
- *Fix:* cite Soh et al. for the types of misfit and their regional cause, and mark the exemplars' role as a reading.

**RF-21 (minor): the stopping rule is attributed to van Lamsweerde.**
- *Evidence:* L15 puts "goal refinement, van Lamsweerde 2001" after the stopping rule. The WHY questions are his; the stop is this work's rule, from my RF-7 fix.
- *Fix:* mark the stop as this work's rule, measured by the second reader (L44).

**RF-22 (minor): a partial fit loses its layer.**
- *Evidence:* L17 to L22 make the partial fit a sibling of the layers, so a partial fit no longer records where Shopify places the part it meets.
- *Fix:* two fields: the layer, and the degree (full, or partial with the part not met).

**RF-23 (minor): the founder is not told what replaces a maturity measure.**
- *Evidence:*
  - L28 claims no maturity measure, while L34 keeps "the class's full maturity" with nothing that measures it.
  - *A reading* of the founder's message as the coordinator's background relays it (not a founder row): they asked that mechanisms not be compared "without maturity measurement".
- *Fix:* say plainly in section 1 or 5 that no established maturity measure was found. The fit layer and the generality count stand in as evidence of where a mature platform places a need. They are readings, and only their reliability is measured.

**RF-24 (minor): the clean path's inventory leaves out the code and data.**
- *Evidence:*
  - [`reports/agent-path-inventory.tsv`](../../reports/agent-path-inventory.tsv) lists no file under [`method/`](../../method) or [`studies/class-model/domain/`](domain): none of [`domain_merge.py`](../../method/domain_merge.py), [`check_domain.py`](../../method/check_domain.py), [`test_domain_check.py`](../../method/test_domain_check.py), [`roles.tsv`](domain/roles.tsv) or [`references.tsv`](domain/references.tsv).
  - L38 names [`domain_merge.py`](../../method/domain_merge.py) and [`roles.tsv`](domain/roles.tsv) in prose, but not the checker or its test, and both enforce `established`.
- *Fix:* add them to the inventory and to L38.

**RF-25 (minor): L8 states as a fact what was found for most rows, not all.**
- *Evidence:* L8 says "An absence was shown for a mechanism … and read as the need's" as a fact. This review found it for most of the 71 ("mostly"), and not every row was read.
- *Fix:* mark it as a reading until L27's re-read of the 71.

## Second re-check (the third version at [`246037e4`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/246037e447f73676086cdc9f4ae5ed1a140ac682))

This re-check covers the third [`reports/frame-reference-model.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/246037e447f73676086cdc9f4ae5ed1a140ac682/reports/frame-reference-model.md) at [`246037e4`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/246037e447f73676086cdc9f4ae5ed1a140ac682), where the revision came in with that commit. It takes the findings still open after the re-check, then reads the proposal against [`founder-decisions.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/f4a6c5e7e83cc42d21b4da25247603266a3b9f8a/founder-decisions.tsv?plain=1#L3) lines 3, 26, 36, 42, 50 and 55. Line 55 is [`decisions-in-force.tsv`](../../decisions-in-force.tsv) row 54, "Scope and release order", `in force`. 4 tool calls. L is the third version's line.

**The bar** (the coordinator's): a new defect is blocking only if, as written, the frame would let the measured failure return (a need lost, a mechanism counted as a need, agreement or a count deciding scope), or if it contradicts a founder row it claims to keep.

### The findings still open

| Id | Verdict | The line that shows it |
| --- | --- | --- |
| RF-3 | taken | L30, L45. |
| RF-5 | taken | L20, L48. |
| RF-8 | taken in part | L28, L41. What is left is RF-26. |
| RF-9 | taken | L7, L18. |
| RF-11 | taken in part | L34 to L37. What is left is RF-27, RF-28 and RF-30. |
| RF-15 | taken | L21 to L26, L36. |
| RF-16 | taken | L27. |
| RF-17 | taken in part | L34: the axes go to the founder, and the equal count stays gone. The clause is misapplied (RF-27). |
| RF-18 | taken | L30. |
| RF-19 | taken | L20. |
| RF-20 | taken | L13, L52. |
| RF-21 | taken | L15. |
| RF-22 | taken | L16 to L18. |
| RF-23 | taken | L29. |
| RF-24 | taken | L41, and [`reports/agent-path-inventory.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/f4a6c5e7e83cc42d21b4da25247603266a3b9f8a/reports/agent-path-inventory.tsv?plain=1#L78-L82) lines 78 to 82. |
| RF-25 | taken | L8. |

G0 (line 3) and the intent's "Engineering establishes … what is common" (line 26) are read correctly at L27 and L37.

### New defects, blocking by the bar

**RF-26 (blocking): a misfit verdict can be Shopify under-read again.**
- *Evidence:*
  - L23 puts a need in the misfit outcome when "Shopify meets it in part or not at all, and another platform meets it".
  - Only the product gap needs "a second reader's search in Shopify's words" (L24). No search route is required for a misfit or a partial degree.
  - The measured failure was this verdict: 811 marked not held, 585 met. Its causes were search and wording: 227 rows found only by the lookup, and 91% of the words differ (R-13).
  - The need stays in the model, but the record says Shopify doesn't meet it. That feeds the misfit and the control of L30 with the same under-read.
- *Fix:* a misfit verdict, and a partial degree, are reached by step 6a's route: the guides, the tree, the schema, and the lookup in Shopify's words as well as the need's. A second reader checks a seeded sample, with a miss rate stated beforehand above which all are read again. The closing pass found 2 of 20.

**RF-27 (blocking): agreement between two platforms decides a need's class, against the row L34 claims to keep.**
- *Evidence:*
  - L27 says "What Shopify and Salla share is classified common unless the evidence shows otherwise". The same paragraph says "no count of platforms decides it".
  - Common means mandatory in every application, so two platforms agreeing sets what every store gets.
  - Row 35 (line 36) says "kept". Its note: the axes are not "a statement that sharrwah leave what's specifically shopify, and salla have in common". *A reading:* that is a guard against leaving such needs out, not a rule that classifies them.
  - L27 already keeps them, since "Every need any platform meets is in scope" and optional "never [means] that it is out".
  - My RF-17 fix ("a guard on the classification") invited this.
- *Fix:* "What Shopify and Salla share is always in scope (row 35's clause), as every need the class serves is. Its variability is classified from the evidence like any other need's."

**RF-28 (blocking): with the roles gone, nothing keeps a need outside the class out of scope.**
- *Evidence:*
  - L27 says "Every need any platform meets is in scope". Lines 26 and 55 say scope is "the class's capabilities", the class "that Shopify represents worldwide and Salla and Zid in the region".
  - [`domain/references.tsv`](domain/references.tsv) gives WooCommerce's operating model as "software the merchant installs, configures and uninstalls on its own WordPress site, on a hosting environment that must meet WooCommerce's server requirements".
  - Row 41's [`roles.tsv`](domain/roles.tsv) kept WooCommerce out of "how a platform-operated service runs stores", except where its own service (WooPayments) was the evidence.
  - L34 and L35 supersede rows 35 and 41, and leave the axes to the founder.
  - So needs that arise only from running the software oneself (server requirements, installing and uninstalling, updates) would enter scope as the class's needs: a mechanism of another operating model counted as a need, against the founder rows the frame keeps.
- *Fix:* "Every need the class serves is in scope. A need that arises only from a platform's operating model outside the class ([`references.tsv`](domain/references.tsv): WooCommerce's self-hosting) is restated for the need behind it under a platform-operated service. If none remains, it is recorded as outside the class: neither a gap nor a misfit." This rests on the intent (line 26) and on line 55, not on the founder's answer on the axes.

### Minor

**RF-29 (minor): the "fitted" and "misfit" outcomes overlap.** L22's "fitted" (in part) and L23's misfit (in part, with another platform meeting it) both take a partial fit. Fix: a partial fit whose unmet part another platform meets is a misfit for that part.

**RF-30 (minor): row 49's other clauses are listed short.** L36 says "Its other clauses stand" and then lists two of them. It leaves out the money path being the store's, the founder's decision on Sharrwah's own company running a service, and "The filter stays" (line 50). Fix: list them all, or write "among them".

### Verdict

By the bar, **the frame is not yet ready for the founder's decision.** Three blocking defects remain: RF-26 would let the measured under-read return as a misfit, RF-27 lets agreement decide a class, and RF-28 lets another operating model's needs into scope. Each is fixed by a sentence or two, stated above, and none needs a founder decision first. With those three taken, nothing I found by this bar stands in the way.
