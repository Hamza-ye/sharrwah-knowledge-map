# DR-CNT-1, the custom field: its definition and its value (part CNT, run sheet `DR-run-cnt.md`)

A grouping: each platform's records stay apart, joined only on a basis. Rows: DR-CNT-1 (record), DRF-CNT-1 to DRF-CNT-9, DRS-CNT-1 to DRS-CNT-3, DRE-CNT-1 to DRE-CNT-6, DRT-CNT-1 to DRT-CNT-3, DRR-CNT-1 to DRR-CNT-9, DRA-CNT-1 to DRA-CNT-4, DRQ-CNT-1. The part's other record is DR-CNT-2 (the custom record type).

## Identifiers used

- Shopify: `Metafield`, `MetafieldDefinition` and, one hop away, `HasMetafields`, `MetafieldAccess`, `MetafieldCapabilities`, `MetafieldDefinitionValidation`, `MetafieldDefinitionValidationStatus`, `MetafieldOwnerType`, `MetafieldReference`, `StandardMetafieldDefinitionTemplate`; the topics `metafield_definitions/create`, `/update`, `/delete` (`cli-webhook-topics`), and `WebhookSubscriptionTopic` for the absences of DRE-CNT-4 to DRE-CNT-6. Read at their keys in the admin schema, as relation targets of `MetafieldAccess` and `MetafieldCapabilities`: `MetafieldAdminAccess` (its values, DRA-CNT-2, DRA-CNT-3) and `MetafieldCapabilityCartToOrderCopyable` (DRT-CNT-3); `MetafieldStorefrontAccess` and `MetafieldCustomerAccountAccess` are named through DRF-CNT-8's fields.
- Salla: `GET api.salla.dev/admin/v2/metadata/` and `.../metadata/{id}` (a custom-field group, run 20261008T154940Z-journey-custom-fields-demo), `POST .../metadata/` (refused, 422), `GET .../metadata/values/order/{id}` and `.../values/product/{id}` (empty in every run held).
- Zid: the product's `ProductMetaFieldObject` and `ProductItemObject.metafields` (`extract/zid.tsv`, page 056; held only inside the product pages, as the run sheet says), and the store profile's `is_metafields_enabled` (page 027). `GET hermod.zid.sa/v1/managers/metafields/` (an empty list) is left at its key.
- WooCommerce: `meta_data` of `WC_REST_Products_Controller`, `WC_REST_Product_Variations_Controller` and `WC_REST_Orders_Controller` (`extract/woocommerce.tsv`); the customer's is DRF-CUS-30's.
- BigCommerce: the store metafields page (044, BC-S-0276) and guide (BC-S-0277, `20261012T0426Z-q1-bigcommerce-sources-2` item 008); held page lines read at their keys, since its guide pages can't be selected: the catalog overview (003 L261, L286), the store metafields guide's limit and example (008 L13, L53), carts (021 L9), locations (066 L46, L48, L91), the carrier guide (084 L532, L536 to L538) and the webhook events page (088 L491 to L493, L598).

## cap_ids (a reading)

`CM-CNT-002` (custom data: metafields and metaobjects), for both records.

## Counts

- Class items Shopify alone holds: 15 (DRF-CNT-3, DRF-CNT-9, DRS-CNT-1 to DRS-CNT-3, DRE-CNT-1 to DRE-CNT-3, DRT-CNT-2, DRT-CNT-3, DRR-CNT-3, DRR-CNT-4, DRR-CNT-5, DRR-CNT-7). DRE-CNT-1 to DRE-CNT-3 hold Salla and Zid as absent from their event lists.
- Extract rows: the part's extract has 258 rows (Shopify 202, Salla 47, Zid 8, BigCommerce 1); 77 are cited across DR-CNT-1 and DR-CNT-2 (Shopify 66, Salla 11) and 181 stay at their keys. Most of those left: `Translation` and its members, `Metafield.compareDigest`, `createdAt`, `updatedAt`, `legacyResourceId`, `sizeInBytes`, `translatable`, `translations`, `description` (deprecated); `MetafieldDefinition.name`, `description`, `pinnedPosition`, `metafieldsCount`, `useAsCollectionCondition`, `constraints` and `MetafieldDefinitionConstraints`; `MetafieldDefinitionType`'s category, supported validations and migrations; the capabilities `adminFilterable`, `analyticsQueryable`, `smartCollectionCondition`; the 26 `MetafieldOwnerType` values (named through DRF-CNT-2, cited at the enum); `StandardMetafieldDefinitionTemplate`'s members; Salla's answers' envelopes, translations, `icon`, `sort`, `visible`, `owner` (`salla_metadata`), `scopes` (`dashboard`), `conditions.groups` and the merchant persona's refusal message (`$.data.message`); Zid's answer envelope; BigCommerce's 044 heading (its statement BC-S-0276 is cited instead).
- Zid's `ProductVariantObject.metafields` (same page) has no description of its own, so it is not in DRF-CNT-1's `declared meaning` cell; it is held at its key in `extract/zid.tsv` (`GET /v1/products/ ProductVariantObject.metafields`).

