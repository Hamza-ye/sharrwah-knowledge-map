# DR-CNT-2, the custom record type and its entries (part CNT, run sheet [`DR-run-cnt.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cnt.md))

A grouping: each platform's records stay apart. Only Shopify's held evidence shows one; Salla, Zid and BigCommerce are not held, WooCommerce absent from its REST controllers. Rows: DR-CNT-2 (record), DRF-CNT-10 to DRF-CNT-15, DRS-CNT-4, DRS-CNT-5, DRE-CNT-7 to DRE-CNT-9, DRX-CNT-1 to DRX-CNT-3, DRT-CNT-4 to DRT-CNT-7, DRR-CNT-10 to DRR-CNT-14, DRA-CNT-5 to DRA-CNT-9. Ids run across the CNT hub with DR-CNT-1's.

## Identifiers used

- Shopify: `MetaobjectDefinition`, `Metaobject`, `MetaobjectField`, `MetaobjectFieldDefinition`, `MetaobjectAccess`, `MetaobjectCapabilities`, `MetaobjectCapabilityData`, `MetaobjectStatus`; `MetaobjectAdminAccess` and its values, read at their key in the admin schema as the target of `MetaobjectAccess.admin`; the topics `metaobjects/create`, `/update`, `/delete` (`cli-webhook-topics`); the statements on Flow (SH-E-c53d0e01, SH-E-b2b8bcbc), checkout functions (SH-E-e4bdf1f4), the theme setting (SH-E-dd7c53de), the content section's entitlement (SH-S-5120) and app-owned types (SH-S-6237).
- For the absences: Salla's `portal-webhook-events` (its `docs-operations` holds none of Salla's custom data, so it is not cited for the record: Corrections after review); Zid's webhooks page (070, `Merchant Events`); WooCommerce's REST controllers (cited at `WC_REST_Orders_Controller::get_item_schema`).

## cap_ids (a reading)

`CM-CNT-002`.

## Counts

- Class items Shopify alone holds: all of this record's 28 item rows (DRF-CNT-10 to DRF-CNT-15, DRS-CNT-4, DRS-CNT-5, DRE-CNT-7 to DRE-CNT-9, DRX-CNT-1 to DRX-CNT-3, DRT-CNT-4 to DRT-CNT-7, DRR-CNT-10 to DRR-CNT-14, DRA-CNT-5 to DRA-CNT-9), and the record itself.
- Extract rows: counted with DR-CNT-1's (258 in the part, 77 cited, 181 left). Left here: `Metaobject.displayName`, `thumbnailField`, `field`, `values`, `createdAt`, `updatedAt`, `createdBy`, `staffMember` (deprecated), `capabilities` and `MetaobjectCapabilityDataOnlineStore.templateSuffix`; `MetaobjectDefinition.name`, `description`, `displayNameKey`, `hasThumbnailField`, `metaobjects`, `metaobjectsCount`, `standardTemplate`, `createdAt`, `updatedAt`; `MetaobjectField.type`, `reference`, `references`, `thumbnail`; `MetaobjectFieldDefinition.name`, `description`, `capabilities` and its `adminFilterable`; the capability objects' `enabled` and `data` members.

## Readings, for the review

- **Root types.** Shopify's `MetaobjectDefinition` is the type (its fields, access and capabilities) and `Metaobject` the entry (its fields and values, handle, status, who created it). The two are joined by `Metaobject.definition` (DRF-CNT-10). Custom fields reach entries through reference metafields (`Metaobject.referencedBy`, DRF-CNT-14; DRF-CNT-9 on the value's side).
- **One holder** throughout: no `meanings` or `basis` is written.
- **The entry's status** (DRS-CNT-4, DRS-CNT-5) is held on `MetaobjectCapabilityDataPublishable.status`, the publishable capability's data, and the type's `publishable` capability is a setting (DRT-CNT-4). No move between draft and active is stated.
- **Settings.** The type's four capabilities (DRT-CNT-4 to DRT-CNT-7) are set on each type (`MetaobjectCapabilities`: "Provides the capabilities of a metaobject definition."); the closed list has no per-record scope, so `store` is written, and each setting's text names the type.
- **Who.** The owning app's full access is `MetaobjectAdminAccess`'s own description, and under `PRIVATE` (deprecated) the merchant and other apps have none (DRA-CNT-5); the merchant's and other apps' access are its other values, each as its description states it (DRA-CNT-6, DRA-CNT-7); the staff member or app that created a type or an entry is recorded on it (DRA-CNT-8, DRA-CNT-9). DRR-CNT-11 holds the statement that app-owned types need no access scopes.
- **The extension points** (DRX-CNT-1 to DRX-CNT-3) rest on editions and changelog entries and on Flow's trigger list, read whole; their authority is not stated.

## Where the items of other records stay

