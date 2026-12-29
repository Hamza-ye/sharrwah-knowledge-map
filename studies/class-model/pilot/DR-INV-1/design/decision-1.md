---
status: proposed
date: 2026-12-29
decision-makers: not named; this model proposes and does not decide
affects:
  - DN-INV-1
  - DN-INV-4
  - DN-INV-7
  - DN-INV-10
  - DN-INV-15
  - DN-INV-22
  - DR-INV-1
  - DRF-INV-3
  - DRF-INV-9
  - DRA-INV-2
  - DRA-INV-3
  - DRT-ORD-11
  - DRF-ORD-28
  - DRR-ORD-3
  - DRR-ORD-13
  - DRR-ORD-21
  - DRR-ORD-28
  - DRA-ORD-9
---

# How units kept for an order that isn't paid are recorded, and what frees them

## Context and Problem Statement

A store accepts an order before its money has come. From that moment the units ordered must not be sold to anyone else (DN-INV-1). If the payment is no longer awaited, they must be for sale again without staff putting them back (DN-INV-15). What does the model record while they are kept, and what ends it: a thing of its own, a named quantity, or only a lower count?

The answer bears on the shape of the record of stock, DR-INV-1: whether a relation to the order exists there (DRF-INV-9), whether one of the named quantities is counted or added up (DRF-INV-3), and where the time to stop is held (DRT-ORD-11, DRF-ORD-28, DRR-ORD-28).

**What the sources show, Shopify first:**

- **Shopify** keeps units in two steps.
  - **While a payment is being taken,** it sets the units aside apart from the count and in the same database, by item and location: "When payment starts, we mark items as reserved (a short hold, e.g. several minutes)", and "When payment succeeds, we permanently deduct quantity from the inventory ledger" (source S1). If the payment fails, "the hold is released until the customer reaches the payment method page again" (S2; the same page is under DRR-ORD-21).
  - **Once there is an order,** its units are in a quantity named at each place: "**Committed** inventory refers to the number of units that are set aside and can't be sold, such as units in an unfulfilled order, reserved in a draft order, or in a transfer that's marked as ready to ship" (DRA-INV-2). For whom is read elsewhere: the order says whether its units are reserved (`Order.confirmed`, S3), and a change of a quantity can name the order it was made for (S4).
  - **What ends it** is a step on the order or the draft. An order whose only payment is an OXXO voucher "is canceled automatically and the inventory on it is released" in one (DRR-ORD-13). A draft's units go back after a set time (DRR-ORD-28). For other orders the merchant builds a workflow that waits and cancels (DN-INV-15, the Shopify cell).
  - **Goods that go before the money:** an order's terms can make its payment due "on the date that you fulfill all items in the order", or up to 90 days after it was issued (S22). An order to be paid in cash on delivery stands as unpaid until staff mark it paid (S23).
  - **A part paid first:** where a part was paid another way and the voucher's payment fails, "The order stays open with the other payment applied and its inventory reserved", for staff to cancel or refund (S24).
  - **A late payment:** the voucher's order stays open for up to 3 business days after the barcode expires, "so that a payment made close to the expiry time can still be confirmed" (S5), and "You can't safely cancel an OXXO order while the payment is still pending" (S6). For other providers too, restocking and cancelling may be blocked while a payment is processed (S7).
- **WooCommerce** keeps a table with one line for each order and product: the quantity held, and when the hold expires (DRF-INV-9). A line counts while its order is pending, or is still the draft that the checkout keeps, and its time has not passed (S8). The draft holds units only from the moment the buyer submits the checkout (S9).
  - **The end of the hold and the end of the order are two steps.** The line stops counting when its time passes. A task that runs once in each holding time cancels the orders that have been pending and unchanged for that long, and only those made in the checkout (S10). In between, the units can be sold to another, while the payment page still takes the first buyer's money: it checks the stock again for a failed order only, since "Pending orders do not need this check because stock is held" (S11). That the gap can be nearly as long as the holding time is a reading of the code; no source reports a unit sold twice.
  - **A payment that comes after the order was cancelled** is accepted: it moves the order to processing, and the count is lowered with no look at what is left (S12, S13). A reading of the code.
  - **An order that awaits a bank transfer or a cheque** has its units taken off the count instead, and nothing found frees them by itself (S14, S15).
  - **An order to be paid in cash on delivery** goes on to processing, since "payment won't be taken until delivery" (S25), and its units are taken off the count then (S14).
