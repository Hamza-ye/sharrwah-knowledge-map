# The fitness test recomputed on the domain's records

**What this is.** The domain's records are done when "E3 and E4 of the fitness test are recomputed for every decision whose list meets it" (`studies/class-model/briefs/DR-domain-design.md`, sections 1 and 10). This file holds those recomputations, one section per first decision, as its records land. It is on architecture's side: it judges the domain's records against what a decision needs, and the domain's rows hold nothing of it (the design, section 6).

**Who and how.** The coordinator, reading the merged rows. Each statement names its rows and the status the merge computed at the commit given. Whether an item is answered, partly answered or not answered is *a reading*. The independent review of the architecture plan, before GM, checks this file with the rest.

**The measure.** Each section goes through the decision's "what it needs" list in `architecture/fitness-test.md`, item by item. That list is itself a reading of practice, never independently reviewed (its own E1). Where the rows show that an item is practice rather than what the class does, this file says so.

## Decision 3. Money records and currency

At `622bbd2f`: money's eleven records, read, reviewed independently (`studies/class-model/domain/review/money.tsv`), corrected, and widened to the five platforms' statements. 407 rows with a computed status (11 records and 396 items): established 73, varies 52, inferred 53, disputed 5, open 223, absent 1. 21 qualities more, which carry no status.

### Answered by the rows

| Need (fitness test, D3) | Rows, and their status |
| --- | --- |
| An amount with its currency entry | DRF-PAY-49, the amount's value (established); DRF-PAY-50, the currency carried with it (established); DRF-PAY-51, ISO 4217 codes on all five platforms (established). **The list's "smallest unit" is practice, not the class:** the platforms keep decimal values (DRF-PAY-49's cells) |
| The order's money, in the buyer's and the store's currency, with the rate | DRF-ORD-1, total; DRF-ORD-5, tax; DRF-ORD-6, discounts; DRF-ORD-8, received; DRF-ORD-12 and DRF-ORD-13, both currencies; DRF-ORD-14, the rate: all established. DRF-ORD-3, subtotal, DRF-ORD-7, fees, and DRF-ORD-9, outstanding: varies. DRF-ORD-4, shipping: disputed. The order's lines are ORD-A's, not yet read |
| Payment records, with their provider and state | DRF-PAY-1, amount; DRF-PAY-4, status; DRF-PAY-9, provider: established. DRF-PAY-3, the kind (authorization, capture, sale, void, refund): inferred only |
| The balance held for the merchant, and the fee | DRF-PAY-17, the balance (established, four platforms); DRR-PAY-8, payments go to it first (established); DRF-PAY-39, the processing fee, and DRR-PAY-40, deducted before the balance (established); DRR-PAY-60, a processor, not the platform, settles the funds (established) |
| The order's payment state, as a lifecycle | States: DRS-ORD-1 awaiting payment, DRS-ORD-4 paid, DRS-ORD-6 refunded (established). What moves it: DRE-EXT-2, the payment event (varies); DRR-ORD-1, marking paid and its preconditions (open, Shopify); DRR-ORD-2, paid in full when received reaches the total (open, Shopify); DRR-ORD-6, a manual method starts not yet paid (varies). *A reading:* the common lifecycle is awaiting payment, then paid, then refunded, assembled from these rows |
| A bank transfer, from the order to its confirmation | DRR-PAY-12, paid into the merchant's own account (established); DRF-ORD-26, the account (varies); DRF-ORD-27, the receipt (inferred); then marking paid (DRR-ORD-1, DRR-ORD-6) |
| Instalments, which the provider pays | DRR-PAY-13, collected and paid by the provider, outside the balance (established); DRR-PAY-69, paid in full with the platform's payouts (established, Shopify and BigCommerce). *A reading:* this is a variation point, not a contradiction |
| A refund, back to its method | DRR-PAY-1, needs balance to cover it (established); DRR-PAY-4 (Zid), DRR-PAY-5 (Salla) and DRR-PAY-7 (WooCommerce), how it returns (each open, one platform) |
| What varies by market, and by store | DRR-PAY-65, payout timing by country (established); DRR-PAY-76, the fee by country, currency and method (established); DRR-EXT-6, gateways by country (established); DRT-PAY-9, the store's default currency (established) |

### Partly answered

| Need | What is missing |
| --- | --- |
| The payout's lifecycle | DRS-PAY-17 to DRS-PAY-20 and DRS-PAY-28 are Shopify's alone, except DRS-PAY-18, paid (inferred, Shopify and WooCommerce). No platform's event list has a payout topic (DRE-EXT-8, absent) |
| Refunds as records | DRF-PAY-2, DRF-PAY-13 and DRF-PAY-14 are cited from Shopify and WooCommerce only. Zid holds a refund status on the transaction (DRF-PAY-70, open) |
| App charges | DRF-PAY-47 and DRS-PAY-22, the subscription's status: inferred |
| Currencies' decimals and rounding | DRF-PAY-55, cash rounding (open, Shopify); DRT-PAY-13, decimals shown (open, WooCommerce). *A reading:* each currency's decimals are ISO 4217's, a standard, not a platform's choice |
| Totals equal their lines, rounded by a stated rule | Not held as a rule. The lines are ORD-A's |

### Not answered, and where each goes

| Need | Why not | Where it goes |
| --- | --- | --- |
| Cash on delivery, from the order to the courier's settlement | Its rules are held (DRR-PAY-9, established; DRR-PAY-10 and DRR-PAY-11, open; DRR-PAY-25, varies; DRR-PAY-42, inferred), and Salla's balance for it (DRF-PAY-60). No state of the collection, remittance or settlement is held as a row. The extracts hold the fields: Salla's order and shipment `cash_on_delivery`, Zid's `cod_confirmed`, Salla's wallet `latest_payment.cod` | ORD-A and ORD-B, question 7 (`studies/class-model/briefs/DR-run-ord.md`) |
| Invoices and credit notes, and an invoice up to the tax authority's acceptance | DR-ORD-8 is not yet read; DRF-ORD-11 (Zid) and DRE-EXT-13 (Salla) are open | ORD-A for the record; the law is S-05's |
| Store credit and gift cards | No run reads them. The founder's hub list for money names payments, payouts and every amount's currency | Reported at GM as not read |
| The qualities: paid equals the sum of successful transactions; each payment event takes effect once; invoice numbers without gaps | DRR-ORD-2 holds the first for Shopify. The event qualities are DR-EXT-1's (DRQ-EXT-7 to DRQ-EXT-9). Numbering is ORD-A's | ORD-A; the qualities pass |

### E3 and E4, recomputed

- **E3, shapes** ("every object on the decision's list has its fields cited at a commit from two or more platforms, one of them Salla or Zid where held"): it passes for the transaction, the balance, the fee, the amount and its currency, and the order's money. It passes partly for the refund and the payout. The invoice waits for ORD-A. Store credit and gift cards are not read.
- **E4, states** ("every flow on the decision's list has its states cited from two or more platforms"): it passes for the order's payment and the transaction. It passes partly for the payout, the refund and app charges. It fails for cash on delivery, which goes to ORD-A and ORD-B's question 7, and for the invoice, which waits for ORD-A and S-05.

*A reading, for the decision side:* money's rows serve the core of decision 3. The order's payment lifecycle, the transaction, the balance and the bank transfer can be assembled from what is held. So the brief needs no general change for transitions. The one lifecycle a reading can't assemble is cash on delivery's, and the order's run reads it next.
