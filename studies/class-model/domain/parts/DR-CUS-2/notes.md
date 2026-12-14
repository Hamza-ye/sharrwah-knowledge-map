# DR-CUS-2 the customer group or segment

A grouping: a group whose members are added and a segment defined by a query stay apart, joined only on a basis. Each platform's record keeps its own cell; the record row's basis is `role` for all holders, with `meanings` differ.

## Identifiers used

From `select/cus.tsv`, part `CUS`, the rows whose named_in begins with DR-CUS-2:
- Shopify: admin `Segment`, `CustomerSegmentMember`; the topics customer.joined_segment, customer.left_segment, segments/create, segments/update, segments/delete, customer_groups/create, customer_groups/update, customer_groups/delete.
- Salla: `GET /customers/groups`, `POST /customers/groups`, `PUT /customers/groups/{group}`, `POST /customers/groups/add_customers`, `POST /customers/groups/default`; the answers `GET api.salla.dev/admin/v2/customers/groups` and `.../customers/groups/{id}/`.
- Zid: pages 005 (Add Customer Tag) and 037 (List Customer Tags); the answers `GET hermod.zid.sa/v1/managers/store/customer-tags` and `.../groups/`.
- BigCommerce: the page Customer Segmentation.

Beyond the selection, from Salla's skeleton: `DELETE /customers/groups/{group}` (DRR-CUS-13).

## cap_ids (a reading)

CM-CUS-002 only. Bulk actions on customers (CM-CUS-003) act on DR-CUS-1 (DRA-CUS-4).

## Root types (a reading)

Shopify `Segment` ("A group of customers that meet specific criteria defined through ShopifyQL query"); Salla `CustomerGroup` of `GET /customers/groups`; Zid the groups answer's `customer_groups` (an empty array, so its members' shape is not held); BigCommerce the shopper profile and segment of the Customer Segmentation page. Shopify's topics customer_groups/* name a different thing: "Occurs whenever a customer saved search is created." (DRE-CUS-17); no type of it is selected. Zid's customer tags (DRF-CUS-27 on the customer, DRF-CUS-39 the store's list) are labels on customers, held apart from Zid's groups.

## Readings

- Basis `role`: the record (each platform's own record, joined only by its place: a set of customers the store targets); DRF-CUS-35 (Salla's "Customer IDs." repeats its name; Zid's is a route).
- `meanings` same: DRF-CUS-33 (a name, Shopify and Salla); DRR-CUS-13 (Salla removes a deleted group's members from that group only; BigCommerce keeps the shopper profiles when a segment is deleted).
- `meanings` differ: the record; DRF-CUS-34 (Shopify's ShopifyQL query against Salla's typed conditions); DRF-CUS-35 (Shopify's members are the customers the query matches; Salla's are added by hand or by conditions; BigCommerce's are added by hand, "Membership is managed from the segment side:"); DRR-CUS-10; DRR-CUS-15 (each platform's plans differ).
- `meanings` conflict: DRR-CUS-11. Salla's `POST /customers/groups` note lists the condition types `"total_sales"`, `"total_orders"`, `"store_rating"`, `"doesnt_have_orders"`; a group in the customer-groups journey's answer holds the type `latest_purchase`, which the note does not list. Both are cited; the row is disputed within Salla.

## Where I looked before writing `not held`

The part's extract and each platform's skeleton, under group, segment, tag, saved search, member, condition. WooCommerce's core holds no group or segment in the extract or skeleton; its cells are `not held`. Zid's groups answer is an empty array, and Zid's 005 and 037 pages describe the customer, not a tag or group: "Add Customer Tag ... This endpoint add a new customer to the store's customer list." and "List Customer Tags ... This endpoint retrieves the details of a certain customer using the Customer's ID.", with the customer's schema in both. A Zid tag's and group's fields are therefore not stated.

## Shopify alone

4 of this record's class items are held by Shopify alone: DRE-CUS-16, DRE-CUS-17, DRE-CUS-18, DRX-CUS-6.

## Extract rows left at their keys

All rows of the part's extract are counted in DR-CUS-1's notes (148 cited, 3,714 at their keys). Of this record's types, left: Shopify's `Segment.id`, `creationDate`, `lastEditDate` and `CustomerSegmentMember`'s members (they repeat the customer's fields: DR-CUS-1); Salla's `CustomerGroupFeatures` (the same two lists as DRF-CUS-37), the condition's `min_value` and `max_value`, `icon` and `customers_count`; Zid's tag pages' customer schemas.

## Records proposed

- BigCommerce's shopper profile ("A shopper profile links a registered customer to the segmentation system through its `customer_id`."), a resource of its own with create and delete, held here inside DRF-CUS-35 only.

## Answers to the run sheet's question 3: grouping and its rules

- **Two kinds.** A segment defined by a query (Shopify, DRF-CUS-34: "A precise definition of the segment. The definition is composed of a combination of conditions on facts about customers."); a group whose members are added, by hand or by conditions (Salla, DRF-CUS-34, DRF-CUS-35, DRF-CUS-36); a segment whose members are added by hand (BigCommerce, DRF-CUS-35). Zid holds groups and tags (the record, DRF-CUS-39) with no fields stated. WooCommerce's core holds none.
- **Rules.** How members join (DRR-CUS-10); Salla's condition types, disputed (DRR-CUS-11); Salla adds every new customer to the default group and lets only its payment and shipping methods change (DRR-CUS-12); a deleted group or segment keeps its customers (DRR-CUS-13); BigCommerce's unique names and limit of 1,000 segments (DRR-CUS-14); the plans (DRR-CUS-15).
- **What a group carries.** Salla's group offers its own payment and shipping methods (DRF-CUS-37) and has a status, active or draft (DRF-CUS-38, DRS-CUS-13, DRS-CUS-14).
- **Events.** Shopify only: segments created, updated, deleted (DRE-CUS-16), saved searches (DRE-CUS-17), a customer joining or leaving a segment (DRE-CUS-18), and the workflow triggers on them, which do not start for existing members (DRX-CUS-6). Salla's and Zid's event lists hold no group event.
- On the customer: Salla's group ids (DRF-CUS-28), Shopify's and Zid's tags (DRF-CUS-27), Shopify's computed RFM group (DRF-CUS-29).
