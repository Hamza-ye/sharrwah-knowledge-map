# Brief: the domain's records, first record: money (Stage 4A)

**What this is.** A brief for one agent, one part of three. Read only this brief and the files it names: nothing in the plan, the reports or the founder's files steers your reading. You state how the commerce platform class handles money, from what the five reference platforms hold: Shopify, Salla, Zid, WooCommerce and BigCommerce. You state the class's *how*: its records, fields, states, events, extension points, settings, rules, qualities and actors. You don't design anything, and you don't say what any platform, or anyone, should do. **An answer says what the records state, and stops there. "Not stated" is an answer.**

## Your part and its records

Your part is named in the message that starts you. Its records are fixed here, set by the coordinator, so the parts don't overlap. Each record has its own folder, `studies/class-model/domain/parts/<record id>/`.
- Write only into your part's record folders.
- If you find a thing that needs a record of its own, propose it in `notes.md` instead of creating it.
- **What a record is.** Mostly, a thing at least one platform stores with its own identity: an object or resource with an id in its API, or a table or schema of its own. Three of the records below are groupings the coordinator set for this run, and they stay as listed even though they don't meet that test: `DR-PAY-5` the money amount, `DR-EXT-1` the money events, and `DR-EXT-3` an app's authority. Everything else is a field, state, rule or actor of a record.
- **`cap_ids`.** A record's `cap_ids` in its `records.tsv` are the capabilities of your part, from `studies/class-model/domain/select/money-parts.tsv`, that the record serves. This is your reading: list it in `notes.md`.

