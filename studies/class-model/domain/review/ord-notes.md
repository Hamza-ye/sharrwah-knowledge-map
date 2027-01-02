# Review of `ord`: notes

The independent review of the rows the order's run wrote in DR-ORD-1 to DR-ORD-10. It was made under [`briefs/DR-review.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-review.md) against the worktree at [`186c2931`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/186c2931448a91d565a80babb9aa8f45440872a8), with the run sheet [`briefs/DR-run-ord.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-ord.md) read at that commit. The findings are in [`review/ord.tsv`](ord.tsv), one row per finding. This file says what was checked, how much of it held, and how far the rows can be relied on.

## What was reviewed

- **DR-ORD-1:** only the order's rows, not money's. These are DRF-ORD-33 and above, DRS-ORD-10 and above, DRE-ORD-1 to DRE-ORD-15, DRR-ORD-8 and above, DRT-ORD-2 and above, DRA-ORD-3 and above, DRX-ORD-1 and DRQ-ORD-1 to DRQ-ORD-4.
- **DR-ORD-2 to DR-ORD-10:** every row.
- **In all, 434 rows:**
  - 9 records, 146 fields, 69 states, 77 events, 13 extension points, 41 settings, 50 rules, 20 actors and 9 qualities;
  - by computed status: 42 established, 40 varies, 3 disputed, 12 inferred and 328 open (qualities carry no status).
- The status was read from the merged files. Their order rows match the part folders, row for row.

## What was read

