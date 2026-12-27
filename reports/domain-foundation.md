# Domain understanding: what exists, what is missing, and whether the direction fits the path

**Under change (27 December).** Built on the agreement rule and the earlier frame, both being replaced (`STATE.md`, "Resume here", item 0). Item 1b re-derives it; no new step builds on it as it stands.


**What this is:** the coordinator's assessment of the founder's questions of 12 December 2026 on domain understanding, the five references and the four axes. It establishes the problem and the gaps before proposing anything. Counts are from this repository's files at this commit unless named otherwise; each judgement is marked *a reading* or *an assumption*. The practices named are from the published literature, cited by author and year as `PLAN.md` section 10 cites its sources; they were not fetched for this report.

**In one paragraph.** The concern is genuine, and the path has already measured it: its top risk, F1, is that "the model names what the class does, but not how" (`STATE.md`; `architecture/fitness-test.md`). What exists is the first of the domain analysis products the path's own plan cites (FODA, Kang et al. 1990): a capability model of the class, with who does each thing, the variations, the vocabulary and strong evidence. What is missing are the others: the entities and their relations, the processes and states, the rules as rules, the actors beyond the platform, apps and outside parties, the interactions between areas, and one traceable chain from these to Sharrwah's decisions. The plan doesn't lack a home for them by oversight: it places "the model's detail" after GM, to grow with architecture (`PLAN.md`, Stage 4A). That is where it fails the founder: until GM there is no place where the class's *how* is stated apart from Sharrwah's choices. The remedy fits the existing method, scoped to the decisions that need it. A new documentation system, or modelling all 367 capabilities in depth, would repeat the breadth problem.

## 1. Does the foundation exist?

Against the founder's candidate scope (a reading for each status; the counts are facts):

