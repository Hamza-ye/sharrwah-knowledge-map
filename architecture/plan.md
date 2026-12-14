# The architecture plan

**Status: a draft by the coordinating session, 30 October 2026, revised on 31 October with every finding of its review.** It comes to the founder at GM, with the class's model's extent and the Knowledge Map's page rebuilt from it. Architecture starts on the founder's go on this plan (`PLAN.md`, Stage 4A; `founder-decisions.tsv`, 30 October). Section 1 was drafted with the dry run of the model, so that the model records what architecture needs before its other domains run. The whole was finished on 31 October, once the held pass's first stage was in the model. It was reviewed by an agent that made none of it, and each finding was taken as the review's last section records (`architecture/plan-review.md`). On 14 December 2026 it was brought into line with the founder's decision re-basing the baseline on the class (`founder-decisions.tsv`, "The baseline (frame), re-based on the class"): section 3 holds a country as the class does, and section 7's first ruling is re-ruled (`PLAN.md`, section 11). Section 1's counts are measured again before GM, once the held pass's second stage, the qualities pass, the omission review and the final review have run.

## For the founder, on one page

**What this is.** How the architecture will be worked out once the class's model has its extent: what it needs to know, and from where; who decides, and how each decision is made, recorded and checked; what comes first; what "keeping room" means; and how the whole is evaluated. It decides two things of the architecture, and one reading of how sources are graded, each listed for your veto in section 7. The rest is how the work is done.

**What you decide:** your go on this plan, at GM. Nothing else in it is yours, except where an architecture decision touches your list: which markets, in what order and when, and which merchants Sharrwah goes after first; plans and prices; commercial agreements and partners; the company, its legal structure and licences, and whether Sharrwah holds funds; spending; and whether Sharrwah's own company runs a service in the merchant's business, where and when: a payments or balances service as any other, with no separate guard (your decision of 14 December). Which money path a store uses is the store's, among the services open in its country (the same decision). Such a decision comes to you with its evidence, its options and a recommendation. Every other decision is engineering's, and each is listed for your veto at the next report.

**What this plan decides, for your veto** (section 7):
- every amount of money carries its currency as an ISO 4217 code, as all five references do, decided now. It replaces this plan's earlier ruling that every amount points to an entry in one table of currencies, whose only need (two currency areas under one code) no reference supports, and which is now a product gap assessed on its own (your decision of 14 December);
- each part of the platform owns its records, and the others reach them only through it;

**What happens on your go,** in this order:
1. The quality scenarios and the scale bands are written (section 5), and the model's capabilities are grouped into candidate parts (section 3). They come to you in a first short report, before any decision builds on them: the bands stand in for your scale numbers, so you can correct them.
2. The six decisions that cut across every area (section 3). Each keeps open what a subject not yet run will decide.
3. Then the parts, in the order section 3 sets, each after the subjects it waits for, beside the subjects still to run.
4. The whole is evaluated after step 2, and after each group of parts (section 5).

**What it costs.** Each step has a budget, set before it starts from measured cost, and recorded in `STATE.md`. Past a quarter over it, the cost comes to you with a projection, and the work goes on, re-planned to cost less (`PLAN.md`, section 8).

**What you'll see:** at each report:
- each decision made, in plain words, for your veto: what it decides, why, what it risks and its alternative;
- the options kept open, with their cost;
- the evaluation's findings;
- any decision on your list, with its evidence, its options and a recommendation, or defer;
- the cost against the budget.

A veto reverses a decision as section 2 says.

## Words used below

- **variation point:** a place in the design where stores, countries or plans can differ;
- **binding time:** when that difference is set: at build; by data the platform holds per country and reads for the store's country (a platform-run service's country list, the contracting company's table, a country's onboarding requirements: section 3, "A country, as the class holds it"); or by a store's setting, its selling regions (the class's markets) among them. "Market" in this plan is Sharrwah's word for a country it serves (`PLAN.md`, section 1);
- **indirection:** a reference that lets what it points to change without changing the records that use it;
- **utility tree:** your qualities in your order, each broken into tests with a measure;
- **sensitivity point:** a design choice that a quality depends on;
- **trade-off:** a choice that helps one quality and costs another;
- **attribute-driven design:** designing step by step, each step settling the decisions that the highest-ranked qualities depend on.

## 1. What architecture needs to know, and where each part comes from

Each source is graded by the Knowledge Map's source types, with what each can't tell (`studies/class-model/seed/km-source-types.tsv`; the founder, 30 October). The grade goes with the source, not the platform: a Zid help page is a platform's declaration, and WooCommerce's release is shipped code.

Each citation's type follows section 6's kind (`PLAN.md`, section 6), which `method/source_kinds.py` assigns by rule: observed is OBS, shipped is SHIP, and stated and official page are DECL. Where the two schemes sort a source differently, the Knowledge Map's sort holds, and section 6's kind is kept beside it, so that like is still compared with like:
- an API's published schema is DECL, though section 6 calls it shipped;
- a list or menu the admin served in a recorded session is SHIP, though section 6 calls it observed.

