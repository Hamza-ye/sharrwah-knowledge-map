---
status: proposed
date: 2026-12-28
decision-makers: the engineering lead (the coordinating session)
consulted: an independent reviewer
informed: the founder
---

# Document the work with published standards, adopted as their authors publish them

## Context and Problem Statement

The work documents the class's domain, its requirements, the architecture and the decisions. Measured at [`c0fbc345`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3) (commands below):
- the domain holds 1,960 rows (`rows`), written as the platforms' mechanisms: in 534 of the 585 rows Shopify meets once asked how, its words differ from the row's ([STATE L33]);
- no table has a column for a need, a fit, a definition or a context (`columns_for_need_layer_degree_definition_context`: none);
- the working files hold no diagram and no decision record (0 and 0);
- a documentation framework of the work's own was drafted, in 9,184 words ([draft]).

Which forms should the documents take?

## Decision Drivers

- **Only what is needed:** "**only** the most-needed topics" ([L60]); "Document only what your stakeholders need" ([L70]); on full traceability, "It's horribly expensive" ([L68]).
- **The required items:** 29148 specifies "the required information items" and their "required contents" ([L238]), with a normative annex of tailoring policies ([L245]).
- **Traced origins:** "Most of the problems attributed to poor RT were found to be due to the lack of (or inadequate) pre-RS traceability" ([L324]).
- **Linked documents, re-checked on change:** correspondences between elements ([L28]); "Changes to the baseline need to be re-propagated through this chain" ([L321]).
- **Sources a reader can find:** "the inability to locate and access the sources of requirements … was the most commonly cited problem" ([L330]); 42010 leaves the medium open ([L13]).

## Considered Options

1. A documentation framework of the work's own.
2. SEI's Views and Beyond ([L508]).
3. arc42 with C4 and ADRs, kept as docs-as-code ([L509]).
4. Option 3, with published forms for what it lacks: the capability, the domain's models, the requirements and the links.

## Decision Outcome

Chosen option: 4, because option 3 has no form for a capability, a need or a link ([L509]), and each addition is a published form.

| Part | Standard, as published | Tailored by its own clause, or a departure |
| --- | --- | --- |
| Architecture | arc42's twelve sections ([L52]) | §8 holds "**only** the most-needed topics" ([L60]); each section, "what your stakeholders need" ([L70]); §1 links to the requirements ([L53]) |
| Diagrams | C4, where it maps itself onto arc42 ([L96]) | Only the levels "that add value" ([L88]) |
| Capability pages | BIZBOK's capability ([L273]) and capability map ([L274]), under TOGAF's chapter 10 headings ([L266]) | The headings only: TOGAF's text was not reached ([L262], [L266]) |
| Domain | FODA's context, entity-relationship, features and functional models and its dictionary ([L187], [L188]), each element with its source ([L197]); DDD's "domain model and its ubiquitous language per bounded context; the context map" ([L177]) | FODA has no tailoring clause. *A departure:* its architecture models ([L189]) give way to arc42's. *A choice* where the two conflict on scope ([L443]): FODA's dictionary for the class's vocabulary, each context's language for Sharrwah's design ([L158]). DDD's quotes are secondary ([L156]) |
| Requirements | 29148's information items ([L241–L244]) | None dropped: Annex C ([L245]) was not reached ([L236]). A need is one StRS requirement, its capability its parent ([L250]), the frame's fit its attributes ([PLAN L21–L25]): *a convention*, 29148's attribute list being unreached ([L247]) |
| Decisions | MADR 4.0.0 ([L118]) | *A departure* from MADR's definition ([L117]): a founder's decision is proposed in the same form and, once taken, recorded as its row in [`founder-decisions.tsv`](../../founder-decisions.tsv) |
| Links | 42010's correspondences ([L28]), each rule's standing recorded ([L42]): FODA's source ([L197]), 29148's trace ([L250]), a decision's affected elements ([L40]), arc42's black box ([L68]) | Suspect on a change, to child items only ([L346]); a person sets each valid or invalid ([L339]) |

**Conventions where the standards are silent,** each *a choice*:
- **Generated** from the model's tables, as C4's FAQ treats "the software architecture model as being a data structure that you can visualise in different ways" ([L100]).
- **Diagrams** in Mermaid text; C4 is "Notation independent . Tooling independent ." ([L80]).
- **Known issues** as IBIS issues, which "have the form of questions" ([L384]).
- **Citations** as links that locate their source ([L330]): relative between whole files; a permalink pinned to the full commit, `?plain=1` before a line anchor, for a line or a fact; a full URL for a commit, issue or pull request.

