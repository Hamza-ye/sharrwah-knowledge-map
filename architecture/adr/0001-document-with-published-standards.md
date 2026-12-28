---
status: proposed
date: 2026-12-28
decision-makers: the engineering lead (the coordinating session)
consulted: an independent reviewer
informed: the founder
---

# Document the work with published standards, adopted as their authors publish them

## Context and Problem Statement

The work turns the domain's evidence into documents a builder can rely on: the domain's model, the requirements, the architecture and the decisions. What it holds now, measured at `c0fbc345` (commands under More Information):
- 1,960 domain rows (`rows`), written as the platforms' mechanisms, not the needs behind them: in 534 of the 585 rows Shopify meets once asked how, its words differ from the row's ([STATE L33]);
- no column for a need, a fit, a definition or a context (`columns_for_need_layer_degree_definition_context`: none);
- no diagram and no decision record in the working files (0 and 0).

The draft of 28 December specified a documentation framework of the work's own in 9,184 words ([draft]), and its review found 9 blocking findings ([RF L16]). Which forms should the documents take? This record covers the documents' forms only. The life cycle's tailoring of ISO/IEC/IEEE 12207 stays where the plan records it ([PLAN L119]).

## Decision Drivers

- arc42: "**only** the most-needed topics" ([L60]); "Document only what your stakeholders need" ([L70]); and, on full traceability, "If you can, you should definitely avoid it: It's horribly expensive" ([L68]).
- 29148 specifies "the required information items" and their "required contents" ([L238]), with a normative annex of tailoring policies, Annex C ([L245]).
- Tracing to origins: "Most of the problems attributed to poor RT were found to be due to the lack of (or inadequate) pre-RS traceability" ([L324]).
- Links between documents that turn suspect when a source changes: a correspondence is an "identified or named relationship between two or more architecture description elements" ([L28]); "Changes to the baseline need to be re-propagated through this chain" ([L321]).
- Citations a reader can follow: "the inability to locate and access the sources of requirements and pre-RS work was the most commonly cited problem" ([L330]); arc42 "works particularly well as docs-as-code … Keep it in git, right next to your code" ([L509]). 42010 leaves the medium open ([L13]). The founder, as a reader, asked for links that open on GitHub ([C-11]).
- The domain's options come before any question on what Sharrwah is: "A decision for the initial boundaries of domain is made to define a product line scope before initiating domain requirements engineering processes" ([L305]). Here that boundary is already decided: Sharrwah "rules out nothing the class shows" ([row 25]), and its scope is "the class's capabilities" ([row 54]). The spiral "avoids premature sequential commitments" ([L371]).

## Considered Options

1. A documentation framework of the work's own (the draft).
2. SEI's Views and Beyond ([L508]).
3. arc42 with C4 and ADRs, kept as docs-as-code ([L509]).
4. Option 3, with the published forms its documents lack: the capability, the domain's models, the requirements, and the links between documents.

## Decision Outcome

Chosen option: 4, because the first capability's documents need a form for its page, its needs and its links, and option 3 has none ([L509]); each added part is a published form.