## Readings, for the review

- **Root types.** Shopify keeps the value (`Metafield`, own id) and the definition (`MetafieldDefinition`, own id) apart, and the value points to its definition "if any" (DRF-CNT-3). Salla keeps a custom-field group with its own id, one entity, and a list of fields each with its own id and type (DRF-CNT-7); its values are answered per order and per product, empty in every run held, so the value's shape and its link to a field are not stated. Zid holds the metafield inside the product (`ProductMetaFieldObject`: id, name, slug, data type, display order, value), definition and value together. WooCommerce holds `meta_data` (id, key, value) on each item and no definition. BigCommerce names metafields on the store and other entities, each with a namespace, a key and a permission set; no definition record is held. The record row joins them by `role`, `differ`.
- **`declared meaning`:** DRF-CNT-1 (Shopify, Zid: `same`, both state the custom field is attached to or associated with a record; Salla, WooCommerce and BigCommerce by `role`, BigCommerce because only one of its items is a statement and the page lines have no description of their own); DRF-CNT-2, DRF-CNT-4, DRF-CNT-5, DRF-CNT-6, DRF-CNT-8, DRR-CNT-2, DRA-CNT-2, DRA-CNT-3 (Shopify alone in the group).
- **`same`:** DRF-CNT-1, DRF-CNT-2 (Shopify's owner type, Salla's entity), DRF-CNT-6 (a type per field), DRA-CNT-1 (the merchant defines custom fields in the admin or dashboard).
- **`differ`:** the record row; DRF-CNT-4 (Shopify a namespace and a key; Zid a slug; WooCommerce a meta key; Salla a field id); DRF-CNT-5 (Shopify always a string, WooCommerce any type); DRF-CNT-8 (Shopify per API on the definition, BigCommerce a permission set per metafield); DRR-CNT-1 (Salla's plans, Zid's Growth package); DRR-CNT-2 (Shopify owner, namespace and key; BigCommerce key and value unique for a namespace); DRA-CNT-2, DRA-CNT-3.
- **`role` groups:** Salla throughout (instances); WooCommerce (its `meta_data` descriptions, "Meta data.", "Meta key.", "Meta value.", only repeat their names); Zid in DRF-CNT-4 to DRF-CNT-6 (`ProductMetaFieldObject`'s members have no descriptions); BigCommerce wherever a page line, not a statement, is cited.
- **Salla's `POST .../metadata/`** answered 422 in the run; DRA-CNT-1 cites its status as the dashboard's call to define a group (a reading: the run is a dashboard journey), and DRR-CNT-6 the reasons it states. The group the run then read (`GET .../metadata/{id}`) is the one DRF-CNT-2, DRF-CNT-4, DRF-CNT-6 and DRF-CNT-7 cite.
- **Salla's Merchant API list** (`docs-operations`, 285 operations) holds no `/metadata` path; the custom-field groups are held only as the dashboard's answers. Salla's `/products/options/custom-fields` routes (DRR-CNT-1's plan gate) are the dashboard's product-options custom fields; whether they are the `metadata` groups is not stated.
- **BigCommerce's order metafields** are created "using the control panel, an app, or the API" (DRA-CNT-2), while its catalog overview states that data stored in metafields "does not appear in the storefront or the control panel" (DRR-CNT-9). The two lines speak of different metafields (the order's; the product's), so they are not written as a conflict.
- **States.** Only `MetafieldDefinitionValidationStatus` (DRS-CNT-1 to DRS-CNT-3). No move between them is stated.

## Where the items of other records stay

- The customer's custom fields stay DRF-CUS-30 (Shopify `Customer.metafields`, Salla `custom_fields`, WooCommerce the customer's `meta_data`); the option's linked metafield stays DRF-CAT-34.
- BigCommerce's order-level metafields line (030 L9) is cited by DRF-ORD-18, so DRF-CNT-1 does not cite it.
- The order's custom fields the buyer fills in at checkout are the order's: Zid's order line `custom_fields` (`ProductCustomFieldsSerializer`, pages 019, 028, 039, 062, 067) and Salla's `GET /orders/options` are not written here.
- Staff permissions: DRA-STO-126 (Zid `metafields.view`, `metafields.manage`; Salla `custom_fields_management`, `register_fields_management`). App scopes: DRA-EXT-70 (BigCommerce `store_metafield_write`, `store_metafield_write_all`, `store_metafield_change_owner`). Shopify's definition topics require `read_content`, an app scope (EXT-B's), named in DRE-CNT-1 to DRE-CNT-3's delivery terms.

## Where "not stated" was written, after a search