- **Salla** takes the units off the count and puts them back. One store's log shows the count go from 22 to 21, "Quantity reserved for an unpaid order", and 19 minutes later from 21 to 22, "Stock returned after canceling an unpaid order", done by the system (DRA-INV-2, DRA-INV-3; S16, S17). The order holds the time its pending payment ends (DRF-ORD-28). The same platform names a reserved and a committed quantity elsewhere (DRF-INV-3); what they mean is not stated.
- **Zid** keeps a product for 30 minutes once the buyer reaches the card payment page, before there is a paid order, and then returns it to the quantity (DRR-ORD-21). How it is recorded is not stated.
- **BigCommerce:** not read for this need.

**Why this decision is written first.** While it waits, two things are lost that can't be got back later:

- **A unit sold to two buyers.** Where an order can still be paid after its units were freed, one of the two is let down, and no later change of the model undoes it.
- **For whom units were kept, and until when.** For an order still open it can be rebuilt from the order. For one closed since, or a hold that was no order's, it can't. The log above shows it: it names the order when a store order lowers the count (S18), and names none for the units it reserves and returns (S16, S17).

Both are lost by leaving open what is asked of Stock and what ends it, not by leaving open the shape. Of the other candidates nothing of the kind was found: what they leave open is where a limit, a switch or a list stands, which can be set again later, or how the units on a shelf are told apart, which a new count of the shelf can put right. A reading of their rows.

## Decision Drivers

- **Not sold twice:** units kept for one order can't be bought by anyone else while that order stands (DN-INV-1).
- **Freed without staff, and only when the payment is no longer awaited** (DN-INV-15). That is not when a clock runs out, if the money can still arrive.
- **Seen apart:** the merchant can tell units kept for an order from those for sale (DN-INV-4).
- **The figures agree:** the item's total and the quantities at its places stay in step while units are kept and freed (DN-INV-22).
- **What can't be got back later** is settled first, and what can wait, waits. Reading.

## Considered Options

- What crosses the boundary now, the shape later
- A record of its own for each hold
- A named quantity at the stock, with the end kept on the order
- Units taken off the count, and put back

## Decision Outcome

Proposed: "What crosses the boundary now, the shape later", because the evidence favours none of the three shapes yet, and what keeps a unit from being sold twice is the same under each: that no unit is freed while its order can still be paid for it.

**What is fixed now, whatever the shape:**

1. **Every request names for whom,** by its kind and its id, with the item, the units, the place where it is known, and the end where there is one. Stock is asked three things: keep these units, free them, they are sold. The last is said when the order is paid in full or when the units are sent, whichever comes first, and after it no end frees them. Each is written down with the same facts, so that the history says for whom and until when.
2. **No payment is taken for units that are neither kept for the order nor already sent for it.** The step that frees units also closes the order to payment for them: both happen, or neither. An end that passes calls for that step, and frees nothing by itself. Units already sent are not freed, and what is owed for them stays open to payment. Units that come back count as sent no longer: the step that puts them up for sale closes the order to payment for them. A buyer who tries again first has the units kept again, and is refused if none is left.
3. **The end is the last moment a payment can still be confirmed,** not the last moment the buyer may pay. While a payment is being processed, the units stay kept. Where nobody can say when that moment is, as with a transfer between banks, or where the money is to come after the goods, the merchant sets the end, or leaves it empty and closes the order itself. Where a part of the money has come, neither an end that passes nor a payment that fails frees anything: the merchant is told, and says what becomes of that part.

