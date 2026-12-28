# DR-CAT-5, the selling plan (part CAT, first run)

## Identifiers used

Shopify `SellingPlanGroup`, `SellingPlan` (admin, hops 1) and the storefront's `SellingPlanGroup` (left at its keys), the deliveries `selling_plan_groups/create|delete`, the topic `selling_plan_groups/update`; Salla the navigation statement for pre-order campaigns; Zid the answer `GET hermod.zid.sa/v1/preorder-campaigns/` (an empty list).

## cap_ids (a reading)

CM-SEL-001 (the selling plan behind subscriptions), CM-SEL-005 (pre-orders).

## Counts

- Rows: 1 record, 6 fields, 3 events, 3 rules, 1 actor.
- Class items Shopify alone holds: 12 (DRF-CAT-44 to DRF-CAT-49, DRE-CAT-22 to DRE-CAT-24, DRR-CAT-28, DRR-CAT-29, DRA-CAT-3).
- Extract rows: 21 cited here; the part leaves 7,112 distinct keys (DR-CAT-1's notes), among them the storefront's selling plan members (evidence for a view, not fields).

## Readings, for the review

- **Root types:** Shopify `SellingPlanGroup` with its `SellingPlan`s; Salla's pre-order campaigns (a list in its dashboard, with a "New campaign" action); Zid's pre-order campaigns (an answer with its own list). `role`, meanings `differ`: Shopify's plan is a selling method of several categories; Salla's and Zid's are campaigns for pre-orders only. Their fields are not held, so no field row joins them.
- **DRR-CAT-28** rests on a delivery: the group "Capture pre-order", "50% deposit, the balance at a set time". A reading that this is how a pre-order plan takes its money; the delivery shows one instance.
- **DRA-CAT-3:** the scope `write_purchase_options` is named, not written as a permission row: that row is EXT-B's.

## The coordinator's questions

**3. Selling models.** Shopify: subscriptions, pre-orders, try before you buy, and other models by request (DRF-CAT-45, DRR-CAT-29), each plan with billing, delivery, pricing and inventory policies (DRF-CAT-47 to DRF-CAT-49), applied to products and variants (DRF-CAT-46; DRF-CAT-13 on the product); a product can require a plan (DRR-CAT-17). Salla and Zid: pre-order campaigns (the record's cells); Salla offers them on its pro and special plans (DRR-CAT-30). What a pre-order adds to the order is not answered by these rows.

**Pre-orders on BigCommerce.** Its product holds pre-order fields, "Pre-order: Is Preorder Only, Preorder Message", among the fields whose change fires `store/product/updated` (088 L1020 to L1022). They are stated on a page and written in no row: they are the product's fields, and no field schema of BigCommerce's product is held (DR-CAT-1's notes).

**"Not stated":** the fields of Salla's and Zid's pre-order campaigns; a selling plan on WooCommerce's core and on BigCommerce, beyond BigCommerce's pre-order fields on the product.

## Records proposed

None.

## Corrections after review

From the independent review ([`review/cat.tsv`](../../review/cat.tsv)); each finding's outcome is in [`review/cat-corrections.tsv`](../../review/cat-corrections.tsv).

- **BigCommerce's pre-order fields** are named above, at `sharrwah-knowledge-map@7b7cc6cf86694e37ea917bc175c2eaf123456eb4:evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/``088-docs.bigcommerce.com/text.txt L1020-L1022`. No row changes.