The model records no type: each design grades the citations it uses.

Each type's limits, in the Knowledge Map's own words:

| Type | What it can't tell | Its grading |
| --- | --- | --- |
| DECL | Whether it behaves that way, or why it exists | Authoritative on intent; check against OBS, because declarations disagree with what is served (sa.readme) |
| SHIP | What the server allows for a given store, plan or role | Strong for existence, weak for availability |
| OBS | Whether it generalises to other stores, plans or regions | Strongest for behaviour; always cite the instrument it was seen with (sh.instruments) |
| ECO | The platform's intent | Weak one by one, strong in aggregate |
| OSS | Product completeness, or what SaaS merchants actually get | Strong for internals; check the fit with the product class |
| STD | Product behaviour | Normative wherever it is adopted |
| LAW | How platforms implement it (Salla shows one implementation for its market) | Normative; cite the instrument and its date |
| PROV | The platform's own behaviour | Authoritative for the provider; changes often |
| LIT | Facts about this product | Strong for method; a vendor blog is one company's account |
| EXP | The reference product | Strongest for engineering questions |
| DEC | Nothing about the world: a decision is not evidence | Recorded with date and rationale (an ADR) |

What each part of architecture's knowledge comes from. The last column says only what a row adds to its types' limits above:

| What architecture needs | Where it comes from | Source types | What it can't tell, beyond its types' limits |
| --- | --- | --- | --- |
| What the class establishes: each capability, where each platform puts it, how many establish it, its kind | The class's model (`studies/class-model/`) | DECL, SHIP, OBS, as each cited statement's kind | What a platform doesn't publish |
| The class's data and events: the objects, webhook topics and access scopes each capability shows | The model's evidence: the `boundary` statements of each capability's concerns, derived per capability at the merge (`studies/class-model/merged/interfaces.tsv`) | SHIP, DECL | What the server does with them; a platform's internal model |
| What varies, by store, plan and the store's country | The subjects' registers (S-01, S-02, and each later one); the model's `decides` statements and scopes; the domain's records, read for the variation points that cut across each hub, with each platform's variant, whether a store can differ there, where it binds and how it is realised (`architecture/variability.md`) | DECL, SHIP, OBS, as each cited statement's kind. A register's causes are readings, and its rulings engineering's: neither is evidence | What a country none of the references serves would need: a product gap, assessed on its own (`studies/class-model/product-gaps.tsv`) |
| Which providers, partners and laws apply to a store in its country | The model's slot fillers: a platform's statement naming a provider or a law (DECL, SHIP, OBS). Each subject's evidence. Providers' and regulators' own documents (PROV, LAW) | DECL, SHIP, OBS; PROV, LAW | Which country a filler serves, unless its statement's scope names one |
| What merchants add through apps and partners | The app and theme stores' listings the model cites, read where a slot's design needs them | ECO | The platform's intent; weak one by one, strong in aggregate |
| The qualities the class states: its commitments, bounds, attestations, and how data is kept | The qualities pass (`PLAN.md`, Stage 4A, "The qualities pass"), each quality quoted at its commit, on the capability it bears on | DECL, SHIP | Real performance; Sharrwah's own numbers |
| What Sharrwah has decided, and the quality order | `founder-decisions.tsv` | DEC | Nothing beyond its type's |
| Scale | The founder, later. Until then, engineering's stated bands | DEC; an assumption, marked as one | What load will really come |
| How comparable systems are built | Open-source commerce systems, standards, engineering writing, read for each decision that needs them | OSS, STD, LIT | Nothing beyond their types' |
| How one of the five built itself | Shopify's own engineering talks, posts and repositories, held in `evidence/shopify-engineering/` (E001 to E040, captured 10 October 2026): payments beside the rest of the platform, pods, Packwerk, Functions, payment apps and the provider contract | LIT, OSS | Whether the design still stands: the detailed write-ups of its internal payment architecture date from 2019 to 2022. Why another of the five built otherwise. What it costs to run |
| Whether a design works on Sharrwah's stack, at what cost | Spikes (section 2) | EXP | Nothing beyond its type's |

**Left out:**
- **Practitioners (PRAC):** merchants are never asked (`founder-decisions.tsv`, 24 October). Agencies and former platform engineers aren't planned. Where documents can't settle a decision, a request to reach one may come to you, since contacting them, and paying for advice, are yours (`PLAN.md`, section 3);
- **capture indexes (IDX):** how evidence is found, never what is cited (below);
- **REF:** the Knowledge Map's file names Zid, BigCommerce and WooCommerce as further references: one more vote, read at declaration level. Here they are three of the five references, which the model counts alike (`PLAN.md`, Stage 4A), so their sources are graded by type, as Shopify's and Salla's are. REF is kept for a platform beyond the five, such as Adobe Commerce, read only where a decision needs one more comparison. This reading of the file is engineering's, listed for your veto (section 7).