**What the shape has to pass, when it is chosen:** units kept are shown apart from units for sale (DN-INV-4), and by place where the request names one. This can wait with the shape: what the requests write down tells the two apart later. The third shape doesn't pass it by itself, since units kept look like units sold.

**For whom a hold may be kept:** an order; a checkout whose payment is being taken; a draft order; a transfer between places; an app that sets units aside. Each is shown by a source (DRA-INV-2, DRR-ORD-21, DRR-ORD-28, S8, S19). A cart is not among them: at Shopify "Inventory is held only when the customer submits their payment information" (S2). Rules 2 and 3 are of orders and checkouts. What ends a hold of the other three is left to them.

**How the units, the order and the payment stay consistent.** Unless a row says otherwise, nothing has been paid yet and nothing sent.

| What happens | The order | The units |
| --- | --- | --- |
| The buyer pays in time | is paid | are sold: at no moment are they for sale in between. Whether the count falls then, as at WooCommerce (DRR-ORD-3), or when the goods are sent, belongs to the shape |
| The goods go before the money | stays open to payment | are sold when they are sent; no end frees them |
| A part of the money has come, and the rest fails or the end passes | stays open, and the merchant is told | stay kept until the rest is paid, the goods are sent, or the merchant gives the part back and closes the order |
| The payment fails | is closed to payment, or waits for a new try | are freed in the same step; a new try has them kept again first |
| The end passes, and nothing is being processed | is closed in one step with the units | are freed in that step |
| Money comes for an order already closed | is opened again only if its units can be kept again; if not, the money goes back, and the merchant is told | are never taken from what is kept for another |

**What it doesn't cover:** items whose units aren't counted (DN-INV-10) or that go on selling after they have run out (DN-INV-7), and orders whose units are to be set aside only when they are sent, which Shopify allows for a selling plan (S20). There nothing is kept, so the rules don't apply, and nothing can be sold twice in this sense. Nor does it cover how units come back once they are sold.

**On the shapes,** what the evidence says so far:

- For the short hold while a payment is taken, Shopify's own account favours none of the three (S1). A quantity for each item, kept in Redis, "handled concurrency fine"; it failed because it and the ledger "lived in two different systems" and couldn't change in one step. In the database, "A single row with a quantity column couldn't handle the contention". What replaced both is one row for each unit that is free, and a second table for those reserved, whose rows aren't described. All of it is of Shopify's load. What it supports under any shape is that the units kept and the count change in one step.
- For an order that waits days for its money, nothing read shows the named quantity failing a driver, as long as the order's end frees it.

That this serves the drivers best is a reading. No source compares the ways.

### Consequences

- Good, because no unit is freed while its order can still be paid for it, so DN-INV-1 holds up to the last moment and after it.
- Good, because any of the three shapes can be filled later from what the requests recorded.
- Good, because a merchant can send the goods before the money comes, or take a part of the money first, under the same rules.
- Good, because how long units are kept can differ by payment: minutes for a card, days for a voucher.
- Bad, because if the step that closes an order fails to run, its units stay kept, though its time has passed. A unit too few for sale is chosen over a unit sold twice, so a late step has to be seen: it is one of the tests below.
- Bad, because units are kept until the last moment a payment can be confirmed, which is longer than the buyer has to pay.
- Bad, because where the merchant leaves the end empty, or a part of the money has come, only staff free the units: DN-INV-15 is not met for that order.
- Bad, because the question of the shape stays open, and whoever builds the record of stock has to close it.
- Neutral, because an order whose payment failed and that waits for a new try has no units kept. Its buyer can find them sold: DN-INV-1 is then not met for that order, and the buyer has to be told so when the payment fails.

**Can it be reversed?** The three shapes, yes: Shopify replaced what lies under its reservations while the store went on selling, by writing each one to both the old and the new until the new could be trusted (S1). Those were holds of minutes; for holds of days the two would run side by side for longer, a reading. The rules can be loosened at any time. What was not recorded, or was sold twice, before a rule held can't be put right by adding it.

**Can it wait?** The shape can, and with it how kept units are shown; the three rules can't.

