*Recorded by the coordinator on 15 December 2026, after a reader's question on Shopify's stock status. A measurement, read only: no domain row is changed by it.*

# Shopify "not held" sample: result

I checked 50 of the 813 merged domain rows whose Shopify cell is `- | not held` while another platform holds the item. The rows are a sample the coordinator drew, stratified by file, with seed 20261215. The population is [`shopify-not-held-population.tsv`](shopify-not-held-population.tsv), and the result is [`shopify-not-held-sample.tsv`](shopify-not-held-sample.tsv). The evidence is observed-sh at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6): the admin GraphQL schema 2026-10 ([`structures/shopify/admin-graphql-schema/2026-10/items.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl)), its `WebhookSubscriptionTopic` enum (236 values), and the help center ([`structures/shopify/help-center/help.shopify.com@en-ar/md/en/`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en)). Each row's locator and quote are in `sample-result.tsv`.

Every classification is a reading by one reader. Nobody else has checked them, and [`check_report.py`](../../../../method/check_report.py) has not been run on the quotes.

## Counts by class

| class | n | share | Wilson 95% |
|---|---|---|---|
| held directly | 12 | 24% | 14% to 37% |
| held differently | 29 | 58% | 44% to 71% |
| not Shopify's | 6 | 12% | 6% to 24% |
| unclear | 3 | 6% | |
| **held (directly or differently)** | **41** | **82%** | **69% to 90%** |

How the interval was computed:
- The sample was stratified by file, and I counted it as a simple random sample of 50 for the Wilson interval.
- A post-stratified estimate weights each file's share by its size among the 813. It gives 81.6%, about 663 rows, which is close to the simple 82%. The sample's allocation is close to proportional.
- Sensitivity check: three of the "held differently" readings are loose: DRA-STO-3, DRX-CHN-2 and DRR-ORD-16. Counted as unclear instead, the held share is 38/50 = 76%, with a Wilson interval of 63% to 86%.

## Counts by file

| file | in 813 | sampled | directly | differently | not Shopify's | unclear |
|---|---|---|---|---|---|---|
| rules | 212 | 13 | 4 | 5 | 3 | 1 |
| fields | 199 | 12 | 2 | 8 | 1 | 1 |
| settings | 117 | 7 | 3 | 3 | 1 | 0 |
| actors | 110 | 7 | 2 | 5 | 0 | 0 |
| states | 86 | 5 | 0 | 5 | 0 | 0 |
| events | 69 | 4 | 0 | 2 | 1 | 1 |
| extensions | 18 | 1 | 0 | 1 | 0 | 0 |
| records | 2 | 1 | 1 | 0 | 0 | 0 |

- All 5 sampled states and all 7 sampled actors have a Shopify counterpart.
- Most of the "not Shopify's" rows are rules: a Salla-specific constraint, such as a one-way multi-warehouse switch, a condition limited to food and service products, or a plan gate on custom fields.

## Patterns of "held differently" (29)

1. **A different record or status axis (10).**
   - Shopify keeps the thing on a neighbouring record, or on a separate status.
   - "Shipped" and "held for review" are on the fulfilment status, not the order status: `OrderDisplayFulfillmentStatus`, `FulfillmentHoldReason`.
   - Shipment history is `FulfillmentEvent`.
   - Setting changes come from `Shop` and `shop/update`.
   - The verification bank account is `ShopifyPaymentsAccount.bankAccounts`.
   - The invoice's tax is `Order.taxLines`, and its link is the order status page.
   - A return names its fulfilment line.
   - The countries the store operates in come from Markets and `Shop.shipsToCountries`.
   - A channel's listing status is per-product `ProductResourceFeedback`.
2. **Derived from other fields (4).** The customer's city is `defaultAddress.city`. "Coupon purchased" is an abandoned checkout's `discountCodes` with `completedAt` set. A trial start is `app_subscriptions/update` with `trialDays`. The invoice's lines come from the order's lines. This is the reader's DRF-INV-6 pattern.
3. **A setting, template or plan assignment (4).**
   - VAT invoices generated "when orders are placed".
   - Search & Discovery's out-of-stock display.
   - The packing slip as an editable Liquid template.
   - A POS plan (Pro or Lite) per location.
4. **Shopify does it itself, by another mechanism (4).**
   - Shopify converts currencies; Zid's partner converts the order total.
   - The buyer picks a country and the currency follows the market.
   - A custom app token replaces an API key pasted into the outside service.
   - Identity verification goes through Stripe's portal.
5. **The same need with different values, gates or states (4).**
   - A product holds up to 250 media, against Salla's 10 images.
   - Agentic access is open to the owner or to staff with the permission, where BigCommerce's MCP is owner-only.
   - A store is frozen, paused or deactivated rather than expired.
   - A payments account goes on hold, rather than a balance being frozen.
6. **Apps or Flow (3).** A low-stock threshold is set in a Flow workflow. Customers edit orders through apps. Marketing is reported through `MarketingActivity`.

Tags and metafields served none of the 50. The "manageable rather than hard-coded" reading holds, but its usual form is a separate record or status axis, or a derivation. Free-form tags and metafields don't come up.

## A second finding: where the direct misses sit

Of the 12 "held directly" rows, 8 are held only in the help center and not in the admin schema:
- inventory stock counts at a location;
- VAT invoices;
- the cookie banner;
- order routing;
- custom app distribution;
- role-based permissions;
- carrier-rate mark-ups;
- payouts needing a connected bank account.

The other 4 are in the schema and were simply missed: the discount activate and deactivate mutations, `currentStaffMember`, `ShopifyPaymentsPayout.gross`, and BXGY `usesPerOrderLimit`.

A reading: the Shopify cells look as if they were filled mainly from the schema, so features that only the help describes were missed. I haven't checked how the cells were built.

## What this implies for the 813 (a reading)

- `- | not held` doesn't reliably say that Shopify lacks something. By this sample, roughly 560 to 730 of the 813 have a Shopify counterpart (69% to 90%).
- About 115 to 300 of them (14% to 37%) are plain misses of the same thing.
- Only about 50 to 195 (6% to 24%) look truly absent from Shopify.
- Any comparison or decision that counts "Salla or Zid has it, Shopify doesn't" from these cells overstates the gap by a large factor.
- A cell needs a way to say "held differently (how)". "Not held" should name the list it was checked against, such as the webhook topic enum or a type's fields. Only those 6 of the 50 could name one.
- Some "held differently" cases show that the other platform's item is itself a local design choice, such as an order sub-status or a per-item threshold. Shopify's way is a real alternative model to weigh, not a missing feature.

## Cost of checking all 813 the same way

This run's pace, from my own run:
- I made about 33 tool calls for the 50 rows, roughly 0.7 per row. Searches were batched, and one help page often answered several rows. The VAT invoice pages answered 6 invoice rows.
- The wall clock read 325 s from the first `date` to the last. That looks low for this amount of work, so treat the clock as unreliable and use the call count instead.
- The context reached roughly 100k tokens. Counting cached re-reads across the calls, total input was probably 1.5 to 2.5M tokens. That figure is an estimate; [`count_tokens.py`](../../../../method/count_tokens.py) was not run.

Estimate for the remaining 763 rows (an assumption: the pace stays the same):
- about 15 runs of 50 rows, or 8 runs of about 100 rows if each run gets one or two files, so the help pages are reused within a run;
- about 530 tool calls in all;
- about 25 to 40M input tokens, mostly cache reads;
- run 4 agents in parallel, so it takes 4 rounds.

Two more checks would add about 20%:
- a second reader on the "held differently" and "unclear" rows;
- [`check_report.py`](../../../../method/check_report.py) on the quotes.

A cheaper first pass:
- First, check only the rules and fields files (411 rows, half the population). They hold most of the "not Shopify's" rows and most of the misses.
- Second, accept the states and actors rows as probably held. All 12 sampled were held.
