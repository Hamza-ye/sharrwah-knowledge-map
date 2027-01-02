# DR-MKS-1, the market: what markets state about payments (part OMM, first run; part OMX-b, the added pass)

This run asks only what the platforms' markets state about payments. Later runs extend this folder with the rest of the market. The market's currencies, prices in the buyer's currency and conversion (`CM-MKS-005` to `CM-MKS-007`) are PAY's capabilities, and are not written here.

## Identifiers used

- Shopify `structures/shopify/admin-graphql-schema/2026-10:Market` (hops 0), and the description of `BusinessEntity` (DR-STO-1's identifier), which states what a market does for payments.
- Salla `GET /scopes` ("List Store Scopes", docs-operations line 190 at [`ef100c5d`](https://github.com/Hamza-ye/observed-sa/commit/ef100c5dc6274cbbdd3628d140e7c83de50257e6)), which the statement `SA-C-165/boundary/SA-S-0184` describes: "This endpoint allows you to list store scopes for multi-country functionality."
- Zid the dashboard route `settings/markets/:id/manage` (statement `ZD-E-b26f2068`), which shows a market with its own id.
- The statements of `CM-MKS-001` and `CM-MKS-003` in [`select/money-OMM-statements.tsv`](../../select/money-OMM-statements.tsv). Of Salla's 64 and Zid's 17 on `CM-MKS-001`, none states anything about payments. They state plan gates, market selection, login options, pricing, tax by market country, purchase restriction by market, and orders filtered by market (`scope_id`). The nearest is Salla's purchase restriction (`SA-E-9e8d33b5`): "checkout is blocked for delivery addresses outside that market", a rule on checkout, not on payment. It is left for the market's later run.
- The Salla partners' page statement `SA-C-304/responsible/SA-S-5129`, with the heading two lines above it (L66 of the same page), cited by a key built in [`domain_keys.py`](../../../../../method/domain_keys.py)'s form.

## cap_ids (a reading)

`CM-MKS-001` (markets, for what they state about payments: DR-MKS-1, DRR-MKS-1) and `CM-MKS-003` (merchant of record: DRA-MKS-1).

## Counts

- Rows: 1 record, 5 rules, 1 actor, 1 setting. The added pass added DRR-MKS-2 to DRR-MKS-5 and DRT-MKS-1, filled BigCommerce's cell of the record row and Shopify's of DRA-MKS-1, and added a second Shopify statement to DRR-MKS-1.
- Class items Shopify alone holds: 5 (DRR-MKS-1, DRR-MKS-3, DRR-MKS-4, DRR-MKS-5, DRT-MKS-1). BigCommerce alone holds DRR-MKS-2.
- Extract rows of this record's identifiers: 29 (Shopify's `Market` and its fields). 1 is cited here; 28 stay in [`extract/`](../../extract) at their keys. None of `Market`'s fields is of kind money, and none names payments.

## Readings, for the review

- **Root types:** Shopify `Market`, Salla's store scope (`GET /scopes`), Zid's market (a dashboard route with an id). Basis `role`, meanings `same`.
- **DRR-MKS-1** rests on `BusinessEntity`'s own description: "`Market` objects can be assigned to a business entity to determine payment processing and `Order` attribution". It is a fact at its commit that, in the Admin API 2026-10 schema ([`b22c71ed`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6)), no member of `Market`, and no input field of any type, names a business entity. Only `Order.merchantBusinessEntity`, `ShopifyPaymentsPayout.businessEntity` and the two `QueryRoot` fields do. So the schema doesn't show which field holds the assignment.
- **Records not paired by name:** Salla's MoR partner (DRA-MKS-1) is a third party offered to merchants who sell in a target market abroad. It isn't paired with Shopify's merchant-of-record app on the order (DRA-ORD-2): one is a partnership area on a marketing page, the other a field of each order.

## The added pass: readings, for the review

- **The record row:** BigCommerce's market is read as its storefront channel: "separate storefronts per region" (`S02-BC-113`), one per country sold to (DRR-MKS-2). Basis `role`, meanings `same`, as for the others; BigCommerce's channel has an id (its payment profiles name `channel_ids`, DRF-EXT-9), but no channel schema is in the selection.
- **DRR-MKS-1:** Shopify's help states the same rule as the `BusinessEntity` description: "Markets control which entity processes transactions for a given region." (`SH-C-005/decides/SH-S-0257`). The cell now cites both; they don't differ.
- **DRR-MKS-2** (BigCommerce): each country, set up as its own storefront, has its own payment methods (`S02-BC-164`, `S02-BC-172`). It is the only statement read that says a market carries its own payment methods. It is not joined to DRR-MKS-1: Shopify's market chooses the entity that processes payments, not the methods offered.
- **DRA-MKS-1**, now `role: shopify, salla`, `differ`: Shopify's Managed Markets, under which "Global-e becomes the _merchant of record_" and handles duties, taxes and international regulations on every order (`SH-C-110/responsible/SH-S-0563`, `SH-S-7216`, `SH-S-0564`), beside Salla's partnership area for merchants selling in a target market abroad. Both name a third party acting as merchant of record for sales abroad; Shopify's is a service offered with a named party, Salla's an area the platform seeks partners for. Salla's items are cited by keys built in [`domain_keys.py`](../../../../../method/domain_keys.py)'s form, not by a statement's `cite_key`, so the group is `role`, not `declared meaning`.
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

- The first run read no BigCommerce statement and none of WooCommerce's for this record. The added pass read the 269 statements of [`select/money-OMM-statements.tsv`](../../select/money-OMM-statements.tsv) selected by rule (b′); its counts across DR-ORD-1, DR-STO-1 and DR-MKS-1 are in DR-ORD-1's notes.
- In this record:
  - BigCommerce: 4 statements on markets (`CM-MKS-001`). 3 were used: one filled the record row, two added DRR-MKS-2. The fourth needs a channel per country set up (`S02-BC-177`), and states nothing on payments.
  - WooCommerce: 16 statements on markets, all on selling and shipping locations; none states anything on payments, so WooCommerce's cells stay `not held`. It holds no market record in these statements.
  - Shopify: 34 statements on markets and the merchant of record (`CM-MKS-001`, `CM-MKS-003`). 8 were used: 3 filled DRA-MKS-1, 4 added rows here, and 1 is in DR-ORD-1 (DRR-ORD-7). Two statements on business entities filled DRR-MKS-1 (`SH-S-0257`) and added DRR-MKS-3 (`SH-S-0252`). The rest are the markets' pages, permissions, scopes, webhooks and plan rows, and the backup region.

# The market beyond payments (part MKS, run sheet [`DR-run-mks.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-mks.md))

This run adds the market at large. It rewrites no earlier row: DR-MKS-1's record row, DRR-MKS-1 to DRR-MKS-5, DRA-MKS-1 and DRT-MKS-1 stand as the earlier runs wrote them, with their ids. New rows: DRF-MKS-1 to DRF-MKS-10, DRS-MKS-1 and DRS-MKS-2, DRE-MKS-1 to DRE-MKS-4, DRT-MKS-2 to DRT-MKS-17 (and one more, since moved to DR-PAY-5: see the corrections after the whole review), DRR-MKS-6 to DRR-MKS-15, DRA-MKS-2, DRQ-MKS-1, and the five rows of [`references.tsv`](references.tsv) (the axis "market scope").

## Identifiers used ([`select/mks.tsv`](../../select/mks.tsv))

- Shopify: `Market`, `MarketConditions`, `MarketsResolvedValues`, `MarketCurrencySettings`, `MarketPriceInclusions` (hops 1); the delivery `markets/update`; the topics `markets/create`, `markets/delete`, `markets_backup_region/update`. The list [`admin-api-state/capture-plus@2026-12-01-market-kept`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-api-state/capture-plus@2026-12-01-market-kept) was read: its answers hold the store's menus, products and collections, and no market's field, so nothing here cites it.
- Salla: `GET /scopes` and `GET /scopes/{scope}` (docs-operations); the answers `settings/fields/scopes.browse_product_method`, `settings-center/settings/markets/browse_product_method`, `settings-center/settings/loyalty-program/markets-activation` and `settings-center/settings/gift-system/selected-markets`. The answers `GET api.salla.dev/admin/v2/scopes` and `.../scopes/{id}` hold the documented fields of one scope (Saudi Arabia, SAR, Arabic): the rows cite the documented fields, not the instance. `scopes.active_mobile_scopes` (an empty list) is left at its key.
- Zid: the markets answers (`GET hermod.zid.sa/v1/markets`, the two markets by id, `POST`, `PUT`), `GET /v1/managers/countries` (058-docs.zid.sa). `GET hermod.zid.sa/v1/markets/countries-usage` maps each country to one market's id in the instance (SA to the main market, KW to Kuwait); no row cites it, since only an instance shows the mapping and no source states that a country can belong to one market only. `POST` without credentials (settings-gaps run) answered "Authentication credentials were not provided.": left.
- BigCommerce: `rest/admin/management/channels.md` and the channels answer, read for the storefront channel the record row already takes by role.
- The Salla settings' own words come from the dashboard translations ([`structures/salla/dashboard-translations/en/settings.json`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-translations/en/settings.json) at [`b0bd0b16`](https://github.com/Hamza-ye/observed-sa/commit/b0bd0b16355f5a7de0358db4895f3e77c2e1fc96)), cited at each entry's own key. The statements `SA-E-…` that render those settings cite the section's title (`/markets` = "Markets"), which does not hold the description; the rows cite the description's own entry instead (DRT-MKS-8 to DRT-MKS-13, DRA-MKS-2, DRR-MKS-15).

## cap_ids (a reading)

This run's rows serve, beyond `CM-MKS-001` and `CM-MKS-003`: `CM-MKS-005` and `CM-MKS-006` (the market's currency, DRT-MKS-2 to DRT-MKS-5), `CM-MKS-009` (the countries and cities a market names, DRF-MKS-1; the store's countries, DRT-MKS-15, DRT-MKS-16), `CM-ONB-001` (the store's home country, DRR-MKS-11), `CM-MKS-004` (the buyer's location, DRT-MKS-10, DRT-MKS-17; Zid's currency by the buyer's location, now DR-PAY-5's DRR-PAY-50) and `CM-CHN-007` (BigCommerce's storefront channel, by role). Since the whole review the record row's `cap_ids` name them.

## Counts

- New rows: 10 fields, 2 states, 4 events, 17 settings, 10 rules, 1 actor, 1 quality, 5 references.
- Class items Shopify alone holds (new rows): 16 (DRF-MKS-2, DRF-MKS-6, DRF-MKS-9, DRR-MKS-6, DRR-MKS-7, DRR-MKS-11 to DRR-MKS-14, DRT-MKS-4 to DRT-MKS-6, and the events DRE-MKS-1 to DRE-MKS-4, where Salla and Zid are absent from their event lists). With the earlier run's 5, 21. Salla alone holds 12 new rows, Zid 2, WooCommerce 2.
- Extract rows: the part's extract has 2,279 rows for its three records; 88 are cited (DR-MKS-1 56, DR-MKS-2 16, DR-MKS-3 16) and 2,191 stay at their keys. Most of those left are: Shopify's `CurrencyCode` enum (163), `Metafield` and `MetafieldDefinition` (38), `ResourceOperation`, `QuantityRule`, `Publication` and `DiscountNode` members; the market-kept list's 123 rows; Salla's settings-center answers (907 rows of interface structure, of which 3 are cited); Zid's 80 feature flags (DRT-MKS-21 cites one) and the localization page (store-level); BigCommerce's channel platform/type table and site routes. None of Shopify's `CurrencyCode` values is a market's own: the market's currency is DRT-MKS-2.

## Readings, for the review

- **Root types** are as the earlier run read them (DR-MKS-1's record row). Salla's scope is described in its own API as a "store" (`Display name of the store.`, `Parent store identifier associated with this record.`); the help calls the feature "الأسواق المتعددة" and says it creates customized copies of the store for each country, region or city (`SA-S-0157`, DRR-MKS-9). A scope is read as Salla's market.
- **DRF-MKS-1**, `declared meaning: shopify, salla; role: zid`, `same`: Shopify's "The regions that comprise the market." and Salla's "List of countries where the store operates or is available." (with the scope's cities); Zid's countries are seen only in an instance. Shapes differ (regions against countries and cities).
- **DRF-MKS-3**, **DRS-MKS-1**: Shopify `MarketStatus`, Salla's status ("Indicates whether the store is active."), Zid's `is_published` and BigCommerce's storefront channel status, `same`; Zid and BigCommerce by `role` (an instance; the channel is BigCommerce's market only by role). **DRS-MKS-2**, `role: shopify, zid`, `same`: Shopify's draft and Zid's market created unpublished (`POST` answered `is_published: false`; the run's `PUT` then answered `true`). No move is written: no source states draft → active. After review, BigCommerce's `prelaunch` joins DRS-MKS-2 by role, and its other storefront statuses and its one stated move are DRS-MKS-6 to DRS-MKS-10.
- **DRF-MKS-4**, `same`: Shopify's `primary` (deprecated), Salla's `is_default`, Zid's `is_primary` (instance).
- **DRF-MKS-5**, `role: salla, zid`, `same`.
- **DRF-MKS-10:** Shopify's market holds the discounts available in it. Salla's per-market offer priority, first written here as well, is discounts' item, DRT-MKT-1, and DRF-MKS-10's shape points to it ([`review/cnt-mkt-chn-corrections.tsv`](../../review/cnt-mkt-chn-corrections.tsv); the coordinator corrected this line, 14 December).
- **DRT-MKS-2**, `declared meaning: shopify, salla, zid; role: bigcommerce`, `same`: each names the currency the market's prices are shown in (Shopify adds that transactions are performed in it). BigCommerce's statement is of a storefront per country, by role.
- **DRT-MKS-7**, `declared meaning: shopify, salla`, `same`: Shopify's market delivery settings and Salla's scope settings ("Store shipping and inventory settings."). Salla's scope settings also hold stock settings; the store-level shipment strategy is DRT-ORD-502's, under another key.
- **DRT-MKS-14**, `declared meaning: shopify, salla; role: zid, bigcommerce`, `differ`: Shopify includes markets on every plan of its public comparison, and two development stores' markets entitlements differ by plan (checkout and accounts off on Grow, on on Advanced); Salla's help says the feature is available on the Special plan while its feature list gives special and pro; Zid's active markets policy is enabled with a limit of 5 in one store on the Professional package (its `available_in` names Elite, which no source describes); BigCommerce adds storefronts by plan. Zid's item is seen in an instance and has no description, so it is in a group of its own. Shopify's group rests on its plan comparison row; the entitlements are seen in instances. The Salla help and feature list are read as compatible (the help does not say "only"), so no conflict is written there.
- **DRR-MKS-8**, `declared meaning` of all four holders, `differ`: each platform's own list of what a market sets apart differs.
- **DRR-MKS-10**, `declared meaning: zid; role: salla`, `differ`: Zid's help gives five markets on the professional plan (الباقة الاحترافية), and the one store whose policies are held is on the Professional package (`package_key` `new_professional`) with the active markets policy enabled and a limit of 5. The two agree. What the policy's `available_in` (برنامج النخبة, Elite) means is not described by any source, so it is not read as the limit's plan. Salla's limit of 10 is one store's feature entry, with no description of what it counts.
- **DRE-MKS-1 to DRE-MKS-4**: Salla's partners-portal event list and Zid's webhooks page (complete lists, the coordinator's ruling) name no market or scope event (searched for "scope", "market" and "countr"; Zid's page names "market" only in "Zid App Market Support"). Their cells are absent at those lists. After review, Salla's lists were also read under its API's other name for a scope, "branch (scope)" (`GET /scopes/{scope}`, `ProductDetails.scoped_prices.scope_id`). They hold `store.branch.created`, `.updated`, `.deleted`, `.activated` and `.setDefault`. Their own descriptions name a branch or warehouse ("يتم اطلاق هذا الحدث عندما يتم انشاء فرع / مستودع لمتجر"), which is DRF-MKS-7's branches, not a scope. DRE-INV-6 to DRE-INV-11 hold them. The absence stands. BigCommerce's channel events (`store/channel/created`, `store/channel/updated`) fill its cells of DRE-MKS-1 and DRE-MKS-2, by role.
- **DRF-MKS-7** (Salla's branches) is not joined with Shopify's retail-location condition (DRF-MKS-2): one is where a scope's orders are fulfilled from, by priority; the other is a condition a buyer is matched on.
- **DRT-MKS-15** (WooCommerce's selling and shipping locations) and **DRT-MKS-16** (Zid's list of the store's operating countries) are kept apart: one is a setting, the other a list the API returns; neither's description states the other's purpose.
- **DRQ-MKS-1**: Shopify states the market hierarchy is eventually consistent after a change; written as data keeping.

## Left, and where they are held

- Two rules read here are already written: Salla's currency shown by the buyer's location (`SA-S-0154`) is DRR-PAY-50, and Zid's "enabling a country's currency enables shipping to it" (`ZD-S-0745`) is DRR-ORD-515. Prices shown in another currency and charged in the store's base currency (Shopify `SH-S-0546`, Zid `ZD-S-0808`) are DRR-PAY-51; payment in a buyer's local currency needing a gateway (`SH-S-0545`, BigCommerce's statements) is DRR-PAY-85. The store's currencies, rates and enabled state are DRT-PAY-8 to DRT-PAY-11; BigCommerce's transactional currency is DRT-PAY-11. WooCommerce's shipping locations (`woocommerce_ship_to_countries`) were written in DR-ORD-9 when this run began and are no longer there at its end; they are written here, in DRT-MKS-15, beside the selling locations they follow.
- Permissions: Shopify's markets permissions are DRA-STO-73 to DRA-STO-76; Zid's `markets.view`, `markets.edit`, `markets.create`, `markets.delete`, `markets.products.edit` and Salla's `branches_management` are STO's to write; app scopes (`read_markets`, `write_markets`, `customer_read_markets`) are DRA-EXT-45 and DRA-EXT-56. Who may manage a market is answered from those rows; no permission row is written here.
- The store's own country (CM-ONB-001: Salla `SA-S-0141`, Shopify `SH-S-0038` and `SH-S-0304`, WooCommerce's onboarding, Zid `ZD-S-0747`) is a value of the store, not of a market; it is not written here. DRR-MKS-11 is where a market's value starts from it.
- Salla's order filter by market (`scope_id`, `SA-E-09712965`) is DR-STO-4's (DRR-STO-26).
- Statements without a cite key that would have mattered: `SH-S-7288` (a country selector is needed to sell in local currencies), `BC-S-0228` (storefronts' monthly prices and maxima), `BC-S-0402` (a transactional currency is seen and charged in associated countries), `ZD-I-0140`.

## Proposed record

- The country, region and city reference lists (`CM-MKS-009`): Salla's Countries, Cities and Districts folders, Zid's countries, WooCommerce's data countries and BigCommerce's geography endpoints each hold countries with their own ids. A market names its countries from them (DRF-MKS-1). Proposed for the coordinator; not created.

## The coordinator's questions (all three records; DR-MKS-2's and DR-MKS-3's notes add their parts)

**1. What a market is, and what matches a buyer to one.**
- Shopify: a group of buyers by conditions: regions (DRF-MKS-1), and sales channels, retail locations or company locations (DRF-MKS-2). A buyer is in a market when its conditions match (DRR-MKS-6); a buyer's signal resolves its catalogs, web presences, currency and price inclusivity (DRR-MKS-7). Every store has a backup region, set at first to the home country (DRR-MKS-11), in which a buyer can't complete a purchase (DRR-MKS-12); an inactive market's regions can't be chosen (DRR-MKS-13).
- Salla: a scope made for a country, region or city (DRR-MKS-9), naming its countries and cities (DRF-MKS-1). The store sets how a buyer comes to a market: a top bar, a pop-up, or the buyer's IP address with no switching (DRT-MKS-10, DRA-MKS-2); it may restrict purchases to the market matching the buyer's country (DRT-MKS-11); where the market has its own domain and the redirection setting is on, a visitor from the market's country is sent to the market's domain, and otherwise to the store's main domain (DRR-MKS-19).
- Zid: a market with its countries (DRF-MKS-1, an instance) and its currency (DRT-MKS-2). What matches a buyer to a Zid market: not stated in what this run holds.
- BigCommerce: a storefront channel per country or region (the record row by role; DRR-MKS-2, DRR-MKS-8). What matches a buyer to a storefront, beyond its domain (DRF-MKS-15, DRR-MKS-18): not stated in what this run holds.
- WooCommerce: no market record is held in what this run read; the store sells to the countries it names (DRT-MKS-15) and sets a buyer's default location from its address or by geolocation (DRT-MKS-17).
- DRF-MKS-1 is established (Shopify and Salla declare it; Zid by role).

**2. The values a market sets, and how they relate to the store's.**
- Currency: DRT-MKS-2 (varies since the whole review: WooCommerce holds no market); Salla's other currencies per market (DRT-MKS-3); Shopify's local currencies, rounding and tax and duty inclusion (DRT-MKS-4 to DRT-MKS-6). Shipping: DRT-MKS-7 (varies, as DRT-MKS-2). Languages: DRT-MKS-22 (varies, as DRT-MKS-2). Prices: DRT-MKS-19 (varies). Salla: sign-in options (DRT-MKS-8), the markets a feature is offered in (DRT-MKS-9), the theme (DRT-MKS-24), the tax profile (DRF-MKS-8). Shopify: the return policy (DRF-MKS-9), a field's value per market (DRT-MKS-23). Each platform's own list of what a market sets apart: DRR-MKS-8 (varies).
- How a market's value relates to the store's: Salla's market inherits the store's sign-in defaults until its own are saved (DRT-MKS-8); Shopify's market inherits its parent market's shipping where it sets none (DRR-MKS-14); a Shopify translation with no market applies in every market (DRR-MKS-22); a Zid market's prices are copied from the main market, converted at the exchange rate, or entered by hand, and Shopify's are fixed or relative (DRT-MKS-19); BigCommerce falls back to the catalog price (DRR-MKS-17); Shopify's backup region starts as the store's home country (DRR-MKS-11). For WooCommerce, where no market record is held in what this run read: not stated.

**3. What a market holds of its own.** Its products (DRF-MKS-12, established) and prices (DRF-MKS-13, established); a catalog applying to markets (DRF-MKS-11, inferred; Shopify and BigCommerce); a domain (DRF-MKS-15, established; Zid not stated); a web presence of its own (DR-MKS-3, inferred; Shopify and BigCommerce); languages (DRT-MKS-22, established; Zid not stated); Salla's branches (DRF-MKS-7) and tax profile (DRF-MKS-8).

**4. States and bounds.** Active (DRS-MKS-1, established) and draft (DRS-MKS-2, inferred: Shopify, Zid, and BigCommerce's prelaunch by role), on DRF-MKS-3 (established); BigCommerce's storefront channel is also inactive, archived, deleted or terminated, and moves from deleted to terminated after a 90-day grace period (DRS-MKS-6 to DRS-MKS-10, BigCommerce only). How many markets a store may have: DRR-MKS-10 (varies: Salla a limit of 10 in one store's feature entry, Zid by plan, up to five on the professional plan); BigCommerce's storefronts per plan, its market by role: 4, 5, 8 and 15 can be added on Core, Growth, Scale and Performance, at $30, $50, $100 and $100 each (DRT-MKS-14; plan-comparison items.jsonl /1 and /2); Shopify's: not stated in what this run holds, though two development stores' markets entitlements differ by plan (DRT-MKS-14). The plan gates: DRT-MKS-14 (varies). Salla bounds a market's places (DRR-MKS-9) and, with tax by market country, gives each market one country (DRR-MKS-15); BigCommerce bounds a storefront to 5 locales (DRR-MKS-21).
- Open rows among those named here: DRF-MKS-2, DRF-MKS-6, DRF-MKS-7, DRF-MKS-9, DRS-MKS-6, DRR-MKS-6, DRR-MKS-7, DRR-MKS-11 to DRR-MKS-15, DRT-MKS-3 to DRT-MKS-6, DRT-MKS-8, DRT-MKS-9, DRT-MKS-12, DRT-MKS-13, DRT-MKS-16, DRT-MKS-17. Part 5 of Shopify's not-held reading gave DRS-MKS-7 to DRS-MKS-10, DRR-MKS-9, DRT-MKS-10, DRT-MKS-11 and DRT-MKS-15 a Shopify cell (below).

## Statements read (this run, [`select/mks-MKS-statements.tsv`](../../select/mks-MKS-statements.tsv), 382 rows)

| Platform | Read | Changed a cell | Added a row (cited) | Left |
| --- | --- | --- | --- | --- |
| Salla | 159 | 0 | 33 | 126 |
| Shopify | 59 | 0 | 9 | 50 |
| Zid | 52 | 0 | 9 | 43 |
| WooCommerce | 70 | 0 | 6 | 64 |
| BigCommerce | 42 | 0 | 9 | 33 |

Counts are of the file's rows (a statement selected under two capabilities counts twice), across the three records. No earlier cell was changed: the run sheet says to rewrite none. Left: navigation entries, API folders, permission and feature-flag entries already held elsewhere, the currency and language pages of the store (PAY-5's), plan rows that name no market, and the rules already written by other parts (above).

## Corrections after review

From [`review/mks-cfg.tsv`](../../review/mks-cfg.tsv); each is listed in [`review/mks-cfg-corrections.tsv`](../../review/mks-cfg-corrections.tsv). Money's rows (DRR-MKS-1 to DRR-MKS-5, DRA-MKS-1, DRT-MKS-1) and [`references.tsv`](references.tsv) are unchanged.

- **DRT-MKS-14:** Zid moved to `role`. Its item is one store's policy entry, seen in an instance, with no description. The plan gate no longer reads `available_in` as the limit's plan: the store is on the Professional package. Shopify's cell adds the markets entitlements of two development stores, seen in instances: `checkoutAndAccounts.enabled` is false on the Grow store and true on the Advanced store, and themes, regions, retail and B2B (catalogs limit 3) are enabled on both (shop-request-details capture-grow and capture-advanced, run 20260930T232928Z-journey-dev-stores). The status stays varies.
- **DRR-MKS-10:** Salla moved to `role`, and its cell says the limit's meaning is not described. Zid's conflict is withdrawn. The cell cites the help and the Professional store's enabled policy, limit 5, as agreeing. `meanings` is `differ`, and the row is varies, no longer disputed. The earlier policy item (`available_in` Elite) is replaced by the same entry's `enabled` and `config`, at the same key.
- **DRE-MKS-1 and DRE-MKS-2:** BigCommerce's cells are filled from its channel webhook page (087-docs.bigcommerce.com L50, L51, and L73 for the fields that trigger an update), joined by role. The status stays varies, since Salla and Zid are absent.
- **DRE-MKS-1 to DRE-MKS-4 (absence):** kept, with `store.branch.*` read under Salla's other name for a scope (above).
- **DRF-MKS-3 and DRS-MKS-2 (missed):** BigCommerce's storefront statuses (022-docs.bigcommerce.com L70) and its note on deletion (L75-L76). `prelaunch` joins DRS-MKS-2 by role. New rows: DRS-MKS-6 inactive, DRS-MKS-7 archived, DRS-MKS-8 deleted, DRS-MKS-9 terminated, and DRS-MKS-10, the stated move deleted → terminated after the 90-day grace period. A restore within it is by contacting support. DRS-MKS-6 to DRS-MKS-10 were then BigCommerce's only; Shopify's MarketStatus, read in part 5 of the not-held reading, lacks DRS-MKS-7 to DRS-MKS-10 (absent), and its Draft is DRS-MKS-2. Each status is cited at its own characters of L70, since DRS-MKS-1 cites the whole line. DRF-MKS-3 already cites the Status section (L64-L66) and is unchanged.
- **DRT-MKS-15:** renamed by WooCommerce's own terms, "the countries the store sells to … and ships to …", without the market it lacks.
- **Questions 1, 2 and 4:** WooCommerce's answer no longer says it holds no market: no market record is held in what this run read, and no list is cited for an absence. Salla's redirection is stated with its condition (DRR-MKS-19). BigCommerce's storefronts per plan are named under question 4.

## Sweep, 14 December

A sweep for three kinds of gap (absences a complete list shows, statements newly cited, the corrections' leftovers); each input and its outcome is a row of [`review/sweep-b.tsv`](../../review/sweep-b.tsv).

- **Absent from a complete list:** WooCommerce in DRF-MKS-1, DRF-MKS-3, DRF-MKS-4 and DRS-MKS-1 (no market in the WC REST controllers). These rows now vary.
- **New rows:** DRR-MKS-23, Shopify: selling in local currencies needs a country selector (037 help L10); DRE-MKS-14, BigCommerce: a channel's currency updated (087 L486), the channel read as the market by role as in DRE-MKS-11.
- BigCommerce's channel statements (022 L9, L13, L17; 087 L50) are the sales channel's, DR-CHN-1's: not written here. DRE-MKS-1 already cites 087 L50; BigCommerce stays in role there (its description speaks of a channel).

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **WooCommerce absent from the market's settings.** WooCommerce's cells of DRF-MKS-1, DRF-MKS-3, DRF-MKS-4, DRF-MKS-12, DRF-MKS-13 and DRS-MKS-1 are `market | absent from a complete list at its commit`, against WC_REST_Setting_Options_Controller's schema (L169), which names no market. DRT-MKS-2 (the market's currency) and DRT-MKS-7 (the market's own shipping settings) left WooCommerce `not held`; they now cite the same list, and compute varies. Zid's cell of DRT-MKS-7 stays `not held`: Zid's OpenAPI set is complete per page only, and no held docs.zid.sa page documents a market operation (Zid's markets are seen in instances), so no list supports an absence.
- **Zid's currency by the buyer's location moved.** Zid's "Automatically adjust currencies based on customer location" is now in DR-PAY-5's DRR-PAY-50, beside Salla's statement that the currency shown follows the buyer's location (the run sheet gives the store's currencies to DR-PAY-5). Shopify's `MarketCurrencySettings.localCurrencies` (DRT-MKS-4) is a market's setting, by region, and stays apart: its description states conversion for each buyer by region, not a store-wide rule.
- **DRS-MKS-7 and DRS-MKS-8** stay the storefront channel's, the record's BigCommerce root. BigCommerce's page 022 also lets marketing, marketplace and pos channels be archived or deleted (L71): those are now DR-CHN-1's DRS-CHN-7 and DRS-CHN-8.
- **cap_ids:** the record now names CM-MKS-004, CM-MKS-005, CM-MKS-006, CM-MKS-009, CM-ONB-001 and CM-CHN-007, which this file says its rows serve, each among MKS's ([`select/mks-parts.tsv`](../../select/mks-parts.tsv)).


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-TAX-001`: held by DRT-MKS-6, DRT-MKS-12 (Q3 rows TAX-01).
- `CM-TAX-003`: held by DRF-MKS-8 (Q3 rows TAX-01).
- `CM-LOY-006`: held by DRT-MKS-9 (Q3 rows LOY-01).
- `CM-NTF-004`: held by DRT-MKS-9 (Q3 rows NTF-03).
- `CM-CNT-008`: held by DRF-MKS-9 (Q3 rows CNT-04).

## Shopify's not-held cells read again (part 5 of the not-held reading)

Each row's outcome, steps and note are in [`studies/class-model/domain/review/shopify-not-held-run5.tsv`](../../review/shopify-not-held-run5.tsv); where each row left `not held` was looked for, in [`studies/class-model/domain/review/not-held-reads-part5.tsv`](../../review/not-held-reads-part5.tsv). Every basis and `meanings` below is a reading, for the review.

- **Held as itself:** DRR-MKS-2 (local payment methods activated in a market's settings, `role`, `differ`), DRR-MKS-9 (single- and multi-country markets: `declared meaning: salla, shopify`, `differ`, no city), DRT-MKS-10 (automatic redirection or manual selectors: `declared meaning: salla, shopify`, `differ`), DRT-MKS-11 (checkout changes the currency to the shipping destination's, and only customers outside every active market can't check out: `role`, `differ`), DRT-MKS-15 (Shop.shipsToCountries, ships-to only: `role`, `differ`).
- **DRR-MKS-10, a platform contradicting itself:** the help states no limit to the number of country or region markets on any plan (market-types.md L42); the Plus trial terms in the admin's translations list "50 Markets" among the features included. Both are cited; `meanings` `conflict`. The translation has no description of its own, so Shopify is in the `role` group.
- **Held elsewhere in its model:** DRF-MKS-5. Market has no field naming its shop; QueryRoot.markets lists the markets configured for the shop, so the query root holds the relation (settled after step 6's second reader; it was logged as no kind fits). Shopify stays in a `role` group of its own.
- **Absent from MarketStatus or WebhookSubscriptionTopic:** DRS-MKS-7, DRS-MKS-8, DRS-MKS-9, DRS-MKS-10 (MarketStatus names ACTIVE and DRAFT; a deleted market can't be recovered), DRE-MKS-14 (MARKETS_UPDATE covers any update of a market, DRE-MKS-2).
- **Held in another row:** DRS-MKS-6 (DRS-MKS-2: a market is deactivated by setting it to Draft), DRT-MKS-3 (DRT-MKS-4, local currencies), DRT-MKS-17 (DRA-MKS-2, geolocation on the first visit).
- **Not held:** DRF-MKS-7, DRR-MKS-15, DRT-MKS-8, DRT-MKS-9, DRT-MKS-12, DRT-MKS-13, DRT-MKS-16.
