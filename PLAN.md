# Plan: from the evidence to the decisions that are expensive to change

**Status: agreed by the founder on 12 October 2026 (gate G0). On 25 October 2026, after G1, the founder reset the work to this plan, with the changes section 11 lists. On 29 October 2026 the founder's intent set the class's model as the work's base (section 11).** It is the only plan, and it works within the founder's decisions ([`founder-decisions.tsv`](founder-decisions.tsv)): where the two differ, the decision holds and this plan is corrected. [`STATE.md`](STATE.md) says where the work is.

The coordinating session wrote this plan after the founder asked who would manage the work until it reaches a safe shore, with the right engineering, sequence and framing, leaving the founder only what is genuinely theirs to decide. Where a rule comes from known practice, it names its source, and section 10 lists the sources. A rule without a source is the coordinator's own.

## 1. The aim and the safe shore

Sharrwah is one platform for many markets: a merchant platform of the class that Shopify represents worldwide and Salla and Zid in the region. Yemen is its first market, not its design target ([the founder's intent, 29 October](founder-decisions.tsv)).
- **Its extent comes from the class, not from the launch.** What the class establishes, and the slots it leaves for outside parties, belong to the platform. What fills a slot in a market (its providers, partners and law) is that market's setup, and it never defines the platform.
- **So the work first states the class's model: its extent, and the records, states, rules and actors at its hub,** from the evidence held. Architecture then gets its own plan, and on the founder's go on it, architecture and the model's detail grow together beside the subjects. The decisions that would be expensive to change later are made on evidence within the model.
- **Narrowing needs a reason.** Narrowing what the class establishes needs a founder decision or an engineering reason with evidence. Ordering it is ordinary engineering. Launch and today's resources decide when, never whether.

- **One platform, many markets.** The platform is built once and each market is set up on it: product line engineering (Pohl, Böckle & van der Linden 2005).
  - **The word "market" here** is Sharrwah's own working term: a country Sharrwah serves, held as the class holds a country ([`studies/class-model/country/reading.md`](studies/class-model/country/reading.md); [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), section 3). It came from how the work first organized things, from the general knowledge of the time, not from the references' word. It adds no layer to the platform's records. The class's own market is a store's selling region, a record of the store's (the domain's DR-MKS records; [`architecture/variability.md`](architecture/variability.md), V-MKS-1) (the founder, 14 December).
- **The domain's model before architecture.** Domain analysis (FODA: Kang et al. 1990) states the domain's extent from representative systems, then checks and extends it against others, before architecture is modelled.
- **Hide what is likely to change.** Each decision likely to change sits behind its own module (Parnas 1972).
- **Effort follows risk.** Analysis effort goes where a wrong decision costs most (Fairbanks 2010; Boehm 1988), and each decision is taken at the last responsible moment (Poppendieck & Poppendieck 2003).
- **The needs the class serves, each fitted against Shopify first** (the founder, 27 December: [`founder-decisions.tsv`](founder-decisions.tsv), "Stage 4A: the frame, replacing the class first"; its derivation and review: [`reports/frame-reference-model.md`](reports/frame-reference-model.md), [`studies/class-model/review-frame.md`](studies/class-model/review-frame.md)). A decision is read against the needs the class serves. *A reading:* this work's shape is fit-gap analysis against a benchmark package (Rolland & Prakash 2000; Soh, Kien & Tay-Yap 2000, cited for the types of misfit and their causes), with Shopify as the benchmark (section 6, step 6).
  - **A need is a goal, free of any platform's mechanism** (goal refinement, van Lamsweerde 2001). A row naming one platform's mechanism is restated by asking why the mechanism exists. *This work's own rule:* stop at the first statement that names no platform's mechanism and covers every platform's item for it. The mechanisms stay linked beneath the need, as how it is met (FORM, Kang et al. 1998).
  - **Each need is fitted against Shopify first,** by its layer (its core; its configuration: settings, Flow, custom data, themes; an extension it names; buildable on its boundary resources, its APIs, Functions and app extensions (Ghazawneh & Henfridsson 2013); none). "Buildable" is a layer, not a list. and its degree (full, or partial with the unmet part recorded). A layer other than buildable or none holds only where Shopify's own pages, or a capture, show that mechanism serving this need. A fit shows where a mature platform places a need, never Sharrwah's design.
  - **Three outcomes, kept apart:**
    - **fitted:** Shopify meets the need, in full or in part, and its fit is recorded. Where another platform meets a partial fit's unmet part, that part is a misfit;
    - **a misfit at Shopify:** Shopify meets the need in part or not at all, and another platform meets it. It is in the model as the class's need, with the platforms that meet it, and is never a product gap;
    - **a product gap:** no platform meets the need, or a partial fit's unmet part, after a second reader's search in Shopify's words as well as the need's. It is isolated in [`studies/class-model/product-gaps.tsv`](studies/class-model/product-gaps.tsv), assessed on its own, and never reshapes the baseline.
  - **A misfit or a partial fit is a verdict on Shopify,** reached as the domain's step 6 reached its verdicts ([`STATE.md`](STATE.md)): the repository's guides, then the help center's tree under the topic, then the lookup in Shopify's words as well as the need's, in three phrasings or more. A second reader checks a seeded 10 of each part's misfits and partial fits; where it finds Shopify meeting 2 or more of them in full, every one of the part's is read again.
  - **A need of an operating model outside the class,** such as a self-hosted store's server, installation or updates (WooCommerce's), is restated for the need behind it under a platform-operated service. Where none remains, it is recorded as outside the class, neither a gap nor a misfit. This rests on the intent and the scope, the class Shopify, Salla and Zid stand for, not on the four axes.
  - **No platform is a vote.** Scope is every need the class serves (the intent, 29 October; the scope, 16 December), and what Shopify and Salla share is always in it. Each need's variability is common, optional or alternative (FODA: Kang et al. 1990), classified by engineering from the evidence under the founder's veto, never by a count of platforms. Optional or alternative means the need varies, never that it is out; leaving a need out goes through the narrowing test (section 6). A difference among the platforms is a variant only with a market cause, a named rule or a market's practice that a source shows; otherwise it is a design alternative for architecture. An absence is a mechanism's, never a need's. The four axes (operating model, tenancy relation, market scope, extension locus) are a reading aid for why a platform differs from the benchmark, never a weight, and never a shape of the model's own apart from the reference (row 59).
  - **Shopify's placement is never copied unexamined.** Where a design copies it, the other platforms' placements are recorded beside it, for architecture to decide.
  - **No measure of a platform's maturity is claimed:** none established was found. The fit's layer, and how many needs one item meets, are readings whose reliability a second reader measures (Cohen's kappa against 0.61), counted on the restated needs.
  - The product-gap list holds the "very visible guard" the founder asked for against Yemen being "used to define the hard to change product decisions" ([24 October](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4923e1c96a0296abdaf3f5bdbd8c155e09acfebf/founder-messages/2026-10-24-method-accepted.md?plain=1#L48)) for every country alike, and replaces the Yemen row each decision had. The founder's intent states the rule: a market fills slots and never defines the platform. Building a product gap goes with the setup of the market that needs it, and how the platform keeps room for it is engineering's (29 October), without reshaping the baseline (14 December).
  - **A country is held as the class holds it** ([`studies/class-model/country/reading.md`](studies/class-model/country/reading.md)): the store's country on its business entity; each platform-run service's list of the countries it is open to; the contracting company as a table by region; onboarding requirements that differ by country; a short list of countries refused. Which money path a store uses is the store's, among the services open in its country (the founder, 14 December).
  - **The filter stays:** a question is researched where its answer changes a record's shape or states, whether a module exists, or a binding time (the founder, 14 December).

**The safe shore.** This plan ends when:
0. the class's model states its extent: each capability the five references show, where each places it, and how each meets the needs it serves; the records, states, rules and actors at its hub; and the areas whose architecture has been written grow from it;
1. every subject in scope has its variation points, each with the variants the five references show, their evidence, their cause and how they coexist;
2. every decision in scope is read against the needs the class serves, each fitted against Shopify first, and every need no platform meets is in the product-gap list, assessed on its own (section 1, "The needs the class serves");
3. every existing question row is placed against the class's model or a subject, or listed as unplaced with its reason;
4. a decision register states, for each subject, what follows by engineering rule, engineering's rulings (each listed for the founder's veto) and what the founder decided or deferred;
5. nothing in the register rests on a derived document, or on the founder's words taken as evidence of what a platform does.

Architecture doesn't wait for this point. Its own plan comes to the founder with the model's extent at GM, and architecture starts on the founder's go on it, then grows beside the subjects (section 4, Stage 4A; the founder, 30 October). At the shore, the first version's build is planned on the architecture written by then. It is designed for many markets, with Yemen the first set up on it, and each variation point behind its own module. Spikes, throwaway code that answers one stated question, are allowed. Production code waits until requirements, an architecture description and engineering documentation exist to validate it against (the founder, 24 October).

## 2. What changes from the run so far

- **Q1's question stands, but "done" changes.** Done no longer means every concern on every placement on every platform. It means every subject in scope. The five platforms' inventories, concerns and 8,191 statements stay as they are and become the index the subjects draw from. Known practice scopes analysis by risk (Schmid 2002; Clements & Northrop 2001); since 29 October the class's model draws on the whole index (Stage 4A).
- **The test form becomes the main instrument.** It runs per subject, with matching and gap-closing inside the subject. It no longer waits for a full re-match.
- **Q2 splits.** Its first step, Yemen's axes and cases, runs early (Stage 1). Its marks ran in the pilot. From Stage 4, one Yemen row per decision replaced them, after the subject's analysis (the founder, 25 October), until the founder re-based the work on the class on 14 December: since then each decision is read against the needs the class serves instead (section 6, step 6), and no decision has a Yemen row.
- **Q3 runs at the end of the class's model's extent,** as its check for what the model misses, and again at close-out only where the register has changed what it covers (Stages 4A and 5). The rows never feed a subject's analysis or the model's.
- **Q1's matches.** The 88 matches stand as joins for the class's model, since they rest on the platforms' terms, identifiers or definitions. The 84 unclear candidates are engineering's to rule under the founder's intent: each join on role alone is a reading the coordinator checks (Stage 4A).
- **Gaps** are closed only where closing one could change the class's model or a decision, and a proportionate route exists (method). Before a gap goes to anyone, its route is checked against what is held.

## 3. Who does what

**The founder decides what is genuinely theirs:**
1. **What Sharrwah does,** by the founder's intent of 29 October: which markets, in what order and when, and which merchants Sharrwah goes after first; plans and prices; commercial agreements and partners; the company, its legal structure and licences; spending; and whether Sharrwah's own company operates a service in the merchant's business (payments, balances, financing, shipping, a marketplace, point of sale, data services, a buyer app), where and when: payments and balances as any other service, with no separate guard (the founder, 14 December). The platform's capabilities for each remain the class's: Sharrwah rules out nothing the class shows, and the platform keeps room for each, whoever provides it.
2. **Company and legal questions:** legal entities, licences, whether Sharrwah holds funds, and partners. Where law is involved, these are decided with a lawyer.
3. **Spending,** in detail: stores on paid plans and consultations.
4. **What only the founder can do:**
   - capturing from inside Yemen;
   - journeys in real stores, and handing the coordinator's capture requests to a local agent, who captures them into observed-sh or observed-sa (section 6, Evidence);
   - contacting platforms, partners and regulators;
   - attestations.
5. **The gates** in section 5.

Nothing reaches the founder without a decision attached. Each item comes with its evidence, its options as the domain's analysis lays them out, each showing what it touches, and the coordinator's recommendation, marked as such. No question about what Sharrwah is, its scope, markets or business model comes before the domain's views lay out its options: the domain's initial boundaries come from the scope already decided (the intent of 29 October; the scope of 16 December), as product-line requirements engineering sets them before its domain work ([catalog L305](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L305)), and the spiral "avoids premature sequential commitments" ([catalog L371](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L371)). Section 5 says when each is needed and what an item looks like.

**Plain words** (the founder, 18 October). Everything for the founder is in plain business words, and a term that can't be avoided is defined in one line. Quotes and ids stay in the files. Several decisions may come in one message, each with its own answer line. Each method ruling is listed in one plain line at the next report, and the founder may overturn any. A ruling listed for veto says what it decides, why, what it risks, and its alternative, never its code alone (method).

**Not the founder's to settle.** These follow from evidence and rule, or are the coordinator's engineering calls. The founder may challenge any of them.
- what a platform states, and whether two platforms' concepts match (section 6);
- whether a page is held, and each gap's kind and route;
- causes, coexistence and generality (the test form);
- what follows from a result by engineering rule;
- sequencing, briefs, and fixes to the method within this plan;
- what the domain's reading covers, and when: the coordinator tracks what discovery finds (a run's proposed record, a review's missed finding, an area of the capability map), weighs it by the filter (does it change a record's shape or states, a module, or a binding time) and routes it before GM, after GM or to application engineering, in [`studies/class-model/discovery.tsv`](studies/class-model/discovery.tsv), as understanding grows; [`method/check_discovery.py`](method/check_discovery.py) fails where a capability is in no part and no row. The founder is not asked to guard these calls (the founder, 14 December). Cost still reaches the founder as section 8 sets;
- by the founder's intent, everything not on the founder's list:
  - the class's model and its architecture;
  - which shape is better where the references differ;
  - how the platform keeps room for what is not built yet. What keeping room means is stated in the architecture plan, by established practice, with S-02's D9 as its worked example (Stage 4A; the founder, 30 October), a product gap since 14 December ([`studies/class-model/product-gaps.tsv`](studies/class-model/product-gaps.tsv), PG-2).

  Each such ruling is listed at the next report, and the founder may veto it.

**The coordinating session (Claude Code).** It:
- frames each step and writes the briefs;
- runs the agents and checks;
- integrates the results;
- keeps this plan and [`STATE.md`](STATE.md);
- brings the gates.

It never takes the founder's decisions, and never treats the founder's words as evidence of what a platform does.

**As the engineering lead, it also:**
- **tailors each standard by that standard's own tailoring guidance,** never by a framework of its own: arc42's "**only** the most-needed topics" ([catalog L60](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L60)); 29148's normative tailoring policies ([catalog L245](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L245)). Each choice is recorded, with the clause that permits it, in the decision record that adopts the standard ([`architecture/adr/0001-document-with-published-standards.md`](architecture/adr/0001-document-with-published-standards.md); the process standards' tailoring, such as 12207's, stays in section 4), and is reviewed by an agent that made none of it. A record is "proposed" until the work it governs confirms it, and only then "accepted", and a reversed one is kept and "marked as superseded" ([catalog L109–L111](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L109-L111)).
- **defines a step's deliverables and their checks before it runs,** as a stage gate's "deliverables are clearly specified ahead of time" and its readiness criteria are known ([catalog L412–L413](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L412-L413)): the brief names, for each thing the step produces, the standard's clause it applies and the check that shows it conforms, and the step's design choices are written down with their reasons. The brief's inspection refuses it otherwise (section 3, "Agents").
- **manages progress and risk:** one next step in [`STATE.md`](STATE.md)'s "Resume here"; the queue ordered by measured risk; every finding, from any review, reader or discussion, in [`studies/class-model/findings.tsv`](studies/class-model/findings.tsv) before the turn that raised it ends; each gate's criteria run by script. A decision candidate is raised only with its evidence. Its rank is its estimated impact set, computed from the model's links, never a starting set its author writes ([catalog L352](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L352)). Until the model's relations name their targets ([`findings.tsv`](studies/class-model/findings.tsv), F-1), no candidate is ranked: candidates are listed with their evidence, unranked, and the queue keeps the risk register's order. A candidate without evidence is a hypothesis, which holds no rank and no place in the queue.
- **matches effort to risk** (section 1, "Effort follows risk"): each step carries an estimate from measured unit costs and its measured cost, and stops at the stop rule (section 8).
- **brings the existing work into the adopted forms** through the migration, in parts. What rests on a source that changes or is found wrong is marked suspect until checked again, and cleared only by a reader who wrote neither end of the link; a statement found wrong goes to [`retractions.tsv`](retractions.tsv).

**Independent readers** (reviewers, test authors, auditors, cold readers) are agents that wrote none of what they check. Nothing important lands on the engineering lead's word alone: a review before it lands, the commit gate after, and the gate's audit by a reader who wrote none of it.


**Agents.** Each gets one bounded task from a written brief. Before a brief runs, a separate agent reads it for anything that presupposes the answer (inspection: Fagan 1976). The inspection also lists each thing the brief asks the step to produce, with the clause it applies and the check that shows it conforms; a product missing either, or a step whose design choices are not written down, stops the brief, and only the inspector's re-check clears the stop. A brief for an inspection or a review is not itself inspected: it writes only findings, and each is checked when it is taken. After it runs, a separate agent reviews the result against its sources (independent verification: IEEE 1012).
- **A review tries to refute** what it reviews, claim by claim, and reports counter-evidence and missing evidence, not agreement. The coordinator checks each finding against its evidence before applying it.
- **A review also looks for what an entry never cites:** the concerns in the subject's reach, from the concern map, that the entry doesn't cite, and which of them bear on a decision.
- **Effort and concurrency** (the founder, 30 October, [`founder-decisions.tsv`](founder-decisions.tsv)): no agent runs at `medium` or `low` for reading evidence, reviewing, or making an engineering judgement, only at `high`, `xhigh` or `max`. Where `high` or `xhigh` consistently misses important details for a type of task, evidence review above all, that type runs at `xhigh` or `max`. Up to four agents run at once, and fewer if agents start being stopped mid-run.
- **A brief quotes the rules it applies** from their source ([B-extent.md](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/B-extent.md), the coordinator's rulings, a founder's decision), rather than restating them in its own words. A rule it adds is marked as a ruling and listed for the founder's veto. Its inspection compares each rule of the brief with its source. The held pass's dry run showed why: 55% of its misses came from a brief that restated the model's rules loosely ([`studies/class-model/held/review-H.md`](studies/class-model/held/review-H.md)).

**The checkers** enforce the rules mechanically: [`method/check_concern_map.py`](method/check_concern_map.py) on the concern map, [`method/check_yemen_cases.py`](method/check_yemen_cases.py) on Stage 1, and [`method/check_subject.py`](method/check_subject.py) on each subject. Between them:
- quotes are verbatim;
- citations are at a commit;
- gap routes are checked against what is held;
- a "searched, not found" lists what it read;
- every row is tied to a subject or to the class's model.

## 4. The sequence

**The lifecycle** (ISO/IEC/IEEE 12207:2017, tailored; the founder's agreement of 26 December, [`founder-messages/2026-12-26-framing-agreed-and-note-on-rows.md`](founder-messages/2026-12-26-framing-agreed-and-note-on-rows.md); the tailoring and its reasons: [`reports/lifecycle-framing.md`](reports/lifecycle-framing.md), sections 3 and 4). Each standard comes in at the phase that needs it (section 9, "A rule rests on a measure").

| 12207 process | This work's form |
| --- | --- |
| Business or mission analysis | The class's model and the domain's records (Stage 4A) |
| Stakeholder needs and requirements | The requirements the first decisions rest on, in ISO/IEC/IEEE 29148's form (Stage 4A); the full specification at the start of architecture |
| System requirements, qualities | ISO/IEC 25010's characteristics as quality-attribute scenarios with measures (Kazman et al. 2000), at the start of architecture |
| Architecture definition | The 42010 description and Nygard decision records (Stage 4A), evaluated at milestones by the scenario walk |
| Design to validation; operation | At building and operation, later phases |
| Decision management | The founder's rows and the gates (section 5) |
| Risk management | The live register ([`STATE.md`](STATE.md), "Risks now"); a premortem of the architecture plan at GM (Klein 2007) |
| Configuration and information management | Section 9, its checks run on every push; the documents organized in [`STATE.md`](STATE.md)'s queue item 1e (ISO/IEC/IEEE 15289 for records, Diátaxis for guides) |
| Measurement and quality assurance | Measured cost and rates; independent review and inspection |

Gate G0 comes first: the founder's go on this plan. Stages 0 and 1 don't depend on each other and run side by side.

### Stage 0. Repair and freeze

*Done on 12 October 2026 ([`3e5b37b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/3e5b37b00978fcdc4b7a267de641d1fd154166ee)). The coordinator did this with no input from the founder.*

- **Freeze.** No new concerns, statements or gaps go into the five platform folders unless a subject needs them.
- **Read what is held.** observed-sa at [`57ba48d1`](https://github.com/Hamza-ye/observed-sa/commit/57ba48d1e53eaac68dc0d790a66e23c2baad1595) now holds as text:
  - the help centre's 2,938 articles ([`structures/salla/help-articles`](https://github.com/Hamza-ye/observed-sa/tree/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/help-articles));
  - the eleven pages about Salla's terms ([`structures/salla/com-policies`](https://github.com/Hamza-ye/observed-sa/tree/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/com-policies), [`structures/salla/partners-legal`](https://github.com/Hamza-ye/observed-sa/tree/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/partners-legal)).

  Its fetch archives are in git, except five that are over GitHub's size limit. A WARC reader is added only if a subject needs a page that is held nowhere else.
- **Check every gap's route against what is held,** on all five platforms. That means observed-sa's and observed-sh's indexes and structures, and this repository's capture runs.
  - A gap whose page is held goes to an agent as "page not read".
  - [`gaps-to-close.md`](studies/concern-map/gaps-to-close.md) and [`evidence/product-class/to-save-from-browser.md`](evidence/product-class/to-save-from-browser.md) are regenerated, so neither asks the founder for anything held.
  - No gap is closed in this stage.
- **Checker rules.**
  - A "searched, not found" lists what it read, at a commit. An index or a sitemap doesn't count, and a held corpus left unsearched rules that kind out.
  - Every gap route is checked against what is held.
- **Continuity.** Write [`CLAUDE.md`](CLAUDE.md) and start using [`STATE.md`](STATE.md) (section 9).
- **Done when:**
  - the checker passes on all five platforms with the new rules;
  - the statements are unchanged;
  - the founder's capture list holds only what isn't held;
  - the founder has the counts of gaps re-routed per platform.

### Stage 1. Yemen's axes and cases

*Done on 17 October 2026, in [`studies/yemen-cases/`](studies/yemen-cases). Its independent review found errors in `today` on 12 of 45 sampled axes, and later checks found ten of its records that need a correction or a caution: [`corrections.md`](studies/yemen-cases/corrections.md). This is Q2's first step, run on its own. Since 25 October 2026 no more work goes into it: it was a reference, read only for the facts a Yemen row needed, with [`corrections.md`](studies/yemen-cases/corrections.md). Since 14 December no decision has a Yemen row (section 1, "The needs the class serves"); a fact it holds is read, with [`corrections.md`](studies/yemen-cases/corrections.md), only where a product gap needs it (Stage 4).*

- It finds the axes Yemen varies along, and builds the cases on them, with today as the anchor case. It uses Yemen evidence only, as Q2 says.
- Where an axis has no evidence, the case is marked unknown, not inferred. The founder's capture list says what would show it.
- **Done when** every axis and case cites its evidence or is marked unknown.

### Stage 2. The pilot: one subject end to end

*Done on 17 October 2026, in [`studies/subjects/S-01/`](studies/subjects/S-01): the entry, its independent review and the method report. G1 was answered on 18 October with a re-frame. On 25 October the founder reset the work to this plan, with the pilot's own changes ([`founder-decisions.tsv`](founder-decisions.tsv), the reset). Decision 1 was answered on 25 October, and its two follow-ons on 26 October ([`founder-decisions.tsv`](founder-decisions.tsv); [`decision-1.md`](studies/subjects/S-01/decision-1.md)).*

**Subject:** who holds the merchant's funds between the buyer's payment and the merchant's payout. It was chosen because:
- holding money is the first of the concerns Q1 names as shaping the architecture in every market;
- it touches every placement and each axis Q2 names as an example;
- matching by words failed on it (U-027), so it tests the fix;
- taking the riskiest subject first shows early whether the method holds (Boehm 1988).

**Steps:**
1. Run the test form across the five references, with matching and gap-closing inside it.
2. Mark it against every Yemen case (Q2).
3. Write its decision-register entry.
4. Have it reviewed independently.
5. Write a method report: what broke and what changed.

**Done when** there is one register entry the founder can decide from, or a clear account of why not.

**Gate G1.** Does the entry let the founder decide? If so, the founder chooses to scale up, change the method, or re-frame.

**Kill rule.** If the entry lets the founder decide nothing, or the errors come from the method again rather than the evidence, nothing scales until the frame has been re-examined.

### Stage 3. The subject list

*Done: G2 answered on 26 October 2026, "evidence" for all ten subjects. Under the founder's intent of 29 October, "won't" is no longer a mark the founder gives: Sharrwah rules out nothing the class shows. Since 14 December the subjects' questions in [`studies/subjects/subjects.tsv`](studies/subjects/subjects.tsv) are worded as the class holds a country (section 1), not "in each market"; the candidates below are the record of how the list was drawn.*

**Candidates come from evidence only:**
- the seven concerns Q1 names:
  - holding money;
  - licences and regulated activity;
  - legal entities per country;
  - sanctions and screening;
  - where data lives;
  - partners, and what happens when one fails;
  - currency and tax;
- every concern whose statements, in the platforms' own material, are scoped by country or region;
- as hints only, the existing matches whose platforms state different things.

**Ranked by cost of change.** A subject ranks high when getting it wrong would mean changing money flows, the legal structure, the data model or partner contracts after launch. This criterion is the coordinator's own reading of Parnas's criterion and of architecturally significant requirements (Chen, Ali Babar & Nuseibeh 2013).

**Gate G2.** The founder marks business scope: what Sharrwah certainly won't do, and what it must. Nothing else.

**Output:** [`studies/subjects/subjects.tsv`](studies/subjects/subjects.tsv), with the subject, its question ("who or what fills X"), its rank, and the evidence that put it in scope. S-01, the pilot, is its first row.

### Stage 4. The subjects, one at a time, riskiest first

- **Before the next subject runs,** these are ruled, and each ruling is marked in the pilot's briefs, from which the next subject's briefs are made:
  - the pilot's three open items ([its method report, section 11, "Still open after the re-check"](studies/subjects/S-01/method-report.md#11-the-independent-review-f)):
    - finding 36, a variant that names only what doesn't fill the role;
    - finding 29, whether WooCommerce's policy pages are terms;
    - step 5's letter rows, which no longer separate the variation points once letters join;
  - what the checker reports on the pilot with the scripts as they now stand, and did not report at G1 ([`method/check_subject.py`](method/check_subject.py), given every capture run in [`evidence/product-class/runs/`](evidence/product-class/runs), run on a copy of the pilot's folder, since it rewrites the subject's `kinds.tsv`):
    - three Salla gaps routed to the founder whose page is held (S01-SA-G01, G03 and G07);
    - five statements whose source kind changes (S01-WC-078 to 080, S01-BC-123 and 124).
- Each subject goes through the pilot's five steps, read against the needs the class serves in place of the Yemen marks (section 6, step 6; the Yemen row that replaced the marks on 25 October gave way on 14 December), and its scenario walk (step 7). Its files go in `studies/subjects/<id>/`. The pilot's own changes apply ([its method report, "Proposed changes before more subjects"](studies/subjects/S-01/method-report.md#proposed-changes-before-more-subjects)):
  - **Scoped to its decisions first.** The subject names its few root decisions, from the platforms' own top-level statements. Its variation points are the facets that can change one of them, and the rest stay as notes (section 6, step 1). Phase C marks which of the founder's items depend on which (its method report, section 10).
  - **From what is recorded.** Variants come first from the statements the concern map and the pilot already hold. New reading happens where a decision needs it, and what a decision needs is never cut for its cost (the founder, 27 October).
  - **Short agent runs.** An agent reads its whole context again on every turn, so its cost grows with that context: in S-02's phase A, contexts reached 780,000 tokens. So each brief keeps an agent's context small:
    - a long reading list is split into parts, each read by a fresh agent that continues from the files;
    - large files are queried with scripts, not loaded whole;
    - outputs are small, and mechanical steps are scripts.

    An agent's cost is measured after its first steps ([`method/count_tokens.py`](method/count_tokens.py)). A run whose projection passes its share of the budget is re-planned to read the same evidence at less cost; it is never cut short of the evidence (the founder, 27 October).
  - **A budget per subject,** set before it starts from the last subject's measured cost, and recorded in [`STATE.md`](STATE.md).
  - **Each run's lessons.** After each run, the coordinator records in the subject's method report what it taught about running the agents and planning the work, and applies it to the next run (the founder, 27 October).
  - **Depth by risk.** The analysis goes deep where a decision is both expensive to change and uncertain, and runs a light check where a need's fit is full and its variability common.
  - **Shopify and Salla first.** Their held evidence is the deepest (risk 5), so they are read first and in full. Zid, WooCommerce and BigCommerce come from what the concern map and the pilot recorded, and are read further only where a cause or a gap needs them. The founder asked for others "only when a specific question requires them" ([24 October](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4923e1c96a0296abdaf3f5bdbd8c155e09acfebf/founder-messages/2026-10-24-method-accepted.md?plain=1#L42)); a cause by comparison is such a question (section 6, step 3).
  - **The pilot's other lessons** (its method report, sections 4 and 9): gaps that ask one question of different sources are audited together; and a fact about a country with an exclusion such as "only" is read as two facts, since the exclusion states a second one.
  - **A country's facts checked before a product gap uses them.** Each fact is read with its date, Stage 1's with its corrections, and checked against its source's quote. Stage 1 gets no `within` relation and no faithfulness pass: a fact is checked when a gap uses it.
- Each subject ends with:
  - a commit;
  - an update to [`STATE.md`](STATE.md);
  - a short report for the founder: the decisions that are genuinely theirs (gate G3), and the subject's cost against its budget.
- **Standing decisions early.** The founder's answer to a root decision settles the later items it pairs with (section 5, standing decisions), as an answer to Decision 1 can settle the pilot's Decisions 2 to 12, which its entry pairs with each option.
- The founder's decisions go in [`founder-decisions.tsv`](founder-decisions.tsv): date, gate, question, decision, and the evidence it rested on.
- A deferred decision is recorded with what it binds: the variation point stays open and is set where the class binds it: per store, by the store's country through data the platform holds, or by a store's selling regions (section 6, step 5).

### Stage 4A. The class's model (from 29 October 2026)

The founder's intent puts the class's model before architecture. The subjects continue beside it, as the analysis of where the class varies by market. Each subject's variation points land in the model's areas.
- **The seed.** The Knowledge Map's 41 areas are the index ([`studies/class-model/seed/`](studies/class-model/seed)). The extent's parts don't read its questions: those wait for Q3's check, so they can't steer the model. Its kinds are computed from the model's cells, and its source types grade the sources the architecture plan draws on, with what each can't tell (the founder, 30 October).
- **The extent,** from Q1's evidence ([`studies/class-model/briefs/B-extent.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/B-extent.md)):
  - **the scope:** before any part runs, every concern of the five platforms is assigned to one domain, A to G;
  - **per domain, the anchor:** Shopify and Salla, the deepest evidence, grouped as the two platforms group things;
  - **then the mapping:** WooCommerce, then Zid, then BigCommerce, one part per platform and domain, each mapped onto the domain's model so far and adding what it alone shows;
  - **after each mapping part that adds capabilities, a back-fill:** the cells those capabilities need for the platforms mapped before, so the order of the mapping doesn't bias the counts.

  Every concern of every platform lands once, so the model stays the union of the class.
- **The brief is inspected before it runs,** as section 3 asks: [`B-extent.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/B-extent.md) changed after its last inspection.
- **A dry run first.** The anchor on one domain, then one platform mapped onto it, reviewed on its output against the evidence by an agent that made none of it. The review checks every placement against all of Q1's statements for the concern, not its `where` rows alone. The conventions and a checker come from it, before the other domains run.
- **The parts and the merge.** The anchor runs one part per domain the references show (A to G of the seed; H, beyond the references, takes no capabilities), the mapping one part per platform and domain. The coordinator merges the parts, checks that each concern lands once, and computes each capability's kind and count from its cells.
- **The kind and the count,** by one rule for all (section 6's kinds). The count is a measure and decides nothing: no count of platforms sets a need's scope, status or variability (section 1, "The needs the class serves"; the founder, 27 December). A capability's count is how many of the five place it in their core or as their own service; a platform Q1 holds nothing for is not counted as lacking it. Its kind follows from where the platforms place it, never from how many: it is `class` where any of them places it in its core or as its own service, and `slot` where every platform that shows it leaves it to third parties (an extension point) or says another party does it (outside). What fills a slot is `world`: a slot filler, never a capability. The dry run's review may refine the rule, which then applies to all.
- **The subjects' points.** After the merge, the coordinator lands S-01's and S-02's variation points on the capabilities their concerns and terms point to, each a reading. Each later subject's points land as it ends. Where a point and the model conflict, the point is reopened with its evidence, not forced to fit (the founder, 30 October). An engineering ruling is ruled again on that evidence, and listed for the founder's veto. A founder's own decision, such as S-01's Decision 1, isn't reopened by engineering: the conflict comes to the founder with its evidence.
- **The check for what it misses.** At the end, Q3's reconciliation places the Knowledge Map's 179 questions and the 81 payment rows against the model. A row the model doesn't cover is a candidate miss, checked against the evidence.
- **The domain's comparison corrected, before GM** (engineering's correction; its timing and who keeps the work coherent are the founder's, 15 December; GM's go waits for it).
  - **The finding.** A sample found that 41 of 50 domain rows marked Shopify "not held" have a Shopify counterpart. 29 of them realize the feature another way: another record or status axis, derived, a setting, the platform's own service, or apps ([`studies/class-model/domain/review/shopify-not-held-sample.md`](studies/class-model/domain/review/shopify-not-held-sample.md)).
  - **What it is, in established terms.** The rows compare the platforms element by element, so a missing element was read as a missing capability. That is a false negative of element-level matching (Rahm, E., Bernstein, P. 2001, "A survey of approaches to automatic schema matching", *VLDB Journal* 10(4)). The guard against the opposite error, a false equivalence by name, already exists: the join bases, the label rule, and a join by role counting only as inferred.
  - **The correction.** The comparison moves to the feature, as feature-oriented domain analysis defines it (Kang, K. et al. 1990, *Feature-Oriented Domain Analysis (FODA) Feasibility Study*, CMU/SEI-90-TR-21). Each platform's realization of the feature is recorded: a stored or derived attribute, another record, a setting, the platform's own service, or an extension. These are the realization techniques of Svahnberg, van Gurp & Bosch 2005, which the architecture plan already uses. An absence stands only where a complete list shows the feature unrealized. How each platform realizes a feature is a measure of variability, as [`architecture/variability.md`](architecture/variability.md) records at its variation points, never a decision.
  - **Designed before it runs.** Its design goes into [`studies/class-model/briefs/DR-domain-design.md`](studies/class-model/briefs/DR-domain-design.md) and is inspected by an agent that made none of it.
  - **One method.** The brief, the template and the checker change together. Every existing row is migrated under the method before anything else reads cells, and no row is kept under the old rule.
  - **Reading observed-sh.** Agents read it through a guide written from its own documents and structure (its [`README.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/README.md), [`docs/READING.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/docs/READING.md) and [`index/structures.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structures.tsv)), following its own practice that "Shopify's organization comes first", with search only as a last check.
  - **Under configuration management** (section 9): one method in force, the migration in the same change, open work in [`STATE.md`](STATE.md)'s queue alone.
- **The held pass** (30 October): the platforms' own self-descriptions that the concern map never read, such as route manifests, settings, navigation, plans, permissions, catalogs and changelogs, are read entry by entry and placed on the model. Then each cell still holding nothing, and each held cell whose statements state no placement, is read against the held pages: the admin as captured, then help and docs, through each repository's guides first ([`studies/class-model/briefs/H-held.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/H-held.md), [`briefs/S2-held.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/S2-held.md); the gap it closes: [`studies/class-model/held-vs-read.md`](studies/class-model/held-vs-read.md)). This second stage runs after GM; the domain's records read their own areas first (the founder, 12 December).
- **The qualities pass** (31 October). The qualities of the hub records and mechanisms are read with the domain's records, before GM; the rest after GM, beside the held pass's second stage and before the omission review (the founder, 12 December). It reads what the class states on how well, how safely, or within what bounds it does what it does. It reads from the evidence's side, through each repository's guides first, for each platform. A quality is one of four things:
  - a commitment, such as uptime or a support response;
  - a bound, such as a rate limit, a size or a scale;
  - an attestation, such as a certification or an audit;
  - how data is kept: where, by which subprocessors, isolated how, encrypted, and kept how long.

  Its kinds are the characteristics of ISO/IEC 25010:2023, with three named: isolation between stores, where data lives, and identity. Each quality is quoted at its commit, on the capability it bears on.
  - Prices, fees and plan allowances are the plans' terms, not qualities. The model's rows of them are relabelled by script and kept.
  - What isn't held becomes a capture request only where it could change an architecture decision.
- **The domain's records, before GM** (the founder, 12 December). The model states *what* the class does and who does it. It holds almost none of *how*: the records, their states, the rules on them and the actors with their authority ([`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-test.md): E3 and E4 fail for decisions 2, 3 and 5). These are domain analysis's information and behavioural models (Kang et al. 1990), the domain-engineering half of product line engineering (Pohl, Böckle & van der Linden 2005). The model's capabilities beside them are a product map, used for ordering only (Schmid 2002), not a feature model: they hold no variability types and no dependencies. They are read before GM for the records most of the class refers to, and the mechanisms every area runs through:
  - **the hub records:** the store, its owner and its staff; products and variants; customers; the order, from checkout through fulfilment to return and refund; inventory and locations; money: payments, payouts and every amount's currency;
  - **the mechanisms:** the event and extension contract; the store's markets, its selling regions and the values they set, whose first part is S-02's rulings; configuration and plan limits.
  - **what discovery adds** (the founder, 14 December): custom data, discounts and the sales channel, read before GM beside the hubs. The reading's first list is no boundary: each candidate discovery surfaces is routed in [`studies/class-model/discovery.tsv`](studies/class-model/discovery.tsv).

  For each: its fields and relations; its states and transitions; the rules and bounds that hold on it (a bound is a quality, so these records' qualities are read here); and the actors who act on it, with their authority.
  - *Under change until the frame change's part 3 ([`STATE.md`](STATE.md), "Resume here", item 0): an item's status becomes its fit against Shopify and its variability, never agreement among platforms; the two items below are restated then.*
  - **Status and evidence.** Each item states whether it is established by the references that hold it, inferred, disputed between references, or open, with its evidence keys at their commits.
  - **Two platforms at least.** Each record is read from the held schemas of two or more platforms, each matched on declared meaning, with how each realizes the item recorded in its cell ([`studies/class-model/briefs/DR-domain-design.md`](studies/class-model/briefs/DR-domain-design.md#15-the-change-of-27-december-realization-and-three-rules-removed), section 15). The clause that required Salla or Zid among them was removed on 27 December: it rested on a risk retracted as R-4 and on no measure. Zid's and BigCommerce's schemas aren't held: a capture request names what would change a row.
  - **Mechanical first.** What is held in a platform's own shape is extracted by script ([`method/schema_type.py`](method/schema_type.py) for a GraphQL schema). Agents compare, rule, and mark what a script can't settle.
  - **Where they live.** The rows are part of the class's model, keyed to its capabilities and checked by its checkers. A subject's findings on what the platforms do land on these rows, and its register keeps Sharrwah's rulings.
  - **Traceability.** A file links each decision to the domain items it rests on, and a check over it lists what a change affects.
  - **The founder's view.** The Knowledge Map's page shows them per area, per decision, and what is open.
  - **The design** comes as a brief, with its cost factors and the routes it weighed (section 8). It is inspected before it runs, and measured on its first record before the rest.
- **An omission review** (the founder's suggestion, 30 October), after GM (the founder, 12 December), after the held pass and before the final review, by an agent that made none of the model. It reads from the evidence's side, not the model's: through each repository's guides, registers and run indexes, for what the model still lacks. That means a capability some platform gives a place of its own, or a cell holding nothing where something is held. It samples what stays unread, by group, so the rate of what is missed is measured, not assumed. What isn't held at all, it names as capture requests. Its findings are corrected with the final review's.
- **An independent review,** by an agent that made none of it: before GM, of the domain's records and the cells of the areas they read; after GM, of the rest of the extent (the founder, 12 December). Then **the extent's report** goes to the founder at GM. It states what is read and what isn't, and gives the accuracy probe's measured rates for the rest ([`studies/class-model/probe/RESULT.md`](studies/class-model/probe/RESULT.md)). It comes with the architecture plan, the Knowledge Map's page rebuilt from the model, and the veto list: the rulings a script finds binding something in the domain records ([`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv), which links decisions to the domain items they rest on, from the decision side), each with what it rests on, binds and leaves open, why, its risk and its alternative, while every other ruling stays in the files, open to the founder's veto at any time (the founder, 12 December), after the orientation page is updated.
- **The Knowledge Map's page, rebuilt** (the founder, 30 October): the founder's view of the extent. A script generates it from the model's files, so it can't drift from them: the areas and capabilities, how each platform meets each and where, each linked to its cells at a pinned commit, and Q3's check. A cell with nothing held reads as nothing held, never as absent. The page at [`e4d5cee`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/e4d5cee3aaea9a12b3e27c1e641075a01d88052c) stays as the seed.
- **The architecture plan** (the founder, 30 October), in [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md). It is written by established practice before architecture starts, reviewed by an agent that made none of it, and brought to the founder at GM with the extent's report. Architecture starts on the founder's go on it. Its decisions stay engineering's, each listed for the founder's veto. It states:
  - **what architecture needs to know, and where each part comes from:** the class's model, the subjects' registers, the founder's decisions and quality order, scale, established designs and engineering writing, and spikes. Each source is graded by the Knowledge Map's source types, with what each can't tell ([`studies/class-model/seed/km-source-types.tsv`](studies/class-model/seed/km-source-types.tsv); the founder, 30 October), reconciled with section 6's kinds of evidence;
  - **who decides, and how each decision is made, recorded and checked;**
  - **the requirements each first decision rests on** ([`founder-decisions.tsv`](founder-decisions.tsv), 26 December), in ISO/IEC/IEEE 29148:2018's form. Each states one need, its source (a capability or domain row of the class, or a founder's decision) and how it is verified. Links run one way, from the decision to the domain, never back (Pohl, Böckle & van der Linden 2005). The full specification, with the qualities written as scenarios with their measures (ISO/IEC 25010), comes at the start of architecture;
  - **which areas come first, and which subjects must land before which area.** The model's areas index what the class does, while architecture's parts are cut by what changes together (Parnas 1972). So the plan says how one maps to the other, and which decisions cut across every area and come before any;
  - **what keeping room means** (section 3), with S-02's D9 as its worked example, a product gap since 14 December: options kept by design at a stated cost (Baldwin & Clark 2000; Sullivan et al. 2001), variation points with their binding time (Pohl, Böckle & van der Linden 2005; Svahnberg, van Gurp & Bosch 2005), and checks that keep them open (Ford, Parsons & Kua 2017). It guards both failures: an option closed by a default nobody examined, and one built before it is worth its cost;
  - **how the whole is evaluated,** not only each decision, against scenarios drawn from the founder's quality order (Kazman, Klein & Clements 2000).

  It carries the rules already set:
  - **where the references' shapes differ,** each design weighs which is better, and states why. It weighs the founder's quality order and regional fit ([`founder-decisions.tsv`](founder-decisions.tsv), 28 and 29 October), and tests the hypothesis in [`reports/intent-review.md`](reports/intent-review.md), section 14;
  - **until the founder gives scale numbers,** engineering assumes scale bands and states them, with the decisions each band touches;
  - **an area's architecture that would bind a question a subject not yet run covers** keeps that variation point open until the subject has run, where the subject's answer would change a record's shape or states, whether a module exists, or a binding time (S-08, where data lives; S-05, the invoice record and its submission). What the store's country decides is held as the class holds it, as data the platform reads: each platform-run service's list of the countries it is open to, the contracting company as a table by region, onboarding requirements that differ by country, and a short list of countries refused ([`studies/class-model/country/reading.md`](studies/class-model/country/reading.md)); which providers and couriers a store connects is the store's, through the platform's extension points. None of these is a question architecture waits on (the founder, 14 December). The cheapest step that keeps a subject's variation point open may be taken before the subject runs, where it closes only what a ruling in force already rules out. It is listed for the founder's veto.

  Its practice: architecture processes and descriptions (ISO/IEC/IEEE 42020:2019 and 42010:2022), design by quality drivers (Cervantes & Kazman 2016), and decision records (Nygard 2011). Its first part, what architecture needs to know, is drafted with the dry run's conventions, so the extent records what architecture will need before the other domains run. **Budget:** about 30 million agent tokens, counted beside the extent's.
- **Then, on the founder's go, architecture and the rest of the model's detail,** in the order the plan sets, beside the subjects, with spikes for the questions the model raises.
- **Cost:** each step's brief states its estimate, its cost factors and the routes it weighed. Its first measured part comes to the founder before the rest runs if it passes its estimate's top, as section 8 says. The extent's budget of 250 million agent tokens (the founder, 29 October) was retired as a trigger on 12 December (the founder).

### Stage 5. Close-out

- **Interactions.** Subjects that touch each other, such as currency, payments and tax, are checked for bindings that conflict (Calder et al. 2003).
- **Q3, again where needed.** Q3 first runs at the end of the model's extent (Stage 4A). Here it is run again against the register, only where the register has changed what it covers:
  - place each row, and flag its time bombs;
  - list the rows the register doesn't cover;
  - list the register's decisions no row asked about.

  A row the register doesn't cover enters scope only if the evidence, not the row, shows it is expensive to change. Before starting, the coordinator decides again whether reconciling is worth its cost.
- **A last sweep** of the inventory's remaining concerns, for anything expensive to change that the subject list missed. A list of the platforms' broad areas, made after G1, may serve as a cross-check that no area was missed ([`areas.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4923e1c96a0296abdaf3f5bdbd8c155e09acfebf/studies/proposals/areas/areas.tsv)). It is a grouping, not evidence, and it sets no subject's boundary.
- **Gate G4, the safe shore.** The founder accepts the register and the class's model's extent; engineering's rulings on the model's detail come listed for veto. The first version's build is planned on the architecture written by then (section 1).

## 5. The gates

| Gate | When | What the founder decides |
| --- | --- | --- |
| G0 | Before Stage 0 | This plan, including the rules in section 6 |
| G1 | After the pilot | Scale up, change the method, or re-frame |
| G2 | After the subject list | Business scope (answered 26 October: "evidence" for all ten). Under the intent, nothing the class shows is ruled out |
| G3 | After each subject | The decisions the subject raised that are on the founder's list (section 3); engineering's rulings come listed for veto |
| GM | After the class's model's extent and the domain's records at its hub (the founder, 12 December) | The extent's report, with the Knowledge Map's page rebuilt from the model and the veto list of the rulings that bind something in the domain records, and the architecture plan: architecture starts on the founder's go on the plan (the founder, 29 and 30 October) |
| G4 | At close-out | Accept the register and the class's model's extent (engineering's rulings on its detail come listed for veto), and plan the first version's build |

G1 was answered on 18 October with a re-frame. On 25 October the founder reset the work to this plan, with the pilot's own changes (section 11).

**When the founder is needed:**
- **At G0:** the go on this plan, and Q3's rows.
- **Stages 0 and 1:** no decisions. The founder may get a capture list: what only the founder can capture, each item with why. Capturing is optional, and whatever isn't captured stays unknown.
- **At G1, after the pilot:** whether the pilot's entry lets the founder decide, and the decisions the pilot raised.
- **At G2 (answered):** business scope, marked on the subject list.
- **At G3, after each subject:** that subject's decisions on the founder's list.
- **At GM, after the model's extent and the domain's records at its hub:** its report, with the Knowledge Map's page rebuilt from the model, and the go on the architecture plan.
- **At G4:** accepting the register and the class's model's extent.

**What a decision item looks like.** It takes the form of an architecture decision record (Nygard 2011):
- the question in one line, and why it is the founder's;
- the evidence: each platform's statement, quoted and cited, the decision read against the needs the class serves, each fitted against Shopify first, with any product gap it raises (section 6, steps 5 and 6), and its scenario walk;
- the options, each with what it needs built and what it needs from outside, such as a licence, a partner or money;
- the coordinator's recommendation and its reason;
- the answer: an option, or **defer**. Defer is always allowed. The variation point stays open and is set where the class binds it (per store, by the store's country, or by a store's selling regions), at the build cost the item states.

**Standing decisions.** The founder can state a decision once as a rule that settles every later item of its kind, such as a default business model.
- It is recorded in [`founder-decisions.tsv`](founder-decisions.tsv) like any decision.
- Items it settles don't reach the founder. Each settled item names the rule that settled it.

**Spending** means money paid for evidence or advice the work needs: a store on a paid plan, a lawyer's or accountant's consultation, or an official record.
- Each request says what it buys, which decision depends on it, the cost if known, and what happens without it: the item stays unknown or open.
- Building and running Sharrwah are not part of this plan.
- The agents' own cost is the coordinator's to plan: each subject's budget is set from measured cost (Stage 4), and an overrun by a quarter is reported to the founder (section 8). The budget never costs evidence about the references: the founder moves to a higher plan before that happens, when the coordinator says one is needed (the founder, 27 October).

## 6. The rules this plan adopts

These rules are settled, each from the source named, unless the founder objects at G0.

### The test form, per subject

0. **Subject.** Is it about the product, the market context, or the company? Company questions go to the founder.
1. **Decisions, then variation points.** Name the subject's few root decisions first, from the platforms' own top-level statements. Then split each into the facets that can change it, each a question of the form "who or what fills X".
2. **Variants.** Take them from each of the five references, each with its evidence id, its kind and its scope.
   - **Kind** comes from the citation's source:
     - observed: a recorded store or journey;
     - shipped: code or a schema the platform ships;
     - stated: the platform's docs or help centre;
     - official page: terms, pricing or legal pages.

     Kinds are compared like with like, as Q1's 12 October rule says.
   - **Absence** counts only from a complete list the platform publishes, such as an enumerated schema or a full plan table. Otherwise it is a gap.
3. **Cause,** found by comparing the references (Mill's methods of agreement and difference):
   - market, named rule: a source names the law, regulator or rule, and the country it holds in. The class keys such a variant on the store's country, as data the platform reads ([`studies/class-model/country/reading.md`](studies/class-model/country/reading.md), "What a country is in the class");
   - market, practice: a source shows a market's common practice, how its merchants or buyers do the thing, and the country it holds in. Platforms agreeing is not by itself a market's practice: where Salla and Zid share a shape that Shopify and BigCommerce don't, and no source shows the practice, the difference is a design alternative, read as the platforms' reach ([`architecture/variability.md`](architecture/variability.md), "The platform's reach"), never as a country's rule;
   - vendor choice: platforms in the same market differ;
   - maturity: only from the platform's own release markers, such as beta or sunset;
   - business model: follows from how the platform earns or what it holds;
   - unknown.

   A cause is a reading and is labelled as one. It never becomes a platform statement. The labels keep the names [`method/check_subject.py`](method/check_subject.py) holds; "market" in them is the plan's working word for a country (section 1).
4. **Coexistence,** by how the variant is bound (Czarnecki, Helsen & Eisenecker 2005):
   - A: the variants coexist in one store;
   - B: one per store, per selling region of a store or per plan, set by configuration, or keyed by the store's country through data the platform holds;
   - C: one per product, so one store can hold several;
   - D: mutually exclusive: a platform offers only one.

   **Generality.** When one variant is a restricted form of another, and the general one can reach it by configuration, keep the general one.
5. **What follows by rule** (Parnas 1972; Svahnberg, van Gurp & Bosch 2005):
   - A: the platform carries all the variants at once;
   - B: a variation point behind one interface, bound per store, per selling region of a store or per plan, or keyed by the store's country (the label the checker holds: "bound per market, store or plan");
   - C: bound per product;
   - D with a market cause: for a named rule, a variation point keyed by the store's country, through data the platform holds (a platform-run service's country list, a table by region, a country's onboarding requirements); for a market's practice, the same, keyed by the store's country. The checker's label for both is "a variation point bound per market";
   - vendor choice or business model:
     - if expensive to change, engineering rules on the evidence, and the ruling is listed for the founder's veto. Only what is on the founder's list (section 3) is the founder's to decide (the founder's intent, 29 October);
     - if cheap to change, it is left to the build;
   - maturity or unknown, when expensive to change: kept open as a variation point until evidence settles it;
   - a need no platform meets, wherever it comes from, after a second reader's search in Shopify's words as well as the need's (section 1): a possible product gap, isolated in [`studies/class-model/product-gaps.tsv`](studies/class-model/product-gaps.tsv) and assessed on its own. It never reshapes the baseline (the founder, 14 December). Its need is written without the name of the country that showed it (Q2's rule 3). Building it goes with the setup of the market that needs it, and how the platform keeps room for it is engineering's (the founder's intent, 29 October), within the same limit.
6. **Read against the needs the class serves,** after the analysis (the founder, 14 and 27 December). Each decision is read against the needs it rests on, each fitted against Shopify first (section 1), with how the other platforms meet them and in what shape. Where the decision turns on a country, it is read as the class holds one ([`studies/class-model/country/reading.md`](studies/class-model/country/reading.md)): the store's country on its business entity, a platform-run service's country list, the contracting company's table by region, onboarding requirements by country, the countries refused. A need the decision raises that no platform meets goes to the product-gap list (step 5). This replaces the Yemen row of 25 October.
7. **The scenario walk,** after step 6 (the founder's proposal, 26 October, recast on 14 December in the changes the class holds for a country). Each root decision is walked through these scenarios: a platform-run service opening in, or not open in, a store's country, so that the store's money or service takes another path ([`studies/class-model/country/reading.md`](studies/class-model/country/reading.md#3-adding-or-removing-a-country), section 3; [`architecture/variability.md`](architecture/variability.md), V-PAY-1); a store moving to another country, which at Shopify creates a new business entity once its financial services are deactivated (reading, section 3); the contracting company's table changing, as when the company contracting with sellers is based in another country, such as Oman or Egypt (reading, section 2); and a platform stopping service in a country, which none of the five holds (reading, section 3), so that scenario is walked as an assumption, marked as one. The walk shows whether the decision keeps the alternatives the evidence justifies, or names what it closes, so that this reaches the founder before anything builds on it. It uses the subject's own evidence, and a fact it lacks is marked unknown, not inferred (change scenarios in architecture evaluation: Kazman, Klein & Clements 2000).

**The narrowing test** (the founder's intent, 29 October). Leaving out a need the class serves needs a founder decision or an engineering reason with evidence. Ordering it is ordinary engineering.

**Kinds,** from the Knowledge Map:
- `class`: what the class is and does;
- `slot`: where the platform lets an outside party plug in. The slot belongs to the platform;
- `world`: what fills a slot in a market. It is needed when the slot is filled, and it never defines the platform.

**Options beyond the references.** Where a recommendation needs more than the references show, established designs and engineering writing are read for that decision. Each is weighed by its kind of source: a company's blog is that company's own account (choosing design concepts: Cervantes & Kazman 2016). This is what the founder called "buying architectural intelligence" ([24 October](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4923e1c96a0296abdaf3f5bdbd8c155e09acfebf/founder-messages/2026-10-24-method-accepted.md?plain=1#L28)).

### Matching, inside a subject

Two concerns from different platforms match only on one of four bases, each shown in the platforms' own words:
1. the same term, including a platform's own translation of it;
2. the same identifiers: a key, scope, topic or entitlement;
3. the same definition, with both quoted;
4. both answer the same variation point.

A partial overlap is split into variation points and recorded. It doesn't go to the founder. Matching on names alone fails on synonyms and homonyms (Rahm & Bernstein 2001), which is why the third and fourth bases exist.

### Evidence

- **Statements** stay verbatim, cited at a pinned commit, under Q1's rules.
- **How observed-sh is cited, from 12 December.** A new citation of observed-sh names:
  - the path;
  - its locator in observed-sh's own form: a view row's `at`, with `--in` for a place inside the row; a JSON pointer; or `L<n>`;
  - the sha256 of the cited value;
  - the commit.

  It is checked by observed-sh's own `capture/check.py --cite`, which can find the value by its content if the commit is ever lost (observed-sh's [`docs/READING.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/docs/READING.md), "How to cite").
  - **The other repositories:** observed-sa and other-product-class offer no such form, so their citations keep the commit-pinned form their guides give.
  - **Earlier citations** keep their pins, all of which resolve today. A citation is re-made in the new form when a decision that rests on it is read again. If observed-sh rewrites its history again, they are re-pinned to the commits that replace theirs, as on 12 December.
- **The evidence map** (30 October; [`studies/class-model/evidence-map.md`](studies/class-model/evidence-map.md)) is every reader's entry point to what is held. It points to each repository's own guides and ledgers, in the order to read them, rather than restating them. It adds three things:
  - the repositories' own coverage counts, by denominator and status ([`held-vs-read.tsv`](studies/class-model/held-vs-read.tsv), by [`method/held_vs_read.py`](method/held_vs_read.py));
  - what the model has read;
  - the tools' known faults.

  Every agent that reads evidence starts from it, by structure, before any search. Coverage is judged at three levels, each with its remedy:
  - exists but isn't captured: a capture request, where the thing could change the model or a decision;
  - captured but not read: an agent reads it;
  - read but not placed, or placed wrongly: the review.
- **Coverage is measured again at each gate,** and whenever a repository the model reads advances its commit. [`method/held_vs_read.py`](method/held_vs_read.py) counts what is held against what the model reads, by structure, address and run, and the evidence map's counts are refreshed. A structure or capture that is new since the last measure joins the held pass's selection ([`studies/class-model/held/selection.tsv`](studies/class-model/held/selection.tsv)), and is read before the gate. So the model never rests on one snapshot of what is held. It once did: it was built from the concern map, finished on 12 October, and read nothing captured after it, until the founder's note of 30 October exposed the gap.
- **Before a gap goes to anyone,** its route is checked against what is held. What a repository holds is read through its own reading guides and indexes first, then searched: its `README.md`, [`docs/READING.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/docs/READING.md), [`docs/GAPS.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/docs/GAPS.md), [`docs/OPERATING.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/docs/OPERATING.md), `index/`, [`structures/README.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/README.md) and [`structures/REGISTER.tsv`](https://github.com/Hamza-ye/observed-sh/blob/24fd48bfad858247562939af27174bed1388a7f9/structures/REGISTER.tsv), and in other-product-class each platform folder's `README.md`, `GAPS.md`, `index/` and [`structures/REGISTER.tsv`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/REGISTER.tsv) (the founder, 30 October). Then:
  - if the page is held and readable, the gap is "page not read", for an agent;
  - if it is held but not readable, the reader is extended;
  - if a run in observed-sh or observed-sa could capture it, the gap is a capture request. The coordinator writes a handoff in [`handoffs/`](handoffs), naming the run: a journey from the repository's own catalog, a held paid store, or a store set up for it. The founder hands it to a local agent, who captures what it can into that repository with its own tools, pushes, and says so. It isn't a decision for the founder (the founder, 27 October);
  - docs and sitemap pages not held are captured when a subject needs them; both repositories' gap registers list them;
  - only what no run can capture goes to the founder, with what exactly to capture and why.
- **A "searched, not found"** lists what it read, at a commit.
- **Incorporated agreements.** An agreement that a platform's terms incorporate, such as Stripe's Connected Account Agreement under WooPayments and Shopify Payments, is part of that platform's terms. It may be read when a subject needs it.
- **The founder's words** are never evidence of what a platform does. The founder's decisions about Sharrwah are recorded as decisions.
- **Every claim** in an entry or a report is one of three: a fact traced to its source at a commit, a reading marked as one, or an assumption marked as one. A gap stays visible, with the work that would close it (claims and evidence: ISO/IEC/IEEE 15026-2).
- **Evidence is looked up through the evidence repositories' own guides first:** their `README.md` and [`docs/READING.md`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/docs/READING.md).
- **Merchants are never asked** (the founder, 24 October). Where documents can't settle a question, it goes to the platforms, partners, regulators or a lawyer, through the founder (section 3).

### Q3's rows

Both sets, by the founder's choice: the 81 payment rows and the Knowledge Map's 179 questions, held outside the working files ([`register/`, as it stood at G1](https://github.com/Hamza-ye/sharrwah-knowledge-map/tree/e4d5cee3aaea9a12b3e27c1e641075a01d88052c/register)). They are reconciled at the end of the class's model's extent, as its check for what it misses, and again at close-out only where the register has changed what it covers. They are read only for their `id`, `question` and `needed_by`: their founder lane is not current (the founder, 29 October). A row never adds a variation point, a variant or a cause.

## 7. Risks, and what happens when one shows

| # | Risk | How it shows | What happens |
| --- | --- | --- | --- |
| 1 | The analysis grows past what decisions need | A row or file tied to no subject and no area of the class's model; a step past its estimate | The checker rejects untied rows; nothing is added or widened without the founder's go, and a step whose first measured part passes its estimate goes to the founder before the rest runs (section 8; the founder, 12 December) |
| 2 | A rule, label, example or brief of ours makes the result, as our category names, the matching example and the salla.com rule did | The brief review finds a presupposition; the pilot shows it; an error traces to a rule | Briefs are reviewed before they run, and the pilot runs before anything scales. Each error is traced to its cause, and everything it touched is re-run |
| 3 | Evidence we hold goes unread | A gap's route is held | The gap can't go to the founder; the reader is extended |
| 4 | A search claims more than it read | A "searched, not found" without its list | The checker rejects it |
| 5 | Depth differs by platform: hundreds of observed runs for Shopify and Salla (446 and 215), a few for Zid, BigCommerce and WooCommerce (20, 15 and 14, since 28 October), beside their declarations and, for WooCommerce, its code ([`studies/class-model/held-vs-read.tsv`](studies/class-model/held-vs-read.tsv)) | A cause resting on absence at a weaker kind of evidence | Absence counts only from a complete list; otherwise the cause is unknown |
| 6 | The same word names different things, or different words name the same thing | A match on none of the four bases | No match. It is recorded, and it matters only if a decision depends on it |
| 7 | Evidence changes mid-work: the founder's new commits, or a platform changes a page | New commits touch cited paths | The subjects whose citations changed are listed, and only those re-run |
| 8 | A session loses its context, the container resets, or a usage limit cuts a step | Designed for in advance | Every step resumes from the repository; [`STATE.md`](STATE.md) is updated at every checkpoint, with a commit per subject |
| 9 | The founder becomes the bottleneck | An item reaches the founder with no decision attached | It doesn't reach them; each gate brings only decisions, each with a recommendation |
| 10 | A need from one country, or from earlier work, is taken for the class's | A decision's reason rests on a need no platform meets | The need goes to the product-gap list, isolated and assessed on its own, and never reshapes the baseline (section 1, "The needs the class serves"; the founder, 14 December). A fact about a country that a gap needs and that has no evidence is marked unknown, not inferred; the capture list says what to capture and why |
| 11 | A reading of terms becomes legal advice | A statement taken as what Sharrwah must do | Quotes only. Sharrwah's legal position is a company question, for the founder with a lawyer |
| 12 | An agent misreads: the quote is right but the meaning wrong | The independent review disagrees | The source is re-read, and the disagreement is recorded |
| 13 | The frame is wrong after all | The pilot entry lets the founder decide nothing; errors keep coming from the method | Nothing scales; the frame is re-examined at G1, with evidence |
| 14 | Old documents return as evidence, or old work governs again | A citation to a derived or excluded path; a brief, entry or search that draws on history outside the working files | The checker rejects the citation. History is reached only through a link pinned to a commit in a working file (section 9), and [`method/check_surface.py`](method/check_surface.py) searches the working files for its framings |
| 15 | A decision is carried forward on its past acceptance alone | A step builds on a decision whose plan or premise has changed | It is assessed on its merits first: its rationale, its evidence, and whether it still holds (the founder, 25 October) |
| 16 | A change to this plan drops a safeguard without saying so | A change lists what it adds, not what it removes | Each change lists what it removes or weakens, with the risk that part controlled (section 9) |
| 17 | Cost cuts evidence, or evidence a run could capture stays uncaptured | A run stopped or narrowed for its cost; a gap routed to the founder that a run could close | The run is re-planned to read the same evidence at less cost, and the founder moves to a higher plan when the coordinator says one is needed. A run that could close a gap goes as a handoff (section 6; the founder, 27 October) |

## 8. When work stops and comes to the founder

- **An error touches results already delivered.** It is measured and reported, then fixed, as with the Salla gaps.
- **Something the step rests on is missing** (the founder, 28 December: "if something is missing, stop and report"): evidence, a tool, or a check that fails at the start. The coordinator says what is missing before repairing it, not after.
- **The pilot misses its "done when".**
- **A step's first measured part passes its estimate's top** (the founder, 12 December). It comes to the founder with its measure and a re-planned route before the rest runs, and the coordinator says whether a higher plan is needed. The work is re-planned to cost less, never cut short of the evidence (the founder, 27 October).
- **Something would be added or widened** (the founder, 12 December). Nothing is added to the work, or widened, without the founder's go.
- **A cheaper route that gives a weaker result** (the founder, 12 December: "affordability shouldn't fall into inferior path"; "affordability isn't something silently asserted").
  - Each step's design states its cost factors: agent tokens, running time, the founder's attention, captures by the local agent, and the rework a weaker result would cause.
  - It names the routes it weighed, mechanical ones first.
  - A route chosen for cost over result comes to the founder with both. It is never taken silently.
- **A founder decision blocks the next subject,** where the decision is genuinely the founder's.
- **New evidence changes more than one finished subject.**
- **Something needs money, contact with a third party, or a legal judgment.**

## 9. Keeping it coherent across sessions

- **How this plan changes.** In the section it changes, so the plan stays one text, with one dated line in section 11 giving the reason and the source.
  - Each change lists what it removes or weakens, with the risk that part controlled, and whether that risk is reassigned or accepted. The list goes in the next report, where the founder sees it; it asks nothing of them (management of change; the founder, 25 October).
  - A change to the frame needs the founder's go. The frame is the aim, the safe shore and the needs the class serves, fitted against Shopify first (section 1), who decides what (section 3), and the gates (section 5). The rest is method, which is the coordinator's (the founder, 25 October).
  - A fix to the method within this plan is recorded, and listed at the next report (section 3).
- **Configuration management** (IEEE 828-2012; ISO 10007:2017), for the risk that the work loses its chain: divergent methods, parallel artifacts, unfinished work, and documents no later agent can trace to their source (the founder's concern, 15 December). The items below are its identification, change control and status accounting. It adds:
  - **One method in force.** A change of method carries, in the same change, the migration of everything made under the old method, or it isn't in force. No exception keeps old data under an old rule.
  - **Supersession is marked where it stands.** A document or ruling replaced says so at its top and names its successor. A row that gives way stays, and a later row holds.
  - **Open work lives in one place:** [`STATE.md`](STATE.md)'s queue, each item naming its source of truth. Nothing open is kept anywhere else.
  - **A retraction register.** A statement found wrong is listed with its replacement and where it was found, as journals keep errata. A check fails when a retracted statement reappears in a working file, so a fixed error can't return through an agent re-reading old text (the founder's concern, 16 December).
  - **A rule rests on a measure** (evidence-based software engineering: Kitchenham, B., Dybå, T. & Jørgensen, M. 2004, ICSE). A method rule that changes where agents look, what counts as held, or how an item is named, and a risk that would set one, states the measure on this work's evidence that shows it applies. Without one it is a hypothesis to measure, and it steers nothing. A risk names what would show it, and is watched; it is never a rule by itself. (On the founder's note of 26 December: this plan's risk F2 of 31 October became three method rules with no measure behind them.)
  - **The checks gate** ([`reports/method-assessment.md`](reports/method-assessment.md), mechanism 8). Before each commit, [`.githooks/pre-commit`](.githooks/pre-commit) runs `check_decisions`, `check_retractions`, `check_discovery`, `check_surface`, `check_domain` and `link_paths`, and refuses the commit if one fails or a test has left a mutant behind. Each session sets it with `git config core.hooksPath .githooks`, and `--no-verify` is never used. Before a push that changes [`method/`](method), [`.githooks/pre-push`](.githooks/pre-push) runs the full suite on HEAD in a separate copy ([`method/run_tests.sh`](method/run_tests.sh)). Continuous integration runs the four checks that need no evidence, and the link check as far as a clone without it can see, on every push and marks a failing push ([`.github/workflows/checks.yml`](.github/workflows/checks.yml); the founder's go of 26 December, section 11); merging doesn't wait on it.
  - **Every name is a link** (the founder, 28 December: [`founder-decisions.tsv`](founder-decisions.tsv) row 60). A file, folder, commit or pull request named in a document, a pull request or an issue opens on GitHub's web interface, at the line cited where there is one. [`method/link_paths.py`](method/link_paths.py) writes the links, and the checks gate runs it on every commit, since the rule was asked for once and not kept until something held it. It covers Markdown; a table's cells (`.tsv`) are linked where a view is generated from them.
  - **The founder is a commit's only author** (rows 61 and 63): Claude is its committer, who signs it, and no co-author or session line names Claude. [`.githooks/commit-msg`](.githooks/commit-msg) refuses a commit that does, or whose author is Claude.
  - **An audit at each milestone.** Before a report goes to the founder, the coordinator checks that every working file is listed or marked superseded, and every open item is in the queue.
- **[`STATE.md`](STATE.md) says where the work is:** the stage, the subject, what is done, the next step and the open gate. It is updated and committed at every checkpoint.
- **A step longer than one context keeps a run record** ([`reports/method-assessment.md`](reports/method-assessment.md), mechanism 9; the founder, 28 December, on what compaction loses). One page: the step's direction, where it is, what is settled, what was corrected and what rested on it, what is open and when each matters. It is read again after each compaction and before each part, and it closes with the step. Its first is [studies/class-model/pilot-run.md](studies/class-model/pilot-run.md).
- **Every subject ends with a commit.** Every step can resume from the repository alone.
- **Every result traces back** through subject, variation point, variant and statement to a source at a commit (Gotel & Finkelstein 1994).
- **[`CLAUDE.md`](CLAUDE.md) sets what each session reads first.**
  - The coordinating session reads this plan, [`STATE.md`](STATE.md) and [`founder-decisions.tsv`](founder-decisions.tsv) before anything else.
  - An agent working from a brief reads only its brief and what the brief names, so that nothing in this plan steers its reading.
- **Nothing outside the working files governs.** The work done between G1 and the reset is history. It is outside the working files, at [commit `4923e1c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/tree/4923e1c96a0296abdaf3f5bdbd8c155e09acfebf), and is reached only through a link pinned to a commit in a working file, saying what it is for.
- **The founder's messages.** The coordinator states its reading of each message at the top of its reply, so the founder can correct it. Only decisions go in [`founder-decisions.tsv`](founder-decisions.tsv): what Sharrwah is, its scope and markets, the gates, and standing rules on how the founder is engaged. A question gets an answer, not a row. The founder's go on a proposal, a step or its cost is recorded with the change it approves ([`PLAN.md`](PLAN.md#11-changes) section 11, [`STATE.md`](STATE.md) and the commit), not as a row.
- **Reports** at each milestone and planned pause (the founder, 24 October): what is settled, what is open, the decisions that are the founder's, engineering's rulings for veto, and the cost.
- **The orientation page** (a claude.ai artifact) is updated at each milestone, and before anything is routed to the founder. It shows where the work is and how it got there, so the founder can follow its structure (the founder, 29 October). It leads with what orients the founder (the founder, 31 October):
  - the live risk register ([`STATE.md`](STATE.md), "Risks now"): each risk's status, what shows it, what is done, and what changed;
  - what needs the founder;
  - the path to the next gate, with each step's estimate;
  - cost against plan, as a trend.

  The repository's registers stay in the repository, linked.

## 10. Sources

- Baldwin, C., Clark, K. (2000). *Design Rules, Vol. 1: The Power of Modularity.* MIT Press. Modules as options: what a design keeps open, and at what cost.
- Boehm, B. (1988). A spiral model of software development and enhancement. *IEEE Computer* 21(5). Risk-driven sequencing; the riskiest part first.
- Cervantes, H., Kazman, R. (2016). *Designing Software Architectures: A Practical Approach.* Addison-Wesley. Attribute-Driven Design: options come from known design concepts.
- Calder, M., Kolberg, M., Magill, E., Reiff-Marganiec, S. (2003). Feature interaction: a critical review and considered forecast. *Computer Networks* 41(1). Interactions between subjects.
- Chen, L., Ali Babar, M., Nuseibeh, B. (2013). Characterizing architecturally significant requirements. *IEEE Software* 30(2). What makes a subject rank high.
- Clements, P., Northrop, L. (2001). *Software Product Lines: Practices and Patterns.* Addison-Wesley. Scoping as a core practice.
- Coplien, J., Hoffman, D., Weiss, D. (1998). Commonality and variability in software engineering. *IEEE Software* 15(6). The test form's analysis.
- Czarnecki, K., Helsen, S., Eisenecker, U. (2005). Staged configuration through specialization and multilevel configuration of feature models. *Software Process: Improvement and Practice* 10(2). Who binds a variant, and when.
- Fagan, M. (1976). Design and code inspections to reduce errors in program development. *IBM Systems Journal* 15(3). Inspection, used here on briefs.
- Fairbanks, G. (2010). *Just Enough Software Architecture: A Risk-Driven Approach.* Marshall & Brainerd. Effort in proportion to risk.
- Ford, N., Parsons, R., Kua, P. (2017). *Building Evolutionary Architectures.* O'Reilly. Fitness functions: checks that keep an architectural property from eroding.
- Gotel, O., Finkelstein, A. (1994). An analysis of the requirements traceability problem. *First International Conference on Requirements Engineering.* Tracing each result to its source.
- IEEE 1012, Standard for System, Software, and Hardware Verification and Validation. Independent review.
- ISO/IEC 25010:2023, Systems and software engineering, Systems and software Quality Requirements and Evaluation (SQuaRE), Product quality model. The characteristics of a product's quality, which the qualities pass reads the class's statements by.
- ISO/IEC/IEEE 12207:2017, Systems and software engineering, Software life cycle processes. The processes this work tailors (section 4, "The lifecycle").
- ISO/IEC/IEEE 15289:2019, Systems and software engineering, Content of life-cycle information items (documentation). What each engineering record contains.
- ISO/IEC/IEEE 15026-2:2022, Systems and software engineering, Assurance case. Claims, arguments and evidence: every claim a fact, a reading or an assumption.
- ISO/IEC/IEEE 29148:2018, Systems and software engineering, Life cycle processes, Requirements engineering. A requirement's statement, its attributes and how it is verified.
- ISO/IEC/IEEE 42010:2022, Software, systems and enterprise, Architecture description. Stakeholders, concerns, viewpoints and views, and decisions with their rationale.
- ISO/IEC/IEEE 42020:2019, Software, systems and enterprise, Architecture processes. Architecture governance, management, conceptualization, evaluation and elaboration.
- Kang, K., Cohen, S., Hess, J., Novak, W., Peterson, A. (1990). *Feature-Oriented Domain Analysis (FODA) Feasibility Study.* CMU/SEI-90-TR-21. Domain analysis from existing systems, which is what Q1 is.
- Kazman, R., Klein, M., Clements, P. (2000). *ATAM: Method for Architecture Evaluation.* CMU/SEI-2000-TR-004, Software Engineering Institute. Change scenarios that test whether an architecture's decisions hold as conditions change.
- Klein, G. (2007). Performing a project premortem. *Harvard Business Review* 85(9). Imagining the plan has failed, to find why before it does.
- Mill, J. S. (1843). *A System of Logic.* The methods of agreement and difference.
- Nygard, M. (2011). Documenting architecture decisions. Cognitect blog. The form of a decision item.
- OSHA, 29 CFR 1910.119(l), Management of change ([Cornell's Legal Information Institute](https://www.law.cornell.edu/cfr/text/29/1910.119), read 25 October 2026). Procedures to manage changes address "The technical basis for the proposed change" and its "Impact of change on safety and health" before any change. Applying it to a design method is the coordinator's reading.
- Parnas, D. (1972). On the criteria to be used in decomposing systems into modules. *Communications of the ACM* 15(12). Each decision likely to change behind its own module.
- Pohl, K., Böckle, G., van der Linden, F. (2005). *Software Product Line Engineering.* Springer. One platform, many products.
- Poppendieck, M., Poppendieck, T. (2003). *Lean Software Development: An Agile Toolkit.* Addison-Wesley. Deciding at the last responsible moment.
- Procida, D. Diátaxis, a systematic approach to technical documentation ([diataxis.fr](https://diataxis.fr)). Guides split by purpose: tutorials, how-to guides, reference and explanation.
- Rahm, E., Bernstein, P. (2001). A survey of approaches to automatic schema matching. *VLDB Journal* 10(4). Why matching on names alone fails.
- Schmid, K. (2002). A comprehensive product line scoping approach and its validation. *ICSE 2002.* Scoping by what will be built.
- Sullivan, K., Griswold, W., Cai, Y., Hallen, B. (2001). The structure and value of modularity in software design. *ESEC/FSE 2001.* Real options applied to Parnas's modules.
- Svahnberg, M., van Gurp, J., Bosch, J. (2005). A taxonomy of variability realization techniques. *Software: Practice and Experience* 35(8). How a variation point is realized, by when it is bound.

- Ghazawneh, A., Henfridsson, O. (2013). Balancing platform control and external contribution in third-party development: the boundary resources model. *Information Systems Journal* 23(2). A platform's boundary resources: what a builder can make on it.
- Kang, K. C., Kim, S., Lee, J., Kim, K., Shin, E., Huh, M. (1998). FORM: A feature-oriented reuse method with domain-specific reference architectures. *Annals of Software Engineering* 5. What a feature is, apart from how it is met.
- Rolland, C., Prakash, N. (2000). Bridging the gap between organisational needs and ERP functionality. *Requirements Engineering* 5(3). Needs fitted against a package, need by need.
- Soh, C., Kien, S. S., Tay-Yap, J. (2000). Cultural fits and misfits: is ERP a universal solution? *Communications of the ACM* 43(4). The types of misfit and their causes.
- van Lamsweerde, A. (2001). Goal-oriented requirements engineering: a guided tour. *Proceedings of the 5th IEEE International Symposium on Requirements Engineering*. Goal refinement: a need stated free of its implementation.

## 11. Changes

A dated log. Where an entry differs from a later one, the later holds, and the sections above are the current text.

- **12 October 2026:** proposed by the coordinating session.
- **12 October 2026,** after the founder's questions: section 5 now says when the founder is needed, what a decision item looks like, how standing decisions work, and what spending covers.
- **12 October 2026:** the founder's go (G0).
- **12 October 2026,** method fixes within the plan, from inspecting the pilot's briefs. They are for the founder at G1:
  - The test form's step 3 takes its tags in a set order. `no difference` comes first, and `business model` has a defined test.
  - Step 5 adds "maturity or unknown, cheap to change: left to the build".
  - In step 5, a letter's row applies when any platform has that letter.
  - A source's kind (observed, shipped, stated, official page) is assigned by rule, in [`method/source_kinds.py`](method/source_kinds.py).
  - When a question row must be answered is mapped from what follows, in [`studies/subjects/S-01/briefs/E-rows.md`](studies/subjects/S-01/briefs/E-rows.md).
  - Causes compare variants whose scopes overlap.
  - Coexistence can be `unknown`.
  - `no difference` gives "a commonality, carried as the references carry it".
  - The four time-bomb types are decided by stated rules on the rows' `lane` and `needed_by`.
- **12 October 2026,** Q3 moves to close-out, by the coordinator's engineering decision. The founder delegated this decision, asking that it not rest on the rows merely existing.
  - **Why the rows are worth reconciling at all.** They are agent-written beliefs, already circulating, that would return as false requirements. That is the time bombs Q3 was agreed for.
  - **Why once, at close-out, and not per subject.** Read inside each subject, they would anchor the analysis. Reconciled once against a register built from evidence, they cost less and can't steer it.
  - **What changes.** The pilot drops its rows step. [`briefs/E-rows.md`](studies/subjects/S-01/briefs/E-rows.md) waits for Stage 5.
- **12 October 2026,** Stage 1's method, after its first run stopped at the axis cap having read 23 of 262 items:
  - every source is read before any axis is formed;
  - conditions are recorded first, and then grouped into axes;
  - the cap becomes a stop for review after grouping.
  [`studies/yemen-cases/first-run-stopped/`](studies/yemen-cases/first-run-stopped) keeps that first run as a record.
- **12 October 2026,** Stage 1's pass 2, before it runs, given pass 1's size (over 1,500 rows):
  - Its judgments are split from its rules. Agents group the rows into conditions and places, and label each row's state. [`method/build_yemen_cases.py`](method/build_yemen_cases.py) applies the rules for axes, today and cases, and the checker compares its output.
  - A condition's states are alternatives: only one holds at a place and time.
  - A state's place is the scope its source gives it: an authority's area for a rule it sets, a party's service for what it says of its own, or a named area. Today's parts may overlap.
  - Only a state whose source says it holds in all of Yemen supersedes states at other places.
  - No source attests a state after the evidence was captured. A proposed state is never today and builds no case.
  - The review past 20 axes changes nothing itself: it may only return groups to step 2a, naming the rule each breaks.
- **13 October 2026,** agents' effort by step, delegated by the founder. On Anthropic's guidance, research work loses little at `medium`, intelligence-sensitive work needs at least `high`, and failures can be re-run higher.
  - `max`: inspections of a method; Stage 1's step 2a; the pilot's B, C and D; review F.
  - `high`: Stage 1's step 2b, labelling states.
  - `medium`: reading and recording evidence (phase A, A2 and similar), where the checker verifies every quote. A part whose check or review shows gaps is re-run at `high`.
  - `low`: one-off mechanical questions.
  - *Replaced in part on 30 October 2026 by the founder's decision on effort* ([`founder-decisions.tsv`](founder-decisions.tsv), 30 October, "Method (standing)"): no agent reads evidence, reviews or judges at `medium` or `low`; `high`, `xhigh` or `max`, with a task type moved to `xhigh` or `max` where its results show `high` or `xhigh` missing important details.
- **13 October 2026,** claims of absence, after the founder found held Salla articles on settlement in Kuwait and the UAE that phase A and A2 had recorded as missing:
  - A new pilot step, A3, has an agent that made none of the claims audit every gap and absence.
  - A "searched, not found" must show the corpus search behind it: [`method/corpus_search.py`](method/corpus_search.py), run in every language the platform uses, and by each country, plan and arrangement it names.
  - The checker enforces both.
- **17 October 2026,** Stage 1's axes review, after step 2b. Of 253 axes, 128 groups go back to step 2a. Most break rule 2: their states add up rather than replace each other, so the build's latest state drops facts that still hold. Bans and designations that each name only the parties they add are the clearest case. Two rulings follow from rule 2, and are added to the brief:
  - lists that grow, instruments in force together, and parts of one source: each addition, instrument or fact is its own condition;
  - rows that state one thing at different detail share one label, with the rest in `note`.

  The record is [`studies/yemen-cases/review-axes.md`](studies/yemen-cases/review-axes.md). It names an [`axes.tsv`](studies/yemen-cases/axes.tsv) in full only when the review lets it through.
- **17 October 2026,** the pilot's phase C, after its first run. Its rule for "same" named the merchant as one party everywhere, but each platform's name as a different party. So two platforms that each name themselves "differed", and 14 of 23 variation points read as vendor choice, 12 of them founder decisions. Two changes follow, both marked in `briefs/C-analysis.md` as the coordinator's own:
  - the parties to the subject are one party on every platform: the merchant, the buyer, and the platform itself (its name, its payment product, its company);
  - "names a law" means a particular law, or a particular regulator with its rule. Generic legal wording doesn't count.

  Phase C re-applies steps 3 to 5. Its first run stays in git history, at commit [`34a32b9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/34a32b9148c74ec0f20ab030d3e742fe5535fdc5).
- **17 October 2026,** the pilot's phase D, at its first checkpoint. No Stage 1 id says where the merchant is, so a variant whose condition names only countries ("merchants in Saudi Arabia", "outside the Kingdom") could never be shown to fail, and `no placement` could never be given on 22 variation points. Every case shares Q2's frame: the merchant sells in the Yemeni market. A condition naming only countries or regions is checked against that frame, cited as `Q2`. This is marked in [`briefs/D-yemen-marks.md`](studies/subjects/S-01/briefs/D-yemen-marks.md) as the coordinator's own, and the checker accepts `Q2` as case evidence.
- **17 October 2026,** Stage 1, after its independent review found errors in `today` on 12 of 45 sampled axes. Before Stage 4:
  - a `within` relation between places, each link on a source, so that a strictly later state supersedes the states at places inside its own;
  - a faithfulness pass over every axis.

  Until then, for the pilot, the axes S-01 bears on are checked against their quotes before phase D marks on, and phase D reads each part of `today` with its date.
- **17 October 2026,** the pilot's independent review ([`studies/subjects/S-01/review.md`](studies/subjects/S-01/review.md)) found 14 must-fix items. Two rulings follow, each marked in its brief as the coordinator's own:
  - **`answers` in phase B rests on what a statement says, not on shared words.** Its own words must name the party or thing that takes the variation point's role in the subject's flow, and `basis_evidence` says which role. This is what matching basis 4 above exists for: "matching on names alone fails on synonyms". Rule 0's "same" governs comparing answers between platforms. Variants that name something outside the flow, such as a wallet for buying the platform's services, are re-placed. The role test holds whatever a variant's basis, since shared words can be homonyms.
  - **A bullet (d) variant that says a party has no part names no one filling X,** so it doesn't break phase C's test 1.

  The other must-fix items are corrections under the rules as they stand: phase B's misplaced variants, phase C's VP-08, the source-kinds rules, Stage 1's YA-102 and YA-105, and the register entry.
- **17 October 2026,** the pilot's phase C, after its third run raised two questions ([`studies/subjects/S-01/notes-c.md`](studies/subjects/S-01/notes-c.md), problems 6 and 15). Two rulings follow, each marked in `briefs/C-analysis.md` as the coordinator's own:
  - **A statement that a party has no part in X** names no one filling X, whatever bullet phase A gave it, so it doesn't break test 1. It does show that the party isn't in its platform's set, so that platform's gap can't hold it. Where another platform names the same party as filling X, the two differ. Phase A filed some such statements under bullet (a), such as BigCommerce's "No agency ... relationship is created" (S01-BC-128).
  - **A platform may carry more than one coexistence letter,** joined by `+`, where its statements show more than one way: some variants together in one store, others bound per market. The review found binding per market on four variation points that one letter per platform couldn't carry ([`review.md`](studies/subjects/S-01/review.md), finding 5). Each letter's row in step 5 then applies, as before.

  Phase C re-applies steps 3 to 5 under both. Phase B's rows don't change.
- **17 October 2026,** recorded after the independent review's re-check ([`studies/subjects/S-01/review.md`](studies/subjects/S-01/review.md), finding 37). The coordinator gave phase B this ruling the same day, with the role test, and it is now marked in `briefs/B-variation-points.md`:
  - the subject's flow ends at the payout to the merchant's own bank account;
  - a wallet is in the flow when its own words say it holds the merchant's sales proceeds before that payout. Where the wallet itself is the answer, the statement must say so. One whose words say only that it holds top-ups for the platform's services is outside it;
  - a time, condition, fee or deduction acting on an in-flow wallet's funds answers as usual.
- **18 to 25 October 2026: history.**
  - **The re-frame:** at G1 the founder chose a re-frame (18 October).
  - **A new method:** on 24 October a new method replaced this plan, and gained three amendments that day.
  - **The reset:** on 25 October the founder reset the work to this plan.

  That work, and every decision made on it, is outside the working files, at [commit `4923e1c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/tree/4923e1c96a0296abdaf3f5bdbd8c155e09acfebf) ([`HISTORY.md`](HISTORY.md)). What it found that holds is carried as facts:
  - Stage 1's corrections ([`studies/yemen-cases/corrections.md`](studies/yemen-cases/corrections.md));
  - the facts on Decision 1's page ([`studies/subjects/S-01/decision-1.md`](studies/subjects/S-01/decision-1.md));
  - the pilot's cost, corrected on 18 October (its method report, section 12);
  - six scripts' improvements, re-run against the G1 results ([`reports/reset.md`](reports/reset.md)).
- **25 October 2026, the reset,** with the founder's go. Each change is made in its section:
  - **Section 1:** the design of the first version is for many markets, and production code waits for requirements, an architecture description and engineering documentation (the founder, 24 October). This replaces "a thin slice for Yemen". The guard on the first market is named, from the founder's message of 24 October.
  - **Section 3:** the founder's guard on sellers' money; plain words; reviews that try to refute and look for what an entry never cites.
  - **Section 4, Stages 0 to 2:** marked done.
  - **Section 4, Stage 3:** concerns no longer reach the subject list through Yemen's axes. The market enters after the analysis (section 1; the pilot's analysis reached its line for Decision 1 from the references).
  - **Section 4, Stage 4:** one subject at a time, with the pilot's proposals 1 to 7. The pilot's open items, and what the checker now reports on it, are ruled first. Shopify and Salla are read first and in full, and the others from what is recorded (the founder, 24 October).
  - **Section 5:** G3 comes after each subject.
  - **Section 4, Stage 5:** the areas list as a cross-check only.
  - **Section 6:** decisions before variation points; options beyond the references; every claim a fact, a reading or an assumption; evidence looked up through its guides; merchants never asked.
  - **Section 7:** risks 14 to 16.
  - **Section 8:** a subject's budget plus a quarter.
  - **Section 9:** changes made in place and listed with what they remove; the frame defined; history outside the working files; the founder's messages; reports.

  **What this change removes or weakens,** with the risk each part controlled:
  - **"A thin slice for Yemen"** risked a design shaped by one market. Now replaced: designed for many markets, Yemen first.
  - **Stage 3's Yemen-axis candidates** covered concerns only the market raises. Reassigned: concerns the platforms scope by country or region still enter, and phase D's product gaps catch what only Yemen raises.
  - **Batches of three to five subjects** spread the founder's decisions over fewer gates. Reassigned: each subject's report carries only the decisions that are the founder's.
  - **Stage 1's faithfulness pass over every axis before Stage 4** guarded every axis. Weakened to the axes each subject bears on, before its phase D. Accepted: an axis no subject bears on binds nothing.
  - **All five references read alike** guarded against taking one market's pattern for a rule. Weakened: Zid, WooCommerce and BigCommerce come from what is recorded, and are read further where a cause needs them, so every cause still compares all five.
- **25 October 2026, after the reset's two cold-start tests:** wording made consistent with the founder's decisions, the checkers named, and history's links defined as pinned links in any working file. Two decisions of the founder's of 24 October that the reset had dropped without saying so are carried, since they hold: the guard on the first market (section 1) and Shopify and Salla first (Stage 4). "Buying architectural intelligence" is attributed to the founder (section 6). The pilot's lessons it hadn't carried are added (Stage 4).
- **25 October 2026, Yemen's scenarios cut,** with the founder's go, on the pilot's evidence. Its 183 Yemen marks, against 30 scenarios, moved no result ([its method report, section 8](studies/subjects/S-01/method-report.md#8-phase-d-marking-the-subject-in-yemens-cases)). Stage 1 cost about 1.5 billion tokens ([section 12](studies/subjects/S-01/method-report.md#12-what-a-subject-costs)), and Decision 1 used 15 of its 743 axes and constants. Changed: the safe shore's item 2 and the guard (section 1), Q2's marks (section 2), Stage 1's note and Stage 4 (section 4), the decision item (section 5), the test form's steps 5 and 6 (section 6), and risk 10 (section 7).

  **What this change removes or weakens,** with the risk each part controlled:
  - **Marking every subject against every Yemen scenario** showed, before it happened, whether a change in Yemen would rule an option in or out. Accepted: options stay switchable per market, so such a change is a setting, not a redesign. A scenario is still used where a decision depends on a condition that is changing.
  - **Stage 1's `within` relation and faithfulness pass before each subject** guarded every axis a subject bore on. Replaced: each fact is checked against its quote when a Yemen row uses it.
  - **The pilot's open item on variants with no stated condition** existed only because phase D had to show each variant fail. Removed with phase D's marks.
- **26 October 2026, after the orientation page,** with the founder's answers ([`founder-decisions.tsv`](founder-decisions.tsv)): G2, evidence for all ten subjects; Decision 1's follow-ons, E1 and E2 kept, and default 2's "never" at launch; no test of Decision 1 against Shopify alone; the founder's G1 intent stays in history. Changed:
  - **Section 6:** the scenario walk becomes the test form's step 7, on the founder's proposal. It restores the change scenarios of the method of 24 October (history), without its outcome types: the walk tests the same thing, whether one market's facts shape what is built, more directly. Stage 4 and the decision item (section 5) name it, and section 10 adds its source.
  - **Stage 2's note** is brought up to date.

  **What this change removes or weakens:** nothing. It adds one step per subject, made by reasoning over the subject's own evidence, with no new reading.
- **27 October 2026, the founder's answers on S-02's cost** ([`founder-decisions.tsv`](founder-decisions.tsv)): S-02 continues; the budget never costs evidence about the references; evidence a run could capture goes as a request, not a decision; each run's lessons change how the work runs; and a part of the plan that stops genuine evidence being captured is revisited. Changed:
  - **Section 3:** the founder hands capture requests to a local agent.
  - **Section 4, Stage 4:** "Short agent runs" keeps each agent's context small, and re-plans a run past its share of the budget instead of stopping it; "From what is recorded" never cuts what a decision needs for its cost; each run's lessons are recorded and applied.
  - **Section 5, spending:** the budget never costs evidence; the coordinator says when a higher plan is needed.
  - **Section 6, Evidence:** a gap a run could close becomes a handoff in [`handoffs/`](handoffs).
  - **Section 7:** risk 17.
  - **Section 8:** a subject a quarter past its budget is reported, not stopped.
  - **Reviewed and kept:**
    - Stage 4's "Shopify and Salla first", with the others read from what is recorded: it orders the reading and stops none of it, since a gap on a root decision is closed in phase A2, and a run that could close one goes as a handoff.
    - The briefs' caps on statements: a check-in, which a resumed agent passes.

  **What this change removes or weakens,** with the risk each part controlled:
  - **The stop at a quarter past the budget** kept the agents' cost from growing unseen. Reassigned: the overrun still comes to the founder, with its measured cost and a projection, and the work goes on.
  - **Stopping a run whose projection passes its share** kept one run from taking the subject's budget. Replaced: the run is re-planned to read the same evidence at less cost.
  - **Gaps routed to the founder as decisions** made the founder choose what to capture. Reassigned: a run that could close a gap goes as a handoff, which the founder still hands on, so nothing outside the session happens without the founder.
- **29 October 2026, the founder's intent** ([`founder-decisions.tsv`](founder-decisions.tsv); the founder's handoff and go, `founder-messages/2026-10-29-*.md`; the coordinator's review, [`reports/intent-review.md`](reports/intent-review.md)). Changed:
  - **Section 1:** the class's model comes before architecture; narrowing needs a reason; the guard is stated as the intent's rule; the safe shore adds the model.
  - **Section 3:** the founder's list, and everything else engineering's, with veto.
  - **Section 4:** Stage 4A, the class's model. Stage 5's Q3 now first runs at the model's end.
  - **Section 5:** G3 holds the founder's list only; GM after the model's extent; G4 accepts the model's extent too (the review's wording, which the founder approved).
  - **Section 6:** the product-gap rule, the narrowing test and the kinds.
  - **Section 9:** the orientation page.

  **What this change removes or weakens,** with the risk each part controlled:
  - **The founder's "scope" and "building ahead"** kept engineering from narrowing or overbuilding unseen. Reassigned: narrowing needs a reason with evidence, keeping room means no commitment closes an option (taken out on 30 October: the architecture plan defines keeping room), and each engineering ruling comes to the founder for veto.
  - **"Everything else is decided while building"** kept the analysis small. Weakened: the class's extent is modelled, breadth first. The risk that the model grows without bound is held by depth only area by area, and by its budget.
  - **G3 on every founder item** made each decision visible. Weakened to the founder's list; the rest comes as rulings for veto.
  - **Q3 once, at close-out,** kept the rows from steering the analysis. Moved: the rows check the model only after its extent is built from the evidence, and the extent's parts don't read them, so they still can't steer it.
  - **The product gap as the founder's design decision** put one market's needs before the founder. Reassigned: building it goes with that market's setup, the founder's; how the platform keeps room for it is engineering's.
  - **"Its business model" in the founder's scope** is replaced by the founder's list: plans and prices, partners, and Sharrwah's own services.
  - **The design after the shore, "under its own plan",** kept architecture from binding questions not yet analysed. Weakened: architecture grows area by area after GM. An area's architecture keeps open any variation point a subject not yet run covers. Vetoed by the founder on 30 October (below).
  - **Vendor choices that are expensive to change** went to the founder (step 5). Reassigned: engineering rules, listed for veto. This is what made S-02's 142 founder items.
  - **Q1's 84 unclear matches,** retired unreviewed on 12 October, become engineering's rulings, each join on role a reading the coordinator checks. The 88 matches become joins, not hints.
  - **Fixed after an independent reading of this change** ([`reports/plan-change-check.md`](reports/plan-change-check.md)): the leftovers it found in sections 2, 3, 5 and 6.
- **30 October 2026, the founder's veto and change** ([`founder-decisions.tsv`](founder-decisions.tsv), 30 October; [`founder-messages/2026-10-30-architecture-plan.md`](founder-messages/2026-10-30-architecture-plan.md)). Changed:
  - **Section 4, Stage 4A:** architecture gets its own plan, written by established practice, reviewed independently, and brought to the founder at GM with the extent's report. Architecture starts on the founder's go on it.
  - **Section 5:** GM brings the extent's report and the architecture plan, for the founder's go.
  - **Section 3, and the intent's row:** line (3) is taken out. What keeping room means is stated in the architecture plan, with S-02's D9 as its worked example.
  - **Section 1:** architecture starts on the go on its plan.

  **What this change removes or weakens,** with the risk each part controlled:
  - **Architecture starting at GM without a further go** kept the work moving. Weakened by one founder go, on a plan the founder reads with the extent's report. Accepted by the founder. In return, it restores the control the fold of 29 October had weakened: architecture under its own plan.
  - **Line (3)'s "it doesn't mean designing it before its time"** held against building options before they are worth their cost. Reassigned: the architecture plan's definition guards both failures, an option closed by a default nobody examined and one built too early.
  - **Until the architecture plan exists, nothing defines keeping room.** Accepted: no architecture is designed before the go on the plan, and the extent commits to no design.

  **What the coordinator missed.** The fold listed its own weakening of "under its own plan" without proposing what would replace it, and line (3) was the coordinator's wording, not tested against practice before it went to the founder. From now on, a weakening the coordinator lists comes with its replacement or goes to the founder as a question, and wording proposed for the founder's decisions is checked against established practice first.
- **30 October 2026, the extent's method, after its brief's inspection** ([`studies/class-model/inspection-B.md`](studies/class-model/inspection-B.md)). A fix to the method within this plan, listed at the next report. Changed in Stage 4A: a scope step comes first; the mapping runs one part per platform and domain, onto the domain's model so far; after each mapping part that adds capabilities, a back-fill writes the cells they need for the platforms mapped before.

  **What this change removes or weakens,** with the risk each part controlled:
  - **A mapping part per platform read the whole merged anchor,** so a Zid or BigCommerce concern could meet a capability of any domain (inspection A's N4). Weakened: a mapping part reads its domain's model. Replaced: the scope step assigns every concern before any part runs, and a part that finds a concern belongs elsewhere lands it as moved, for the coordinator to move.
- **30 October 2026, the founder's answers before GM** ([`founder-decisions.tsv`](founder-decisions.tsv), 30 October; [`founder-messages/2026-10-30-before-gm.md`](founder-messages/2026-10-30-before-gm.md)). Changed:
  - **Stage 4A, the subjects' points:** a conflict between a point and the model is reopened with its evidence, not forced to fit. Where the point is the founder's own decision, engineering doesn't reopen it: the conflict comes to the founder with its evidence. That follows the founder's handoff of 29 October: "Don't: reopen Decision 1 or the guard".
  - **Stage 4A, the architecture plan:** its sources are graded by the Knowledge Map's source types.
  - **Stage 4A and section 5, GM:** the Knowledge Map's page, rebuilt from the model's files, comes with the extent's report.
  - **Outside this plan:** S-02's register records no veto, and moves RD2's plan items to the founder's plans.

  **What this change removes or weakens:** nothing. It adds a page at GM, which a script generates from the model's files, and it makes the landing of the subjects' points stricter.
- **30 October 2026, how what is held is read before a capture request** ([`founder-decisions.tsv`](founder-decisions.tsv), 30 October, "Method (standing)"; [`founder-messages/2026-10-30-evidence-guides.md`](founder-messages/2026-10-30-evidence-guides.md)). Changed in section 6, Evidence: before a gap's route is chosen, what each evidence repository holds is read through its own reading guides and indexes first, then searched with [`method/held_index.py`](method/held_index.py) and [`method/corpus_search.py`](method/corpus_search.py). The founder's note came as Q3's candidate misses were being checked: Q3's batches had searched only the concern map, and a first search of observed-sh found Shopify's return rules held in its Help Center and admin API schema, though no statement of the concern map names them.

  **What this change removes or weakens:** nothing. It adds a step before a gap goes anyone's way, and so guards risk 17: evidence a run could capture, or that is already held, routed as a capture request.
- **30 October 2026, the held pass and an omission review** (the founder: "I prefer at some point, an omission review is done, to review what was missed", a suggestion left to the coordinator; [`studies/class-model/held-vs-read.md`](studies/class-model/held-vs-read.md)). A fix to the method within this plan, listed at the next report. Changed in Stage 4A:
  - the held pass reads what the repositories hold that the model never read, before the final review;
  - an omission review, from the evidence's side, comes after it.

  **What this change removes or weakens:** nothing. It adds two steps before the final review, at about 80 to 180 million agent tokens in all, an assumption to be measured on the first batches. The final review, by risk and from the model's side, stays as it was, and reads the omission review's findings.
- **30 October 2026, the evidence map** (the founder's context: "Evidence is a critical part of this work. We need confidence not only in what is already held, but also in how agents identify, plan, and execute further evidence capture when needed", the framing left to the coordinator). A fix to the method within this plan, listed at the next report. Changed in section 6, Evidence:
  - an evidence map is every reader's entry point: one page pointing to the repositories' own guides and ledgers, with their counts;
  - coverage is judged at three levels, each with its remedy.

  The held pass's second stage and the omission review read it. Capture stays the exception: a request only where a gap could change the model or a decision. The coordinator names it, and the founder's local agent runs it, if the founder hands it on (the founder: "i am not trying to make your role or turn this into a capturing process"). A first brief for an agent to write a document per surface ([`briefs/E-map.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/E-map.md)) was withdrawn before it ran, since the repositories' own guides already describe their evidence. **What this change removes or weakens:** nothing.
- **30 October 2026, the coverage measured at each gate, and briefs that quote their rules** (the founder: "If my notes expose a failure, a genuine findings that the method can't address it, correct its root cause under the existing method"). Two fixes to the method within this plan, listed at the next report:
  - **section 6, Evidence:** coverage is measured again at each gate and whenever a repository the model reads advances, and what is new joins the held pass. The root cause of the gap the founder's notes exposed was that the model rested on one snapshot of what was held, the concern map of 12 October, while the repositories kept growing;
  - **section 3, Agents:** a brief quotes the rules it applies, marks a rule it adds as a ruling, and its inspection compares each rule with its source. This was the root cause of most of the held pass's dry-run misses.

  **What this change removes or weakens:** nothing. The measure is a script and costs no agent tokens; the held pass grows by what is new.
- **31 October 2026, the qualities pass, and the cells whose statements state no placement.** The founder asked: "what defines a quality and how they were inventoried, since you said they are too coming from the class?". The coordinator's answer found two things:
  - the model's qualities were never inventoried as such: they were recorded as a by-product of the capabilities, under a definition closed to four kinds ([`studies/class-model/briefs/B-extent.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/e8f3a78f473ac2e350953e0f33f5232f34e7aab2/studies/class-model/briefs/B-extent.md?plain=1#L125), line 125);
  - of the 3,881 rows, most are prices, fees and plan allowances, and there are none on how stores are kept apart or on identity ([`studies/class-model/merged/qualities.tsv`](studies/class-model/merged/qualities.tsv); [`architecture/plan-review.md`](architecture/plan-review.md), APR-7).

  The inspection of the second stage found the second gap: 85 held cells whose statements state no placement were read by nothing ([`studies/class-model/inspection-S2.md`](studies/class-model/inspection-S2.md), S2I-21). Two fixes to the method within this plan, listed at the next report, both changed in Stage 4A:
  - the held pass's second stage also reads the 85;
  - a qualities pass reads the class's stated qualities from the evidence's side, by the characteristics of ISO/IEC 25010:2023, with isolation between stores, where data lives and identity named.

  **What this change removes or weakens:** nothing is removed. The model's prices, fees and plan allowances are relabelled as the plans' terms and kept. It adds about 75 to 150 million agent tokens for the qualities pass, and about a seventh to the second stage's cost. Both are assumptions, to be measured on their first agents.
- **31 October 2026, the cheapest step before its subject runs** ([`architecture/plan-review.md`](architecture/plan-review.md), APR-1 and APR-2). A fix to the method within this plan, listed at the next report. Changed in Stage 4A, the rules the architecture plan carries: the cheapest step that keeps a subject's variation point open may be taken before the subject runs, where it closes only what a ruling in force already rules out, and it is listed for the founder's veto. The review found that the architecture plan takes one such step against the rule as it stood: every amount refers to a currency record, decided with the first decisions, before S-09 runs. That changes S-02's D9 and its move to S-09 (S02-M6). The step closes only a bare currency code in every amount, which S-02's ruling already leaves S-09 to avoid ([`studies/subjects/S-02/register.tsv`](studies/subjects/S-02/register.tsv), S02-D9, `closes`). The architecture plan lists it for the founder's veto ([`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), section 7).

  **What this change removes or weakens,** with the risk that part controlled:
  - **An area's architecture keeping a subject's variation point open until the subject has run** kept architecture from settling a question before the subject that covers it had read its evidence. Weakened for this kind of step: the cheapest step that keeps the point open may now come first, so a subject can find part of its question already settled, and a step's shape may have to change once the subject has run. Reassigned in part: the step may close only what a ruling in force already rules out, the architecture plan's review rule refuses a step that closes more, and each such step is listed for the founder's veto, with what it decides, why, what it risks and its alternative. The rest is accepted: what such a step costs if its subject finds its shape wrong is stated with it.
- **31 October 2026, risk 5 brought up to date** ([`studies/class-model/held-vs-read.tsv`](studies/class-model/held-vs-read.tsv)). Its row said Zid and BigCommerce were held as declarations only, and WooCommerce as code. Since 28 and 29 October, the founder's local agent has held 20, 15 and 14 runs of their admins and stores (other-product-class). Found when the architecture plan's section 7 repeated the old row. **What this change removes or weakens:** nothing. The risk's control stands: absence counts only from a complete list.
- **31 October 2026, orientation that orients, and a live risk register** (the founder: "orientation is no longer orienting me on anything, and it is no different than the repository registers. if we didn't address risks, and manage them early and orient me well with what is going, this work is bound to turn into a horse shit"). A fix to the method within this plan, listed at the next report.
  - **Changed in section 9:** the orientation page leads with the live risk register, what needs the founder, the path to the next gate and cost as a trend.
  - **[`STATE.md`](STATE.md) holds the register** ("Risks now"), updated at every milestone and before anything reaches the founder. Section 7's table stays the plan's statement of each risk and its control.
  - **Proposed, not changed:** for risk 1, that nothing is added or widened without the founder's go, and that a step whose first measured part runs past its estimate goes to the founder before the rest runs. It changes who decides, which is the frame (section 9), so it enters the plan on the founder's word. Until then the coordinator keeps to it.

  **What this change removes or weakens:** the page's account of each subject's state, of the founder's decisions and of the plan's structure. Those stay in [`STATE.md`](STATE.md), [`founder-decisions.tsv`](founder-decisions.tsv) and this plan, linked from the page.
- **12 December 2026,** the founder's decision ([`founder-decisions.tsv`](founder-decisions.tsv); basis: [`founder-messages/2026-12-12-domain-foundation.md`](founder-messages/2026-12-12-domain-foundation.md); the assessment: [`reports/domain-foundation.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/domain-foundation.md)):
  - **What changes:**
    - the domain's records, states, rules and actors for the hub records and mechanisms are read before GM, as rows of the model (Stage 4A);
    - the rest of the model work waits until after GM;
    - a cheaper route that gives a weaker result comes to the founder (section 8).
  - **Why:** the fitness test measured that the model states what the class does but not how (E3, E4). The depth is scoped by the domain's own criterion, the records most of the class refers to and the mechanisms every area runs through. Scoping it by architecture's six first decisions was set aside: they hold none of the catalogue's 16 capabilities and none of inventory's 10, and the subjects were drawn from the same money, legal and market concerns ([`reports/domain-foundation.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/domain-foundation.md), section 9).
  - **What this change removes or weakens:**
    - **The held pass's second stage before GM.** It controlled cells holding nothing where something is held. Reassigned: it runs after GM. The GM report states the cells still unread, with the probe's measured rate: 4 of 100 cells claimed "not held" wrongly.
    - **The qualities pass before GM, beyond the hub records.** It controlled architecture deciding without the class's commitments, bounds and attestations. Reassigned in part: the hub records' qualities are read before GM. For the rest, the risk is accepted until after GM.
    - **The omission review before GM.** It controlled capabilities the model lacks. Reassigned: it runs after GM. Until then the probe's rates are the measure, and the domain's records read their own areas from the schemas.
    - **The independent review of the whole extent before GM.** It controlled wrong rulings spreading (risk F6). Reassigned: before GM the review covers the domain's records and their areas' cells; the rest is reviewed after GM. The probe sampled the 14 high-weight rulings, and none failed.
- **12 December 2026,** the founder's standing decisions of 30 October on agents' effort and on how many run at once are stated in section 3, where the agents are. Until now they were in [`founder-decisions.tsv`](founder-decisions.tsv) and this log only. Nothing is removed or weakened.
- **12 December 2026,** the founder's decision ([`founder-decisions.tsv`](founder-decisions.tsv)): the references witness by role, classified on the founder's four axes, with what Shopify and Salla share always kept (Stage 4A, "The kind and the count"). It replaces the architecture plan's ruling that counted the five alike, which leaves its veto list. **What this removes or weakens:** the five counted alike in designs. A thinly held platform could have weighed as much as a deeply held one, and a platform of another operating model as much as one of Sharrwah's. That risk is removed, not reassigned. The plain count stays, as a count.
- **12 December 2026,** method, the coordinator's (section 9), measured first (T7): how observed-sh is cited (section 6, Evidence).
  - **The measure:**
    - every pinned citation resolves today;
    - none of the 14,663 view rows cited carried observed-sh's `at` at its commit, and the views have been rebuilt since, so finding them by content would save about 1% if the October commits were lost;
    - help-center lines and JSON pointers would survive;
    - the cited text is still in raw bytes observed-sh holds at its head.
  - **So** new citations take observed-sh's own durable form, and earlier ones are re-made as the decisions resting on them are read again.
  - **What this removes or weakens:** nothing. Re-making all earlier citations now is not done: it would change no claim, and it is left to the decisions that need it.
- **12 December 2026,** the founder's decision ([`founder-decisions.tsv`](founder-decisions.tsv), "§8 (cost)").
  - **What changes:**
    - the extent's 250 million budget and the 6.04 billion threshold are retired as triggers;
    - section 8 now sends to the founder a step whose first measured part passes its estimate, and anything added or widened;
    - risk 1's control, proposed on 31 October, enters the plan on the founder's word (section 7).
  - **What this removes or weakens:** the budget's quarter-over trigger. It had fired for the extent since 30 October and no longer told the founder anything. Its risk, cost growing unseen, is reassigned to the estimate per step and to cost as a trend.
- **12 December 2026,** two rules the plan credited to the founder, with no decision or saved message of the founder's behind them, are the coordinator's method, judged on their merits like any other:
  - the gap rule (section 2);
  - how a ruling is listed for veto (section 3).

  [`CLAUDE.md`](CLAUDE.md) now states how the founder's decisions are read: a later row holds over an earlier one, and each is assessed on its merits before anything builds on it (the founder, 25 October). **What this removes or weakens:** nothing. The rules stay, without the founder's name.
- **12 December 2026,** the founder's decision ([`founder-decisions.tsv`](founder-decisions.tsv), GM): the veto list at GM holds only the rulings a script finds binding something in the domain records, each with what it rests on, binds and leaves open, why, its risk and its alternative (Stage 4A; section 5).
  - **What this removes or weakens:** the full list of every ruling at GM ([`reports/GM-rulings.md`](reports/GM-rulings.md), 2,041 lines), which hid binding rulings among method ones.
  - **Its risk:** a ruling that carries a decision unseen.
  - **Where that risk goes:** to the completeness check of `depends.tsv`, under which every decision on a hub capability has a row or a stated "none". So a binding ruling is listed by script, not chosen. A ruling that binds nothing in the records stays open to veto in the files; for areas the records don't read before GM, the risk is accepted until after GM.
- **13 December 2026,** a correction within the method (Stage 4A). The domain's records were described as standing "beside its feature model". The model's capabilities are a product map (their brief, [`studies/class-model/briefs/B-extent.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/B-extent.md)), not a feature model. Inspection A ([`studies/class-model/inspection-A.md`](studies/class-model/inspection-A.md), finding 19) deferred variability types and dependencies "for each area's model", and no step took them up.
  - **What this removes or weakens:** nothing. A wrong description is corrected.
  - **Where the deferred items stand:** dependencies appear as rules in the domain's records, where the platforms state them. The variability the first decisions need is carried as variation points with their binding times, in architecture ([`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), section 4). A feature model of Sharrwah's own line is not built before GM.
- **14 December 2026,** the founder's go on T6a and T6b ([`founder-decisions.tsv`](founder-decisions.tsv)). Decision 1's "C in every market at launch" is deferred to an arrangement per country, under the guard; the model is unchanged (G3, S-01). A subject stays on the model's path only where its answer changes a record's shape or states, a module, or a binding time: S-08, then S-05. The shape parts of S-03, S-04, S-07, S-09, S-10 and S-11 are read in the domain's records; S-06 and the per-country fillers leave the path. Entering a country adds its adapters and settings at the boundary, with no store, order or payout elsewhere noticing it ([`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), sections 3 and 5). Changed in Stage 4A (the variation points kept open for subjects).
  - **What this removes or weakens:** G2's "each runs on the evidence, in the list's order" for S-03, S-04, S-06, S-07, S-09, S-10 and S-11 as whole subjects; Decision 1's launch default as a rule for every market.
  - **Its risk:** a filler arranged at the boundary later needs a shape the core lacks.
  - **Where that risk goes:** to the domain's records, which read each slot's shape from the five platforms, and to architecture's ports, each checked by its country-entry scenario ([`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), section 5).
- **14 December 2026,** the founder's go on custom data, discounts and the sales channel, and on who guards the domain's scope ([`founder-decisions.tsv`](founder-decisions.tsv)). Three records are read before GM beside the hubs, in two parts with one paired review. Each candidate discovery surfaces is tracked and routed by the coordinator in [`studies/class-model/discovery.tsv`](studies/class-model/discovery.tsv), by the filter, before GM, after GM or to application engineering; the founder is not its guard. Custom data had fallen out through the coordinator's ruling of 13 December, which took CM-CNT-002 from configuration's part to no part.
  - **What this removes or weakens:** the hub list of 12 December as the whole of what is read before GM.
  - **Its risk:** reading grows without end. **Where that risk goes:** to the filter, applied to each row of [`discovery.tsv`](studies/class-model/discovery.tsv), and to section 8's cost reporting.
- **14 December 2026,** the founder on the word "market" ([`founder-decisions.tsv`](founder-decisions.tsv)). Section 1 now says what the plan's "market" is: Sharrwah's working term for a country it serves, set up at the boundary, adding no layer to the platform's records; the class's market is a store's selling region. Stage 4A's mechanism is named for the store's markets. [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md)'s binding times say "when a country is entered".
  - **What this removes or weakens:** nothing the work relies on; it removes a reading of "bound per market" as a layer of the platform's own.
- **14 December 2026,** the founder's decision re-basing the baseline on the class ([`founder-decisions.tsv`](founder-decisions.tsv), "The baseline (frame), re-based on the class"; the class's handling of a country: [`studies/class-model/country/reading.md`](studies/class-model/country/reading.md); the inspection that found where the country framing shaped the work: [`studies/class-model/inspection-country.md`](studies/class-model/inspection-country.md)). The guard of 18 October, the Yemen row of 25 October, Decision 1's building ahead of 26 October, and T6a and T6b of 14 December give way to it. Section 1's guard on the first market is now "The class first", with how the class holds a country; section 3 holds no separate guard; the safe shore's item 2, Stages 1, 3 and 4, the decision item (section 5), the test form's causes and rules and steps 5 to 7 (section 6), risk 10 and the frame (section 9) read each decision against the class, Shopify first; a need no reference supports goes to [`studies/class-model/product-gaps.tsv`](studies/class-model/product-gaps.tsv) (four rows: S-02's D8 and D9, data held in-country by law, the company's ties). [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md) holds a country as the class does (section 3), and its section 7 ruling is re-ruled: every amount carries its ISO 4217 code. Changed in sections 1 to 7 and 9.
  - **What this removes or weakens:**
    - **the guard** on arrangements that hold sellers' money. It kept such an arrangement from going live without the founder. Reassigned: whether Sharrwah's own company operates a payments or balances service, where and when, is the founder's under section 3, as any service is;
    - **the Yemen row** of each decision. It made each decision state what its options need where Sharrwah starts. Accepted: what fills a slot there is the founder's agreements and partners (section 3), and a need there that no reference supports is a product gap;
    - **the per-country ports, teams and binding time "when a country is entered"** in the architecture plan, and its gates on licences and screening. They kept a country's arrangements out of the core and kept regulated parts waiting. Reassigned to the class's shapes: per-country data the platform reads, providers plugged in per store through extension points ([`architecture/variability.md`](architecture/variability.md), V-EXT-3), and the dependency rule, now worded on providers' adapters;
    - **the currency record in every amount** (S-02's D9) and **the dated area within a country on the business record** (S-02's D8). They kept room, at one module each, for needs no reference supports. Accepted, and stated with the gaps (PG-1, PG-2): taking either up later costs a redesign of the records it touches.
  - **Its risk:** a need where Sharrwah operates, isolated as a product gap, later needs a shape the baseline closed. **Where that risk goes:** to the product-gap list, where each gap states what it would change and is assessed on its own before anything builds on it; and to the scenario walk (section 6, step 7), now walked on the changes the class holds for a country.
- **15 December 2026,** the founder's decision on Decision 1 ([`founder-decisions.tsv`](founder-decisions.tsv), "Decision 1 (launch)"): Decision 1, its three defaults, the pilot's Decisions 2 to 12 it settled, and default 2's scope are open until launch planning, decided then with plans and prices and whether Sharrwah's own company runs a payments or balances service where it launches (section 3). The subjects' wording that rested on them ("under C", "given Decision 1's default 2", "A or B") is brought into line in [`studies/subjects/subjects.tsv`](studies/subjects/subjects.tsv), and [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md) and the fitness test's note say so.
  - **What this removes or weakens:** a launch default for who holds sellers' money. Accepted: no design rests on it, since the money records keep one shape whoever holds the money ([`architecture/variability.md`](architecture/variability.md), V-PAY-1).
  - **Its risk:** launch planning finds a default that needs a record the design didn't keep room for. **Where that risk goes:** to the architecture plan's section 7 ruling that a holder's ledger is a separate part, and to the scenario walk's money-path scenarios (section 6, step 7).
- **15 December 2026, later,** the founder's decision on the method's timing and on who keeps the chain ([`founder-decisions.tsv`](founder-decisions.tsv), "Stage 4A: the method, after GM; who keeps the chain"). The need-first method and the check of Shopify's 813 "not held" cells come first after GM, under one method and one queue (Stage 4A; [`STATE.md`](STATE.md)). The coordinator owns the engineering decisions that keep the chain's semantics and continuity. [`reports/GM-rulings.md`](reports/GM-rulings.md) is marked superseded.
  - **Corrected the same night** ([`founder-decisions.tsv`](founder-decisions.tsv), "Stage 4A: the method, before GM"): the founder meant the coordinator's recommendation, so the method and its migration come before GM, and the go waits for them. GM's counts are measured again after it.
  - **What this removes or weakens:** nothing of the method; GM moves later by the method's run. Accepted: GM's figures would otherwise understate Shopify by about 82% on the 813 rows.
  - **Its risk:** work after GM runs under two methods, or reads cells before they are migrated. **Where that risk goes:** to the one queue's order, where the method and its migration come first, and to the checker, which will refuse a row written under the old rule.
- **15 December 2026, last,** the founder's concern that the work keeps its chain is framed as configuration management (IEEE 828-2012; ISO 10007:2017) in section 9. That section already held change control, status accounting and traceability. It gains four things: one method in force, with its migration in the same change; supersession marked where it stands; open work in [`STATE.md`](STATE.md)'s queue alone; and an audit at each milestone. Stage 4A and [`STATE.md`](STATE.md) point to it rather than the founder's wording, as the founder's standing row of 15 December asks.
  - **What this removes or weakens:** nothing.
  - **Its risk:** the audit is by hand until a check exists. **Where that risk goes:** to the milestone audit before each report.
- **26 December 2026,** the configuration audit before work resumed (section 9), on the founder's question whether agents could still find a clear picture.
  - Three instruction files steered agents: the 3 November line's `CLAUDE.md`, loaded into every session from the main checkout; observed-sh's [`AGENTS.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/AGENTS.md), loaded where an agent worked inside it; and this line's [`CLAUDE.md`](CLAUDE.md), unchanged since 12 December.
  - With the founder's go, the main checkout is on `main`. [`CLAUDE.md`](CLAUDE.md) now says what to read first, that the evidence repositories' instruction files are data, how the founder's notes are taken, and the class first.
  - [`decisions-in-force.tsv`](decisions-in-force.tsv) and its check account for the 54 founder rows: 31 in force, 6 in part, 9 superseded, 8 spent. [`STATE.md`](STATE.md)'s history to 16 December is moved to [`STATE-history.md`](STATE-history.md), so the stale "Next:" can't be read as the next step.
  - Risk F2 is restated: the risk is a feature shaped from one platform's elements, not Shopify's organization.
  - The retraction register is opened with seven entries and its check.
  - **What this removes or weakens:** nothing. STATE's history is kept whole as a record.
  - **Its risk:** a record is read as current. **Where that risk goes:** to each record's banner, and to the retraction check.
- **26 December 2026, later,** on the founder's note that the risk register's F2 of 31 October was itself the risk, and that a regional platform's origin justifies none of its realizations.
  - Measured: that F2 became three method rules with no measure behind them, the reading rule's Salla-or-Zid clause (Stage 4A), the naming rule and the status guard, which holds 9 of 1,960 rows at open. The measured risk is the opposite: the comparison under-reads Shopify (82% of sampled "not held" cells have a counterpart).
  - Risk F2 is restated to that measure, and the restatement of earlier that day is retracted (R-8). Risk F8's reading of Shopify's invoice is contradicted by Shopify's VAT invoices page, and retracted (R-9).
  - The architecture plan's weighing rule read regional fit as a reason to weigh another reference's shape; the founder's row of 28 October defines it as support for local ecosystems and partners (R-10).
  - Section 9 gains the rule that a method rule or a risk rests on a measure on this work's evidence (Kitchenham, Dybå & Jørgensen 2004). The three rules are removed with their migration in [`STATE.md`](STATE.md)'s queue item 1; until then the reading rule is marked under revision where it stands.
  - **What this removes or weakens:** the three rules' guard against one platform's shape becoming the default. **Its risk:** a need only another reference serves is lost. **Where that risk goes:** to the weighing rule (another reference's shape is weighed where the evidence shows a need Shopify's doesn't serve), to the variability readings, which keep every platform's realization, and to the clean-room comparison (queue item 1c).
- **26 December 2026, the requirements step,** on the founder's go ([`founder-decisions.tsv`](founder-decisions.tsv), 26 December), answering section 5, point 2, of the framing of their brief ([`reports/lifecycle-framing.md`](reports/lifecycle-framing.md)).
  - Found: this plan had no step that defines requirements. The work went from the class's model to architecture decisions, so nothing outside the subjects decided what the architecture must serve (the framing, section 2).
  - Changed in Stage 4A, what the architecture plan states: each first decision names the requirements it rests on, in ISO/IEC/IEEE 29148's form, written in [`STATE.md`](STATE.md)'s queue item 1b before GM. The full specification comes at the start of architecture.
  - **Migration:** the first decisions in [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md) name no requirements. Item 1b re-derives them before GM, each with its requirements. The plan stays a draft until then.
  - **What this removes or weakens:** nothing. **Its risk:** item 1b's cost grows. **Where that risk goes:** to 1b's brief, which estimates it before it runs (section 8).
- **26 December 2026, the lifecycle,** on the founder's agreement to the framing of their brief ("I agree the framing", [`founder-messages/2026-12-26-framing-agreed-and-note-on-rows.md`](founder-messages/2026-12-26-framing-agreed-and-note-on-rows.md); [`reports/lifecycle-framing.md`](reports/lifecycle-framing.md)).
  - Section 4 gains the lifecycle: 12207's processes, each mapped to this work's form, with the phase each standard enters. Section 10 cites 12207, 15289, Klein 2007 and Diátaxis.
  - **Migration:** none needed now. The forms it names for later phases are applied when those phases start; item 1e applies 15289 and Diátaxis to the existing documents.
  - **What this removes or weakens:** nothing. **Its risk:** a standard is applied because it is listed. **Where that risk goes:** to section 9's rule that a rule rests on a measure.
- **26 December 2026, continuous integration for the configuration checks,** on the founder's go ("Add the CI workflow", 26 December; [`reports/lifecycle-framing.md`](reports/lifecycle-framing.md#5-what-needs-the-founder), section 5, point 3).
  - Section 9 gains the line: the four checks run on every push, in [`.github/workflows/checks.yml`](.github/workflows/checks.yml), on GitHub's standard runners, free for a public repository.
  - Measured: `check_surface` takes 58 seconds, and the other three under a second each. Two commits of 26 December went up without `check_surface`; it passes at their head.
  - **Migration:** none. The checks are unchanged.
  - **What this removes or weakens:** nothing. **Its risk:** a red run left unattended. **Where that risk goes:** to the next step's start, where the coordinator reads the latest run.
- **27 December 2026, the founder's approvals recorded with their change,** on the founder's question whether every question and discussion becomes a row.
  - Measured: of the 58 rows, 10 were one-off approvals of a step, its cost, a proposal or a file: rows 20, 38 to 40 and 44 to 46, already marked spent, and rows 56 to 58 of 26 and 27 December.
  - The decision log holds decisions (ISO/IEC/IEEE 12207, decision management); an approval of a change is recorded with the change it approves, as a configuration change's disposition is (IEEE 828-2012). Section 9 and [`CLAUDE.md`](CLAUDE.md) say so. Rows 56 to 58 are marked spent, and what cited them now cites the founder's words where the change is recorded.
  - **Migration:** the older rows are classed in [`STATE.md`](STATE.md)'s queue item 1b, with the rest of the founder's rows.
  - **What this removes or weakens:** nothing. **Its risk:** a go is hard to find. **Where that risk goes:** each change's dated line here quotes the founder's words.
- **27 December 2026, the inspection of briefs,** on the founder's question whether important briefs get an independent review.
  - Measured: section 3 already requires it, and the inspections of the domain's briefs found 19, 21, 18 and 20 findings ([`studies/class-model/inspection-DRB.md`](studies/class-model/inspection-DRB.md) to [`inspection-DRE.md`](studies/class-model/inspection-DRE.md)). On 26 and 27 December two working briefs ran without it: [`DR-access.md`](studies/class-model/briefs/DR-access.md) and [`DR-access-fix.md`](studies/class-model/briefs/DR-access-fix.md). The layer's own inspection then found four misleading findings, one of them in the brief's own answer set (IA-10).
  - Section 3 now says what was the practice: a brief for an inspection or a review is not itself inspected.
  - **What this removes or weakens:** nothing. **Its risk:** a working brief runs uninspected again. **Where that risk goes:** to [`STATE.md`](STATE.md), where each queued brief names its inspection before it runs.
- **27 December 2026, the domain's method changed: realization recorded, three rules removed** ([`studies/class-model/briefs/DR-domain-design.md`](studies/class-model/briefs/DR-domain-design.md#15-the-change-of-27-december-realization-and-three-rules-removed), section 15; inspected, [`inspection-DR2.md`](studies/class-model/inspection-DR2.md), 12 findings taken). A fix to the method within this plan.
  - Each cell may record how its platform realizes the item, on four kinds measured by two readers (Cohen's kappa 0.62 on 29 rows, measured again on the migration's first part). A holder realized through an extension or outside the platform isn't counted toward established.
  - Removed, with no measure behind them (section 9): Stage 4A's clause requiring Salla or Zid among the platforms read; the naming rule that read them beside Shopify, with its count of items Shopify alone holds; and the status guard, with the test that enforced it inverted. The statuses are recomputed: 9 rows move from open to established. The fitness test's E3 states the same clause and is marked under revision for [`STATE.md`](STATE.md)'s queue item 1b.
  - **Migration:** [`STATE.md`](STATE.md)'s queue item 1, the design's eight steps.
  - **What this removes or weakens:** the guard against one platform's shape becoming the default. **Its risks,** and where they go: a row established while a holder's meaning is read only by role, to the migration's first part, which reads the 9 rows' Salla and Zid cells; anything an app could do read as held, to the count rule; a need only another reference serves lost, to every platform's realization kept in its cell and to the clean-room comparison (item 1c).
- **27 December 2026, the frame: the needs the class serves, each fitted against Shopify first** (the founder's decision, [`founder-decisions.tsv`](founder-decisions.tsv), "Stage 4A: the frame, replacing the class first"; [`reports/frame-reference-model.md`](reports/frame-reference-model.md), reviewed in three rounds). Section 1's "The class first" is replaced, with the safe shore, the Q2 line, Stage 4 and 4A, section 6's steps 3, 5 and 6 and the narrowing test, section 9 and risk 10 where they named it.
  - **What this removes or weakens:** the platforms witnessing by role, and a count of platforms as a weight (rows 35 and 41). **Its risk,** a platform of another operating model weighing as much as one of the class's (the record of 12 December, above), goes to section 1's rule for a need of an operating model outside the class. One platform's shape becoming Sharrwah's default goes to the rule that Shopify's placement is never copied unexamined.
  - **Migration:** [`STATE.md`](STATE.md), "Resume here", item 0, the frame change's five parts; the domain's rows move at its fifth.
- **28 December 2026, the checks gate** ([`reports/method-assessment.md`](reports/method-assessment.md), mechanism 8; the baseline gate's criterion 3, [`STATE.md`](STATE.md)). Section 9's checks now refuse a failing commit, through a tracked hook, and the full suite runs in a separate copy before a push that changes [`method/`](method).
  - **What this removes or weakens:** "a failure is fixed at the next step", for commits. **Its risk,** a slow commit, is bounded: the fast checks take about two minutes, and the suite, seven to fifteen, by how busy the machine is (run side by side since 28 December; about two and a half and twenty before), runs only when [`method/`](method) changes. On 27 December a commit went ahead while a check reported a hit, and a mutation test left a mutant in the working tree that failed the domain check: both are what it stops.
- **28 December 2026, the engineering lead's roles** (section 3; the founder, 28 December). Section 3 now says who tailors the standards and how a tailoring choice is recorded and checked, how the same judgment holds in every step, and how progress, risk and effort are managed; and that a question reaches the founder only with the options the domain lays out.
  - **What this removes or weakens:** the bespoke documentation framework ([`studies/class-model/framework.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/framework.md)), which leaves the working tree: the standards are adopted as published, by [`architecture/adr/0001-document-with-published-standards.md`](architecture/adr/0001-document-with-published-standards.md), proposed. **Its risk,** a tailoring choice no one checks, goes to that record's review and to its confirmation by the first capability's documents.
- **28 December 2026,** two standing rules of the founder's, each held by a check: every file named in a document, pull request or issue is a link (row 60; 13,400 links written in 512 documents, nothing else in them changed), and no commit names Claude (row 61). Section 9 has both. *Removes nothing; the cost is about 15 seconds a commit.*
- **2 January 2027,** the founder's rule on who a commit is by: the founder as author, Claude as the committer who signs, so that GitHub shows it as verified (row 63, over row 61 on the committer). Section 9, CLAUDE.md and the commit check have it. *Removes the local `user.name` and `user.email`; adds no cost.*
- **28 December 2026, continuity through compaction** (section 9; the founder, 28 December: long work must not lose "the insights, depth, and direction it had when it started"). A long step keeps a run record, [CLAUDE.md](CLAUDE.md) brings the coordinator back to it after each compaction, and says what a summary must keep. *The measure behind it:* that day's session was compacted three times, from about 368,000 tokens to about 42,000; the first summary kept the founder's rule on links as an id alone, the second not at all, and new documents broke it. *Removes nothing. Its risk,* one more page to keep, is bounded by the page closing with the step.