- **The boundary that contains it** is the crossing between Orders and Stock (CX-2). While nothing outside Stock reads how the units are kept, each of the three shapes can stand behind the three requests.
- **What reopens the choice of shape,** whichever comes first:
  - the record of stock is to be built, so that a shape has to be chosen;
  - a measured load at which keeping units makes buyers wait, under the shape then in mind;
  - something outside Stock has to read single holds and can't get them from the orders, checkouts and transfers that asked for them.
- **What reopens the rules:** a case is found in which an order must stay open to payment for units that are for sale to others, other than those left out above.

### Confirmation

- An order is placed for the last unit and not paid. A second buyer can't buy it. When its time passes and nothing is being processed, the order is closed and a second buyer can buy the unit; no staff member has acted.
- The same, with the step that closes unpaid orders switched off: the unit stays kept, the order can still be paid, and the merchant is shown that its time has passed.
- The order's time passes while its payment is being processed: neither the order nor the unit changes until the payment succeeds or fails.
- The unit was freed and sold to a second buyer, and then the first buyer's money arrives: the first order is not opened again, the money goes back, and the second buyer's order is untouched.
- The order is paid in the last second of its time, at the moment the step that closes it runs: either the order is paid and the unit is sold once, or the order is closed and the unit is free.
- An order for the last unit, to be paid on delivery, is sent unpaid, and then its time passes: nothing is freed, nobody else can buy the unit, and the order is marked paid when the money comes.
- Of an order for two units, unpaid, one is sent, and then its time passes: the other is freed, and the order can be paid for the one sent and not for the other.
- A part of an order's money has come, and its time passes: the order stays open, its units stay kept, and the merchant is told.
- For any unit kept, freed or sold, at any later time, the history says for whom it was and until when.

## Pros and Cons of the Options

### What crosses the boundary now, the shape later

Three requests, each with the same facts, and the rules on what ends a hold. What Stock writes behind them is chosen when it is built.

Evidence: S1, where what lies under the same two operations, reserve and claim, was replaced; DRR-ORD-13, where the order is cancelled and its units released in one; S5 to S7, where units wait for a late payment; S10 to S13, where the order and its units end apart; S22 to S25, where the goods go before the money, or a part of it comes first.

- Good, because it settles what can't be got back later and nothing else.
- Good, because it closes the gap that each shape has where the hold and the order end apart.
- Neutral, because each request carries facts that one or other shape would not need.
- Bad, because it leaves DR-INV-1 without its final shape, so the views show a question there.

### A record of its own for each hold

One line for each order and item, with the units and the end. Units for sale are the count less the holds.

Evidence: DRF-INV-9 and DRT-ORD-11 (WooCommerce, S8 to S11). S1 says nothing either way: its rows for each unit are of units still free, and what a row of the table for reserved units stands for isn't stated.

- Good, because it says at the stock itself for whom each unit is kept, and until when.
- Neutral, because a line could name the place; WooCommerce's names none (DRF-INV-9).
- Bad, because a hold that ends by itself while its order still stands lets the units be sold twice (DN-INV-1). It then needs rule 2, and with it loses the advantage of needing no second step.
- Bad, because every sale has to read the count and the holds together, and safely: WooCommerce locks the product's stock line while it does so (S21).
- Bad, because no source read shows it for an order that waits days: WooCommerce takes the units of a bank transfer or a cheque off the count (S14, S15), and Shopify's order has a committed quantity (DRA-INV-2).

### A named quantity at the stock, with the end kept on the order

Units move from the quantity for sale to a quantity set aside, at the same place. The order, or a workflow, says when they move back.

Evidence: DRF-INV-3, DRA-INV-2, DRA-INV-3, DRR-ORD-13, DRR-ORD-28, S3 and S4 (Shopify).