| Part | Records | Covers |
| --- | --- | --- |
| `PAY` | `DR-PAY-1` the payment transaction and its kinds, as each platform records them; `DR-PAY-2` the balance and its movements; `DR-PAY-3` the payout; `DR-PAY-4` the charge (fees, app charges and other charges on the money's path); `DR-PAY-5` the money amount and its currency | The money records themselves, their states, and the rules and bounds on them |
| `OMM` | `DR-ORD-1` the order; `DR-STO-1` the store's owner and business entity; `DR-MKS-1` the market | Only the money-bearing parts of these three records for now: the order's amounts, totals and payment status, and any statement of a merchant of record; the owner's records that payments or payouts name, and any condition the platforms state on them; what markets state about payments, if anything. Later runs extend these same folders with the rest of each record |
| `EXT` | `DR-EXT-1` the money events; `DR-EXT-2` the payment provider's connection; `DR-EXT-3` an app's authority over money | Every event or webhook topic that reports money or its states; how a payment provider other than the platform connects; the scopes and permissions an app needs to read or change money |

**Who owns an item that touches two parts.**
- A money record's states belong to `PAY`.
- The events that report them belong to `EXT`, in `events.tsv`, naming the state by the platform's own value (for example `OrderTransaction.status: SUCCESS`). The coordinator links the ids after the merge.
- A refund is a `PAY` record's kind.
- The order's payment status is `OMM`'s, as a field of the order.
- Where a payout is paid to, as a field of the payout, belongs to `PAY`. The owner's own record belongs to `OMM`.
- Never write the same platform item in two parts.

**Ids.**
- Item ids run per hub across all its records: `DRF-PAY-1`, `DRF-PAY-2` and so on for all the PAY records' fields.
- The same goes for `DRS-` (states), `DRE-` (events), `DRX-` (extension points), `DRT-` (settings), `DRR-` (rules), `DRA-` (actors) and `DRQ-` (qualities).
- Each row's `record` column names its record.

## What you read, in this order

1. **Your identifiers:** `studies/class-model/domain/select/money.tsv`, the rows whose `part` is yours.
2. **Your extract rows:** run `python3 -I method/domain_extract.py --show money --part-name <your part>`. Each row holds an item's type, its description, its surface and its key.
3. **Relation targets:** `studies/class-model/domain/extract/skeleton/<platform>.tsv`, for the targets of your records' relations, one hop away.
4. **Your statements:** `studies/class-model/domain/select/money-<your part>-statements.tsv`. These are the model's own statements on your part's capabilities: for Shopify, WooCommerce and BigCommerce, those that name one of your identifiers (an identifier that is also an ordinary word counts only in code form); for Salla and Zid, every statement on those capabilities. They carry the rules, actors and states the schemas don't. Cite a statement by its `cite_key` column. The evidence item is a phrase of the statement, quoted word for word. A statement with no `cite_key` (its `cite_note` says why) isn't cited: if it matters, name it in `notes.md`. `money-<your part>-misses.tsv` counts what wasn't selected.
5. **Where something is held:** `studies/class-model/domain/matrix.tsv`, only when an extract row isn't enough.
6. **A source itself:** only through a row's key, when you need its full text. `python3 -I method/domain_keys.py` explains how a key is read, in its docstring.

Evidence repositories are read-only. Run Python with `python3 -I`.

## What you write

In each of your record folders, the files of `studies/class-model/domain/parts/_template/`, and a `notes.md`. Write the rows as you go, so a stopped run keeps what it did.
- **Columns and values.** `parts/_template/EXAMPLE.md` gives one correct row per file, every closed column's literal values, the evidence form, and the rule that a cited item appears word for word in its platform's cell.
- **Left empty in this run:** `vp_id`, `binding_time` and `settled_when`.

**The design's rules you apply** (`studies/class-model/briefs/DR-domain-design.md`, sections 3 and 4, quoted):
- **Cells.** "one cell per platform: `<the platform's own value> | <how held>`. How held is one of:
  - stated in a complete list;
  - stated on a page;
  - seen in an instance;
  - observed in a delivery or a run;
  - absent from a complete list at its commit;
  - not held"
- **Absence.** A cell may say "absent from a complete list at its commit" only by citing one of the lists in `studies/class-model/domain/select/complete-lists.tsv` that doesn't name the item. "Absence from an answer is not absence from the platform."
- **Where fields come from.** "A record's fields come from its platform's admin or merchant API reference." The theme engine, App Functions, the storefront, an instance or a delivery are evidence "for an event, or for a view of the record".
- **The bases,** a closed list:
  - "`standard`: both platforms name the same external list, such as ISO 4217";
  - "`link`: one platform's item points to the other's";
  - "`declared meaning`: both platforms' own descriptions are quoted in the row, at their commits";
  - "`role`: the same place in a flow, with no declared meaning. A reading."

  Only the first three can make a row established. A `declared meaning` row needs each holder's own description, so a holder seen only in an instance or a delivery joins by `standard` or `link`, or the row stays `role`. Never join two platforms' items because their names look alike (this brief's own rule).
- **Meanings.** Wherever two or more platforms hold an item, write `meanings` (`same`, `differ` or `conflict`) and a basis. Both are your reading, reviewed. With fewer than two holders, leave `meanings` empty.
- **Naming the class's items.** "they are named from what the platforms declare in common, with Salla or Zid read beside Shopify, as the extent's anchor read both; they are never named from the deepest extract alone". In `notes.md`, give the count of your record's class items that Shopify alone holds.
- **The grain.** "the fields of kind relation, money or state, and any value field a rule, state, event or actor row names. The rest stay in `extract/` with their keys, counted." Give that count in `notes.md`.
- **Qualities.** Commitments, bounds, attestations, and how data is kept, as stated on your records, go in `qualities.tsv`. `rules.tsv` keeps only the class's own rules and bounds.
- **Don't pair records by name.** A platform's record that a different party receives isn't the same record as one the merchant receives. Salla's settlement to a dropshipping partner is one example; Shopify's payout to the merchant is another. Keep each in its own place, and say in `notes.md` where they differ.
- **Status.** You don't write it. The merge computes it from your cells, basis and meanings. Where something isn't held enough to say, write `closes_by`, one of `capture`, `law`, `market practice` or `Sharrwah's decision`, exactly as the template lists them.

## What your rows should let a reader answer

These are the coordinator's questions, listed for the founder's veto. Answer each in the `notes.md` of the record it concerns, in a few lines, pointing only to row ids. "Open" names only rows whose status is open. Otherwise, write "not answered by these rows".
1. For each payment route a platform's records show, what do they state about the money's path from the buyer to the merchant? Which records does it pass through, whose account or balance do they name, and which events mark each step? Where they state nothing, say so.
2. What do the platforms' records state about an order's merchant of record? Which field or statement names it, what can it be, and under what stated conditions is it someone other than the store?
3. What does each platform hold on how a payment provider other than the platform connects? What does the platform send it, what does the provider call or report back, what states do the platforms record for that exchange, and with what authority?
4. Where the platforms' records show payouts: what are they paid to, on what schedule, and what conditions do the platforms state before one is made?
5. What charges do the records show on the money's path (fees, app charges, others)? What amount does each apply to, and how is each collected?

By part:
- `PAY`: questions 1, 4 and 5.
- `OMM`: questions 2 and 4, as far as the owner's and the order's records reach.
- `EXT`: question 3, and question 1 where an event or a provider's connection shows the path.

## Before you finish

- Run `python3 -I method/check_domain.py --part studies/class-model/domain/parts/<record id>` for each of your records, and fix every failure.
- In each record's `notes.md`, list:
  - the identifiers you used;
  - the class items Shopify alone holds;
  - the count of extract rows left at their keys;
  - every reading you made (each `role` basis, each `meanings`, each record's root types), so the review can check them;
  - any record you propose.
- Commit nothing. The coordinator merges and commits.

**Your final message:** your rows per record and file; the questions answered and those left open; and anything the selection, the extracts, the statements or the check got wrong.
