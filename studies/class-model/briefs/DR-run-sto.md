# Run sheet: the store, its owner and its staff (`sto`)

Read with `DR-domain.md`, which this sheet completes. Selection: `select/sto.tsv`, `select/sto-parts.tsv`. The records are the coordinator's.

## Parts and records

| Part | Records |
| --- | --- |
| `STO` | DR-STO-1 the business entity (it holds money's rows, as corrected by `review/money.tsv`: add to it, rewrite none); DR-STO-2 the store; DR-STO-3 the staff member, the owner among them; DR-STO-4 the role and its permissions; DR-STO-5 the organization above the store |

## Who owns an item that touches two parts or hubs

- Shop's identity, addresses, owner and status are DR-STO-2's. Its settings (currencies aside), its plan, its features and its resource limits are DR-CFG's. In Zid's profile answer, `user` is DR-STO-3's; `user.store.subscription` and its plan policies are DR-CFG-2's.
- The scopes reader returns app scopes and staff permissions together. App scopes and an app's authority are DR-EXT-5's. Roles, and how staff permissions are grouped, granted and limited, are DR-STO-4's.
- A staff permission that gates an action on another hub's record is written as an actor row there, by the part that owns the record (`DR-domain.md`, "Across records"). Money's run wrote the staff permissions on money (DRA-EXT-11 to DRA-EXT-18, DRA-PAY-2, DRA-PAY-7, DRA-ORD-1): they stay where they are.
- The store's verification (KYC) form and its states: say in `notes.md` whether a platform keeps it as a record of its own, and propose it there. DRE-EXT-17 (the finance KYC update) is money's, in DR-EXT-1: point to it.

## What your rows should let a reader answer

1. What do the records state a store holds, and how does it relate to its business entities, its owner and an organization above it?
2. Who is the owner on the records, and what do the records state the owner can do that other staff can't, if anything?
3. What do staff accounts hold? What roles and permissions can be given, by whom, and with what limits?
4. What states can a store be in, and what moves it between them?

By part:
- `STO`: questions all.

## Measures

| Part | Records | Extract rows | Statements (by identifier / regional witness / rule (b′); without a cite key) | Estimate |
| --- | --- | --- | --- | --- |
| `STO` | 5 | 3,549 | 560 (47 / 360 / 153; 23) | about 21 million tokens (15 to 27) |

- The counts are from `method/domain_extract.py --show` and `select/<selection>-<part>-statements.tsv` at the commit that carries this table.
- The estimate is *an assumption*, from money's measured parts (`STATE.md`): about 10 million tokens a part, plus about 10 thousand a statement and 1.5 thousand an extract row.
- The coordinator counts each run with `method/count_tokens.py`. A first measured part past its range's top comes to the founder before the rest runs (`PLAN.md`, section 8).
- A statement without a cite key is not cited: if it matters, its key is named in `notes.md`.
