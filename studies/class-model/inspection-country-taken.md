# Bringing the plans into line with the founder's row of 14 December ("The baseline (frame), re-based on the class")

How each finding of `studies/class-model/inspection-country.md` was taken, from `6457aa13`, by an agent that wrote the edits and the coordinator who reviewed them. The coordinator then reworded section 1's slot lines and the scale bands of `architecture/plan.md`, the fitness test's note on Decision 1, the not-subjects row of `subjects.tsv`, and `STATE.md`.

Files changed: `PLAN.md`, `architecture/plan.md`, `architecture/variability.md`, `architecture/fitness-test.md`, `studies/subjects/subjects.tsv`, `studies/subjects/S-02/decisions.md`, `studies/subjects/README.md` (one line). New: `studies/class-model/product-gaps.tsv` (PG-1 to PG-4).
Checks run after: `method/check_surface.py` 0 hits; `method/check_discovery.py` 0 problems; `check_domain.decision_keys()` parses the first decisions 1 to 6 and both section 7 rulings.

## Per finding

**IC-1 (d), every amount points to a currency entry: changed.**
- `architecture/plan.md`, section 7: re-ruled to "every amount carries its ISO 4217 code" (DRF-PAY-50, DRF-PAY-51, V-PAY-5), marked engineering's, for the founder's veto. **Heading changed** from `Every amount points to a currency entry, decided now` to `Every amount carries its ISO 4217 code, decided now`: keeping it would have stated the opposite of the ruling.
- Same file: page one's veto bullet; first decision 3; section 3's module example ("as the currency record does" now "as the rules keyed on the store's country do"); section 4's grain line; section 4's worked example rewritten as a product gap (D9 stays the worked example, as the founder's row of 30 October names it); section 6's rule example and the note that the worked example was one such step.
- `PLAN.md` sections 3 and 4A: D9 annotated "a product gap since 14 December".
- `architecture/variability.md`, V-PAY-5's last line.
- `studies/subjects/subjects.tsv`, S-09's question and status; `studies/subjects/S-02/decisions.md`, dated note under D9; `product-gaps.tsv` PG-2; `fitness-test.md` note.
- Not changed: `architecture/fitness-recomputed.md` L17 ("An amount with its currency entry"): not in the brief's list.

**IC-2 (c), "entering a country" as the unit of variation: changed.**
- `architecture/plan.md`, section 3: "Entering a country" replaced by "A country, as the class holds it" (the five holdings, each cited to `country/evidence.tsv` lines, the reading's closing reading marked as one) and "What it means for the design"; the table's last column is now "What the store's country keys, as the class holds it"; "Words used": the binding time; section 5's change scenario.
- `PLAN.md` section 1 (the word "market": "set up at the platform's boundary when it is entered" removed), Stage 4A's rule on slots.
- `architecture/variability.md`, V-MKS-1's reading. `subjects.tsv` statuses of S-03, S-04, S-06, S-07, S-09, S-10, S-11.
- Not changed: `STATE.md` L40, L69 (coordinator's); `PLAN.md` section 11's earlier lines (history).

**IC-3 (b), a port per country, the per-country fills: changed.** Section 3 of `architecture/plan.md`: providers plug in per store through the extension points (V-EXT-3, DR-EXT-2, V-PAY-1/DRT-EXT-1); ports and adapters kept as the providers' (Cockburn), the dependency rule reworded "no core module depends on a provider's adapter"; "which region a country's stores use, under its law" replaced by the store's home region (BigCommerce `infrastructure_region`, Shopify SH-C-181/where/SH-S-0638) with the law part moved to PG-3; section 1's "A market not yet studied" replaced by a pointer to the product-gap list; section 2's stakeholders and the "where data lives" view ("per store, its home region").

**IC-4 (c), who holds sellers' money as a market's setting / per country: changed.**
- `architecture/plan.md`: page one (the guard and "empty while C holds" removed; the money path is the store's; whether Sharrwah's company operates payments or balances is the founder's); section 2's constraints ("C in every market at launch", E1/E2 as constraints, "the guard on A and B" removed; Decision 1's three defaults and default 2's scope kept "as worded"; that a holder's ledger is a separate part is now cited as the class's shape, V-PAY-1); section 4's "A and B, under your guard" rewritten as "Who holds sellers' money".
- `fitness-test.md` note (Decision 1's launch default).
- Not changed: `STATE.md` L9, L68; `S-02/frame.md` L18, L46, L79 and the run briefs (`DR-domain-design.md` etc.): records of done work.

**IC-5 (d), an area within a country on the business record: changed.** `product-gaps.tsv` PG-1; dated note under D8 in `S-02/decisions.md`; first decision 4 now says E2's entry point takes no area (D8 a product gap). Not changed: register row S02-D8, E2's text in `decisions.md` L180 (records; the note covers them), `STATE.md`.

**IC-6 (b), gates on licences and screening, the contracting company as a variation point: changed.** `architecture/plan.md` section 3, "Then the parts": a part waits only where the filter holds (TAX after S-05; CM-TRU-014 and CM-OPS-003 after S-08); PAY, SHP, PLN wait on no subject; licences and screening gate no part (no class licence row; screening as DRR-STO-10 and the refused list). The contracting company is a table by region (Shopify 3 rows, BigCommerce 5; DRF-STO-9), not a variation point binding every area. Section 6's rule example now S-08/S-05.

**IC-7 (d), data held by a country's law: changed.** PG-3; `architecture/plan.md` first decision 1's row; `subjects.tsv` S-08 question ("under which law" removed) and status; `fitness-test.md`: the Yemen data-law assumption replaced by a pointer to PG-3, "a setting per market" now "a value per store", and the note on "The law". Not changed: `STATE.md` F7, L161.

**IC-8 (c), the verifier as a slot per country: changed.** `architecture/plan.md` table row 2 and the design bullet (verification is the platform's own record with per-country requirements: DRR-STO-1, DR-STO-1; Shopify Payments' country requirements, Salla's `merchants_saudi_kyc`, WooPayments' steps); `fitness-test.md` D2 on the page, its verdict and its owner-verification line; `subjects.tsv` S-07.

**IC-9 (c), the Yemen row in every decision: changed.** `PLAN.md`: section 1 ("The guard on the first market" became "The class first", with how the class holds a country and the filter); the safe shore's item 2; section 2's Q2 line; Stage 1's note; Stage 4's step line, depth, lessons and the facts-check bullet (now "a country's facts checked before a product gap uses them"); the decision item's evidence (section 5); section 6 steps 5 and 6 (step 6 is now "Read against the class"); risk 10; section 9's frame. `studies/subjects/README.md` L7. Not changed: `PLAN.md` section 3's "capturing from inside Yemen" (a founder task, not a rule asking a Yemen row; the new row says nothing of it); S-01's and S-02's register rows R3 "The guard on the first market" and `S-02/briefs/E-yemen-row.md` (records of done subjects).

**IC-10 (c), the test form binding per market: changed.** `PLAN.md` section 6: step 3's two market causes defined in the class's terms (a named rule keys on the store's country as data; a pattern is a reading of reach, weighed Shopify first); step 4's B; step 5's B and "D with a market cause"; Stage 4's deferred-decision line and section 5's "defer". The labels themselves are kept and said to be the names `method/check_subject.py` holds, because the checker and `method/analysis_edit.py` hard-code "market, pattern", "a variation point bound per market" and "bound per market, store or plan". Changing the labels needs a code change: not mine.

**IC-11 (b), "by market" levels in the fitness test: changed.** `fitness-test.md`: a note at the top listing what is superseded and where (the "by market" levels, "The law", licences, Decision 1's default, North Africa and the Levant, the currency entry, the subjects' order); D4's contracting company, its "setting up a market" flow and its "by market" line rewritten; D6's levels rewritten (no "Sharrwah's setup of a market" level; V-CFG-1, V-CFG-3).

**IC-12 (c), subjects asked "in each market": changed.** `subjects.tsv` questions of S-03 to S-10 (S-03's subject name too) reworded to the store's country, a service's country list, the class's table by region, the store's settings; `PLAN.md` Stage 3's note. Not changed: Stage 3's candidate list (the record of how the list was drawn), S-02's question (IC-23).

**IC-13 (b), the scenario walk: changed.** `PLAN.md` section 6 step 7 recast on the changes the class holds: a service opening in or not open in a store's country; a store moving country (a new business entity); the contracting company's table changing (the company based elsewhere); a platform stopping service in a country, held by none of the five, walked as an assumption. `architecture/plan.md` section 5 follows. Not changed: `method/check_scenario_walk.py` still requires the old three scenarios by their words (code).

**IC-14 (b), coverage of target countries as a risk: changed** in `fitness-test.md`'s note only. Not changed: `STATE.md` F2 (coordinator's).

**IC-15 (d), the company's ties routed into S-07: changed.** PG-4; `subjects.tsv` S-07's note (F-01 not carried; B3 and B6 kept, as founder row of 26 October routes them, and both are class-supported: verification before payments, DRR-STO-1; the refused list) and its question. Not changed: `STATE.md` L93.

**IC-16 (b), domain columns `vp_id`, `binding_time`, `closes_by` "market practice": not changed.** They are in run briefs (`DR-domain-design.md`, `DR-domain.md`) of runs already made; the columns hold nothing (inspection: empty in all rows); the new row does not bear on fields that shape nothing. Editing a run's brief after the run would rewrite its record.

**IC-17 (a), `scope` `market:SA` in domain rules: not changed.** In the domain's part folders (the other agent's), and not made stale by the new row (row 49's word).

**IC-18 (a), "the market-parameter mechanism": not changed.** Run briefs; founder row of 12 December uses the name; not made stale.

**IC-19 (a), the word "market": changed in part.** `PLAN.md` section 1's definition loses "set up at the platform's boundary when it is entered" (stale by the new row). The rest stands under row 49.

**IC-20 (a), regional providers as slot fillers: changed in part.** `architecture/plan.md` section 5's regional-fit scenario now "a store connects a local payment provider or courier through the extension points" (V-EXT-3; DRR-EXT-6). `fitness-test.md` L472-473 unchanged (consistent).

**IC-21 (a), the guard on the first market: changed** (made stale by the new row): `PLAN.md` section 1, step 5, section 9; `architecture/plan.md` section 6 ("the class first") and section 5A's risk row.

**IC-22 (a), Yemen as the first market: not changed.** The founder's intent of 29 October stands; not stale.

**IC-23 (a), S-02's question: not changed.** A done subject's record; row 49 settles the word. Its reliance on E1 is IC-4.

**IC-24 (a), the invoice and its submission: changed in part.** "Its tax authority's adapter" left `architecture/plan.md`'s table with the per-country column (IC-3). S-05 stays on the path by the filter.

## Counts
- Worklist (b), (c), (d): 16 findings. Changed: 15 (IC-1 to IC-15). Not changed: 1 (IC-16).
- (a) findings the new row makes stale: IC-19, IC-20, IC-21, IC-24, changed in part. IC-17, IC-18, IC-22, IC-23: not stale, not changed.
- All 24: 19 changed (wholly or in part), 5 not changed.

## Also changed, outside the findings' lines
- `architecture/plan.md` status line: one sentence on the 14 December alignment.
- `PLAN.md` section 11: one dated line with what it removes or weakens, its risk, and where that risk goes.