| Part | Standard, as published | Tailoring or departure, and why |
| --- | --- | --- |
| 1. Architecture | arc42's twelve sections ([L52]) | §8 holds "**only** the most-needed topics" ([L60]); each section only "what your stakeholders need" ([L70]). §1 should "Link to (hopefully existing) requirements documents" ([L53]), so 29148's items stay documents of their own. *A choice:* §1's stakeholders ([L20]) are merchants, their staff, buyers, partners and app developers, the carriers and the payment and identity services the platform deals with, the platform's builders and operators, and the founder. The actor kinds `app` and `platform` are systems, so their people are named instead. |
| 2. Diagrams | C4, placed as C4 maps itself onto arc42 ([L96]) | Only the levels "that add value" ([L88]); component diagrams only where they do ([L85]); no code diagrams in long-lived documents ([L86]). |
| 3. Capability pages | BIZBOK: a capability is "A particular ability or capacity that a business may possess or exchange to achieve a specific purpose or outcome" ([L273]); its map and levels ([L274]). TOGAF's chapter 10 headings: Naming Convention, Description; People, Processes, Information, Resources ([L266]) | TOGAF's definition text was not reached, and its guide sits behind a sign-in ([L262], [L266]), so its headings are the form. *A choice, and a reading:* the headings are filled from the model: People from the actors, Processes from the states and events, Information from the records. Value streams ([L276]) are not adopted: no input holds one. |
| 4. Domain | FODA's context, entity-relationship, features and functional models and its dictionary ([L187], [L188], [L191]), each element with its Source ([L197]). DDD's "domain model and its ubiquitous language per bounded context; the context map" ([L177]) | FODA states no tailoring clause; its modelling runs "in parallel or iteratively" ([L199]). Maps stay small by the DDD Crew's practice note, not a clause ([L173]). The DDD quotes are secondary ([L156]). Subdomains are not adopted: their types were not reached in Evans's words ([L175]). *A choice* where the two conflict on scope ([L443]): FODA's dictionary holds the class's vocabulary across the references, and each context's language holds Sharrwah's design. Problem and solution stay "separated from (but related to)" each other ([L363]), and "total unification of the domain model for a large system will not be feasible or cost-effective" ([L158]). A term whose meanings differ goes to the context map as a question. |
| 5. Requirements | 29148's BRS ([L241]) and StRS ([L242]) | Annex C ([L245]) was not reached ([L236]), so every heading stays; an empty one keeps its known issue. The SyRS and SRS are deferred, not tailored out: they come at architecture, as the decision on record sets ([row 55]), under 29148's "Application of iteration and recursion" ([L256]). **A need** is one StRS requirement per domain row ([PLAN L20]). Its capability is its parent, since requirements "upward from which a requirement is derived are called parent requirements" ([L250]). As attributes, "an assigned characteristic" ([L247]), it carries the frame's fit: Shopify's layer, the degree with any unmet part, a locator, and the outcome (fitted, misfit at Shopify, or product gap, isolated) ([PLAN L21–L25]; [row 59]). This is *a convention*, since 29148's attribute list was not reached ([L247]). The BRS's mission, goals and business model come from the decisions on record and the options the domain lays out. |
| 6. Decisions | MADR 4.0.0 ([L118]) for architecture decisions, as MADR defines them ([L117]) | Its optional sections are used where a decision needs them ([L118]). *A departure:* the founder's decisions use the same template, though MADR defines an architectural decision ([L117]), so that every decision shows its options, its evidence and what it affects. A founder's decision chooses an option, "Chosen option: … because" ([L118]), or defers it: "Not all decisions will be made at once" ([L113]). "Go, Kill, Hold, or Recycle" stays a gate's outcome ([L414]). |
| 7. Links between documents | 42010's correspondences ([L28]), each rule's standing recorded ([L42]) | The links: element to evidence, by FODA's Source ([L197]); need to capability and to requirement, 29148's trace "upward" and "downward" ([L250]) and its matrix ([L251]); decision to the elements it affects ([L40]) and to other decisions ([L121]); building block to "the requirements fulfilled or satisfied by this particular building block" ([L68]). **Suspect links follow Polarion:** a changed item marks its links to child items suspect ([L345], [L346]). "A person must verify" each link, setting it valid or invalid ([L339]); that person wrote neither end ([L424]). A link with no record "is implicitly suspect" ([L340]). |

**A departure from FODA:** its architecture models ([L189]) are not used, because arc42 holds the architecture. FODA's "mappings from the domain model to the architectures" ([L189]) are kept, as row 7's links to building blocks.

**Conventions where the standards are silent,** each *a choice*:
- **Generated documents:** each view is generated from the model's tables. C4's FAQ advises treating "the software architecture model as being a data structure that you can visualise in different ways" ([L100]), which the catalog reads as the nearest C4 comes to one model behind consistent diagrams.
- **Citation forms:**
  - a relative link between whole files;
  - a line or a fact at a commit, inside or across repositories, as a permalink pinned to the full commit, with `?plain=1` before the anchor;
  - a commit, an issue or a pull request, by its full URL.

  The reason is that sources must be locatable ([L330]). The need for permalinks was found where a relative link drifted with its file ([RF B9]).
