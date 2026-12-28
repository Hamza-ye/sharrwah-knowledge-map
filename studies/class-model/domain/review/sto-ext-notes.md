# Review of `sto` and `ext` (EXT-B): notes

The independent review of the store's part and of the app installation, read together as route B pairs them. It was made under [`briefs/DR-review.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-review.md) against the worktree at [`76f2ad30`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/76f2ad3071288e693882c89baad5206aa2022d72). The findings are in [`review/sto-ext.tsv`](sto-ext.tsv), one row per finding. This file says what was checked, how much of it held, and how far the rows can be relied on.

## What was reviewed

- **`sto`, run sheet [`DR-run-sto.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-sto.md):**
  - DR-STO-1: the store run's two rows, DRF-STO-36 and DRF-STO-37, and its section of `notes.md`. Money's rows were not re-reviewed. Its established rows were checked only against the role rule (below).
  - DR-STO-2 to DR-STO-5: whole, with DR-STO-2's [`references.tsv`](../references.tsv).
- **`ext`, run sheet [`DR-run-ext.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-ext.md):** DR-EXT-4 and DR-EXT-5, whole, with DR-EXT-5's [`references.tsv`](../references.tsv).
- **The axes:** the 20 rows of [`references.tsv`](../references.tsv) in DR-STO-2 (10), DR-EXT-5 (5) and DR-MKS-1 (5).

## What was read

