# The documentation framework: its viewpoints, from the standards, and their fit with what the work holds

**Not in force: a draft under revision (28 December).** Nothing builds on it until its review is taken (`studies/class-model/review-framework.md`: B1 to B9 blocking, m1 to m28 minor) together with two corrections from the findings register (`studies/class-model/findings.tsv`):
- **C-13:** the founder is never asked what Sharrwah is, its scope, markets or business model before the domain's views lay out the options. The row SH1 below says otherwise and is wrong.
- **C-14:** the concerns and viewpoints come from what each standard requires, applied whole, with the system's stakeholders taken from the domain. K1 to K7 below name the founder's messages as their origin and are wrong.

The revision is step (d1) of `STATE.md`'s path to the baseline gate; it was stopped before it changed anything.

**What this is.** An architecture description framework in ISO/IEC/IEEE 42010's sense, "conventions, principles and practices for the description of architectures" (catalog L29), which (in its 2011 form) conforms when it specifies concerns, stakeholders, viewpoints and "correspondence rules, integrating the viewpoints" (L38). It specifies the documents the work produces, then measures whether what the work holds can feed them (`STATE.md`, "Resume here", step (d1)). It decides nothing for Sharrwah. It is a proposal until an agent that wrote none of it reviews it against the catalog and the founder gives the go at the baseline gate.

**Marks.** A bare L*n* is a line of `studies/class-model/standards-catalog.md`, and every quoted standard is quoted from there; a line of another file names its file. A count names its label in the output of the command at the end (section 7), run from the repository root at `2fa10761`. *A reading* and *a choice* are marked; a choice gives its reason. Every other form is the catalog's.

## 1. Stakeholders and their concerns

A stakeholder is a "role, position, individual, organization, or classes thereof, having an interest, right, share, or claim, in an entity of interest" (L20). A concern is a "matter of relevance or importance to a stakeholder" (L21). *A choice:* 42010:2022's stakeholder perspectives (L22) and aspects (L23) are not used, since the clauses that would require them were not reached (L31).

**Who reads, writes and decides these documents:**

| Id | Stakeholder | Interest |
| --- | --- | --- |
| SH1 | The founder | Decides what Sharrwah is, its scope, markets and business model, and passes each gate. Product line scoping is the product manager's: "Product management is primarily responsible for product line scoping" (L288). A gate's keepers "own/control the resources required" (L415). |
| SH2 | Engineering (the coordinating session) | Frames each concern and addresses it, and proposes the decisions. |
| SH3 | Agents working from briefs | Write the views. They read this file before they start. |
| SH4 | Independent readers: reviewers, test authors, auditors | Check that each view conforms, and "should not have any direct responsibility for the software products they audit" (L424). |
| SH5 | The local capture agent | Captures evidence on request (`CLAUDE.md`, "handoffs/"). |
| SH6 | Sharrwah's builders and operators | Read the architecture they will build and run. |

**Who the system serves, as the evidence shows them.** The domain's 276 actor rows name staff 134 times, app 76, merchant 25, platform 13, buyer 10, outside party 9 and partner 9 (`actor_kinds`). Their concerns enter the model as needs (V2), each traced to evidence, and not as concerns of this framework. *A choice:* this way, what a merchant needs comes from the evidence and never from this document's wording (K2).

**The concerns.** Each is stated as a question, as IBIS states issues: "Issues have the form of questions" (L384). The founder's notes (`founder-messages/2026-12-28-established-documents-and-decisions.md`, sections 1 to 4) are a stakeholder's input. Each one is restated below as a concern with an established home, and none is taken as a specification.

| Id | Concern | Whose | Origin | Framed by |
| --- | --- | --- | --- | --- |
| K1 | Can a reader who knows the standards read each document without learning a form made for this work? | SH1, SH6 | founder §1; 42010's framework (L29) | V1, V6; every view, through G1 to G5 |
| K2 | Does each element trace back to its origin, the evidence at a commit or a founder's row, and forward to what rests on it? | SH1, SH4 | founder §4; "from its origins, through its development and specification" (L316) | V1, V2, V4, V6, V7, V11; CR-4, CR-5 |
| K3 | What does a decision touch, is keeping it open safe, and what changes when it is taken later? | SH1 | founder §1; the catalog's "Deferral and impact" (L480 to L503) | V11, V13 |
| K4 | What is missing before a document or decision can rest on its inputs, and in what order is it produced? | SH1, SH2 | founder §4; each view's "known issues" (L34, L44) | V11; every view's known issues (G3); section 5 |
| K5 | When a source changes or is found wrong, what does that affect, and is the affected work marked until it is checked again? | SH2, SH4 | founder §4; "Changes to the baseline need to be re-propagated through this chain" (L321) | V7, V11, V13; CR-4 |
| K6 | Why is a risky decision risky, by measure rather than by its author's belief? | SH1 | founder §2; "Risks are potentially problematic architectural decisions" (L220) | V2, V11, V12, V13; section 4 |
| K7 | Who decides the business model, and what do the references show of its options? | SH1 | founder §3; the BRS's "business model" heading (L241); scoping "analyzes the products from an economic point of view" (L288) | V7 |
| K8 | Which needs does the class serve, and how, and at which layer, does Shopify meet each? | SH1, SH2 | `PLAN.md` L19 to L30 (founder row 59) | V1, V2, V7, V8 |
| K9 | What varies from one market to another, for what cause, and when is it bound? | SH1, SH6 | `PLAN.md` L14, L28; "characteristics that may differ among members of the product line" (L293) | V3, V7, V9, V10 |
| K10 | Which records, states, rules and actors does the class hold? | SH2, SH6 | `PLAN.md` L11; FODA's domain model (L188) | V4, V5 |
| K11 | Does each term mean one thing wherever it is used? | SH1, SH3, SH6 | so that all "do not use synonyms and homonyms" (L64); DDD (L158) | V6, V9 |
| K12 | What are the solution's parts, interfaces and dependencies, and what does each part hide? | SH6 | `PLAN.md` L17; "those that affect the structure, non-functional characteristics, dependencies, interfaces" (L107) | V3, V8, V9, V10 |
| K13 | Which qualities must the platform meet, stated so they can be tested? | SH1, SH6 | quality scenarios "make quality requirements concrete and allow to decide whether they are fulfilled" (L62) | V7, V12 |

**Coverage.** "Each identified concern ( above ) must be framed by at least one viewpoint" (L32). The last column shows that each one is. The check is mechanical: each K-id appears in at least one viewpoint's "Frames" line below.