- Staff permissions: DRA-STO-127 (Shopify's six metaobject permissions; the routes' eligibility, SH-E-c4cf7e7c and SH-S-5121, and SH-I-0946 restate them). App scopes: DRA-EXT-71 (`read_metaobject_definitions`, `write_metaobject_definitions`, `read_metaobjects`, `write_metaobjects`); the statements SH-S-6056, SH-S-6236 and the topics' scope (`read_metaobjects`, in DRE-CNT-7 to DRE-CNT-9's delivery terms) are theirs.
- The value's reference to an entry is DR-CNT-1's DRF-CNT-9; the rule that a value is stored as a string covers `MetaobjectField.value` too (DRR-CNT-4).

## Where "not stated" was written, after a search

Searched: Salla's `docs-operations` text for `metaobject`, `custom object`, `custom_object`, `custom record`, `custom entit` (none; `custom_field` appears only as the customer's `custom_fields` and the product example's `has_custom_fields`); its partners-portal events for `meta`; Zid's webhooks page for `meta` and `custom` (only the customer events); WooCommerce's REST controllers and the `src/` controllers for `metaobject` and `custom object` (none: the product custom fields controller answers meta key names, DR-CNT-1); BigCommerce's held pages (metafields only).
- Zid and BigCommerce: no list ruled complete for the platform names their records (Zid's OpenAPI set is complete per file only; BigCommerce's lists are one store's), so their cells are `not held`, not `absent`.
- Who may read entries through the Storefront and Customer Account APIs is named only by the API (DRF-CNT-15).
- The authority of the Flow, function and theme points (DRX-CNT-1 to DRX-CNT-3).

## The coordinator's questions

**4. A custom record type.**
- Shopify (DR-CNT-2): a type with its own id, a type name (DRF-CNT-10), a list of field definitions, each with a key, a type, whether it is required and validations (DRF-CNT-11, DRR-CNT-13, DRR-CNT-14), access per API (DRF-CNT-15) and four capabilities (DRT-CNT-4 to DRT-CNT-7). Each entry belongs to one type (DRF-CNT-10), holds its fields and values (DRF-CNT-12), a unique handle (DRF-CNT-13, DRR-CNT-12), a draft or active status where the type is publishable (DRS-CNT-4, DRS-CNT-5), who created it (DRA-CNT-8, DRA-CNT-9), and the custom fields that point to it (DRF-CNT-14). Created, updated and deleted entries are events (DRE-CNT-7 to DRE-CNT-9); Flow, checkout functions and theme sections read entries (DRX-CNT-1 to DRX-CNT-3). The content section is gated by an entitlement (DRR-CNT-10).
- Salla: not held (DR-CNT-2): its Merchant API list holds none of its custom data, so it can't show the record absent; no entry event is in its partners-portal events (DRE-CNT-7 to DRE-CNT-9).
- WooCommerce: absent from its REST controllers (DR-CNT-2).
- Zid: no record held (`not held`); no entry event on its webhooks page (DRE-CNT-7 to DRE-CNT-9).
- BigCommerce: not held.

**1 to 3** are DR-CNT-1's: see its notes. For this record: types and entries are defined and written by staff or apps (DRA-CNT-8, DRA-CNT-9), and read or written as the type's Admin API access sets: the merchant alone under `MERCHANT_READ` and `MERCHANT_READ_WRITE` (DRA-CNT-6), the merchant and other apps under `PUBLIC_READ` (deprecated) and `PUBLIC_READ_WRITE` (DRA-CNT-7); the owning app always fully, and under `PRIVATE` (deprecated) alone (DRA-CNT-5).

## Records proposed

None.

## Corrections after review

From the independent review ([`review/cnt-mkt-chn.tsv`](../../review/cnt-mkt-chn.tsv)); each finding's outcome is a row of [`review/cnt-mkt-chn-corrections.tsv`](../../review/cnt-mkt-chn-corrections.tsv).

- **DR-CNT-2, Salla: `not held`, not absent.** Salla's `docs-operations` (285 operations) has no `/metadata` path: the custom-field groups are held only as the dashboard's answers (DR-CNT-1). A list that holds none of a platform's custom data can't show its custom record type absent. The cell is `- | not held`; `closes_by` stays `capture`.
- **DRA-CNT-6.** `MetaobjectAdminAccess.PRIVATE` is "The merchant and other apps have no access." It no longer stands in the merchant's cell; it is in DRA-CNT-5, beside the owning app's full access. The cells now quote each value's own description.
- **DRT-CNT-4 to DRT-CNT-7.** Each setting's text names the type it is set on.
- **The answer** to question 4 and the record's opening line say what is held: only Shopify's held evidence shows a custom record type; Salla, Zid and BigCommerce are not held; WooCommerce is absent from its REST controllers.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-SFR-001`: held by DRX-CNT-3 (Q3 rows SFR-01).
- `CM-CNT-007`: held by DRT-CNT-6 (Q3 rows CNT-03).
- `CM-AUT-001`: held by DRX-CNT-1 (Q3 rows AUT-01).
