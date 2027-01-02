# Review of `cat`: DR-CAT-1 to DR-CAT-7 (independent review)

The rows reviewed are the seven part folders [`parts/DR-CAT-1`](../parts/DR-CAT-1) to [`parts/DR-CAT-7`](../parts/DR-CAT-7) at HEAD [`e082600c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/e082600cbe7251165420cb56cd383e108119b314). The merged files ([`d3f75d77`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/d3f75d7733876429ec75fa2945dc2e54a829c845)) hold none of them. [`python3 -I method/check_domain.py --part`](../../../../method/check_domain.py) passes on all seven (0 problems). Its one note is that DR-CAT-4 and DR-CAT-7 both cite WooCommerce's categories schema key, L99. I took each row's status from `domain_merge.compute_status()` with [`roles.tsv`](../roles.tsv). The findings are in [`cat.tsv`](cat.tsv), one row per finding.

## What I checked, and how much

The seven folders hold 154 item rows: 7 records, 61 fields, 18 states, 34 events, 6 settings, 35 rules and 3 actors. They also hold 3 qualities and 7 empty reference files. I read every row, its evidence and its folder's `notes.md`.

1. **Joins, without sampling: 72 rows.** These are the 71 rows with two or more holders (28 established, 14 varies, 1 disputed, 9 inferred, 19 open), plus DRR-CAT-19, the disputed row with one holder. For each holder I read the description at its key, from the extract row or from the source.
   - 22 findings on 21 rows. 13 of the findings name a holder the row leaves `not held`, or a description the row leaves unused.
   - Joins resting on names alone: DRF-CAT-10 (the word "taxonomy") and DRR-CAT-35 (the flag names "brands" and "products.brands").
2. **Absences: none to check.** No cell in the seven folders is `absent from a complete list at its commit`.
3. **A sample of the rest: 24 of the 120 inferred and open rows.** 4 of the 24 have a finding.
   - Three of them are also join rows, and [`cat.tsv`](cat.tsv) lists them under check 1: DRE-CAT-7, DRF-CAT-10 and DR-CAT-7.
   - The fourth, DRR-CAT-11, misses a second Salla bound on images.
4. **Answers.** I read every answer in the seven `notes.md` files and tested each "not stated" against the extracts, the statements and the sources the rows already cite.
5. **Steering.** I searched the rows and notes for words that frame a choice, or that lean one way. Nothing was found. "Premium extension" (DRR-CAT-34) and "sole discretion" (DRA-CAT-1) are the platforms' own words.
6. **Missed evidence.** I searched the extracts, [`matrix.tsv`](../matrix.tsv), [`select/cat-CAT-misses.tsv`](../select/cat-CAT-misses.tsv), the BigCommerce pages the run already cites (010 and 088), Shopify's schema `Mutation` type and its dev-access lines, and the WooCommerce release's [`src/Enums`](https://github.com/woocommerce/woocommerce/tree/11.2.1/plugins/woocommerce/src/Enums). Before writing an item as missed, I grepped the part folders of every hub (CFG, INV, CUS, STO, EXT and the rest). Items another hub holds are not counted as missed here: DRA-STO-48 to DRA-STO-57, DRA-EXT-28, DRA-EXT-29 and DRA-EXT-57.

## The seed

`random.seed(20261214)`, then `random.sample()` of 24 ids from the 120 inferred and open ids, sorted by prefix, hub and number.

The sample: DR-CAT-7, DRA-CAT-1, DRE-CAT-12, DRE-CAT-13, DRE-CAT-21, DRE-CAT-30, DRE-CAT-4, DRE-CAT-7, DRE-CAT-8, DRE-CAT-9, DRF-CAT-10, DRF-CAT-12, DRF-CAT-19, DRF-CAT-59, DRR-CAT-11, DRR-CAT-16, DRR-CAT-22, DRR-CAT-28, DRR-CAT-3, DRS-CAT-11, DRS-CAT-17, DRS-CAT-4, DRS-CAT-8, DRT-CAT-1.

## Counts per check

| check | wrong | unsupported | missing | total |
| --- | --- | --- | --- | --- |
| basis | 2 | 4 | 0 | 6 |
| meanings | 3 | 0 | 0 | 3 |
| absent | 0 | 0 | 0 | 0 |
| held | 9 | 0 | 2 | 11 |
| value | 2 | 4 | 0 | 6 |
| answer | 7 | 1 | 0 | 8 |
| steering | 0 | 0 | 0 | 0 |
| missed | 0 | 0 | 5 | 5 |
| **all** | 23 | 9 | 7 | 39 |

If the corrections are applied, these statuses change:

| Row | Status now | Status after |
| --- | --- | --- |
| DRR-CAT-20 | established | open |
| DRE-CAT-7, DRE-CAT-20, DRE-CAT-25, DRE-CAT-26, DRE-CAT-29 | open | established |
| DRE-CAT-17 | open | varies |
| DRR-CAT-35 | varies | inferred |
| DRR-CAT-25 | varies | dropped as a join |
| DRR-CAT-19 | disputed | open |
| DRR-CAT-11 | open | disputed |

## The points the coordinator asked me to weigh

1. **The disputed rows.** The variant limit is DRR-CAT-19, not DRR-CAT-18. DRR-CAT-18 is the combined-listings plan gate.
   - **DRE-CAT-2.** `conflict` on Salla alone is a defensible reading. But only the struck side and a delivery are cited. Salla's partner portal (`/24`, with the description not struck) and its dashboard list (`/32`) are not cited, though the row's `delivery_terms` relies on the dashboard.
   - **DRR-CAT-19.** Both statements are cited, but they bound different things: 2048 is what one query can fetch, and 100 is what the features page says a plan lets a merchant create. They do not contradict each other. Shopify's own bound, `ShopResourceLimits.maxProductVariants`, is held and not cited.
   - **DRR-CAT-35.** Its `varies` follows from `meanings` `differ`, not from its cells. Both cells state the same kind of thing: brands are open on some named plans only. Each platform's plan names are its own, and the basis rests on feature-flag names with no description. The row should be `role`, `same`, inferred.
   - `conflict` appears only on single-platform contradictions (DRE-CAT-2, DRR-CAT-19), as the rule requires. DRR-CAT-11 should be one: Salla states 10 images through its API and 40 in its dashboard flag.
2. **Defects the run reported in its sources.**
   - **BigCommerce.** The BC-I-0021 to BC-I-0023 defect is real: their key points at L552 of page 096, the brands line. But BigCommerce's variants, variant options and modifiers are held elsewhere:
     - on the products page the run already cites (010 L11, L31 to L33);
     - as events on the webhook page it already cites: `store/sku/*` at L1228 to L1230, `store/modifier/updated` at L523 and `store/option/updated` at L556. DRE-CAT-17 already cites L556.
     - So the `not held` on DR-CAT-2 and DR-CAT-3 is wrong. The same page also holds `store/product/updated`, `store/product/deleted` and `store/category/updated` and `store/category/deleted`, which the event rows leave `not held`.
   - **WooCommerce.** WooCommerce's DR-CAT-7 cell is the brand's: `WC_REST_Product_Brands_Controller` extends the categories controller with the taxonomy `product_brand`. But its evidence cites only the parent's lines. No DR-CAT-7 row reads the inherited "Category …" descriptions as the brand's meaning.
3. **Derived statements: all checked, not a sample.**
   - I checked all 37 evidence entries whose key is the `cite_key` of a derived statement: 24 SA-E, 8 ZD-E, 4 WC-E and 1 SH-E.
   - Every quoted phrase is verbatim in the raw value at its key, and none quotes the rendering's own form. Zid's policies and Salla's feature flags are quoted as raw JSON.
   - The WC-E entries are code items, in the form `<Class::function> <name>`, and their names are at the cited lines.
   - No findings.
4. **Records written as fields.**
   - **DRF-CAT-20** is wrong. Salla's Reservation is an order-side record: "List Order Reservations", scope `orders.read`, and each reservation carries a URL to an order. It names no product, and no product field names it.
   - **DRF-CAT-9** belongs on the product: `ProductDetails.tags`, `Product.tags` and the products schema's tags are the product's own field. But its cells also cite the tag records (Salla's `ProductTag`, WooCommerce's tags controller), and Shopify's tags are strings.
5. **"Not stated", item by item.**
   - **Who sets a product's status:**
     - Shopify: stated by `productChangeStatus`, which needs `write_products` and a user with the permission to change product status.
     - Zid: stated by its create documentation, where a draft is published with `PATCH`.
     - WooCommerce: stated by the capability `publish_products` (STO's rows).
   - **Moves between statuses:**
     - Shopify: "unarchived products are set to draft" is in DRS-CAT-2's own cited description.
     - Zid: draft → published.
   - **Limits on variants:** Shopify's `maxProductVariants` is held. Nothing found for the others.
   - **Limits on options:** Shopify's `maxProductOptions` is held (DRR-CAT-21 cites only its mention). Nothing found for the others.
   - **Limits on media:** Salla's second bound (10) is held. Nothing found for Shopify, Zid or WooCommerce.
   - **Rule-based category membership:** nothing found for Salla, Zid, WooCommerce or BigCommerce, so "not stated" holds there.
   - **Who pauses or resumes a Shopify contract:** stated.
     - In the Admin API: `write_own_subscription_contracts` and `manage_orders_information`.
     - In the Customer Account API: the same mutations, offered to the customer.
     - `subscriptionContractActivate` also states the moves paused → active and failed → active.
   - These lines are not in the CAT selection: Shopify has 106 of 119 statements not selected on CM-CAT-001. The answers say "not stated" without saying so.
6. **The role rule.**
   - I checked all 28 established rows. CAT is under "commerce concepts", which all five platforms witness. Every establishing group names Salla or Zid wherever either holds the item.
   - The rule changes no status here. No findings.
   - *A reading:* the plan-gate rows (DRR-CAT-1, -2, -3, -6, -13, -18, -23, -25, -27, -30, -35) are plan bounds of the kind CFG holds. WooCommerce holds none of them, so where they sit changes no status.
7. **Shape.** These rows state a constraint or relation that no source here holds:
   - DRR-CAT-19: a fetch bound read as a creation bound.
   - DRR-CAT-25: neither cell states that collections or categories are on a plan. Shopify's line gates one mutation; Zid's line is about the category page's SEO, and Zid's categories are on Starter.
   - DRR-CAT-20: a "one combination" rule ascribed to Salla and WooCommerce, whose descriptions say only that a variant links to options.
   - DRF-CAT-20: reservations as a relation of the product.
   - DRF-CAT-10: two taxonomies as one.
   - The DR-CAT-2 answer "each variant has its own … media", which Salla does not hold.
   - One borderline case, not counted as a finding: the moves in DRS-CAT-16 and DRS-CAT-17 rest on the order of deliveries for one contract. For paused → active, Shopify's `subscriptionContractActivate` now states it. For active → paused, no source here states the starting state.

## How far the rows can be relied on (a reading)

**Reliable.** The cells for Shopify, Salla, Zid and WooCommerce on fields are well read. Every key resolves, the quotes are verbatim, the derived-statement quotes are faithful, and the shape notes are careful. Fields, kinds and record roots can be used as they stand.

**Less reliable.**
- **BigCommerce.** Its pages were read for headings only, so its holdings are understated throughout: the variant and option records and five events.
- **Shopify events.** Their descriptions were held in the same dev-access structure the run cites elsewhere, but these events were joined by role on deliveries. That leaves five event rows open that the evidence would make established.
- **Rules.** Four joined rule rows rest on evidence that states something else, or on names: DRR-CAT-19, -20, -25 and -35.
- **"Not stated" answers.** Where they concern who acts or how a status moves, five of them are contradicted by evidence the platforms hold. I would treat the answers on actors, moves and bounds as incomplete until the corrections are made. The answers on what a product, variant and option hold can be used.