- **Diagrams** are Mermaid text; C4 is "Notation independent . Tooling independent ." ([L80]).
- **Known issues** are IBIS issues: "Issues have the form of questions", and "Issues are raised, argued, settled, 'dodged', or substituted" ([L384]).

**Who tailors, and how a candidate is ranked,** are the plan's: it "tailors each standard by that standard's own tailoring guidance" ([PLAN L95]), and "manages progress and risk" ([PLAN L97]). This record is amended only while it is proposed. Once it is accepted, a change supersedes it: "we will keep the old one around, but mark it as superseded" ([L111]).

### Consequences

- Good: every document the first capability produces has a published form; each tailoring or departure states its reason; the founder's decisions show the same fields as engineering's.
- Bad: no 42010 conformance is claimed. arc42 states no relation to 42010 and, *a reading* of the catalog's, lacks "the viewpoint specifications, stakeholder-to-concern mapping or correspondence rules" ([L72]). Row 7 borrows 42010's correspondences without claiming the rest.
- Bad: the trace goes further than arc42 advises ([L68]). Its upkeep is measured on the first documents.
- Bad: 29148's Annex C is unread ([L245]), TOGAF's text sits behind a sign-in ([L262]), and the DDD quotes are secondary ([L156]).
- Bad: 225 of the model's 243 relation fields name no target record ([F-1]). Until part 3 fixes that, the entity-relationship model carries those fields as known issues, and no impact set can be followed. So the plan lists candidates unranked ([PLAN L97]).

### Confirmation

MADR asks the Confirmation to "Describe how the implementation of/compliance with the ADR can/will be confirmed" ([L120]). Each part is confirmed by its own check, on the documents that exercise it, and a failure amends only that part. A reader who wrote none of the documents reviews them.

| Part | Confirmed by | Its check (M by script, R by the reader) | A failure amends |
| --- | --- | --- | --- |
| 3 | the first capability's page | M: generated from ids; its parent is in the map; each heading is filled or held as a known issue. R: its name states an ability ([L273]) | row 3 |
| 5, needs | the first capability's needs | M: one StRS entry per row, with its parent capability, an origin at a commit and the fit's attributes; a layer from the list; a Shopify locator at a commit for any layer but buildable or none. R: each "well-formed" ([L253]) | row 5 |
| 4 | its models, dictionary entries and place on the context map | M: each model rebuilds from the tables; each relation names its target by id, or is a known issue; each event that moves a state names both states; each term resolves to one dictionary entry with its source; its records lie in one context, each relation typed by a pattern ([L162]) | row 4 |
| 7 | its links | M: each link stores both ends' versions; each rule's standing is recorded ([L42]); in a shadow copy, a changed item marks exactly its child links suspect ([L346]) | row 7 |
| 6, architecture | one architecture decision record that the capability raises | M: MADR's sections in order, a status from its list, each option with its evidence, each affected element resolving ([L40]) | row 6 |
| Conventions | all of its documents | M: each rebuilds byte for byte; diagrams are Mermaid text; each ends with its known issues as questions; every citation resolves at its pinned commit | that convention |
| 1, 2, 5's BRS, and 6 for a founder decision | item 1b's documents only: arc42's system-level sections, among them §3, §5 and §7 ([L55], [L57], [L59]); C4's context, container and deployment diagrams ([L83], [L84], [L90]); the BRS; the first founder decision | the same kind of check, fixed in item 1b's brief | that row |

The pilot's brief takes the conditions that test the plan's frame or the step, not these forms: whether a need can be stated without a platform's term, the second reader's kappa, the impact set ([F-1]), and the cost against its top. The record stays proposed until both the first capability's documents and item 1b's pass.

## Pros and Cons of the Options

