# Independent review of custom data, discounts and the sales channel (`cnt`, `mkt`, `chn`)

Brief: [`studies/class-model/briefs/DR-review.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-review.md). Rows reviewed whole: DR-CNT-1, DR-CNT-2 ([`DR-run-cnt.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cnt.md)), DR-MKT-1, DR-MKT-2 ([`DR-run-mkt.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-mkt.md)), DR-CHN-1, DR-CHN-2 ([`DR-run-chn.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-chn.md)), read from their part folders at [`79e8bae4`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/79e8bae4a2d585e2734c6db2d645579d14a83f13). Findings: [`cnt-mkt-chn.tsv`](cnt-mkt-chn.tsv), one row each. Counts, ids and quotes are facts from the files and runs named; each judgement is marked *a reading*.

## What was run

- [`python3 -I method/check_domain.py --part <folder>`](../../../../method/check_domain.py) for the six folders: 0 problems each.
- The six parts merged with `domain_merge.merge()` into the scratchpad, to read each row's status: 6 records, 61 fields, 26 states, 20 events, 9 extension points, 16 settings, 40 rules, 13 actors, 1 quality. No role change is reported for these hubs: [`roles.tsv`](../roles.tsv) puts CNT, MKT and CHN under the commerce concepts, all five platforms witnessing.
- [`python3 -I method/check_domain.py`](../../../../method/check_domain.py) on the whole domain: no line names a CNT, MKT or CHN row, so no platform key is written twice.
- `method/domain_extract.py --show` for `cnt`/CNT, `mkt`/MKT and `chn`/CHN, for the items' own descriptions. These rows aren't yet in [`domain/extract/`](../extract).
- The admin schema at [`observed-sh@b22c71ed`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6), for enum values and descriptions: `MetafieldAdminAccess`, `MetaobjectAdminAccess`, `DiscountStatus`, `WebhookSubscriptionTopic`, `MetafieldOwnerType`.
- The complete lists the absent cells cite:
  - Salla's portal, dashboard and docs event lists at [`ef100c5d`](https://github.com/Hamza-ye/observed-sa/commit/ef100c5dc6274cbbdd3628d140e7c83de50257e6);
  - Zid's webhooks page (070) at [`d357efa7`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/d357efa720980729e3b5a08b75df82227e4fb80d);
  - the WooCommerce release's `src/` for channel controllers.
- The held pages behind cells that say "not stated":
  - BigCommerce 008 (store metafields), 022 (channel statuses) and 030 L9;
  - Salla help 019 L734.

## What was checked, and how much

| Check | Scope | Findings |
| --- | --- | --- |
| 1. Every join (basis, meanings) | All 124 rows that hold an item on two or more platforms, or are a field of kind money, state or relation, or are a state, an event, or a row computed established, varies or disputed. That includes all 23 established rows. | basis 7, meanings 5 |
| 2. Every `absent` | 18 rows, 30 absent cells. Each list was searched under every name found. | absent 3 (27 cells held up) |
| 3. Sample of `inferred` and `open` rows | 25 of 125 rows, seed `20261214` (Python `random.seed(20261214); random.sample(ids, 25)` over ids in file order) | Inside the sample: DRA-CNT-6 (value), DRF-MKT-26 (held), DRT-CNT-3, DRT-CHN-1 (value, the scope finding), DRT-MKT-1 (value) |
| 4. Answers | The six `notes.md`, every question | answer 6 |
| 5. Steering | Every row's text, the six notes, and a word search ("should", "recommend", "better", "choose", "lacks", "richer", "only Shopify", "merely") | 0 |
| 6. Missed evidence | The misses files (only Shopify has unselected statements: 260 on CNT, 196 on MKT, 168 on CHN; its schema is read whole), the extracts' rows left at keys, and the held pages | missed 4 |

The sampled rows are: DRA-CHN-2, DRA-CNT-5, DRA-CNT-6, DRF-CHN-6, DRF-CHN-7, DRF-CHN-10, DRF-CHN-12, DRF-CHN-13, DRF-CHN-14, DRF-CNT-2, DRF-CNT-3, DRF-CNT-12, DRF-MKT-26, DRR-CHN-3, DRR-CHN-9, DRR-CNT-13, DRR-MKT-10, DRR-MKT-12, DRS-CNT-1, DRS-CNT-2, DRS-MKT-3, DRT-CHN-1, DRT-CNT-3, DRT-MKT-1, DRT-MKT-6.

## Counts per check and verdict

| Check | wrong | unsupported | missing | All |
| --- | --- | --- | --- | --- |
| basis | 5 | 2 | 0 | 7 |
| meanings | 4 | 1 | 0 | 5 |
| absent | 1 | 2 | 0 | 3 |
| held | 3 | 0 | 0 | 3 |
| value | 5 | 5 | 0 | 10 |
| answer | 2 | 4 | 0 | 6 |
| steering | 0 | 0 | 0 | 0 |
| missed | 0 | 0 | 4 | 4 |
| **All** | **20** | **14** | **4** | **38** |

## The coordinator's points

