# DR-MKS-3, the market's web presence (part MKS, run sheet [`DR-run-mks.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-mks.md))

Rows: DR-MKS-3 (record), DRF-MKS-15 and DRF-MKS-16, DRT-MKS-22 to DRT-MKS-25, DRR-MKS-18 to DRR-MKS-22, DRE-MKS-11 to DRE-MKS-13 (added after review).

## Identifiers used

- Shopify `MarketWebPresence`, `MarketLocalization`, `MarketLocalizableResource` (hops 1) and `Translation` (hops 0).
- Salla: the scope's `domain`, `default_language`, `supported_languages` and `design_settings` (`GET /scopes`, `GET /scopes/{scope}`), and the answer `settings-center/settings/markets` for the domain redirection field.
- BigCommerce `rest/admin/management/sites.md` and the sites answer; the channel site of `channels.md`.
- Zid's localization page (045-docs.zid.sa) holds the store's languages and currencies, not a market's: no row here cites it, and Zid's cells are `not held`. Its store-level languages and currencies are in DRT-PAY-8's Zid cell.

## cap_ids (a reading)

`CM-MKS-004` (local domains and visitor geolocation), `CM-MKS-008` (languages and translation), `CM-CHN-007` (BigCommerce's sites of storefronts).

## Counts

- Rows: 1 record, 2 fields, 4 settings, 5 rules.
- Class items Shopify alone holds: 2 (DRT-MKS-23, DRR-MKS-22). DRT-MKS-25 and DRR-MKS-20 are Salla's and, since part 10, Shopify's (`role: salla, shopify`, `differ`); DRT-MKS-24 and DRR-MKS-19 are Salla's and, since step 6, Shopify's; DRR-MKS-21 is BigCommerce's and, since step 6, Shopify's.
- Extract rows cited: 16. Left here: `MarketWebPresence.rootUrls`, `subfolderSuffix`, `id`, the deprecated `market`; `Domain`'s members; `ShopLocale`'s members (the store's locales); `MarketLocalizableContent`; the sites page's route types and variables; Salla's scope `url`.

## Readings, for the review

- **The record row**, `role: shopify, bigcommerce`, `same`: Shopify's `MarketWebPresence` (a domain, subdomain or subfolders of the primary domain, with language variants) and BigCommerce's site, which links a storefront to a sales channel. Salla holds the domain and languages on the scope itself (no record of their own).
- **DRF-MKS-15**, `declared meaning: shopify, salla; role: bigcommerce`, `same`: the market's domain (Shopify "The web presence’s domain.", Salla "Primary domain name assigned to the store."); BigCommerce's channel site by role.
- **DRF-MKS-16**, `role: shopify, bigcommerce`, `same`.
- **DRT-MKS-22**, `declared meaning: shopify, salla; role: bigcommerce`, `same`: a default language and others, per market (Shopify's default and alternate locales; Salla's default and supported languages; BigCommerce's locales per sales channel).
- **DRR-MKS-18**, `declared meaning: shopify, salla; role: bigcommerce`, `differ`: Shopify allows a domain, a subdomain or subfolders, and a market without one is reached through country selectors on the primary domain; Salla's subdomain is optional, else the main domain; BigCommerce connects a localized domain or subdomain to a storefront.

## The coordinator's questions

**3. What a market holds of its own (domain and languages).** A domain: Shopify, Salla, and BigCommerce's storefront by role (DRF-MKS-15, established); Zid: not stated in what this run holds. Languages: Shopify, Salla, and BigCommerce's channel by role (DRT-MKS-22, varies since the whole review: WooCommerce holds no market); Zid: not stated. BigCommerce reports a channel's locale added, updated or deleted, and Shopify, since step 6, a shop locale's (DRE-MKS-11 to DRE-MKS-13). Shopify also holds a field's own value or translation for one market (DRT-MKS-23), and Salla a theme per market (DRT-MKS-24; Shopify, since step 6, customizations of its one theme per market).

**1. What matches a buyer to a market (the web presence's part).** Where the market has its own domain and the redirection setting is on, Salla sends a visitor from the market's country to the market's domain; where the market has no domain of its own or the setting is off, to the store's main domain (DRR-MKS-19). Salla also redirects to the main domain where a subdomain can't be browsed (DRT-MKS-25); Shopify, since part 10, redirects all traffic of its connected domains to the primary domain, a different trigger (DRT-MKS-25). Shopify's market without a web presence is reached through country selectors (DRR-MKS-18).

**4. Bounds.** BigCommerce: up to 5 locales per storefront; Shopify, since step 6: up to 20 languages a store, 30 on the Shopify Plus plan (DRR-MKS-21). Salla: its domains page labels connecting an outside domain "Required for markets"; which connection method the label qualifies is not stated (DRR-MKS-20). Shopify, since part 10: international domains need a custom domain, bought through Shopify or a third party, not the myshopify.com domain (DRR-MKS-20). Open rows here: DRT-MKS-23, DRR-MKS-22.

**2** is answered in DR-MKS-1's notes.

## Corrections after review

From [`review/mks-cfg.tsv`](../../review/mks-cfg.tsv); each is listed in [`review/mks-cfg-corrections.tsv`](../../review/mks-cfg-corrections.tsv).

- **DRR-MKS-19:** the rule states its condition. The quoted sentence is the article's example under "أولاً- ضبط إعادة التوجيه". The article's conditions follow it at the same key (help article /755): the market's own domain, and the setting turned on; otherwise the store's main domain. The rule stays in [`rules.tsv`](rules.tsv), with its id. A reading: the redirection is a setting the store turns on, and it may belong in [`settings.tsv`](settings.tsv). Whether it is the same setting as DRT-MKS-25 (`scope_domain_redirection`, the redirect when a subdomain can't be browsed) is not stated in what is held.
- **DRR-MKS-20:** the rule says only what the page holds. "Required for markets" (`/domains#link.multi-market`) and "Nameserver (Recommended)" (`/domains#link.method-nameserver`) are separate keys, beside "CNAME" (`/domains#link.method-cname`). No key ties the first to the nameserver method. "By its nameservers" is dropped.
- **Questions 1 and 4:** both answers state the condition and the label as above.
- **Missed (from DR-CFG-1's finding):** BigCommerce's channel locale events (087-docs.bigcommerce.com L488-L490) are written here, DRE-MKS-11 to DRE-MKS-13, beside DRT-MKS-22. DRE-MKS-11 to DRE-MKS-13 are BigCommerce's, joined since step 6 by Shopify's shop-locale topics (LOCALES_CREATE, LOCALES_UPDATE, LOCALES_DESTROY), which name the shop's locales rather than a channel's.

## Sweep, 14 December

A sweep for three kinds of gap (absences a complete list shows, statements newly cited, the corrections' leftovers); each input and its outcome is a row of [`review/sweep-b.tsv`](../../review/sweep-b.tsv).

- **Absent from a complete list:** WooCommerce in DRF-MKS-15. The row now varies.

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **DRT-MKS-22:** WooCommerce's cell is `market | absent from a complete list at its commit`, at WC_REST_Setting_Options_Controller's schema (L169), as in DRF-MKS-15 and DR-MKS-1's field rows. The row computes varies. The store's own languages (not a market's) are DR-CFG-1's DRT-CFG-6.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-SFR-001`: held by DRT-MKS-24 (Q3 rows SFR-01).