- **The rules:**
  - [`briefs/DR-domain.md`](../../briefs/DR-domain.md);
  - [`briefs/DR-run-sto.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-sto.md) and [`briefs/DR-run-ext.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-ext.md);
  - [`briefs/DR-domain-design.md`](../../briefs/DR-domain-design.md#3-what-a-row-holds), section 3;
  - [`parts/_template/EXAMPLE.md`](../parts/_template/EXAMPLE.md);
  - [`roles.tsv`](../roles.tsv).
- **The rows:** every file and `notes.md` of the seven folders. The merged files were read for the computed status.
- **The evidence, through the rows' keys:**
  - `method/domain_extract.py --show sto --part-name STO`: 3,549 rows;
  - `method/domain_extract.py --show ext --part-name EXT-B`: 2,329 rows;
  - `extract/<platform>.tsv`;
  - `select/sto-STO-*` and `select/ext-EXT-B-*`;
  - [`matrix.tsv`](../matrix.tsv).
- **Sources read at their keys:**
  - observed-sa [`ef100c5d`](https://github.com/Hamza-ye/observed-sa/commit/ef100c5dc6274cbbdd3628d140e7c83de50257e6): Salla's permission groups;
  - observed-sa [`b0bd0b16`](https://github.com/Hamza-ye/observed-sa/commit/b0bd0b16355f5a7de0358db4895f3e77c2e1fc96): the help-centre article behind Salla's extension locus;
  - other-product-class [`0d79b794`](https://github.com/Hamza-ye/other-product-class/commit/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4): Zid's profile answer (`c9cbd4a4…json`, the permissions' own `description`) and the grouped-permissions answer;
  - sharrwah-knowledge-map:
    - BigCommerce's `091-docs.bigcommerce.com` (the OAuth scope tables) and `001-docs.bigcommerce.com`;
    - Zid's API reference pages under [`20261012T045101Z-q1-zid-sources`](../../../../evidence/product-class/runs/20261012T045101Z-q1-zid-sources), among them 003 (User Roles and Permissions);
    - the market-scope and tenancy lines the axes cite.
- **The tools:**
  - `method/check_domain.py --part` ran on all seven folders, with 0 problems each. Its one note is DR-STO-1's statement shared with DR-MKS-1.
  - The tools ran normally on the first attempt.
  - What the check does not test: one platform statement, BC-S-0329, is cited in a state of STO (DRS-STO-7) and in an event of EXT-B (DRE-EXT-24), with opposite readings, and both parts pass.

## What was checked, and how much

296 rows in the eight files:

| Status | Rows |
| --- | --- |
| open | 182 |
| established | 38 |
| varies | 37 |
| inferred | 36 |
| disputed | 3 |

1. **Every join, without sampling: 125 rows.** These are the rows where two or more platforms hold the item, or whose status is computed from a join.
   - Basis and meanings were read from the descriptions, not the names.
   - For the 111 staff-permission rows (DRA-STO-12 to DRA-STO-122) and the 29 app-scope rows (DRA-EXT-28 to DRA-EXT-56), every row was read whole, not only the joins:
     - Salla's permission group lines;
     - Zid's list, and Zid's own `description` field in its profile answer;
     - the Shopify tree's titles, and Shopify's `StaffMemberPermission` descriptions;
     - BigCommerce's scope table.
2. **Every `absent`: none.** No cell of these records says "absent from a complete list at its commit".
3. **A sample of the rest:** 34 of the 171 open or inferred rows with fewer than two holders.
   - The seed is 20261214, drawn by `random.Random(20261214).sample(sorted(ids), 34)`.
   - The sample: DRA-EXT-36, DRA-EXT-37, DRA-EXT-38, DRA-EXT-39, DRA-EXT-46, DRA-EXT-47, DRA-EXT-50, DRA-EXT-53, DRA-EXT-56, DRA-STO-107, DRA-STO-108, DRA-STO-109, DRA-STO-11, DRA-STO-22, DRA-STO-23, DRA-STO-27, DRA-STO-31, DRA-STO-36, DRA-STO-43, DRA-STO-77, DRA-STO-83, DRA-STO-88, DRA-STO-96, DRF-EXT-35, DRF-STO-34, DRR-EXT-43, DRR-EXT-44, DRR-STO-24, DRR-STO-25, DRR-STO-27, DRR-STO-30, DRR-STO-31, DRR-STO-36 and DRS-STO-11.
   - 23 of the 34 are single-holder permission or scope rows. They are the 1 in 5 the coordinator asked for, of 89.
   - 30 of the 34 held as written. The four that did not:
     - DRA-EXT-36: Zid's holder is at DRA-ORD-12;
     - DRA-EXT-38: the wrong record for the constraint rules;
     - DRA-EXT-47: DR-PAY-2 named for store credit;
     - DRA-EXT-50: Zid's `third_vat_read` is held.
   - Every other single-holder permission and scope row was also read outside the sample. Its findings are counted under their checks: DRA-STO-40, DRA-STO-41, DRA-STO-50, DRA-STO-79, DRA-STO-81, DRA-STO-92, DRA-STO-115, DRA-EXT-34, DRA-EXT-48, DRA-EXT-51 and DRA-EXT-55.
4. **The answers:** every question section of the seven `notes.md`, against the rows each points to.
5. **Steering:** every row's text and every note was searched:
   - for words that frame a choice or a preference;
   - for names from outside the platforms.

   Nothing was found. The axes are written as each platform's place, with no ranking. Every `closes_by` is `capture`.
6. **Missed evidence:**
   - the misses files;
   - the extract rows left at their keys on the permission and scope lists;
   - the matrix rows for the scope lists of Salla, Zid and BigCommerce.

## The four axes (20 rows)

- **DR-STO-2: 10 rows (operating model, tenancy relation), all `inferred` but Zid's tenancy (`open`).** The statuses are right.
  - Three values claim more than their line states:
    - WooCommerce's operating model;
    - WooCommerce's tenancy, which cites a Blueprint import permission check;
    - BigCommerce's tenancy, whose account rows are held but not cited.
  - The other seven hold.
- **DR-EXT-5: 5 rows (extension locus), all marked `established`.** Each value is a reading beyond its quotes, so its status should be `inferred`, as the other axes' rows are.
  - The Shopify, Salla and Zid values say "apps outside the store". The class's own rows hold three kinds of extension that run inside the platform:
    - Shopify's functions (DRX-EXT-6, DRX-EXT-7, DRX-ORD-2, DRX-ORD-3, DRX-ORD-501 to DRX-ORD-505);
    - embedded apps (DRX-EXT-14, established);
    - Zid's storefront scripts (DRX-EXT-15).
  - WooCommerce's and BigCommerce's values hold.
- **DR-MKS-1: 5 rows (market scope), all `inferred`.** The statuses are right.
  - Four values carry clauses not on their cited lines:
    - Shopify's: on its cited page, at another line;
    - Zid's: on its cited page, at other lines;
    - Salla's and BigCommerce's: on no cited line.
  - WooCommerce's holds.

## The role rule

The rule is in [`roles.tsv`](../roles.tsv): STO and DR-EXT-5 are a platform-operated service's, and WooCommerce counts only on WooPayments evidence.

- **The 36 established rows of these hubs were checked:**
  - DR-STO-2, DR-STO-3 and DR-STO-1's DRR-STO-1 and DRA-STO-4;
  - the 28 other established STO rows (DRF-STO-13, DRF-STO-19, DRF-STO-21, DRR-STO-21 and 24 permission rows);
  - DR-EXT-5's DRE-EXT-23, DRE-EXT-24, DRX-EXT-14 and DRR-EXT-31.
- **Every one holds under the rule.**
  - WooCommerce counts toward `established` in two rows only, DRR-STO-1 and DRA-STO-4. Both cite WooPayments' own pages, which `domain_merge.woopayments()` confirms.
  - Elsewhere, WooCommerce is in a `role` group, or the row is established without it.
  - DRR-EXT-32's WooCommerce holder (its marketplace terms) is not WooPayments. That row is `varies` either way.

## The scope lists' gap (the coordinator's point 3)

| Platform | Where the list is | Scopes held | In any actor row | Gate this round's records, not written |
| --- | --- | --- | --- | --- |
| Salla | STO's extract: [`structures/salla/portal-app-scopes/partner@en`](https://github.com/Hamza-ye/observed-sa/tree/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/portal-app-scopes/partner@en) (24 areas) | 48 | 16 | 18 (6 in carts, shippings and special offers, which no Salla cell holds; `orders.read_write`; the rest `read_write` or `read` variants of areas held) |
| BigCommerce | matrix: `091-docs.bigcommerce.com` (`api-accounts.md`), L196–L271; STO's extract holds its 6 account rows from `001-docs.bigcommerce.com` | 60 | 11 | 32 (carts, checkouts, fulfilments, pickup methods, marketing, B2B companies, storefront tokens, the modify variants, and the account scopes on users, stores, apps and subscriptions), besides 4 payment scopes that are money's |
| Zid | no list: each API reference page states its operation's scopes; STO's extract holds 3 (pages 012, 049, 060) | 35 distinct keys | 6 | 24 (products, orders, customers, categories, inventories, abandoned carts, coupons and bundle offers, VAT, store details, business, identity, customer wallet); 5 others (loyalty, push notifications, countries) |

Shopify's list was in EXT-B's selection. Of its 61 scopes left at the list's key, 11 gate records or things this round holds (the Shopify row of the missed findings).

## Counts per check

| Check | wrong | unsupported | missing | Total |
| --- | --- | --- | --- | --- |
| basis | 14 | 1 | | 15 |
| meanings | 7 | 2 | | 9 |
| absent | | | | 0 |
| held | | | 4 | 4 |
| value | 12 | 16 | | 28 |
| answer | | 3 | | 3 |
| steering | | | | 0 |
| missed | | | 7 | 7 |
| **All** | 33 | 22 | 11 | 66 |

Status changes the corrections would make:
- **Established → open:** DRA-STO-56, DRA-STO-57 and DRA-STO-59. Salla's labels are its names.
- **→ disputed:** DRA-STO-12, DRA-STO-48 and DRA-STO-120 (now established or varies), and DRA-STO-40, DRA-STO-41 and DRA-STO-79 (now open). In each, Shopify or Zid states two different things of one permission.
- **Established → varies:** DRF-STO-19, if Salla's `user` is read as `differ`.
- **Open → inferred:** DRA-EXT-50, once Zid's cell is added.

## How far the rows can be relied on (a reading)

- **The single-holder rows are sound as records of what each platform lists.** Their cells cite the right keys, and the sample held 30 of 34.
- **The record, field, state and rule rows of DR-STO-2, DR-STO-3, DR-STO-5 and DR-EXT-4 are careful.** The three disputed rows (DRF-EXT-20, DRR-EXT-26, DRR-EXT-29) were found by their own run, and moves are written only where stated. The joins rest on descriptions. The exception is BigCommerce's store-cancellation topic, which the two parts read two opposite ways.
- **The permission rows' joins are weaker than their statuses say.**
  - Every `declared meaning` group there rests on display names:
    - Salla's labels are its names, mechanically;
    - Zid's own description field is empty for 187 of its 215 permissions;
    - Shopify's tree gives titles like "View" and "Export".
  - Shopify's schema describes some of the same permissions differently from the tree.
  - The 24 established permission rows are best read as "the platforms list a permission of this name on this record", not as a shared declared meaning. Three of them fall to open even under the current rule.
- **The scope rows are the least complete part of the two hubs.**
  - They hold Shopify's list well. For the other three, the cells come from one install delivery and one install view.
  - The three lists held for them (Salla's 48, BigCommerce's 60, Zid's 35 per-operation keys) go almost unused: 33 of 143 appear in any row.
  - So a `not held` in a scope row's Salla, Zid or BigCommerce cell says nothing about the platform.
  - Two hubs name the same records two ways: STO by the CAT, INV, CUS and CFG ids, EXT-B by platform types.
- **The axes are usable as a lens once DR-EXT-5's five rows are marked `inferred`, and its values cover the extension inside the platform that the class's own rows hold.**
