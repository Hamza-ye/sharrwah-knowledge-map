# DR-MKS-2, the catalog or price list of a market (part MKS, run sheet `DR-run-mks.md`)

A grouping: each platform's records under it stay apart, joined only on a basis. Rows: DR-MKS-2 (record), DRF-MKS-11 to DRF-MKS-14, DRS-MKS-3 to DRS-MKS-5, DRT-MKS-19 to DRT-MKS-21, DRR-MKS-16 and DRR-MKS-17.

## Identifiers used

- Shopify `MarketCatalog` and `PriceList` (hops 1), with `Catalog`, `PriceListPrice`, `PriceListParent` and `CatalogStatus` reached from them.
- Zid: the feature flag `must_use_markets_pricing` of `GET hermod.zid.sa/v1/managers/store/feature-flags` (the run sheet gives this flag to this record; Zid's other flags are the CFG hub's), and the help page on markets (`136-help.zid.sa`) through its statements.
- BigCommerce `rest/admin/management/price-lists.md`, and the channel listings of `channels.md`.
- Salla holds no catalog or price list of a market with its own id in this selection: a product names the markets it is shown in, and the store sets how products are priced per market. Its cells cite the help and the dashboard's own words.

## cap_ids (a reading)

`CM-MKS-006` (prices in the buyer's currency: a market's prices). The run sheet's parts file also gives `CM-B2B-003` (catalogs) to this record; `method/check_domain.py` refuses it, since its capability pattern (`CM-[A-Z]{3}-\d{3}`) does not take an area with a digit (`B2B`). It is left out of `cap_ids` for the check to pass, and named here.

## Counts

- Rows: 1 record, 4 fields, 3 states, 3 settings, 2 rules.
- Class items Shopify alone holds: 4 (DRF-MKS-14, DRS-MKS-3 to DRS-MKS-5). Salla alone holds DRT-MKS-20; Zid alone DRT-MKS-21.
- Extract rows cited: 16 (see DR-MKS-1's notes for the part's total left at their keys). Left here: `Catalog`'s and `MarketCatalog`'s `operations`, `title` and `id`, `PriceList`'s `fixedPricesCount`, `name`, `quantityRules` and `parent`, `PriceListPrice`'s compare-at price and quantity breaks, `Publication`'s members, and `QuantityRule` (B2B quantity rules, no market's own).

## Readings, for the review

- **The record row**, `role: shopify, zid, bigcommerce`, `differ`: Shopify's `MarketCatalog` (a catalog linked to one or more markets, with an optional publication and price list) and `PriceList`; Zid's price management under a market's own route (`settings/markets/:id/price-managing`), with no id of its own; BigCommerce's price list, assigned to customer groups and channels. They are not one record: they stay apart.
- **DRF-MKS-11**, `role: shopify, bigcommerce`, `same`: a catalog's markets, and a price list's assignment to a channel (BigCommerce's market by role).
- **DRF-MKS-12**, `declared meaning: shopify, salla, zid; role: bigcommerce`, `same`: the products a market offers. Shopify's catalog publication, Salla's product field (عرض المنتج في السوق), Zid's per-market availability (S02-ZD-010); BigCommerce's channel listings by role.
- **DRF-MKS-13**, `declared meaning: shopify, salla, zid; role: bigcommerce`, `same`: a product's price per market. Zid states it is set in the market's own currency (S02-ZD-011).
- **DRT-MKS-19**, `role: shopify, salla, zid`, `differ`: Shopify's price origin (fixed or relative to a parent list by percentage); Salla's pricing method per market (the dashboard's words: "Choose how products are priced for each market.", with "Custom price per market"); Zid's three ways at a market's creation (copy the main market's prices in the new currency, convert at the current exchange rate, or enter by hand: lines 146 to 150 of the help page). Salla's automatic option ("Product prices are set automatically according to the current exchange rate.") is DRT-PAY-10's Salla cell, in Arabic, and is not written again here.
- **DRR-MKS-16**, `declared meaning: shopify, salla`, `differ`: where the market names no products, Shopify leaves availability to the sales channel; Salla shows the product to no customer.
- **DRR-MKS-17**, `role: shopify, bigcommerce`, `differ`: Shopify's catalog context rules against BigCommerce's order of assignments (customer group and channel, then customer group, then customer group discounts, then the channel's default price list, else the catalog price), read at lines 15, 17 and 24 to 44 of the price lists page. BigCommerce's lines are cited by keys in `domain_keys.py`'s form, which give no description, so the basis is `role`.
- **DRT-MKS-21**: Zid's flag is cited by its name only; nothing held states what it does.

## Left

- Shopify's plan table row "Shopify B2B: Up to 3 catalogs … Unlimited catalogs" (`SH-S-7008`) and one store's entitlement `"catalogs": {"enabled": true, "limit": 75000}` (`SH-S-5534`) are B2B catalog bounds, not a market's. Left, both, for a B2B record.
- BigCommerce's statements on price lists for customer groups (`BC-S-0048`, `BC-I-0505`, `BC-I-0506`) and its `store/priceList/created` webhook (`BC-S-0051`, no cite key). Salla's wholesale market (`SA-S-5047`). Shopify's catalog permissions are DRA-STO-76.

## The coordinator's questions

**3. What a market holds of its own (catalog and prices).** Each platform but WooCommerce states the products a market offers (DRF-MKS-12, established) and a price per market (DRF-MKS-13, established). How a market's prices are set from the store's differs (DRT-MKS-19, varies), and so does what applies where a market or price list is silent (DRR-MKS-16, DRR-MKS-17, varies). Shopify and BigCommerce hold a catalog or price list with its own id (DR-MKS-2, varies); Salla and Zid hold the market's products and prices as values of the product or the market. WooCommerce: not stated in what this run holds.

**4. States and bounds.** Shopify's catalog is active, draft or archived (DRS-MKS-3 to DRS-MKS-5, all open). A bound on a market's catalogs: not stated in what this run holds.

**1 and 2** are answered in DR-MKS-1's notes.