### Consequences

- Good: each document has a published form, and each tailoring cites its clause.
- Bad: no 42010 conformance is claimed; arc42, *a reading* of the catalog's, lacks its "viewpoint specifications, stakeholder-to-concern mapping or correspondence rules" ([L72]).
- Bad: the trace goes further than arc42 advises ([L68]).
- Bad: 225 of the model's 243 relation fields name no target record ([F-1]); those relations start as known issues.
- Bad: *a reading:* seven forms and four conventions are assembled by the work, and their fit is what the confirmation tests.

### Confirmation

Confirmed when the first capability's documents and item 1b's system-level documents are built in these forms and pass each part's checks, fixed before they run ([PL-acceptance.md](../../studies/class-model/briefs/PL-acceptance.md)), under an independent review. Section 1 of that file is this confirmation: the pilot's brief takes its checks whole, and changing or dropping one amends this record first.

*Amended on 28 December 2026*, on the inspection of the pilot's brief ([PL-1 and PL-32](../../studies/class-model/inspection-PL.md)): five checks of that section now read as it marks them. A capability's parent is in the map, or the map holds it as a top one; a requirement is one entry a need, with every row accounted for; "well-formed" is judged by four stated points, 29148's own being unreached; only a relation that crosses two contexts is typed by a pattern; and an event may say `not stated` for a state its source leaves open, with its question, if at least one move names both.

## Pros and Cons of the Options

### A documentation framework of the work's own
- Good: its quotes and counts checked out ([RF L19–L23]).
- Bad: 9 blocking findings ([RF L16]); seven views that would be stubs ([RF m26]).

### SEI's Views and Beyond
- Good: one package, with a "Mapping between views" ([L508]).
- Bad: only its comparison note was reached ([L508]); *a reading:* it covers the architecture alone.

### arc42 with C4 and ADRs
- Good: established; C4 maps onto arc42 ([L96]), which names the ADR ([L61]).
- Bad: "No traceability or viewpoint layer comes with it" ([L509]).

## More Information

- **Not adopted, not ruled out:** 42010's requirements for a framework; ISO/IEC 26550's reference model; DDD's subdomains, unreached in Evans's words ([L175]); value streams ([L275]).
- **Sources:** [the catalog][catalog]; the reviews, [of the draft][RF] and [of this record][RA]; [the draft][draft].
- **The counts,** from the repository root:

```sh
git show c0fbc345:studies/class-model/framework.md | sed -n '/^```python$/,/^```$/{//!p}' | python3 -I - | grep -E '^(rows|columns_for_need_layer_degree_definition_context):'
git grep -l -E '```mermaid|@startuml' c0fbc345 -- . ':!evidence' | wc -l       # diagrams outside the evidence: 0
git grep -l -E '^#+ (Decision Outcome|Considered Options)' c0fbc345 | wc -l    # records in MADR's form: 0
git show c0fbc345:studies/class-model/framework.md | wc -w                     # the draft: 9184
```

[RA]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/studies/class-model/review-adr-0001.md?plain=1
[RF]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1
[catalog]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1
[draft]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/framework.md?plain=1
[F-1]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/studies/class-model/findings.tsv?plain=1#L143
[RF L16]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L16
[RF L19–L23]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L19-L23
[PLAN L21–L25]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/PLAN.md?plain=1#L21-L25
[RF m26]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L267
[STATE L33]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/STATE.md?plain=1#L33
[L13]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L13
[L28]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L28
[L40]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L40
[L42]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L42
[L52]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L52
[L53]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L53
[L60]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L60
[L61]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L61
[L68]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L68
[L70]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L70
[L72]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L72
[L80]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L80
[L88]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L88
[L96]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L96
[L100]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L100
[L117]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L117
[L118]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L118
[L156]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L156
[L158]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L158
[L175]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L175
[L177]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L177
[L187]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L187
[L188]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L188
[L189]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L189
[L197]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L197
[L236]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L236
[L238]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L238
[L241–L244]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L241-L244
[L245]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L245
[L247]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L247
[L250]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L250
[L262]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L262
[L266]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L266
[L273]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L273
[L274]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L274
[L275]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L275
[L321]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L321
[L324]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L324
[L330]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L330
[L339]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L339
[L346]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L346
[L384]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L384
[L443]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L443
[L508]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L508
[L509]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L509
