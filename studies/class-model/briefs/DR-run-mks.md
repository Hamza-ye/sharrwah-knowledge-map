# Run sheet: the market-parameter mechanism (`mks`)

**Not a current instruction (27 December).** This brief was written before the frame now under change (`STATE.md`, "Resume here", item 0). Read it as a record; a step that runs it again first reviews it under the new frame.


Read with `DR-domain.md`, which this sheet completes. Selection: `select/mks.tsv`, `select/mks-parts.tsv`. The records are the coordinator's.

## Parts and records

| Part | Records |
| --- | --- |
| `MKS` | DR-MKS-1 the market (it holds money's rows, already corrected after review: add to it, rewrite none); DR-MKS-2 the catalog or price list of a market (a grouping: each platform's records under it stay apart, joined only on a basis); DR-MKS-3 the market's web presence |

A value the records let each market set is a row of `settings.tsv` in the record the setting belongs to, with `setting_scope` `market` and `scope` `general`. `scope` `market:<name>` is only for a value a platform states for one named market.

## Who owns an item that touches two parts or hubs

- What markets state about payments is already in DR-MKS-1: point to it.
- The store's currencies, their exchange rates and their enabled state are DR-PAY-5's settings (DRT-PAY-8 to DRT-PAY-11): point to them.
- Zid's feature flag `must_use_markets_pricing` is DR-MKS-2's; Zid's other flags are DR-CFG-3's.
- A channel is named by its platform's own type in a relation field.

- **The references' place on one axis** (`references.tsv`; design, section 3): in DR-MKS-1's folder, each platform's market scope (how it serves countries beyond a store's home country: one country, a set of countries it names, selling regions the merchant sets up, or other). The axes are a lens, never a ranking: write each platform's place as its evidence states it, cited like any row, or "not stated".

## What your rows should let a reader answer

1. What do the records state a market is: which conditions define it (countries, currencies, languages, channels, others), and what do the records state matches a buyer to one, if anything?
2. Which values do the records let a market set, and what do they state about how a market's value relates to the store's?
3. What does a market hold of its own: a catalog, prices, a domain or web presence, languages?
4. What states and bounds do the platforms state on markets, such as how many a store may have?

By part:
- `MKS`: questions all.

## Measures

| Part | Records | Extract rows | Statements (by identifier / regional witness / all platforms (b'); without a cite key) | Estimate |
| --- | --- | --- | --- | --- |
| `MKS` | 3 | 2,279 | 382 (4 / 211 / 167; 19) | about 17 million tokens (12 to 22) |

- The counts are from `method/domain_extract.py --show` and `select/<selection>-<part>-statements.tsv` at the commit that carries this table.
- The estimate is *an assumption*, from money's measured parts (`STATE.md`): about 10 million tokens a part, plus about 10 thousand a statement and 1.5 thousand an extract row.
- The coordinator counts each run with `method/count_tokens.py`. A first measured part past its range's top comes to the founder before the rest runs (`PLAN.md`, section 8).
- A statement without a cite key is not cited: if it matters, its key is named in `notes.md`.
