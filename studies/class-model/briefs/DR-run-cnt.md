# Run sheet: custom data (`cnt`)

Read with `DR-domain.md`, which this sheet completes. Selection: `select/cnt.tsv`, `select/cnt-parts.tsv`. The records are the coordinator's. Why it is read before GM: `studies/class-model/discovery.tsv`, SC-1 (the founder's go of 14 December).

## Parts and records

| Part | Records |
| --- | --- |
| `CNT` | DR-CNT-1 the custom field: its definition and its value, on the records it is attached to (the definition is a relation of the value where a platform keeps them apart); DR-CNT-2 the custom record type and its entries, where a platform holds one |

## Who owns an item that touches two parts or hubs

- A custom field already written on a record stays where it is: the customer's custom fields (DRF-CUS-30), an option linked to a metafield (DRF-CAT-34). Point to them.
- The order's options and custom fields the buyer fills in at checkout (CM-CHK-009) are the order's, a different job from custom data: name them only by relation.
- WooCommerce's `meta_data` on its records: write the mechanism here (DR-CNT-1), unless a part already holds the item; search first.
- Salla's product, brand and category `metadata` (search engine titles and descriptions) and Zid's `ProductItemObject.meta` (location and hierarchy) are not custom data. Write no row for them.
- The staff permissions on custom data are the store's (DR-STO-4), and the app scopes the app installation's (DR-EXT-5): point to them.

## What your rows should let a reader answer

1. What does a custom field hold: its definition (its name or key, its type, its validations, the records it may be attached to, who may read it) and its value? How does each platform hold the definition and the value, together or apart?
2. Which records can carry custom data, on each platform?
3. Who defines custom fields, and who writes their values: the merchant, an app, the platform? Who reads them: the storefront, apps, the API? Where the records state no one, write "not stated".
4. A custom record type (Shopify's metaobjects): what does it hold, and does another platform hold one?

## Measures

| Part | Records | Extract rows | Statements (by identifier / regional witness / all platforms (b'); without a cite key) | Estimate |
| --- | --- | --- | --- | --- |
| `CNT` | 2 | 258 | 85 (53 / 15 / 17; 2) | 15 to 30 million tokens |

- The counts are from `method/domain_extract.py --show` and `select/<selection>-<part>-statements.tsv` at the commit that carries this table.
- The estimate is *an assumption*: the formula from money's parts (about 10 million a part, 10 thousand a statement, 1.5 thousand an extract row) gives 11 million; route B's measured parts ran 25 to 36 million.
- The coordinator counts each run with `method/count_tokens.py`.
- A statement without a cite key is not cited: if it matters, its key is named in `notes.md`.
- Gaps the selection found: BigCommerce's store metafields page is held only by its heading line, and its guide pages can't be selected; WooCommerce's product custom fields controller gives the schema reader no rows. Where a gap leaves a cell empty, write `not held` and name the gap in `notes.md`.