Searched: the part's extract, `extract/zid.tsv` and `extract/woocommerce.tsv` for `metafield`, `meta_data` and `custom_field`; the skeletons of all five platforms (no Salla, WooCommerce or BigCommerce rows on it); the 85 statements; BigCommerce's held pages for `metafield`.
- A definition, and the value's link to one: WooCommerce (its custom fields are keys and values only; the product custom fields controller "allows you to view the custom field names", WC-S-0675, has no cite key and its schema reader gives no row: the selection's gap), Zid (name, slug and data type sit beside the value), BigCommerce (namespace, key and permission set on each metafield). Salla's values are empty, so how a value names its field is not stated.
- The value's shape: Salla (DRF-CNT-5) and BigCommerce (DRF-CNT-5, DRF-CNT-6: its guide pages can't be selected and its API reference pages for metafields are not held).
- Who reads or writes: Salla and Zid values (only the permissions, STO's, and Zid's route to create one, DRA-CNT-1); WooCommerce (its REST capabilities are STO's). Who reads through Shopify's Storefront and Customer Account APIs is not named beyond the APIs (DRF-CNT-8).
- Value events: Shopify holds none for values (DRE-CNT-4 to DRE-CNT-6, absent from `WebhookSubscriptionTopic`); WooCommerce's topics have no complete list, so its cells are `not held`.
- Shopify's list of metafield types (`admin-metafield-types`) has no reader (the selection's gap): the types are named only as `Metafield.type` and `MetafieldDefinition.type` (DRF-CNT-6).

## The coordinator's questions

**1. What a custom field holds.**
- Shopify: a definition (DR-CNT-1: `MetafieldDefinition`) for one kind of record (DRF-CNT-2, DRR-CNT-3), with a namespace and key (DRF-CNT-4), a type (DRF-CNT-6), validations (DRR-CNT-5, DRS-CNT-1 to DRS-CNT-3), access per API (DRF-CNT-8) and capabilities (DRT-CNT-2, DRT-CNT-3); standard definitions reserve their namespace and key (DRR-CNT-7). A value (`Metafield`) on an owner (DRF-CNT-1), identified by owner, namespace and key (DRR-CNT-2), always stored as a string (DRF-CNT-5, DRR-CNT-4), pointing to its definition if it has one (DRF-CNT-3) and, for reference types, to other records (DRF-CNT-9).
- Salla: a group for one entity (DRF-CNT-2) holding fields, each with an id and a type (DRF-CNT-4, DRF-CNT-6, DRF-CNT-7); a group needs a name and at least one field (DRR-CNT-6). Its values: not stated (empty answers, DRF-CNT-1).
- Zid: on the product, each metafield holds its id, name, slug, data type, display order and value together (DR-CNT-1, DRF-CNT-4 to DRF-CNT-6); no separate definition is held.
- WooCommerce: a list of id, key and value on each item (DRF-CNT-1, DRF-CNT-4, DRF-CNT-5); no definition.
- BigCommerce: a metafield with a namespace, a key and a permission set (DRF-CNT-8, DRR-CNT-2); its value's shape: not stated.

**2. Which records carry custom data.**
- Shopify: the owner types of `MetafieldOwnerType` (DRF-CNT-2), among them the shop, product, variant, collection, customer, company and its locations, order, draft order, location, market, discount, selling plan, transfer, gift card transaction, pages, blogs and articles, and the payment, delivery and validation customizations.
- Salla: groups for an entity, `order` in the one held; values answered for orders and products (DRF-CNT-1, DRF-CNT-2); the customer's are DRF-CUS-30.
- Zid: the product (DRF-CNT-1) and the variant (`ProductVariantObject.metafields`, above); its plan card names "products or orders" (DRR-CNT-1's statement, ZD-S-0963).
- WooCommerce: products, variations and orders (DRF-CNT-1); customers (DRF-CUS-30); the order's lines and refunds also hold `meta_data` (left at their keys).
- BigCommerce: the store, variants, products, categories, brands, carts and locations (DRF-CNT-1); orders (DRA-CNT-2) and customers and channels in its webhook events (left at their keys); "any object" (DRE-CNT-4).

**3. Who defines, writes and reads.**
- Defines: the merchant, in the admin or dashboard (DRA-CNT-1: Shopify, Salla, Zid). WooCommerce and BigCommerce hold no definition.
- Writes and reads values: Shopify by the definition's Admin API access, the merchant (DRA-CNT-2) and other apps (DRA-CNT-3), with Storefront and Customer Account access set per definition (DRF-CNT-8). BigCommerce: through the control panel, an app or the API for order metafields (DRA-CNT-2), an app (DRA-CNT-3), a carrier service for product and variant metafields that meet DRR-CNT-8 (DRA-CNT-4), and the storefront only with a storefront permission set (DRF-CNT-8). Salla, Zid and WooCommerce: not stated, beyond the staff permissions (DRA-STO-126) and scopes (DRA-EXT-70) of other parts.
- Offered on a plan: Salla's product-options custom fields (team, special; "Available on Pro and Special") and Zid's metafields (Growth) (DRR-CNT-1); Zid's store also has a flag (DRT-CNT-1).

**4.** The custom record type is DR-CNT-2's: see its notes.

## Records proposed

None.
