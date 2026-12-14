# DR-CAT-2, the variant (part CAT, first run)

## Identifiers used

Shopify `ProductVariant` (hops 1); Salla `GET /products/variants/{variant}` (component `ProductVariant`, cited there; the same component is copied under the product operations) and the answer `GET api.salla.dev/admin/v2/products/{id}/variants`; Zid `ProductVariantObject` at `GET /v1/products/` (056); WooCommerce `WC_REST_Product_Variations_Controller`; the WooCommerce topic map's hooks for variations. BigCommerce: none held (below).

## cap_ids (a reading)

CM-CAT-002 (the variant and how it is formed), CM-CAT-007 (DRF-CAT-30), CM-CAT-013 (DRF-CAT-24 to DRF-CAT-27).

## Counts

- Rows: 1 record, 10 fields, 2 events, 2 rules.
- Class items Shopify alone holds: 3 (DRF-CAT-27, DRF-CAT-31, DRR-CAT-19).
- Extract rows: this record cites 43 of the part's keys; the part leaves 7,112 distinct keys in `extract/` (DR-CAT-1's notes give the part's count). Left here: Zid's variant members without descriptions (ratings, SEO, localised names), Salla's weight and notification members, the stock members (DR-INV's).

## Readings, for the review

- **Root types:** Shopify `ProductVariant`; Salla `ProductVariant`; Zid `ProductVariantObject`; WooCommerce the variations controller's schema. `role`, meanings `same`. Zid also states that a child product has a parent (`ProductItemObject.parent_id`: "when this product is a child or variant"), cited in DRF-CAT-22.
- **`declared meaning`, `same`:** DRF-CAT-22, DRF-CAT-23 (Shopify "List of product options applied to the variant", Salla "the related options to this variant", WooCommerce's "Selected attribute term name"), DRF-CAT-24 to DRF-CAT-26, DRF-CAT-28, DRR-CAT-20.
- **`role`:** Zid's variant members carry no descriptions (DRF-CAT-23, DRF-CAT-24, DRF-CAT-26, DRF-CAT-28 to DRF-CAT-30); Salla's `product_id` is seen only in an answer (DRF-CAT-22); WooCommerce's hooks (DRE-CAT-15).
- **Not joined:** Shopify's compare-at price (DRF-CAT-27) is kept apart from Salla's and WooCommerce's regular price (DRF-CAT-25): no description says they are the same.
- **A platform contradicting itself:** DRR-CAT-19. Shopify's schema states that up to 2048 variants can be fetched for a single product (`Product.variants`), while its built-in features page states "create up to 100 variants for each of your products". Both are cited; meanings `conflict`.

## The coordinator's questions

**1. How variants are formed.** A variant is one combination of the product's option values: Shopify's selected options, Salla's related options and values, WooCommerce's attributes marked for variation (DRF-CAT-23, DRR-CAT-20). Zid's variants carry attributes (DRF-CAT-23, by role). Each variant has its own price (DRF-CAT-24), sale or compare-at price (DRF-CAT-25 to DRF-CAT-27), SKU (DRF-CAT-28) and media (DRF-CAT-30); its product is DRF-CAT-22.

**4. Bounds.** Variants per product: Shopify alone, in conflict (DRR-CAT-19). For Salla, Zid, WooCommerce and BigCommerce a limit on variants is not stated in what this part holds.

**"Not stated":** a variant status on Shopify and Salla (DRF-CAT-29 holds Zid and WooCommerce); who creates variants; a variant event on Shopify, Zid and BigCommerce.

## Selection problem

BigCommerce's statements `BC-I-0021`, `BC-I-0022` and `BC-I-0023` ("Catalog - Product variants", "Product variant options", "Product modifiers") carry a cite_key whose value is the line "- [Catalog - Brands](...)" of the same page. Their phrases are not at their keys, so they are not cited; BigCommerce's variant cells are `not held`.

## Records proposed

None.