**The forms the founder named, checked against the catalog.** The founder named these forms: 42010 with arc42 and C4, ADRs, bounded contexts, a lightweight ATAM, and a page for each capability. They are read here as concerns K1, K3, K12 and K13. The catalog shows each form as the established one for its concern, with three qualifications:
- **arc42 and C4 state no relation to 42010** (L72, L96). So this framework supplies the parts of 42010 that arc42 lacks: the stakeholders, concerns, viewpoints and correspondences.
- **The SEI's lightweight variant is the QAW** (L232), and DCAR was not reached. V12 and V13 take ATAM's outputs (L216). Which evaluation runs is a matter of process, and 42010 "does not specify the processes" (L13).
- **TOGAF's text defining a capability was not reached** (L266). The capability page is therefore built from BIZBOK's cross-maps (L276), and this is recorded as a known issue (OI-19).

## 2. The viewpoints

A viewpoint is a "set of conventions for the creation, interpretation and use of an architecture view to frame one or more concerns" (L24). "An AD includes exactly one architecture view for each architecture viewpoint used" (L33), and each view holds "a record of any known issues within a view with respect to its governing viewpoint" (L34).

**Conventions for every view** (*a choice* each):
- **G1. Views are generated.** A view's model-based components are generated by script from the model's tables, and each says so in its header. Prose appears only where a component is not model-based: "some parts of a view are model-based while others may not be" (L26). *Reason:* one model behind every view, so the views cannot drift apart.
- **G2. Each element carries its origin:** an evidence locator at a commit (as the tables' `evidence` column holds), a founder's row, or a catalog line. It never names a brief, a plan line or a report as its source. *Reason:* "Most of the problems attributed to poor RT were found to be due to the lack of (or inadequate) pre-RS traceability" (L324).
- **G3. Each view ends with its known issues,** each held as an IBIS issue (section 4). They "could include: inconsistencies, items to be completed, open or unresolved issues" (L44).
- **G4. Diagrams are text** (Mermaid or PlantUML), so they can be generated and compared. C4 is "Notation independent . Tooling independent ." (L80).
- **G5. Each view states the standing of its sources:** primary text, secondary text, or headings only (L515–L529).
- **G6. Every citation is a link a reader can follow on GitHub's web interface** (the founder, 28 December; the framing of 26 December, row 2). *A choice*, in GitHub's own forms:
  - inside this repository, a relative link;
  - across repositories, a permalink pinned to the commit cited: `https://github.com/<owner>/<repo>/blob/<sha>/<path>#L<n>-L<m>`;
  - a commit, an issue or a pull request, by its full URL, since GitHub links `#12` or a bare SHA only in issues, pull requests and comments, not in a repository's files.

  The citation keys stay as the checks read them; a generated view renders each key as its link. *Its check:* every link in a generated view resolves, the in-repository ones against the tree, the cross-repository ones against the local clone at the pinned commit.

The viewpoints cover the domain (V1 to V6), the requirements (V7) and the architecture (V8 to V13). Each "Conforms when" entry marks a mechanical check M and a reader's check R.

**V1. Capability map and capability pages.**
- *Applies:* BIZBOK. A capability is "A particular ability or capacity that a business may possess or exchange to achieve a specific purpose or outcome" (L273). A capability level is "the depth of decomposition for a given capability" (L274). "Capabilities enable stages within various value streams and require certain information" (L276). 42010: "The problem description can be expressed with an architecture definition of a set of operational capabilities" (L46).
- *Frames:* K8, K1, K2.
- *Model kinds:*
  - the map, a hierarchy by `parent`;
  - one page for each capability, holding its name, description and parent, the needs it serves (V2), the records it requires (V4), its fit and variability (V2, V3), and the decisions that affect it (V11).
- *Inputs:* `merged/capabilities.tsv`; the records' `cap_ids`; the needs, each with its capability.
- *Conforms when:*
  - M: there is one page for each capability; each parent exists; the page's lists are generated from the ids; each need names a capability.
  - R: the name states an ability, and each platform's own term is kept as a synonym with its source (V6). Today all 367 names carry platforms' terms (`caps_named_with_a_platform`).

**V2. Needs, and Shopify's fit.**
- *Applies:*
  - ISO/IEC/IEEE 29148: requirements "upward from which a requirement is derived are called parent requirements" (L250), and validation is "confirmation that requirements … define the right system as intended by the stakeholders" (L253).
  - ISO/IEC 26550: "features are syntheses of the needs of stakeholders" (L289).
  - ISO/IEC 26551: application requirements engineering serves to "identify gaps between domain features and application specific features" (L307).
  - The layers, the degrees and the three outcomes are not a standard's. They are the frame in force, a founder's decision rather than a standard's form (`PLAN.md` L19 to L30; founder row 59).
- *Frames:* K8, K2, K6.
- *Model kinds:*
  - the need list: a statement naming no platform's mechanism, its parent, its capability, and the rows beneath it as how each platform meets it (`PLAN.md` L20);
  - the fit matrix: for each need, Shopify's layer (core, configuration, an extension it names, buildable, none), its degree (full, or partial with the unmet part), and a locator (`PLAN.md` L21);
  - the three outcome lists: fitted, misfit at Shopify, and product gap, the gaps isolated (`PLAN.md` L22 to L25).
- *Inputs:* the need statements; Shopify's cell; the layer and degree; the other platforms' cells; a second reader's agreement.
- *Conforms when:*
  - M: no need's statement contains a platform's term from V6. Each need has one fit, with a layer from the list and a degree. A layer other than buildable or none cites a Shopify locator at a commit. No product gap is linked from the baseline (CR-7). The second reader's kappa on the layer is at least 0.61 (`PLAN.md` L30).
  - R: the seeded second reading of the misfits and partial fits (`PLAN.md` L26).

**V3. Variability.**
- *Applies:*
  - FODA: the feature model "identifies common (i.e., mandatory), alternative, and optional features" (L191), with "mutually exclusive with" and "requires" statements and a binding time (L191). The context model holds a "Description of variability, including the range, frequency, and binding time" (L187).
  - 26550: the variability model "introduces variation points, types of variation for the variation points, variants … variability dependencies, and variability constraints" (L294).
- *Frames:* K9, K12.
- *Model kinds:*
  - the feature model over the needs: each need common, optional or alternative, with its "requires" and "mutually exclusive with" rules;
  - the table of variation points: each with its variants, each platform's realization, its market cause with its source, and how each platform binds it.
- *Inputs:* the needs; each platform's realization; the market causes; the platforms' binding times.
- *Conforms when:*
  - M: each need is classified. Each optional or alternative need either cites a market cause, or goes to V11 as a design alternative (`PLAN.md` L28). Each variation point has a binding time. The rules contain no contradiction.
  - R: engineering classifies, under the founder's veto, and never by a count of platforms (`PLAN.md` L28).

**V4. Information.**
- *Applies:* FODA's "entity-relationship model" (L188), and the entity form's "Source" field (L197). Within its context, a model "needs to be unified - that is to be internally consistent" (L158).
- *Frames:* K10, K2.
- *Model kinds:* an entity-relationship diagram, generated; an entity catalogue listing each record, its fields by kind, and each platform's term with its locator.
- *Inputs:* `records.tsv`, and `fields.tsv` with each field's kind and target.
- *Conforms when:* M: each relation field names its target record by id; each record and field cites a locator at a commit; the diagram is rebuilt from the tables.

**V5. Behaviour.**
- *Applies:* FODA's functional model, "(data-flow and finite state machine)" (L188).
- *Frames:* K10.
- *Model kinds:*
  - a state machine for each record: its states, the events that move between them, the actor that fires each, and the rules that guard them;
  - an actor-and-action table, each action with its authority.
- *Inputs:* states, events (with their from-state and to-state), rules, actors.
- *Conforms when:* M: each event that moves a state names its from-state and to-state; each state can be reached; each action names its authority; each element cites a locator.

**V6. Language: the domain dictionary.**
- *Applies:*
  - FODA's "domain terminology dictionary" and "standard vocabulary of domain experts" (L188); a synonym carries "[FROM <source name>]" (L197).
  - arc42 §12, "The most important domain and technical terms that your stakeholders use" (L64).
- *Frames:* K11, K1, K2.
- *Model kinds:* an entry for each term, holding:
  - the term, in this work's words, and its definition;
  - each platform's own term, [FROM the platform, with its locator];
  - its `meanings`. Where meanings differ, each meaning is listed with the platforms that hold it, as a recorded homonym.
- *Inputs:* the row names, the platforms' cells, `meanings`, and definitions.
- *Conforms when:*
  - M: each term used in any view resolves to one entry; each synonym has its source; each entry whose meanings differ lists each meaning.
  - R: no definition names a platform's mechanism.

**V7. Requirements.**
- *Applies:*
  - 29148's information items: the BRS, with its "business model" heading (L241), the StRS (L242) and the SyRS (L243); its traceability (L250) and traceability matrix (L251); and a baseline, a "formally approved version of a configuration item" (L258).
  - 26551: domain requirements "decompose features defined in product line scoping into initial requirements" (L306), and the process includes "Identify sources of domain requirements" and "Establish traceability" (L302).
- *Frames:* K2, K5, K7, K8, K9, K13.
- *Model kinds:*
  - the BRS. Its content is the founder's: mission, goals, business model and policies, each held as a founder's row. The references' options appear beside it as evidence (K7). *A reading:* the business model is decided by product management (L288), and the evidence shows the options, for example the 29 plan-gated settings (`settings_plan_gated`).
  - the StRS, as the domain requirements: each requirement from a need, carrying its variability;
  - the traceability matrix, generated: from need to requirement to decision to building block.
- *Inputs:* the needs (V2), the variability (V3), the founder's rows in force (38: `method_measures.py`, `rows_in_force`), and the platforms' quality evidence.
- *Requirement attributes:* *a choice*, because 29148's list (5.2.8) was not reached (L247). Each requirement holds an id, its statement, its parent (a need or a founder's row), its origin at a commit, its type, its variability, its verification, its status and its baseline.
- *Conforms when:*
  - M: each requirement has a parent and an origin; none rests on a product gap; the matrix is rebuilt; each baseline is fixed at a commit.
  - R: validation (L253): the founder validates the BRS, and a second reader validates the StRS.

