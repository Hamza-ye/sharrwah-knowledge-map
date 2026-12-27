# Run sheet: customers (`cus`)

**Not a current instruction (27 December).** This brief was written before the frame now under change (`STATE.md`, "Resume here", item 0). Read it as a record; a step that runs it again first reviews it under the new frame.


Read with `DR-domain.md`, which this sheet completes. Selection: `select/cus.tsv`, `select/cus-parts.tsv`. The records are the coordinator's.

## Parts and records

| Part | Records |
| --- | --- |
| `CUS` | DR-CUS-1 the customer, with the customer's account and sign-in as its fields and states; DR-CUS-2 the customer group or segment (a grouping: a group whose members are added and a segment defined by a query stay apart, joined only on a basis) |

## Who owns an item that touches two parts or hubs

- The store's sign-in settings (the methods offered, reCAPTCHA, verification codes) are this part's, in DR-CUS-1's `settings.tsv`. The customer's own fields and states are DR-CUS-1's.
- Money's run wrote DRE-EXT-12 (the customer's wallet) and DRE-EXT-16 (the customer's payment methods) in DR-EXT-1: point to them.
- A business buyer's company, where a platform keeps it as a record of its own, is named in a relation field; propose it in `notes.md`.

## What your rows should let a reader answer

1. What does a customer record hold, and how does it relate to orders, addresses and groups?
2. How do buyers sign in, and what accounts do the records show? What do the records state about which stores an account reaches, and with what states?
3. How do the records group or segment customers, and by what rules?
4. What do the records state about a customer's consent, for marketing among other things, and about removing a customer's data?

By part:
- `CUS`: questions all.

## Measures

| Part | Records | Extract rows | Statements (by identifier / regional witness / all platforms (b'); without a cite key) | Estimate |
| --- | --- | --- | --- | --- |
| `CUS` | 2 | 3,862 | 561 (134 / 207 / 220; 14) | about 21 million tokens (15 to 28) |

- The counts are from `method/domain_extract.py --show` and `select/<selection>-<part>-statements.tsv` at the commit that carries this table.
- The estimate is *an assumption*, from money's measured parts (`STATE.md`): about 10 million tokens a part, plus about 10 thousand a statement and 1.5 thousand an extract row.
- The coordinator counts each run with `method/count_tokens.py`. A first measured part past its range's top comes to the founder before the rest runs (`PLAN.md`, section 8).
- A statement without a cite key is not cited: if it matters, its key is named in `notes.md`.
