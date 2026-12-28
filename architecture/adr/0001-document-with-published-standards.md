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

The draft of 28 December specified a documentation framework of the work's own in 9,184 words ([draft]), and its review found 9 blocking findings ([review L16]). Which forms should the documents take, and who tailors them?

## Decision Drivers

- arc42: "**only** the most-needed topics" ([L60]); "Document only what your stakeholders need" ([L70]); and, on full traceability, "If you can, you should definitely avoid it: It's horribly expensive" ([L68]).
- 29148 specifies "the required information items" and their "required contents" ([L238]), with a normative annex of tailoring policies, Annex C ([L245]).
- Tracing to origins: "Most of the problems attributed to poor RT were found to be due to the lack of (or inadequate) pre-RS traceability" ([L324]).
- Downward derivation, with suspect links: "If you change the contents of either artifact, the status of the link becomes suspect" ([L338]); "Changes to the baseline need to be re-propagated through this chain" ([L321]).
- Links a reader can follow: "the inability to locate and access the sources of requirements and pre-RS work was the most commonly cited problem" ([L330]); arc42 "works particularly well as docs-as-code … Keep it in git, right next to your code" ([L509]). 42010 leaves the medium open ([L13]); the founder, as a reader, asked for links that open on GitHub ([C-11]).
- The founder's corrections hold: nobody asks them what Sharrwah is before the domain lays out the options ([C-13]), and every rule comes from a standard ([C-14]).

## Considered Options

1. A documentation framework of the work's own (the draft).
2. Published templates adopted as is, tailored only by their own clauses.
3. No common form.

## Decision Outcome

Chosen option: 2, because it meets the drivers with forms a reader already knows, and leaves the work to specify only the conventions the standards are silent on.

| Part | Standard, as published | What is tailored, by the standard's own clause |
| --- | --- | --- |
| Architecture | arc42's twelve sections ([L52]) | §8 holds "**only** the most-needed topics" ([L60]); each section only "what your stakeholders need" ([L70]). §1's "relevant stakeholders and their expectations" ([L53]) are the classes the domain's 7 actor kinds name (`actor_kinds`), with the founder. |
| Diagrams | C4, placed as C4 maps itself onto arc42: "Context and Scope => System Context diagram Building Block View (level 1) => Container diagram" ([L96]) | Only the levels "that add value" ([L88]); component diagrams only where they do ([L85]); no code diagrams in long-lived documents ([L86]). |
| Decisions | MADR 4.0.0 ([L118]), for every decision, the founder's included | Its optional sections, where a decision needs them ([L118]). *A reading:* no field limits the template to architecture; the name "Markdown Any Decision Records" is MADR's own, not quoted in the catalog. A founder decision's options come from the domain's evidence, its outcome "Go, Kill, Hold, or Recycle" ([L414]). |
| Domain | FODA's context model, which "defines the scope of a domain analysis" ([L187]); its entity-relationship, features and functional models and terminology dictionary ([L188], [L191]); DDD's context map ([L162]) | FODA quotes no tailoring clause; its modelling may run "in parallel or iteratively" ([L199]). Its architecture models give way to arc42's, *a choice* between standards. The context map stays small: "Prefer small context maps for explicit questions" ([L173]); its quotes are secondary, and "each quote must be checked against the Reference before anything rests on it" ([L156]). |
| Requirements | 29148's StRS outline, 9.4.1 to 9.4.19 ([L242]) | By Annex C ([L245]), whose text, like clause 9's content, was not reached ([L236]): until it is, every heading stays. |

**Conventions where the standards are silent,** each *a choice*:
- **Generated documents:** each view is generated from the model's tables, since consistency "can be partially checked, for example, through the consistency of the AD elements established" ([L44]).
- **Links:** a relative link between whole files; a line or a fact at a commit, inside or across repositories, a permalink pinned to the full commit with `?plain=1` before the anchor, since a relative link drifts with the file ([B9]); a commit, issue or pull request by its full URL.
- **Diagrams** are Mermaid text; C4 is "Notation independent . Tooling independent ." ([L80]).
- **Known issues** are IBIS issues: "Issues have the form of questions", and "Issues are raised, argued, settled, 'dodged', or substituted" ([L384]).
- **Suspect links:** each link stores its ends' versions; a changed source marks every link below it suspect ([L338], [L321]), until a reader who wrote neither end checks it ([L424]).
- **Decision candidates** are raised only with their evidence, and ranked by an impact set computed from the model's links, Arnold and Bohner's "estimated impact set" ([L352]), never by a list their author writes ([B1]); by capabilities, not rows, which also measure reading depth ([B2]). A hypothesis has no rank and no place in the queue until measured ([B3]).

**Who tailors:** the decision-makers. A tailoring under a standard's clause amends this record, citing the clause; one with no clause is a decision record of its own. The consulted reviewer checks each.

### Consequences