**Where a decision needs more than the model holds,** its design reads the evidence through the evidence map and each repository's own guides and indexes first, then searches (`PLAN.md`, section 6; your decision of 30 October). What isn't held goes as a capture request in `handoffs/`, not to you (your decision of 27 October).

**What the model must record for this.** Its brief records the capabilities, cells, qualities and slot fillers. Each capability's data, events and deciding statements are derived by the merge in two grades (the dry run's review, S15; `studies/class-model/review-dry-run-rulings.md`, convention 10):
- **exact:** the `boundary` and `decides` statements its cells cite;
- **by landing:** the other statements of the concerns landed in it. This attribution is coarse: a coarse concern's statements go to its landing capability, though some belong to its children.

Each design refines the coarse grade as it reads its capabilities in depth. No part writes more, so the extent's cost doesn't grow for it, and what is coarse is said plainly.

As merged at `d9524f74`, what is missing is a gap, not a derivation (the dry run's review, S15):
- 572 of the 1,215 cells that hold statements have no data or events of their own platform, and 260 nothing that decides them; 74 of the 367 capabilities have no data or events from any platform. A design that needs them reads the evidence for them, through the evidence map (`PLAN.md`, section 6);
- the exact grade is incomplete too: a part cites a sample of a family of topics or scopes, and the rest goes by landing to the parent, or nowhere;
- a held-pass entry is `boundary` or `decides` by its structure, not by what it says;
- **qualities:** the model holds few today. Of its 3,881 quality rows, 3,297 are Shopify's and 2,609 come from one structure, Shopify's pricing pages; about 2,490 are prices, fees, rates or trials (a reading, by a pattern on the label). So they are mostly prices and plan allowances (`architecture/plan-review.md`, APR-7). Of what the first decisions need, little is held: uptime from Shopify, Salla and BigCommerce; where data lives from Shopify and BigCommerce; card-data certification from Shopify, WooCommerce's payments service and BigCommerce. Salla holds nothing on where data lives or on card data, and Zid nothing on uptime or on card data. The plan therefore relies on the qualities pass (`PLAN.md`, Stage 4A, "The qualities pass"), which the coordinator added on 31 October. It reads the class's stated qualities from the evidence's side, before the omission review. A quality there is a commitment, a bound, an attestation, or how data is kept, by the characteristics of ISO/IEC 25010:2023, with isolation between stores, where data lives and identity named. Prices, fees and plan allowances are relabelled as the plans' terms, and kept. Architecture reads its row on qualities, above, from that pass. The first decisions read the evidence for what it still doesn't hold, and say so;
- **slot fillers** carry no country. A filler's country is its statement's scope, where one is stated. Which providers a platform offers for a country is data the platform holds, and which a store connects is the store's (section 3, "A country, as the class holds it"); who Sharrwah partners with is the founder's (`PLAN.md`, section 3);
- **scopes** are the statements' own words, untyped. A design that needs a country's, a plan's or a store's scope (configuration, item 6, and the test of `reports/intent-review.md`, section 14) types them as it reads them.

The held pass's second stage, the qualities pass, the omission review and the final review may close some of these before GM; the counts are measured again then.

## 2. Who decides, and how each decision is made, recorded and checked

- **Who decides:** engineering, by the founder's intent. A decision that touches the founder's list goes to the founder. Every other decision is listed for the founder's veto; this plan's own are in section 7.
- **How a decision is made:** by its drivers, as attribute-driven design does it (Cervantes & Kazman 2016; its five kinds of driver are a reading of that book):
  - its design purpose: one platform for many markets, with the first version's build planned at the shore on the architecture written by then (`PLAN.md`, section 1);
  - the capabilities it serves, from the model (the design's primary functionality);
  - the quality scenarios it must meet (section 5);
  - the architectural concerns it settles: the six first decisions (section 3) are such concerns;
  - its constraints: the law where a source names it for the store's country, as the class keys such a rule (`PLAN.md`, section 6, step 3); the subjects' rulings, which a design may rule again on evidence, listed for your veto; and your decisions in force, which engineering doesn't reopen: which money path a store uses is the store's, among the services open in its country, and whether Sharrwah's own company operates a payments or balances service, where and when, is yours (14 December); Decision 1 (25 October), with its three defaults, and default 2's scope (26 October), as worded: they are business choices about launch, read with your decision of 14 December, and they change no record's shape (`architecture/variability.md`, V-PAY-1); and RD2's plan items, which are yours. That an order's payment record is the same whoever holds the money, with a holder's ledger a separate part, is the class's shape (`architecture/variability.md`, V-PAY-1, its reading), not a constraint of yours.

  The options come from the references first. Where their shapes differ, the decision weighs which is better and says why (`PLAN.md`, Stage 4A). Then come established designs and standards.
- **How it is recorded:** one record per decision, in `architecture/records/`, in the form of an architecture decision record (Nygard 2011), with:
  - its context and drivers;
  - the options and the evidence for each;
  - the decision and why;
  - what it keeps open, what it closes, and what would reopen it;
  - its status: proposed, accepted on its review, vetoed, or superseded by a later record, which it names. An accepted record is never edited: a change is a new record that supersedes it (Nygard 2011);
  - what it builds on: the records, rulings and capabilities it rests on, the capabilities at the model's commit.
- **The description:** the architecture description names its stakeholders and their concerns (ISO/IEC/IEEE 42010:2022): you (your list and your quality order), engineering, the teams who make Sharrwah's agreements and partners in each country (your list), the developers of apps and providers, and the build that validates against it. Each view answers named concerns:
  - parts: each part, the capabilities and areas it holds, and what it hides;
  - records: which part owns each record, and how the others reach it (Evans 2003, the context map);
  - variation: each variation point, its variants and its binding time (Pohl, Böckle & van der Linden 2005);
  - where data lives: per store, its home region, once S-08 has run;
  - slots and events: how apps, providers and couriers plug in, from the model's data and events.

  The records sit beside the views, and each view names the records it rests on. The description is enough for the first version's build when each capability that version needs sits in a part, each first decision is accepted, and each option kept open has its check. The build's requirements and engineering documentation are planned with it, at the shore (`PLAN.md`, section 1).
- **How it is checked:**
  - an agent that made none of it reviews each record against its evidence before anything builds on it;
  - every option kept open has its check (section 4);
  - the whole is evaluated after the first decisions, and after each group of parts (section 5).
- **How a decision is reversed:**
  - your veto: the record is marked vetoed. Engineering takes its alternative, or the one you name; each record that builds on it is listed and ruled again on its evidence, and the list comes with the next report;
  - a subject's result: a record that conflicts with a subject's ruling is reopened with the subject's evidence, not forced to fit, and ruled again for your veto. A conflict with your own decision comes to you (`PLAN.md`, Stage 4A, for the subjects' points);
  - a change in the model: when a capability a record cites changes, the records that cite it are listed and checked again (`PLAN.md`, section 7, risk 7).
- **Spikes,** for the questions the model raises (your decision of 29 October: architecture grows "with spikes for the questions the model raises"). Engineering decides a spike, for a question a record needs answered, from the budget of the step that record belongs to. Its result is cited, as EXP, in the record it serves. A spike is throwaway code: production code waits (section 6).

## 3. What comes first

**The model's areas aren't architecture's parts.** The 41 areas, 36 of which hold capabilities, index what the class does (`studies/class-model/seed/km-areas.tsv`). Architecture's parts are cut by what changes together and by what data they own: each decision likely to change sits behind its own module (Parnas 1972), and each part owns its model and its language (Evans 2003, bounded contexts). That each part owns its records is a decision of this plan, listed for your veto (section 7).
- So once the model has its extent, the coordinator groups its capabilities into candidate parts. A decision likely to change gets a module of its own first, even where several parts use it, as the rules keyed on the store's country do (S-02's E2; Parnas). Then the capabilities that share and change the same records form a part (Evans). Each part records which capabilities and areas it holds, and what it hides. An agent that made none of it reviews the grouping against the model before any decision builds on it.