**1. Ownership against the rest of the domain.** These held:
- **No platform key is written twice.** The whole-domain check names no CNT, MKT or CHN row.
- **The order's coupon items.** Shopify's `Order.discountApplications` and `Order.discountCodes`, WooCommerce's `coupon_lines` and `wc_order_coupon_lookup`, and Zid's `DefaultOrderSerializer.coupon` are written only in DRF-MKT-22.
- **The order's discount rows.** DRF-ORD-6, DRF-ORD-64 and DRE-ORD-10 are pointed to, not rewritten.
- **Products' publish rows.** DRF-CAT-2, DRF-CAT-42, DRF-CAT-61, DRE-CAT-5 to DRE-CAT-8 and DRE-CAT-21 are pointed to. `ResourcePublicationV2`'s fields are written only in DR-CHN-2.
- **BigCommerce's channel.** DR-CHN-1 adds only items no other part holds: the type, platform, external id, name, the two control-panel flags, `is_enabled`, and `connected`, `disconnected` and `requires_action`. With DRS-MKS-1, DRS-MKS-2 and DRS-MKS-6 to DRS-MKS-9, all nine values of page 001's status enum are held once.
- **The permission and scope rows** hold what the pointers say:
  - DRA-STO-126: Salla and Zid custom-field permissions;
  - DRA-STO-127: Shopify's metaobject permissions;
  - DRA-EXT-44: discount scopes of four platforms;
  - DRA-EXT-30: channel and publication scopes;
  - DRA-EXT-70: BigCommerce metafield scopes;
  - DRA-EXT-71: Shopify's metaobject scopes.

  DRA-STO-126 has no Shopify cell, so DRA-CNT-1's pointer covers only Salla and Zid. The CHN notes name the channel scopes as EXT-B's without naming DRA-EXT-30.

Against these:
- **One item is written twice under two keys.** Salla's per-market offer priority is in both DRT-MKT-1 and DRF-MKS-10.
- **One topic is held by no row.** Shopify's `publications/delete` is in no part (missed).

**2. The groupings.**
- **Definition with value** (*a reading*). DRF-CNT-4, DRF-CNT-6 and DRF-CNT-8 each join a definition's items with a value's, against the corrected sheet's "each has rows of its own".
- **Different kinds in one actor row.** DRA-CNT-2 joins an access level with a webhook's source line.
- **Coupon with code** (*a reading*):
  - DR-MKT-2 and DRF-MKT-27 join Shopify's redeem code with what Salla calls "child coupons", which its answer gives with their own status and terms;
  - DRF-MKT-28 joins a discount's list of codes with a coupon's membership in a group.
- **Channel with market.** No join is made. DRF-CHN-6 (`Channel.markets`) and DRF-MKS-2 (the market's channel condition) are two sides of the relation, written apart.

**3. Self-contradiction.**
- **Salla's coupon statuses.** By Salla's own words the two enums describe one item, so DRF-MKT-17's `conflict` holds:
  - the abandoned cart's `coupon` carries the coupon's `id` ("List of coupons can be found here");
  - its `status` is "The current condition or state of a coupon in Salla Store".

  But DRS-MKT-4 (`expired`) is established on the contested enum alone.
- **SpecialOffer's status.** The enum is `active | inactive`, while the description names "active, expired, or in a pending or inactive status". This is said in DR-MKT-1's notes, but not in DRF-MKT-17's text, as the brief requires.

**4. "Not stated" and `absent`.**
- **The absences that held.** Every Salla and Zid event absence held: no `metadata`, `metaobject`, `channel`, `specialoffer.deleted` or coupon create/update/delete event is in any of Salla's three lists, and Zid's page names no coupon, metafield or channel event. Shopify's `METAFIELDS_*` and `DiscountStatus.INACTIVE` are absent from the schema.
- **The three that didn't:**
  - WooCommerce's channel: the release holds marketing channels in the `wc-admin` API, outside the list's bound (wrong);
  - Salla's custom record type (unsupported);
  - Salla's publication (unsupported). The Merchant API list doesn't reach where Salla keeps custom data or its channels.
- **"Not stated" where held evidence states it:** BigCommerce's metafield key, namespace and value, in the example of page 008, which DRF-CNT-8 already cites.

**5. The role rule.** All 23 established rows pass it. Every holder counts under the commerce concepts, and each established group names Salla or Zid wherever either holds the item. No finding.

**6. Shape.**
- **Stated with no source:**
  - Zid's `logged` is read as "the buyer must be signed in" (DRF-MKT-10);
  - Salla's `Coupon.maximum_amount` is read as a cap on the discount (DRF-MKT-9);
  - seven settings are scoped "store" where the source sets each per definition, type or publication.
- **Supported by their sources:**
  - the moves DRS-MKT-13 and DRS-MKT-14 (`SCHEDULED`, "set to become active at a future date"; `startsAt`, "becomes active"; `EXPIRED`, "has reached its end date");
  - the one-to-one cardinalities of DRF-CNT-1 and DRF-CHN-14 (non-null single fields);
  - DRR-CHN-4's "channels column", which is in the help question it answers (019, the question just above L734).

## How far the rows can be relied on (*a reading*)

- **The sales channel's rows are the most reliable.** They are mostly single-holder and faithful to their sources. Their weak points are:
  - the WooCommerce absence, which makes the record `varies` on an unsupported basis;
  - one missing topic;
  - one answer about Zid that claims more than the rows.
- **The discount's rows** are broad and mostly well cited. Five of the 23 established rows rest on a join this review refutes or finds unsupported: DRF-MKT-1, DRF-MKT-9, DRF-MKT-27, DRF-MKT-28 and DRS-MKT-4. Read them as not settled until corrected. Four event and condition rows should read `differ`, not `same`.
- **The custom-data rows** are accurate item by item, apart from the two `PRIVATE` access values that contradict their action. Their joins mix the definition's items with the value's, so DRF-CNT-4, DRF-CNT-6 and DRF-CNT-8 don't yet answer Q1's "how the two relate" for any platform but Shopify. BigCommerce's value is held but written "not stated".