**V8. Context.**
- *Applies:* arc42 §3 "delimits your system … from all its communication partners" (L55). The C4 system context diagram has the scope "A single software system", with the people and external systems "directly connected" (L83).
- *Frames:* K12, K8.
- *Model kinds:* a C4 system context diagram; arc42's business context table, giving each partner's inputs and outputs.
- *Inputs:* the actors and extension points, and what the class establishes against the slots it leaves for outside parties (`PLAN.md` L10).
- *Conforms when:* M: each person and system on the diagram maps to an actor kind or an extension point in V4 or V5, and each actor kind appears on it.

**V9. Bounded contexts and the context map.**
- *Applies:* DDD, quoted through secondary sources (L156):
  - DDD divides large models "into different Bounded Contexts and being explicit about their interrelationships" (L158);
  - a context's language evolves "as the team's understanding of the domain grows" (L160);
  - the nine context-map patterns (L162 to L171).
  
  arc42's FAQ places the domain model in §8 (L60).
- *Frames:* K11, K12, K9.
- *Model kinds:*
  - the context map: each relation typed by one of the nine patterns and by a team relationship;
  - for each context, its records and its language, one meaning for each term.
- *Inputs:* V6's differing meanings, V4's records and relations, V2's needs, and V11's decisions on the boundaries.
- *Conforms when:*
  - M: each record lies in exactly one context, or in a named Shared Kernel or Published Language; each relation is typed by one of the nine patterns; each of a context's terms maps to a dictionary entry (CR-2).
  - R: each boundary is a decision record, because a boundary is among "those that affect the structure" (L107).

**V10. Building blocks, runtime and deployment.**
- *Applies:*
  - arc42 §5: "the static decomposition of the system into building blocks"; "This view is mandatory for every architecture documentation" (L57). §6 (L58) and §7 (L59).
  - C4: the container diagram (L84); component diagrams "only … if you feel they add value" (L85); dynamic and deployment diagrams (L90).
  - Each black box holds "the requirements fulfilled or satisfied by this particular building block" (L68).
- *Frames:* K12, K9.
- *Model kinds:* the C4 container diagram, which is arc42's level 1 (L96); a component diagram where one adds value; dynamic diagrams for the state machines of V5; a deployment diagram.
- *Inputs:* V9's contexts, V11's decisions, V7's requirements, and V3's variation points.
- *Conforms when:* M: each block lists the requirements it fulfils; each variation point maps to the block that hides it (CR-6); the names agree with V8's (CR-8).

**V11. Decisions.**
- *Applies:*
  - arc42 §9: "Important, expensive, large scale or risky architecture decisions including rationales" (L61).
  - 42010: "An Architecture Decision affects AD Elements and pertains to one or more Concerns" (L40).
  - van Heesch et al.'s Decision Detail, Relationship and Chronology viewpoints (L141).
  - The template in section 4.
- *Frames:* K3, K6, K4, K2, K5.
- *Model kinds:*
  - the decision record (section 4);
  - the issue bank, which aids "the search for similar issues, the history of an issue, the consequences of previous decisions" (L385);
  - the relationship graph (L150) and the chronology (L150).
- *Inputs:* the concerns, the evidence under each issue, and the touch set measured from the model (section 4).
- *Conforms when:*
  - M: each record carries section 4's fields; each pertains to at least one K-id; each affected element exists; each status comes from the vocabulary; "Numbers will not be reused" (L111); the relations obey their constraints (L150); a rank is recomputed whenever the evidence under it changes (CR-4).
  - R: a reader who wrote none of it applies the candidate test.

