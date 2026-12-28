# DR-CAT-2, the variant (part CAT, first run)

## Identifiers used

Shopify `ProductVariant` (hops 1); Salla `GET /products/variants/{variant}` (component `ProductVariant`, cited there; the same component is copied under the product operations) and the answer `GET api.salla.dev/admin/v2/products/{id}/variants`; Zid `ProductVariantObject` at `GET /v1/products/` (056); WooCommerce `WC_REST_Product_Variations_Controller`; the WooCommerce topic map's hooks for variations. BigCommerce: its products page (010) and its webhooks page (088), both already cited by the part, added after the review.

## cap_ids (a reading)

CM-CAT-002 (the variant and how it is formed), CM-CAT-007 (DRF-CAT-30), CM-CAT-013 (DRF-CAT-24 to DRF-CAT-27).

## Counts

- Rows: 1 record, 10 fields, 3 events, 2 rules, 1 quality (after the corrections below).
- Class items Shopify alone holds: 3 (DRF-CAT-27, DRF-CAT-31, DRR-CAT-19).
- Extract rows: this record cites 43 of the part's keys; the part leaves 7,112 distinct keys in [`extract/`](../../extract) (DR-CAT-1's notes give the part's count). Left here: Zid's variant members without descriptions (ratings, SEO, localised names), Salla's weight and notification members, the stock members (DR-INV's).

## Readings, for the review

