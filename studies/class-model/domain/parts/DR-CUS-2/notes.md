# DR-CUS-2 the customer group or segment

A grouping: a group whose members are added and a segment defined by a query stay apart, joined only on a basis. Each platform's record keeps its own cell; the record row's basis is `role` for all holders, with `meanings` differ.

## Identifiers used

From [`select/cus.tsv`](../../select/cus.tsv), part `CUS`, the rows whose named_in begins with DR-CUS-2:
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
- `meanings` same, after review: DRF-CUS-34 (both descriptions state conditions that decide who belongs: Shopify's "composed of a combination of conditions on facts about customers", Salla's "conditions to consider when automatically assigning customers to a group"; a query string against a list of conditions is shape).
- `meanings` differ: the record; DRF-CUS-35 (Shopify's members are the customers the query matches; Salla's are added through its add-customers operation or by conditions; BigCommerce's are added through the segment's endpoints, "Membership is managed from the segment side:"); DRR-CUS-10; DRR-CUS-15 (each platform's plans differ).
- No `conflict`, after review: DRR-CUS-11 holds the four condition types Salla's `POST /customers/groups` note lists (`"total_sales"`, `"total_orders"`, `"store_rating"`, `"doesnt_have_orders"`), and DRR-CUS-17 the type `latest_purchase` that a group in the customer-groups journey's answer holds. The note bounds what the create operation takes; the answer is another surface, seen in one store. They are two holdings of Salla, not one source contradicting another.

## Where I looked before writing `not held`

The part's extract and each platform's skeleton, under group, segment, tag, saved search, member, condition. WooCommerce's core holds no group or segment in the extract or skeleton; its cells are `not held`. Zid's groups answer is an empty array, and Zid's 005 and 037 pages describe the customer, not a tag or group: "Add Customer Tag ... This endpoint add a new customer to the store's customer list." and "List Customer Tags ... This endpoint retrieves the details of a certain customer using the Customer's ID.", with the customer's schema in both. A Zid tag's and group's fields are therefore not stated.

## Shopify alone

4 of this record's class items are held by Shopify alone: DRE-CUS-16, DRE-CUS-17, DRE-CUS-18, DRX-CUS-6.

## Extract rows left at their keys

All rows of the part's extract are counted in DR-CUS-1's notes (148 cited, 3,714 at their keys). Of this record's types, left: Shopify's `Segment.id`, `creationDate`, `lastEditDate` and `CustomerSegmentMember`'s members (they repeat the customer's fields: DR-CUS-1); Salla's `CustomerGroupFeatures` (the same two lists as DRF-CUS-37), the condition's `min_value` and `max_value`, `icon` and `customers_count`; Zid's tag pages' customer schemas.

## Records proposed

- BigCommerce's shopper profile ("A shopper profile links a registered customer to the segmentation system through its `customer_id`."), a resource of its own with create and delete, held here inside DRF-CUS-35 only.

## Answers to the run sheet's question 3: grouping and its rules

