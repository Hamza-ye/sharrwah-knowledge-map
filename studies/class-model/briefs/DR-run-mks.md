# Run sheet: the market-parameter mechanism (`mks`)

Read with `DR-domain.md`, which this sheet completes. Selection: `select/mks.tsv`, `select/mks-parts.tsv`. The records are the coordinator's, listed for the founder's veto.

## Parts and records

| Part | Records |
| --- | --- |
| `MKS` | DR-MKS-1 the market (it holds money's rows already: add to it, rewrite none); DR-MKS-2 the catalog or price list of a market; DR-MKS-3 the market's web presence. A value set per market, overriding the store's, is a row of `settings.tsv` with its scope `market:<name>`, in the record the setting belongs to |

## Who owns an item that touches two parts or hubs

- What markets state about payments is already in DR-MKS-1: point to it.

## What your rows should let a reader answer

1. What do the records state a market is: which conditions define it (countries, currencies, languages, channels, others), and how is a buyer matched to one?
2. Which values do the records let a market set, and how does a market's value relate to the store's: which one wins, and what combines?
3. What does a market hold of its own: a catalog, prices, a domain or web presence, languages?
4. What states and bounds do the platforms state on markets, such as how many a store may have?

By part:
- `MKS`: questions all.
