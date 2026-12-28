# DR-MKT-2, the code a buyer enters, held apart from its discount (part MKT, run sheet [`DR-run-mkt.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-mkt.md))

Rows: DR-MKT-2 (record), DRF-MKT-27 to DRF-MKT-30, DRE-MKT-6, DRE-MKT-7, DRX-MKT-5, DRT-MKT-8, DRA-MKT-1 (DRS-MKT-15 and DRR-MKT-16 moved to DR-MKT-1 after review).

## Identifiers used

- Shopify `DiscountRedeemCode` and `DiscountRedeemCodeBulkCreation`; the code discount types' `codes` and `codesCount`; the topics `discounts/redeemcode_added` and `/redeemcode_removed`, at their `WebhookSubscriptionTopic` values; the Function API's entered-code operations.
- Salla: `GET /coupons/codes` (the child coupons of a parent coupon, by `coupon_id`), its `ChildCouponCodes`, the answer of that call, and `POST /coupons`' group fields were read here; after review they are coupons' items, DR-MKT-1's (DRF-MKT-26, DRF-MKT-34, DRF-MKT-35).
- Salla, Zid, WooCommerce and BigCommerce: no code apart from its coupon is held: the coupon carries its own code (DRF-MKT-26, DR-MKT-1). Their cells here are `not held`, except where they hold the buyer's act of entering a code (DRA-MKT-1) and the store's setting for it (DRT-MKT-8).

## cap_ids (a reading)

`CM-MKT-002`.

## Counts

