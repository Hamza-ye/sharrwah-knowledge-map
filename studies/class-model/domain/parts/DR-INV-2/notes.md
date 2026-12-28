# DR-INV-2, the location (branch, warehouse): part INV, first run

## Identifiers used

From [`select/inv.tsv`](../../select/inv.tsv), part INV, for this record:
- Shopify `admin-graphql-schema/2026-10:Location` (1 hop: `LocationAddress`, `DeliveryLocalPickupSettings`, `FulfillmentService`), the deliveries `locations/create`, `locations/update`, `locations/delete`, the topics `locations/activate`, `locations/deactivate` (cited at their `WebhookSubscriptionTopic` values).
- Salla `GET /branches`, `GET /branches/{branch}`, `POST /branches`, `GET /branches/allocation`, `GET /branches/allocation/{Id}`, `POST /branches/allocation/settings`; the answers `GET api.salla.dev/admin/v2/branches` and `.../branches/{id}/`; the topics `store.branch.created`, `.updated`, `.deleted`, `.activated`, `.setDefault`.
- Zid `004-docs.zid.sa` (Create Location), `043-docs.zid.sa` (List Locations); the answers `GET hermod.zid.sa/v1/locations` and `.../v1/locations/settings`.

## cap_ids (a reading)

CM-INV-005 (locations: every row of this record).

## Counts

