# DR-MKS-3, the market's web presence (part MKS, run sheet `DR-run-mks.md`)

Rows: DR-MKS-3 (record), DRF-MKS-15 and DRF-MKS-16, DRT-MKS-22 to DRT-MKS-25, DRR-MKS-18 to DRR-MKS-22.

## Identifiers used

- Shopify `MarketWebPresence`, `MarketLocalization`, `MarketLocalizableResource` (hops 1) and `Translation` (hops 0).
- Salla: the scope's `domain`, `default_language`, `supported_languages` and `design_settings` (`GET /scopes`, `GET /scopes/{scope}`), and the answer `settings-center/settings/markets` for the domain redirection field.
- BigCommerce `rest/admin/management/sites.md` and the sites answer; the channel site of `channels.md`.
- Zid's localization page (045-docs.zid.sa) holds the store's languages and currencies, not a market's: no row here cites it, and Zid's cells are `not held`. Its store-level languages and currencies are in DRT-PAY-8's Zid cell.

## cap_ids (a reading)

`CM-MKS-004` (local domains and visitor geolocation), `CM-MKS-008` (languages and translation), `CM-CHN-007` (BigCommerce's sites of storefronts).

## Counts

- Rows: 1 record, 2 fields, 4 settings, 5 rules.
- Class items Shopify alone holds: 2 (DRT-MKS-23, DRR-MKS-22). Salla alone holds DRT-MKS-24, DRT-MKS-25, DRR-MKS-19, DRR-MKS-20; BigCommerce alone DRR-MKS-21.
- Extract rows cited: 16. Left here: `MarketWebPresence.rootUrls`, `subfolderSuffix`, `id`, the deprecated `market`; `Domain`'s members; `ShopLocale`'s members (the store's locales); `MarketLocalizableContent`; the sites page's route types and variables; Salla's scope `url`.

## Readings, for the review

- **The record row**, `role: shopify, bigcommerce`, `same`: Shopify's `MarketWebPresence` (a domain, subdomain or subfolders of the primary domain, with language variants) and BigCommerce's site, which links a storefront to a sales channel. Salla holds the domain and languages on the scope itself (no record of their own).
- **DRF-MKS-15**, `declared meaning: shopify, salla; role: bigcommerce`, `same`: the market's domain (Shopify "The web presence’s domain.", Salla "Primary domain name assigned to the store."); BigCommerce's channel site by role.
- **DRF-MKS-16**, `role: shopify, bigcommerce`, `same`.
- **DRT-MKS-22**, `declared meaning: shopify, salla; role: bigcommerce`, `same`: a default language and others, per market (Shopify's default and alternate locales; Salla's default and supported languages; BigCommerce's locales per sales channel).
- **DRR-MKS-18**, `declared meaning: shopify, salla; role: bigcommerce`, `differ`: Shopify allows a domain, a subdomain or subfolders, and a market without one is reached through country selectors on the primary domain; Salla's subdomain is optional, else the main domain; BigCommerce connects a localized domain or subdomain to a storefront.

## The coordinator's questions

**3. What a market holds of its own (domain and languages).** A domain: Shopify, Salla, and BigCommerce's storefront by role (DRF-MKS-15, established); Zid: not stated in what this run holds. Languages: Shopify, Salla, and BigCommerce's channel by role (DRT-MKS-22, established); Zid: not stated. Shopify also holds a field's own value or translation for one market (DRT-MKS-23), and Salla a theme per market (DRT-MKS-24).

**1. What matches a buyer to a market (the web presence's part).** Salla sends a visitor to the domain of the visitor's country's market (DRR-MKS-19) and redirects to the main domain where a subdomain can't be browsed (DRT-MKS-25). Shopify's market without a web presence is reached through country selectors (DRR-MKS-18).

**4. Bounds.** BigCommerce: up to 5 locales per storefront (DRR-MKS-21). Salla: connecting an outside domain by nameservers is required for markets (DRR-MKS-20). Open rows here: DRT-MKS-23 to DRT-MKS-25, DRR-MKS-19 to DRR-MKS-22.

**2** is answered in DR-MKS-1's notes.
