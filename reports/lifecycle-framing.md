# Framing the founder's brief of 26 December: the lifecycle and the documentation

**For the founder's review** ([`STATE.md`](../STATE.md), queue item 1d). Nothing here is in force until the founder agrees it, and the brief stays a draft: [`founder-messages/2026-12-26-lifecycle-and-documentation-brief.md`](../founder-messages/2026-12-26-lifecycle-and-documentation-brief.md). Written 26 December 2026.

## 1. The rule it follows

- **Each standard comes in at the phase that needs it,** where this work shows the need ([`PLAN.md`](../PLAN.md), section 9, "A rule rests on a measure"). Where no need is shown yet, it is placed later. Nothing is adopted because it is on the list.
- **A pointer in the brief is not evidence.** E18, date-named API versions "as Shopify does", is read from observed-sh when that decision is made.
- **No new governing file.** What is agreed goes into [`PLAN.md`](../PLAN.md), which governs how the work is done, so there is still one method in force.
- **Standards' contents** are given from their published structure. Clause numbers are not checked against the texts here: ISO's texts are not open.

## 2. The root cause the brief asks about

- **Fact:** the architecture plan's structure was written after only two subjects had run, and 43 days before the domain's records began:
  - S-01 began on 25 October: who holds sellers' money;
  - S-02 began on 29 October: what a market is;
  - [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md) was first committed on 30 October ([`4d32c086`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/4d32c086415179de15e1d0db0437d37357788cce)), and [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-test.md) on 31 October ([`0aad59ad`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/0aad59ad376a6597a0c4559e4dae441127fa4aa6));
  - the domain's records began on 12 December ([`8b3174e3`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/8b3174e33301251cd004ed0263f0069af1a25d75)).
- **Fact,** as written: [`PLAN.md`](../PLAN.md) had no step that defines requirements, until section 5's point 2 was decided. "Requirement" appears only in a citation (Chen et al. 2013) used to rank subjects.
- **Fact:** risk F2 of 31 October became three method rules with no measure behind them. One of them holds 9 of 1,960 rows at "open" ([`STATE.md`](../STATE.md), risk F2).
- ***A reading:*** the plan is organized by what had been studied when it was written: money and country. The later re-basings corrected its claims, not its structure. In 12207's terms, the work went from mission analysis (the class's model) to architecture definition without defining requirements. With no requirements baseline, nothing outside the subjects decided what the architecture must serve.
- **What follows:** item 1b re-derives the structure from the domain (queued). This framing adds the missing step: requirements, between the class's model and the decisions (section 3).

## 3. The lifecycle, tailored (ISO/IEC/IEEE 12207:2017, its tailoring annex)

