# DR-CNT-1, the custom field: its definition and its value (part CNT, run sheet [`DR-run-cnt.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cnt.md))

A grouping: each platform's records stay apart, joined only on a basis. Rows: DR-CNT-1 (record), DRF-CNT-1 to DRF-CNT-9, DRF-CNT-16 to DRF-CNT-19, DRS-CNT-1 to DRS-CNT-3, DRE-CNT-1 to DRE-CNT-6, DRT-CNT-1 to DRT-CNT-3, DRR-CNT-1 to DRR-CNT-9, DRA-CNT-1 to DRA-CNT-4, DRA-CNT-10 to DRA-CNT-12, DRQ-CNT-1. The part's other record is DR-CNT-2 (the custom record type).

## Identifiers used

- Shopify: `Metafield`, `MetafieldDefinition` and, one hop away, `HasMetafields`, `MetafieldAccess`, `MetafieldCapabilities`, `MetafieldDefinitionValidation`, `MetafieldDefinitionValidationStatus`, `MetafieldOwnerType`, `MetafieldReference`, `StandardMetafieldDefinitionTemplate`; the topics `metafield_definitions/create`, `/update`, `/delete` (`cli-webhook-topics`), and `WebhookSubscriptionTopic` for the absences of DRE-CNT-4 to DRE-CNT-6. Read at their keys in the admin schema, as relation targets of `MetafieldAccess` and `MetafieldCapabilities`: `MetafieldAdminAccess` (its values, DRA-CNT-2, DRA-CNT-3) and `MetafieldCapabilityCartToOrderCopyable` (DRT-CNT-3); `MetafieldStorefrontAccess` and `MetafieldCustomerAccountAccess` are named through DRF-CNT-8's fields.
- Salla: `GET api.salla.dev/admin/v2/metadata/` and `.../metadata/{id}` (a custom-field group, run 20261008T154940Z-journey-custom-fields-demo), `POST .../metadata/` (refused, 422), `GET .../metadata/values/order/{id}` and `.../values/product/{id}` (empty in every run held).
- Zid: the product's `ProductMetaFieldObject` and `ProductItemObject.metafields` ([`extract/zid.tsv`](../../extract/zid.tsv), page 056; held only inside the product pages, as the run sheet says), and the store profile's `is_metafields_enabled` (page 027). `GET hermod.zid.sa/v1/managers/metafields/` (an empty list) is left at its key.
- WooCommerce: `meta_data` of `WC_REST_Products_Controller`, `WC_REST_Product_Variations_Controller` and `WC_REST_Orders_Controller` ([`extract/woocommerce.tsv`](../../extract/woocommerce.tsv)); the customer's is DRF-CUS-30's.
- BigCommerce: the store metafields page (044, BC-S-0276) and guide (BC-S-0277, `20261012T0426Z-q1-bigcommerce-sources-2` item 008); held page lines read at their keys, since its guide pages can't be selected: the catalog overview (003 L261, L286), the store metafields guide's limit and example (008 L13, L53), carts (021 L9), locations (066 L46, L48, L91), the carrier guide (084 L532, L536 to L538) and the webhook events page (088 L491 to L493, L598).

## cap_ids (a reading)

`CM-CNT-002` (custom data: metafields and metaobjects), for both records.

## Counts

- Class items Shopify alone holds: 19 (DRF-CNT-3, DRF-CNT-8, DRF-CNT-9, DRF-CNT-17, DRS-CNT-1 to DRS-CNT-3, DRE-CNT-1 to DRE-CNT-3, DRT-CNT-2, DRT-CNT-3, DRR-CNT-3, DRR-CNT-4, DRR-CNT-5, DRR-CNT-7, DRA-CNT-2, DRA-CNT-3, DRA-CNT-12; after the corrections below). DRE-CNT-1 to DRE-CNT-3 hold Salla and Zid as absent from their event lists.
- Extract rows: the part's extract has 258 rows (Shopify 202, Salla 47, Zid 8, BigCommerce 1); 77 are cited across DR-CNT-1 and DR-CNT-2 (Shopify 66, Salla 11) and 181 stay at their keys. Most of those left: `Translation` and its members, `Metafield.compareDigest`, `createdAt`, `updatedAt`, `legacyResourceId`, `sizeInBytes`, `translatable`, `translations`, `description` (deprecated); `MetafieldDefinition.name`, `description`, `pinnedPosition`, `metafieldsCount`, `useAsCollectionCondition`, `constraints` and `MetafieldDefinitionConstraints`; `MetafieldDefinitionType`'s category, supported validations and migrations; the capabilities `adminFilterable`, `analyticsQueryable`, `smartCollectionCondition`; the 26 `MetafieldOwnerType` values (named through DRF-CNT-2, cited at the enum); `StandardMetafieldDefinitionTemplate`'s members; Salla's answers' envelopes, translations, `icon`, `sort`, `visible`, `owner` (`salla_metadata`), `scopes` (`dashboard`), `conditions.groups` and the merchant persona's refusal message (`$.data.message`); Zid's answer envelope; BigCommerce's 044 heading (its statement BC-S-0276 is cited instead).
- Zid's `ProductVariantObject.metafields` (same page) has no description of its own, so it is not in DRF-CNT-1's `declared meaning` cell; it is held at its key in [`extract/zid.tsv`](../../extract/zid.tsv) (`GET /v1/products/ ProductVariantObject.metafields`).