- Good: forms readers know; each tailoring cites its standard; the founder's decisions get the same record as engineering's ([B6]); nothing of the work's own beyond the conventions.
- Bad: no 42010 conformance is claimed; arc42 states no relation to it and, *a reading* of the catalog's, lacks "the viewpoint specifications, stakeholder-to-concern mapping or correspondence rules" ([L72]).
- Bad: the trace goes further than arc42 advises ([L68]); its upkeep is measured on the first documents.
- Bad: 29148's tailoring cites no clause until Annex C is read ([L245]); the DDD quotes are secondary ([L156]).
- Bad: the review's content findings move to the first documents: one need per row ([B4]), suspect links over the whole chain ([B5]), criteria that can fail ([B7]), cost from measured units ([B8]).

### Confirmation

The first capability's documents, built in these forms and chosen by measure so the result speaks for the others ([B7]), with acceptance criteria fixed before they run. Any of these fails it: a form's check can't run on them; a need can't be stated without a platform's term; the second reader's kappa on Shopify's layer stays below 0.61 after one sharpening ([PLAN L30]); the impact set comes only from its author's list; a changed source doesn't mark exactly its dependents suspect; a citation doesn't resolve; the cost passes its estimate's top, set from measured units ([B8]). A reader who wrote none of it reviews them. The record stays proposed until that passes. If they show it wrong, it is amended while proposed, or superseded later, "we will keep the old one around, but mark it as superseded" ([L111]); never edited silently.

## Pros and Cons of the Options

### A documentation framework of the work's own
- Good: its 121 quotes match the catalog, each concern is framed, its counts reproduce, and a reader would see established documents ([review L19–L23]).
- Bad: 9 blocking findings ([review L16]), among them ranks resting on belief ([B1], [B2], [B3]), no form for the founder's decisions ([B6]) and links in the wrong form ([B9]); the founder's words as vocabulary ([m17]); seven views that would be stubs ([m26]) and a 22-row template ([m27]).

### Published templates, tailored by their own clauses
- Good: known forms; each tailoring traceable to a clause.
- Bad: the trace, suspect links and ranking remain conventions of the work's own; no 42010 conformance.

### No common form
- Good: nothing to set up.
- Bad: "The documentation of required information is no guarantee of its traceability" ([L328]); terms drift, against arc42's aim that stakeholders "do not use synonyms and homonyms" ([L64]).

## More Information

- **Catalog lines cited:** [L13], [L44], [L52], [L53], [L60], [L64], [L68], [L70], [L72], [L80], [L85], [L86], [L88], [L96], [L111], [L118], [L156], [L162], [L173], [L187], [L188], [L191], [L199], [L236], [L238], [L242], [L245], [L321], [L324], [L328], [L330], [L338], [L352], [L384], [L414], [L424], [L509], all in [the catalog at `c0fbc345`][catalog]. **The review:** [review-framework.md][review]. **The draft at its last commit:** [framework.md at `c0fbc345`][draft].
- **Not adopted here, and not ruled out:** 42010's requirements for a framework, and ISO/IEC 26550's reference model.
- **The counts,** from the repository root:

```sh
git show c0fbc345:studies/class-model/framework.md | sed -n '/^```python$/,/^```$/{//!p}' | python3 -I - | grep -E '^(rows|columns_for_need_layer_degree_definition_context|actor_kinds):'
git grep -l -E '```mermaid|@startuml' c0fbc345 -- . ':!evidence' | wc -l       # diagrams outside the evidence: 0
git grep -l -E '^#+ (Decision Outcome|Considered Options)' c0fbc345 | wc -l    # records in MADR's form: 0
git show c0fbc345:studies/class-model/framework.md | wc -w                     # the draft: 9184
```

[catalog]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1
[review]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1
[draft]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/framework.md?plain=1
[L13]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L13
[L44]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L44
[L52]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L52
[L53]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L53
[L60]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L60
[L64]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L64
[L68]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L68
[L70]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L70
[L72]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L72
[L80]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L80
[L85]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L85
[L86]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L86
[L88]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L88
[L96]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L96
[L111]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L111
[L118]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L118
[L156]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L156
[L162]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L162
[L173]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L173
[L187]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L187
[L188]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L188
[L191]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L191
[L199]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L199
[L236]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L236
[L238]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L238
[L242]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L242
[L245]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L245
[L321]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L321
[L324]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L324
[L328]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L328
[L330]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L330
[L338]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L338
[L352]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L352
[L384]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L384
[L414]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L414
[L424]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L424
[L509]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L509
[PLAN L30]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/PLAN.md?plain=1#L30
[STATE L33]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/STATE.md?plain=1#L33
[review L16]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L16
[review L19–L23]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L19-L23
[C-11]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/findings.tsv?plain=1#L138
[C-13]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/findings.tsv?plain=1#L140
[C-14]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/findings.tsv?plain=1#L141
[B1]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L35
[B2]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L49
[B3]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L59
[B4]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L73
[B5]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L89
[B6]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L104
[B7]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L121
[B8]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L142
[B9]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L154
[m17]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L224
[m26]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L267
[m27]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/review-framework.md?plain=1#L268