**The decisions that cut across every area come first,** as attribute-driven design's first iteration settles the overall structure for a new system:
1. how stores are kept apart, and where their data lives;
2. identity and permissions: staff, customers, apps and partners;
3. money records and currency: how every amount names its currency, by its ISO 4217 code as all five do (DRF-PAY-50, DRF-PAY-51; section 7's first decision);
4. the store's country and its markets: the store's country on its business entity (S-02's D1), the rules keyed on it, read through one entry point without an area within the country (S-02's E2; D8 is a product gap), and the store's own selling regions (S-02's E1; `architecture/variability.md`, V-MKS-1, V-MKS-2);
5. events and extension points: how apps and providers plug into the class's slots;
6. configuration: how a setting is held for a store, varied by its selling regions or channels and limited per plan, beside the platform's own per-country data, such as a feature's countries (`architecture/variability.md`, V-CFG-1, V-CFG-3; S-02's D6; plans and prices are the founder's).

Each first decision keeps open what a subject not yet run will decide in the model, where its answer would change a record's shape or states, whether a module exists, or a binding time (the filter, the founder's of 14 December; `studies/subjects/subjects.tsv` gives each subject's question; which subjects each decision meets is a reading of those questions). What the store's country decides is held as the class holds it, as data the platform reads (below, "A country, as the class holds it"):

