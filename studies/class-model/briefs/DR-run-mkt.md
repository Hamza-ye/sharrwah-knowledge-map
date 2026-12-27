# Run sheet: discounts (`mkt`)

**Not a current instruction (27 December).** This brief was written before the frame now under change (`STATE.md`, "Resume here", item 0). Read it as a record; a step that runs it again first reviews it under the new frame.


Read with `DR-domain.md`, which this sheet completes. Selection: `select/mkt.tsv`, `select/mkt-parts.tsv`. The records are the coordinator's, and they govern the selection's `named_in`. Corrected after inspection DRE (`studies/class-model/inspection-DRE.md`).

## Parts and records

| Part | Records |
| --- | --- |
| `MKT` | DR-MKT-1 the discount: its kind, value, conditions, and the items and buyers it applies to, by code or automatic (a grouping: each platform's discount records stay apart, joined only on a basis). A coupon that carries its own terms is read here, whatever the selection's `named_in` says. DR-MKT-2 the code a buyer enters, where a platform holds it apart from its discount |

The same agent reads `chn` (`DR-run-chn.md`) in the same run, writing each part's folders under its own sheet.

## Who owns an item that touches two parts or hubs

- The order's discount total (DRF-ORD-6) and the line's discount and allocations (DRF-ORD-64) are the order's. Salla's `order.coupon.updated` (DRE-ORD-10) is the order's. Point to them.
- Which discount or code an order used was left by the order's run to the discount (DR-ORD-1's notes). That covers the order's coupon lines, Shopify's `DiscountApplication`, WooCommerce's coupon lines and `wc_order_coupon_lookup`, and Salla's `coupon.applied`. Write them here, as the discount's use, unless a part holds them: search first.
- A market's discounts (DRF-MKS-10) are the markets': point to them.
- Free shipping:
  - as a kind of discount, it is this part's;
  - the order's run left the free-shipping rules to the discount (DR-ORD-9's notes): Salla's free-shipping setting (statement SA-E-5935bc04, in `select/ord-ORD-B-statements.tsv`) and WooCommerce's free shipping method (`includes/shipping/free-shipping/class-wc-shipping-free-shipping.php`). Read them here at their keys;
  - a rate a shipping method already holds in DR-ORD-9 stays there.
- Bank offers, Zid's bundle offers and Salla's conditional offers are kinds of DR-MKT-1. Offer priority is a setting. Salla's `specialoffers/{id}/states` answer holds use counts and sales, not states.
- Cashback is not this part's.
- An app's discount logic that the platform runs (Shopify's discount functions) is an extension, in this part's `extensions.tsv`.
- Staff permissions are the store's (DR-STO-4) and app scopes the app installation's (DR-EXT-5). Those runs left the discount permissions and scopes at their keys (Salla's `specialoffers.*`, Zid's coupon and bundle-offer scopes among them): name each by its key, and say its row is STO's or EXT-B's.
- A plan policy or a feature flag that gates discounts is a rule of this part's record, as DRR-CAT-35 is of products'. The plan and the feature themselves are configuration's (DR-CFG-2, DR-CFG-3).
- Of the 142 statements selected by identifier, 94 are on other capabilities: Salla's `/coupons` names its dashboard's whole Marketing section, and Shopify's `Discount` matches an editions heading. Write from them only what concerns this part's records.

## What your rows should let a reader answer

For each question, where nothing you hold states it, write "not stated".
1. What does a discount hold, as each platform holds it: its kind, its value, the conditions it states, and what it applies to?
2. How does a code relate to its discount on each platform, and does a coupon carry its own terms? Where the records state how many codes a discount has, write it.
3. How do discounts combine, where the records state it?
4. What are a discount's states, and what moves it between them? Who creates and changes discounts? Which events report them?

## Measures

| Part | Records | Extract rows | Statements (by identifier / regional witness / all platforms (b'); without a cite key) | Estimate |
| --- | --- | --- | --- | --- |
| `MKT` | 2 | 1,700 | 424 (142 / 216 / 66; 5) | 20 to 35 million tokens |

- The counts are from `method/domain_extract.py --show` and `select/<selection>-<part>-statements.tsv` at the commit that carries this table.
- The estimate is *an assumption*: the formula from money's parts (about 10 million a part, 10 thousand a statement, 1.5 thousand an extract row) gives 17 million; the last parts measured ran 25 to 36 million.
- The coordinator counts each run with `method/count_tokens.py`.
- A statement without a cite key is not cited: if it matters, its key is named in `notes.md`.
- Gaps the selection found:
  - BigCommerce's promotions pages are short overviews, and its guide pages can't be selected;
  - Shopify's discount allocator function is held only at `unstable`.
  Where a gap leaves a cell empty, write `not held` and name the gap in `notes.md`.