| 12207 process | This work's form today | Proposed |
| --- | --- | --- |
| Business or mission analysis | The class's model, its extent and the domain's records ([`PLAN.md`](../PLAN.md), Stage 4A); the founder's intent | Unchanged |
| Stakeholder needs and requirements definition | **None** | **Added.** In item 1b, each first decision names the requirements it rests on, in ISO/IEC/IEEE 29148's form (the statement, its source and how it is verified). They come from the class's capabilities and the founder's decisions, and trace to capability and domain ids. The full specification comes at the start of architecture |
| System requirements definition, qualities | The qualities pass, partly done (queue item 3) | Qualities in ISO/IEC 25010's characteristics, each written as a quality-attribute scenario with its measure (Kazman et al. 2000), in the founder's quality order of 29 October. At the start of architecture, after the qualities pass |
| Architecture definition | [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), a draft | The 42010 description and Nygard ADRs (item 1b, already queued); [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv) as the correspondences. Evaluated at milestones by a lightweight ATAM; the plan's scenario walk already takes that form |
| Design to validation | Not started | At building (section 4) |
| Operation and maintenance | Not started | At operation: service level objectives and a production readiness review (Beyer et al. 2016, 2018) |
| Decision management | [`founder-decisions.tsv`](../founder-decisions.tsv), [`decisions-in-force.tsv`](../decisions-in-force.tsv), gates G0 to GM (Cooper 1990) | Unchanged |
| Risk management | The live register, "Risks now" | *A reading:* its columns map onto ISO 31000's steps (identify, analyse, treat, monitor). Add a premortem (Klein 2007) of the re-derived architecture plan, at GM |
| Configuration management | [`PLAN.md`](../PLAN.md#9-keeping-it-coherent-across-sessions) section 9 (IEEE 828, ISO 10007) and its checks | The checks run on every push in continuous integration (section 5) |
| Information management | The repository's documents | Organized in item 1e (section 4, rows 1, 2 and 41) |
| Measurement, quality assurance | Token counts, the probe's rates, the sample; independent reviews and inspections | Unchanged; the new rule of section 9 |
| Iteration inside a stage | Subjects and parts, run one at a time and measured (Boehm 1988; Fairbanks 2010) | Unchanged |

## 4. Every point of the brief, placed

**When:** *now* is before GM, in the queue item named. *Architecture* and *building* are later phases.

| # | The brief's point | When, and where | The need shown, and the tailoring |
| --- | --- | --- | --- |
| 1 | Readable and navigable by people and agents, in established forms | Now, item 1e | Engineering records follow ISO/IEC/IEEE 15289, the standard 12207 points to for documentation content (it is not in the brief's list). Guides follow Diátaxis (tutorial, how-to, reference, explanation). Need: a cold agent faced a [`STATE.md`](../STATE.md) of about 16,300 words (26 December) |
| 2 | Citations clickable, in a repository and across repositories | Now, item 1e | Relative links within this repository; links pinned to a commit across repositories (GitHub permalinks). The citation keys stay the form the checks read, with the link beside them. Need: the founder can't follow the documents (26 December) |
| 3 | What is still missing for mature platform engineering, brought in step by step | This document | Section 3 |
| 4 | Standards assessed and tailored, not adopted as listed | This document | Section 1 |
| 5 | Documents, instructions and practices converge | Now, item 1e | One convention for the instruction files, so every agent reads the same rules. The guidance on agents' context (Anthropic 2024, 2025) applies to the briefs and instruction files |
| 6 | Housekeeping of stale, redundant, misleading or long material | Now, item 1e, last | Under the retraction register, with supersession marked |
| 7 | The coordinator leads the framing | This document | |
| 8 | Requirement to capability to evidence and practice to ADR to code to tests | Now for requirements and ADRs (item 1b); code and tests at building | Decisions already link to domain items ([`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv)). Links run one way, from decisions to the domain, never back (Pohl et al. 2005) |
| 9 | Tests name the requirement they verify; commits name their issue | Building | Nothing to test yet |
| 10 | Continuous integration generates the traceability matrix; generated files say so in their header | Header rule now (item 1e); matrix at building | Some generated files already say so ([`reports/GM-veto-list.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/GM-veto-list.md)); 1e checks the rest |
| 11 | Conventional Commits | Building | They serve changelogs and releases, and this repository releases nothing |
| 12 | Semantic Versioning for libraries and SDKs | Building | |
| 13 | Date-named public API versions, as Shopify does | Architecture, as an ADR for the extension contract | Read from the class's evidence first: Shopify's own versioning pages in observed-sh |
| 14 | Python that reads evidence runs with `python3 -I` | In force | [`CLAUDE.md`](../CLAUDE.md) |
| 15 | [`evidence/`](../evidence) no longer cited where a home repository holds the source; scripts reviewed | Now, item 1 | Measured: 777 domain rows cite 19 of this repository's runs. Queued in item 1's migration |
| 16 | Root cause of the old country and money frame | This document, and item 1b | Section 2 |
| 17 | 12207 processes, tailored | This document | Section 3 |
| 18 | The founder's decisions at stage gates | In place | |
| 19 | Iterative increments inside each stage | In place | |
| 20 | The evidence is the reference | ~~In place~~ *Wrong (27 December): a comparison was in place, not a reference model; see [`reports/frame-reference-model.md`](frame-reference-model.md)* | The reference model |
| 21 | 29148 requirements | Now for the first decisions (item 1b); the full specification at architecture | Section 3 |
| 22 | 25010 qualities as scenarios with measures | Architecture, after the qualities pass | Section 3 |
| 23 | 42010, arc42, C4 | 42010 now (item 1b). arc42 and C4 at architecture | arc42 is a template and C4 a notation. Each is chosen, and stated as a choice, only where it serves a view 42010 asks for |
| 24 | ADRs (Nygard, MADR) | Now, item 1b | Nygard's form; MADR as the file template, if one is wanted |
| 25 | Bounded contexts | Architecture | Derived from the 12 hubs and the variability readings, not assumed equal to the hubs |
| 26 | A lightweight ATAM | Architecture milestones | The plan's scenario walk |
| 27 | Multi-tenant design, the SaaS Lens | Architecture, first | Need: risk F7, how stores are kept apart, red. The lens's tenant-isolation models are the established frame for it |
| 28 | Twelve-factor operation | Building | |
| 29 | ISO 31000 | In place | Section 3 |
| 30 | Spiral, Stage-Gate, risk-driven architecture | In place | |
| 31 | Continuous risk management; the premortem | Premortem at GM | Cheap: one agent, on the re-derived architecture plan |
| 32 | Type 1 and type 2 decisions | In place | The plan's aim: decisions expensive to change later |
| 33 | The Mom Test | Launch planning, the founder's | Customer discovery is product work, not engineering's now |
| 34 | Product line engineering | ~~In place~~ *Wrong (27 December): its domain requirements engineering was not; see [`reports/frame-reference-model.md`](frame-reference-model.md)* | Variability, traceability |
| 35 | Domain-driven design | In place for the domain; bounded contexts at architecture | |
| 36 | Evolutionary architecture, fitness functions | Architecture | The fitness test has that form, and item 1b re-derives its needs |
| 37 | Walking skeleton, continuous delivery, DORA, SRE, SLOs | Building and operation | |
| 38 | SSDF, ASVS, SLSA; threat modelling | Building; threat modelling at architecture, for money and isolation | |
| 39 | PCI DSS | Architecture, early | Whether card data ever reaches the platform sets its scope: a decision expensive to change later, read against how the class holds it |
| 40 | Code review practice | Building | |
| 41 | Diátaxis | Now, item 1e | Row 1 |
| 42 | Keep a Changelog | Building | Today [`PLAN.md`](../PLAN.md#11-changes) section 11 and [`HISTORY.md`](../HISTORY.md) serve |
| 43 | Permanent links | Now, item 1e | Row 2 |
| 44 | WCAG, right-to-left markup, CLDR | Building, for the interface; CLDR at architecture, where locale data is something the platform reads | |
| 45 | Navigable by a person on the web | Now, item 1e | Row 2 |

## 5. What needs the founder

1. **Agree or correct this framing.** On agreement, section 3's table goes into [`PLAN.md`](../PLAN.md) as its lifecycle, and rows 1, 2, 5, 6, 10 and 15 shape item 1e's brief.
2. **Requirements before GM, for the first decisions only** (section 3). It widens item 1b. Its cost is estimated in 1b's brief, before it runs. **Decided 26 December:** yes ([`founder-decisions.tsv`](../founder-decisions.tsv), row 55; [`PLAN.md`](../PLAN.md), Stage 4A).
3. **Continuous integration for the configuration checks.** One GitHub Actions workflow running `check_surface`, `check_discovery`, `check_decisions` and `check_retractions` on every push. None of them needs an evidence clone. It adds something to the repository, so it waits for the founder's go ([`PLAN.md`](../PLAN.md#8-when-work-stops-and-comes-to-the-founder), section 8). **Decided 26 December:** yes ([`.github/workflows/checks.yml`](../.github/workflows/checks.yml); [`PLAN.md`](../PLAN.md#11-changes), section 11).