| First decision | Subjects it meets | What the subject still decides in the model, kept open until it runs | What the store's country keys, as the class holds it |
| --- | --- | --- | --- |
| 1. How stores are kept apart, and where their data lives | S-08 | where each store's data is placed and processed, bound when the store is created | the store's home region, a value per store: BigCommerce's `infrastructure_region` (`studies/class-model/domain/references.tsv`), Shopify's default by the merchant's location (`SH-C-181/where/SH-S-0638`). Data held in a country by its law has no class support: a product gap (`studies/class-model/product-gaps.tsv`, PG-3) |
| 2. Identity and permissions | S-07 | nothing: the verification record and its states are read in the domain's records (DR-STO-1, and the store's run) | the onboarding requirements set for the store's country, inside the platform's own verification (Shopify Payments' requirements per country; Salla's `merchants_saudi_kyc`; WooPayments' onboarding steps per location: `studies/class-model/country/reading.md`, section 2), and the short list of countries refused (section 3 of the reading) |
| 3. Money records and currency | S-04, S-05, S-09, S-11 | the invoice record and its submission states, as tax authorities require (S-05). The payment and charge records are read in the domain's records; every amount carries its ISO 4217 code (section 7) | each platform-run payments service's list of the countries it is open to (Shopify Payments' 41 country pages, BigCommerce Payments' 2, Zid Pay's 2, WooPayments' 39: the reading, "What all five share"); the tax services offered by the store's location (Shopify: the reading, section 2); the currencies are the store's settings, which a change of country left as they were on four platforms (the reading, "What all five share"; V-PAY-5) |
| 4. The store's country and its markets | S-03, S-07 | nothing: the business entity on the store and the order is read in the domain's records | the contracting company, a table by region: Shopify's three rows by the billing address's region, BigCommerce's five by the merchant's country of residence (the reading, section 2; DRF-STO-9). Who the companies are is yours |
| 5. Events and extension points | S-04, S-10 | nothing: the provider's and the courier's ports, and what happens when one fails, are read in the domain's records (DR-EXT-2; the order's ORD-B) | which outside providers are offered for the store's country (DRR-EXT-6; WooCommerce's suggested providers per business location: the reading, section 2); which a store connects is the store's, through the extension points (V-EXT-3) |
| 6. Configuration | S-11 | nothing: plans and their limits as configuration are read in the domain's records (DR-CFG-2) | a feature's countries and plans (V-CFG-3; Salla's `countries` on its feature entries: the reading, section 4); the platform's plan price and billing currency by the business's country (Shopify: the reading, section 2). Plans and prices are yours |

**A country, as the class holds it** (the founder, 14 December; `studies/class-model/country/reading.md`; every fact below is a row of `studies/class-model/country/evidence.tsv`, cited by its line, L<n>). *A reading,* from the reading's last section: in the class a country is a key into lists and per-country data, read by the platform's services. It becomes a record only where a legal or financial presence is held, and a flow only where verification or onboarding is held. No row shows a country adding or removing a field of the store record or of the buyer's address. What the class holds:
- **The store's country, on its business entity.** All five hold one country of the store's own, as one value or setting on a store whose record keeps one shape in every country. Shopify holds it on a business entity, a record of its own, of which a store may have several, "establishing legal presence in multiple countries" (`evidence.tsv` L5, L6, L13). Changing it "creates a new business entity", once every financial service is deactivated (L10, L11); Zid asks for the wallet to be zeroed first (L91; DRR-CFG-3).
- **Each platform-run service's list of the countries it is open to,** as data: Shopify Payments, Capital, Tax and Managed Markets each with their own list (L26, L36, L25, L37), BigCommerce Payments (L62), Zid Pay (L96), WooPayments (L111). A list is sometimes gated with the plan: in the UAE, Shopify Payments opened to Advanced after Plus (L32). A service opening in a country is announced as a change to its list (L33 to L35).
- **The contracting company, as a table by region:** Shopify's three rows by the billing address (L9), BigCommerce's five by the merchant's country of residence (L60).
- **Onboarding requirements that differ by country,** as flows: Shopify Payments' requirements per country, China's WorldFirst account (L12, L28, L29); Salla's documents chosen by the store's country and its `merchants_saudi_kyc` workflow (L71, L73); WooPayments' onboarding steps per business location (L114).
- **A short list of countries refused:** Shopify's unsupported countries and regions, kept out of sign-up (L40 to L42); BigCommerce's sanctions clause (L70).

**What it means for the design** (engineering's, for your veto):
- **The store's country is a field of the business entity,** and every rule keyed on it reads it through one entry point (first decision 4). Changing it adds a new entity rather than editing one, as S-02's D2 already rules and as Shopify does.
- **What a country decides is data the platform reads,** not a part per country: service country lists (with the plan where one gates it), the contracting company's table, the onboarding requirements, the refused list. A capability offered only in some countries, a payments service for example, is opened by adding the country to its list, and the rest of the platform doesn't wait for it. Each part is designed once, for stores in any country, and no part is researched or reviewed country by country before it is built.
- **Providers plug in per store, through the platform's extension points,** not as a country's adapter: each store turns its payment service, its gateways and its offline methods on or off, within what its plan and its country allow (V-PAY-1: DRT-EXT-1, DRR-EXT-6), through the provider's contract (DR-EXT-2) and the points where the platform calls an app (V-EXT-3). Verification is the platform's own record, with the requirements for each country inside it (DRR-STO-1; DR-STO-1), not an outside slot each country fills.
- **The established practice behind it:** what is likely to change is hidden behind its own module (Parnas 1972); a provider's adapter sits behind a port the platform defines (Cockburn 2005, ports and adapters); per-country values are data bound by the platform, not a release (section 4).
- **Its check:** one automated dependency rule, from the first code: no core module depends on a provider's adapter, as Shopify enforces boundaries between its own components (its engineering writing, section 1). Before code exists, nothing is checked per part for countries.
- **What follows for the subjects:** by the filter, only where a subject's answer changes a record's shape or states, a module, or a binding time does it stay on the model's path: S-08 (each store's home region), then S-05 (the invoice record and its submission states). The rest of a subject is per-country data or a store's choice, as above. Licences are yours (`PLAN.md`, section 3), and no class row holds one (`studies/class-model/inspection-country.md`, "How the class models a country"): S-06 shapes no part.

**Then the parts,** in the order of their dependencies, the coordinator's own rule: those whose data the others refer to come first. A part waits only for a subject whose answer would change a record's shape or states, a module, or a binding time (the filter). The order is set when the candidate parts are known, and it comes to you in the first report. By the model's areas:
- taxes and invoicing (TAX) after S-05;
- where data is stored and processed (CM-TRU-014), and hosting (CM-OPS-003), after S-08.

The shapes of payments (PAY), shipping and delivery (SHP) and the platform's plans and billing (PLN) are read in the domain's records (DR-EXT-2, the order's ORD-B, DR-CFG-2), so those parts wait for no subject. Licences and screening gate no part: no class row holds a licence, and the class holds screening as a condition of the platform's terms and a list of countries refused (DRR-STO-10; the reading, section 3). Onboarding (ONB) and trust (TRU) read verification from the domain's records (DRR-STO-1; DR-STO-1).

The contracting company is a table by region, as the class holds it (above), a value the store's business entity keys, not a variation point binding every area that holds a contract. Who the companies are is yours (the company), so the design keeps the table and decides nothing of who is in it. The currency on every amount is its ISO 4217 code (section 7).

## 4. What keeping room means

The founder took line (3) out of the intent on 30 October: read literally, "no commitment closes it" is something no design delivers, and "It doesn't mean designing it before its time" can be read as designing nothing now, which is how options are closed by a default nobody examined. So keeping room is defined here by established practice, the options a modular design keeps open at a stated cost (Baldwin & Clark 2000; Sullivan et al. 2001), the variation points that name their binding time (Pohl, Böckle & van der Linden 2005; Svahnberg, van Gurp & Bosch 2005), and the checks that stop an architecture's properties eroding (Ford, Parsons & Kua 2017).

**The grain.** Options are named per part: a part's interface keeps room for every capability it holds. An option gets a record of its own only where a step beyond that interface is needed: a variation point, a reference that lets what it points to change, or a part kept empty, as a holder's ledger is where no platform-run payments service runs.

**An option is kept when:**
1. it is named, with the trigger that would exercise it;
2. the commitments that would close it are named;
3. the design takes the cheapest step that keeps it reachable, and no more: an indirection, a declared variation point with its binding time, or an interface that hides the decision;
4. what it costs to hold, what it would cost to exercise later, and how likely its trigger is, and why (a reading, where no evidence states it), are stated. A step costlier than an interface is taken only where its trigger is likely enough to be worth it. Otherwise the option is named, with what would close it, and left to the build;
5. a check stops a later commitment from closing it unexamined: a test that fails when the step is undone (a fitness function), or a review rule. Until code exists, the check is a review rule, applied to each record by its reviewer. The test is written with the first code that could undo the step.

This guards both failures: an option closed by a default nobody examined, and one built before it is worth its cost.

**Who holds sellers' money.** The class's money records show an order's payment record the same whoever holds the money, with a platform's balance a layer above the order and the transaction, and routes that bypass it on every platform that runs its own payments (`architecture/variability.md`, V-PAY-1, its reading; DRR-PAY-8, DRR-PAY-12). So a holder's ledger is a separate part, empty where no platform-run payments service runs. Which money path a store uses is the store's, among the services open in its country, and whether Sharrwah's own company operates a payments or balances service, where and when, is yours (your decision of 14 December, which replaces E1 and E2's building ahead of 26 October). The first decision on money records shows this against the five conditions above. Where a condition disagrees with what you decided, the conflict comes to you with its evidence.

**The worked example: S-02's D9, two currency areas under one currency code** (your decision of 30 October names it; since 14 December it is a product gap, `studies/class-model/product-gaps.tsv`, PG-2).
- **The option:** a currency that names a currency area within its code, so that prices, stored amounts and reports tell the two areas apart by currency, not only by market.
- **Its trigger:** a country where two currency areas share one code, with different notes and rates, and must be told apart in money records.
- **What the class shows:** every amount carries its currency as an ISO 4217 code, on all five (DRF-PAY-50, DRF-PAY-51, established; V-PAY-5). No reference supports the need (S-02's D9: "The need comes from the Yemen row alone").
- **What would close it:** storing the code with every amount, the class's shape and the baseline (section 7). It is closed knowingly: under your decision of 14 December a need no reference supports is isolated and assessed on its own, and never reshapes the baseline.
- **What stays reachable without changing the baseline:** S-02's D7 already lets two markets sell at two rates under one code, each order keeping its market and rate, so the areas are told apart by market (D9's option (b)).
- **The cost to exercise it later:** every money record, rate and report would have to learn the area: a redesign, stated with the gap so that its assessment weighs it.
- **What the example shows:** condition 4's second branch. A step costlier than an interface, for a trigger no reference shows, is named with what closes it, and not taken in the baseline. The earlier step, every amount referring to a currency record with its review rule, is withdrawn with section 7's re-ruling.

## 5. How the whole is evaluated

- **Quality scenarios.** Your order (trustworthiness; then coherence and user experience; then performance; then completeness, read as what each release delivers, never what the model covers) is a ranking. Architecture needs measurable scenarios. Each quality gets scenarios with a stimulus, the conditions it comes in, a response and a measure, in a utility tree (Kazman, Klein & Clements 2000). Each leaf is rated twice: how much it matters, by your order, and how hard it is to meet, by engineering's estimate. The design and the evaluation start with the leaves high on both. The tree is written before the first decision, and comes to you with the first report. Each measure is engineering's assumption, marked as one, like the bands. A measure that would become a promise to merchants, such as an uptime, comes to you.
- **Scale bands.** Until the founder gives numbers, engineering states its bands (stores, orders a day, catalogue size, selling regions per store), each an assumption, marked, with the decisions it touches.
- **Evaluation at milestones.** After the cross-cutting decisions, and after each group of parts, the architecture as a whole is walked through the scenarios. The walk is made by an agent that made none of the architecture. It records risks, non-risks, sensitivity points and trade-offs. The plan's change scenarios are walked too (`PLAN.md`, section 6, step 7), on the changes the class holds for a country (section 3, "A country, as the class holds it"): a platform-run service opening in a new country by a change to its country list, with no store, order or payout in another country noticing it, and a store whose country it isn't open in taking another money path; a store moving to another country, as a new business entity; the contracting company's table changing, as when the company contracting with sellers is based elsewhere; and a platform stopping service in a country, which none of the five holds, walked as an assumption. And regional fit's: a store connects a local payment provider or courier through the extension points, with no change to the core (V-EXT-3; DRR-EXT-6). Three more come from what the domain's records show varying across the class (`architecture/variability.md`). Each is about stores differing from each other, in any country:
  - a store whose order workflow differs from the next store's sets it up itself: its own statuses, or a step such as a confirmation before shipping. The core lifecycle doesn't change, and no other store is affected;
  - a store whose money takes another path is set up with no change to the order or the transaction: cash on delivery through its own carrier, or a provider that pays it directly;
  - a store connects an outside system, such as its accounting, a courier or its own warehouse, through the platform's events and extension points, with no change to the core.

## 5A. Risks, and how they are watched

| Risk | How it shows | What happens |
| --- | --- | --- |
| A first decision binds a question a subject hasn't run | A record decides what `studies/subjects/subjects.tsv` gives a subject not yet run | The review refuses it; the question is kept open as a variation point (section 6) |
| A design rests on what the model doesn't hold | A record cites a capability with no data or events of its own, or only "by landing" | The design reads the evidence for it, and the record says so |
| One platform shapes the qualities | A measure or a band rests on one platform's statements | The record says so, and the measure stays an assumption |
| The cost grows unseen | A step's projection passes its budget | It is re-planned; past a quarter over, it comes to you (`PLAN.md`, section 8) |
| An option erodes before code exists | A record adds a field or a path that undoes a step | The review rule refuses it; the test comes with the first code |
| A need no reference supports shapes a core decision | A record's reason rests on a need no reference supports, from one country or from earlier work | The need goes to the product-gap list, isolated and assessed on its own (`studies/class-model/product-gaps.tsv`), and the record is ruled again without it (`PLAN.md`, section 1, "The class first") |
| A reference's fixed shape is read as the class's | A variant a platform builds into its core, with no setting or extension point in the rows that lets a store differ, whether built for one country or for its own merchants' common case | `architecture/variability.md` marks it fixed for that platform's stores; a design that takes it keeps it behind a variation point, not in the core |

## 6. The rules it carries

From `PLAN.md`, Stage 4A:
- **where the references' shapes differ,** each design weighs which is better, and states why, against the founder's quality order and regional fit, and tests the hypothesis in `reports/intent-review.md`, section 14;
- **until the founder gives scale numbers,** engineering assumes scale bands and states them, with the decisions each band touches;
- **an area's architecture that would bind a question a subject not yet run covers,** where the subject's answer would change a record's shape or states, a module or a binding time (the filter), such as S-08's placement of a store's data or S-05's invoice record, keeps that variation point open until the subject has run. The cheapest step that keeps a subject's variation point open may be taken before the subject runs, where it closes only what a ruling in force already rules out. It is listed for the founder's veto (31 October). Section 4's worked example was one until 14 December, when its need became a product gap;
- **no production code** before requirements, an architecture description and engineering documentation exist to validate it against; spikes are allowed (`founder-decisions.tsv`, 24 October).

From the founder's decision of 12 December (`founder-decisions.tsv`), which replaces this plan's ruling that counted the five alike:
- **the references witness by role,** classified on the founder's four axes, held with their evidence in `studies/class-model/domain/references.tsv`, a lens that can be revisited at any time. On how a platform runs stores, the platform-operated references are the witnesses; on commerce concepts, all five are. What Shopify and Salla share stays the class's, whatever the axes say;
- **what stays:** each reference's sources are graded by type, as Shopify's and Salla's are (DECL, SHIP, OBS), and the model's count stays a plain count of the five, which decides nothing by vote.

From `PLAN.md`, sections 6 and 1, binding every decision this plan governs:
- **the narrowing test:** a design that leaves out what the class establishes, or its room, needs your decision or a reason with evidence (`PLAN.md`, section 6);
- **the class first:** each decision is read against what the reference class establishes, Shopify first; a need no reference supports is a possible product gap, isolated in `studies/class-model/product-gaps.tsv`, assessed on its own, and never reshapes the baseline (`PLAN.md`, section 1; the founder, 14 December).

## 7. What this plan decides, for your veto

Each is engineering's, listed in plain words. A veto reverses it as section 2 says.

### Every amount carries its ISO 4217 code, decided now
- **Decides:** every amount in the platform's money records (prices, stored amounts and reports) carries its currency as an ISO 4217 code, as all five references do (DRF-PAY-50, the amount's currency carried with it, and DRF-PAY-51, the code from ISO 4217, both established; `architecture/variability.md`, V-PAY-5). It is decided with the first decisions. Which currencies a store uses stays the store's settings (V-PAY-5: DRT-PAY-8 to DRT-PAY-10), and S-09 has nothing of the amount's shape left to decide. Re-ruled on 14 December by engineering, for your veto: it replaces this section's earlier ruling that every amount points to an entry in one table of currencies, decided before S-09 ran.
- **Why:** it is the class's shape on all five. The earlier ruling's only need was S-02's D9, two currency areas under one code, which came from one country and which no reference supports. By your decision of 14 December such a need is isolated as a possible product gap and never reshapes the baseline (`studies/class-model/product-gaps.tsv`, PG-2). Providers take the code, so no mapping back to it is needed.
- **Risks:** if PG-2 is ever taken up, telling two currency areas under one code apart by currency, rather than by market as S-02's D7 already allows, would change every money record, rate and report: a redesign, stated with the gap. *A reading:* other needs of the same form, such as a currency that changes its unit, were named as possible support for the table; no reference row holds one.
- **Instead:** keep the earlier ruling: every amount refers to a currency record, one per code at launch, with a mapping to the code at each provider. It costs one reference per amount and one table, for a need no reference supports, and it sets the core's currency field against the class's.

