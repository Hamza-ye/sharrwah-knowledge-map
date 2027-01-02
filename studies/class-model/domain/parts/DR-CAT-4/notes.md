# DR-CAT-4, the collection or category, with a standard taxonomy (a grouping; part CAT, first run)

## Identifiers used

Shopify `Collection`, `CollectionRuleSet`, `CollectionSortOrder`, `CollectionSource`, `TaxonomyCategory` (hops 1), the topics `collections/create|update|delete`; Salla `GET /categories/{category}` (`Category`), `GET /categories/{id}/products`, the topics of `partner@en` and `demo@en`; Zid `059-docs.zid.sa` (`POST /v1/managers/store/categories/nesting`), the answer `GET hermod.zid.sa/v1/managers/store/categories`, the webhooks page; WooCommerce `WC_REST_Product_Categories_Controller`; BigCommerce the pages `categories.md` and `category-trees.md` (headings only). The taxonomy list [`product-taxonomy/v2026-10`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/product-taxonomy/v2026-10) is held in the extract (706 rows) and left at its keys.

## cap_ids (a reading)

CM-CAT-003 (collections and categories), CM-CAT-004 (the standard taxonomy: DRF-CAT-43, DRR-CAT-27, and DRF-CAT-10 on the product).

## Counts

- Rows: 1 record, 7 fields, 2 states, 4 events, 5 rules (after the corrections below).
- Class items Shopify alone holds: 3 (DRF-CAT-39, DRF-CAT-43, DRR-CAT-25).
- Extract rows: 38 cited here; the part leaves 7,112 distinct keys (DR-CAT-1's notes), among them the taxonomy's 706 rows.

## Readings, for the review

- **A grouping:** Shopify's collection (a group of products, filled by hand or by sources and rules), Salla's, Zid's and WooCommerce's categories (a tree), BigCommerce's categories and category trees. The record's meanings are `differ`. Shopify's standard taxonomy (`TaxonomyCategory`) is a list the platform holds, not the merchant's; it stays apart, in the same record as the run sheet sets it.
- **`declared meaning`, `same`:** DRF-CAT-37 (Salla "the parent category of a subcategory", WooCommerce "The ID for the parent"), DRE-CAT-18, DRE-CAT-19, DRE-CAT-20 (Shopify by its schema's topic description, Zid).
- **`differ`:** DRF-CAT-41 (Shopify sorts a collection by one of nine orders; Salla's sort type is unified or scoped by market), DRF-CAT-42 (Shopify publications; Salla two flags).
- **`role`:** Zid's answer values (DRF-CAT-37, DRF-CAT-40); Salla's products of a category (DRF-CAT-38); Shopify's and Salla's topics without descriptions (DRE-CAT-18, DRE-CAT-20, DRE-CAT-21); BigCommerce's `store/category/updated` and `store/category/deleted` (DRE-CAT-19, DRE-CAT-20), whose lines no extract row or selected statement holds.

## The coordinator's questions

**2. What decides a product's membership.** Shopify: a collection's sources, "such as conditions and rules", or products added by hand; a rule set matched by any or all of its rules (DRF-CAT-39). Salla, Zid, WooCommerce: a product names its categories (DRF-CAT-7), and Zid sets them only after the product is created (DRR-CAT-15). For Salla, Zid, WooCommerce and BigCommerce a rule-based membership is not stated. Hierarchy: Salla, Zid and WooCommerce hold a parent (DRF-CAT-37); Zid nests at most three levels (DRR-CAT-24); a depth limit for the others is not stated. Shopify's collections hold no parent; its taxonomy does (DRF-CAT-43). The order of products: DRF-CAT-41, DRR-CAT-26 (Salla sets it on the category). Zid's dashboard has a page that arranges a category's products (`catalog/categories/:id/arrange`), and its plan policy `products.products_arrangment` is on Rise (Corrections after review).

**4. States and bounds.** Salla's active and hidden (DRS-CAT-9, DRS-CAT-10), Zid's published flag (DRF-CAT-40); plan gates: Shopify's `collectionAddProducts` is not open to a store on the Starter or Retail plans (DRR-CAT-25), Zid's category page search-engine fields are not on the free plan (DRR-CAT-37), and Salla's standard taxonomy is on a plan (DRR-CAT-27).

**Who may change a category's membership.** The staff permissions are STO's (DRA-STO-56: Salla `categories_management`, Zid `products.categories.manage`, WooCommerce's product-term capabilities); the app scopes are EXT-B's (DRA-EXT-28, DRA-EXT-29). Shopify's `collectionAddProducts` "Requires `write_products` access scope. Also: The store must not be on the Starter or Retail plans and user must have a permission to add products to a collection." (DRR-CAT-25).

**"Not stated":** a cardinality of product to category (every platform holds a list, none states a bound).

## Statements without a cite_key that matter

- `BC-C-003/where/BC-S-0027`: BigCommerce's category trees endpoints are "the more modern and performant counterparts to the categories (deprecated) endpoints".

## Records proposed

None.

## Corrections after review

From the independent review ([`review/cat.tsv`](../../review/cat.tsv)); each finding's outcome is in [`review/cat-corrections.tsv`](../../review/cat-corrections.tsv).

- **DRE-CAT-19.** BigCommerce's `store/category/updated` (088 L254), in `role`.
- **DRE-CAT-20.** Shopify by its schema's `WebhookSubscriptionTopic.COLLECTIONS_DELETE` ("Occurs whenever a collection is deleted."), in the declared meaning group with Zid. Its command-line list entry (`app-webhook-trigger@2026-10 collections/delete`, lines 1595-1613) stays at its key. The review cited the dev-access line /126, which is `collections/update` (DRE-CAT-19's). The delete line is /125, and the schema holds the same words. BigCommerce's `store/category/deleted` (088 L255) is in `role`.
- **DRR-CAT-25** is no longer a join. Shopify's line gates one mutation, so the row states that alone. Zid's line ("هذه الميزة غير متاحة في الباقة المجانية") is the note under the category page's search-engine fields (heading "تحسين محركات البحث", 101-help.zid.sa L114 to L129). It is now its own row, DRR-CAT-37. Zid's categories themselves are on Starter (`products.product_categories`: [`other-product-class@0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4:zid/structures/store-plan-policies/items.jsonl /384`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/zid/structures/store-plan-policies/items.jsonl)). The policy `seo_enhancements.categories` is on Growth (same file, /418). It is not joined to DRR-CAT-37: nothing held states that Growth is the plan the help page's "free plan" note excludes.
- **DRF-CAT-41, Zid.** Zid's arrangement of a category's products is held only as a dashboard route ([`other-product-class@0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4:zid/structures/dashboard-route-manifest/items.jsonl /188`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/zid/structures/dashboard-route-manifest/items.jsonl), `catalog/categories/:id/arrange`) and a plan policy (`products.products_arrangment`, Rise, [`store-plan-policies/items.jsonl /386`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/zid/structures/store-plan-policies/items.jsonl)). A record's fields come from its API reference, so it is named here, not written as a cell.
- **The answer** on who may change a category's membership is corrected above.

## Sweep, 14 December

A sweep for three kinds of gap (absences a complete list shows, statements newly cited, the corrections' leftovers); each input and its outcome is a row of [`review/sweep-b.tsv`](../../review/sweep-b.tsv).

- **Absent from a complete list:** DRF-CAT-37, Shopify (`Collection` has no parent; the standard taxonomy's parent is DRF-CAT-43). The row now varies.
- **The record:** BigCommerce's cell adds its category trees as the counterparts of the deprecated categories endpoints (009 L11).

## Corrections after review: a statement passed on (custom data, discounts and the sales channel)

One statement was passed to this record; its outcome is a row of [`review/cnt-mkt-chn-corrections.tsv`](../../review/cnt-mkt-chn-corrections.tsv).

- **BC-S-0027** (`BC-C-003/where/BC-S-0027`, 009 L11), read whole: "Our Catalog category trees and their categories endpoints are the more modern and performant counterparts to the categories (deprecated) endpoints." The record's BigCommerce cell already held its words, two phrases cited (the sweep of 14 December). The one thing it states that no item cited was that the categories endpoints are deprecated: "categories (deprecated)", verbatim on L11, is now cited beside them. The rest of L11 (the trees' multi-storefront design, batch requests, the advice to use the trees' endpoints) is not the statement's, and stays at its key.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-CNT-007`: held by DRR-CAT-37 (Q3 rows CNT-03).