## Readings, for the review

- **Root types.** Shopify keeps the value (`Metafield`, own id) and the definition (`MetafieldDefinition`, own id) apart, and the value points to its definition "if any" (DRF-CNT-3). Salla keeps a custom-field group with its own id, one entity, and a list of fields each with its own id and type (DRF-CNT-7); its values are answered per order and per product, empty in every run held, so the value's shape and its link to a field are not stated. Zid holds the metafield inside the product (`ProductMetaFieldObject`: id, name, slug, data type, display order, value), definition and value together. WooCommerce holds `meta_data` (id, key, value) on each item and no definition. BigCommerce names metafields on the store and other entities, each with a namespace, a key and a permission set; no definition record is held. The record row joins them by `role`, `differ`.
- **`declared meaning`:** DRF-CNT-1 (Shopify, Zid: `same`, both state the custom field is attached to or associated with a record; Salla, WooCommerce and BigCommerce by `role`, BigCommerce because only one of its items is a statement and the page lines have no description of their own); DRF-CNT-2, DRF-CNT-4, DRF-CNT-5, DRF-CNT-6, DRF-CNT-16, DRR-CNT-2 (Shopify alone in the group).
- **`same`:** DRF-CNT-1, DRF-CNT-2 (Shopify's owner type, Salla's entity), DRF-CNT-6 (a type per field of a definition), DRA-CNT-1 (the merchant defines custom fields in the admin or dashboard).
- **`differ`:** the record row; DRF-CNT-4 (the definition's key: Shopify a namespace and a key; Salla a field id; Zid a slug); DRF-CNT-16 (the value's key: Shopify and BigCommerce a namespace and a key; WooCommerce a meta key); DRF-CNT-5 (Shopify always a string, WooCommerce any type, BigCommerce a string in its example); DRR-CNT-1 (Salla's plans, Zid's Growth package); DRR-CNT-2 (Shopify owner, namespace and key; BigCommerce key and value unique for a namespace).
- **`role` groups:** Salla throughout (instances); WooCommerce (its `meta_data` descriptions, "Meta data.", "Meta key.", "Meta value.", only repeat their names); Zid in DRF-CNT-4 to DRF-CNT-6 (`ProductMetaFieldObject`'s members have no descriptions); BigCommerce wherever a page line, not a statement, is cited.
- **Salla's `POST .../metadata/`** answered 422 in the run; DRA-CNT-1 cites its status as the dashboard's call to define a group (a reading: the run is a dashboard journey), and DRR-CNT-6 the reasons it states. The group the run then read (`GET .../metadata/{id}`) is the one DRF-CNT-2, DRF-CNT-4, DRF-CNT-6 and DRF-CNT-7 cite.
- **Salla's Merchant API list** (`docs-operations`, 285 operations) holds no `/metadata` path; the custom-field groups are held only as the dashboard's answers. Salla's `/products/options/custom-fields` routes (DRR-CNT-1's plan gate) are the dashboard's product-options custom fields; whether they are the `metadata` groups is not stated.
- **BigCommerce's order metafields** are created "using the control panel, an app, or the API" (DRA-CNT-10, DRA-CNT-11), while its catalog overview states that data stored in metafields "does not appear in the storefront or the control panel" (DRR-CNT-9). The two lines speak of different metafields (the order's; the product's), so they are not written as a conflict.
- **States.** Only `MetafieldDefinitionValidationStatus` (DRS-CNT-1 to DRS-CNT-3). No move between them is stated.

