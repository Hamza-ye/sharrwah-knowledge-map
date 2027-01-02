# Review of `mks` and `cfg`: notes

This is the independent review of the markets' records and the store's configuration records, read together as route B pairs them. It was made under [`briefs/DR-review.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-review.md) against the worktree at [`1ce61bd0`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/1ce61bd05f4792984ca487514c7d1579315d504e). The findings are in [`review/mks-cfg.tsv`](mks-cfg.tsv), one row per finding. This file says what was checked, how much of it held, and how far the rows can be relied on.

## What was reviewed

- **`mks`, run sheet [`DR-run-mks.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-mks.md):**
  - DR-MKS-1: only the markets run's rows. These are DRF-MKS-1 to 10, DRS-MKS-1 and 2, DRE-MKS-1 to 4, DRT-MKS-2 to 18, DRR-MKS-6 to 15, DRA-MKS-2 and DRQ-MKS-1, with that run's sections of `notes.md`. Money's rows and the [`references.tsv`](../references.tsv) rows were not re-reviewed.
  - DR-MKS-2 and DR-MKS-3: whole.
- **`cfg`, run sheet [`DR-run-cfg.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cfg.md):** DR-CFG-1 to DR-CFG-3, whole. They were read from their part folders, since the merged files at [`d3f75d77`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/d3f75d7733876429ec75fa2945dc2e54a829c845) don't hold them.

## What was read

- **The rules:**
  - [`briefs/DR-domain.md`](../../briefs/DR-domain.md);
  - [`briefs/DR-run-mks.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-mks.md) and [`briefs/DR-run-cfg.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cfg.md);
  - [`briefs/DR-domain-design.md`](../../briefs/DR-domain-design.md#3-what-a-row-holds), section 3;
  - [`parts/_template/EXAMPLE.md`](../parts/_template/EXAMPLE.md);
  - [`roles.tsv`](../roles.tsv).
- **The rows:** every file and `notes.md` of the six folders. Statuses were computed with `domain_merge.compute_status()` and the roles. `method/check_domain.py --part` gave 0 problems for each folder. Its notes are DR-MKS-1's statement shared with DR-STO-1, and the role rule's two demotions in DR-CFG-1.
- **The evidence, through the rows' keys:**
  - `method/domain_extract.py --show mks --part-name MKS` (2,279 rows) and `--show cfg --part-name CFG` (5,206 rows);
  - `extract/<platform>.tsv`;
  - `select/mks-MKS-*` and `select/cfg-CFG-*`;
  - [`select/complete-lists.tsv`](../select/complete-lists.tsv).
- **Sources read at their keys:**
  - observed-sh [`b22c71ed`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6) and [`e4984072`](https://github.com/Hamza-ye/observed-sh/commit/e4984072995bf730a98292a1903de1a49390229a): the plan feature set, the public pricing table, the admin router, and the shop request details;
  - observed-sa [`ef100c5d`](https://github.com/Hamza-ye/observed-sa/commit/ef100c5dc6274cbbdd3628d140e7c83de50257e6), [`b0bd0b16`](https://github.com/Hamza-ye/observed-sa/commit/b0bd0b16355f5a7de0358db4895f3e77c2e1fc96) and [`4ca2e896`](https://github.com/Hamza-ye/observed-sa/commit/4ca2e896a729215f422a137a364e7e9488610ba3): the settings answers, the event lists, the dashboard translations, the onboarding steps, the plans answer, and help article 755;
  - other-product-class [`0d79b794`](https://github.com/Hamza-ye/other-product-class/commit/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4): Zid's profile answer and plan policies; BigCommerce's plan table HTML and control panel configuration;
  - sharrwah-knowledge-map: BigCommerce's pages 022, 040, 043, 087 and 088; Zid's pages 070, 080 and 175;
  - the WooCommerce 11.2.1 release: the install routine, the coming-soon helper, the features controller and the REST permission functions.
- **Other parts' rows**, for check 6 and the answers: DR-STO-4 and DR-EXT-5. Rows the products, inventory and customers hubs hold were not counted as missed. None of them holds Salla's `scoped_prices` at this commit.

## What was checked, and how much

108 rows in the ten row files, and 10 qualities:

| Status (computed) | Rows |
| --- | --- |
| open | 65 |
| varies | 16 |
| established | 15 |
| inferred | 9 |
| disputed | 3 |

1. **Every join, without sampling: 69 rows.** These are:
   - every row with two or more holders;
   - every field of kind money, state or relation;
   - every state and event;
   - every row computed established, varies or disputed.

   Each basis was read against the holders' own descriptions, from the extract or the source, not their names. 15 findings came from it: 6 on basis and 4 on meanings, plus 5 held or absent cells found while reading the joins.
2. **Every `absent`: 8 cells**, Salla and Zid on DRE-MKS-1 to DRE-MKS-4. All of Salla's three event lists and Zid's webhooks page were read. The absences hold. One finding: Salla calls a scope a "branch (scope)" in its API, and the run did not search under that name.
3. **A sample of the rest:**
   - **The pool:** 39 rows, all open single-holder settings, rules, actors and extension points. The inferred rows are all joins, so all were read in check 1.
   - **The sample:** seed `20261214` drew 8 rows (`random.seed(20261214); random.sample(pool, 8)`): DRR-CFG-12, DRR-MKS-13, DRR-MKS-15, DRR-MKS-7, DRT-MKS-15, DRT-MKS-5, DRT-MKS-8 and DRT-MKS-9.
   - **What held:** all 8 cells say what their evidence says, and none marked `not held` was found held. DRT-MKS-15 has a steering finding on its wording.
   - **Outside the sample**, while checking the answers and the five points, DRR-MKS-19, DRR-MKS-20 and DRQ-CFG-9 were read, and each has a finding.
4. **The answers: the six `notes.md` sections of this run.** There are 10 findings: 5 wrong, 3 missing and 2 unsupported.
5. **Steering:** every row's text and every answer. There is 1 finding: DRT-MKS-15 names WooCommerce's setting by the market it lacks. Otherwise the rows and answers state what the records hold, and frame no choice.
6. **Missed evidence:** the extracts' rows left at their keys, the misses files' counts, and the pages the rows already cite. There are 7 findings.

## Counts per check and verdict

| Check | Findings | wrong | unsupported | missing |
| --- | --- | --- | --- | --- |
| basis | 6 | 2 | 4 | 0 |
| meanings | 4 | 2 | 2 | 0 |
| absent | 1 | 0 | 0 | 1 |
| held | 4 | 4 | 0 | 0 |
| value | 7 | 2 | 3 | 2 |
| answer | 10 | 5 | 2 | 3 |
| steering | 1 | 0 | 1 | 0 |
| missed | 7 | 0 | 0 | 7 |
| **total** | **40** | **15** | **12** | **13** |

## The statuses the findings would change

| Row | Now | With the correction |
| --- | --- | --- |
| DRT-CFG-2 | established | open: BigCommerce's description only repeats the resource's name, and Salla holds a weight unit setting |
| DRS-CFG-2 | established | open: Shopify's "Paused" is a plan name, with no description |
| DRR-CFG-1 | open | varies: a new WooCommerce shop hides its store pages only |
| DRS-CFG-5 | inferred | varies: experimental and not released are different things |
| DRF-CFG-4 | disputed | inferred: the admin's price is per store, not a self-contradiction |
| DRR-MKS-10 | disputed | varies: Zid's own instance agrees with its help |

13 of the 15 established rows hold on their joins. They are DRF-MKS-1, 3, 4, 12, 13 and 15, DRS-MKS-1, DRT-MKS-2, 7 and 22, DRS-CFG-1, DRR-CFG-5 and DRR-CFG-6.

## The points the coordinator named

1. **The defects the configuration run reported in its sources:**
   - **BigCommerce's `plan-comparison`.**
     - Every cell that cites it was read against the table's HTML (`steps/004.html`): DRT-MKS-14 (/1), DRF-CFG-9 (/13), DRR-CFG-10 (/16), DRR-CFG-8 (/17), and DRF-CFG-4 and DRR-CFG-5 (meta.json). Each carries its own feature's values.
     - The misaligned items (/7 to /12) are cited by no row.
     - One notes sentence carries the wrong numbers: DRR-CFG-10's "4 to 15".
   - **`store-information/v2.md`.** Only DRT-CFG-1 cites it. Its phrase names a time zone without describing it, so it is a basis finding, with no change of status.
   - **Salla's `/settings` statements.** All 35 statements selected by that identifier are route patterns, and none is cited by any CFG row: checked by key.
   - **Zid's time zone.** Its key resolves to its row in [`extract/zid.tsv`](../extract/zid.tsv). That row is a field of Zid's store record (DR-STO-2's root type), with no description, so the role basis is right.
2. **The two self-contradictions.**
   - **Shopify's Basic price (DRF-CFG-4).** Both values are cited, but the reading doesn't hold. The same admin comparison answers $39 for the store signed up as located in the US, and that answer is not cited. The notes say it is.
   - **The countries Zid serves (DRR-CFG-11).** Both sides are cited, and `meanings` is `conflict`, as the rule requires. The pages' own dates (2023 and 2026) are not in the row. A third Zid statement with a cite key (ZD-S-0741) is not cited.
3. **"Not stated":**
   - **WooCommerce, who may change a setting:** stated. DRA-STO-79 holds `manage_woocommerce`, and the release checks it.
   - **BigCommerce, who may change the plan:** not stated, but EXT-B's DRA-EXT-64 holds an app scope that reads or cancels the account's subscriptions. The answer should name it.
   - **Shopify, who turns a feature on:** "not stated" should say that none of Shopify's 18 statements on CM-EVO-001 was selected.
   - **Zid, who turns a feature on:** not stated. Nothing held states it.
   - **Salla**, which the coordinator didn't name, has a dashboard tooltip telling the merchant to contact the account manager to enable markets.
   - **`fired_by` of DRS-CFG-1 to DRS-CFG-5:** no held item states an actor. Shopify's trial statement says the trial begins when the merchant opens the store, a reading the notes should give.
4. **The role rule.** Every established row of both hubs was checked against [`roles.tsv`](../roles.tsv):
   - MKS's witnesses are all five platforms. No MKS row is affected.
   - In CFG, no established row counts WooCommerce.
   - The two rows the rule demotes, DRF-CFG-1 and DRR-CFG-1, are demoted as the rule requires.
   - DRR-CFG-12's WooCommerce cell rests on WooPayments' own pages, which the exception covers. It has one holder, so the exception changes nothing.

   0 findings.
5. **Shape stated beyond the records.** Each of these states more than any record or statement here holds:
   - **DRR-MKS-20:** a relation. It ties "Required for markets" to the nameserver method, but the two labels are separate keys.
   - **DRR-MKS-19 and the two answers that repeat it:** a rule stated without its condition.
   - **DRS-CFG-2:** a state inferred from a plan name.
   - **DRT-CFG-4:** Salla's hiding, inferred from a step named launch.
   - **DRS-CFG-5:** two states joined by a label.
   - **DRQ-CFG-9:** an actor ("the site's operator turns it on").
   - **DRR-MKS-10, DRT-MKS-14's plan gate and DRR-CFG-10's notes:** a reading of Zid's `available_in` as "the plan the limit belongs to". Nothing held describes `available_in`, and the store's own policy contradicts that reading.

   No row writes a move. DRS-MKS-2 rightly writes none.

## How far the rows can be relied on (a reading)

- **The markets' rows can largely be relied on.**
  - Their joins rest on the platforms' own descriptions.
  - 10 of 10 established MKS rows hold.
  - Their faults are mostly gaps:
    - BigCommerce's channel and price list events and its channel statuses, held on pages the rows already cite;
    - Salla's API field for a market's price;
    - Shopify's per-plan market entitlements.
  - Two rules overstate their source: DRR-MKS-19 drops its condition, and DRR-MKS-20 pairs two labels.
  - The one dispute, DRR-MKS-10, rests on a reading of a field no source describes.
- **The configuration rows need more care.**
  - **Joins:** 2 of 5 established rows fall, DRT-CFG-2 and DRS-CFG-2.
  - **Cells:**
    - two Salla `not held` cells are held in the settings answer the part selected (DRT-CFG-3, DRT-CFG-2);
    - a shape says "null in every setting seen" where the same answer shows nine settings naming their feature (DRF-CFG-2).
  - **Notes:** three answers say "not stated" or "not held" where another hub's row or the release states it.
  - **The disputed rows:** one of the two, DRF-CFG-4, is a value that varies by store, not a contradiction.
  - **What holds well:**
    - the plan's qualities (DRQ-CFG-1 to 8);
    - the rate-limit rows (DRR-CFG-6 and 7);
    - the feature records' structure (DR-CFG-3, DRF-CFG-8 to 11).
- **Overall:** read CFG's `not held` cells as "not found by the run", not as "not held".
