# Run sheet: configuration and plan limits (`cfg`)

**Not a current instruction (27 December).** This brief was written before the frame now under change (`STATE.md`, "Resume here", item 0). Read it as a record; a step that runs it again first reviews it under the new frame.


Read with `DR-domain.md`, which this sheet completes. Selection: `select/cfg.tsv`, `select/cfg-parts.tsv`. The records are the coordinator's.

## Parts and records

| Part | Records |
| --- | --- |
| `CFG` | DR-CFG-1 the store's setting, with its scope (a grouping: each platform's setting records stay apart, joined only on a basis); DR-CFG-2 the plan and its limits; DR-CFG-3 the feature and its gate (a grouping: each platform's records under it stay apart, joined only on a basis) |

## Who owns an item that touches two parts or hubs

- A setting that only one record has stays in that record's own `settings.tsv`. CFG holds the store's general settings, the plans and the features.
- Shopify's `Shop`: its identity, addresses and status are DR-STO-2's; its fields naming the owner are DR-STO-2's relation fields to DR-STO-3, where the owner is. Its settings (currencies aside), its plan, its features and its resource limits are DR-CFG's. In Zid's profile answer, `user`'s own fields are DR-STO-3's, `user.roles` and `user.permissions` DR-STO-4's, `user.store` DR-STO-2's, and `user.store.subscription` with its plan policies DR-CFG-2's.
- An app's charges to the store (its recurring, usage and one-time prices: DRF-PAY-43, DRF-PAY-45, DRF-PAY-46) are DR-PAY-4's: they are not the store's plan. The price and term of the store's own plan with the platform are DR-CFG-2's fields. The store's currencies are DR-PAY-5's.
- The store's sign-in settings are DR-CUS-1's. Zid's feature flag `must_use_markets_pricing` is DR-MKS's; Zid's other flags are CFG's.

## What your rows should let a reader answer

1. What settings do the records show a store holds, at which scope the records state, and who do the records state may change them? Where none states it, "not stated"; a staff permission row is STO's, named here by its key. `setting_scope` takes `store`, `market` or `plan`; any other scope a platform states goes in the setting's text and in `notes.md`.
2. What does a plan limit or gate, and how do the records express a limit: a number, a switch, a list of features?
3. How do the records tie a feature to a plan, a country or a flag, and what states do the records give a feature, if any?

By part:
- `CFG`: questions all.

## Measures

| Part | Records | Extract rows | Statements (by identifier / regional witness / all platforms (b'); without a cite key) | Estimate |
| --- | --- | --- | --- | --- |
| `CFG` | 3 | 5,206 | 466 (38 / 272 / 156; 21) | about 22 million tokens (16 to 29) |

- The counts are from `method/domain_extract.py --show` and `select/<selection>-<part>-statements.tsv` at the commit that carries this table.
- The estimate is *an assumption*, from money's measured parts (`STATE.md`): about 10 million tokens a part, plus about 10 thousand a statement and 1.5 thousand an extract row.
- The coordinator counts each run with `method/count_tokens.py`. A first measured part past its range's top comes to the founder before the rest runs (`PLAN.md`, section 8).
- A statement without a cite key is not cited: if it matters, its key is named in `notes.md`.