- Good, because the merchant sees the units set aside, by place, with nothing to add up (DN-INV-4).
- Good, because one quantity serves orders, drafts and transfers alike (DRA-INV-2).
- Good, because units move back only through a step on the order, so freeing them and closing it can be one (DRR-ORD-13).
- Neutral, because for whom units are kept is read from the order and its lines (S3) and from the history of changes (S4), and not from the quantity.
- Bad, because if nothing acts on the order, the units stay set aside. Shopify acts by itself for a draft (DRR-ORD-28) and for one payment method (DRR-ORD-13); for other orders the merchant has to build the step (DN-INV-15).
- Bad, because one figure for each item and place is what every buyer of that item changes at once. For the short hold at Shopify's load, one database row couldn't handle that; Redis could, but apart from the ledger (S1).

### Units taken off the count, and put back

The order lowers the one count. Cancelling it raises the count again. A log says why.

Evidence: DRA-INV-2 and DRA-INV-3 (Salla; S16, S17); S14, S15 and S25 (WooCommerce, for an order on hold or to be paid on delivery).

- Good, because there is one count, and a sale reads nothing else.
- Good, because the units come back by the step that cancels the order, so the two can end together (DRA-INV-3).
- Bad, because the count no longer says what is on the shelf: units kept look the same as units sold (DN-INV-4).
- Bad, because putting back is a second write that must happen once and only once, and in the log read each is written twice, for the variant and for its product (DN-INV-22; S16, S17).
- Bad, because the log's reason names no order for the units it says are reserved or returned, though it does name one where an order made through the store lowers the count (S18). It does name the buyer.

## More Information

**Questions this leaves open:**

- Does a hold name the place its units are at? An order may not have a place when it is made: the place that does the work is a field of another record (DRF-ORD-502).
- Is Shopify's reservation while a payment is taken the same units that are then committed, and is there a moment in between? The source tells of a permanent deduction from the ledger, and not of the committed quantity (S1).
- Does Stock have to be told when units already paid for are sent? It does under a shape whose count falls only then. Nothing is lost by leaving it open, as long as the order says what was sent and when. A reading.
- What do Salla's reserved and committed quantities mean, and does its return after cancelling happen in every store? Both were seen in one store.
- What does BigCommerce do with an unpaid order's units? Not read.
- Who bears the cost where money for a closed order can't be sent back the way it came?

**The other candidates** are DN-INV-1 (which this answers in part), DN-INV-4, DN-INV-6, DN-INV-11, DN-INV-13, DN-INV-16, DN-INV-17, DN-INV-18 and DN-INV-19. The ranking says which to look at first, and is computed anew with the links, so it is not copied here. DN-INV-12 is left out, with its reason, in [`left_out.tsv`](left_out.tsv).

**Sources no row of the model holds, or that say more than the row cites:**

