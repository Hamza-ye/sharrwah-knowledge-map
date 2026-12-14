# DR-INV-2, the location (branch, warehouse): part INV, first run

## Identifiers used

From `select/inv.tsv`, part INV, for this record:
- Shopify `admin-graphql-schema/2026-10:Location` (1 hop: `LocationAddress`, `DeliveryLocalPickupSettings`, `FulfillmentService`), the deliveries `locations/create`, `locations/update`, `locations/delete`, the topics `locations/activate`, `locations/deactivate` (cited at their `WebhookSubscriptionTopic` values).
- Salla `GET /branches`, `GET /branches/{branch}`, `POST /branches`, `GET /branches/allocation`, `GET /branches/allocation/{Id}`, `POST /branches/allocation/settings`; the answers `GET api.salla.dev/admin/v2/branches` and `.../branches/{id}/`; the topics `store.branch.created`, `.updated`, `.deleted`, `.activated`, `.setDefault`.
- Zid `004-docs.zid.sa` (Create Location), `043-docs.zid.sa` (List Locations); the answers `GET hermod.zid.sa/v1/locations` and `.../v1/locations/settings`.

## cap_ids (a reading)

CM-INV-005 (locations: every row of this record).

## Counts

- Rows: 1 record, 12 fields, 4 states, 6 events, 3 settings, 2 rules.
- Class items Shopify alone holds: 3 of 28 (DRS-INV-6, DRS-INV-7, DRE-INV-10).
- Extract rows cited here: 48 of the part's extract rows. Left at their keys: Salla's branch working hours, opening state, preparation time, contacts, branch code, district and region, cash on delivery at the branch (`is_cod_available`, `cod_cost`), `order_while_closed`, `is_stock` and the translations variant of `GET /branches/{branch}`; Zid's `is_private`, `fulfillment_priority`, `district`, `street`; Shopify's `addressVerified`, `suggestedAddresses`, `hasUnfulfilledOrders`, `deletable`, `shipsInventory`, metafields; every payload field of the location deliveries.

## Readings, for the review

- **Root types:** Shopify `Location`; Salla `Branch` (its `type` is `branch` or `warehouse`, each value described, cited in the record cell); Zid `InventoryLocation`, the type its operations return. Zid's record cell cites `LocationCreate` ("The details necessary for creating a new inventory location"), since `InventoryLocation` has no description of its own; BigCommerce by its statement `BC-S-0037`. WooCommerce: not held (no location record in its REST controllers or its literal SQL tables).
- **DR-INV-2** `declared meaning: shopify, salla, zid, bigcommerce`, `same`: each describes a place where stock is held (Shopify's Location covers retail stores and warehouses; Salla's branch and warehouse types).
- **DRF-INV-11** `role`: Zid's `type` has no description; Shopify states kinds only in prose, so it holds no field.
- **DRF-INV-12, DRF-INV-13** `declared meaning`, `same`. **DRF-INV-14** `differ`: Salla's default is "for all operations", Zid's "for the store", Shopify's (deprecated) "for shipping inventory".
- **DRF-INV-15, DRF-INV-16** `declared meaning: shopify, salla`, `same`. **DRF-INV-19** `differ`: Shopify's FulfillmentService runs the place; Salla's fulfilment centre maps a branch to a shipping company's hub.
- **DRF-INV-20** `declared meaning: salla; role: zid` (Zid's `linked_users` has no description).
- **DRF-INV-21** cites Salla's `POST /branches request.safety_stock`; the same field in `GET /branches` is the rule's evidence (DRR-INV-2).
- **DRF-INV-22** `role`, `differ`: Shopify's connection of levels against Zid's boolean.
- **DRS-INV-6, DRS-INV-7:** the moves are stated by `Location.deactivatable` and `Location.activatable` ("can be deactivated by calling the LocationDeactivate mutation"; "can be reactivated"). Who calls them: not stated, so `fired_by` is empty.
- **DRE-INV-9** `conflict`: Salla contradicts itself. The partner portal says `store.branch.activated` "is triggered when a store branch has been activated"; the dashboard list labels it activation or deactivation ("تفعيل/تعطيل فرع/مستودع"). Both cited.
- **DRR-INV-4** `market:SA`, `declared meaning: salla, zid`, `same`.

## Question 2 (the run sheet)

**What places hold stock, what a place holds, and what ties it to selling and fulfilling.**
- Places: Shopify's Location (retail stores, warehouses, popups, dropshippers, as its description says), Salla's branch or warehouse (DRF-INV-11), Zid's inventory location (type seen PHYSICAL), BigCommerce's locations (physical or virtual, by its statement). WooCommerce holds no place record.
- A place holds: its kind (DRF-INV-11), whether it is active (DRF-INV-12, DRS-INV-4 to DRS-INV-7), its address and position (DRF-INV-13; a short national address in Saudi Arabia, DRR-INV-4), whether it is the default (DRF-INV-14), its assigned staff (DRF-INV-20: Salla, Zid), its safety stock (DRF-INV-21: Salla) and its stock (DRF-INV-22).
- Ties to selling and fulfilling: fulfils orders that ship (DRF-INV-15: Shopify, Salla), pickup (DRF-INV-16: Shopify, Salla), in-person sale (DRF-INV-17: Salla), sales channels (DRF-INV-18: Zid), the fulfilment service or centre behind it (DRF-INV-19: Shopify, Salla). How a fulfilment order is assigned to a place, and which place an order's stock is taken from, are DR-ORD-4's (DRF-ORD-502, DRT-ORD-501, DRT-ORD-521, DRT-ORD-522, DRR-ORD-524, DRR-ORD-526); a fulfilment service's place is DRF-ORD-571, DRR-ORD-518, DRR-ORD-529; a market's branches DRF-MKS-7.
- Events: created, updated, deleted (DRE-INV-6 to DRE-INV-8, Shopify and Salla, established), activated (DRE-INV-9), deactivated (DRE-INV-10: Shopify), set as default (DRE-INV-11: Salla). Zid, WooCommerce and BigCommerce: no event for a place among their cited sources (BigCommerce's `store/inventory/location/created` statement, `BC-S-0042`, has no cite key).
- How many places a plan allows is DRR-CFG-10's (configuration).

## Records proposed

- **The branch allocation route** (Salla `AllocatedBranch`, with its own id, rules, priority and action, per shipping company). It decides the place an order is assigned to, so it would be DR-ORD-4's; not written here.
