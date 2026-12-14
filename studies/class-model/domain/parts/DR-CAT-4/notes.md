# DR-CAT-4, the collection or category, with a standard taxonomy (a grouping; part CAT, first run)

## Identifiers used

Shopify `Collection`, `CollectionRuleSet`, `CollectionSortOrder`, `CollectionSource`, `TaxonomyCategory` (hops 1), the topics `collections/create|update|delete`; Salla `GET /categories/{category}` (`Category`), `GET /categories/{id}/products`, the topics of `partner@en` and `demo@en`; Zid `059-docs.zid.sa` (`POST /v1/managers/store/categories/nesting`), the answer `GET hermod.zid.sa/v1/managers/store/categories`, the webhooks page; WooCommerce `WC_REST_Product_Categories_Controller`; BigCommerce the pages `categories.md` and `category-trees.md` (headings only). The taxonomy list `product-taxonomy/v2026-10` is held in the extract (706 rows) and left at its keys.

## cap_ids (a reading)

CM-CAT-003 (collections and categories), CM-CAT-004 (the standard taxonomy: DRF-CAT-43, DRR-CAT-27, and DRF-CAT-10 on the product).

## Counts

- Rows: 1 record, 7 fields, 2 states, 4 events, 4 rules.
- Class items Shopify alone holds: 2 (DRF-CAT-39, DRF-CAT-43).
- Extract rows: 38 cited here; the part leaves 7,112 distinct keys (DR-CAT-1's notes), among them the taxonomy's 706 rows.

## Readings, for the review

- **A grouping:** Shopify's collection (a group of products, filled by hand or by sources and rules), Salla's, Zid's and WooCommerce's categories (a tree), BigCommerce's categories and category trees. The record's meanings are `differ`. Shopify's standard taxonomy (`TaxonomyCategory`) is a list the platform holds, not the merchant's; it stays apart, in the same record as the run sheet sets it.
- **`declared meaning`, `same`:** DRF-CAT-37 (Salla "the parent category of a subcategory", WooCommerce "The ID for the parent"), DRE-CAT-18, DRE-CAT-19.
- **`differ`:** DRF-CAT-41 (Shopify sorts a collection by one of nine orders; Salla's sort type is unified or scoped by market), DRF-CAT-42 (Shopify publications; Salla two flags), DRR-CAT-25 (Shopify: not on Starter or Retail; Zid: not on its free plan).
- **`role`:** Zid's answer values (DRF-CAT-37, DRF-CAT-40); Salla's products of a category (DRF-CAT-38); Shopify's and Salla's topics without descriptions (DRE-CAT-18, DRE-CAT-20, DRE-CAT-21).

## The coordinator's questions

**2. What decides a product's membership.** Shopify: a collection's sources, "such as conditions and rules", or products added by hand; a rule set matched by any or all of its rules (DRF-CAT-39). Salla, Zid, WooCommerce: a product names its categories (DRF-CAT-7), and Zid sets them only after the product is created (DRR-CAT-15). For Salla, Zid, WooCommerce and BigCommerce a rule-based membership is not stated. Hierarchy: Salla, Zid and WooCommerce hold a parent (DRF-CAT-37); Zid nests at most three levels (DRR-CAT-24); a depth limit for the others is not stated. Shopify's collections hold no parent; its taxonomy does (DRF-CAT-43). The order of products: DRF-CAT-41, DRR-CAT-26 (Salla sets it on the category).

**4. States and bounds.** Salla's active and hidden (DRS-CAT-9, DRS-CAT-10), Zid's published flag (DRF-CAT-40); plan gates (DRR-CAT-25, DRR-CAT-27).

**"Not stated":** who may change a category's membership; a cardinality of product to category (every platform holds a list, none states a bound).

## Statements without a cite_key that matter

- `BC-C-003/where/BC-S-0027`: BigCommerce's category trees endpoints are "the more modern and performant counterparts to the categories (deprecated) endpoints".

## Records proposed

None.
