# Run sheet: customers (`cus`)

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
