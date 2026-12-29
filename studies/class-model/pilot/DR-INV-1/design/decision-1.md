---
status: proposed
date: 2026-12-29
decision-makers: not named; this model proposes and does not decide
affects:
  - DN-INV-15
  - DN-INV-1
  - DN-INV-4
  - DN-INV-22
  - DRF-INV-9
  - DRF-INV-3
  - DRA-INV-2
  - DRA-INV-3
  - DRT-ORD-11
  - DRR-ORD-13
  - DRR-ORD-28
---

# How units kept for an order that isn't paid are recorded, and what frees them

## Context and Problem Statement

A store accepts an order before its money has come. From that moment the units ordered must not be sold to anyone else (DN-INV-1). If the payment is no longer awaited, they must be for sale again without staff putting them back (DN-INV-15). What does the model record while they are kept: a thing of its own, a named quantity, or only a lower count?

The answer changes the shape of the record of stock, DR-INV-1. It decides whether a relation to the order exists there (DRF-INV-9), whether one of the named quantities is counted or added up (DRF-INV-3), and where the time to stop keeping is held (DRT-ORD-11, DRR-ORD-28). That is why it is a decision about the model and not about a setting.

**What the sources show, Shopify first:**

- **Shopify** names a quantity for it at each place: "**Committed** inventory refers to the number of units that are set aside and can't be sold, such as units in an unfulfilled order, reserved in a draft order, or in a transfer that's marked as ready to ship" (DRA-INV-2). The quantity doesn't say for which order. The time to stop is on the draft order: "The time after which inventory will automatically be restocked" (DRR-ORD-28). For one payment method the platform cancels the unpaid order itself and "the inventory on it is released" (DRR-ORD-13). For other orders the merchant builds a workflow that waits and cancels (DN-INV-15, the Shopify cell: configuration). Whether a record of each reservation lies behind the quantity is not stated. Its adjustment history does list "Reservation created", "Reservation updated" and "Reservation deleted" (source S1 below).
- **Salla** takes the units off the count and puts them back. One store's log shows the count go from 22 to 21, "Quantity reserved for an unpaid order", and 19 minutes later from 21 to 22, "Stock returned after canceling an unpaid order", done by the system (DRA-INV-2, DRA-INV-3; sources S2 and S3). The same platform names a reserved and a committed quantity elsewhere (DRF-INV-3); what they mean is not stated, and neither is the time to stop.
- **WooCommerce** keeps a table with one line for each order and product: the quantity held, and when the hold expires (DRF-INV-9). A line past its time is no longer counted (source S4). It holds only while the order is pending. For an order that awaits a bank transfer or a cheque, the units are taken off the count instead, and nothing found frees them by itself (sources S5 and S6).
- **Zid** keeps a product for 30 minutes once the buyer reaches the card payment page (DRR-ORD-21), so before there is a paid order. How it is recorded is not stated.
- **BigCommerce:** not read for this need.

**Why this decision comes first.** The ranking counts the records a decision reaches, and this need reaches four: DR-INV-1, DR-ORD-1, DR-CAT-1 and DR-CAT-2.

- **It rests on one reading.** The three records beyond DR-INV-1 are reached through one field, DRF-INV-9, by what this model says the field points to: the order, and the product or its variant. If it points to the order alone, the need still comes first, with two records. If the held units are taken as a type of the platform's own that points to no record, it falls to one record, and DN-INV-4 and DN-INV-8 come first together.
- **It doesn't rest on the need that holds the record's own row.** That need, DN-INV-2, is no candidate: its rows mean the same on each platform, and Shopify meets it in full. Were it ranked, it would come first with six records, since everything on the record would count as reached; without it, as here, this need does.

## Decision Drivers

- **Not sold twice:** units kept for one order can't be bought by anyone else, from the moment of the order (DN-INV-1).
- **Freed without staff, and only when the payment is no longer awaited** (DN-INV-15). How long that is differs by payment: minutes for a card, days for a transfer. Reading.
- **Seen apart:** the merchant can tell units kept for an order from those for sale (DN-INV-4).
- **The figures agree:** the item's total and the quantities at its places stay in step while units are kept and freed (DN-INV-22).
- **What can't be got back later:** a shape that drops for whom the units are kept is costly to leave. Reading.

## Considered Options

- A record of its own for each hold
- A named quantity at the stock, with the end kept on the order
- Units taken off the count, and put back

## Decision Outcome

Proposed: "A record of its own for each hold", because it is the only one of the three in which the stock itself can say for which order units are kept and until when, and so the only one in which they come free when the time passes, whether or not a later step runs (source S4).

