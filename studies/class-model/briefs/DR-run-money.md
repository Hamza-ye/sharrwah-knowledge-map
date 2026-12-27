# Run sheet: money (`money`)

**Not a current instruction (27 December).** This brief was written before the frame now under change (`STATE.md`, "Resume here", item 0). Read it as a record; a step that runs it again first reviews it under the new frame.


The first record, read on 13 December 2026 under `DR-domain.md`. Selection: `select/money.tsv`, `select/money-parts.tsv`.

## Parts and records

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

