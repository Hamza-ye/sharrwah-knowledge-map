# The context map

This document is generated from the model's tables. A change is made in the tables, never here: the next build writes it again.

Of the 9 links it shows, 9 are not yet reviewed.

## Contexts

### Stock (CTX-1)

- Its boundary is a reading: DR-INV-1's terms are defined; the other two records have none yet, so their rows' words were read. Every word they share with DR-INV-1 (item, place, stock, stocked at a place) means one thing in all three. One word does need two meanings, safety stock: units kept back, or a limit at which sales stop (DRF-INV-3, DRR-INV-2, DRF-INV-21). Both meanings are found within DR-INV-1's own rows, by platform, so the word parts no two records.
- DR-INV-1, the stock of an item at a place
- DR-INV-2, the location (branch, warehouse)
- DR-INV-4, the inventory item

### Catalogue (CTX-2)

- Its boundary is a reading: Out of stock needs two meanings. In the catalogue it is a status the merchant sets on a product (DRS-CAT-6); in Stock it is what the units left come to (DRS-INV-2, DRR-INV-2), so an item can be one and not the other. Active does too: a product ready to sell (DRS-CAT-1), and a place in use (DRS-INV-4). The variant stands with its product: its rows speak of the product and its options (DRF-CAT-22, DRF-CAT-23), and share no word with Stock that means something else.
- DR-CAT-1, the product
- DR-CAT-2, the variant

### Orders (CTX-3)

- Its boundary is a reading: Returned needs two meanings. For an order it is that goods came back from the buyer (DRS-ORD-21); in Stock it is that units kept for an order that was cancelled can be sold again, though none ever left (DRA-INV-3). Held does too: an order held for review (DRS-ORD-11), and units held for an order (DRF-INV-9). Draft parts Orders from the Catalogue: an order not yet placed (DRS-ORD-30), and a product not yet published (DRS-CAT-2).
- DR-ORD-1, the order

## Crossings

### CX-1: Conformist

- From Catalogue (CTX-2) to Stock (CTX-1)
- Why: Stock keeps no idea of its own of what is sold: it takes the catalogue's products and variants by their ids and translates nothing (DRF-INV-1). The one stock-side record of the item, DR-INV-4, is joined to the variant and describes it no further than its stock (DRF-INV-38). The pattern's words are of adhering to the upstream model, and the catalogue is upstream: a reading.
- Crosses by DRF-INV-1, the item whose stock it is
- Crosses by DRF-INV-9, the stock held for an unpaid order, and when the hold expires

### CX-2: Partnership

- From Stock (CTX-1) to Orders (CTX-3)
- Why: Each fails without the other. An order whose units are not kept can be sold twice (DN-INV-1), and units kept for an order come free only when the order's payment is settled one way or the other (DN-INV-15); where a source shows the wait running out, the order itself is cancelled with it (DRR-ORD-13). So neither is upstream. That this holds for the class, and not only where such a hold was read, is a reading.
- Crosses by DRF-INV-9, the stock held for an unpaid order, and when the hold expires

## Known issues, as questions

- Stock (CTX-1): its records were placed by a reading of their rows' words. Do their terms, once defined, bear it out?
- Catalogue (CTX-2): its records were placed by a reading of their rows' words. Do their terms, once defined, bear it out?
- Orders (CTX-3): its records were placed by a reading of their rows' words. Do their terms, once defined, bear it out?