- **What a hold says:** the order it is for, the item, the number of units, and when it ends. The end may be empty while a payment has no time limit.
- **What becomes of the named quantity:** the merchant still sees units kept for orders as one figure at the stock (DN-INV-4). That figure is the sum of the holds, and is not written apart from them.
- **This departs from what Shopify shows.** Its page and its API show one figure. Nothing read shows what lies under it, or that it is a sum. The reason to depart is DN-INV-15: Shopify meets that need for orders in general only by a workflow the merchant builds.

That this answer serves the drivers best is a reading. The sources show that each way exists and what each records; none compares them.

### Consequences

- Good, because the end of a hold can differ by order, so one store can wait minutes for a card and days for a transfer.
- Good, because a sum can always be made from the holds.
- Bad, because every sale has to read the count and the live holds together, and safely: the one platform read locks the product's stock line while it does so (source S7).
- Bad, because when the order is paid the hold must end and the units leave the count in one step; if only one of the two happens, the units are counted twice or not at all.
- Neutral, because the order still has to be cancelled by something. A hold that ends frees the units; it doesn't settle the order.

**Can it be reversed?** From this option to either of the others, yes: add the holds up, and drop the lines. The other way, only in part: a sum or a lower count doesn't say for which order units are kept, nor until when. That would have to be rebuilt from the orders still open. Reading.

**Can it wait?** The shape can; what crosses the boundary can't.

- **The boundary that contains it** is the crossing between Orders and Stock (CX-2). Orders asks Stock for three things only: keep these units for this order until this time; free them; they are sold. While nothing outside Stock reads how the units are kept, any of the three options can stand behind these.
- **What must hold from the start** is that each request names the order, the item, the units and the end. Without them the first option can't be reached later.
- **What reopens it:** something other than an order claims units (a checkout not yet ordered, a draft, a transfer between places); a payment method whose wait has no time limit; or evidence of what lies under Shopify's figure.

### Confirmation

- An order is placed for the last unit and not paid. A second buyer can't buy it. When the time passes, a second buyer can, and no staff member has acted.
- The same, with the step that cancels unpaid orders switched off: the unit still comes free.
- The order is paid in the last second of its hold: the unit leaves the count once.
- At any moment, the units kept, as the merchant sees them, are the sum of the live holds; and the item's total agrees with its places.

## Pros and Cons of the Options

### A record of its own for each hold

One line for each order and item, with the units and the end. Units for sale are the count less the holds not yet ended.

Evidence: DRF-INV-9, DRT-ORD-11, and source S4 (WooCommerce); DRR-ORD-21 (Zid) shows an end counted in minutes, not how it is recorded.

- Good, because a hold past its time stops counting by itself: only lines whose "expires" is later than now are added up (source S4). This meets DN-INV-15 without a second step.
- Good, because it says for which order each unit is kept, which the merchant needs to settle a dispute over the last one. Reading.
- Neutral, because the platform that shows it holds no place on the line (DRF-INV-9), and nothing about places was read for it. Whether a hold names a place is open.
- Bad, because it is one more record to keep in step with the order.
- Bad, because the platform that shows it doesn't use it for every unpaid order. While a transfer or a cheque is awaited it takes the units off the count, as in the third option (sources S5 and S6).

### A named quantity at the stock, with the end kept on the order

Units move from the quantity for sale to a quantity set aside, at the same place. The order, or a workflow, says when they move back.

Evidence: DRF-INV-3, DRA-INV-2, DRA-INV-3, DRR-ORD-13 and DRR-ORD-28 (Shopify).

- Good, because the merchant sees the units set aside, by place, with nothing to add up (DN-INV-4).
- Good, because one quantity serves orders, drafts and transfers alike (DRA-INV-2).
- Bad, because the units come free only when something acts on the order: the platform for a draft (DRR-ORD-28) and for one payment method (DRR-ORD-13), and for other orders a workflow the merchant has to build (DN-INV-15). If nothing acts, they stay set aside.
- Bad, because the quantity doesn't say for whom. If it is ever wrong, it can only be set right by going through the orders. Reading.

### Units taken off the count, and put back

The order lowers the one count. Cancelling it raises the count again. A log says why.

Evidence: DRA-INV-2 and DRA-INV-3 (Salla); sources S2 and S3 (the same platform) and S5 (WooCommerce, once an order is placed on hold or paid).

