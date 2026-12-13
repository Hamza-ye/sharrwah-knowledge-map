# Run sheet: configuration and plan limits (`cfg`)

Read with `DR-domain.md`, which this sheet completes. Selection: `select/cfg.tsv`, `select/cfg-parts.tsv`. The records are the coordinator's.

## Parts and records

| Part | Records |
| --- | --- |
| `CFG` | DR-CFG-1 the store's setting, with its scope; DR-CFG-2 the plan and its limits; DR-CFG-3 the feature and its gate (a grouping: each platform's records under it stay apart, joined only on a basis) |

## Who owns an item that touches two parts or hubs

- A setting that only one record has stays in that record's own `settings.tsv`. CFG holds the store's general settings, the plans and the features.
- Shop's identity, addresses, owner and status are DR-STO-2's. Its settings (currencies aside), its plan, its features and its resource limits are CFG's. In Zid's profile answer, `user` is DR-STO-3's; `user.store.subscription` and its plan policies are DR-CFG-2's.
- A plan's price and type are DR-PAY-4's (DRF-PAY-43, DRF-PAY-45, DRF-PAY-46): point to them. The store's currencies are DR-PAY-5's.
- The store's sign-in settings are DR-CUS-1's. Zid's feature flag `must_use_markets_pricing` is DR-MKS's; Zid's other flags are CFG's.

## What your rows should let a reader answer

1. What settings do the records show a store holds, at which scope the records state, and who may change them? `setting_scope` takes `store`, `market` or `plan`; any other scope a platform states goes in the setting's text and in `notes.md`.
2. What does a plan limit or gate, and how do the records express a limit: a number, a switch, a list of features?
3. How do the records tie a feature to a plan, a country or a flag, and what states can a feature be in?

By part:
- `CFG`: questions all.

## Measures

| Part | Records | Extract rows | Statements (by identifier / regional witness / rule (b′); without a cite key) | Estimate |
| --- | --- | --- | --- | --- |
| `CFG` | 3 | 5,206 | 466 (38 / 272 / 156; 21) | about 22 million tokens (16 to 29) |

- The counts are from `method/domain_extract.py --show` and `select/<selection>-<part>-statements.tsv` at the commit that carries this table.
- The estimate is *an assumption*, from money's measured parts (`STATE.md`): about 10 million tokens a part, plus about 10 thousand a statement and 1.5 thousand an extract row.
- The coordinator counts each run with `method/count_tokens.py`. A first measured part past its range's top comes to the founder before the rest runs (`PLAN.md`, section 8).
- A statement without a cite key is not cited: if it matters, its key is named in `notes.md`.
