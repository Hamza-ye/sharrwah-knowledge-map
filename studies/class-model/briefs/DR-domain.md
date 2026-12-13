# Brief: the domain's records, first record: money (Stage 4A)

**What this is.** A brief for one agent, one part of three. Read only this brief and the files it names: nothing in the plan, the reports or the founder's files steers your reading. You state how the commerce platform class handles money, from what the five reference platforms hold: Shopify, Salla, Zid, WooCommerce and BigCommerce. You state the class's *how*: its records, fields, states, events, extension points, settings, rules and actors. You don't design anything, and you don't say what any platform, or anyone, should do.

**Your part** is named in the message that starts you. It is one of these three. Each record you create gets its own folder, `studies/class-model/domain/parts/<record id>/`, and you may create several.

| Part | Its records | What it covers |
| --- | --- | --- |
| `PAY` | `DR-PAY-<n>` | Money itself. Payments and transactions, through the platform's own payment service or a third-party provider. Balances, and payouts or settlements with their destination and timing. The fees deducted, and from whose money. Every amount's currency |
| `OMM` | `DR-ORD-<n>`, `DR-STO-<n>`, `DR-MKS-<n>` | The money-bearing parts of the order, the owner and the market. The order's money fields and totals, and merchant of record (`DR-ORD-`). The owner's business entity, which payouts go to, and the verification that gates payouts (`DR-STO-`). The market's payment assignment (`DR-MKS-`) |
| `EXT` | `DR-EXT-<n>` | The event and extension contract, for money. The events and webhook topics that report money and its states. How a payment provider plugs in: the payments apps, their sessions and states. The authority (scopes, permissions) an app needs |

**Ids.** Number each hub's records from 1. A record's items take the prefixes `DRF-` (fields), `DRS-` (states), `DRE-` (events), `DRX-` (extension points), `DRT-` (settings), `DRR-` (rules) and `DRA-` (actors), with the record's hub and a number, as `studies/class-model/domain/parts/_template/` shows.

## What you read, in this order

1. `studies/class-model/domain/select/money.tsv`: the identifiers selected for money, each with where it was named. Take the ones your part covers, and list the ones you took in your `notes.md`.
2. `studies/class-model/domain/extract/<platform>.tsv`, for each platform: the rows whose `source` or `item` is one of your identifiers. They hold each item's type, its description, and its key (`surface` says where it came from).
3. `studies/class-model/domain/extract/skeleton/<platform>.tsv`, for the targets of your records' relations, one hop away.
4. **Your records' capabilities, then their statements.**
   - Once you have named a record, its root types and its `cap_ids` in its `records.tsv`, run `python3 -I method/domain_statements.py money --part studies/class-model/domain/parts/<record id>`.
   - It writes the model's own statements for that record, with their keys: the ones that name your identifiers in code form, plus every statement of Salla and Zid on the record's capabilities, the regional witnesses. It also writes what it didn't select, counted per platform and capability.
   - These statements carry the rules, actors and states the schemas don't. Set `cap_ids` from statements that name the record's own identifiers exactly, never from a capability's name.
5. `studies/class-model/domain/matrix.tsv`: only to see where something is held, when an extract row isn't enough.
6. A source itself, only through a row's key, when you need its full text. `python3 -I method/domain_keys.py` explains how a key is read, in its docstring.

Evidence repositories are read-only. Run Python with `python3 -I`.

## What you write

A folder per record. Its files and columns are those of `studies/class-model/domain/parts/_template/`, and your part keeps one `notes.md`, in the folder of its first record. Write the rows as you go, so that a stopped run keeps what it did.

**The design's rules you apply,** quoted (`studies/class-model/briefs/DR-domain-design.md`, sections 3 and 4):

- **Cells.** "one cell per platform: `<the platform's own value> | <how held>`. How held is one of:
  - stated in a complete list;
  - stated on a page;
  - seen in an instance;
  - observed in a delivery or a run;
  - absent from a complete list at its commit;
  - not held"
- **An instance is not a list.** "Absence from an answer is not absence from the platform."
- **Where fields come from.** "A record's fields come from its platform's admin or merchant API reference." The theme engine, App Functions, the storefront, an instance or a delivery are evidence "for an event, or for a view of the record".
- **The bases,** a closed list:
  - "`standard`: both platforms name the same external list, such as ISO 4217";
  - "`link`: one platform's item points to the other's";
  - "`declared meaning`: both platforms' own descriptions are quoted in the row, at their commits";
  - "`role`: the same place in a flow, with no declared meaning. A reading."

  Never join two platforms' items because their names look alike.
- **Naming the class's items.** "they are named from what the platforms declare in common, with Salla or Zid read beside Shopify, as the extent's anchor read both; they are never named from the deepest extract alone". Report in `notes.md` how many of your record's class items Shopify alone holds.
- **The grain.** "the fields of kind relation, money or state, and any value field a rule, state, event or actor row names. The rest stay in `extract/` with their keys, counted." Give that count in `notes.md`.
- **Qualities.** Commitments, bounds, attestations, and how data is kept, as stated on your records: write them in your folder's `qualities.tsv`, with your record's id. `rules.tsv` keeps only the class's own bounds.
- **Meanings.** Wherever two or more platforms hold an item, write `meanings`: `same`, `differ` or `conflict`. It is your reading, reviewed. With two or more holders, a basis is required.
- **Status.** You don't write it. The merge computes it from your cells, basis and meanings. Where something isn't held enough to say, write `closes_by`: a capture, law, a market's practice, or Sharrwah's own decision.

## The questions your rows must let a reader answer

Answer each in `notes.md` in a few lines, pointing only to your rows' ids. Where your rows can't answer, the answer is "open", with the row that says why.
1. Between the buyer's payment and the merchant's payout, who holds the funds? On each platform, and for each payment route it shows: its own payment service, a third-party provider, cash on delivery, or another.
2. Where does the merchant stop being the merchant of record, and who becomes it?
3. How does a payment provider plug into checkout and the money's path: its contract, its sessions and states, and the events it sends or receives?
4. Where do payouts go, and when? What must hold before one is made: a business entity, a verification, a threshold?
5. What does the platform deduct, from whose money, and where: its fees, and app charges?

Answer only the questions your part covers. `DR-PAY`: 1, 4 and 5. `DR-OMM`: 2 and 4. `DR-EXT`: 3, and 1 where an event or a provider's contract shows it.

## Before you finish

- Run `python3 -I method/check_domain.py --part studies/class-model/domain/parts/<record id>` for each of your records, and fix every failure.
- In `notes.md`, list:
  - the identifiers you took;
  - the class items Shopify alone holds;
  - the count of extract rows left at their keys;
  - every reading you made (each `role` basis, each record's root types), so the review can check them.
- Commit nothing. The coordinator merges and commits.

**Your final message:** your part's row counts per file; the questions answered and those left open; and anything the selection, the extracts or the check got wrong.
