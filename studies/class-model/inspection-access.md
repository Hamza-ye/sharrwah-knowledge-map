# Inspection of the access to observed-sh ([`studies/class-model/briefs/IN-access.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/IN-access.md))

**What this is.** The independent inspection of the access layer added by [`2e7f19d09b4fe4a383fb18e133247746f8cd7aaf`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/2e7f19d09b4fe4a383fb18e133247746f8cd7aaf) ([`method/sh_access.py`](../../method/sh_access.py), [`method/test_sh_access.py`](../../method/test_sh_access.py), the [`domain_keys.py`](../../method/domain_keys.py) change, [`studies/class-model/access/`](access)), against observed-sh at [`b22c71ed1065dea228b12ab9a43aa02d9eabaae6`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6) (the clone's HEAD, clean). I made none of the layer. Written 27 December 2026. Nothing in this repository or in observed-sh was changed; scratch copies, defect copies and scripts are under `/tmp/claude-0/s/175695490003/scratchpad/inspection-access/` (not kept). Every figure below is a fact measured by those scripts at the commits named, unless marked **reading** or **assumption**.

## Summary by check

| Check | What I did | What held |
| --- | --- | --- |
| 1. Coverage | Recomputed from [`index/structures.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structures.tsv) and `git ls-tree` at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6), with my own script; then measured, item by item, whether each read file is covered, and whether excluded files hold Shopify words the extract lacks | Every one of the 632 default rows, and every one of their 13,621 files, is read (12,289) or listed out (1,332), with no problem; every row and non-blank line of the 25,387 read files with items is covered by an item. But exclusions do leave out some Shopify words (IA-6) |
| 2. Fidelity | My own resolver (not `check_item`): 1,000 items, seed 51917, uniform over 4,343,880; plus 871 items stratified by form, unit and file kind, seed 777 | 1,000/1,000 and 871/871: the value at the key equals the item's value, its sha256 matches, every quoted line is in the source bytes. No duplicate locator among the 4,343,880 keys; every key pinned at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6); all 200 parts match [`extract-parts.tsv`](access/extract-parts.tsv); ten structures and both manual trees rebuilt byte for byte |
| 3. Tests catch what they claim | 14 defects in scratch copies of [`sh_access.py`](../../method/sh_access.py), suite run on each | The claims of DR-access 2.6 hold (coverage, newer, fidelity, build twice). Of 14 defects, the suite catches 8: 4 by its checks, 4 only by a stored snapshot of 6 parts. The build's own coverage gate catches 2 more. Nothing catches 4: the index, the listings, the tree's order (IA-7) |
| 4. Held-out recall | The brief's command, then my own scoring of the same lookups at three readings | @10: 6/20 by path, 2/20 by path and type; @20: 7/20 and 2/20 (the tool's figures, reproduced). Strictly, primary pointers on the expected path only: 1/20 at every level |
| 5. Nothing is fenced | Measured each of the three mechanisms in `lookup.sqlite` and an instrumented copy of `lookup()` | The per-structure spread and the per-group cap fence little (485 of 7,784 dropped matches are in a file no pointer names). The "once at the latest capture" listing does fence and mislead (IA-3, IA-5); the dropped words are not reported (IA-8) |
| 6. Newer-capture check | 20 keys, seed 20261227: 7 "the same value", 7 "changed", 6 "not there"; then all 156 changed or not there | 7/7 same hold; 7/7 changed hold literally; 6/6 "not there" are false in substance; over all rows, 7/7 "not there" and 48/149 "changed" are artifacts of matching by position (IA-1, IA-2) |
| 7. [`domain_keys.py`](../../method/domain_keys.py) | Structural test, then 316 sampled keys and all 7 affected keys resolved under the old and the new loop | No key's resolution changes; holds |
| 8. Reading guide | Each statement about observed-sh against [`README.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/README.md), [`docs/READING.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/docs/READING.md) (and [`AGENTS.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/AGENTS.md) rule 12, [`index/structures.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structures.tsv)) at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6) | Most are facts traced to those files; four are readings; five are inexact or contradicted (IA-9); the word counts hold |

## Findings

### IA-1 (blocking). The newer-capture check's "not there" is false for all 7 keys it gives

- **Evidence.** [`newer-captures.tsv`](access/newer-captures.tsv) has 7 rows "not there", all [`structures/shopify/admin-router/items.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-router/items.jsonl) keys pinned at observed-sh `e4984072…` (6) and `3cae5171…` (1), cited by DRT-ORD-24, DRR-CFG-5, DRR-CNT-10, DRA-CNT-1, DRA-CUS-4, DRA-EXT-21 and DRA-EXT-25. For each, the cited text (`"title":{"value":"Edit packing slip template"}`, `Switch to 3-year term`, `webhooks/*`, `development/enable`, …) is in the newer build, [`structures/shopify/admin-router-versions/router-f8fd1f4a1052/items.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-router-versions/router-f8fd1f4a1052/items.jsonl), at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6) (7/7).
- **Cause (fact, from the code).** `at_newer()` reads the newer path through `K.located()` with the key's own commit, so it looks for `router-f8fd1f4a1052` at [`e4984072`](https://github.com/Hamza-ye/observed-sh/commit/e4984072995bf730a98292a1903de1a49390229a)/[`3cae5171`](https://github.com/Hamza-ye/observed-sh/commit/3cae5171c5e61668ed801f65a2a4746844e909a4), where it does not exist (`git ls-tree` there lists only `router-dd413330f40a`). Even at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6) it could not match: a router row's `at` is a byte span of its build's script, and no `at` of the 13 superseded router folders is one of the default build's (0 of their 28,773 items find a place in it; IA-3).
- **Why blocking.** The check reports, and feeds to [`domain_impact.py`](../../method/domain_impact.py), that 7 cited routes are absent from the current build; an agent reading [`newer-captures.tsv`](access/newer-captures.tsv) would conclude Shopify removed them.
- **Fix.** Read the newer folder at the pinned commit (`COMMIT`), and match by the item's identity (a route's `id`; a schema type's and member's `name`), stating "the same", "changed", "moved" or "not there" of the item, not of the position.

### IA-2 (minor). "changed" mixes a moved member with a changed one

- **Evidence.** Of the 149 "changed": 74 are type rows (correct but coarse: any change in the type), 27 are the cited member changed, and 48 are member keys (`--in /fields/N`) where a different member now sits at index N and the cited member is unchanged at another index (e.g. DRF-ORD-67: `LineItem.merchantEditable` at `/fields/18` is unchanged at `/fields/19`; DRF-MKS-3: `Market.status` from `/fields/24` to `/fields/25`). Across the two 2026-10 captures, 399 member positions in 60 types hold a different member.
- **Fix.** As IA-1: match members by name within the type.

### IA-3 (blocking). The lookup pairs an older capture with a default item by position: wrong pairings, and router builds never shown

- **Evidence.** The `older` listing joins on (file, `at`, `--in`). A schema row's `at` is its index in the introspection, a changelog row's a position in the feed, a router row's a byte span. Measured at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6):
  - [`admin-graphql-schema/unstable`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/unstable) against `unstable@2026-10-31`: 3,913 of 3,941 type positions name a different type; [`storefront-graphql-schema/unstable`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/storefront-graphql-schema/unstable): 409 of 455. Example: `lookup "agentic external account"` shows `unstable@2026-10-31 … /data/__schema/types/28` (`AgenticExternalAccount`) with "older capture (changed): … [unstable/items.jsonl](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/storefront-graphql-schema/unstable/items.jsonl) /data/__schema/types/28", which is `AllDiscountItems`.
  - The changelog feed: of 7,597 shared positions in `leaves.jsonl`, 6,992 differ, and 6,493 of those older rows are in the newer feed at another position (entries shifted).
  - Routers: 0 of the 28,773 items of the 13 superseded router folders is ever listed (no shared `at`), and older items are not in the full-text index. 55 route ids are held only in older builds (e.g. `draftOrders:new`, `document-templates:list`); the lookup cannot point at them.
  - Only [`admin-graphql-schema/2026-10`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10) pairs correctly by type (12,251 of 12,267 places), with the 399 shifted members of IA-2.
- **Why blocking.** The lookup tells an agent that an older capture of a type "changed" when it is another type, and the reading guide (part 4) states "beside it the older capture's key at the same place, marked the same or changed" without the limit.
- **Fix.** Pair by identity (type and member names, a route's `id`, an entry's `guid` or link); index the text of older captures that no default item holds, or list it; until then, state in the guide which superseded folders pair correctly.

### IA-4 (blocking). The extract declares every value Shopify's ("platform"), and the lookup does not mark the capture's own words

- **Evidence.** [`extract.meta.json`](access/extract.meta.json) gives `value` origin `platform` for every item. 678,172 of 4,343,880 items (15.6%) are not, or not only, Shopify's words: 592,220 `records` (the capture's own records: e.g. `admin-live-events/…/connections.jsonl` and `occurrences.jsonl`, `storefront-page-responses/…/loads.jsonl`, Playwright's; READING, "Contracts": a file `view.rows` does not name holds "the capture's own records", fields "of origin capture"), 39,244 `index-table` lines ([`index/runs.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/runs.tsv), [`run-notes.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/run-notes.tsv), [`structure-notes.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structure-notes.tsv), [`visits.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/visits.tsv): observed-sh's tables and notes, README's Layout), 26,148 `run-record` items (`actions.jsonl`), 20,560 `rendering` items (READING: "ours: a reading of the source by the extractor").
- `print_lookup` labels an index table's group "runs" and prints no origin. Across the 47 known-answer queries, 11 of 470 top-10 groups were `index/` tables; for DR-ORD-8, rank 4 is [`index/structure-notes.tsv L137`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structure-notes.tsv?plain=1#L137), a capture note quoting Shopify second-hand ("…after 'A credit note will adjust y…"), printed like Shopify's own lines.
- **Fix.** Give each form its origin in [`extract.meta.json`](access/extract.meta.json) (platform, capture, agent, rule); print it with each pointer; consider keeping `index/` tables out of the Shopify index or in their own group.

### IA-5 (blocking). "The same words at N other places" folds places whose values differ, and names at most 10

- **Evidence.** The index keeps one item per structure for the same strings and trail; `words_of()` reads only strings, so numbers, booleans and null are outside the signature. Of 1,747,616 listed places, 841,443 have a sha256 other than the shown item's. Sampling 40 per structure, the difference is a non-string value in about 4,400 places of Shopify-valued structures (estimate), besides the row's `at`. Examples: `pricing-page-data` folds a country's `/annual_price/amount` 696 with another's 588; `shop-request-details` folds stores whose `abandonedCartRecovery` is true with stores where it is false; `admin-betas` flag values; webhook payload quantities. Separately, 9,728 items have more than 10 other places: 1,075,863 places are counted but not named.
- **Why blocking.** An agent shown one country's price or one store's features, "the same words at N other places", has no cue that Shopify's values differ there.
- **Fix.** Fold only identical values (the value's sha256 without `at`), or say "the same strings; values differ at k places"; write every place to a file the output names, or add an option that lists them.

### IA-6 (minor). Exclusions leave out some Shopify words that no extracted file holds

- **Source copies (476 in default folders).** Their reason, "its units are the views' rows (… view.omits)", is faithful to observed-sh's contracts, but the views omit, by contract, text the sources hold. Measured over the 448 of the 477 listed copies (one of them in a superseded folder) that are HTML, JSON, XML, YAML or text, holding 257,174 text units: 3,227 distinct units of 8+ characters are found nowhere in the 4.3 million items. An upper bound: most are site chrome outside `<main>`, ARIA syntax, or my parser's artifacts (the SSE lines of `sidekick-message-streams`, the YAML keys of `theme-check-rules`). Verified absent from the extract and present in the source:
  - [`dev-nav/shopify.dev_docs_agents/source.html`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/dev-nav/shopify.dev_docs_agents/source.html): page text outside the nav ("skill helps agents apply UCP best practices against each merchant's live schema.");
  - [`account-organization/accounts.shopify.com@security/source.html`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/account-organization/accounts.shopify.com@security/source.html): "Log out all devices?";
  - `com-llms/*/source.txt`: the blockquote and closing lines;
  - `editions`: "150+ updates. Nothing new, everything improved.";
  - `admin-main-nav`: "Help me find a business idea".
- **[meta.json](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/account-organization/accounts.shopify.com@security/meta.json) (632).** The reason "not Shopify's words" contradicts observed-sh's [`capture/fidelity.py`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/capture/fidelity.py) (docstring, `META_OWN`): fields outside `META_OWN` (`title`, `caption`, `held`, `page_data`, …) "state what a source states". 245 default folders have them. Most of their text is also in the views (by title segment, 10 of 156 segments of 12+ characters are absent, mostly Rails at Scale post titles), so the loss is small.
- **The 2 PDFs** (`shipping-label-documents`): correctly listed; no text form is held.
- **Fix.** Correct the meta.json reason and extract `title` and `caption`; for source copies, extract the text outside the views as its own form, or list each copy's `view.omits` in [`shopify-excluded.tsv`](access/shopify-excluded.tsv), so the gap is visible.

### IA-7 (minor). The tests check the committed outputs, not the code that writes the exclusions, the index, the listings or the tree

The suite holds what DR-access 2.6 asks. But of 14 defects, it catches 8 (4 of them only through a stored snapshot); the build's own coverage gate catches 2 more, and nothing catches 4. Each defect was put in a scratch copy of [`sh_access.py`](../../method/sh_access.py), and [`test_sh_access.py`](../../method/test_sh_access.py) was run against it:

| Defect | Suite | Caught by |
| --- | --- | --- |
| D1 a folder with no text no longer listed out | pass | the build's coverage gate (2 problems, emulated); not the suite |
| D9 a source copy skipped without a row | pass | the build's coverage gate (2 problems); not the suite |
| D2 a text item keyed one line late | fail | only the snapshot: 6 parts compared with [`extract-parts.tsv`](access/extract-parts.tsv) |
| D2b a JSON Lines row keyed one row late | fail | only the snapshot |
| D3c every item written `default` yes (a superseded folder read as current) | fail | only the snapshot |
| D11 every other row dropped | fail | only the snapshot. Regenerated by the defect, the extract passes fidelity (14/14) and coverage: nothing checks a file's items against its rows |
| D3a superseded folders indexed as current | pass | nothing (emulated: 26 of 29 router pointers into superseded folders, output still "bounded") |
| D3b the newer check reads superseded folders as current | fail | test_newer |
| D4 coverage ignores files | fail | test_coverage |
| D5 fidelity skips the sha256 | fail | test_fidelity |
| D6 the same-words places dropped | pass | nothing |
| D7 the older-capture listing dropped | pass | nothing |
| D8 the manual tree's children reversed | pass | nothing (regenerated: 0 test failures, order differs) |
| D10 a cut line not marked … | fail | test_lookup |

**Fix.** Build a small shadow registry (a superseded folder, a source copy, a PDF) end to end in the tests: assert the exclusions, older items absent from the index and listed beside their default, the same-words places, the tree's order against the menus; and add to `coverage` a per-file check that items cover every row and line (the check of section 1 below).

### IA-8 (minor). Query words are dropped silently

- **Evidence.** `terms_of()` drops a stop list that includes "out", "not", "only", "before", "after", "until", "own", "off" and "up"; every single letter ("X", "Y" in Shopify's "Buy X get Y"); and the class names, on the stated ground "in every source". That ground is false: in `lookup.sqlite`, "shopify" is in 1,049,488 of 2,531,465 items, "woocommerce" in 2,330, "bigcommerce" in 2,667.
- For `lookup "import products from WooCommerce"`, the terms are "import products", and the Help Center's "Migrate from WooCommerce" (`/en/manual/migrating-to-shopify/migrating-from-woocommerce`) is not in the top 20.
- In the held-out rows, DRT-INV-5 loses "out" (of "out-of-stock") and DRS-INV-1 is left with "stock". The output prints the kept terms, never the dropped ones, and the places raised by the pairings (`raised_places`) are counted in `--json` but never named.
- **Fix.** Print the dropped words; keep the class names and the words that carry meaning in Shopify's own terms; name the raised places.

### IA-9 (minor). Reading guide statements that are inexact or contradicted (details under check 8)

- Part 1 says the lookup "finds and fences nothing", and part 4 says "beside it the older capture's key at the same place", both contradicted by IA-3, IA-5 and IA-8.
- Part 5 says "`value` is Shopify's bytes": not so for the forms of IA-4.
- Part 3 merges the sitemap and navigation statuses (READING: `not-attempted` is the sitemap's only, `listed` navigation's only) and omits the admin-control, webhook-topic-cli and webhook-received-other statuses.
- Part 4's default omits READING's "or the latest capture where none did".
- Part 1 cites README's "Starting points" for the registry's columns, which are in its Layout table.

### IA-10 (minor). The known-answer set weakens the recall measure (not the layer)

- All 8 schema rows name [`admin-graphql-schema/2026-10/items.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl), a superseded folder. So under DR-access 3's letter (a pointer whose path is expected), recall is 1/20 at every level, and the tool's figures count the older-capture and same-words keys listed beside a result. That reading is fair here: it equals mapping the expected path to its newer folder, since the 2026-10 captures share type positions.
- The path level is weak for the schema: any of 3,716 types in one file counts, and 5 of the 6 @10 path hits are another type.
- Three rows' `expected_evidence` cite paths not in `expected_paths`: DRF-STO-7 (`account-setup.md`, which ranks 6, a hit if counted), DRR-PAY-54 (the schema, rank 5 by path) and DRA-PAY-11.
- **Fix.** Name the default folder, or both, in `expected_paths`; include every path the evidence cites.

### IA-11 (minor). The widening did not generalise to the held-out rows

Diagnostic, with the tool's own `--no-widen`:

| Recall, path and type | Widened (default) | Not widened |
| --- | --- | --- |
| @10 | 2/20 (DRF-PAY-31, DRR-PAY-1) | 2/20 (DRR-PAY-1, DRT-MKT-5) |
| @20 | 2/20 | 3/20 (adds DRF-ORD-106) |

Widened terms are often off topic: "draft sent" for an invoice, "payments payout" for identity verification, "inventory topic" for shipment history. Reading: the pairing statistics carry the domain records' co-occurrences, not Shopify's synonyms. **Fix.** Report widening's effect on held-out rows before it stays the default.

### IA-12 (minor). The manual tree's top level is the tool's order, not Shopify's

The root list merges three menus' tops (affiliates, the manual, partners: 43 nodes) in the order they are first seen. No menu states that order. `tree --check` reports 0 opposite pairs, and 17 (en) and 18 (ar) parents whose menus list different children, merged by union. **Fix.** Hold each menu's tree apart, or say so in the file.

## Held-out recall

`SH_ACCESS_HELD_OUT=yes python3 -I method/sh_access.py recall --set held-out`, at the defaults (widened, top 20):

| | by path | by path and type |
| --- | --- | --- |
| recall@10 | 6/20 | 2/20 |
| recall@20 | 7/20 | 2/20 |
| into default folders only (the tool's second figure) | 1/20 at every level | 1/20 |

My own scoring of the same lookups (top 50) reproduces these. Primary pointers on the literal expected path only give 1/20; mapping a superseded expected path to its newer folder gives the tool's figures (IA-10). The type-level hits are DRF-PAY-31 (rank 2) and DRR-PAY-1 (rank 6). For the development rows, the builder's [`recall-development.tsv`](access/recall-development.tsv) gives @10 8/27 and 4/27.

**Diagnostic (reading).** The index holds the answers: asked in Shopify's own words, taken from each row's evidence, 16 of the 18 missed places rank in the top 20, 11 of them at rank 1 or 2. Not reached even then: DRA-PAY-11 and DRR-ORD-506. The misses are of vocabulary and ranking, not of extraction.

Each miss. "Tool" is `cause()`'s word; "path @k" is a path-only hit at rank k.

| Row | Tool | My reading |
| --- | --- | --- |
| DR-ORD-8 | term not reached (holds invoice, note, store) | The domain's framing ("grouping", "document", "buyer") against Shopify's "VAT invoices" (rank 1 when asked so). App Store listings on invoices outrank it; the widened "draft sent subscription" adds noise |
| DRA-EXT-67 (path @27) | term not reached | "signed-in user's identity, profile" against Shopify's `QueryRoot.currentStaffMember`, "the staff member making the API request". Vocabulary |
| DRA-PAY-11 | term not reached | Many pages on local currency compete; even Shopify's words ("display prices in local currency, currency customization") miss the top 20. Ranking |
| DRA-STO-3 | ranked below | The fact sits on a password-reset page (Stripe's verification portal). The widened "payments payout" pulls toward Shopify Payments' legal pages |
| DRA-STO-36 (path @39) | ranked below | "shipment history" against `fulfillmentEventCreate`: one of the many members of `Mutation`; rank 11 even in Shopify's words |
| DRF-CHN-19 (path @3, `Product`) | ranked below | "product listings" against Shopify's `ProductResourceFeedback`. Vocabulary |
| DRF-INV-35 | term not reached | Near miss: the sibling page `inventory-counts/performing-and-reviewing-counts` is rank 2. The hit counts one page only |
| DRF-ORD-106 | ranked below | Widening hurt: a hit at 16 without it; "url create edit draft" pull toward draft orders |
| DRF-STO-7 (path @9, type @29) | ranked below | `ShopifyPaymentsAccount.bankAccounts` sits deep in a large type. The evidence's other page, `account-setup.md`, is rank 6 but not in `expected_paths` (IA-10) |
| DRR-ORD-31 | term not reached | The domain's trigger ("completed or restored") is not Shopify's ("when orders are placed"). Results go to draft orders, "completed" and the widened "draft sent" |
| DRR-ORD-506 (path @1, another type) | term not reached | "return shipment, branch" against `ReverseFulfillmentOrderLineItem`, `FulfillmentOrder.assignedLocation`; not in the top 20 even in Shopify's words. Ranking among similar schema types |
| DRR-ORD-525 | ranked below | Neighbouring pages (carrier services, third-party calculated rates) outrank the long page whose one section holds the fact |
| DRR-PAY-54 | ranked below | Rank 1, Shopify's exchange-rates note, arguably answers the query. The expected gift-card page is narrow (IA-10) |
| DRR-PAY-68 | term not reached | A name that looks alike: the domain's "balance" meets the product Shopify Balance (its payout-accounts page is rank 4), not Shopify Payments' account setup |
| DRS-INV-1 (path @11) | ranked below | "in" dropped (IA-8): "stock" alone; Shopify's word is `availableForSale` |
| DRS-PAY-27 | term not reached (holds none) | A name that looks alike: "frozen" meets Shopify's "frozen store" billing page (rank 1); Shopify's word is "hold" |
| DRT-INV-5 | term not reached | "out" dropped (IA-8); Shopify's "Out of stock products can be displayed, hidden or placed last" is rank 1 in its own words |
| DRT-MKT-5 (path @3, another discount type) | ranked below | "X", "Y" dropped; a type hit at 4 without widening. Widening hurt |

## The checks in detail

### 1. Coverage

- **The registry at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6).** 649 rows and 198 structures. 632 rows are `yes` and 17 `no: <newer folder>`: the Admin API's 2026-10 and unstable, the Storefront API's unstable, the changelog feed, `admin-router` and 12 `admin-router-versions` folders. No registry folder is nested in another. One file under `structures/` is in no folder: [`structures/README.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/README.md) (observed-sh's).
- **Default rows:** 630 extracted, and 2 folder exclusions (the two `shipping-label-documents` PDFs).
- **Files in default folders:** 13,621. 12,289 read; 1,332 left out: 632 meta.json, 476 source copies, 222 protobuf `.bin` (their renderings are extracted), 2 PDFs. 0 problems.
- **Items against the files' content.** 172 files read with 0 items are all empty. 3,326 step texts with 0 items are one byte. For each of the 25,387 files with items, I compared items with content: every non-blank line of each text file, every row of each JSON Lines file (as distinct row locators) and every leaf of each JSON document is covered. The one exception is the header line of the four `index/` tables, which is skipped by design.
- **The 17 superseded folders' 46 files:** all read or listed.
- **Judging the reasons:** IA-6.

### 2. Fidelity

- **My own resolver.** `git show` at the commit, my own reading of `meta.json` `view.rows` to tell a view, the row whose `at` equals the locator (with a check that it is unique), or the line from 0, then `--in`. It compared the value at the key with the item's `value` for equality, the sha256, and every line of every string of the item, found in the source bytes.
- **Seed 51917, 1,000 items:** 0 failures. By form: 451 view rows, 350 view members, 138 records, 18 file members, 13 file lines, 10 index-table lines, 10 run records, 4 step texts, 4 renderings, 2 sources.
- **Seed 777, stratified:** up to 40 items in each of the 28 combinations of form, unit and file extension, 871 in all: 0 failures. Among them: Markdown, YAML, Liquid, GraphQL SDL, HTML and TSV text; view rows whose `at` is empty; `.json` members; renderings.
- **Also:** no two keys share a locator; all 4,343,880 keys name [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6); all 200 parts' sha256 equal [`extract-parts.tsv`](access/extract-parts.tsv). A rebuild from the commit of 10 structures (among them `admin-graphql-schema`, `admin-api-state`, `product-taxonomy`, `dev-changelog`, `admin-router-versions`, `legal-documents`) and of both manual trees gave the same bytes.

### 3. Tests

The defects and their results are in IA-7's table. The unmodified copy passes, in 7 s. The suite reads the built extract and `lookup.sqlite`; `test_build_twice` rebuilds 7 structures (6 parts) and compares them with the committed sha256. That comparison is the only thing that catches defects D2, D2b, D3c and D11.

### 4. Recall

Above.

### 5. Nothing is fenced

- **Once, at its latest capture.** The index keeps 2,531,465 items, and 1,747,616 other places of the same words, listed first 10 beside them. Folding places whose values differ: IA-5. Superseded folders: 64,799 items, listed only by position: IA-3. Reading: the "latest capture" across API versions is the latest-captured folder, not the latest version (e.g. the 2026-10@2026-11-10 schema is shown and 2027-01 listed beside it); this is visible in the output and reachable.
- **The per-structure cap.** A 0.85 decay per group of the same structure: in the 47 known-answer queries' top 10, at most 4 groups came from one structure. Groups pushed down stay reachable with `--top` up to 50; the output never says how many results lie beyond.
- **The per-group cap.** 3 pointers a group, and one a file in a page's group: in those queries, 7,784 matching items in shown groups were not listed. 7,299 are in a file a listed pointer names; 485 are in another file of the same page's forms, which no pointer leads to.
- **Dropped words:** IA-8.

### 6. Newer captures

- **The sample:** 20 keys, seed 20261227, read in both folders at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6).
- **"the same value"** (DRT-CUS-14, DRA-STO-12, DRT-PAY-8, DRE-CAT-3, DRA-CNT-5, DRF-CNT-8, DRF-CAT-46): all 7 hold, the same type and member in both.
- **"changed"** (DRQ-ORD-5, DRF-ORD-67, DR-PAY-5, DRF-MKS-3, DRF-MKT-28, DRF-PAY-26, DRF-MKT-2): all 7 hold literally (the value at the same place differs). In 2 of them, DRF-ORD-67 and DRF-MKS-3, the cited member is unchanged one index on (IA-2).
- **"not there"** (DRT-ORD-24, DRA-EXT-21, DRR-CFG-5, DRR-CNT-10, DRA-CUS-4, DRA-EXT-25): all 6 are false in substance (IA-1). Nor do these keys resolve in the cited folder at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6): they are line pointers of an older shape of [`admin-router/items.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-router/items.jsonl), which held 1,364 lines at [`e4984072`](https://github.com/Hamza-ye/observed-sh/commit/e4984072995bf730a98292a1903de1a49390229a) and holds 171 rows keyed by span today.
- **Every row of the 1,103:** of the 947 "the same value", 867 are members and 80 type rows; for the 149 "changed" and the 7 "not there", see IA-2 and IA-1.

### 7. The [`domain_keys.py`](../../method/domain_keys.py) change

- **Structural.** At [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6) there are exactly four `meta.json` two levels below the top: [`structures/shopify/admin-route-titles-en`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-route-titles-en), `admin-router`, `signup-router` and `store-picker-router`, each a registry folder with no labelled folder under it. The new stop at `structures/<platform>/<structure>` can therefore change `view_rows` only for files directly in those four folders; for a labelled structure the walk finds the label's [`meta.json`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-route-titles-en/meta.json) first, as before.
- **The sample.** All 1,715 observed-sh keys in the domain records (1,706 labelled, 7 unlabelled, 2 under [`raw/`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw)). From the labelled ones I drew, with seed 4242, up to 5 per structure (28 structures) plus 200 at random: 316 keys. I resolved each with the old loop (`>= 3`) and the new one, through `located()`. 316/316: `view_rows` the same, the value the same, the key holds.
- **The 7 unlabelled keys** (all `admin-router`, at [`e4984072`](https://github.com/Hamza-ye/observed-sh/commit/e4984072995bf730a98292a1903de1a49390229a) and [`3cae5171`](https://github.com/Hamza-ye/observed-sh/commit/3cae5171c5e61668ed801f65a2a4746844e909a4)): `view_rows` changes from False to True, but resolution is the same, through the fallback for "rows held before the view had `at`". All 7 hold.
- **Reading (pre-existing, widened by the change).** `view_rows` reads the observed-sh working tree's `meta.json`, not the key's commit, and caches the answer. The result holds while the clone's checkout is [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6) (it is, clean); a moved checkout could change how an older key resolves.

### 8. The reading guide

The word counts (456, 337, 290, 395, 235) hold by `wc -w`, headings included.

**Facts traced to the named files:**
- **README.** What is not held is in [`docs/GAPS.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/docs/GAPS.md) (Starting points). The "By question" table names the files for each question. The registry's columns are in the Layout table, not in "Starting points" as cited. Structure ids, labels and shapes are finding aids (lines 8-9). `run-notes` and `structure-notes` are the capture's notes (Layout).
- **READING, lines 432-440 and 464-664 ("One fact, several forms").** Each kind's instance command. The forms of a published page, and that Arabic is held only as HTML (lines 591-595; that `routes-en.jsonl` holds loader data is not in README or READING). An API's latest capture as its default (618-619). A GraphQL call's `answers.jsonl` with `answers/` (464). A step's `actions.jsonl` and `text.txt` (535-537, 579). A route's build by its import map (554-555).
- **READING, lines 408-428 ("Names that look alike"):** all five entries.
- **READING, lines 351-371 and 372-390 ("How to cite").** The locators by kind, lines as `sed` counts them, the sha256 forms, "a line number is not enough for JSON" (726 KB, a router route one line), and `check.py --cite`'s exit codes 0, 1 and 2 with its `later` line. The setup it needs is in README, "Getting it".
- **READING, lines 213-289 ("Status words").** Run statuses and `run-statuses.tsv`. The fetched-address classes. The admin-route, admin-mutation and webhook-topic statuses. `unjudged` and `build_miss`. The inventory's statuses. "Verified".
- **READING, lines 183-207 ("Defaults").** The same thing, the latest complete capture, older folders pinned, any other folder its own default, the router's default as the build first loaded latest.
- **The registry.** "17 of 649 folders name a newer one", with its list: [`index/structures.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structures.tsv) at the commit; READING lines 196-198 name the same groups.
- **Judgements ([AGENTS.md](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/AGENTS.md) rule 12; READING lines 265-273).** A judgement is made against the capture its evidence names; otherwise `unjudged`; `judged_by` evidence or current.
- **READING, lines 126-136 and 291-349 ("Structures", "Contracts").** A view row as its source states it, `source.*` the platform's bytes, renderings the extractor's, the contract's fields and origins, `deferred` never verified.
- **[AGENTS.md](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/AGENTS.md) rule 2:** credentials held as captured.

**Readings, not stated in those files:**
- "observed-sh offers no search of its own".
- "the row's other fields are Shopify's unless its contract says otherwise". Broadly supported by READING lines 321-327, but a file `view.rows` does not name holds the capture's records.
- "Not a status of Shopify's … never from the ledger".
- "For this work: … re-read the newer folder where the check says changed".

**Inexact:** part 3's merged ledger list, and part 4's omitted clause (IA-9).

**About this repository's tool, and contradicted by the measurements:** part 1's "fences nothing" (IA-3, IA-5, IA-8), part 4's older-capture listing (IA-3), part 5's "`value` is Shopify's bytes" (IA-4).

## Tokens

I cannot see my token count. **Assumption:** a rough estimate from the work done (the script read once, about 90 tool calls, outputs mostly kept short) is 8 to 12 million tokens, within the brief's estimate.

**Measured by the coordinator** ([`method/count_tokens.py`](../../method/count_tokens.py) on this inspection's transcript, 27 December): 31.3 million tokens over 119 requests. That is past the brief's estimate of 8 to 15 million and its stop line of 20 million, and the assumption above is wrong.

## Re-check, 27 December

**What this is.** The re-check of IA-1, IA-3, IA-4 and IA-5 ([`studies/class-model/briefs/IN-access-recheck.md`](briefs/IN-access-recheck.md)) against the corrected layer at [`87610fdb`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/87610fdb471ca849e250bd865993b06402a72302) (the repository at [`33f95c48`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/33f95c48eacb72a1126962ab8a1aa23f93121d9a); `git diff 87610fdb 33f95c48` changes no file of [`method/`](../../method) or [`studies/class-model/access/`](access)), with the built extract, `same-value-places.tsv` and `lookup.sqlite` in the working tree, and observed-sh at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6) read from git objects. I made none of the layer and none of its corrections. Scripts and scratch copies are under `/tmp/claude-0/s/175695490003/scratchpad/recheck/` (not kept). Every figure is a fact measured by them at those commits unless marked **reading** or **assumption**.

**The inspector's scripts, and what I changed in my copies.**
- `newer6.py` became `ia1.py`. It now reads the cited key at its own commit (`newer6.py` read both folders at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6)), matches by identity (a type's name, a member's name within its list, a route's `id` at any depth) instead of by position, adds the outcome "moved", and runs over every row before drawing the sample.
- `fid.py` became `fid2.py` and `cov.py` became `cov2.py`. In both, only the paths to the registry and to the inspector's `git ls-tree` dump were made absolute.
- `sample.py`'s uniform draw became part of a single pass over the extract (`ia45.py`).
- New scripts: `ia45.py` (every item, every folded place, the index's tables), `ia3.py` and `fin.py` (older captures), `ia4.py` (origins against observed-sh's statements) and `look.py` (printed lookups).

| Finding | Verdict | Measurement |
| --- | --- | --- |
| IA-1 | Fixed | 0 rows "not there". My own resolver agrees with all 1,103 outcomes and finds the 7 router keys by route id. The seeded sample agrees 20 of 20 |
| IA-3 | Fixed | No listing pairs items. All 28,773 items of the superseded router builds can be reached, and so can all 64,799 items of the superseded folders |
| IA-4 | Fixed | Each item states an origin. None of the four mislabelled forms states platform alone. 2,911 sampled items agree with observed-sh's own statements, and none differs |
| IA-5 | Fixed | Of all 1,180,642 folded places, 0 differ in value from the item shown. Each place is listed in a file the output names, by line range |

### IA-1: fixed

- **The table.** [`newer-captures.tsv`](access/newer-captures.tsv) has 1,103 rows: 947 same, 48 moved, 108 changed and 0 not there. Of them, 1,096 cite [`admin-graphql-schema/2026-10`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10), read in `2026-10@2026-11-10`. The other 7 cite `admin-router`, read in [`admin-router-versions/router-f8fd1f4a1052`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-router-versions/router-f8fd1f4a1052).
- **All rows, by my own resolver.**
  - Each cited key holds at its own commit (1,103 of 1,103, sha256).
  - Each `newer_key` holds at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6) and is the item I matched by identity (1,103 of 1,103).
  - My outcome equals the tool's in every row: 947 same, 48 moved, 108 changed. The 48 moves are the 48 that IA-2 counted.
- **The sample.** Seed 20261227, drawn by outcome. All 20 agree, each matched in both folders:
  - same (7): DRS-ORD-39, DRT-PAY-8, DRS-ORD-507, DRR-ORD-28, DRT-CNT-6, DRE-INV-9 and DRE-CAT-2;
  - moved (6): DRF-ORD-69, DRF-ORD-60, DRF-INV-45, DRF-MKS-6, DRF-ORD-518 and DRF-ORD-62;
  - changed (7): DRA-CNT-1, DR-INV-3, DRF-PAY-26, DR-PAY-5, DRF-ORD-68, DRE-CNT-4 and DRF-CAT-21.
- **The 7 router keys that IA-1 found false.** DRT-ORD-24, DRR-CFG-5, DRR-CNT-10, DRA-CNT-1, DRA-CUS-4, DRA-EXT-21 and DRA-EXT-25 are each found by route id, as exactly one route of `router-f8fd1f4a1052`. The routes are `packing-slips`, `settings:plan:shop_plus_self_renewals`, `content:parent`, `metafield-definitions:definition-create`, `customer:bulk-edit`, `notification-settings:webhooks` and `apps:development_enable`. All 7 are now "changed". What that word means for them is IR-1.

### IA-3: fixed

- **No pairing.**
  - What `lookup()` returns has no older-capture listing. Each result carries `rank`, `structure`, `file`, `group`, `pointers` and `unlisted`. Each pointer carries `default`, `key`, `origin`, `origin_from`, `quotes`, `same_value_at`, `same_value_places` and `score`.
  - The index folds two places only by `same_value()`: their structure, unit, origin, trail, member key and value bytes, with no position.
  - Of the 1,180,642 folded places, 50,240 are in superseded folders. All 1,180,642 hold the value of the item shown (IA-5, below).
- **The inspector's example.** `lookup "agentic external account"` shows `unstable@2026-10-31` `/data/__schema/types/1710` and `/types/28` as pointers of their own, with nothing paired with them.
- **Reachability.**
  - The 13 superseded router folders hold 28,773 items of the extract:
    - 14,311 are pointers in the index, each printed as "an older capture" with its registry default;
    - 14,462 are folded into a shown item of identical value, each a line of `same-value-places.tsv`;
    - none is neither.
  - Across all 17 superseded folders: 64,799 items, of which 14,559 are indexed and 50,240 listed.
  - 34 route ids are held only in superseded builds, by my count: every object with a string `id`, at any depth of a build's rows, at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6), less the default build's. For each of the 34, an indexed item of a superseded build matches the id as a full-text phrase.
  - `lookup "document-templates list"` ranks a pointer into `router-02c37587751a` first, marked with its default `no: …router-f8fd1f4a1052`.
- **A discrepancy I did not reconcile.**
  - The inspection counted 55 such ids and named `draftOrders:new` among them. By my measure, `draftOrders:new` is in the default build.
  - **Reading:** the two counts define a route differently, and the inspection does not state its definition. Either way, every item of the older builds can be reached.
- **The guide.** [`reading-guide.md`](access/reading-guide.md) now states that an older capture's item "is its own pointer, marked with its registry default", and that "nothing pairs it with another item" (lines 21 and 78).

### IA-4: fixed

- **The origin field.** Every item carries `origin` ([`extract.meta.json`](access/extract.meta.json), its `by_form`). The extract holds 4,344,067 items. The inspected build held 4,343,880; the difference is the 187 new `meta` items (`meta.json` title and caption).
- **The four forms IA-4 found mislabelled, over every item:**
  - records: 591,454 state capture and rule, 754 capture, and 12 rule;
  - index tables: 37,700 state platform, capture and rule, by column, and 815 agent and capture, and 729 capture and rule;
  - run records: 26,148 state capture;
  - renderings: 20,560 state rule.
  None of them states platform alone.
- **Against observed-sh's own statements at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6).** I drew 3,000 items, seed 20261228, uniform over 4,344,067. My own reading of each file's statement was:
  - a view's `meta.json` `contract.fields`, each field's origin, else `*`;
  - an index table's sidecar `index/<table>.meta.json` `schema.fields`;
  - READING's rules for a capture's records, run records and renderings ("ours: a reading of the source by the extractor", READING lines 135-136).

  On that reading, 2,911 items agree and none differs: 2,441 views, 410 records, 27 index-table lines, 20 renderings and 13 run records. Not checked: 89 items, each stated as platform (77 verbatim copies, 8 step texts and 4 sources).
- **The output.** `print_lookup` prints each pointer's origin with where it was read. For example, [`index/run-notes.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/run-notes.tsv) lines print "capture: run_id; agent: note", and [`index/visits.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/visits.tsv) lines print "platform: route_id, lang, translations; capture: …; rule: …". An index table's group is printed "(no structure: <file>)", no longer "runs".
- **The inspector's own example.** The DR-ORD-8 query, "VAT invoices", no longer ranks [`index/structure-notes.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structure-notes.tsv) in its top 10, so that pointer was not printed again.

### IA-5: fixed

- **No place of a different value is folded.** I compared every line of `same-value-places.tsv`, 1,180,642 places, with its shown item, each value written as my own compact JSON, with a whole row's `at` set aside. 0 differ. Among them are the inspection's examples: `pricing-page-data` (4,281 places), `shop-request-details` (149) and `admin-betas` (838), each with 0 differing. The inspection found 841,443 of 1,747,616 places differing.
- **Every folded place is listed.**
  - The file's 1,180,642 place keys are distinct. Each is an item of the extract, and none is also a shown key.
  - The extract's 4,344,067 items are the 3,163,425 indexed plus those 1,180,642.
  - In the index, `folded` has 1,180,642 rows, and the 298,479 rows of `places` sum to 1,180,642.
  - Each `places` row's line range is exactly one block of the file, sharing one shown key (298,479 of 298,479). In 500 rows drawn with seed 5, the block's shown key names the indexed item's file and sha256 (500 of 500).
  - The file's `default` column equals each place's own (1,180,642 of 1,180,642).
- **The output names them all.** `print_lookup` prints "the same value at N other place(s), each listed at same-value-places.tsv La-Lb", with no cap of 10. For example, `pricing-page-data`'s `/ca/pricing` row prints 9 places at L797699-L797707.

### What the inspection found holding, after the fixes

- **Fidelity.** The inspector's `fid.py` (only a path changed) on the 3,000 items of seed 20261228 found 3,000 that hold, 0 failures and no duplicate `at`.
- **Keys.** 4,344,067 keys, none duplicated, all pinned at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6). Every part's sha256 and item count equal [`extract-parts.tsv`](access/extract-parts.tsv).
- **Coverage, by the inspector's `cov.py`.** 630 default folders are extracted, 2 are excluded, and there are 0 problems. 12,476 files are read and 1,145 left out (it was 12,289 and 1,332: the 187 `meta.json` now read for their title and caption). 172 files are read with 0 items, as before. The one orphan is [`structures/README.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/README.md), and all 17 older folders are present.
- **Not re-run:** the test suite, recall, the tree rebuild and the [`domain_keys.py`](../../method/domain_keys.py) check.

### New problems

- **IR-1 (minor). The 7 router keys' "changed" compares the output of two extractors.**
  - **The cited rows.** The rows at [`e4984072`](https://github.com/Hamza-ye/observed-sh/commit/e4984072995bf730a98292a1903de1a49390229a)/[`3cae5171`](https://github.com/Hamza-ye/observed-sh/commit/3cae5171c5e61668ed801f65a2a4746844e909a4) were written by that commit's [`capture/structure-router.mjs`](https://github.com/Hamza-ye/observed-sh/blob/3cae5171c5e61668ed801f65a2a4746844e909a4/capture/structure-router.mjs). It adds `parent`, `position` and `array_offset` (its lines 61 and 122), and holds a function as `{function: true, imports: […]}` (lines 9 and 70).
  - **The newer build.** Its contract at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6) holds a function as `{"$expr": its source text}` and nests a route's children.
  - **DRR-CNT-10 (`content:parent`).** Every field both rows hold is the same: `eligibility`, `icon`, `id`, `path`, `resource`, `section`, `sliceId` and `sliceName`. The only differences are `position` and `array_offset`, written by the old extractor, and `children`, the new nesting. The row is still "changed".
  - **The other 6.** Each differing field is function-valued (`loader`, `component`, `action`, `titleLoader`, `form`) and held in the two encodings, besides fields only the old extractor writes. DRT-ORD-24's detail, for example, is "only in the cited: parent, position, array_offset, model, action, component".
  - **Reading:**
    - The chunk names inside those values differ (e.g. `RenewOverviewPage-5fa04283…` against `RenewOverviewPage-dc8c0a630d9…`), so the build's code did change.
    - Nothing the 7 routes state as title, path, section or eligibility differs.
    - The error leads to re-checking, never to hiding a change, and the `detail` column names the fields.
  - **What would remove it:** compare only the fields both shapes hold in the same encoding, or state "differs only in the capture's shape". Fixing it is not this re-check's job.
- **IR-2 (minor; it predates the corrections). `newer`'s last summary line calls every cited id "changed".**
  - **What it prints:** "1103 key(s) in 759 domain row(s) cite a superseded folder; fed to [domain_impact.py](../../method/domain_impact.py): 759 changed id(s), 67 decision(s) rest on them".
  - **What it counts:** the union over every key, the 947 "same" included (`changed |= I.by_key(x[3], every)`, already at line 1220 of [`2e7f19d0`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/2e7f19d09b4fe4a383fb18e133247746f8cd7aaf)'s and of [`0321e9bd`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/0321e9bd630191e441a1901ba474fc3377977928)'s [`sh_access.py`](../../method/sh_access.py)).
  - **The measured figure** is on the line above it: 95 ids, with 53 decisions resting on them. An agent reading the last line would take 759 ids as changed and 67 decisions as affected.

### Tokens

**Assumption:** I cannot see my count. At about 17 tool calls and the brief's rate of about 280,000 tokens a request, that is about 5 million, within the brief's 7 million.