- **Root types:** Shopify `ProductVariant`; Salla `ProductVariant`; Zid `ProductVariantObject`; WooCommerce the variations controller's schema; BigCommerce "Product variants", named on its products page (no schema held). `role`, meanings `same`. Zid also states that a child product has a parent (`ProductItemObject.parent_id`: "when this product is a child or variant"), cited in DRF-CAT-22.
- **`declared meaning`, `same`:** DRF-CAT-22, DRF-CAT-23 (Shopify "List of product options applied to the variant", Salla "the related options to this variant", WooCommerce's "Selected attribute term name"), DRF-CAT-24 to DRF-CAT-26, DRF-CAT-28.
- **`role`:** Zid's variant members carry no descriptions (DRF-CAT-23, DRF-CAT-24, DRF-CAT-26, DRF-CAT-28 to DRF-CAT-30); Salla's `product_id` is seen only in an answer (DRF-CAT-22); WooCommerce's hooks and BigCommerce's SKU topics (DRE-CAT-15, DRE-CAT-16): BigCommerce's descriptions speak of a SKU, not a variant, and only the payload names the variant; Salla's and WooCommerce's descriptions in DRR-CAT-20 state a link to options, not that a variant is made from their combination.
- **Not joined:** Shopify's compare-at price (DRF-CAT-27) is kept apart from Salla's and WooCommerce's regular price (DRF-CAT-25): no description says they are the same.
- **No self-contradiction.** Shopify's 2048 is what one query of a single product fetches (`Product.variants`, now DRQ-CAT-4); 100 is what its built-in features page says the plan lets a merchant create, beside the shop's own bound `ShopResourceLimits.maxProductVariants` (DRR-CAT-19). These are two items.

## The coordinator's questions

**1. How variants are formed.** Shopify states that a product's option values combine to create its variants (DRR-CAT-20). Salla's variant links to its related options, and WooCommerce marks the attributes used for variations (DRF-CAT-23, DRR-CAT-20, by role); Zid's variants carry attributes (DRF-CAT-23, by role). BigCommerce manages a product's variations through its modifier, variant and variant option endpoints (DR-CAT-2, DR-CAT-3), with no fields held. Each variant holds a price (DRF-CAT-24: Shopify, Salla, Zid, WooCommerce) and a SKU (DRF-CAT-28: the same four); a regular price on Salla and WooCommerce (DRF-CAT-25), a sale price on Salla, Zid and WooCommerce (DRF-CAT-26), a compare-at price on Shopify (DRF-CAT-27); media on Shopify, Zid and WooCommerce (DRF-CAT-30). Its product is DRF-CAT-22.

**4. Bounds.** Variants per product: Shopify holds the bound as a resource limit of the shop, `ShopResourceLimits.maxProductVariants`, and its features page states 100 for the plan it describes (DRR-CAT-19); a single product's query fetches up to 2048 variants (DRQ-CAT-4). For Salla, Zid, WooCommerce and BigCommerce a limit on variants is not stated in what this part holds.

**Variant events.** Salla's `product.variant.updated`, WooCommerce's variation hooks, and BigCommerce's `store/sku/created`, `store/sku/updated` and `store/sku/deleted` (DRE-CAT-15, DRE-CAT-16, DRE-CAT-35). Shopify reports variants added, removed or updated as a product update (DRE-CAT-2, whose topic states it); that topic is the product's item, so it is not written again here.

**"Not stated":** a variant status on Salla (DRF-CAT-29 holds Zid and WooCommerce, and Shopify by publishing a variant to each channel); who creates variants; a variant event on Zid.

## Selection problem

BigCommerce's statements `BC-I-0021`, `BC-I-0022` and `BC-I-0023` ("Catalog - Product variants", "Product variant options", "Product modifiers") carry a cite_key whose value is the line "- [Catalog - Brands](...)" of the same page. Their phrases are not at their keys, so they are not cited. The same names are on the products page the part already cites (010 L31 to L33), and the record is cited there (after the review).

## Records proposed

None.

## Corrections after review

From the independent review ([`review/cat.tsv`](../../review/cat.tsv)); each finding's outcome is in [`review/cat-corrections.tsv`](../../review/cat-corrections.tsv).

- **DR-CAT-2, BigCommerce.** `Product variants`, stated on its products page ([`sharrwah-knowledge-map@7b7cc6cf86694e37ea917bc175c2eaf123456eb4:evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/010-docs.bigcommerce.com/text.txt`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/010-docs.bigcommerce.com/text.txt) L32; L11 states that a product's variations are managed through the modifier, variant and variant option endpoints). No field of it is held.
- **DRE-CAT-15, DRE-CAT-16 and DRE-CAT-35.** BigCommerce's `store/sku/updated`, `store/sku/created` and `store/sku/deleted` (088 L1228 to L1230), each in `role`. Their payload names `product_id` and `variant_id` (088 L1246 to L1252). The review also proposed Shopify's `products/update` for DRE-CAT-15. It is not written here: it is the product's topic, which DRE-CAT-2 holds, and the merge refuses one platform item in two parts. The delivery terms point to it.
- **DRR-CAT-19.** Rewritten from `ShopResourceLimits.maxProductVariants` ("The maximum number of variants allowed per product."), with the features page beside it, and no `conflict`. The 2048 fetch bound is its own item, the quality DRQ-CAT-4.
- **DRR-CAT-20.** Reworded to Shopify's own statement. Salla and WooCommerce move to `role`: their descriptions state a link to options ("An array for the related options to this variant."; "Define if the attribute can be used as variation."), not a combination.
- **The answers** to questions 1 and 4, and the "not stated" line, are corrected above.

## Sweep, 14 December

A sweep for three kinds of gap (absences a complete list shows, statements newly cited, the corrections' leftovers); each input and its outcome is a row of [`review/sweep-b.tsv`](../../review/sweep-b.tsv).

- **Absent from a complete list:** DRF-CAT-25 and DRF-CAT-26, Shopify (`ProductVariant` holds `price` and `compareAtPrice`, no regular or sale price). Both now vary.
- **Regrouped by the check's new rule** (a description that only repeats its item's name is none): Salla to `role` in DRF-CAT-24, DRF-CAT-25 and DRF-CAT-26. DRF-CAT-24's declared group no longer names Salla or Zid. DRF-CAT-24 is established since 27 December, when the Salla-or-Zid guard was removed ([briefs/DR-domain-design.md](../../../briefs/DR-domain-design.md#15-the-change-of-27-december-realization-and-three-rules-removed), section 15), and Salla's cell, in role, is read again in the migration.

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **WooCommerce's topic map** is not a complete list ([`select/complete-lists.tsv`](../../select/complete-lists.tsv)): DRE-CAT-15 and DRE-CAT-16 now read `stated on a page`. Neither rested on an absence.
