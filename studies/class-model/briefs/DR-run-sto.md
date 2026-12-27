# Run sheet: the store, its owner and its staff (`sto`)

**Not a current instruction (27 December).** This brief was written before the frame now under change (`STATE.md`, "Resume here", item 0). Read it as a record; a step that runs it again first reviews it under the new frame.


Read with `DR-domain.md`, which this sheet completes. Selection: `select/sto.tsv`, `select/sto-parts.tsv`. The records are the coordinator's.

## Parts and records

| Part | Records |
| --- | --- |
| `STO` | DR-STO-1 the business entity and its verification (it holds money's rows, already corrected after review: add to it, rewrite none); DR-STO-2 the store; DR-STO-3 the staff member, the owner among them; DR-STO-4 the role and its permissions; DR-STO-5 the organization above the store |

## Who owns an item that touches two parts or hubs

- Shopify's `Shop`: its identity, addresses and status are DR-STO-2's; its fields naming the owner are DR-STO-2's relation fields to DR-STO-3, where the owner is. Its settings (currencies aside), its plan, its features and its resource limits are DR-CFG's. In Zid's profile answer, `user`'s own fields are DR-STO-3's, `user.roles` and `user.permissions` DR-STO-4's, `user.store` DR-STO-2's, and `user.store.subscription` with its plan policies DR-CFG-2's.
- The scopes reader returns app scopes and staff permissions together. App scopes and an app's authority are DR-EXT-5's: EXT-B writes them. Staff permissions are this part's: roles, and how permissions are grouped, granted and limited, in DR-STO-4, with an actor row for each staff permission that gates an action on a record of this round (`DR-domain.md`, "A permission or a scope").
- Money's run wrote staff actor rows on money: the permissions DRA-EXT-11 to DRA-EXT-18, DRA-PAY-5, DRA-PAY-7, DRA-PAY-12 and DRA-PAY-16, and Zid's in DRA-ORD-1; and DRA-PAY-2, which records who created a refund, not a permission. They stay where they are: don't write those permissions again.
- The store's verification (KYC) form and its states: say in `notes.md` whether a platform keeps it as a record of its own, and propose it there. DRE-EXT-17 (the finance KYC update) is money's, in DR-EXT-1: point to it.

- **The references' place on two axes** (`references.tsv`; design, section 3): in DR-STO-2's folder, each platform's operating model (who operates the software a store runs on) and tenancy relation (how a store relates to other stores and to the merchant's account). The axes are a lens, never a ranking: write each platform's place as its evidence states it, cited like any row, or "not stated".

## What your rows should let a reader answer

1. What do the records state a store holds, and what relation fields tie it to business entities, an owner or an organization above it, if any?
2. Who, if anyone, do the records name as the owner, and what do the records state the owner can do that other staff can't, if anything?
3. What do staff accounts hold? What roles and permissions can be given, by whom, and with what limits, as the records state them?
4. What states can a store be in, and what do the records state moves it between them? Where none states a move, "not stated".

By part:
- `STO`: questions all.

## Measures

| Part | Records | Extract rows | Statements (by identifier / regional witness / all platforms (b'); without a cite key) | Estimate |
| --- | --- | --- | --- | --- |
| `STO` | 5 | 3,549 | 560 (47 / 360 / 153; 23) | about 21 million tokens (15 to 27) |

- The counts are from `method/domain_extract.py --show` and `select/<selection>-<part>-statements.tsv` at the commit that carries this table.
- The estimate is *an assumption*, from money's measured parts (`STATE.md`): about 10 million tokens a part, plus about 10 thousand a statement and 1.5 thousand an extract row.
- The coordinator counts each run with `method/count_tokens.py`. A first measured part past its range's top comes to the founder before the rest runs (`PLAN.md`, section 8).
- A statement without a cite key is not cited: if it matters, its key is named in `notes.md`.
