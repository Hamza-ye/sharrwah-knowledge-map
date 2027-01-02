# The pilot's acceptance conditions: input for its brief, not in force

**What this is.** This file holds the conditions moved out of ADR-0001 when it was cut back to its form ([F-2]). Before the cut, they stood in its Confirmation ([ADR L73–L87]). Section 1 is ADR-0001's confirmation: the pilot's brief takes its checks whole, and changing or dropping one amends ADR-0001 first. Section 2 is input the brief may take or refuse, with reasons. The pilot's brief, step (d2) ([STATE, (d2)]), takes what it adopts, and its inspection checks each one. The conditions are of two kinds:
- the checks that the record's forms hold on the first capability's documents (section 1);
- the conditions that test the plan's frame and the step, which the record does not decide (section 2).

## 1. The forms' checks, part by part

MADR's Confirmation is to "Describe how the implementation of/compliance with the ADR can/will be confirmed" ([L120]). Each part of ADR-0001's outcome is confirmed by its own check, on the documents that exercise it, and a failure amends only that part. A reader who wrote none of the documents reviews them ([PLAN L101]). M is a check by script, R a check by that reader.

| ADR-0001 part | Confirmed by | Its check | A failure amends |
| --- | --- | --- | --- |
| Capability pages | the first capability's page | M: generated from ids; its parent is in the map, or the map holds it as a top one (*amended, 1*); each heading is filled or held as a known issue. R: its name states an ability ([L273]) | that part |
| Requirements: the needs | the first capability's needs | M: one StRS entry per need, with every row under exactly one need or a stated reason why it has none (*amended, 2*), and with its parent capability, an origin at a commit and the fit's attributes; a layer from the list ([PLAN L21]); a Shopify locator at a commit for any layer but buildable or none. R: each is "well-formed" ([L253]), by the four points of [the design](DR-needs-design.md), section 1 (*amended, 3*) | that part |
| Domain | the capability's models, dictionary entries and place on the context map | M: each model rebuilds from the tables; each relation names its target by id, or is a known issue ([F-1]); each event that moves a state names both states, or says `not stated` for an end its source leaves open, with its question, and at least one move names both (*amended, 5*); each term resolves to one dictionary entry with its source ([L197]); its records lie in one context, and each relation that crosses two contexts is typed by a pattern ([L162]) (*amended, 4*) | that part |
| Links | the capability's links | M: each link stores both ends' versions; each rule's standing is recorded ([L42]); in a shadow copy, a changed item marks exactly its child links suspect ([L346]) | that part |
| Decisions, for an architecture decision | one record that the capability raises | M: MADR's sections in order, a status from its list, each option with its evidence, each affected element resolving ([L40]) | that part |
| Conventions | all of the capability's documents | M: each rebuilds byte for byte; its diagrams are Mermaid text; each ends with its known issues as questions; every citation resolves at its pinned commit | that convention |
| Architecture, Diagrams, the BRS, and Decisions for a founder decision | item 1b's documents only: arc42's system-level sections, among them §3, §5 and §7 ([L55], [L57], [L59]); C4's context, container and deployment diagrams ([L83], [L84], [L90]); the BRS ([L241]); the first founder decision | the same kind of check, fixed in item 1b's brief | that part |

**Amended on 28 December, on the inspection of the pilot's brief** ([PL-1](../inspection-PL.md)), and in ADR-0001 with it. Each is listed for the founder's veto as ruling R14 of [the pilot's brief](PL-pilot.md):
1. 132 of the map's 367 capabilities have no parent, so the check as written fails on any of them.
2. Two rows can state one need, so an entry for each row would state it twice. Every row is still accounted for.
3. The catalog holds the word and not 29148's own characteristics ([L520]), so the reader needs stated points to judge by.
4. A pattern describes the contact between two contexts, so a relation inside one has none.
5. Added on the re-check ([PL-32](../inspection-PL.md)): a source can say which state is reached and leave open which was left, and a guess would be worse than the question.

**Two design choices for the briefs to take or refuse:**
- **The capability page's headings, filled from the model.** *A choice, and a reading:* People from the actors, Processes from the states and events, Information from the records. TOGAF's chapter 10 headings are known, but its definition text was not reached ([L266]).
- **arc42 §1's stakeholders, for item 1b.** *A choice:* the people and organizations of 42010's definition ([L20]):
  - merchants and their staff;
  - buyers;
  - partners and app developers;
  - the carriers and the payment and identity services the platform deals with;
  - the platform's builders and operators;
  - the founder.

  The actor kinds `app` and `platform` are systems, so they are not listed as stakeholders.

## 2. Conditions on the plan's frame and the step

These can fail while every form is right, and pass while a form is wrong. So they belong to the pilot, not to ADR-0001:
- **The goal restatement:** each need is stated without a platform's term, as the frame requires ([PLAN L20]).
- **The reading's reliability:** the second reader's kappa on Shopify's layer is at least 0.61 ([PLAN L30]), after one sharpening at most.
- **The impact set:** it is computed from the model's links. Today it cannot be: 225 of the 243 relation fields name no target record ([F-1]). The plan lists candidates unranked until they do ([PLAN L97]).
- **The cost:** the step stays within its estimate's top, with the estimate taken from measured unit costs ([PLAN L98]).

[F-1]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/studies/class-model/findings.tsv?plain=1#L143
[F-2]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/studies/class-model/findings.tsv?plain=1#L145
[STATE, (d2)]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/STATE.md?plain=1#L30
[PLAN L20]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/PLAN.md?plain=1#L20
[PLAN L21]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/PLAN.md?plain=1#L21
[PLAN L30]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/PLAN.md?plain=1#L30
[ADR L73–L87]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/architecture/adr/0001-document-with-published-standards.md?plain=1#L73-L87
[PLAN L97]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/PLAN.md?plain=1#L97
[PLAN L98]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/PLAN.md?plain=1#L98
[PLAN L101]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/PLAN.md?plain=1#L101
[L20]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L20
[L40]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L40
[L42]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L42
[L55]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L55
[L57]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L57
[L59]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L59
[L83]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L83
[L84]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L84
[L90]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L90
[L120]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L120
[L162]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L162
[L197]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L197
[L241]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L241
[L253]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L253
[L266]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L266
[L273]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L273
[L520]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L520
[L346]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/standards-catalog.md?plain=1#L346