- Good, because there is one count, and a sale reads nothing else.
- Good, because the log keeps the reason, the time and who did it for each step (DRA-INV-2, DRA-INV-3).
- Bad, because the count no longer says what is on the shelf: units kept look the same as units sold (DN-INV-4).
- Bad, because putting back is a second write that must happen once and only once, and in the log read each is written twice, for the variant and for its product (DN-INV-22; the log's other entry of the same moment, source S2).
- Bad, because the log's reason names no order for the units it says are reserved, though it does name one for a paid sale (DRA-INV-2). So the end can't be read from it either.

## More Information

**Questions this leaves open:**

- Does a hold name the place its units are at? An order may not have a place when it is made. The place that does the work is a field of another record (DRF-ORD-502).
- Is a hold for a checkout that isn't yet an order the same thing? DRR-ORD-21 suggests a platform keeps units that early.
- What do Salla's reserved and committed quantities mean, and does its return after cancelling happen in every store? Both were seen in one store.
- What does BigCommerce do with an unpaid order's units? Not read.

**The other candidates,** in the ranking's order: DN-INV-4 and DN-INV-8, then DN-INV-1, DN-INV-6, DN-INV-11, DN-INV-13, DN-INV-16, DN-INV-17 and DN-INV-18, which reach the same number of records, capabilities and needs. DN-INV-12 and DN-INV-19 are left out, with their reasons, in [`left_out.tsv`](left_out.tsv).

**Sources no row of the model holds:**

- **S1.** Shopify's help, [`structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/adjusting-inventory/adjustment-history.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/adjusting-inventory/adjustment-history.md?plain=1#L189-L198) L189-L198, in observed-sh at b22c71ed1065dea228b12ab9a43aa02d9eabaae6. "Inventory reserved for a draft order is displayed as **Committed**, and inventory a third-party app holds is displayed as **Unavailable**."
- **S2.** One Salla store's log, [`raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json) (`/data/2` for the variant, `/data/3` for its product), in observed-sa at ef100c5dc6274cbbdd3628d140e7c83de50257e6.
- **S3.** The same file, `/data/0` for the variant and `/data/1` for its product.
- **S4.** WooCommerce 11.2.1, [`src/Checkout/Helpers/ReserveStock.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/src/Checkout/Helpers/ReserveStock.php#L282-L290) L282-L290. It adds up the holds of an item where "stock_table.`expires` > NOW()".
- **S5.** WooCommerce 11.2.1, [`includes/wc-stock-functions.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-stock-functions.php#L124-L127) L124-L127: the count is reduced when a payment is complete, and when an order becomes completed, processing or on hold.
- **S6.** WooCommerce 11.2.1, [`includes/gateways/bacs/class-wc-gateway-bacs.php`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/e9f0ba5730f0dc965d48b3d96c9d0f1b9bb945f8/evidence/product-class/woocommerce-11.2.1/files/includes/gateways/bacs/class-wc-gateway-bacs.php#L406-L408) L406-L408, "Mark as on-hold (we're awaiting the payment)"; and [`includes/data-stores/class-wc-order-data-store-cpt.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/data-stores/class-wc-order-data-store-cpt.php#L552-L569) L552-L569, where the orders to be cancelled when their time runs out are the pending ones only. That nothing else frees an order on hold is what a reading of these files found, not a search of the whole release.
- **S7.** WooCommerce 11.2.1, [`src/Checkout/Helpers/ReserveStock.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/src/Checkout/Helpers/ReserveStock.php#L221-L228) L221-L228: "this method uses pessimistic locking".

Their keys, in the form the model's tables use:

```text
S1 observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/adjusting-inventory/adjustment-history.md L189-L198 sha256:c362d68ffc799e4ae49c1311ade64f1745ff40560b2121ad9672e564042ebca8
S2 observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json /data/2 sha256:60fe5248a7ccb8f9b1d64e3108656ca02b9a7c09a9e15af2aea0ce4fa5615b24
S2 observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json /data/3 sha256:2a724a881c7f9b96ca9bfafb2e611cc715320323dc4329c21f59167329a2ebb4
S3 observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json /data/0 sha256:7a75968b426c36b5605bb8ecd6cdbd86e853954c2d0ddfb84272c74bdba37c59
S3 observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json /data/1 sha256:097ba5c0329f58bb3297a78b7c7de52e4be37308a5129c8d76a137da445d5cc6
S4 woocommerce-11.2.1:src/Checkout/Helpers/ReserveStock.php L282-L290 sha256:7c4380ccf19badbec41f8d7e8498d7191fa74b66cda463f49ba9eb2239454cad
S5 woocommerce-11.2.1:includes/wc-stock-functions.php L124-L127 sha256:f7ca3b138780a9d62bffe3df142ebf0e7737fba83c96f22b9c1686da695f0296
S6 woocommerce-11.2.1:includes/gateways/bacs/class-wc-gateway-bacs.php L406-L408 sha256:ffe18829e82eba6f2036a57185d87b14ac0d7ed8c4913c1fb3bc79db147de876
S6 woocommerce-11.2.1:includes/data-stores/class-wc-order-data-store-cpt.php L552-L569 sha256:5867ca7b64700740fc4d17b2e3ecffce4c5f297439f5959bf70b867f889cb1e9
S7 woocommerce-11.2.1:src/Checkout/Helpers/ReserveStock.php L221-L228 sha256:3f6f33c9fb3774dd5c8bea8abb53dd3ebe07e19155729b19bd53221ed33747a6
```