**V12. Quality.**
- *Applies:*
  - arc42 §10: the quality tree, and scenarios (L62); §1 holds "The top three (max five)" quality goals (L53).
  - ATAM: the utility tree is "specified down to the level of scenarios, annotated with stimuli and responses, and prioritized" (L212), "translating the business drivers of a system into concrete quality attribute scenarios" (L230).
- *Frames:* K13, K6.
- *Model kinds:* the utility tree, running from business driver to quality attribute to scenario; each scenario with its stimulus, response, priority, parent driver and origin.
- *Inputs:* the business drivers (V7's BRS), the quality requirements (V7), and the platforms' quality evidence (`qualities.tsv`).
- *Conforms when:*
  - M: each scenario has a stimulus, a response, a priority and a parent driver, and cites its origin.
  - R: the stakeholders set the priorities, as "prioritized via a voting process involving the entire stakeholder group" (L213).

**V13. Risks.**
- *Applies:*
  - arc42 §11: risks "ordered by priority" (L63).
  - ATAM: risks and non-risks (L220); a risk record holds "an architectural decision (or a decision that has not been made)" (L221); a non-risk lasts only while its assumptions "must not change" (L222); sensitivity points and tradeoff points (L223, L224).
- *Frames:* K6, K3, K5.
- *Model kinds:* the risk record (L221); the non-risk, with its assumptions; the sensitivity and tradeoff points.
- *Inputs:* V11 and V12.
- *Conforms when:* M: each risk names a decision record and a scenario; each non-risk lists its assumptions, and turns suspect when one changes (CR-4); the list is ordered by the measured rank (section 4).

**The arc42 document, assembled from the views:**

| arc42 section | Built from |
| --- | --- |
| §1 Introduction and goals | section 1 here, V7's extract, and V12's goals |
| §2 Constraints | the founder's rows in force, and V7's constraints |
| §3 Context and scope | V8 |
| §4 Solution strategy | V11's accepted decisions, summarized |
| §5 to §7 Building blocks, runtime, deployment | V10 |
| §8 Cross-cutting concepts | V9's domain model, and V3's mechanism |
| §9 Decisions | V11 |
| §10 Quality | V12 |
| §11 Risks | V13 |
| §12 Glossary | V6, and V9's languages |

## 3. Correspondence rules

A correspondence is an "identified or named relationship between two or more architecture description elements" (L28). For each rule, the framework records "whether the rule holds (is satisfied) or otherwise record all known violations" (L42).

- **CR-1. From capability to need to fit.**
  - *Rule:* each need links to one or more capabilities; each capability page lists its needs and their fits; each fit belongs to one need. This is BIZBOK's "cross-mapping of capabilities to other business architecture domains" (L277), a "traceability" and "satisfaction" correspondence (L28).
  - *Check:* M, both ways.
  - *Known violation:* no need exists yet, and rows reach a capability only through their record (OI-1, OI-5).
- **CR-2. The class-wide dictionary against each context's language.**
  - *Rule:* the dictionary (V6) is the class's vocabulary across the five references, and it keeps homonyms as separate meanings rather than unifying them. Each bounded context (V9) has its own language. Each of its terms maps to one dictionary meaning, or is recorded as the context's own term with its origin.
  - *Where meanings differ:* a dictionary term whose meanings differ (448 rows `differ`, 26 `conflict`: `meanings`) becomes a question for V9: which context holds which meaning. It is raised as an issue and never settled by choosing one meaning for the whole class.
  - *Check:* M.
- **CR-3. A decision record to its concerns and elements.**
  - *Rule:* each record's `pertains_to` names concern ids from section 1, and its `affects` names element ids that exist (L40). Each element's page lists the records that affect it, generated both ways. Tyree's "Related artifacts" are "the related architecture, design, or scope documents that this decision impacts" (L133).
  - *Check:* M.
- **CR-4. Suspect links.**
  - *What a link stores:* the version of each end at which it was checked: the commit and sha256 for evidence (as the tables' locators already carry), a hash of the row for a model element, and the row's standing in `decisions-in-force.tsv` for a founder's row.
  - *When it turns suspect:* "If you change the contents of either artifact, the status of the link becomes suspect" (L338). A link with no validity record "is implicitly suspect" (L340). A reader who wrote neither end sets it to valid or invalid (L339). Suspects are inspected first (L341).
  - *Where a change is made:* at the source, and propagated from there: "so they can be instigated and propagated from their source" (L322). Before a change, its estimated impact set is read from the links. After it, the actual set is recorded. An actual set larger than the estimate is a finding about the links (L353).
  - *What it covers:* decision ranks, non-risks (L222), and the 50 rows that rest on the early subjects' captures (`suspect_rows`).
  - *Check:* M, by a script that compares each link's stored versions with the current ones.
- **CR-5. The trace downward, and the one flow up.**
  - *Downward:* each requirement traces to its need, each decision to its requirements, and each building block to both, every link generated from ids (L250). "We took the decision Dec-X because of the requirements Req-Y" (L68). "If a decision doesn't contribute to meeting a requirement, don't make that decision" (L132).
  - *Upward:* only through a decision's recorded implications. A decision may "create new requirements, or modify existing requirements" (L130), and "By making a Decision, new Concerns may be raised" (L40). An origin is never rewritten to fit a design: the catalog's direction rule (L478, *a reading*).
  - *Check:* M.
- **CR-6. Variability to architecture.**
  - *Rule:* each variation point maps to the building block that hides it, since "the feature model indicates what needs to be parameterized in the other models and the software architecture" (L191; `PLAN.md` L17). An optional or alternative need with no market cause goes to V11 as a design alternative (`PLAN.md` L28).
  - *Check:* M.
- **CR-7. Product gaps kept apart.**
  - *Rule:* no baseline element links to a product gap (`PLAN.md` L25).
  - *Check:* M.
- **CR-8. C4 inside arc42.**
  - *Rule:* "Context and Scope => System Context diagram Building Block View (level 1) => Container diagram" (L96).
  - *Check:* M, the names agree.
- **CR-9. Risk to scenario to decision.**
  - *Rule:* each risk "is associated with the achievement of one or more utility tree sub-factors" (L230), and each decision not yet taken is flagged, "it is important to flag key decisions that have been made as well as key decisions that have not yet been made" (L225).
  - *Check:* M.

**Where the standards conflict** (L450 to L454), and how this framework resolves each:
- **How much to trace.** arc42 says "If you can, you should definitely avoid it: It's horribly expensive" (L68). 29148, 26550 and Gotel and Finkelstein make traceability a product in its own right (L451), and 26550 requires that "Application assets must also be bidirectionally traceable to domain assets" (L298).
  - *Resolution, a choice:* trace every element to its origin, and every decision to what it touches, because K2 asks for it and pre-RS gaps cause most failures (L324). Keep the cost low in two ways: links are generated from the model's ids, never kept by hand, and the downward trace stops at the building block, arc42's own hook (L68), never descending into code.
  - *Reason:* arc42's objection is the cost of upkeep, which generation removes. Sharrwah is a product line (`PLAN.md` L14), where the trace is required.
- **In what order to work.** FODA and 26551 put scoping before requirements before design. Twin Peaks and the spiral reject sequential determination (L454).
  - *Resolution, a choice:* the content is derived downward (CR-5), while the work moves in concurrent increments. The pilot is one vertical slice through every viewpoint. Architecture sends its questions back as issues and its decisions' implications, and never edits the domain. Commitment happens at gates and anchor points (L372, L410).
  - *Reason:* FODA itself allows its modelling "in parallel or iteratively" (L199). And "sequential determination of the key artifacts will prematurely overconstrain" (L371).
- **One vocabulary or several.** FODA seeks one standard vocabulary; DDD holds that "total unification of the domain model for a large system will not be feasible or cost-effective" (L158).
  - *Resolution, a choice:* CR-2. The dictionary describes the problem space across the references, and the contexts' languages describe Sharrwah's solution.
  - *Reason:* problem and solution are "separated from (but related to)" each other (L363).
- **Process.** 42010 is "process neutral" (L13), while FODA, 26550, 29148, ATAM, the spiral and Stage-Gate prescribe processes.
  - *Resolution:* this framework fixes the products and their checks, and the process stays the plan's.

## 4. Decision records

**The template** combines the catalog's fields. Each field is named as its source names it:

| Field | Source |
| --- | --- |
| `id`, never reused | 42010's "unique identifier" (L40); "Numbers will not be reused" (L111) |
| `title` | Nygard: "short noun phrases" (L108) |
| `issue`, as a question, and its type (factual, deontic, explanatory, instrumental) | Tyree's Issue (L125); IBIS's issue types (L386) |
| `issue_status`: raised, argued, settled, dodged, substituted | IBIS: "Issues are raised, argued, settled, 'dodged', or substituted" (L384) |
| `status`: proposed, rejected, accepted, deprecated, superseded by | MADR 4.0.0 (L118) |
| `date`, `decision-makers` (the owner), `consulted`, `informed` | MADR (L118); 42010's "owner" (L40) |
| `group` | Tyree (L125) |
| `pertains_to`: concern ids | 42010: "correspondences or linkages concerns to which it pertains" (L40) |
| `affects`: element ids | 42010: "correspondences or linkages to affected AD elements" (L40); Tyree's Related artifacts, "the related architecture, design, or scope documents that this decision impacts" (L133); MADR's scope note, "pointing at structural architecture elements" (L119) |
| `raised_at` | FODA: "Raised at: <component name>" (L195) |
| `related_requirements`; `related_decisions`, typed as depends on, caused by, is excluded by, replaces, is alternative for | Tyree (L132); van Heesch (L150) |
| `evidence`: locators at commits | Nygard: Context is "simply describing facts" (L108) |
| `rank`: the touch set, its command, and the evidence version it was computed on | the evidence rule below |
| Context and Problem Statement | MADR (L118); "Make the scope of the decision explicit" (L119) |
| Decision Drivers: forces, constraints, principles | MADR (L118); 42010's "forces and constraints on the decision" (L40); Tyree's Related principles (L125) |
| Assumptions | Tyree: "cost, schedule, technology" (L128); 42010 (L40) |
| Considered Options, with Pros and Cons | MADR (L118); 42010's "considered alternatives and their potential consequences" (L40); Tyree's Positions and Argument (L125) |
| Decision Outcome | MADR: "Chosen option: … because" (L118); left empty while proposed |
| Consequences and Implications | Nygard: "All consequences should be listed here, not just the 'positive' ones" (L110); Tyree: a decision may "introduce a need to make other decisions, create new requirements, or modify existing requirements" (L130) |
| Deferral: what it touches; whether keeping it open is safe (assumptions, dependents, binding time); what changes when it is taken later | the catalog's "Deferral and impact" (L480): what it touches (L484), whether keeping it open is safe (L490), what changes when it is taken later (L498) |
| Confirmation | MADR: "Describe how the implementation of/compliance with the ADR can/will be confirmed" (L120) |
| Revisit, and Notes | MADR: "if/when it should be re-visited" (L121); Tyree's Notes (L134) |
| History | van Heesch's chronology (L150) |

**The path a record follows.**
- *Hypothesis:* a factual issue ("Is X the case?", L386) raised with no evidence. It records the evidence that would settle it, and it orders nothing.
- *Candidate:* an issue raised with its evidence that passes the test below.
- *Proposed:* the issue is argued, and its concerns, evidence and options exist.
- *Accepted or rejected:* the issue is settled, at its last responsible moment (`PLAN.md` L18).
- *Deprecated or superseded:* the old record is kept: "we will keep the old one around, but mark it as superseded" (L111).

*A reading:* van Heesch's states line up with this path: "Idea" with hypothesis and candidate, "Tentative" with proposed, "Decided" and "Approved" with accepted (L142 to L145).

**Where records live.** *A choice:* one MADR file per record under `architecture/adr/` (the convention of adr-tools), and one table as the issue bank. The work an issue implies goes to `STATE.md`'s queue, the only list of open work (`CLAUDE.md`).

**The test for a candidate.** A candidate must meet all three conditions:
- **T1. It pertains to a named concern** (K1 to K13): "pertains to one or more Concerns" (L40).
- **T2. It affects structure, a quality, an interface or a dependency:** "those that affect the structure, non-functional characteristics, dependencies, interfaces, or construction techniques" (L107).
- **T3. It is costly to reverse:** "highly sensitive to changes or costly to change" (L40), or "with expensive consequences" (L66). *A choice:* the cost is shown by the stored fields of the records the decision shapes, counted in its touch set, since reversing the decision rewrites data held in that shape.

**The evidence rule.**
- *Raising:* a candidate is raised only with the evidence that shows it.
- *The touch set:* each candidate's touch set is computed from the model, by following its `affects` ids to the needs, records, capabilities and contexts they reach. This is Arnold and Bohner's "estimated impact set" (L352).
- *The rank:* *a choice*, the touch set's counts compared in this order: contexts, then capabilities, then needs. *Reason:* the further a change ripples, the more it costs, as in the "effect caused by making a small change to a system which affects many other parts of a system" (L351). The catalog gives no formula, so no weights are invented.
- *Uncertainty:* reported beside the rank, never multiplied into it: the share of touched needs whose realizations differ, or whose Shopify fit is partial or a misfit.
- *Hypotheses:* a candidate raised as a question without evidence is a hypothesis. It is recorded with the evidence that would settle it, and it orders nothing until measured.
- *Change:* when the evidence under a candidate changes, its rank turns suspect and is computed again (CR-4).
- *Until needs and contexts exist,* the rank counts rows and capabilities only, and says so.

*The failure this rule prevents.* Money and country were ranked riskiest from the order in which the early subjects ran. They held 119 of the old architecture plan's 240 trace rows, 3.05 times their share of the domain (`upward-pull.md` L7). The domain's own measure puts them at about Shopify's weight: 20.8% of rows against 22.6% of its pages (`upward-pull.md` L129). By touch set, all PAY and MKS records together reach 319 rows and 34 capabilities, against ORD's 508 rows and 54 capabilities (`touch_PAY+MKS_records`, `touch_ORD_records`). *A reading:* under this rule, money and country carry no weight beyond what the model measures.

## 5. The fit check: what each viewpoint needs, against what the work holds now

Counts come from the command in section 7, at `2fa10761`.

**What holds for every view:**
- The domain holds 1,960 rows on 51 records in 12 hubs (`rows`, `records`, `hubs`). No table has a column for a need, a layer, a degree, a definition or a context (`columns_for_need_layer_degree_definition_context`: none).
- The rows are items, each a platform's mechanism, not needs. Their `status` column is the old frame's agreement rule, which part 3 replaces (`status_old_frame`), so no viewpoint reads it.

*Verdicts:* **now** means every mechanical check of the viewpoint can pass; **in part** means the view can be produced, but a check fails and stands as a known issue; **not yet** means the inputs are missing.

| View | Needs | Held now | Verdict |
| --- | --- | --- | --- |
| V1 Capability | the capability rows, their parents, needs per capability, records per capability | 367 capabilities, 235 with a parent; 180 reach a record, 187 none; 42 of 51 records link more than one capability; no need | **in part:** the map can be produced now; the pages wait on OI-1 and OI-5 |
| V2 Needs and fit | need statements; Shopify's layer and degree; a second reader | Shopify's cell is known for all 1,960 rows (1,521 held, 341 not held, 98 absent). Step 6 found Shopify meeting 585 of 811 needs: 295 as itself, 186 in another row, 103 another way, 1 with no kind fitting. Its `kind` covers 198 rows in another vocabulary, of which only "an extension it names" (25) is one of the plan's layers. No need, layer or degree is held | **not yet** (OI-1 to OI-4) |
| V3 Variability | each need's class, market cause, variation point, binding time; each platform's realization | `vp_id`, `binding_time` and `settled_when` are empty in all 1,960 rows. 6 rows are scoped to a market. Other platforms' cells are held for Salla 866, Zid 608, WooCommerce 355 and BigCommerce 312 | **not yet** (OI-6 to OI-8) |
| V4 Information | records, fields, relation targets, locators | 51 records; 578 fields (relation 243, value 157, money 96, state 82); 18 of the 243 relations name their target by id | **in part:** can be generated now; relations are known issues (OI-10) |
| V5 Behaviour | states, events with from- and to-states, rules, actors | 239 states, 227 events, 380 rules, 276 actors, 48 extension points; the events table has no from- or to-state column (`events_columns`) | **in part:** state lists and actor tables now; transitions wait on OI-10 |
| V6 Language | terms, definitions, platforms' terms with sources, meanings | Each row's name, and each held cell's term with its locator. `meanings` is recorded on 1,023 rows (same 549, differ 448, conflict 26); no definitions | **in part** (OI-9) |
| V7 Requirements | needs, variability, BRS content, attributes | no requirement; 38 founder rows in force; 67 rows of quality evidence | **not yet** (OI-11 to OI-13) |
| V8 Context | actor kinds, extension points, the class's slots | 7 actor kinds, 48 extension points; the slots stated in `PLAN.md` L10, not by element | **in part** |
| V9 Contexts | V6, V4, decisions on boundaries | no context. The 12 hubs are the earlier work's grouping, not contexts (*a reading*) | **not yet** (OI-14) |
| V10 Building blocks | V9, V11, V7, V3 | none: the architecture plan left the tree on 28 December (`STATE.md`, the frame change's part 2; `test -e architecture/plan.md` fails) | **not yet** (OI-16) |
| V11 Decisions | concerns, evidenced candidates, touch sets | the template and test exist (section 4); touch sets can be measured on rows and capabilities today; no candidate is in the tree (the old plan's ten decisions are inputs to item 1b, `STATE.md`) | **in part:** candidates can be raised now (OI-15) |
| V12 Quality | business drivers, quality requirements, evidence | 67 rows of the platforms' quality evidence on 25 capabilities (bound 28, commitment 16, data keeping 15, attestation 8); no driver or scenario | **not yet** (OI-12, OI-13) |
| V13 Risks | V11, V12 | none | **not yet** |

**The open issues,** each held as an IBIS issue, each with its place in `STATE.md`'s order and the work that produces it. The coordinator routes them to the queue.

| Id | Missing input | Produced by, in the order |
| --- | --- | --- |
| OI-1 | Need statements (0) | Part 3 makes the row a need. Part 5 restates the rows, with a second reader (kappa at least 0.61). The pilot restates its 25 first (d2) |
| OI-2 | Shopify's layer and degree (0) | Part 3 adds the columns, part 5 fills them; step 6's kinds are an input |
| OI-3 | The 186 needs held in another row | Part 5 |
| OI-4 | The 71 absences, read again | Part 5 |
| OI-5 | A capability on each need. Rows reach a capability only through their record; 187 capabilities reach no record | Part 3 (the column) and part 5 (the values). The 187 wait on the held pass's second stage (queue item 2), whose order founder row 34 sets and which the upward-pull measure brings to the founder (`upward-pull.md`, hit 16) |
| OI-6 | Each need's class (common, optional, alternative) and its market cause | Part 5, after OI-1: engineering, under the founder's veto |
| OI-7 | How each platform binds an item (0 rows) | Part 5, as each platform's sources state it. Sharrwah's own binding is item 1b's |
| OI-8 | Whether a "not held" cell was searched. The cells don't record it, so the other platforms' 5,582 not-held cells (`other_platform_cells_not_held`) can't be told apart (*a reading*) | **No producer in the order:** part 3 to add the cell state, then a reading pass. The coordinator routes it. The pilot reads its own 87 cells |
| OI-9 | Definitions (no column) | **No producer in the order:** part 3 to add the column, part 5 to fill it. The coordinator routes it |
| OI-10 | Relation targets (18 of 243) and transitions between states (no column) | Part 3 (the columns) and part 5 (the values) |
| OI-11 | Requirements (0) | Item 1b, after part 5 (29148's order, L256) |
| OI-12 | Business drivers and quality goals | **The founder's** (K7; L288): brought as questions, with the references' options, at the baseline gate or in item 1b |
| OI-13 | Quality scenarios (0) | Item 1b, from OI-12 and the 67 evidence rows |
| OI-14 | Bounded contexts (0) | Item 1b, from V6 and V4 |
| OI-15 | Candidates, with touch sets measured | Item 1b, each raised by section 4's rule; the pilot raises one (d2) |
| OI-16 | Building blocks, runtime, deployment | Item 1b, then after GM |
| OI-17 | 50 suspect rows resting on S-01 and S-02 captures | Part 5 (`STATE.md`, criterion 5) |
| OI-18 | The `status` column carries the agreement rule | Part 3 |
| OI-19 | Source texts not reached: 42010:2022 clauses 6 to 8; 29148 5.2.8; TOGAF G211's definition; Evans's Reference; FORM (L515 to L529) | **The founder's:** buying the paywalled texts is spending money. Until then, each view resting on one of these texts records it as a known issue |

**The result.**
- *Produced now in full:* no viewpoint.
- *Produced now in part:*
  - V1's map;
  - V4 and V5, as the platforms' information and behaviour, record by record;
  - V6, without definitions;
  - V8;
  - V11's template, test and measured ranks.
- *Not yet:* V2, V3, V7, V9, V10, V12 and V13.

*A reading:* the framework fits without stalling the work. Each missing input already has a producer in the order (part 3, part 5, item 1b), except OI-8 and OI-9, which part 3 can carry, and OI-12 and OI-19, which are the founder's. Four routings fix that, and nothing in the framework asks for an input that no step produces. The domain views come first because their inputs come first, so the order of the views follows the direction of derivation (CR-5).

## 6. The pilot: one capability through every viewpoint

**The rule.** *A choice:*
- *First, attribution:* every row of the capability must sit on records linked to it alone. Otherwise CR-1 cannot be checked without first solving OI-5, and the pilot would test a missing input instead of the framework.
- *Then, completeness:* the mean of six inputs: fields held; behaviour tables held (states, events, rules, actors); other platforms' cells held; `meanings` recorded; a quality row; no suspect row (section 7's command with `pilot`).

**The choice: CM-ORD-005, "Orders the merchant creates: draft orders and manual orders".**
- *Its record:* DR-ORD-7, linked to this capability alone.
- *Its rows:* 25: 10 fields, 5 rules, 3 actors, 3 events, 3 states and the record. It has one quality row (DRQ-ORD-5) and no suspect row.
- *Its completeness:* 0.74, against 0.52 for the next attributable capability.
- *Sensitivity:* with attribution counted as one input of seven, it still ranks first (0.78, against 0.76). With attribution ignored, the webhook capabilities lead (0.88), but their record DR-EXT-4 links 5 capabilities.
- *Its weakest input:* the other platforms' cells, 11% held. Salla holds 3 of the 25 cells, Zid 8, WooCommerce 0 (2 absent) and BigCommerce 0. So the pilot also tests OI-8, on 87 cells.

**What the evidence already shows** (to be raised in (d2) by section 4's rule, not decided here). The cells of DR-ORD-7 and DRF-ORD-85 and 86 hold three placements:
- Shopify holds a draft as its own record, `DraftOrder`, with `DraftOrder.order` for the order it becomes.
- Salla holds it as "an order created in the Draft status: the order record itself, flagged" (`POST /orders/draft`, `OrderDetails.draft`).
- Zid gives drafts their own endpoint and id.

The meanings are `differ`, and every row is scoped `general`. *A reading:* with no market cause shown, this is a design alternative for architecture (`PLAN.md` L28). It affects structure (T2) and pertains to K10 and K12. If it touches DR-ORD-7 and DR-ORD-1, its touch set is 187 rows and 19 capabilities (`touch_DR-ORD-7+DR-ORD-1`).

**Acceptance criteria, fixed now:**
1. Each of V1 to V13 has one view for CM-ORD-005, or a known issue saying why not (L33, L34). Each view ends with its known issues as IBIS issues.
2. All 25 rows are restated as needs by a first reader, and again independently by a second, with their agreement reported. No need names a platform's term (M, against V6).
3. Each need has Shopify's layer, degree and locator. The second reader's kappa on the layer is reported with its n, and below 0.61 the disagreements are listed.
4. All 87 not-held cells of the other platforms are searched, each left with a locator or a recorded search.
5. Each need is classified common, optional or alternative. Each non-common need either cites a market cause, or goes to V11 as a design alternative.
6. V1, V2, V3, V4, V5 and V6 are generated by scripts from the tables, and they rebuild byte for byte.
7. The slice's records are placed in one context, *as a reading*, and the boundary is raised as an issue.
8. One decision record, status `proposed`, carries section 4's fields: it passes T1 to T3, and it holds its touch set with the command and the evidence version it used, its rank, its deferral fields and a revisit trigger.
9. Every element cites evidence at a commit, a founder's row or a catalog line. A script lists every citation in the pilot's files and fails on any other source (G2).
10. CR-4 runs: in a shadow copy, one changed source row marks exactly its dependents suspect, and the decision's rank is recomputed.
11. A reader who wrote none of it checks each view against its viewpoint's "Conforms when".
12. The actual cost is recorded against the estimate below. The estimate is the estimated impact set and the actual cost the actual set (L352, L353).

**The estimate.**
- *The work:*
  - 25 needs restated, twice;
  - 87 cells searched;
  - 25 fits classified, twice;
  - variability on 25 needs;
  - about 25 dictionary entries;
  - six generators, which the migration reuses;
  - one context reading and one decision record;
  - V7 to V13 for the slice;
  - one conformance read.

  This is about six briefs: restatement and fit; the second reader; the other platforms' cells; the generators; the architecture slice with its record; the conformance read.
- *The cost:* *an assumption*, 3 to 6 million agent tokens a brief, so 18 to 36 million in all. No measured unit cost is among the inputs this framework read. `STATE.md` records that Zid's first part ran about two and a half times the top of its estimate. So each brief runs capped, stops at its top and reports, and the cost reaches the founder step by step.

## 7. The command

From the repository root, this runs the script below straight from this file, so no other file is needed:

```sh
sed -n '/^```python$/,/^```$/{//!p}' studies/class-model/framework.md | python3 -I -          # every label above
sed -n '/^```python$/,/^```$/{//!p}' studies/class-model/framework.md | python3 -I - pilot    # the pilot's ranking
```

```python
import csv, collections as C, glob, re, sys
csv.field_size_limit(10**9)
D = "studies/class-model/domain"; R = lambda p: list(csv.DictReader(open(p, newline=""), delimiter="\t"))
T = ["actors", "events", "extensions", "fields", "rules", "settings", "states"]; P = ["shopify", "salla", "zid", "woocommerce", "bigcommerce"]
held = lambda v: v.strip() not in ("", "-") and "not held" not in v and "absent from" not in v
recs = {r["id"]: r for r in R(f"{D}/records.tsv")}; caps = {c["cap_id"]: c for c in R("studies/class-model/merged/capabilities.tsv")}
tab = {t: [r for r in R(f"{D}/{t}.tsv") if r.get("status")] for t in T}
rows = list(recs.values()) + [r for t in T for r in tab[t]]
byrec = C.defaultdict(list)
for t in T:
    for r in tab[t]: r["_t"] = t; byrec[r["record"]].append(r)
run = {r["id"]: r for f in glob.glob(f"{D}/review/shopify-not-held-run*.tsv") for r in R(f)}
qual = R(f"{D}/qualities.tsv"); sus = {r["id"] for r in R("studies/class-model/upward-pull-suspects.tsv")}
r2c = {i: [c for c in re.split(r"[;,\s]+", r["cap_ids"]) if c] for i, r in recs.items()}
c2r = C.defaultdict(list)
for i, cs in r2c.items():
    for c in cs: c2r[c].append(i)
pr = lambda k, v: print(f"{k}: {v}")
touch = lambda ids: "rows %d, capabilities %d" % (sum(1 + len(byrec[i]) for i in ids), len({c for i in ids for c in r2c[i]}))
if sys.argv[1:] != ["pilot"]:
    pr("rows", len(rows)); pr("per_table", {t: len(tab[t]) for t in T}); pr("records", len(recs)); pr("hubs", len({i.split("-")[1] for i in recs}))
    pr("capabilities", len(caps)); pr("caps_with_parent", sum(1 for c in caps.values() if c["parent"]))
    pr("caps_with_record", len(c2r)); pr("records_linking_more_than_one_cap", sum(1 for v in r2c.values() if len(v) > 1))
    pr("caps_named_with_a_platform", sum(1 for c in caps.values() if re.search(r"Shopify|Salla|Zid|WooCommerce|BigCommerce", c["capability"])))
    cols = {k for t in ["records"] + T for k in R(f"{D}/{t}.tsv")[0]}
    pr("columns_for_need_layer_degree_definition_context", sorted(k for k in cols if re.search(r"need|layer|degree|defin|context", k)))
    pr("events_columns", list(R(f"{D}/events.tsv")[0]))
    pr("shopify_cell", dict(C.Counter("held" if held(r["shopify"]) else "absent" if "absent from" in r["shopify"] else "not held" for r in rows)))
    pr("step6_rows", len(run)); pr("step6_outcome", dict(C.Counter(r["outcome"] for r in run.values())))
    pr("step6_kind", dict(C.Counter(r["kind"] for r in run.values() if r["kind"])))
    pr("other_platform_cells_held", {p: sum(1 for r in rows if held(r[p])) for p in P[1:]})
    nh = {p: sum(1 for r in rows if not held(r[p]) and "absent from" not in r[p]) for p in P[1:]}
    pr("other_platform_cells_not_held", f"{nh}, total {sum(nh.values())}")
    for k in ["vp_id", "binding_time", "settled_when"]: pr(f"{k}_filled", sum(1 for r in rows if r[k].strip()))
    pr("scope", dict(C.Counter(r["scope"] for r in rows))); pr("status_old_frame", dict(C.Counter(r["status"] for r in rows)))
    pr("meanings", dict(C.Counter(r["meanings"] or "(none)" for r in rows)))
    pr("field_kind", dict(C.Counter(r["kind"] for r in tab["fields"])))
    rel = [r for r in tab["fields"] if r["kind"] == "relation"]
    pr("relation_fields_naming_target_record", f"{sum(1 for r in rel if re.search(r'DR-[A-Z]{3}-[0-9]+', r['shape']))} of {len(rel)}")
    pr("actor_kinds", dict(C.Counter(r["actor"] for r in tab["actors"]).most_common()))
    pr("settings_plan_gated", sum(1 for r in tab["settings"] if r["plan_gate"].strip()))
    pr("qualities", f"{len(qual)} rows, {len({q['cap_id'] for q in qual})} capabilities, kinds {dict(C.Counter(q['kind'] for q in qual))}")
    pr("suspect_rows", len(sus))
    pr("touch_PAY+MKS_records", touch([i for i in recs if i.split("-")[1] in ("PAY", "MKS")]))
    pr("touch_ORD_records", touch([i for i in recs if i.split("-")[1] == "ORD"]))
    pr("touch_DR-ORD-7+DR-ORD-1", touch(["DR-ORD-7", "DR-ORD-1"]))
else:  # the pilot: completeness of each capability's inputs, attributable capabilities first
    out = []
    for c, rs in c2r.items():
        a = [recs[i] for i in rs] + [x for i in rs for x in byrec[i]]; tb = {x["_t"] for x in a if "_t" in x}
        v = [1.0 * ("fields" in tb), len(tb & {"states", "events", "rules", "actors"}) / 4,
             sum(held(x[p]) for x in a for p in P[1:]) / (4 * len(a)), sum(1 for x in a if x["meanings"]) / len(a),
             1.0 * any(q["cap_id"] == c for q in qual), 1.0 * (not any(x["id"] in sus for x in a))]
        ex = sum(1 + len(byrec[i]) for i in rs if len(r2c[i]) == 1) / len(a)
        out.append((ex, sum(v) / 6, sum(v + [ex]) / 7, c, len(a), [round(x, 2) for x in v]))
    print("attributable\tcompleteness\twith_attribution\tcap\trows\t[fields, behaviour, other platforms, meanings, qualities, no suspect]")
    for o in sorted(out, key=lambda o: (-(o[0] == 1), -o[1], o[4]))[:5]: print(*[f"{x:.2f}" if isinstance(x, float) else x for x in o], sep="\t")
    print("top, attribution weighed as one of seven:", [(o[3], round(o[2], 2)) for o in sorted(out, key=lambda o: -o[2])[:3]])
    print("top, attribution ignored:", [(o[3], round(o[1], 2), f"records {';'.join(c2r[o[3]])}") for o in sorted(out, key=lambda o: -o[1])[:3]])
    print("DR-EXT-4 links capabilities:", len(r2c["DR-EXT-4"]))
    p7 = [recs["DR-ORD-7"]] + byrec["DR-ORD-7"]
    print("pilot rows:", len(p7), dict(C.Counter(x.get("_t", "records") for x in p7)), "| qualities:", [q["id"] for q in qual if q["cap_id"] == "CM-ORD-005"])
    print("pilot cells:", {p: dict(C.Counter("held" if held(x[p]) else "absent" if "absent from" in x[p] else "not held" for x in p7)) for p in P})
```
