# Review of inventory and customers (`inv`, `cus`): DR-INV-1 to DR-INV-5, DR-CUS-1, DR-CUS-2

An independent review, written to [`briefs/DR-review.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-review.md), of rows the reviewer did not make. The rows were read from their part folders at [`43fc3122`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/43fc3122ab8a837094b9a5490de432afe71bfe98), as the merged files hold none of them. Each folder passes `method/check_domain.py --part` with 0 problems. The findings are in [`inv-cus.tsv`](inv-cus.tsv), one row per finding.

## What was checked, and how much

- **The statuses.** Each row's status was computed with `domain_merge.compute_status()` and [`roles.tsv`](../roles.tsv). Inventory has 123 rows: 20 established, 11 varies, 11 inferred, 2 disputed and 79 open. Customers have 120: 14 established, 10 varies, 2 inferred, 1 disputed and 93 open.
- **Check 1: every join, without sampling.** This covered 141 rows: every row with two or more holders, every state and event, and every established, varies or disputed row.
  - Each evidence entry was resolved at its key, and the description it carries was read.
  - Every `declared meaning` group was checked against the quoted descriptions. Every `role` group was checked against the extract, for a description the agent missed.
- **Check 2: every `absent`.** There are 2 such cells, Salla's and Zid's in DRE-CUS-3.
  - Salla's three ruled event lists at [`ef100c5d`](https://github.com/Hamza-ye/observed-sa/commit/ef100c5dc6274cbbdd3628d140e7c83de50257e6) name no customer deletion.
  - Zid's webhooks page (070, lines 47 to 54) has four customer events and no deletion.
  - Both cells hold.
  - Absences that were not written are reported where they change a status (below).
- **Check 3: a sample of the rest.** 102 rows are open or inferred and fall outside check 1. Of these, 21 were drawn with seed `20261214`: Python `random.Random(20261214).sample(rows, 21)`, over the rows in part-folder order.
  - The rows drawn: DRR-CUS-1, DRA-CUS-1, DRT-CUS-4, DRR-CUS-5, DRF-CUS-9, DRT-CUS-9, DRT-CUS-12, DRT-CUS-18, DRF-CUS-23, DRR-INV-1, DRT-INV-1, DRT-INV-2, DRR-INV-3, DRA-INV-6, DRT-INV-7, DRT-INV-9, DRF-INV-17, DRF-INV-18, DRF-INV-32, DRF-INV-46 and DRF-INV-47.
  - 3 of the 21 have findings: DRR-INV-3, DRT-INV-2, and DRA-CUS-1 (a WooCommerce holder missed, reported under `missed`).
- **Check 4: the answers.** All nine answer blocks were checked against the rows they point to: DR-INV-1 (questions 1 and 4), DR-INV-2 (2), DR-INV-3 (3), DR-INV-5 (3), DR-CUS-1 (1, 2 and 4) and DR-CUS-2 (3).
- **Check 5: steering.** Every row's text and every `notes.md` were read, and searched for words of choice, preference and judgement.
- **Check 6: missed evidence.** For each record, the sources searched were:
  - the part's statements, the misses and the extracts;
  - the skeletons;
  - the BigCommerce pages the rows already cite, read beyond their cited lines.

## Counts per check and verdict

| check | wrong | unsupported | missing | total |
| --- | --- | --- | --- | --- |
| basis | 3 | 5 | 0 | 8 |
| meanings | 2 | 2 | 1 | 5 |
| absent | 0 | 0 | 1 | 1 |
| held | 0 | 0 | 12 | 12 |
| value | 2 | 6 | 0 | 8 |
| answer | 5 | 2 | 0 | 7 |
| steering | 0 | 1 | 0 | 1 |
| missed | 0 | 0 | 4 | 4 |
| **all** | **12** | **16** | **18** | **46** |

**Effect on the computed statuses.** 7 of the 34 established rows do not hold as computed:
- DRE-INV-6, DRE-INV-7 and DRE-INV-8: Zid's webhooks page is a ruled complete list and holds no place event, so they become varies.
- DRF-INV-7: Salla holds a per-branch `allow_negative` outside the declared group.
- DRT-CUS-2 and DRT-CUS-3: the joins are of different kinds.
- DRE-CUS-9: Shopify's topic enum, a ruled complete list, holds no sign-in topic.

Some rows would rise:
- DRF-INV-5: Zid's product-level `is_infinite` is described.
- DRF-CUS-18: Salla's loyalty-points operations are described.
- DRF-CUS-34: meanings were read from shape.

## The coordinator's points

1. **Holders taken out of joins.** No holder was dropped.
   - Zid's `ProductStockObject` is in DR-INV-1 through `ProductItemObject.stocks`, by declared meaning, and its fields are in DRF-INV-2, DRF-INV-3 and DRF-INV-5 by `role`.
   - Zid's `InventoryLocation` is in DR-INV-2 through `LocationCreate`, by declared meaning. *A reading:* this is the create body joined to the record the same operation returns. Its fields are in DRF-INV-11, DRF-INV-18, DRF-INV-20 and DRF-INV-22 by `role`.
   - Zid's variant cost (`ProductVariantObject.cost`) is in no row, while DRF-INV-40's shape claims it. This is a finding. Zid stays a holder through the product's cost.
   - DRF-INV-5's Zid cell cites the undescribed per-place flag. The product-level `ProductItemObject.is_infinite` is described ("Indicates unlimited stock availability.").
2. **Code cited in place of statements.**
   - WC-E-778afe8f: the code item cited in DRT-INV-4 and DRR-INV-2 (`woocommerce_notify_no_stock_amount`) carries the statement's own text.
   - WC-S-5447: the code item `CogsAwareRestControllerTrait` L72-L73 says only "Cost of Goods Sold data.".
   - WC-S-5445: "off by default" appears in DRF-INV-40's shape, but its code item (`CostOfGoodsSoldController.php` L57-L59) is not cited.
   - Customers' `WC_Settings_Accounts::get_settings_for_default_section` items: 11 items in DRT-CUS-12, 13, 18, 19 and 20. Each one's own description says what its row claims.
3. **Fields read from outside the selection.**
   - The product and variant stock fields (DRF-INV-4 to DRF-INV-8, DRF-INV-39, DRF-INV-40, DRR-INV-1) resolve, and no other part writes them. The findings on them are about meaning and shape, not keys.
   - Salla's unban (`DELETE /customers/blacklist/{customer}`) and group delete (`DELETE /customers/groups/{group}`) from the skeleton say what DRS-CUS-5 and DRR-CUS-13 claim.
4. **The disputed rows.**
   - DRE-INV-5: both sides are cited. The partner portal lists `product.available` with its description; the docs list strikes it through. This is one platform contradicting itself.
   - DRE-INV-9: both sides are cited. The partner portal says activated; the dashboard label says activate or deactivate. Conflict is defensible, as *a reading*.
   - DRR-CUS-11: both sides are cited, but they are two surfaces. The Merchant API's create-body note sits against a dashboard API answer. The note bounds the create input, not the types a group may hold. `conflict` is not shown, and the answer item's how-held is mislabelled. This is a finding.
5. **Zid's mis-described tag pages (005, 037).** No row reads a tag's or a group's shape from them. DRF-CUS-27 and DRF-CUS-39 cite answers, and DR-CUS-1 cites page 038.
6. **"Not stated".**
   - **Selling past zero on Zid.** Holds. The only trace is the plan policy key `orders_products_specifications.out_of_stock_products`, whose meaning nothing states.
   - **Reserving stock on BigCommerce.** Holds; nothing found.
   - **What moves stock on a sale.** Shopify and BigCommerce state it, in rows this run cites (DRF-INV-27, DRE-INV-3, DRE-INV-4) and on page 089 L63. Zid: not stated.
   - **Movement events.**
     - BigCommerce holds `stock_changed` (089 L67) and `settings_changed` (089 L70).
     - Zid can be written as absent from its webhooks page.
     - WooCommerce: nothing found. Its topic map is not a ruled complete list.
   - **Which stores an account reaches.** BigCommerce states the channels a customer can access, with a login-access event (088 L341, 087 L202). Shopify, Zid and WooCommerce: nothing found.
   - **Cardinality.** BigCommerce states that a shopper profile is added "to one or more segments" (025 L11). Salla's `Customer.groups` is a list.
   - **A cause shared by several misses.** Several BigCommerce cells are `not held` because the statement's `cite_note` says its words are not on the page. They are on the page: the selected quote drops markdown link markup (BC-S-0035, BC-S-0042, BC-S-0204). This is a fault of the selection's quote check, not of the pages.
7. **The role rule.** All five platforms witness INV and CUS. The merge's note changes no status of either hub. In all 34 established rows, the establishing group has two or more holders and names Salla or Zid wherever either holds the item. The 7 failures above are on evidence grounds, not the role rule.
8. **Shape.** Rows that state more than a record holds:
   - DRF-INV-4: "across its places" is contradicted by Salla's variant quantity under branches.
   - DRR-INV-3: a constraint read from a flag's name.
   - DRS-CUS-14: a state read from a feature's name.
   - DRA-INV-4: a staff action supported by a `createdAt` timestamp.
   - DRF-INV-40: shape claims without cited evidence.
   - DR-CUS-2: "by hand" for BigCommerce, which adds members through endpoints.

   No move (`from → to`) was found without a source. DRS-INV-6 and DRS-INV-7 rest on Shopify's own descriptions.

## Beyond the findings: absence written as `not held`

*A reading:* across both hubs, cells are written `not held` where a ruled complete list (Shopify's topic enum, Salla's three event lists, Zid's webhooks page, WooCommerce's REST controllers) does not name the item. The brief allows `absent` only by citing such a list; it does not require it. But the status rule puts a Salla or Zid absence in `varies`, so leaving such cells `not held` raises statuses.

The findings name each case that changes a status: DRE-INV-1, DRE-INV-3, DRE-INV-4, DRE-INV-6 to DRE-INV-8, and DRE-CUS-9. Other established rows not examined for absence are DR-INV-4, DRF-INV-15, DRF-INV-39, DRS-INV-5 and DRS-CUS-5, where Salla's Merchant API or Zid's per-file OpenAPI may lack the item.

## How far the rows can be relied on (a reading)

- **Inventory.** *A reading:* the record structure, root types and per-platform cells are sound. Of 141 joins, 13 had basis or meanings findings, and most keys say what their rows say.
  - It is weakest on BigCommerce and on the events. BigCommerce's stock and place events and its location flags are held on pages the run already cites, but the rows leave them `not held`. Zid's event absences are unwritten.
  - So question 3's answers understate what the platforms hold, on who moves stock on a sale and which events report it.
  - Rely on its field rows. Re-read its event rows and its question 3 before use.
- **Customers.** *A reading:* the field rows are reliable, and the Shopify-only consent and account states are accurately cited.
  - Three established setting and event rows (DRT-CUS-2, DRT-CUS-3, DRE-CUS-9) do not hold as computed.
  - DRF-CUS-10's Zid join rests on a word.
  - The answers to questions 2 and 4 claim "only Shopify" or "not stated" where BigCommerce, WooCommerce, Zid or Salla hold something: channel access, consent settings, erasers, a WhatsApp opt-out route, and Merchant API export and delete.
  - Rely on the rows more than on those two answers.