- Rows: 1 record, 13 fields, 4 states, 6 events, 3 settings, 2 rules (after the review's corrections).
- Class items Shopify alone holds: 3 of 29 (DRS-INV-6, DRS-INV-7, DRE-INV-10).
- Extract rows cited here: 48 of the part's extract rows. Left at their keys: Salla's branch working hours, opening state, preparation time, contacts, branch code, district and region, cash on delivery at the branch (`is_cod_available`, `cod_cost`), `order_while_closed` and the translations variant of `GET /branches/{branch}`; Zid's `is_private`, `fulfillment_priority`, `district`, `street`; Shopify's `addressVerified`, `suggestedAddresses`, `hasUnfulfilledOrders`, `deletable`, `shipsInventory`, metafields; every payload field of the location deliveries.

## Readings, for the review

- **Root types:** Shopify `Location`; Salla `Branch` (its `type` is `branch` or `warehouse`, each value described, cited in the record cell); Zid `InventoryLocation`, the type its operations return. Zid's record cell cites `LocationCreate` ("The details necessary for creating a new inventory location"), since `InventoryLocation` has no description of its own; BigCommerce by its statement `BC-S-0037`. WooCommerce: not held (no location record in its REST controllers or its literal SQL tables).
- **DR-INV-2** `declared meaning: shopify, salla, zid, bigcommerce`, `same`: each describes a place where stock is held (Shopify's Location covers retail stores and warehouses; Salla's branch and warehouse types).
- **DRF-INV-11** `role`: Zid's `type` has no description; Shopify states kinds only in prose, so it holds no field.
- **DRF-INV-12, DRF-INV-13** `declared meaning`, `same`. **DRF-INV-14** `differ`: Salla's default is "for all operations", Zid's "for the store", Shopify's (deprecated) "for shipping inventory".
- **DRF-INV-15, DRF-INV-16** `declared meaning: shopify, salla`, `same`. **DRF-INV-19** `differ`: Shopify's FulfillmentService runs the place; Salla's fulfilment centre maps a branch to a shipping company's hub.
- **DRF-INV-20** `declared meaning: salla; role: zid` (Zid's `linked_users` has no description).
- **DRF-INV-21** cites Salla's `POST /branches request.safety_stock`; the same field in `GET /branches` is the rule's evidence (DRR-INV-2).
- **DRF-INV-22** `role: shopify, salla, zid`, `same` (corrected after review: the connection against the booleans is a difference of shape).
- **DRS-INV-6, DRS-INV-7:** the moves are stated by `Location.deactivatable` and `Location.activatable` ("can be deactivated by calling the LocationDeactivate mutation"; "can be reactivated"). Who calls them: not stated, so `fired_by` is empty.
- **DRE-INV-9** `conflict`: Salla contradicts itself. The partner portal says `store.branch.activated` "is triggered when a store branch has been activated"; the dashboard list labels it activation or deactivation ("تفعيل/تعطيل فرع/مستودع"). Both cited.
- **DRR-INV-4** `market:SA`, `declared meaning: salla, zid`, `same`.

## Question 2 (the run sheet)

**What places hold stock, what a place holds, and what ties it to selling and fulfilling.**
- Places: Shopify's Location (retail stores, warehouses, popups, dropshippers, as its description says), Salla's branch or warehouse (DRF-INV-11), Zid's inventory location (type seen PHYSICAL), BigCommerce's locations (physical or virtual, by its statement). WooCommerce holds no place record.
- A place holds: its kind (DRF-INV-11), whether it is active (DRF-INV-12: Shopify, Salla, Zid, and BigCommerce's enabled flag; DRS-INV-4 to DRS-INV-7), whether it is shown through the storefront (DRF-INV-49: BigCommerce), its address and position (DRF-INV-13; a short national address in Saudi Arabia, DRR-INV-4), whether it is the default (DRF-INV-14), its assigned staff (DRF-INV-20: Salla, Zid), its safety stock (DRF-INV-21: Salla on the branch; BigCommerce per product at a location) and its stock (DRF-INV-22: Shopify's levels, Salla's and Zid's flags).
- Ties to selling and fulfilling: fulfils orders that ship (DRF-INV-15: Shopify, Salla), pickup (DRF-INV-16: Shopify, Salla, Zid), in-person sale (DRF-INV-17: Salla; Shopify through its own POS app, an extension it names), sales channels (DRF-INV-18: Zid), the fulfilment service or centre behind it (DRF-INV-19: Shopify, Salla). BigCommerce's enabled flag also decides whether a location can take orders and pickup methods, have its stock edited through the management APIs, and count toward the storefront's available to sell (DRF-INV-12). How a fulfilment order is assigned to a place, and which place an order's stock is taken from, are DR-ORD-4's (DRF-ORD-502, DRT-ORD-501, DRT-ORD-521, DRT-ORD-522, DRR-ORD-524, DRR-ORD-526); a fulfilment service's place is DRF-ORD-571, DRR-ORD-518, DRR-ORD-529; a market's branches DRF-MKS-7.
- Events: created, updated, deleted (DRE-INV-6 to DRE-INV-8: Shopify, Salla and BigCommerce, whose update includes enabling or disabling a location; absent from Zid's webhooks page), activated (DRE-INV-9), deactivated (DRE-INV-10: Shopify), set as default (DRE-INV-11: Salla). WooCommerce: no event for a place among its cited sources.
- How many places a plan allows is DRR-CFG-10's (configuration).

## Records proposed

- **The branch allocation route** (Salla `AllocatedBranch`, with its own id, rules, priority and action, per shipping company). It decides the place an order is assigned to, so it would be DR-ORD-4's; not written here.

## Corrections after review

From [`review/inv-cus.tsv`](../../review/inv-cus.tsv); the corrections, one per finding, are in [`review/inv-cus-corrections.tsv`](../../review/inv-cus-corrections.tsv). Each was verified at its key first.
- **DRE-INV-6 to DRE-INV-8:** BigCommerce's location topics are added, cited at page 089's own lines (L99, L100, L101). Statement `BC-S-0042` is uncited only because its quote drops the endpoint's link text. BigCommerce is in a `role` group: the topics are described on the page, but the check credits a page line as a description only through an extract row or a statement's cite key, and these lines have neither. Zid's cells are absent from its webhooks page (070 L18-L62: no location, stock or inventory event). DRE-INV-7 carries BigCommerce's term that enabling and disabling are sent under the update.
- **DRF-INV-12:** BigCommerce's enabled flag (066 L30-L33) is added by `role`.
- **DRF-INV-49, new:** BigCommerce's `storefront_visibility` (066 L34).
- **DRF-INV-16:** Zid's `InventoryLocationLegacyAdaptorSerializer.is_pickup_option` ("Indicates whether this location can be used as a customer pickup point.", page 039) joins the declared group.
- **DRF-INV-21:** BigCommerce's safety stock, cited at its definition in the inventory overview (`001-docs.bigcommerce.com` L425, run `20261012T0426Z-q1-bigcommerce-sources-2`), is added by `role`.
  - *A reading:* Salla's branch field ("The inventory threshold or buffer limit set for the product at this branch.") and BigCommerce's per-product safety stock at a location hold the same place.
  - BigCommerce's per-location settings are named again by its `settings_changed` topic (DRE-INV-25, DR-INV-1).
- **DRF-INV-22:**
  - Meanings are `same`. Shopify's connection against Zid's boolean is a difference of shape, now in the shape.
  - Salla's `Branch.is_stock` is added by `role`. Its description, "it checks if the branch is default return true else check manage-products-by-branches feature is activated to store or not", says when the flag is true, not what it means.

## Sweep, 14 December

A sweep for three kinds of gap (absences a complete list shows, statements newly cited, the corrections' leftovers); each input and its outcome is a row of [`review/sweep-b.tsv`](../../review/sweep-b.tsv).

- **Absent from a complete list:** DRF-INV-15, Zid (Create Location's own document holds no shipping flag). The row now varies.
- **Not changed:** WooCommerce's cells in DRF-INV-12, DRF-INV-13, DRF-INV-15, DRF-INV-16 and DRS-INV-5. The WC REST controllers hold no inventory location, but WooCommerce registers wc/v3/pickup-locations outside the list's files (src/Blocks/Shipping/PickupLocationsRestController.php), each with a name, an address and an enabled flag; whether these are this record's places is a reading for the INV run. Zid's DRS-INV-5: its only form is `is_enabled` false, which DRF-INV-12 writes.
- **Regrouped:** DRE-INV-6, BigCommerce joins `declared meaning` (statement BC-S-0042, 089 L99). DRF-INV-16, Shopify to `role` by the check's new rule.
- **How held, the same error:** the Salla cell of DRR-INV-5, DRT-INV-10 and DRT-INV-11 cites dashboard translations only; set to stated on a page.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-POS-001`: held by DRF-INV-17 (Q3 rows POS-01).
