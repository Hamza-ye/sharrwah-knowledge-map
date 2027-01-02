# DR-CAT-7, the brand (part CAT, first run)

## Identifiers used

Salla `GET /brands/{brand}` (`Brand`) and its brand settings and events (statements); Zid the answer `GET hermod.zid.sa/v2/products/brands/` (an empty list) and the plan policy `products.brands`; WooCommerce `WC_REST_Product_Brands_Controller`; BigCommerce the page `brands.md` (headings only).

## cap_ids (a reading)

CM-CAT-005.

## Counts

- Rows: 1 record, 2 fields, 3 events, 1 rule, 1 setting.
- Class items Shopify alone holds: 0. Shopify holds no brand record: its product's `vendor` is a name (DRF-CAT-8's notes).
- Extract rows: 6 cited here; the part leaves 7,112 distinct keys (DR-CAT-1's notes), among them the brand's names, logos, banners and SEO members.

## Readings, for the review

- **Root types:** Salla `Brand`, Zid's brands list, WooCommerce's brands controller, BigCommerce's brands page. `role`, meanings `same`.
- **WooCommerce's brand schema resolves to its categories controller** (the check notes the record key L99 cited in DR-CAT-4 and here): the brands controller's schema is the categories controller's. What makes the cell the brand's is the brands controller itself: `class WC_REST_Product_Brands_Controller extends WC_REST_Product_Categories_Controller` ([`woocommerce-11.2.1:includes/rest-api/Controllers/Version3/class-wc-rest-product-brands-controller.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-product-brands-controller.php) L24), its route base `'products/brands'` (L31) and its taxonomy `'product_brand'` (L38). These lines are named here, not in the row's evidence: the check's code form reads an item inside a function, and they are in none. No DR-CAT-7 row reads the inherited "Category …" descriptions as the brand's meaning. The inherited `parent` ("The ID for the parent of the resource.", the categories controller's L124) is the same key as DRF-CAT-37's, so no brand parent row is written; brands nest on WooCommerce through it.
- **`role`, `same`:** DRR-CAT-35. Salla's flag `brands` and Zid's policy `products.brands` carry a name and a plan list, with no description. Both state the same kind of thing: brands are offered on some plans only. Each platform's plan names are its own (Salla: plus, pro, special; Zid: Growth), so they are not compared.

## The coordinator's questions

**2. Brands.** A product names its brand (DRF-CAT-8: Salla and Zid one, WooCommerce a list). WooCommerce's brands nest: the brand inherits the category schema's `parent` (above). Salla holds a brand's status and channels (DRF-CAT-60, DRF-CAT-61) and a brands page in the storefront (DRT-CAT-6). Brands are offered on a plan on Salla and Zid (DRR-CAT-35).

**"Not stated":** how a product's brand is decided beyond the product naming it; a brand's own status on Zid, WooCommerce and BigCommerce.

## Statements without a cite_key that matter

- `BC-C-002/where/BC-S-0024`: BigCommerce's brands endpoints "let you create individual brands and modify the brands associated with a storeʼs products".

## Records proposed

None.

## Corrections after review

From the independent review ([`review/cat.tsv`](../../review/cat.tsv)); each finding's outcome is in [`review/cat-corrections.tsv`](../../review/cat-corrections.tsv).

- **DR-CAT-7, WooCommerce.** The brands controller's lines (L24, L31, L38) are named above, at their keys. They can't be row evidence in the check's code form.
- **WooCommerce brand parent:** named above as held, and question 2 answers with it.
- **DRR-CAT-35:** the basis is now `role: salla, zid` and the meanings `same`.
