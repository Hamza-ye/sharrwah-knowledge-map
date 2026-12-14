# Run sheet: the sales channel (`chn`)

Read with `DR-domain.md`, which this sheet completes. Selection: `select/chn.tsv`, `select/chn-parts.tsv`. The records are the coordinator's. Why it is read before GM: `studies/class-model/discovery.tsv`, SC-3 (the founder's go of 14 December).

## Parts and records

| Part | Records |
| --- | --- |
| `CHN` | DR-CHN-1 the sales channel; DR-CHN-2 the publication: the set of products and collections a channel offers, where a platform holds it with its own identity |

The same agent reads `mkt` (`DR-run-mkt.md`) in the same run.

## Who owns an item that touches two parts or hubs

- A product's or a collection's own availability on a channel, and the publish events, are products' (DRF-CAT-2, DRF-CAT-42, DRE-CAT-5 to DRE-CAT-8, DRE-CAT-21). Point to them.
- BigCommerce's channels as a market's web presence, its sites, its channel listings and its channel statuses are the markets' (DR-MKS-3, DRF-MKS-12, DRF-MKS-16, DRS-MKS-6 to DRS-MKS-10). Point to them, and write here only items no part holds.
- A catalog or price list is the markets' (DR-MKS-2). Where a platform's publication names a catalog, write the relation here, naming the target by the platform's own type.
- The channel on other records is theirs: the order's (DRF-ORD-38), stock's (DRF-INV-18), the customer's (DRF-CUS-41), the payment's (DRF-EXT-9) and the market's (DRF-MKS-2). Point to them.
- The platform's own buyer app, marketplaces, product feeds, selling between stores and the store's own mobile app (CM-CHN-002 to CM-CHN-006) are not this part's: `discovery.tsv` SC-24.
- The staff permissions on channels are the store's (DR-STO-4), and the app scopes the app installation's (DR-EXT-5): point to them.

## What your rows should let a reader answer

1. What does a sales channel hold: its kind (online store, point of sale, marketplace, app), its status, and what it relates to (the store, its catalog, its markets, its orders)?
2. Who creates a channel: the platform, an app, the merchant?
3. How products and collections are made available on a channel: a publication with its own identity, or a field on the product; and any schedule.
4. What other records the rows already read hold per channel: orders, stock, prices, customers. Answer by pointing to their rows.

## Measures

| Part | Records | Extract rows | Statements (by identifier / regional witness / all platforms (b'); without a cite key) | Estimate |
| --- | --- | --- | --- | --- |
| `CHN` | 2 | 185 | 80 (11 / 34 / 35; 1) | 10 to 20 million tokens, in the same run as `MKT` |

- The counts are from `method/domain_extract.py --show` and `select/<selection>-<part>-statements.tsv` at the commit that carries this table.
- The estimate is *an assumption*: the formula from money's parts (about 10 million a part, 10 thousand a statement, 1.5 thousand an extract row) gives 11 million; route B's measured parts ran 25 to 36 million.
- The coordinator counts each run with `method/count_tokens.py`.
- A statement without a cite key is not cited: if it matters, its key is named in `notes.md`.
- Gaps the selection found: BigCommerce's channel listings reference page is not held, and its guide pages can't be selected; WooCommerce holds no core channel. Where a gap leaves a cell empty, write `not held` and name the gap in `notes.md`.
