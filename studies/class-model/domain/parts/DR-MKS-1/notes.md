# DR-MKS-1, the market: what markets state about payments (part OMM, first run)

This run asks only what the platforms' markets state about payments. Later runs extend this folder with the rest of the market. The market's currencies, prices in the buyer's currency and conversion (`CM-MKS-005` to `CM-MKS-007`) are PAY's capabilities, and are not written here.

## Identifiers used

- Shopify `structures/shopify/admin-graphql-schema/2026-10:Market` (hops 0), and the description of `BusinessEntity` (DR-STO-1's identifier), which states what a market does for payments.
- Salla `GET /scopes` ("List Store Scopes", docs-operations line 190 at `ef100c5d`), which the statement `SA-C-165/boundary/SA-S-0184` describes: "This endpoint allows you to list store scopes for multi-country functionality."
- Zid the dashboard route `settings/markets/:id/manage` (statement `ZD-E-b26f2068`), which shows a market with its own id.
- The statements of `CM-MKS-001` and `CM-MKS-003` in `select/money-OMM-statements.tsv`. Of Salla's 64 and Zid's 17 on `CM-MKS-001`, none states anything about payments. They state plan gates, market selection, login options, pricing, tax by market country, purchase restriction by market, and orders filtered by market (`scope_id`). The nearest is Salla's purchase restriction (`SA-E-9e8d33b5`): "checkout is blocked for delivery addresses outside that market", a rule on checkout, not on payment. It is left for the market's later run.
- The Salla partners' page statement `SA-C-304/responsible/SA-S-5129`, with the heading two lines above it (L66 of the same page), cited by a key built in `domain_keys.py`'s form.

## cap_ids (a reading)

`CM-MKS-001` (markets, for what they state about payments: DR-MKS-1, DRR-MKS-1) and `CM-MKS-003` (merchant of record: DRA-MKS-1).

## Counts

- Rows: 1 record, 1 rule, 1 actor.
- Class items Shopify alone holds: 1 (DRR-MKS-1).
- Extract rows of this record's identifiers: 29 (Shopify's `Market` and its fields). 1 is cited here; 28 stay in `extract/` at their keys. None of `Market`'s fields is of kind money, and none names payments.

## Readings, for the review

- **Root types:** Shopify `Market`, Salla's store scope (`GET /scopes`), Zid's market (a dashboard route with an id). Basis `role`, meanings `same`.
- **DRR-MKS-1** rests on `BusinessEntity`'s own description: "`Market` objects can be assigned to a business entity to determine payment processing and `Order` attribution". It is a fact at its commit that, in the Admin API 2026-10 schema (`b22c71ed`), no member of `Market`, and no input field of any type, names a business entity. Only `Order.merchantBusinessEntity`, `ShopifyPaymentsPayout.businessEntity` and the two `QueryRoot` fields do. So the schema doesn't show which field holds the assignment.
- **Records not paired by name:** Salla's MoR partner (DRA-MKS-1) is a third party offered to merchants who sell in a target market abroad. It isn't paired with Shopify's merchant-of-record app on the order (DRA-ORD-2): one is a partnership area on a marketing page, the other a field of each order.

## The coordinator's questions

**Question 2, the merchant of record:** Salla states a partnership area, "المدفوعات و البيع بالنيابة (MoR)", whose partner collects payments and manages taxes, settlements and financial obligations in the target market (DRA-MKS-1). Neither the order nor the market names it in any field held. Open rows: DRA-MKS-1, DRR-MKS-1.

**Question 4, payouts:** not answered by these rows.

## What BigCommerce's and WooCommerce's cells reflect

- BigCommerce's and WooCommerce's cells in this record reflect the selection, not the platform. The selection took none of BigCommerce's 339 statements on the money capabilities and 4 of WooCommerce's 767 (`select/money-PAY-misses.tsv`, `money-OMM-misses.tsv`, `money-EXT-misses.tsv`).
- So a `not held` in their cells, and any answer below that these rows hold nothing of them, says what the rows hold, not what BigCommerce or WooCommerce hold. Their statements were not read in this correction; a separate pass may read them.
