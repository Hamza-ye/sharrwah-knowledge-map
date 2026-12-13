# Run sheet: inventory and locations (`inv`)

Read with `DR-domain.md`, which this sheet completes. Selection: `select/inv.tsv`, `select/inv-parts.tsv`. The records are the coordinator's, listed for the founder's veto.

## Parts and records

| Part | Records |
| --- | --- |
| `INV` | DR-INV-1 the stock of an item at a place; DR-INV-2 the location (branch, warehouse); DR-INV-3 the stock movement (transfer, adjustment, count); DR-INV-4 the inventory item; DR-INV-5 the purchase order |

## Who owns an item that touches two parts or hubs

- How a fulfilment is assigned to a place is DR-ORD's: point to it.

## What your rows should let a reader answer

1. How do the records state stock: per item, per place, and which quantities do they distinguish (available, committed, on hand, incoming, reserved)?
2. What places hold stock, what does a place record hold, and how does a place relate to selling and fulfilling?
3. What moves stock (a sale, a return, a transfer, an adjustment, a count, a purchase order)? Who may move it, with what reasons, and which events report it?
4. What rules and bounds do the platforms state on stock: overselling, reserving, tracking switched off?

By part:
- `INV`: questions all.
