# DR-CAT-1, the product (part CAT, first run)

## Identifiers used

From `select/cat.tsv`, part CAT:
- Shopify: `admin-graphql-schema/2026-10:Product` and `ProductStatus` (hops 0), with `Publication`, `ResourcePublicationV2`, `CombinedListing`, `ProductBundleComponent` and `TaxonomyCategory` one hop away; the delivery `products/update`; the topics `products/create`, `products/delete`, `product_listings/add|update|remove` (cli-webhook-topics).
- Salla: `GET /products/{product}` (component `ProductDetails`, cited at that operation throughout), `GET /products/tags` (`ProductTag`), `GET /reservations` (`Reservation`), `POST /products/{product}/status`; the answers `GET api.salla.dev/admin/v2/products` and `/products/types`; the deliveries `product.created|updated|deleted`; the topics of `partner@en`.
- Zid: `056-docs.zid.sa` (`GET /v1/products/`, `ProductItemObject`, cited throughout), `013-docs.zid.sa` (`POST /v1/products/`, its request and its operation text); the answer `GET hermod.zid.sa/v1/products/`; the webhooks page `070-docs.zid.sa`.
- WooCommerce: `WC_REST_Products_Controller` (its item schema), `wc_get_product_types`, `wc_get_product_visibility_options`, `WC_REST_Product_Tags_Controller`, the topic map `WC_Webhook::get_default_topic_hooks` (cited as a stated list, never for absence).
- BigCommerce: the page `rest/admin/catalog/products.md` (headings only; its fields are not held).
- Statements of `select/cat-CAT-statements.tsv`, cited by their cite_key in the rows.

## cap_ids (a reading)

CM-CAT-001 (the record), CM-CAT-006 (tags, DRF-CAT-9), CM-CAT-007 (media, DRF-CAT-21, DRR-CAT-10, DRR-CAT-11), CM-CAT-008 (combined listing, DRF-CAT-12, DRR-CAT-18), CM-CAT-009 (purchase limits, DRR-CAT-4 to DRR-CAT-6), CM-CAT-013 (prices, DRF-CAT-14 to DRF-CAT-16, DRR-CAT-7, DRR-CAT-8, DRR-CAT-16), CM-SEL-002 (digital goods, DRF-CAT-18, DRR-CAT-12, DRR-CAT-13, DRT-CAT-1 to DRT-CAT-3), CM-SEL-004 (bookings, DRF-CAT-19, DRF-CAT-20, DRR-CAT-3, DRR-CAT-14), CM-SEL-006 (bundles, DRF-CAT-11, DRR-CAT-15), CM-CHN-001 (publishing, DRF-CAT-2, DRE-CAT-6 to DRE-CAT-8).

## Counts

- Rows: 1 record, 21 fields, 8 states, 14 events, 18 rules, 4 settings, 2 actors, 3 qualities.
- Class items Shopify alone holds: 7 (DRF-CAT-12, DRF-CAT-13, DRS-CAT-3, DRS-CAT-4, DRR-CAT-17, DRR-CAT-18, DRA-CAT-1).
- Extract rows: the part's extract holds 7,444 rows (7,426 distinct keys); this record cites 142 of them, and the part 314. The other 7,112 keys stay in `extract/` at their keys (the grain: fields of kind relation, money or state, and value fields a rule, state, event or actor row names). Most of what stays is Shopify's taxonomy list (706 rows), Salla's repeated component copies under other operations, Zid's rating, SEO and localised name members, and the admin answers' instance values.

## Readings, for the review

- **Root types:** Shopify `Product`; Salla `ProductDetails` at `GET /products/{product}`; Zid `ProductItemObject` at `GET /v1/products/`; WooCommerce the products controller's item schema; BigCommerce its products page. `role`, meanings `same`.
- **`declared meaning` groups,** each holder's own description in the extract or the cited phrase:
  - `same`: DRF-CAT-5 (variants), DRF-CAT-6 (options), DRF-CAT-7 (Shopify "collections that include the product", Zid "Categories assigned to the product"; Salla's description of `categories` speaks of sections or attributes, so Salla joins by role), DRF-CAT-11 (bundle components, Zid's grouped products), DRF-CAT-16, DRF-CAT-17, DRF-CAT-21, DRS-CAT-1 (Shopify ACTIVE "ready to sell"; Salla `sale` "Product on sale"), DRS-CAT-2, DRE-CAT-1, DRE-CAT-3, DRE-CAT-6, DRR-CAT-1, DRR-CAT-7, DRR-CAT-9 (Salla "unique alphanumeric code", Zid "Must be unique per store").
  - `differ`: DRF-CAT-1 (Shopify's status controls visibility across channels; Salla's includes `out`, stock set by the merchant; Zid's is a published flag), DRF-CAT-2 (Shopify publications per channel, Salla two channel names), DRF-CAT-4 (each platform lists other kinds: Salla eight, Zid's product classes in its create operation, WooCommerce four), DRF-CAT-14 (Shopify a range from variants), DRR-CAT-2, DRR-CAT-4 (per user, per order, per cart, or one per order).