| Concern | What the path holds | Status |
| --- | --- | --- |
| Domain concepts | Each cell carries the platforms' own terms (`merged/cells.tsv`, column `terms`). There are 551 Arabic names (`studies/class-model/names-ar.tsv`), Q1's 88 joins and 84 unclear candidates (`studies/concern-map/`), and 397 rulings, many on homonyms (`merged/rulings.tsv`). No list defines each concept and its distinctions in one place. | Partial: the terms are held, the definitions are scattered |
| Areas, actors, responsibilities | 41 areas, 367 capabilities. Each of the 1,835 cells places the capability: the platform's core, the platform's own service, an extension point for apps, or another party outside. That is a responsibility split among the platform, apps and outside parties. Staff roles and permissions are capabilities (area STF). Buyer, merchant, partner, processor, carrier and tax authority are not modelled as actors with authority. | Partial |
| Processes and behaviours | None. No flow, state or transition is modelled. E4, that every flow on a decision's list has its states cited from two or more platforms, fails for decisions 2, 3 and 5 (`architecture/fitness-test.md`, last section). | Missing |
| Domain rules | Rules appear inside cells' readings, in subjects' "What the platforms do", and in rulings. None is an item of its own with its scope and evidence. | Missing as items |
| Entities | Names only. 574 of 1,215 cells holding statements have no data or events of their own platform. E3, that every object on a decision's list has its fields cited from two or more platforms, fails for decisions 2, 3 and 5. The shapes are held but unread: Shopify's admin schema, Salla's 409 data schemas, both platforms' webhook samples. | Missing; the evidence is held |
| Variations | 98 variation points from S-01 (23) and S-02 (75), landed on capabilities (`studies/class-model/points/`). Each cell has a scope (general, or a market's). Stage 1 holds 228 axes and 345 cases. | Present for two subjects |
| Domain boundaries | The areas are an index. The architecture plan says so: "The model's areas aren't architecture's parts". Nothing records how areas depend on or call each other. | Missing |
| Evidence | 31,927 evidence rows. Every quote is checked by script at its commit, and every claim is fact, reading or assumption. The accuracy probe measured the error rate: 1 of 100 cells wrong in its strongest placement, 12 of 100 with a condition missing or wrong (`probe/RESULT.md`). | Strong |
| Diagrams | None. The repository's only SVG files are captured evidence. | Missing |
| Uncertainty | Readings are marked; "nothing held" is kept apart from "absent". There are 3,467 flags for the final review and gaps per cell, plus the probe's rates. They are spread across files, and no view gathers what is open, disputed or inferred. | Partial |
| Evolution | The checkers re-verify evidence mechanically (shown again by the re-pin of 12 December). New variation points land on the model, and a conflict is reopened "with its evidence, not forced to fit" (Stage 4A). Nothing maps a change to the decisions it affects. | Partial |

**Confirmed gaps** (facts, measured by the path itself): entities, states and rules (E3, E4); actors' authority; boundaries between areas; any diagram; a link from decisions to domain items beyond capabilities; a founder view of the domain as a model rather than a register.

**Assumptions to test, not gaps yet:** that stating these layers will make the domain understandable to the founder (measure in section 8); that they are needed for the whole class rather than for the decisions coming up (section 9 argues not).

**The sentence the founder quoted.** "Anything about Sharrwah's own design: that is the architecture's, on your go" is on the Knowledge Map page's guide (`method/km_page_template.html`). It is right about Sharrwah's design. It is silent about the class's own *how*. The plan defers that as "the model's detail", after GM, together with architecture (`PLAN.md`, Stage 4A, last bullets). So the founder's reading is right: before GM, domain analysis of the *how* has no home.

## 2. Separation and interleaving

The separation the founder describes is standard practice. Product line engineering splits domain engineering, the reusable model of the family, from application engineering, which derives one product from it (Pohl, Böckle & van der Linden 2005, which `PLAN.md` already cites). The bridge between them is the variability model: each variation point, its variants, and when it is bound (the same book's orthogonal variability model; Svahnberg, van Gurp & Bosch 2005). Requirements and architecture are known to develop together, each informing the other (Nuseibeh 2001, "Twin Peaks"), so a strict sequence isn't the practice either.

Practice puts the necessary interleaving at four points. Each already has a place in the path (a reading):

1. **Scoping:** which part of the class the domain covers. Here it is the founder's intent: the whole class, not the launch (`PLAN.md`, section 1; Schmid 2002 on scoping).
2. **Classifying subdomains:** which are core to Sharrwah's advantage and which are generic (Evans 2003). This is a product judgement made about domain parts. The path has it only implicitly, in the quality order and "regional fit".
3. **Binding variation points:** at build, when a market is set up, or by a store's setting (`architecture/plan.md` defines binding time). These are Sharrwah's decisions about the domain's variations.
4. **What no platform can tell:** law, a market's practice, Sharrwah's own choice (the fitness test's third kind of gap). That is the subjects' work, not the class's.

**Where the mixing happens today** (a fact about the files; whether it harms is a reading): a subject's decisions file holds both layers side by side. S-02's `decisions.md` gives, for each root decision, "What the platforms do" (domain) and then "Ruling (engineering's)" (Sharrwah's design). The domain half lands on the model only as a variation point on a capability. Its entities and rules stay inside the subject's prose. That is why the class's understanding can't be read apart from Sharrwah's choices.

## 3. The five references: witnesses for what, not votes

The model doesn't vote. A capability is the class's when at least one platform does it itself, and its count says how many do (`PLAN.md`, Stage 4A). Measured on `merged/kinds.tsv`:

- Shopify or Salla establish 334 of the 367 capabilities. WooCommerce or BigCommerce alone add 16; Zid alone, without Shopify or Salla, adds 8.
- Evidence depth differs widely. Statements per platform: Shopify 3,005, Salla 2,560, WooCommerce 1,499, Zid 654, BigCommerce 473 (Q1's re-pass, `studies/concern-map/checks/summary.txt`). Cells holding nothing: Shopify 56, Salla 86, Zid 138, WooCommerce 161, BigCommerce 179.

So weighting barely changes the extent. Where it matters is elsewhere (a reading):

- **The count.** It treats each platform's word alike, so a capability two non-class references share reads as well established as one Shopify and Salla share.
- **Shapes and rules, once read.** Where entities or states differ, whose shape is the reference? The architecture plan already says each design weighs which is better and states why. The risk is that the deepest evidence, Shopify's, becomes the default shape (risk F2).
- **The operating model.** WooCommerce is software the merchant hosts *(an assumption from general knowledge, consistent with its evidence: its own capability is a system status report, CM-OPS-004)*. Its evidence on tenancy, platform billing, app review or a buyer network describes a different kind of platform.

The proposal, then, is to state per reference what it is a witness for, rather than weighting votes (a reading):
- **Commerce concepts** (catalogue, orders, tax, shipping): all five are valid witnesses.
- **How a platform-operated service runs stores:** Shopify, Salla, Zid and BigCommerce. WooCommerce testifies only where it runs a service itself, such as WooPayments.
- **The region's practice:** Salla and Zid, which hold the least evidence (F2: Zid's evidence on the six first decisions is 15% of Shopify's).

## 4. The four axes and the working characterization

The axes are a useful lens for classifying the references, and they match much of what the model holds. Checked against the model's cells (`merged/kinds.tsv`; SH Shopify, SA Salla, ZD Zid, WC WooCommerce, BC BigCommerce):

| Characterization | What the cells show | Fit |
| --- | --- | --- |
| The platform operates its own cross-store buyer channel and account | CM-CHN-002: SH, SA and ZD each run it as their own service; WC and BC hold nothing | Holds for SH, SA, ZD. It separates the founder's reference class from WC and BC |
| Third parties extend it through apps the platform reviews, through its API and events | CM-APP-002, an app store with review: all five. CM-APP-004, app lifecycle events: SH, SA, ZD, BC | Holds |
| The platform hosts checkout | CM-CHK-001: all five in core | Holds |
| The merchant is the seller | CM-TRU-010: SH, SA and ZD in core. But CM-MKS-003, merchant of record for cross-border selling: Shopify places it with an outside party (Managed Markets), Salla with apps | Holds, with an exception the class shows |
| Payment processors and banks move the money | CM-PAY-002, the platform's own payment service: SH and ZD run their own, WC its own with an outside processor. CM-PAY-004, processing and holding funds: outside for SH, ZD, WC and BC | Understated: three of the five put their own branded payment service between merchant and processor |
| Independent stores | CM-ACC-003, several stores under one owner: SH and SA. CM-CHN-007, several storefronts in one store: SH and BC | Holds, but the class has a level above the store and one below it |
| Each store has a home market that sets defaults; other markets overlay | S-02's rulings: the store's settings are the default, and a market's value overrides them, the most specific market winning (RD3). The seller's own country is a separate business record (RD1) | Holds, but "home market" merges two things S-02 keeps apart |

**What the axes conceal** (readings):
- **Where extension code runs.** It can run outside the platform as an app, inside it as platform-hosted functions, or in the merchant's own code as plugins. That matters for isolation, the costliest decision (F7).
- **Merchant of record and the platform's own payment service.** These are the variations closest to S-01's Decision 1.
- **The store-group and storefront levels.**
- **The difference between the seller's country and the store's default market.**

**What the axes are for** (the founder, 12 December). They are a lens that can be revisited at any time, not requirements. They aren't a statement that Sharrwah leaves out what Shopify and Salla have in common, and their purpose is to keep the five platforms from counting as equal votes. So they are held as a classification of each reference, with its evidence (`studies/class-model/briefs/DR-domain-design.md`, `references.tsv`). The distinctions above are recorded as variations on the records, not dropped. The founder decided the same day that the platforms witness by role on these axes, with what Shopify and Salla share always kept (`founder-decisions.tsv`).

## 5. Practices that produce what's missing

Each need, the established practice, and where the path stands:

| Need | Established practice | In the path |
| --- | --- | --- |
| The domain's context: parties and scope | FODA's context analysis (Kang et al. 1990); scoping (Schmid 2002) | Scope decided by the intent; no context view of parties |
| Concepts and their distinctions | FODA's domain dictionary; ubiquitous language (Evans 2003) | Terms held; no dictionary |
| Capabilities, commonality and variability | FODA's feature model; commonality and variability analysis (Weiss & Lai 1999) | The capability model: present |
| Entities and relations | FODA's information model, read from the platforms' own schemas | Missing; the schemas are held |
| Processes, states, events | FODA's behavioural model (state machines); EventStorming for discovery (Brandolini) | Missing; the webhook samples and event lists are held |
| Rules and invariants | Stated as items with scope and evidence (FODA's issues and decisions) | Missing as items |
| Boundaries between areas | The context map (Evans 2003) | Missing |
| Variation and binding time | The variability model (Pohl et al. 2005; Svahnberg et al. 2005) | Present for S-01 and S-02 |
| Decisions apart from the domain | Decision records (Nygard 2011); the subjects' registers | Present; linked to statements, not to domain items |
| Traceability and change impact | Requirements traceability (Gotel & Finkelstein 1994); impact analysis over the trace (Bohner & Arnold 1996); checks that keep options open (Ford, Parsons & Kua 2017) | Quotes are checked mechanically; dependencies aren't |
| Readable views of one model | Views generated from one model, with their correspondences (ISO/IEC/IEEE 42010:2022) | The Knowledge Map page is generated and can't drift |

The path already cites most of these. Of FODA's products, it built only the feature model and deferred the rest.

## 6. Founder-readable

The Knowledge Map page shows the mechanism that works. It is generated from the model's files, so it can't drift, and it marks "nothing held" apart from "absent". What it shows is a register of capabilities, which is why the domain can't be understood from it (a reading). The same mechanism can carry what the founder lists, as views of the same files, not as new prose documents (a reading):

- **Per area:** its actors and their authority, its entities and states, its rules and its variations with their binding time. Each item carries a status: established by n references, inferred, disputed, or open. Each links to its evidence.
- **Per decision:** the domain items it addresses, what it binds and when, and what it leaves open. Each open item has its trigger: the subject that reopens it, or the binding time. *(Corrected on 13 December, on established practice: this view belongs with the decisions, generated from `architecture/depends.tsv`, not among the domain's views. Traceability runs from decisions to the domain, never the reverse: `DR-domain-design.md`, sections 6 and 7.)*
- **What is open:** gathered in one place from the flags, gaps, readings and open variation points. Today it can only be found file by file.

The launch question (why a minimal option is enough, what it constrains, and what keeps the deferred from being forgotten) is the decision view applied to the launch. Each deferred item is an open variation point with a check that fails if something binds it early (Ford, Parsons & Kua 2017).

## 7. An improvement to the method, not another one

Everything above can be done inside Stage 4A's existing files and tools (a reading):
- **The domain's *how*** (entities, states, rules, actors) becomes rows of the class's model keyed to its capabilities, read from the held schemas and samples, with the same checkers.
- **The subjects** land their domain findings on those rows, as Stage 4A already lands their variation points, and keep only Sharrwah's rulings in their registers.
- **One dependency file** links each decision to the domain items it rests on. The fitness test's appendix, for architecture's six first decisions, is a first instance. A check over it reports what a change affects.
- **The generated page** gains the views in section 6.

This changes `PLAN.md` Stage 4A: the model's detail for the domain's hub records and the platform's own mechanisms (section 9) moves before GM, in place of the omission review and the cells nothing yet needs. The fitness test proposed the same move for its six decisions (`STATE.md`, F1 and F4), as prose "decision packs"; section 9 says why the six are the wrong scope for it. It needs the founder's go (`PLAN.md`, section 9).

**What should not be done** (held, as not genuine or not yet justified):
- a separate documentation system beside the model;
- the entities and states of all 367 capabilities before any decision needs them;
- equal votes, or weights, for the references;
- the four axes made into requirements before they are verified;
- a full separation of domain and product. Practice interleaves them at the four points in section 2.

## 8. How to tell it is working

Each measure is countable from the files, or from a short test with the founder:

- **Comprehension.**
  - Q3's 179 Knowledge Map questions and 81 payment rows are an existing test set. Today 128 of the 179 are covered by capabilities, and 20 partly (`STATE.md`). The measure is how many the domain views answer with their *how* and evidence links.
  - Separately, a fixed list of about ten questions the founder answers from the views alone, before and after.
- **Readiness of the first decisions.** E3 (shapes from two or more platforms, one Salla or Zid) and E4 (states) per decision. Today both fail for decisions 2, 3 and 5.
- **Traceability.**
  - The share of register rows and architecture decisions linked to domain items. The target is every one.
  - The number of rulings with no domain link. The target is none.
- **Visibility of what is open.** Every open item has a status and a trigger, and none lives only in prose. A script can check both.
- **Fewer premature commitments.**
  - Decisions accepted before E6 holds: the subject that binds them has run, or the variation point is named with its binding time. The target is none.
  - Variation points bound before their binding time. The target is none.
- **Impact.** In a shadow copy, change one domain item's status. The check must list exactly the decisions that rest on it, the way observed-sh tests its own judgements (its rule 12).
- **Convergence.** Tokens spent per decision that passes E1 to E8, against tokens spent on breadth.

## 9. Anchoring, convergence, and keeping it from getting lost

**Anchoring** (readings):
- **On a constraint at the wrong time.** S-01's Decision 1 (option C everywhere at launch) was taken before the money records' shapes and states were read. E3 and E4 still fail for decision 3. This is the S01 deferral the founder raised for T6.
- **On the first market.** The plan's guard holds: the references are analysed before each Yemen row, and a gap only Yemen shows is written without Yemen's name. Stage 1's 345 cases came before the model; they must keep their place after it.
- **On Shopify's shape.** Reading entities from Shopify's schema first would make it the default (F2). E3's rule (two or more platforms, one of them Salla or Zid) is the guard.
- **On the founder's axes.** See section 4.
- **On the model's own conventions.** The probe found 8 of 70 ruling lines following the model's conventions against a plain reading.

**Convergence:** this helps only if it replaces breadth rather than adding depth everywhere.
- **Measured:** the second stage ran at about two and a half times its estimate's top, and the 633 cells left would cost about 520 million tokens at that rate (`method-report.md`; `fitness-test.md`).
- **Depth is scoped by records and flows, not by capabilities.** An entity model is counted in records and their states, not in the 367 capabilities. That makes depth on the core a bounded set (*an assumption until the first area's rows are measured*).

**What depth is scoped by.** The first version of this report scoped depth by architecture's six first decisions. That would carry forward the framing this work is trying to leave (facts, from the files):
- **Where the six come from.** They are architecture's first iteration, "The decisions that cut across every area" (`architecture/plan.md`, section 3, after attribute-driven design), not a domain analysis.
- **They skew away from the commerce core.** Their 146 capabilities hold none of the catalogue's 16, none of selling models' 8 and none of inventory's 10. They hold 6 of orders' 15, 4 of checkout's 12 and 5 of shipping's 24: 23 of the 103 capabilities in the commerce core's eight areas. Against that, they hold 17 of payments' 33, 16 of trust's 22, 12 of the APIs' 13 and all 9 of markets'.
- **The subjects share that origin.** Stage 3 admitted candidates only from Q1's seven concerns (holding money, licences, legal entities, sanctions, where data lives, partners, currency and tax) and from concerns scoped by country or region (`PLAN.md`, Stage 3). Its ranking counts the data model as a cost of change, but its filter let in no concern that doesn't vary by market. So the catalogue, the order's lifecycle and inventory could not become subjects. Every subject but S-06 meets one of the six (`architecture/plan.md`, section 3).
- **The commerce core is central to the class.** Capabilities in other areas name the core's records in their names or notes, by word match (a reading of a rough measure):

  | Records | Named by capabilities | In other areas |
  | --- | --- | --- |
  | Orders | 70 | 24 |
  | Products and variants | 69 | 24 |
  | Customers | 117 | 28 |
  | Inventory | 16 | 11 |
  | Payments | 35 | 17 |
- **The core has proved costly to change even for Shopify.** In October 2025 Shopify raised "our long-standing limit of 100 variants per product" to 2,048 (held-pass evidence on CM-CAT-002 and SH-36, in `merged/evidence.tsv`).

**Proposed instead** (a reading, for the founder's decision), by the domain's own criterion: the records most of the class refers to, and the mechanisms every area runs through.
- **The hub records and their flows:**
  - the store, its owner and its staff (tenancy and identity);
  - products and variants;
  - customers;
  - the order, from checkout through fulfilment to return and refund;
  - inventory and locations;
  - money: payments, payouts and every amount's currency.
- **The platform's own mechanisms:**
  - the event and extension contract;
  - the market-parameter mechanism (S-02 has done most of it);
  - configuration and plan limits.
- **How each is read.** Each from the held schemas of two or more platforms, one of them Salla or Zid where held (the E3 and E4 rule), before architecture designs anything on it.
- **What the subjects add.** They stay as the market and legal layer, the variation of these records by market and law, landing on them.

**Keeping it from getting lost.** The path already has one home for each kind of file (`CLAUDE.md`), generated views, checkers, and the fact, reading or assumption rule. What this adds:
- every domain item has an id, a status and its evidence keys;
- the dependency file and its impact check;
- `STATE.md` has a single next step (corrected on 12 December);
- the surface check passes again, so a real hit shows (corrected on 12 December).

## 10. What waits on the founder

*Decided on 12 December 2026, as recommended below, with depth scoped as section 9 proposes (`founder-decisions.tsv`; `PLAN.md`, Stage 4A).*

One decision covers the direction. It also settles three items already waiting in `STATE.md`: the decision packs (F1), the narrowing (F4), and what the second stage does next.

**Recommended:** amend Stage 4A so that, before GM:
1. the domain's *how* (entities, states, rules, actors) is read for the hub records and mechanisms of section 9, and written as rows of the model, in place of the omission review and the cells nothing yet needs;
2. a dependency file links each decision to the domain items it rests on, with its impact check;
3. the Knowledge Map page gains the per-area, per-decision and open views.

The rest of the extent waits until after GM, and the four axes are recorded per reference as a classification with its evidence.
