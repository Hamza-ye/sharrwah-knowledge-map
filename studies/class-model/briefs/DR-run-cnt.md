# Run sheet: custom data (`cnt`)

**Not a current instruction (27 December).** This brief was written before the frame now under change (`STATE.md`, "Resume here", item 0). Read it as a record; a step that runs it again first reviews it under the new frame.


Read with `DR-domain.md`, which this sheet completes. Selection: `select/cnt.tsv`, `select/cnt-parts.tsv`. The records are the coordinator's. Corrected after inspection DRE (`studies/class-model/inspection-DRE.md`).

## Parts and records

| Part | Records |
| --- | --- |
| `CNT` | DR-CNT-1 the custom field: its definition and its value, on the records it is attached to (a grouping: each platform's records stay apart, joined only on a basis; where a platform keeps the definition and the value as records with their own ids, each has rows of its own, and the value's link to its definition is a relation field); DR-CNT-2 the custom record type and its entries, where a platform holds one (a grouping, as DR-CNT-1) |

## Who owns an item that touches two parts or hubs

- A custom field already written on a record stays where it is: the customer's custom fields (DRF-CUS-30), an option linked to a metafield (DRF-CAT-34). Point to them.
- The order's options and custom fields the buyer fills in at checkout (CM-CHK-009) are the order's: name them only by relation.
- Zid's product metafields (`ProductMetaFieldObject`) sit in `extract/zid.tsv` under the product pages (013, 056) and in `extract/skeleton/zid.tsv`, outside this part's extract. Cite them there, unless a part holds them: search first.
- WooCommerce's `meta_data` sits in `extract/woocommerce.tsv` (the order and product answers' `$.meta_data`, instances) and in the release's code. Write the mechanism here, unless a part holds it: search first.
- Salla uses `metadata` in three senses. Its `admin/v2/metadata` groups are custom data, this part's. Its product, brand and category `metadata` (search titles and descriptions) and its `metadata.*` scope (countries, currencies, languages) are not. Zid's `ProductItemObject.meta` is the product's (DRR-CAT-12).
- Staff permissions are the store's (DR-STO-4) and app scopes the app installation's (DR-EXT-5). Those runs left the custom-data permissions and scopes at their keys: name each by its key, and say its row is STO's or EXT-B's.
- A plan policy or a feature flag that gates custom data is a rule of this part's record, as DRR-CAT-35 is of products'. The plan and the feature themselves are configuration's (DR-CFG-2, DR-CFG-3).

## What your rows should let a reader answer

For each question, where nothing you hold states it, write "not stated".
1. What does a custom field hold, as each platform holds it: what its definition states, what its value holds, and how the two relate?
2. Which records can carry custom data, on each platform?
3. Who defines custom fields, and who writes or reads their values, as the records or statements state it?
4. A custom record type: what does a platform that holds one state it holds? For each other platform, write `absent` where a complete list shows none.

## Measures

| Part | Records | Extract rows | Statements (by identifier / regional witness / all platforms (b'); without a cite key) | Estimate |
| --- | --- | --- | --- | --- |
| `CNT` | 2 | 258 | 85 (53 / 15 / 17; 2) | 15 to 30 million tokens |

- The counts are from `method/domain_extract.py --show` and `select/<selection>-<part>-statements.tsv` at the commit that carries this table.
- The estimate is *an assumption*: the formula from money's parts (about 10 million a part, 10 thousand a statement, 1.5 thousand an extract row) gives 11 million; the last parts measured ran 25 to 36 million.
- The coordinator counts each run with `method/count_tokens.py`.
- A statement without a cite key is not cited: if it matters, its key is named in `notes.md`.
- Gaps the selection found:
  - BigCommerce's store metafields page is held only by its heading line, and its guide pages can't be selected;
  - WooCommerce's product custom fields controller gives the schema reader no rows;
  - Shopify's list of metafield types (`admin-metafield-types`) is held but has no reader.
  Where a gap leaves a cell empty, write `not held` and name the gap in `notes.md`.