- **`role` groups:** WooCommerce wherever its description repeats the field's name ("Product type.", "List of variations IDs.", "List of attributes."); every brand cell of DRF-CAT-8 (no description states the purpose); Salla's instance values (DRF-CAT-10, DRF-CAT-11, DRF-CAT-18, DRR-CAT-2, DRR-CAT-12); Zid's and WooCommerce's cells of DRS-CAT-7; Shopify's and Salla's delivery and topic cells without descriptions (DRE-CAT-2, DRE-CAT-3, DRE-CAT-7); BigCommerce's channel topics (DRE-CAT-6, DRE-CAT-7).
- **A platform contradicting itself:** DRE-CAT-2. Salla's documentation list strikes `product.updated` through ("~~This event is triggered when a product has been updated.~~", SA-E-30207f69), while a `product.updated` delivery was observed and its dashboard list names the event. Both are cited; meanings `conflict`.
- **DRS-CAT-6:** Salla's product status `out` is a value of the product's status, set by the merchant. Stock status fields are DR-INV's; this row writes only the status value.
- **DRS-CAT-7 and DRS-CAT-8:** WooCommerce's trash is read from the status enum's expression (`ProductStatus::TRASH`) and from its topics (`product.deleted` fired by `wp_trash_post`, `product.restored` by `untrashed_post`). Salla's deleted products are a list at `/products/trash` behind the feature `restore-data` (plus, pro, special); that the feature restores the product is read from its name, a reading. Zid's deleted item is seen only as a deletion time in an answer.
- **Not joined by name:** Shopify's `Product.productType` ("The product type that merchants define") is free text, not a kind, so DRF-CAT-4 leaves Shopify not held. Shopify's `Product.vendor` (a vendor's name) is not joined to the brand (DRF-CAT-8). Zid's `keywords` are SEO keywords, not tags (DRF-CAT-9).
- **WooCommerce's settings and topics** are cited at the code as `<Class::function> <name>`, the form the check reads.
- **The Zid key of DRE-CAT-5** (`070-docs.zid.sa product.publish`, line 36) is also the line DR-MKS-1's absent cells cite for Zid's event list. The part check passes; the merge may count it as the same key twice.

## Where cells are not held, and where I looked

- BigCommerce: its four reference pages hold headings only; no BigCommerce product field is held, so its field cells are `not held`, not absent.
- Shopify's kind (DRF-CAT-4), brand (DRF-CAT-8), regular and sale price (DRF-CAT-15, DRF-CAT-16; Shopify's compare-at price is on the variant, DRF-CAT-27), shipping flag (on the inventory item, DR-INV's): searched in the part's extract and `extract/skeleton/shopify.tsv`.
- Zid's tags and publishing channels: only a plan feature `zidpos.product_channels` (Growth) names product channels; no field.

## What the records state, for the coordinator's questions

**1. What a product holds.** Identity, a status (DRF-CAT-1), a kind (DRF-CAT-4: Salla, Zid, WooCommerce), its variants (DRF-CAT-5) and options (DRF-CAT-6), its categories (DRF-CAT-7), brand (DRF-CAT-8), tags (DRF-CAT-9), media (DRF-CAT-21), prices (DRF-CAT-14 to DRF-CAT-16) and a shipping flag (DRF-CAT-17). How variants are formed is in DR-CAT-2 and DR-CAT-3.

**2. Grouping.** By categories or collections (DRF-CAT-7), tags (DRF-CAT-9: Shopify, Salla, WooCommerce), brands (DRF-CAT-8: Salla, Zid, WooCommerce), a standard taxonomy category (DRF-CAT-10: Shopify; Salla seen null), bundles (DRF-CAT-11) and Shopify's combined listings (DRF-CAT-12, offered on a plan: DRR-CAT-18). Zid states that categories are not set when a product is created (DRR-CAT-15). What decides membership is in DR-CAT-4.

**3. Selling models on the product.** Kinds: Salla's eight (service, digital, codes, food, donating, booking, group products), Zid's classes (voucher, downloadable, grouped, dynamic bundle, crowdfunding, donation), WooCommerce's four (DRF-CAT-4). Digital goods: files (DRF-CAT-18), download limits (DRR-CAT-12), file bounds (DRR-CAT-13), settings (DRT-CAT-1 to DRT-CAT-3). Bookings: Salla's booking terms and reservations (DRF-CAT-19, DRF-CAT-20, DRR-CAT-14). Selling plans: Shopify (DRF-CAT-13, DRR-CAT-17; DR-CAT-5). What each adds to the order is not answered by these rows (the order is DR-ORD's).

**4. States and bounds.** Active (DRS-CAT-1), draft (DRS-CAT-2), archived and unlisted (Shopify, DRS-CAT-3, DRS-CAT-4), hidden and out (Salla, DRS-CAT-5, DRS-CAT-6), deleted and restored (DRS-CAT-7, DRS-CAT-8); WooCommerce's catalog visibility (DRF-CAT-3); publishing to channels (DRF-CAT-2, DRE-CAT-5 to DRE-CAT-8). Bounds: unlimited products (DRR-CAT-1), 40 images (Salla, DRR-CAT-11), one 3D image (DRR-CAT-10), purchase limits (DRR-CAT-4), plan gates on kinds (DRR-CAT-2, DRR-CAT-3, DRR-CAT-6).

**"Not stated", where nothing held states it:**
- who sets a product's status on Shopify, Zid and WooCommerce (DRS-CAT-1 and DRS-CAT-2 give a `fired_by` only for Salla);
- a move between statuses on any platform, but WooCommerce's restore from the trash (DRS-CAT-8);
- a limit on media for Shopify, Zid and WooCommerce;
- what a booking or a digital product adds to the order.

## Statements without a cite_key that matter (not cited)

- `BC-C-001/boundary/BC-S-0023`: "Files can only be added to digital products via control panel or WebDav -- attaching via the API is not supported."
- `WC-C-101/decides/WC-S-5352`: WooCommerce Bookings' availability rules by dates, time slots or ranges (an extension).
- `WC-C-064/boundary/WC-S-0670`: the products API creates, views, updates and deletes products singly or in a batch.

## Records proposed

- Salla's Order Reservations (`GET /reservations`, `Reservation`): a record with its own id; written here only as DRF-CAT-20.
- Salla's product tags (`GET /products/tags`) and WooCommerce's product tags controller: tags as a record of their own; written here as DRF-CAT-9.