- Class items Shopify alone holds: 7 (DRF-MKT-27 to DRF-MKT-30, DRE-MKT-6, DRE-MKT-7, DRX-MKT-5; after review), and the record itself.
- Extract rows: 30 cited here (see DR-MKT-1's notes for the part's total). Left: `DiscountRedeemCode.id` and `asyncUsageCount`, the bulk creation's `id`, `codes` and `createdAt`, `ChildCouponCodes.id`, the codes answer's other members (type, currency, amount, dates: the parent coupon's terms repeated per code) and its pagination, `EnteredDiscountCodesAcceptOperation.codes`, `EnteredDiscountCodesRejectOperation.codes`, the delivery operations' copies of the entered-code operations, and the CLI rows of the two topics.

## Readings, for the review

- **Root types.** Shopify `DiscountRedeemCode`: "A code that a customer can use at checkout to receive a discount." Salla's child coupons, listed by `GET /coupons/codes` ("all the child coupons of the parent coupon"), are coupons, each answered with its own status and terms: DR-MKT-1's (DRF-MKT-35), not this record's (Corrections after review).
- **DR-MKT-2**: Shopify alone holds a code apart from its discount; the other platforms' cells are `not held` (after review).
- **DRF-MKT-27, DRF-MKT-28, DRF-MKT-30**: Shopify alone after review. Salla's coupon group, and the count and suffix it is created with, are DRF-MKT-34.
- **DRA-MKT-1**, `declared meaning: shopify, salla, woocommerce; role: zid, bigcommerce`, `same`: the buyer enters a code. Shopify at checkout; Salla in the cart (and at checkout, DRT-MKT-8); WooCommerce from the cart and checkout pages; Zid's applying method `CODE`; BigCommerce's coupons "for customers who enter a given code". The authority is not stated.
- **DRS-MKT-15** (a child coupon's status as one store's answer gives it) moved to DR-MKT-1 after review. No enum states a code's statuses.

## Statements read

Counted in DR-MKT-1's notes. Used here: SH-S-5978 and SH-S-5979 (through their enum twins, DRE-MKT-6, DRE-MKT-7); SA-E-e231b15c and SA-E-ec8b2d2d (DRT-MKT-8, DRA-MKT-1); WC-E-f244a1d8 (DRT-MKT-8, DRA-MKT-1). Left: Salla's coupon-group flag and plan pages (DRR-MKT-13 cites the flag), Zid's `promotions_analytics.number_of_discount_codes` and "Number of Discount Codes" plan feature (a count by plan, its value not held).

## Where "not stated" was written, after a search

- Salla, Zid, WooCommerce, BigCommerce: a code held apart from its discount (Salla's child coupons are coupons, DRF-MKT-35). Their coupon schemas hold the code as a field (DRF-MKT-26); their skeletons hold no code resource. Not held.
- How many codes a Zid, WooCommerce or BigCommerce coupon has: one code field per coupon in Zid's and WooCommerce's schemas; for BigCommerce, not stated.
- A code's states (Shopify): not stated.
- Who creates codes: Shopify names the app that created a code (DRF-MKT-29); the "who may" is the scope `write_discounts` (EXT-B's, DRA-EXT-44). Elsewhere not stated.

## The coordinator's questions

**2. How a code relates to its discount.** Shopify: codes are their own records, several per code discount, counted (DRF-MKT-28), created one by one or in bulk (DRF-MKT-30), each naming the app that created it (DRF-MKT-29), added and removed with their own events (DRE-MKT-6, DRE-MKT-7); an app's function may accept or reject codes a buyer entered (DRX-MKT-5). Salla: a coupon carries its own code and terms (DRF-MKT-26); a coupon may belong to a group of coupons, counted and created with a suffix that may hold no spaces or numbers (DRF-MKT-34, DRR-MKT-16), and a parent coupon has child coupons, each with its own code, status and terms (DRF-MKT-35, DRS-MKT-15): coupons, not codes held apart. Zid and WooCommerce: the coupon carries its own code and terms (DRF-MKT-26). BigCommerce: a coupon for a code (DRF-MKT-4, DRF-MKT-26); not stated further. Buyers may enter codes at checkout or in the cart where the store allows it (DRT-MKT-8, DRA-MKT-1).

The other questions are answered in DR-MKT-1's notes.

## Records proposed

None.

## Corrections after review

From the independent review ([`review/cnt-mkt-chn.tsv`](../../review/cnt-mkt-chn.tsv)); each finding's outcome is a row of [`review/cnt-mkt-chn-corrections.tsv`](../../review/cnt-mkt-chn-corrections.tsv).

- **A code apart from its discount is not a coupon that is a discount's child.** Salla's `GET /coupons/codes` returns "all the child coupons of the parent coupon", and its answer gives each child its own id, code, status, type, currency, amount and dates ([`raw/runs/20261008T184128Z-journey-coupons-bulk-demo/responses/0045.json`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261008T184128Z-journey-coupons-bulk-demo/responses/0045.json) at [`ef100c5d`](https://github.com/Hamza-ye/observed-sa/commit/ef100c5dc6274cbbdd3628d140e7c83de50257e6)). Those are coupons with their own terms, which the run sheet reads in DR-MKT-1. So:
  - DR-MKT-2's Salla cell is `not held`, and so are DRF-MKT-27's, DRF-MKT-28's and DRF-MKT-30's;
  - a child coupon's code joins DRF-MKT-26 (the code a coupon carries);
  - DRF-MKT-34 (DR-MKT-1) holds a coupon's membership in a group (`is_group`, `group_name`, `group_coupons_count`) and the group fields of `POST /coupons`, which DRF-MKT-28 and DRF-MKT-30 had joined with Shopify's codes;
  - DRF-MKT-35 (DR-MKT-1) holds a parent coupon's child coupons;
  - DRS-MKT-15 and DRR-MKT-16 move to DR-MKT-1 with their ids.
- **DRF-MKT-28.** Shopify's `codes` is "A list codes that customers can use to redeem the discount."; Salla's `is_group` is "Whether or not the Coupon is part of a group of Coupons". A discount's list of codes and a coupon's membership in a group are different items, now in different rows.
- **The answer** to question 2 is corrected above.