- **Two kinds.** A segment defined by a query (Shopify, DRF-CUS-34: "A precise definition of the segment. The definition is composed of a combination of conditions on facts about customers."); a group whose members are added, by hand or by conditions (Salla, DRF-CUS-34, DRF-CUS-35, DRF-CUS-36); a segment whose members are added explicitly, through the segment's endpoints, up to 50 shopper profiles a request (BigCommerce, DRF-CUS-35). Zid holds groups and tags (the record, DRF-CUS-39) with no fields stated. WooCommerce's core holds none.
- **Rules.** How members join (DRR-CUS-10); Salla's condition types, as its create operation lists them, and Shopify's segment filters (DRR-CUS-11), and one more seen in a group of one store (DRR-CUS-17); Salla adds every new customer to the default group and lets only its payment and shipping methods change (DRR-CUS-12); a deleted group or segment keeps its customers (DRR-CUS-13); BigCommerce's unique names and limit of 1,000 segments, and Shopify's unique names (DRR-CUS-14); the plans (DRR-CUS-15).
- **What a group carries.** Salla's group offers its own payment and shipping methods (DRF-CUS-37) and has a status, active in one store's answer (DRF-CUS-38, DRS-CUS-13); a draft state of a group is not stated (only a feature name, `customer-groups-draft-status`, is held).
- **Events.** Shopify only: segments created, updated, deleted (DRE-CUS-16), saved searches (DRE-CUS-17), a customer joining or leaving a segment (DRE-CUS-18), and the workflow triggers on them, which do not start for existing members (DRX-CUS-6). Salla's and Zid's event lists hold no group event.
- On the customer: Salla's group ids (DRF-CUS-28), Shopify's and Zid's tags (DRF-CUS-27), Shopify's computed RFM group (DRF-CUS-29).
- **How many groups a customer is in.** Salla: "A list of group IDs that the customer belongs to." (DRF-CUS-28); BigCommerce: "A shopper profile represents a registered customer that you can add to one or more segments." (page 025, sharrwah-knowledge-map@7b7cc6cf [`evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/025-docs.bigcommerce.com/raw.txt`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/bd8aad363fd9c39cd0c33d79564b3049a98fe5e9/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/025-docs.bigcommerce.com/raw.txt#L11) L11). Shopify, Zid: not stated.

## Corrections after review

From [`review/inv-cus.tsv`](../../review/inv-cus.tsv); the corrections, one per finding, are in [`review/inv-cus-corrections.tsv`](../../review/inv-cus-corrections.tsv). Each was verified at its key first.
- **DRF-CUS-34:** meanings were read from the two descriptions, not from shape: `same`. The row is established on Shopify and Salla.
- **DRF-CUS-35, DRR-CUS-10:**
  - BigCommerce's members are added explicitly, through the segment's endpoints ("Add shopper profiles to a segment, up to 50 per request", 025 raw.txt L43), not "by hand".
  - The shape carries the cardinality the sources state: a BigCommerce shopper profile in one or more segments (025 L11), and a Salla customer's list of group ids (DRF-CUS-28).
- **DRR-CUS-11, DRR-CUS-17:** see the readings above. The answer's item is `seen in an instance`, in a row of its own.
- **DRR-CUS-13 (not changed):** the review asks that BigCommerce's sentence be cited at 025 raw.txt L20 (sharrwah-knowledge-map@7b7cc6cf, sha256:3fc6f5749e01ca3ac13d2caecf6869e4fa6064095b1ff8c88a11b170de99c9bc), where it is. The row's BigCommerce key stays the Segments section heading (L13-L15). That key is the item through which BigCommerce sits in the row's `declared meaning` group, and the check credits a page sentence as a description only through an extract row or a statement's cite key; L20 has neither. Citing L20 in the row would move BigCommerce to `role` and lower DRR-CUS-13's computed status from established. The rule's quotation of L20 is checked verbatim against page 025.
- **DRR-CUS-14:** cited at the lines that hold its two sentences, 025 raw.txt L24 and L28.
- **The group's draft state row, removed** (its id is in [`review/inv-cus-corrections.tsv`](../../review/inv-cus-corrections.tsv)): the state rested on one feature's name (`customer-groups-draft-status`, observed-sa@145f1378 [`structures/salla/dashboard-features/merchant@en/items.jsonl`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-features/merchant@en/items.jsonl) /215). No field, enum or statement names the state.

## Sweep, 14 December

A sweep for three kinds of gap (absences a complete list shows, statements newly cited, the corrections' leftovers); each input and its outcome is a row of [`review/sweep-b.tsv`](../../review/sweep-b.tsv).

- **Absent from a complete list:** DRF-CUS-33 and DRF-CUS-34, WooCommerce (no customer group or segment in the WC REST controllers). Both now vary.
- **Regrouped by the check's new rule:** Shopify to `role` in DRF-CUS-33 and DRF-CUS-35.
- **New row:** DRA-CUS-7, an app reads and changes BigCommerce's segments under the Customers scope (025 L51); the scope's own row is EXT-B's.

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **DRR-CUS-13:** WooCommerce's cell is `customer group | absent from a complete list at its commit`, at WC_REST_Customers_Controller's schema (L48), as in DRF-CUS-33 and DRF-CUS-34 of this record. The row computes varies.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-AUT-001`: held by DRX-CUS-6 (Q3 rows AUT-01).
