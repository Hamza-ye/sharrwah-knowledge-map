# The context map

This document is generated from the model's tables. A change is made in the tables, never here: the next build writes it again.

New to these pages? [How to read these pages](key.md) explains each id, word and mark.

Of the 9 links it shows, 8 are not yet reviewed.

## Contexts

### Stock (CTX-1)

- Its boundary is a reading: The test, the same for every pair of the six records: a word parts two records where it is said of the same thing and means two things. A word said of two different things, each named with it, is two facts and not one term with two definitions. DR-INV-1's terms are defined; the other five records have none yet, so the words of their rows were read. What these three records share (item, place, stock, variant, stocked at a place) has one meaning in all. Two words were weighed and part none of them. Active, or deactivated, is said of an item at a place, whether it is sold from there (DRF-INV-10), and of the place itself, whether it is in use (DRF-INV-12): two things. Safety stock is said of one thing with two meanings, units kept back or a limit at which sales stop, but the platforms differ on it within the rows of DR-INV-1 and of DR-INV-2 alike (DRF-INV-3, DRR-INV-2, DRF-INV-21), so it parts platforms and not records.
- DR-INV-1, the stock of an item at a place
- DR-INV-2, the location
- DR-INV-4, the inventory item

### Catalogue (CTX-2)

- Its boundary is a reading: Out of stock parts the product from Stock: of one product it is a status the merchant sets (DRS-CAT-6), or what the units left come to (DRS-INV-2, DRR-INV-2), so a product can be the one and not the other. The variant shares no word with Stock that means something else, so the test alone doesn't part it; it stands with its product, with which it shares draft, published, option and the prices, each in one meaning (DRF-CAT-22, DRF-CAT-23, DRF-CAT-29). Active parts nothing here either, by the same test as in Stock: a product ready to sell (DRS-CAT-1) and a place in use (DRS-INV-4) are two things.
- DR-CAT-1, the product
- DR-CAT-2, the variant

### Orders (CTX-3)

- Its boundary is a reading: Returned parts Orders from Stock: of the items of one order it is that the buyer sent them back (DRS-ORD-21), or that they can be sold again though none ever left (DRA-INV-3). So a cancelled order's units are returned, and the order is not. One setting of the order uses Stock's meaning, and says to stock (DRT-ORD-9). Held parts nothing: an order held for review (DRS-ORD-11) and units held for an order (DRF-INV-9) are two things. Between Orders and the Catalogue no boundary was found: draft, archived and pending are said here of an order and there of a product (DRS-ORD-30 and DRS-CAT-2, DRE-ORD-6 and DRS-CAT-3, DRS-ORD-1 and DRS-CAT-20). They are still not put together: the rows read share no term of one thing, so nothing shows one language either, and no relation crosses between them here. Open until DR-ORD-1 is restated.
- DR-ORD-1, the order

## Crossings

### CX-1: Anticorruption Layer

- From Catalogue (CTX-2) to Stock (CTX-1)
- Why: The pattern's words are of a layer that gives what the upstream system has 'in terms of your own domain model'. Stock has its own term for what is sold, the item (DT-1), one name for a product or a variant, and a record of its own for it, DR-INV-4. Where that record exists, the stock points to it and not to the catalogue (DRF-INV-1, at Shopify), and what crosses is DRF-INV-38, from the item to its variants: it isn't restated here, so it is named and not listed. Where a platform has no such record, the stock points to the product or the variant itself (DRF-INV-1, at Salla and Zid), and so does a hold (DRF-INV-9): these are the lines listed, and for them alone Conformist would fit. The class holds the item, so the map takes the layer. The catalogue is upstream: it says what is sold, counted or not. A reading.
- Crosses by DRF-INV-1, the item whose stock it is
- Crosses by DRF-INV-9, the stock held for an unpaid order, and when the hold expires

### CX-2: Customer/Supplier Development

- From Stock (CTX-1) to Orders (CTX-3)
- Why: The pattern's words are that 'downstream priorities factor into upstream planning'. Orders is the customer: it asks Stock to keep units for an order, to free them, and to take them as sold, and how long they are kept follows the order's payment and a setting of the order (DRT-ORD-11). Stock is the supplier, and upstream: it counts, corrects and moves units with no order at all, and of an order it needs to know only its id and an end (DRF-INV-9). Partnership was weighed: its words are that a failure in either is a failure for both, and Stock goes on without Orders. What is asked across the line is in decision-1. A reading.
- Crosses by DRF-INV-9, the stock held for an unpaid order, and when the hold expires

## Known issues, as questions

- Stock (CTX-1): its records were placed by a reading of their rows' words. Do their terms, once defined, bear it out?
- Catalogue (CTX-2): its records were placed by a reading of their rows' words. Do their terms, once defined, bear it out?
- Orders (CTX-3): its records were placed by a reading of their rows' words. Do their terms, once defined, bear it out?
