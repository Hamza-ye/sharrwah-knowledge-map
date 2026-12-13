# Run sheet: configuration and plan limits (`cfg`)

Read with `DR-domain.md`, which this sheet completes. Selection: `select/cfg.tsv`, `select/cfg-parts.tsv`. The records are the coordinator's, listed for the founder's veto.

## Parts and records

| Part | Records |
| --- | --- |
| `CFG` | DR-CFG-1 the store's setting, with its scope; DR-CFG-2 the plan and its limits; DR-CFG-3 the feature and its gate |

## Who owns an item that touches two parts or hubs

- A setting that only one record has stays in that record's own `settings.tsv`. CFG holds the store's general settings, the plans and the features.

## What your rows should let a reader answer

1. What settings do the records show a store holds, at which scope (store, market, location, channel, other), and who may change them?
2. What does a plan limit or gate, and how do the records express a limit: a number, a switch, a list of features?
3. How do the records tie a feature to a plan, a country or a flag, and what states can a feature be in?

By part:
- `CFG`: questions all.