- **S1.** Shopify's engineering blog, 12 May 2026, "We replaced Redis with MySQL for inventory reservations", [`structures/shopify/engineering-blog/20261031T004307Z-shopify-engineering-posts/items.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/engineering-blog/20261031T004307Z-shopify-engineering-posts/items.jsonl) (`https://shopify.engineering/scaling-inventory-reservations#/loaderData/$article/article --in /contentHtml`), in observed-sh at b22c71ed1065dea228b12ab9a43aa02d9eabaae6. Reserve when the payment starts, claim when it succeeds. The old store: a quantity for each item, in Redis. The new: one row for each unit in a bounded pool, by item and location, in the ledger's database; the two run in parallel before the change. Units reserved move to a second table, and what its rows say of the checkout is not stated.
- **S2.** Shopify's help, checkout settings, [`structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/checkout-settings.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/checkout-settings.md?plain=1#L7) L7, in observed-sh at b22c71ed1065dea228b12ab9a43aa02d9eabaae6.
- **S3.** Shopify's schema, `Order.confirmed`, [`structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl) (`/data/__schema/types/2305 --in /fields/23`), in observed-sh at b22c71ed1065dea228b12ab9a43aa02d9eabaae6. "Whether inventory has been reserved for an order."
- **S4.** Shopify's schema, `InventoryAdjustmentGroup.referenceDocumentUri`, [`structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl) (`/data/__schema/types/1744 --in /fields/5`), in observed-sh at b22c71ed1065dea228b12ab9a43aa02d9eabaae6. Where a draft becomes an order, "the `referenceDocumentUri` for the inventory adjustment is a URI referencing the order ID".
- **S5.** Shopify's help, OXXO, [`structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/payments/shopify-payments/local-payment-methods/oxxo.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/payments/shopify-payments/local-payment-methods/oxxo.md?plain=1#L25) L25, in observed-sh at b22c71ed1065dea228b12ab9a43aa02d9eabaae6.
- **S6.** The same page, [`structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/payments/shopify-payments/local-payment-methods/oxxo.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/payments/shopify-payments/local-payment-methods/oxxo.md?plain=1#L31) L31, in observed-sh at b22c71ed1065dea228b12ab9a43aa02d9eabaae6. "After expiry, payment confirmation might still arrive if the customer paid before the cutoff."
- **S7.** Shopify's help, pending payments, [`structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/fulfillment/managing-orders/payments/pending-payments.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/fulfillment/managing-orders/payments/pending-payments.md?plain=1#L7-L15) L7-L15, in observed-sh at b22c71ed1065dea228b12ab9a43aa02d9eabaae6. The actions that "might be blocked".
- **S8.** WooCommerce 11.2.1, the query for units held, [`src/Checkout/Helpers/ReserveStock.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/src/Checkout/Helpers/ReserveStock.php#L267-L290) L267-L290.
- **S9.** WooCommerce 11.2.1, the checkout's own request, [`src/StoreApi/Routes/V1/Checkout.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/src/StoreApi/Routes/V1/Checkout.php#L624-L643) L624-L643. "Stock is no longer held for all draft orders, nor on non-POST requests."
- **S10.** WooCommerce 11.2.1, the task that cancels unpaid orders, [`includes/wc-order-functions.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-order-functions.php#L1113-L1152) L1113-L1152.
- **S11.** WooCommerce 11.2.1, the payment page of an order, [`includes/shortcodes/class-wc-shortcode-checkout.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/shortcodes/class-wc-shortcode-checkout.php#L128) L128.
- **S12.** WooCommerce 11.2.1, the statuses in which a payment completes, cancelled among them, [`src/Enums/OrderStatus.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/src/Enums/OrderStatus.php#L103-L108) L103-L108. And what completing one does, [`includes/class-wc-order.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/class-wc-order.php#L158-L186) L158-L186.
- **S13.** WooCommerce 11.2.1, the count lowered when a payment completes, [`includes/wc-stock-functions.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-stock-functions.php#L104-L126) L104-L126.
- **S14.** WooCommerce 11.2.1, the count lowered when an order becomes completed, processing or on hold, [`includes/wc-stock-functions.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-stock-functions.php#L124-L127) L124-L127.
- **S15.** WooCommerce 11.2.1, a bank transfer's order put on hold, [`includes/gateways/bacs/class-wc-gateway-bacs.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/gateways/bacs/class-wc-gateway-bacs.php#L406-L408) L406-L408. "Mark as on-hold (we're awaiting the payment)". And the orders to be cancelled, the pending ones only, [`includes/data-stores/class-wc-order-data-store-cpt.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/data-stores/class-wc-order-data-store-cpt.php#L552-L569) L552-L569. That nothing else frees an order on hold is what a reading of these files found, not a search of the whole release.
- **S16.** One Salla store's log, units reserved, [`raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json) (`/data/2`, `/data/3`), in observed-sa at ef100c5dc6274cbbdd3628d140e7c83de50257e6. The first is for the variant, the second for its product.
- **S17.** The same log, units returned, [`raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json) (`/data/0`, `/data/1`), in observed-sa at ef100c5dc6274cbbdd3628d140e7c83de50257e6. The same two.
- **S18.** The same log, an order through the store, [`raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json) (`/data/6`), in observed-sa at ef100c5dc6274cbbdd3628d140e7c83de50257e6. "Quantity decreased after creating order #293340666 through the store". It says nothing of payment.
- **S19.** Shopify's help, the history of adjustments, [`structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/adjusting-inventory/adjustment-history.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/adjusting-inventory/adjustment-history.md?plain=1#L189-L198) L189-L198, in observed-sh at b22c71ed1065dea228b12ab9a43aa02d9eabaae6. "Refers to inventory set aside for a draft order or by a third-party app."
- **S20.** Shopify's schema, `SellingPlanReserve`, [`structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl) (`/data/__schema/types/3112`), in observed-sh at b22c71ed1065dea228b12ab9a43aa02d9eabaae6. "Reserve inventory when order is fulfilled."
- **S21.** WooCommerce 11.2.1, how a hold is written, [`src/Checkout/Helpers/ReserveStock.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/src/Checkout/Helpers/ReserveStock.php#L221-L228) L221-L228. "this method uses pessimistic locking".
- **S22.** Shopify's help, deferred payments, [`structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/fulfillment/managing-orders/payments/deferred-payments.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/fulfillment/managing-orders/payments/deferred-payments.md?plain=1#L26-L30) L26-L30, in observed-sh at b22c71ed1065dea228b12ab9a43aa02d9eabaae6. The terms "Due on fulfillment" and "Net term".
- **S23.** Shopify's help, manual payments, [`structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/payments/manual-payments.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/payments/manual-payments.md?plain=1#L5-L10) L5-L10, in observed-sh at b22c71ed1065dea228b12ab9a43aa02d9eabaae6. "Orders that accept manual payments are marked as unpaid", cash on delivery among them.
- **S24.** Shopify's help, OXXO, an order paid in part another way, [`structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/payments/shopify-payments/local-payment-methods/oxxo.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/payments/shopify-payments/local-payment-methods/oxxo.md?plain=1#L29) L29, in observed-sh at b22c71ed1065dea228b12ab9a43aa02d9eabaae6. "review these orders and cancel or refund them yourself".
- **S25.** WooCommerce 11.2.1, an order to be paid on delivery, [`includes/gateways/cod/class-wc-gateway-cod.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/gateways/cod/class-wc-gateway-cod.php#L322-L324) L322-L324. "Payment to be made upon delivery."

Their keys, in the form the model's tables use:

```text
S1 observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/engineering-blog/20261031T004307Z-shopify-engineering-posts/items.jsonl https://shopify.engineering/scaling-inventory-reservations#/loaderData/$article/article --in /contentHtml sha256:825bc16afabdc3360a5d7ce5d9cd001e97048427d27badca5e2134182cabbec0
S2 observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/checkout-settings.md L7 sha256:8c7e067718d074d1a9458414c169a2d90a51ff18258d43320105fb13324b485f
S3 observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl /data/__schema/types/2305 --in /fields/23 sha256:3f81dca30ab6d6ac9987840ce3fa32aaa30b6e0b91ac7c60f0f1edcc85000bc5
S4 observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl /data/__schema/types/1744 --in /fields/5 sha256:2b0eed644047b4a3be26bb628652786804d0e4d0fa68b35d72692f8a179d984a
S5 observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/payments/shopify-payments/local-payment-methods/oxxo.md L25 sha256:3777f4c5770202c8c37d0f660206650f211f61d37a45ed0f0fa5dc73c028a69c
S6 observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/payments/shopify-payments/local-payment-methods/oxxo.md L31 sha256:22637e97cf16862eca14fe45193861753dd5e6467618437fbfc90f7d44ee8140
S7 observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/fulfillment/managing-orders/payments/pending-payments.md L7-L15 sha256:668a33e141e69ba50c22089e37ebabbb1aa052bb72ae9ef8794da7f2a7d5733d
S8 woocommerce-11.2.1:src/Checkout/Helpers/ReserveStock.php L267-L290 sha256:070a7853700223ac8d781185b6afa2a2ef801bba976a71e40f1fa91733f7eb9b
S9 woocommerce-11.2.1:src/StoreApi/Routes/V1/Checkout.php L624-L643 sha256:f6a77780747d388183dc5aed6b70032e09b86c790e9e9c40495a9cb0e4b61e91
S10 woocommerce-11.2.1:includes/wc-order-functions.php L1113-L1152 sha256:6a9162269974e69785d77860b2966797d11a9889b36a638865e6829c5b1cab4c
S11 woocommerce-11.2.1:includes/shortcodes/class-wc-shortcode-checkout.php L128 sha256:1ebd40ba3c38f0296cda6cdc0e7abb2bd4c17486b0583cdd515aa3fc10fc15f4
S12 woocommerce-11.2.1:src/Enums/OrderStatus.php L103-L108 sha256:c3644544e18c716585a0450a7a52c9ff7887ea06d20c2ebb2d9b0b93f9273597
S12 woocommerce-11.2.1:includes/class-wc-order.php L158-L186 sha256:1dab2674848f7263682a13f8dd4ca06b0cb0bd5dc2771bc233744ea05248936a
S13 woocommerce-11.2.1:includes/wc-stock-functions.php L104-L126 sha256:137aa1e8fe5a1a7bd00a4ba60a7147a2eb464fdc5edd7b46035b8c5e6f61cc81
S14 woocommerce-11.2.1:includes/wc-stock-functions.php L124-L127 sha256:f7ca3b138780a9d62bffe3df142ebf0e7737fba83c96f22b9c1686da695f0296
S15 woocommerce-11.2.1:includes/gateways/bacs/class-wc-gateway-bacs.php L406-L408 sha256:ffe18829e82eba6f2036a57185d87b14ac0d7ed8c4913c1fb3bc79db147de876
S15 woocommerce-11.2.1:includes/data-stores/class-wc-order-data-store-cpt.php L552-L569 sha256:5867ca7b64700740fc4d17b2e3ecffce4c5f297439f5959bf70b867f889cb1e9
S16 observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json /data/2 sha256:60fe5248a7ccb8f9b1d64e3108656ca02b9a7c09a9e15af2aea0ce4fa5615b24
S16 observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json /data/3 sha256:2a724a881c7f9b96ca9bfafb2e611cc715320323dc4329c21f59167329a2ebb4
S17 observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json /data/0 sha256:7a75968b426c36b5605bb8ecd6cdbd86e853954c2d0ddfb84272c74bdba37c59
S17 observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json /data/1 sha256:097ba5c0329f58bb3297a78b7c7de52e4be37308a5129c8d76a137da445d5cc6
S18 observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json /data/6 sha256:0a234ca905ee325d486d7766f89abb6a47801953a6bd3d86afa020649410044f
S19 observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/adjusting-inventory/adjustment-history.md L189-L198 sha256:c362d68ffc799e4ae49c1311ade64f1745ff40560b2121ad9672e564042ebca8
S20 observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl /data/__schema/types/3112 sha256:658762196a72338b6330d957037fb1da54dd80d7194442357375c802bb0e82f7
S21 woocommerce-11.2.1:src/Checkout/Helpers/ReserveStock.php L221-L228 sha256:3f6f33c9fb3774dd5c8bea8abb53dd3ebe07e19155729b19bd53221ed33747a6
S22 observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/fulfillment/managing-orders/payments/deferred-payments.md L26-L30 sha256:1b0499bca10e7e1fd816402302ecfe48f611a649cb74c15cc2ba725a76a09617
S23 observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/payments/manual-payments.md L5-L10 sha256:563a076aaf81b46f6b97c91badc49e2cf972235803ffeac3b5d0a1030697b0ea
S24 observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/payments/shopify-payments/local-payment-methods/oxxo.md L29 sha256:437b42f84ebc884fe34754cdba558a1041da44774562c699538beb6822bd79b4
S25 woocommerce-11.2.1:includes/gateways/cod/class-wc-gateway-cod.php L322-L324 sha256:0ad8294073a915e574ef1e8831c4611ed3600a7723266375bb0213d382895aa9
```
