# Run sheet: the order, from checkout through fulfilment to return and refund (`ord`)

Read with `DR-domain.md`, which this sheet completes. Selection: `select/ord.tsv`, `select/ord-parts.tsv`. The records are the coordinator's.

## Parts and records

| Part | Records |
| --- | --- |
| `ORD-A` | DR-ORD-1 the order (it holds money's rows, as corrected by `review/money.tsv`: add to it, rewrite none); DR-ORD-2 the line item; DR-ORD-3 the checkout or cart (a grouping); DR-ORD-7 the draft order; DR-ORD-8 the invoice or credit note (a grouping: the store's document to its buyer; the platform's bill to the merchant is not it) |
| `ORD-B` | DR-ORD-4 the fulfilment order (the work assigned to a place); DR-ORD-5 the fulfilment or shipment (a grouping); DR-ORD-6 the return; DR-ORD-9 the shipping zone and rate (a grouping); DR-ORD-10 the carrier or fulfilment service (a grouping) |

"A grouping": each platform's records under it stay apart, joined only on a basis (`DR-domain.md`, "What a record is").

**Ids.** ORD-A continues after the highest id the ORD hub holds. ORD-B numbers its items from 501: `DRF-ORD-501`, `DRS-ORD-501`, and so on for each kind.

## Who owns an item that touches two parts or hubs

- The order's money fields, total and payment status are already written in DR-ORD-1. Point to them; don't write them again. The payment status, its states and its events are money's (DR-ORD-1, DR-EXT-1): write none of them.
- The order's and the line's discount, tax and gift-card amounts are fields of DR-ORD-1 and DR-ORD-2, of kind money or relation, naming the target by the platform's own type. The discount, tax and gift-card records themselves are no record of this run: propose them in `notes.md`.
- A refund's money record is `DR-PAY-1`'s. The return (DR-ORD-6) points to it by the platform's own type.
- Money's run wrote these events in DR-EXT-1: DRE-EXT-1 (order created), DRE-EXT-2 (order paid), DRE-EXT-6 (refund created), DRE-EXT-13 (invoice created) and DRE-EXT-14 (order total updated). Don't write them again; name them in `notes.md` where an answer needs them. Only a topic DR-EXT-1 doesn't hold goes in your record's own `events.tsv`.
- Which place stock is withdrawn from for an order, and how a fulfilment is assigned to a place, are ORD-B's. The stock itself is DR-INV's.

## What your rows should let a reader answer

1. What do the platforms' records state an order holds, and how do its parts relate: line items, amounts, addresses, the customer, the channel?
2. What states do the records give an order, a line item, a fulfilment and a return, and what moves each from one state to another? Who or what moves it, and which events report it?
3. What do the records state about changing an order after it is placed: editing, cancelling, splitting or merging? Who may do each, and what does it change?
4. How do the records relate an order to the checkout or cart before it, and to its fulfilments, shipments and returns after it? Where does a draft order fit?
5. What do the records state about shipping zones, rates and carriers, and how is a fulfilment assigned to a place or a carrier?
6. What rules and bounds do the platforms state on these records: limits, required fields, numbering, how long a thing is kept?

By part:
- `ORD-A`: questions 1, 2, 3 and 6.
- `ORD-B`: questions 2, 4, 5 and 6.