### A documentation framework of the work's own
- Good: its 121 quotes match the catalog, each concern is framed, its counts reproduce, and a reader would see established documents ([RF L19–L23]).
- Bad: 9 blocking findings ([RF L16]); the founder's words used as its vocabulary ([RF m17]); seven views that would be stubs ([RF m26]) and a 22-row template ([RF m27]).

### SEI's Views and Beyond
- Good: one package, with a "variability guide", a "Mapping between views", and a shown path to 1471 compliance ([L508]).
- Bad: the catalog reached only its comparison note ([L508]). *A reading:* it documents the architecture, so the domain and requirements would still need forms of their own.

### arc42 with C4 and ADRs, as docs-as-code
- Good: the catalog's established combination: C4 maps onto arc42 ([L96]), and arc42 names the ADR as a form ([L61]).
- Bad: "No traceability or viewpoint layer comes with it" ([L509]). There is no form for the capability, the need or the domain's models.

### Option 3 with the forms it lacks
- Good: each part is a published form, and each document the first capability produces has one.
- Bad: *a reading:* it is an assembly of the work's own, seven published forms and four conventions, so its fit is exactly what the confirmation tests.

## More Information

- **Catalog lines cited:** [L13], [L20], [L28], [L40], [L42], [L52], [L53], [L55], [L57], [L59], [L60], [L61], [L68], [L70], [L72], [L80], [L83], [L84], [L85], [L86], [L88], [L90], [L96], [L100], [L111], [L113], [L117], [L118], [L120], [L121], [L156], [L158], [L162], [L173], [L175], [L177], [L187], [L188], [L189], [L191], [L197], [L199], [L236], [L238], [L241], [L242], [L245], [L247], [L250], [L251], [L253], [L256], [L262], [L266], [L273], [L274], [L276], [L305], [L321], [L324], [L330], [L339], [L340], [L345], [L346], [L363], [L371], [L384], [L414], [L424], [L443], [L508], [L509], all in [the catalog at `c0fbc345`][catalog].
- **The reviews:** of the draft, [review-framework.md][RF]; of this record, [review-adr-0001.md][RA]. **The draft at its last commit:** [framework.md at `c0fbc345`][draft].
- **Not adopted here, and not ruled out:** 42010's requirements for a framework; ISO/IEC 26550's reference model; DDD's subdomains; value streams.
- **The counts,** from the repository root:

