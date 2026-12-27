# Run sheet: inventory and locations (`inv`)

**Not a current instruction (27 December).** This brief was written before the frame now under change (`STATE.md`, "Resume here", item 0). Read it as a record; a step that runs it again first reviews it under the new frame.


Read with `DR-domain.md`, which this sheet completes. Selection: `select/inv.tsv`, `select/inv-parts.tsv`. The records are the coordinator's.

## Parts and records

| Part | Records |
| --- | --- |
| `INV` | DR-INV-1 the stock of an item at a place; DR-INV-2 the location (branch, warehouse); DR-INV-3 the stock movement (transfer, adjustment, count; a grouping); DR-INV-4 the inventory item; DR-INV-5 the purchase order |

"A grouping": each platform's records under it stay apart, joined only on a basis (`DR-domain.md`, "What a record is").

## Who owns an item that touches two parts or hubs

- How a fulfilment is assigned to a place, and which place stock is withdrawn from for an order, are DR-ORD's: point to them.
- A product's or variant's stock fields (stock quantity, stock status, managing stock, backorders, inventory policy) and its cost are INV's. Its identity, options, prices and media are DR-CAT's.

## What your rows should let a reader answer

1. How do the records state stock: per item, per place, and which quantities, by each platform's own names, do they distinguish?
2. What places hold stock, what does a place record hold, and what relation fields tie a place to selling and fulfilling?
3. What moves stock (a sale, a return, a transfer, an adjustment, a count, a purchase order)? Who do the records state may move it, which reasons do they list, and which events report it? Where none states it, "not stated".
4. What rules and bounds do the platforms state on stock: overselling, reserving, tracking switched off?

By part:
- `INV`: questions all.

## Measures

| Part | Records | Extract rows | Statements (by identifier / regional witness / all platforms (b'); without a cite key) | Estimate |
| --- | --- | --- | --- | --- |
| `INV` | 5 | 2,673 | 475 (140 / 244 / 91; 6) | about 19 million tokens (13 to 24) |

- The counts are from `method/domain_extract.py --show` and `select/<selection>-<part>-statements.tsv` at the commit that carries this table.
- The estimate is *an assumption*, from money's measured parts (`STATE.md`): about 10 million tokens a part, plus about 10 thousand a statement and 1.5 thousand an extract row.
- The coordinator counts each run with `method/count_tokens.py`. A first measured part past its range's top comes to the founder before the rest runs (`PLAN.md`, section 8).
- A statement without a cite key is not cited: if it matters, its key is named in `notes.md`.
