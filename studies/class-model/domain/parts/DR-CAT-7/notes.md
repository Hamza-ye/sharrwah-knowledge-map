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
- **WooCommerce's brand schema resolves to its categories controller** (the check notes the record key L99 cited in DR-CAT-4 and here): the brands controller's schema is the categories controller's. Its `parent` is the same key as DRF-CAT-37's, so no brand parent row is written.
- **`differ`:** DRR-CAT-35 (Salla: plus, pro, special; Zid: Growth).

## The coordinator's questions

**2. Brands.** A product names its brand (DRF-CAT-8: Salla and Zid one, WooCommerce a list). Salla holds a brand's status and channels (DRF-CAT-60, DRF-CAT-61) and a brands page in the storefront (DRT-CAT-6). Brands are offered on a plan on Salla and Zid (DRR-CAT-35).

**"Not stated":** how a product's brand is decided beyond the product naming it; a brand's own status on Zid, WooCommerce and BigCommerce.

## Statements without a cite_key that matter

- `BC-C-002/where/BC-S-0024`: BigCommerce's brands endpoints "let you create individual brands and modify the brands associated with a storeʼs products".

## Records proposed

None.
