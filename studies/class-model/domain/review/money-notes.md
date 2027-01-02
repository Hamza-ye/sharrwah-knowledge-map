# Review of `money`: notes

The independent review of the rows of DR-PAY-1 to DR-PAY-5, DR-ORD-1, DR-STO-1, DR-MKS-1 and DR-EXT-1 to DR-EXT-3. It was made under [`briefs/DR-review.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-review.md) against the worktree at [`ce33fbf7`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/ce33fbf780e3ba102b4f5bcb25aaf5f264b791fd). The findings are in [`review/money.tsv`](money.tsv), one row per finding. This file says what was checked, how much of it held, and how far the rows can be relied on.

## What was read

- The rules: [`briefs/DR-domain.md`](../../briefs/DR-domain.md), [`briefs/DR-run-money.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-money.md), and [`briefs/DR-domain-design.md`](../../briefs/DR-domain-design.md#3-what-a-row-holds), section 3.
- The rows:
  - every file and `notes.md` of the eleven part folders;
  - the merged [`fields.tsv`](../fields.tsv), [`states.tsv`](../states.tsv), [`events.tsv`](../events.tsv), [`extensions.tsv`](../extensions.tsv), [`settings.tsv`](../settings.tsv), [`rules.tsv`](../rules.tsv), [`actors.tsv`](../actors.tsv) and [`records.tsv`](../records.tsv), for the computed status.
- The evidence, through the rows' keys only: `extract/<platform>.tsv` and [`extract/skeleton/shopify.tsv`](../extract/skeleton/shopify.tsv); `select/money-*-statements.tsv`, `select/money-*-misses.tsv` and [`select/complete-lists.tsv`](../select/complete-lists.tsv); and [`matrix.tsv`](../matrix.tsv). Where a key's full text was needed, the source was read at its commit:
  - observed-sa [`ef100c5d`](https://github.com/Hamza-ye/observed-sa/commit/ef100c5dc6274cbbdd3628d140e7c83de50257e6): the wallet answers 1722.json and 2917.json;
  - observed-sh [`b22c71ed`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6): the Admin API 2026-10 schema;
  - sharrwah-knowledge-map [`6fbd54d3`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6fbd54d3a1dd8e47b0e40c6b77c84792e80b778e): Salla's Kuwait payouts page;
  - sharrwah-knowledge-map [`d357efa7`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/d357efa720980729e3b5a08b75df82227e4fb80d): Zid's webhooks page;
  - the WooCommerce 11.2.1 release: `class-wc-webhook.php`, `wc-webhook-functions.php` and `class-wc-order.php`.
- The Shopify citations the findings add were checked with observed-sh's own `capture/check.py --cite`, and all passed:
  - `Shop` fields 16 and 18;
  - `CurrencySetting` fields 2 and 3;
  - `ShopifyPaymentsPayoutStatus` enum value 1.
- `method/check_domain.py --part` was run on all eleven folders: 0 problems each. The tools behaved normally during this review. The one gap found in a tool: [`check_domain.py`](../../../../method/check_domain.py) doesn't test the run sheet's rule that one platform item is written in one part only (see DRA-EXT-11, DRA-EXT-13, DRA-EXT-15 and DRR-EXT-8).

## What was checked, and how much

311 rows in the eight files: 161 open, 57 inferred, 51 established, 39 varies, 2 disputed and 1 absent.

1. **Every join, without sampling: 145 rows,** the rows where two or more platforms hold the item. Each was checked for basis and meanings, reading the quoted descriptions rather than the names.
   - All 51 established rows, all 39 varies, both disputed, all 57 inferred and the one open row with two holders (DRS-ORD-6) are among them.
   - The 5 rows whose `varies` comes only from an absent cell (DRF-ORD-22, DRF-ORD-23, DRE-EXT-3, DRE-EXT-7 and DRE-EXT-12) were checked under check 2.
   - The other single-holder states, events and money, state or relation fields have no join to check. They were read whole for check 3's questions (held elsewhere? value as evidenced?), and their findings are counted under `held`, `value` or `missed`.
2. **Every absent cell: 21 cells on 9 rows.** Each list was searched for the item under any name the platform uses: Salla's partner, dashboard and docs event lists; Zid's webhooks page; Shopify's 236 webhook topics and the `Order` type; WooCommerce's topic map and its topic validation.
3. **A sample of the rest:** one in five of the inferred and open rows outside check 1. That is 32 of the 160 open single-holder rows; every inferred row is already in check 1.
   - The seed is 20261213, drawn by `random.Random(20261213).sample(sorted(ids), 32)`.
   - The sample: DRA-EXT-5, DRA-EXT-9, DRA-PAY-10, DRA-PAY-4, DRA-PAY-6, DRA-STO-3, DRE-EXT-10, DRF-EXT-10, DRF-EXT-6, DRF-EXT-7, DRF-EXT-9, DRF-ORD-2, DRF-PAY-32, DRF-PAY-52, DRR-EXT-1, DRR-EXT-5, DRR-EXT-6, DRR-ORD-5, DRR-PAY-17, DRR-PAY-18, DRR-PAY-19, DRR-PAY-22, DRR-PAY-44, DRR-STO-5, DRR-STO-7, DRS-PAY-12, DRS-PAY-15, DRS-PAY-5, DRS-STO-1, DRT-PAY-1, DRT-PAY-11 and DRT-PAY-6.
   - 31 of the 32 held as written. DRT-PAY-11 has a candidate Shopify holder.
   - Outside the sample, reading the single-holder rows whole found the Shopify holders of DRT-PAY-8 to DRT-PAY-10 (all three have two or more holders already), the self-contradiction behind DRR-PAY-23, and DRF-PAY-19's mistaken shape note.
4. **The answers:** every question section of the eleven `notes.md`, against the rows each points to.
5. **Steering:** every row's text and every note were searched for wording that frames a choice or leans one way. That covers `closes_by` values other than `capture`, words of preference or judgement, and names from outside the platforms. Nothing was found. Every `closes_by` is `capture`, and the notes keep their readings marked as readings.
6. **Missed evidence:** the misses files, and the extract rows left at their keys on the answers the records cite: Zid's transactions, deposits and installed apps; Salla's wallet summary, wallet transactions and wallet payment method; WooPayments' accounts and deposits overview; and Salla's App Functions events.

## Counts per check

| check | wrong | unsupported | missing | total |
| --- | --- | --- | --- | --- |
| basis | 1 | 5 | 0 | 6 |
| meanings | 6 | 6 | 0 | 12 |
| absent | 1 | 5 | 0 | 6 |
| held | 3 | 3 | 0 | 6 |
| value | 6 | 4 | 0 | 10 |
| answer | 1 | 4 | 0 | 5 |
| steering | 0 | 0 | 0 | 0 |
| missed | 0 | 0 | 9 | 9 |
| **all** | **18** | **27** | **9** | **54** |

- **Joins:** 29 of the 145 rows have a finding on the join itself (basis, meanings, a holder left out, or an item another part owns). 18 of these are on basis or meanings. 116 joins held as written.
- **Established rows:** 10 of the 51 have a finding. On 6 of them (DRA-PAY-2, DRR-PAY-25, DRF-PAY-43, DRF-ORD-18, DRR-PAY-9, and DRF-PAY-51 unless re-based as proposed), the correction takes the row out of `established`. On the other 4 (DRE-EXT-11, DRF-ORD-16, DRF-PAY-39 and DRT-PAY-8), the status stands.
- **Other status changes:** the corrections would also change the computed status of these rows:
  - DRR-PAY-20, from inferred to disputed;
  - DR-STO-1, from inferred to varies;
  - DRF-PAY-20, DRF-PAY-22, DRF-PAY-23 and DRF-PAY-27, split into single-holder open rows;
  - DRT-PAY-9 and DRS-ORD-6, to established;
  - DRS-ORD-4, to established, or DRS-ORD-9 loses its conflict.
- **Absent cells:** 15 of the 21 held as written. All 6 that don't hold are WooCommerce's 4 topic cells, Salla's `payment_status` and Shopify's `Order.status`.

## Reading: how far the rows can be relied on

*This section is a reading.*

- **The mechanics are sound.** Every key resolved, every check passed, every quoted item was found, and the computed statuses follow from the cells, bases and meanings as written.
- **Most joins hold.** In most `declared meaning` groups, the quoted descriptions really do state the same thing. In the order's money fields, the transaction's core fields, the payout's destination and schedule settings, and the event topics for order creation, the joins are careful. The places where shape differs from meaning are marked in `shape`.
- **The errors cluster in four places.**
  - **One record pairs two records by name: the balance.** DRF-PAY-20, DRF-PAY-22, DRF-PAY-23 and DRF-PAY-27 join Shopify Payments' sales-balance movements to deposits into Salla's store wallet. Salla itself states that wallet is for Salla's services, not for sales proceeds. The answer that names the wallets by type (default, salla_pay, salla_cod) was read only through its first element.
  - **Two staff and app permission rows join different kinds of thing.** DRA-PAY-2 joins a refund's recorded creator with a permission. The same permissions are also written a second time in EXT, with a different verdict.
  - **The WooCommerce topic map is treated as a complete list.** WooCommerce accepts any `action.woocommerce_*` hook as a topic, so its absences in DR-EXT-1, and the answers built on them, overstate.
  - **Several "not held" cells are held.** Shopify's shop currency settings in DR-PAY-5, and Zid's currency code in DRF-PAY-51. These come from reading only the selected identifiers.
- **Status is less settled than it looks.** Roughly one in eight established rows rests on a reading the basis rules don't allow, or on descriptions that state different things. Within one platform, three cases conflict but are written as agreement or left uncited: Zid's payout days, Salla's Kuwait minimum, and Zid's payment-status values. An `established` here should be read with its row's finding, if there is one.
- **BigCommerce's and WooCommerce's emptiness comes from the selection.** None of BigCommerce's 339 statements on these capabilities was selected, and 4 of WooCommerce's 767 were. Their "not held" cells say nothing about those platforms. The answers that say "these rows state nothing of BigCommerce" are true of the rows, not of the platform.
- **The answers mostly stay within their rows.** Where they go beyond, it is by stating as general a property that two of the five platforms hold (DR-PAY-2, DR-PAY-4 and DR-PAY-1). In one note, a statement was left uncited on a mistaken ground (SA-S-0087, DR-PAY-3).
- **No steering was found.**