```sh
git show c0fbc345:studies/class-model/framework.md | sed -n '/^```python$/,/^```$/{//!p}' | python3 -I - | grep -E '^(rows|columns_for_need_layer_degree_definition_context):'
git grep -l -E '```mermaid|@startuml' c0fbc345 -- . ':!evidence' | wc -l       # diagrams outside the evidence: 0
git grep -l -E '^#+ (Decision Outcome|Considered Options)' c0fbc345 | wc -l    # records in MADR's form: 0
git show c0fbc345:studies/class-model/framework.md | wc -w                     # the draft: 9184
```

## Review taken

From [review-adr-0001.md][RA], on this record at `502b8715`:

| Finding | What changed |
| --- | --- |
| D1 | Row 3 adds the capability page (BIZBOK, with TOGAF's headings, its unreached text said so). Row 5 adds the need as a 29148 stakeholder requirement carrying the frame's fit fields, marked a convention. Row 7 adds the links, as 42010's correspondences, each named by the standard that defines it. |
| D2 | The Confirmation gives one check per part and the part a failure amends. It names the parts that only item 1b can confirm, and moves the frame's conditions and the cost to the pilot's brief. |
| D3 | Taken in `PLAN.md` by the coordinator. Here, the C-13 driver now rests on [L305] and [L371], and the C-14 driver is gone. |
| D4 | Taken in `PLAN.md` by the coordinator; nothing in this record. |
| D5 | The ranking rule is removed. The record cites [PLAN L97] and [F-1] in Consequences. |
| n1 | §1's stakeholders are people and organizations, not the `app` and `platform` kinds, with the builders and operators added, marked a choice. |
| n2 | MADR for founder decisions is marked a departure, resting on the definition the catalog quotes ([L117]). |
| n3 | The four outcomes stay a gate's; a founder's decision chooses an option or defers it. |
| n4 | The BRS is adopted beside the StRS. The SyRS and SRS are deferred by the decision on record, not tailored out. 29148's documents stand apart from arc42, which links to them ([L53]). |
| n5 | The FODA-versus-DDD conflict is resolved, marked a choice. DDD's per-context model and language are adopted. "Prefer small" is credited to the DDD Crew. |
| n6 | The departure from FODA's architecture models is stated apart from the conventions. |
| n7 | The record is amended only while proposed, and superseded once accepted. |
| n8 | The suspect rule now cites Polarion's scope ([L346]). |
| n9 | The generation convention's reason is C4's FAQ ([L100]), as a reading. |
| n10 | The established combinations, Views and Beyond and arc42 with C4 and ADRs, are considered. "No common form" is dropped. |
| n11 | Taken in part. RF is kept only as where the need was found. GitHub's documentation for `?plain=1` is not in the catalog, so the form stays a choice resting on [L330]. |
| n12 | The record is scoped to the documents' forms, and 12207's tailoring stays in the plan ([PLAN L119]). |


[catalog]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1
[RF]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1
[RF B9]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L154
[RF L16]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L16
[RF m17]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L224
[RF L19–L23]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L19-L23
[RF m26]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L267
[RF m27]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L268
[draft]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/framework.md?plain=1
[RA]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/41615dd0fbbea18a3684301c39030bd359c7088f/studies/class-model/review-adr-0001.md?plain=1
[PLAN L20]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/41615dd0fbbea18a3684301c39030bd359c7088f/PLAN.md?plain=1#L20
[PLAN L21–L25]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/41615dd0fbbea18a3684301c39030bd359c7088f/PLAN.md?plain=1#L21-L25
[PLAN L95]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/41615dd0fbbea18a3684301c39030bd359c7088f/PLAN.md?plain=1#L95
[PLAN L97]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/41615dd0fbbea18a3684301c39030bd359c7088f/PLAN.md?plain=1#L97
[PLAN L119]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/41615dd0fbbea18a3684301c39030bd359c7088f/PLAN.md?plain=1#L119
[STATE L33]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/STATE.md?plain=1#L33
[row 25]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/founder-decisions.tsv?plain=1#L26
[row 54]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/founder-decisions.tsv?plain=1#L55
[row 55]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/founder-decisions.tsv?plain=1#L56
[row 59]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/founder-decisions.tsv?plain=1#L60
[C-11]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/findings.tsv?plain=1#L138
[F-1]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/findings.tsv?plain=1#L143
[L13]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L13
[L20]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L20
[L28]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L28
[L40]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L40
[L42]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L42
[L52]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L52
[L53]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L53
[L55]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L55
[L57]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L57
[L59]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L59
[L60]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L60
[L61]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L61
[L68]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L68
[L70]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L70
[L72]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L72
[L80]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L80
[L83]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L83
[L84]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L84
[L85]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L85
[L86]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L86
[L88]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L88
[L90]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L90
[L96]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L96
[L100]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L100
[L111]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L111
[L113]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L113
[L117]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L117
[L118]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L118
[L120]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L120
[L121]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L121
[L156]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L156
[L158]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L158
[L162]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L162
[L173]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L173
[L175]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L175
[L177]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L177
[L187]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L187
[L188]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L188
[L189]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L189
[L191]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L191
[L197]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L197
[L199]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L199
[L236]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L236
[L238]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L238
[L241]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L241
[L242]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L242
[L245]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L245
[L247]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L247
[L250]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L250
[L251]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L251
[L253]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L253
[L256]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L256
[L262]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L262
[L266]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L266
[L273]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L273
[L274]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L274
[L276]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L276
[L305]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L305
[L321]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L321
[L324]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L324
[L330]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L330
[L339]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L339
[L340]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L340
[L345]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L345
[L346]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L346
[L363]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L363
[L371]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L371
[L384]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L384
[L414]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L414
[L424]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L424
[L443]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L443
[L508]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L508
[L509]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L509