### Each part of the platform owns its records
- **Decides:** the platform is divided into parts, each owning its records and its own words for them. Another part reads or changes them only through the part that owns them (section 3).
- **Why:** a decision likely to change is then held in one place (Parnas 1972), and each word keeps one meaning inside its part (Evans 2003).
- **Risks:** a report or a search across parts needs a path to each part's records; a part cut wrongly means moving records between parts later.
- **Instead:** one shared set of records for every part, with the decisions likely to change hidden behind modules. It is simpler at first; a change to a shared record then reaches every part that uses it.

## Sources

- Baldwin, C., Clark, K. (2000). *Design Rules, Vol. 1: The Power of Modularity.* MIT Press.
- Cervantes, H., Kazman, R. (2016). *Designing Software Architectures: A Practical Approach.* Addison-Wesley.
- Evans, E. (2003). *Domain-Driven Design.* Addison-Wesley. Bounded contexts: a part owns its model and its language. The context map: how parts relate.
- Ford, N., Parsons, R., Kua, P. (2017). *Building Evolutionary Architectures.* O'Reilly.
- ISO/IEC 25010:2023, Product quality model: the qualities pass's characteristics (`PLAN.md`, Stage 4A).
- ISO/IEC/IEEE 42010:2022, Architecture description. ISO/IEC/IEEE 42020:2019, Architecture processes. This plan follows 42020's processes, a reading of it: governance in section 2; management in the cost and the order, on the page; conceptualization in section 3; evaluation in section 5; elaboration in the description (section 2).
- Kazman, R., Klein, M., Clements, P. (2000). *ATAM: Method for Architecture Evaluation.* CMU/SEI-2000-TR-004.
- Nygard, M. (2011). Documenting architecture decisions.
- Parnas, D. (1972). On the criteria to be used in decomposing systems into modules. *CACM* 15(12).
- Pohl, K., Böckle, G., van der Linden, F. (2005). *Software Product Line Engineering.* Springer.
- Sullivan, K., Griswold, W., Cai, Y., Hallen, B. (2001). The structure and value of modularity in software design. *ESEC/FSE 2001.*
- Svahnberg, M., van Gurp, J., Bosch, J. (2005). A taxonomy of variability realization techniques. *Software: Practice and Experience* 35(8).
