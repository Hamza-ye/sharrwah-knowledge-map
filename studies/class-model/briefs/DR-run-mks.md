# Run sheet: the market-parameter mechanism (`mks`)

Read with `DR-domain.md`, which this sheet completes. Selection: `select/mks.tsv`, `select/mks-parts.tsv`. The records are the coordinator's.

## Parts and records

| Part | Records |
| --- | --- |
| `MKS` | DR-MKS-1 the market (it holds money's rows, as corrected by `review/money.tsv`: add to it, rewrite none); DR-MKS-2 the catalog or price list of a market (a grouping: each platform's records under it stay apart, joined only on a basis); DR-MKS-3 the market's web presence |

A value the records let each market set is a row of `settings.tsv` in the record the setting belongs to, with `setting_scope` `market` and `scope` `general`. `scope` `market:<name>` is only for a value a platform states for one named market.

## Who owns an item that touches two parts or hubs

- What markets state about payments is already in DR-MKS-1: point to it.
- The store's currencies, their exchange rates and their enabled state are DR-PAY-5's settings (DRT-PAY-1, DRT-PAY-8 to DRT-PAY-11): point to them.
- Zid's feature flag `must_use_markets_pricing` is MKS's; Zid's other flags are DR-CFG-3's.
- A channel is named by its platform's own type in a relation field.

## What your rows should let a reader answer

1. What do the records state a market is: which conditions define it (countries, currencies, languages, channels, others), and how is a buyer matched to one?
2. Which values do the records let a market set, and what do they state about how a market's value relates to the store's?
3. What does a market hold of its own: a catalog, prices, a domain or web presence, languages?
4. What states and bounds do the platforms state on markets, such as how many a store may have?

By part:
- `MKS`: questions all.