- **The rules:** [`briefs/DR-domain.md`](../../briefs/DR-domain.md), [`briefs/DR-run-ord.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-ord.md) and [`briefs/DR-domain-design.md`](../../briefs/DR-domain-design.md#3-what-a-row-holds), section 3.
- **The rows:** every file and `notes.md` of the ten folders, and the merged files.
- **The evidence:**
  - `extract/<platform>.tsv`;
  - the part extracts from `method/domain_extract.py --show ord --part-name ORD-A` and `ORD-B`;
  - [`select/ord-ORD-A-statements.tsv`](../select/ord-ORD-A-statements.tsv), [`select/ord-ORD-B-statements.tsv`](../select/ord-ORD-B-statements.tsv) and the two misses files;
  - [`matrix.tsv`](../matrix.tsv) was not needed.
- **Sources read at their keys:**
  - Zid's help page [`172-help.zid.sa/text.txt`](https://172-help.zid.sa/text.txt) at sharrwah-knowledge-map [`8df2a239`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/8df2a239678b58e04bf6516e701e533296f1a014);
  - the WooCommerce 11.2.1 release: `wc-order-functions.php`, `FeaturesController.php` and `Admin/Features/Fulfillments/FulfillmentUtils.php`;
  - Shopify's 2026-10 Admin schema at observed-sh, for `AppRecurringPricing.price`.
- **The three inputs named in the starting message:**
  - [`review/ord-role-descriptions.tsv`](ord-role-descriptions.tsv);
  - a draw of uncited statements;
  - [`review/money-corrections.tsv`](money-corrections.tsv).
- **Checks run:**
  - The Shopify keys the findings add (the Flow action tasks 14, 23 and 30, and changelog row 217) passed observed-sh's `capture/check.py --cite` (0 failures).
  - `method/check_domain.py --part` gave 0 problems on each of the ten folders.
  - That check still doesn't test the brief's rule that one platform item is written in one part only. Money's review named this gap. It lets through DRF-ORD-40, DRF-ORD-41, DRS-ORD-20 and DRQ-ORD-4 (see below).

## What was checked, and how much

1. **Every join, without sampling: 129 rows.** These are the rows where two or more platforms hold the item, plus every established, varies or disputed row. All 42 established, 40 varies and 3 disputed rows are among them, as are 12 inferred rows and 32 open rows with two or more holders.
   - Each join was read for its basis and its meanings, from the quoted descriptions rather than the names.
   - **23 of the 129 have a finding that changes what the row asserts:**
     - 15 on basis;
     - 5 on meanings;
     - 3 on a holder (Zid's and Salla's place on DRF-ORD-502, and Shopify items that money's DRF-ORD-20 already holds in DRF-ORD-40 and DRS-ORD-20).
   - **Another 22 have a basis that the descriptions now in the extract understate** (input 1, below). One of these, DRF-ORD-502, is also among the 23.
   - **8 of the 42 established rows leave established once corrected:** DRF-ORD-33, DRF-ORD-50, DRF-ORD-96, DRF-ORD-68, DRF-ORD-519, DR-ORD-5, DRA-ORD-3 and DRA-ORD-4. DRT-ORD-501 stands only once the descriptions that support it are cited.
   - **3 open rows become established:** DRA-ORD-5, DRX-ORD-506 and DRT-ORD-15.
2. **Every absent cell: none.** No row of the order's run has a cell marked "absent from a complete list at its commit", so check 2 has nothing to test. Where the notes speak of absence, they say "not stated" or "not held in the selected sources". They were read under check 4.
3. **A sample of the rest: 59 of the 296 inferred and open rows outside check 1,** one in five.
   - The draw was `random.Random(20261214).sample(sorted(ids), 59)`. The seed is **20261214**.
   - The sample: DRA-ORD-501, DRE-ORD-10, DRE-ORD-13, DRE-ORD-15, DRE-ORD-17, DRE-ORD-5, DRE-ORD-502, DRE-ORD-504, DRE-ORD-506, DRE-ORD-510, DRE-ORD-514, DRE-ORD-519, DRE-ORD-520, DRE-ORD-530, DRE-ORD-532, DRE-ORD-534, DRE-ORD-536, DRE-ORD-539, DRE-ORD-550, DRF-ORD-43, DRF-ORD-503, DRF-ORD-504, DRF-ORD-505, DRF-ORD-509, DRF-ORD-510, DRF-ORD-511, DRF-ORD-527, DRF-ORD-530, DRF-ORD-531, DRF-ORD-54, DRF-ORD-556, DRF-ORD-572, DRF-ORD-98, DRR-ORD-11, DRR-ORD-13, DRR-ORD-14, DRR-ORD-18, DRR-ORD-24, DRR-ORD-30, DRR-ORD-31, DRR-ORD-33, DRR-ORD-503, DRR-ORD-508, DRR-ORD-509, DRR-ORD-510, DRR-ORD-518, DRS-ORD-24, DRS-ORD-26, DRS-ORD-505, DRT-ORD-17, DRT-ORD-18, DRT-ORD-21, DRT-ORD-4, DRT-ORD-508, DRT-ORD-513, DRT-ORD-517, DRT-ORD-7, DRX-ORD-501 and DRX-ORD-503.
   - **57 of the 59 held as written.**
     - DRF-ORD-43 has a Zid holder: the cancellation reason for a marketplace order.
     - DRT-ORD-513 reads its meaning from a page address, though an uncited statement states it.
   - **Outside the sample**, reading the single-holder rows behind the answers found:
     - DRF-ORD-528's "carrier collects";
     - the duplicate items in DRF-ORD-40, DRF-ORD-41, DRS-ORD-20 and DRQ-ORD-4.
4. **The answers:** every question section of the ten `notes.md` files (ORD-A's part of DR-ORD-1 only), checked against the rows each one points to.
5. **Steering:** every row's own text and every note were searched for wording that frames a choice or leans one way, including names from outside the platforms. Every `closes_by` is `capture` or empty. **Nothing was found.**
6. **Missed evidence:**
   - the part extracts' rows left at their keys on the order, line, shipment, carrier and invoice;
   - the misses files, where only Shopify's held-pass entries were not selected (688 for ORD-A and 1,107 for ORD-B, by design);
   - the statement draw below;
   - the WooCommerce release, where the rows cite a function and the function holds more.

## Counts per check

| check | wrong | unsupported | missing | total |
| --- | --- | --- | --- | --- |
| basis | 1 | 14 | 22 | 37 |
| meanings | 2 | 3 | 0 | 5 |
| absent | 0 | 0 | 0 | 0 |
| held | 4 | 0 | 2 | 6 |
| value | 0 | 2 | 0 | 2 |
| answer | 1 | 5 | 0 | 6 |
| steering | 0 | 0 | 0 | 0 |
| missed | 0 | 0 | 10 | 10 |
| **all** | **8** | **24** | **34** | **66** |

The 22 `basis` / `missing` rows come from input 1. In each, a holder that its own description now supports was left in a `role` group.

## Input 1: the 92 regenerated descriptions ([`review/ord-role-descriptions.tsv`](ord-role-descriptions.tsv))

Each description was read for whether it states what the row's item means, not whether it names it. Row numbers count the file's data rows from 1.

### Supported: 41 of the 92

- **The rows:** 3, 5, 10, 12, 13, 14, 17, 19, 24, 25, 31, 36, 37, 41, 42, 43, 44, 45, 47, 48, 49, 50, 51, 53, 54, 55, 56, 57, 59, 60, 61, 71, 77, 79, 82, 83, 84, 86, 87, 88 and 90.
- **3 of the 41 are on money's rows,** which this review doesn't correct:
  - row 10, DRF-ORD-18, BigCommerce's "Retrieve order transactions";
  - row 17, DRR-ORD-6, Shopify's statement;
  - row 19, DRS-ORD-1, BigCommerce's "such as Pending to Awaiting Payment".
- **The corrected basis for the other 38** is in [`ord.tsv`](ord.tsv), check `basis`, verdict `missing`.
- **Three of the supported descriptions don't support a join as the row now stands:**
  - Row 45 (Salla's `identifier_type`, "Product item identifier type") is contradicted by row 46 (the `identifier` itself: "Order Item Identifier ID"). DRF-ORD-60 keeps Salla in role.
  - Row 61 (Shopify's order routing) describes assignment by rules, not an order of places. See DRT-ORD-501.
  - Row 71 (BigCommerce's pickups) describes a pickup, not a shipment. See DR-ORD-5.

### Not supported: 51 of the 92

| Why | Rows |
| --- | --- |
| A key or label that only repeats the item's name | 1, 2, 11, 18, 20 to 23, 35, 38, 39, 40, 67, 70, 72, 74, 85, 89, 91, 92 |
| An instance value (a date, an id, a count, an object) | 6 to 9, 15, 16, 26 to 30, 32 to 34, 52, 58, 62, 65, 68, 76, 78, 80, 81 |
| An email title, not an event | 63, 64, 66 |
| The docblock of the enclosing function, not the item's | 69, 73 |
| A description of a setting, not of the record | 75 |
| An action of the automation app, where the row's actor is the merchant | 4 |
| A description that names a different thing (the order item, not the product) | 46 |

### Status changes from the corrections

- DRA-ORD-5, DRX-ORD-506 and DRT-ORD-15: open to established.
- DRF-ORD-569, DRF-ORD-95 and DRT-ORD-509: inferred to open (a single declared-meaning holder beside a role holder).
- DRF-ORD-68: established to varies. Salla's description, now available, joins Zid's, and Shopify's differs.
- Every other corrected row keeps its status.

## Input 2: missed evidence in uncited statements

### How the statements were drawn

- **Uncited** means all three of these hold for the statement:
  - its key is not named in the part's `notes.md`;
  - no row of the part cites its `cite_key` with a phrase of it;
  - no evidence item of the part's rows, 12 characters or longer and not an operation name, is a phrase of it.
  - The last condition counts the statements the agents re-cited at other lines (WooCommerce's settings, for example) as cited.
- **The pools:** ORD-B has 1,239 uncited statements of 1,353, and ORD-A has 1,200 of 1,285.
- **The draw:** `sorted(random.Random(seed).sample(uncited_indices, n))`, with indices into each file's data rows from 0.
  - ORD-B: **seed 20261214**, n = 40.
  - ORD-A: **seed 20261215**, n = 20.
- Each statement was read whole.
- **What counts as a miss:** a statement counts when it states a rule, state, actor or condition that no row of any hub holds. Items that the run sheet or the brief gives to STO, EXT-B or CFG are counted separately where the part's notes leave them on purpose.

### ORD-B: 12 of 40 statements (30%) carry such an item

| Statement | What no row holds |
| --- | --- |
| SH-E-82f563ea | USPS Ground Advantage, 2 to 5 business days |
| SH-E-1ba0e852 | the automation app removes an order's tags |
| SH-E-c18fcaca | checkout addresses are validated and corrected |
| SH-E-8e058f0b | the automation app sends a draft order's invoice |
| SH-E-278f4ea2 | the automation app unarchives an order |
| SH-E-9237d3a2 | `orderUpdate` overwrites the order's customer phone |
| SA-C-139/decides/SA-S-2982 | carrier isnaad, plans plus, pro and special |
| SA-C-139/decides/SA-S-3007 | bullet delivery, no plan limit |
| SA-C-144/decides/SA-S-3009 | additional customer information for shipping |
| SA-E-7736eb47 | shipping delivery zones, plans plus, pro and special, not released |
| SA-E-8bd890af | advance free shipping, by plan |
| SA-E-d92258d0 | a carrier's `supports_salla_awb` and `activate_kyc_policy` |

- **Plan and feature gates:** 5 of the 12 (SA-C-139/decides/SA-S-2982, SA-C-139/decides/SA-S-3007, SA-C-144/decides/SA-S-3009, SA-E-7736eb47 and SA-E-8bd890af). The part's notes leave these to CFG on purpose. **Without them: 7 of 40 (17.5%).**
- **Past the first 220 characters:** in 3 of the 40 (7.5%), the missed item lies wholly after character 220: SH-E-82f563ea, SH-E-c18fcaca and SH-E-9237d3a2.
- **Held by rows** (not misses): SA-E-d2f959b2, SA-E-d6dc04f4, SA-E-26dbf867, SA-E-d2a90683, SA-E-b27d3b8a, SA-C-147/decides/SA-S-3047, WC-C-091/decides/WC-S-5440 and ZD-C-081/boundary/ZD-S-0912.
- **The other 20** state nothing of these records: Flow's utility steps, other hubs' items, documentation folders, route paths, labels, and scopes, which are EXT-B's.

### ORD-A: 2 of 20 statements (10%) carry such an item

- **The two:**
  - SA-E-4b949451, the invoice's watermark opacity, default 30;
  - WC-C-070/boundary/WC-S-0666, the orders API creates, updates and deletes orders singly or in a batch. It has no cite key.
- **Past character 220:** none of the 20 has a missed item there.

### The comparison

- ORD-B missed about three times ORD-A's rate: 30% against 10%. Without the gates ORD-B leaves to CFG, the comparison is 17.5% against 10%.
- The part of ORD-B's misses that only the 220-character reading explains is 3 of 40. Most of its misses are short statements whose items were not written. The other ORD-B misses would not have been caught by reading the statements whole.
- One case outside the draw shows the cost of the opening-only reading. Salla's SA-E-07e296e8 states, past its first 220 characters, the three ways Salla takes an order's stock from a branch:
  - the branch closest to the customer;
  - the branch with the highest stock;
  - the branch priority.
- It also states what the priority is for. That bears directly on question 5 and on DRT-ORD-501, and no row holds it.
- *A reading:* a sample of 40 gives a wide interval (12 of 40 is roughly 17% to 46% at 95%). The comparison shows a direction, not a size.

## Input 3: what remains wrong after money's corrections

- **The draw:**
  - 15 of the 51 rows that money's corrections changed, where `taken` is yes or partly;
  - **seed 20261216**, `sorted(random.Random(20261216).sample(sorted(row_ids), 15))`.
- **The rows drawn:** DR-PAY-1 (its added rows DRF-PAY-69 to DRF-PAY-71), DR-PAY-1's notes for question 1, DR-PAY-4's notes for question 5, DRA-EXT-13, DRA-PAY-2 (with DRA-PAY-12), DRF-PAY-22, DRF-PAY-23, DRF-PAY-27, DRF-PAY-39, DRF-PAY-43, DRR-EXT-8, DRR-PAY-23, DRR-PAY-25, DRR-PAY-36 and DRR-PAY-9.
- Each was checked against its evidence, as check 1 would check it.
- **14 of the 15 are now right.**
- **One has a residual error, 1 of 15 (7%).** It was introduced by its correction:
  - DRR-PAY-25 (DR-PAY-3) now cites SA-S-0122's phrase "الأيام المحددة لتحويل رصيد الدفع عند الاستلام من الشركات التي تدعم الدفع عند الاستلام في بوليصات سلة إلى التاجر";
  - DRR-PAY-9 (DR-PAY-2) already cites the same phrase;
  - so one Salla item is written in two records, against the brief's one-item rule. Like the order's own duplicates, the check does not catch it.
- That finding is money's. It is reported here, not in [`ord.tsv`](ord.tsv).

## Reading: how far the rows can be relied on

*This section is a reading.*

- **The mechanics are sound.**
  - Every folder passes the check.
  - The quoted items are found.
  - The statuses follow from the cells as written.
  - No steering was found, and no row names anything from outside the platforms.
- **Most joins hold.**
  - The order's parties, addresses, channel, tags and checkout link join on descriptions that state the same thing.
  - So do the line's quantity, discount and tax, the abandoned cart's buyer, link and events, the shipment's order, tracking and label, and the return's order and reason.
  - Where shapes differ, `shape` says so, and many rows were put at `differ` with care: the order number, the line's price and total, the note, the zone and the carrier records.
- **The errors cluster in five places.**
  - **Zid's View Order describes a draft order.** Its serializer calls itself "Draft order object" and 10 of its descriptions say "draft order". Three established rows rest on them without saying so: DRF-ORD-33, DRF-ORD-50 and DRF-ORD-96. Money's root-type reading for Zid in DR-ORD-1 has the same exposure.
  - **Names carry joins in the settings and rules of ORD-B.** Zid's plan-policy keys and a dashboard route are joined to Salla's described settings by their names in DRT-ORD-504, DRT-ORD-515, DRT-ORD-519 and DRR-ORD-517. DRT-ORD-501's declared meaning rests on two labels while the descriptions that would support it sit uncited, one of them in the very help page the row cites.
  - **Kinds are joined across.** WooCommerce's customer emails are joined to webhook topics (DRE-ORD-522, DRE-ORD-523 and DRE-ORD-526). A Salla invoice field is joined to a Zid setting (DRT-ORD-20). An enum value of the shipment is joined to Shopify's Return record (DR-ORD-6).
  - **Salla's shipment documents contradict each other on status,** as they do on type. DRF-ORD-520 records the type conflict; DRF-ORD-519 and the states that rest on it do not record the status conflict.
  - **One item is written twice.** DRF-ORD-40, DRF-ORD-41 and DRS-ORD-20 repeat Shopify items that money's DRF-ORD-20 holds, and DRQ-ORD-4 repeats EXT's DRR-EXT-18.
- **Cash on delivery (question 7) is thinner than the notes say.**
  - What the rows hold:
    - Salla's amount on the shipment;
    - Salla's zone terms;
    - Zid's confirmation;
    - Salla's per-customer limit.
  - **No record states who collects.** "The carrier collects" is a reading of a field named "Shipment Cash On Delivery Amount".
  - What the rows leave out:
    - Salla's order states that cash on delivery is unavailable without shipping data, and a pickup branch's own availability and cost;
    - Salla's two invoice documents say "fees" and "amount" for the same item.
- **Status is a little less settled than it looks.**
  - About one in five established rows (8 of 42) leaves established once its finding is applied.
  - Three open rows become established once the regenerated descriptions are used.
  - The "open" count is inflated by the 22 understated bases more than by real gaps: in most of them a holder is described and was put in `role` only because the check could not see it at the time.
- **What the answers say of the class is mostly within their rows.** They exceed the rows in three ways:
  - they summarise items left at their keys (DR-ORD-1, questions 3 and 6);
  - they read an enum's order as a sequence (DR-ORD-7);
  - they state as not stated something that a page they cite states (DR-ORD-4, Zid's withdrawal priority).
- **BigCommerce's and WooCommerce's emptiness is partly the extract's.**
  - BigCommerce's order pages are held as headings.
  - WooCommerce's fulfilment statuses and its status filter are in the release but not in the extract.
  - The notes mostly say this correctly ("in their selected sources").
