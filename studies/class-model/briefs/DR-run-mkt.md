# Run sheet: discounts (`mkt`)

Read with `DR-domain.md`, which this sheet completes. Selection: `select/mkt.tsv`, `select/mkt-parts.tsv`. The records are the coordinator's. Why it is read before GM: `studies/class-model/discovery.tsv`, SC-2 (the founder's go of 14 December).

## Parts and records

| Part | Records |
| --- | --- |
| `MKT` | DR-MKT-1 the discount: its kind, value, conditions, and the items and buyers it applies to, by code or automatic (a grouping: each platform's discount records stay apart, joined only on a basis; a coupon that carries its own terms is read here); DR-MKT-2 the code a buyer enters, where a platform holds it apart from its discount |

The same agent reads `chn` (`DR-run-chn.md`) in the same run.

## Who owns an item that touches two parts or hubs

- How a discount lands on the order is the order's: its allocations and coupon lines (DRF-ORD-6, DRF-ORD-64) and Salla's `order.coupon.updated` (DRE-ORD-10). Point to them; write here only what the discount's own records state.
- A market's discounts (DRF-MKS-10) are the markets': point to them.
- Free shipping as a kind of discount is here (DR-ORD-9's notes left it to the discount).
- Bank offers, Zid's bundle offers and Salla's conditional offers are kinds of DR-MKT-1. Offer priority is a setting.
- Cashback (CM-LOY-003) is not this part's: `discovery.tsv` SC-4.
- An app's discount logic that the platform runs (Shopify's discount functions) is an extension, in this part's `extensions.tsv`.
- The staff permissions on discounts are the store's (DR-STO-4), and the app scopes the app installation's (DR-EXT-5): point to them.

## What your rows should let a reader answer

1. What does a discount hold: its kind, its value, its conditions (minimums, the items and buyers it applies to, dates, usage limits), as each platform holds it?
2. By code or automatic: how a code relates to its discount, whether a coupon carries its own terms, and how many codes one discount has.
3. How discounts combine, where the records state it: stacking, priority, one excluding another. Else "not stated".
4. A discount's states, and what moves it between them; who creates and changes discounts; the events that report them.

## Measures

| Part | Records | Extract rows | Statements (by identifier / regional witness / all platforms (b'); without a cite key) | Estimate |
| --- | --- | --- | --- | --- |
| `MKT` | 2 | 1,700 | 424 (142 / 216 / 66; 5) | 20 to 35 million tokens |

- The counts are from `method/domain_extract.py --show` and `select/<selection>-<part>-statements.tsv` at the commit that carries this table.
- The estimate is *an assumption*: the formula from money's parts (about 10 million a part, 10 thousand a statement, 1.5 thousand an extract row) gives 17 million; route B's measured parts ran 25 to 36 million.
- The coordinator counts each run with `method/count_tokens.py`.
- A statement without a cite key is not cited: if it matters, its key is named in `notes.md`.
- Gaps the selection found: BigCommerce's promotions pages are short overviews, and its guide pages can't be selected; Shopify's discount allocator function is held only at `unstable`. Where a gap leaves a cell empty, write `not held` and name the gap in `notes.md`.
