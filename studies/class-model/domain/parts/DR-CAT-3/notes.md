# DR-CAT-3, the option or attribute (a grouping; part CAT, first run)

## Identifiers used

Shopify `ProductOption`, `ProductOptionValue`, `SelectedOption` (hops 1); Salla `GET /products/options/{option}` (`ProductOption`), `GET /products/options/values/{value}` (`ProductValue`), `GET /products/options/templates` (`OptionsTemplateWithDetails`); Zid the answer `GET hermod.zid.sa/v1/attributes/` and the product's `options` members at 056; WooCommerce `WC_REST_Product_Attributes_Controller`, `WC_REST_Product_Attribute_Terms_Controller`, the table `woocommerce_attribute_taxonomies`, `wc_get_attribute_types`; BigCommerce the topic statement `BC-I-0162`, and, after the review, its products page (010) and webhooks page (088).

## cap_ids (a reading)

CM-CAT-002.

## Counts

- Rows: 1 record, 5 fields, 2 events, 3 rules (after the corrections below).
- Class items Shopify alone holds: 2 (DRF-CAT-34, DRR-CAT-21).
- Extract rows: 28 cited here; the part leaves 7,112 distinct keys (DR-CAT-1's notes).

## Readings, for the review

- **A grouping:** each platform's records stay apart. Product level: Shopify `ProductOption`, Salla `ProductOption`, Zid the product's `options` (and the variant's `attributes`), WooCommerce the product's `attributes`. Store level: Salla's options templates, Zid's attributes with presets, WooCommerce's attributes and attribute terms (a table of its own). BigCommerce names two kinds, product variant options and product modifiers, on its products page; no fields of either are held. Shopify holds no store-level option; its options can link to a metafield (DRF-CAT-34). The record's meanings are `differ` (two levels).
- **`declared meaning`, `same`:** DRF-CAT-32 (Shopify option values, Zid "List of available values", WooCommerce "List of available term names"); Salla's `values` has no description (role).
- **`differ`:** DRF-CAT-35: Salla a type and a display type, Shopify a swatch per value, Zid display metadata per choice, WooCommerce an attribute type (`select`, labelled "Text").
- **`role`:** DRF-CAT-33 (store-level values: no holder describes them beyond its name); BigCommerce in DRE-CAT-17.
- **`differ`, DRE-CAT-17:** BigCommerce's `store/option/updated` fires only when a variant option's display name and values are customized for a channel and locale; Salla's `product.option.updated` fires for any update of an option.

## The coordinator's questions

**1. Options and attributes.** A product's own options and their values (DRF-CAT-32); store-level options or attributes whose values products draw on (DRF-CAT-33: Salla, Zid, WooCommerce); an option value can add a price (DRF-CAT-36, Salla). How a variant is formed from them is DRR-CAT-20 (DR-CAT-2).

**4. Bounds.** Shopify bounds a product's options by the shop's resource limits, `ShopResourceLimits.maxProductOptions` (DRR-CAT-21); Salla offers condition-based options only on food and service products (DRR-CAT-22) and a default value on a plan (DRR-CAT-23). A limit on options for Salla, Zid, WooCommerce and BigCommerce is not stated.

**"Not stated":** how a store-level attribute's values become a product's options, on every platform; who manages options.

## Records proposed

None. BigCommerce's variant options and modifiers (statements `BC-I-0021`, `BC-I-0023`) are not cited: their cite_keys point to another line (DR-CAT-2's notes). The same names are cited on the products page instead (after the review).

## Corrections after review

From the independent review ([`review/cat.tsv`](../../review/cat.tsv)); each finding's outcome is in [`review/cat-corrections.tsv`](../../review/cat-corrections.tsv).

- **DR-CAT-3, BigCommerce.** `Product variant options` and `Product modifiers`, stated on its products page (`sharrwah-knowledge-map@7b7cc6cf86694e37ea917bc175c2eaf123456eb4:evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/``010-docs.bigcommerce.com/text.txt` L33, L31), in `role`. The record is a grouping, so BigCommerce's two kinds stay apart in its cell.
- **DRE-CAT-36.** BigCommerce's `store/modifier/updated` (088 L523): "Only fires when you edit attributes for a local or shared modifier in a context of a channel and locale." BigCommerce alone holds it.
- **DRE-CAT-17.** Meanings are now `differ` (above).
- **DRR-CAT-21** now cites `ShopResourceLimits.maxProductOptions` ("Maximum number of product options allowed.") beside `Product.options`, whose description names it. The sibling `ShopResourceLimits.locationLimit` is CFG's (DRR-CFG-10).