## Where the items of other records stay

- The customer's custom fields stay DRF-CUS-30 (Shopify `Customer.metafields`, Salla `custom_fields`, WooCommerce the customer's `meta_data`); the option's linked metafield stays DRF-CAT-34.
- BigCommerce's order-level metafields line (030 L9): its key is cited by DRF-ORD-18 for another phrase of the line ("Retrieve order transactions"), so DRF-CNT-1 cannot cite it, and no field row holds BigCommerce's order metafields.
- The order's custom fields the buyer fills in at checkout are the order's: Zid's order line `custom_fields` (`ProductCustomFieldsSerializer`, pages 019, 028, 039, 062, 067) and Salla's `GET /orders/options` are not written here.
- Staff permissions: DRA-STO-126 (Zid `metafields.view`, `metafields.manage`; Salla `custom_fields_management`, `register_fields_management`). App scopes: DRA-EXT-70 (BigCommerce `store_metafield_write`, `store_metafield_write_all`, `store_metafield_change_owner`). Shopify's definition topics require `read_content`, an app scope (EXT-B's), named in DRE-CNT-1 to DRE-CNT-3's delivery terms.

## Where "not stated" was written, after a search

Searched: the part's extract, [`extract/zid.tsv`](../../extract/zid.tsv) and [`extract/woocommerce.tsv`](../../extract/woocommerce.tsv) for `metafield`, `meta_data` and `custom_field`; the skeletons of all five platforms (no Salla, WooCommerce or BigCommerce rows on it); the 85 statements; BigCommerce's held pages for `metafield`.
- A definition, and the value's link to one: WooCommerce (its custom fields are keys and values only; the product custom fields controller "allows you to view the custom field names", WC-S-0675, has no cite key and its schema reader gives no row: the selection's gap), Zid (name, slug and data type sit beside the value), BigCommerce (namespace, key and permission set on each metafield). Salla's values are empty, so how a value names its field is not stated.
- The value's shape: Salla (DRF-CNT-5). BigCommerce's value is a string in its store metafield example (DRF-CNT-5); its type is not stated (DRF-CNT-17: its guide pages can't be selected and its API reference pages for metafields are not held).
- Who reads or writes: Salla and Zid values (only the permissions, STO's, and Zid's route to create one, DRA-CNT-1); WooCommerce (its REST capabilities are STO's). Who reads through Shopify's Storefront and Customer Account APIs is not named beyond the APIs (DRF-CNT-8).
- Value events: Shopify holds none for values (DRE-CNT-4 to DRE-CNT-6, absent from `WebhookSubscriptionTopic`); WooCommerce's topics have no complete list, so its cells are `not held`.
- Shopify's list of metafield types (`admin-metafield-types`) has no reader (the selection's gap): the types are named only as `Metafield.type` and `MetafieldDefinition.type` (DRF-CNT-6).

## The coordinator's questions

**1. What a custom field holds.**
- Shopify: a definition (DR-CNT-1: `MetafieldDefinition`) for one kind of record (DRF-CNT-2, DRR-CNT-3), with a namespace and key (DRF-CNT-4), a type (DRF-CNT-6), validations (DRR-CNT-5, DRS-CNT-1 to DRS-CNT-3), access per API (DRF-CNT-8) and capabilities (DRT-CNT-2, DRT-CNT-3); standard definitions reserve their namespace and key (DRR-CNT-7). A value (`Metafield`) on an owner (DRF-CNT-1), with its own namespace and key (DRF-CNT-16) and type (DRF-CNT-17), identified by owner, namespace and key (DRR-CNT-2), always stored as a string (DRF-CNT-5, DRR-CNT-4), pointing to its definition if it has one (DRF-CNT-3) and, for reference types, to other records (DRF-CNT-9).
- Salla: a group for one entity (DRF-CNT-2) holding fields, each with an id and a type (DRF-CNT-4, DRF-CNT-6, DRF-CNT-7); a group needs a name and at least one field (DRR-CNT-6). Its values: not stated (empty answers, DRF-CNT-1).
- Zid: on the product, each metafield holds its id, name, slug, data type, display order and value together (DR-CNT-1, DRF-CNT-4 to DRF-CNT-6). A store-level metafields list (`GET hermod.zid.sa/v1/managers/metafields/`, empty in the one answer held) and a dashboard route to create one by type (`catalog/meta-fields/:type/create`, DRA-CNT-1) are held; their shape is not stated.
- WooCommerce: a list of id, key and value on each item (DRF-CNT-1, DRF-CNT-16, DRF-CNT-5); a definition is not held.
- BigCommerce: a value with a namespace and a key (DRF-CNT-16), a string in its store metafield example (DRF-CNT-5), a permission set on each value (DRF-CNT-18), the resource it belongs to (DRF-CNT-1) and the API account that owns it (DRF-CNT-19); its type: not stated (DRF-CNT-17); a definition is not held.

**2. Which records carry custom data.**
- Shopify: the owner types of `MetafieldOwnerType` (DRF-CNT-2), among them the shop, product, variant, collection, customer, company and its locations, order, draft order, location, market, discount, selling plan, transfer, gift card transaction, pages, blogs and articles, and the payment, delivery and validation customizations.
- Salla: groups for an entity, `order` in the one held; values answered for orders and products (DRF-CNT-1, DRF-CNT-2); the customer's are DRF-CUS-30.
- Zid: the product (DRF-CNT-1) and the variant (`ProductVariantObject.metafields`, above); its plan card names "products or orders" (DRR-CNT-1's statement, ZD-S-0963).
- WooCommerce: products, variations and orders (DRF-CNT-1); customers (DRF-CUS-30); the order's lines and refunds also hold `meta_data` (left at their keys).
- BigCommerce: the store, variants, products, categories, brands, carts and locations (DRF-CNT-1); orders (DRA-CNT-10, DRA-CNT-11; and 030 L9, "manage order-level metafields", written in no field row: see the corrections after the whole review); customers and channels in its webhook events (left at their keys); "any object" (DRE-CNT-4).

**3. Who defines, writes and reads.**
- Defines: the merchant, in the admin or dashboard (DRA-CNT-1: Shopify, Salla, Zid). A definition is not held for WooCommerce or BigCommerce.
- Writes and reads values: Shopify, by the definition's Admin API access, as each value's own description states it: the merchant alone under `MERCHANT_READ` and `MERCHANT_READ_WRITE` (DRA-CNT-2); the merchant and other apps under `PUBLIC_READ` and `PUBLIC_READ_WRITE` (DRA-CNT-3); neither under `PRIVATE`, which leaves the definition's own app (DRA-CNT-12); Storefront and Customer Account access are set per definition (DRF-CNT-8). BigCommerce: an order's values are created through the control panel (DRA-CNT-10) or an app or the API (DRA-CNT-11); a carrier service receives product and variant values that meet DRR-CNT-8 (DRA-CNT-4); each value carries a permission set (DRF-CNT-18) and its owning API account (DRF-CNT-19); an app's access to its own or all metafields is a scope, EXT-B's (DRA-EXT-70). Salla, Zid and WooCommerce: not stated, beyond the staff permissions (DRA-STO-126, Salla's and Zid's) of another part.
- Offered on a plan: Salla's product-options custom fields (team, special; "Available on Pro and Special"), whose relation to the custom-field groups is not stated, and Zid's metafields (Growth) (DRR-CNT-1); Zid's store also has a flag (DRT-CNT-1).

**4.** The custom record type is DR-CNT-2's: see its notes.

## Records proposed

None.

## Corrections after review

From the independent review ([`review/cnt-mkt-chn.tsv`](../../review/cnt-mkt-chn.tsv)); each finding's outcome is a row of [`review/cnt-mkt-chn-corrections.tsv`](../../review/cnt-mkt-chn-corrections.tsv).

- **A definition's items apart from a value's.** Shopify keeps the definition and the value as records with their own ids, so each has rows of its own:
  - the key: DRF-CNT-4 is now the definition's (Shopify `MetafieldDefinition.namespace` and `.key`; Salla's group field id; Zid's slug, held on the product's metafield with its value), and DRF-CNT-16 the value's (Shopify `Metafield.namespace` and `.key`; WooCommerce's meta key; BigCommerce's namespace and key, page 008 L50 and L51);
  - the type: DRF-CNT-6 is the definition's (Shopify `MetafieldDefinition.type`, Salla, Zid), and DRF-CNT-17 the value's (Shopify `Metafield.type`);
  - access: DRF-CNT-8 is the definition's, by API (Shopify), and DRF-CNT-18 the permission set on each value (BigCommerce, 066 L91 and 008 L53).
- **BigCommerce's value, at page 008.** Its example states a namespace, a key and a value, a string (L50 to L52): DRF-CNT-16 and DRF-CNT-5. The same response names the resource the value belongs to (`resourceId`, L73), added to DRF-CNT-1, and the API account that owns it (`ownerClientId`, L75), its own row DRF-CNT-19. The type is not stated.
- **Shopify's access values, as each description states it.** DRA-CNT-2 (the merchant) now cites only `MERCHANT_READ` and `MERCHANT_READ_WRITE`, each with its description. `PRIVATE` ("The merchant and other apps have no access.") is its own row, DRA-CNT-12. That row's actor is the definition's own app: *a reading* of "other apps", which the description does not name further. DRA-CNT-3 cites `PUBLIC_READ` and `PUBLIC_READ_WRITE` with their descriptions, which give the merchant the same access.
- **DRA-CNT-2's BigCommerce cell** was a webhook's statement of where a change came from, not an access level. It is now two actor rows, as the order's rows split the same kind of line (DRA-ORD-3, DRA-ORD-4): DRA-CNT-10, the merchant in the control panel, and DRA-CNT-11, an app or the API (088 L598).
- **DRA-CNT-3's BigCommerce cell** (003 L261) states no reading of another definition's values. It is `not held`; BigCommerce's split by owning API account is a scope, DRA-EXT-70.
- **DRR-CNT-1.** Salla's gate (`allowedPlans`, dashboard-edu /49) is on the dashboard's product-options custom fields, whose relation to the custom-field groups is not stated. The rule's text says so.
- **DRT-CNT-2, DRT-CNT-3.** Each is set on one definition (`MetafieldCapabilities`: "Provides the capabilities of a metafield definition."). The closed list has no per-record scope, so `store` stays, and the setting's text names the definition.
- **BigCommerce's order metafields line (030 L9).** The review asks for "manage order-level metafields" in DRF-CNT-1. Its key (030 L9, one line, one sha256) is already in DRF-ORD-18's fields, and the merge refuses one platform key in fields rows of two parts, whatever phrase each cites. It is named here and in the answer to question 2, and BigCommerce's order is held by DRA-CNT-10 and DRA-CNT-11.
- **The answers** to questions 1 to 3 are rewritten above.
- **DRA-CNT-1's pointer** names DRA-STO-126 as Salla's and Zid's: it has no Shopify cell.
- **Found beside the findings, not written:** BigCommerce's order metafield topics (`store/order/metafield/created`, `/updated`, `/deleted`, 088 L598 to L600) are held by no event row. DRE-CNT-4 to DRE-CNT-6 hold its metafield events on any object (L491 to L493).

## Added by the coordinator after the corrections (14 December)

BigCommerce's order metafield topics, which the corrections named as in no event row, are added to BigCommerce's cells of the value events, each at its own line of the webhooks page: `store/order/metafield/created` to DRE-CNT-4 (088 L598), `/updated` to DRE-CNT-5 (L599), `/deleted` to DRE-CNT-6 (L600). DRA-CNT-10 and DRA-CNT-11 cite L598 for who creates an order's value; these rows cite it for the event.

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **BigCommerce's order metafields.** Page 030 L9 states "manage order-level metafields". DRF-ORD-18 cites the same line for "Retrieve order transactions" (the order's transactions), not for metafields, so BigCommerce's order-level custom fields are written in no field row. The cause is the merge's key test: a key is the file, the line and its sha256, so two items on one line cannot both be cited in fields. Who creates an order metafield is held (DRA-CNT-10, DRA-CNT-11, from the webhook statement); the order as an owner of custom fields is not, at BigCommerce. Reported to the coordinator as a tool limit: two items on one line need distinct keys (a character range, for example).

## Shopify's not-held cells read again (part 13 of the not-held reading)

Each row's outcome, steps and note are in [`studies/class-model/domain/review/shopify-not-held-run13.tsv`](../../review/shopify-not-held-run13.tsv); where each row left `not held` was looked for, in [`studies/class-model/domain/review/not-held-reads-part13.tsv`](../../review/not-held-reads-part13.tsv). Every basis and `meanings` below is a reading, for the review.

- **Held as itself:** DRF-CNT-19 (app-owned metafield definitions are created by an app, the owner being the definition's app: `role: shopify, bigcommerce`, `differ`).
- **Not held:** DRA-CNT-4, DRR-CNT-1, DRR-CNT-6, DRR-CNT-8, DRT-CNT-1.
