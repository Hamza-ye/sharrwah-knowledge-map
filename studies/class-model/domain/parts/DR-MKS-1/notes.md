# DR-MKS-1, the market: what markets state about payments (part OMM, first run; part OMX-b, the added pass)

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

- Rows: 1 record, 5 rules, 1 actor, 1 setting. The added pass added DRR-MKS-2 to DRR-MKS-5 and DRT-MKS-1, filled BigCommerce's cell of the record row and Shopify's of DRA-MKS-1, and added a second Shopify statement to DRR-MKS-1.
- Class items Shopify alone holds: 5 (DRR-MKS-1, DRR-MKS-3, DRR-MKS-4, DRR-MKS-5, DRT-MKS-1). BigCommerce alone holds DRR-MKS-2.
- Extract rows of this record's identifiers: 29 (Shopify's `Market` and its fields). 1 is cited here; 28 stay in `extract/` at their keys. None of `Market`'s fields is of kind money, and none names payments.

## Readings, for the review

- **Root types:** Shopify `Market`, Salla's store scope (`GET /scopes`), Zid's market (a dashboard route with an id). Basis `role`, meanings `same`.
- **DRR-MKS-1** rests on `BusinessEntity`'s own description: "`Market` objects can be assigned to a business entity to determine payment processing and `Order` attribution". It is a fact at its commit that, in the Admin API 2026-10 schema (`b22c71ed`), no member of `Market`, and no input field of any type, names a business entity. Only `Order.merchantBusinessEntity`, `ShopifyPaymentsPayout.businessEntity` and the two `QueryRoot` fields do. So the schema doesn't show which field holds the assignment.
- **Records not paired by name:** Salla's MoR partner (DRA-MKS-1) is a third party offered to merchants who sell in a target market abroad. It isn't paired with Shopify's merchant-of-record app on the order (DRA-ORD-2): one is a partnership area on a marketing page, the other a field of each order.

## The added pass: readings, for the review

- **The record row:** BigCommerce's market is read as its storefront channel: "separate storefronts per region" (`S02-BC-113`), one per country sold to (DRR-MKS-2). Basis `role`, meanings `same`, as for the others; BigCommerce's channel has an id (its payment profiles name `channel_ids`, DRF-EXT-9), but no channel schema is in the selection.
- **DRR-MKS-1:** Shopify's help states the same rule as the `BusinessEntity` description: "Markets control which entity processes transactions for a given region." (`SH-C-005/decides/SH-S-0257`). The cell now cites both; they don't differ.
- **DRR-MKS-2** (BigCommerce): each country, set up as its own storefront, has its own payment methods (`S02-BC-164`, `S02-BC-172`). It is the only statement read that says a market carries its own payment methods. It is not joined to DRR-MKS-1: Shopify's market chooses the entity that processes payments, not the methods offered.
- **DRA-MKS-1**, now `role: shopify, salla`, `differ`: Shopify's Managed Markets, under which "Global-e becomes the _merchant of record_" and handles duties, taxes and international regulations on every order (`SH-C-110/responsible/SH-S-0563`, `SH-S-7216`, `SH-S-0564`), beside Salla's partnership area for merchants selling in a target market abroad. Both name a third party acting as merchant of record for sales abroad; Shopify's is a service offered with a named party, Salla's an area the platform seeks partners for. Salla's items are cited by keys built in `domain_keys.py`'s form, not by a statement's `cite_key`, so the group is `role`, not `declared meaning`.
- **DRR-MKS-4** (Shopify): the money's path under Managed Markets: Shopify Payments processes the transaction and holds the money in a Global-e account (`SH-C-110/responsible/SH-S-0565`).
- **Left:** Shopify's statements on markets at large (what customizations control, the backup region, the market webhooks and scopes), WooCommerce's selling and shipping locations (16 statements: they limit the countries sold to and shipped to, and state nothing on payments), and BigCommerce's statement that a store has its own payment methods (`BC-C-086/where/BC-S-0469`: the store, not a market). `SH-C-110/decides/SH-S-5092` gates the Managed Markets page by `MANAGE_PAYMENTS_SETTINGS`, a permission DRA-EXT-14 holds.

## The coordinator's questions

**Question 2, the merchant of record:**
- Salla states a partnership area, "المدفوعات و البيع بالنيابة (MoR)", whose partner collects payments and manages taxes, settlements and financial obligations in the target market (DRA-MKS-1).
- Shopify states that under Managed Markets, Global-e becomes the merchant of record (DRA-MKS-1). The conditions it states: the Basic plan or higher, an online store and Shopify Payments, and a merchant based in the continental United States or certain stores in Canada and the United Kingdom (DRT-MKS-1). The merchant of record's disclaimer can't be hidden or reworded (DRR-MKS-5). Otherwise the merchant is its own merchant of record (DRR-ORD-7, disputed within Shopify).
- Neither platform's market names the merchant of record in any field held. BigCommerce's, WooCommerce's and Zid's statements read state nothing on it.
- Open rows: DRR-MKS-1, DRR-MKS-4, DRR-MKS-5, DRT-MKS-1. DRA-MKS-1 is `varies`.

**Question 4, payouts:** not answered by these rows. On the money's path, Shopify states that a Managed Markets order's money is held in a Global-e account (DRR-MKS-4, open); where it goes after is not stated in these rows.

## What BigCommerce's and WooCommerce's cells reflect

- The first run read no BigCommerce statement and none of WooCommerce's for this record. The added pass read the 269 statements of `select/money-OMM-statements.tsv` selected by rule (b′); its counts across DR-ORD-1, DR-STO-1 and DR-MKS-1 are in DR-ORD-1's notes.
- In this record:
  - BigCommerce: 4 statements on markets (`CM-MKS-001`). 3 were used: one filled the record row, two added DRR-MKS-2. The fourth needs a channel per country set up (`S02-BC-177`), and states nothing on payments.
  - WooCommerce: 16 statements on markets, all on selling and shipping locations; none states anything on payments, so WooCommerce's cells stay `not held`. It holds no market record in these statements.
  - Shopify: 34 statements on markets and the merchant of record (`CM-MKS-001`, `CM-MKS-003`). 8 were used: 3 filled DRA-MKS-1, 4 added rows here, and 1 is in DR-ORD-1 (DRR-ORD-7). Two statements on business entities filled DRR-MKS-1 (`SH-S-0257`) and added DRR-MKS-3 (`SH-S-0252`). The rest are the markets' pages, permissions, scopes, webhooks and plan rows, and the backup region.
