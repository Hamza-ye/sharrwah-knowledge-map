# DR-MKT-2, the code a buyer enters, held apart from its discount (part MKT, run sheet `DR-run-mkt.md`)

Rows: DR-MKT-2 (record), DRF-MKT-27 to DRF-MKT-30, DRS-MKT-15, DRE-MKT-6, DRE-MKT-7, DRX-MKT-5, DRT-MKT-8, DRR-MKT-16, DRA-MKT-1.

## Identifiers used

- Shopify `DiscountRedeemCode` and `DiscountRedeemCodeBulkCreation`; the code discount types' `codes` and `codesCount`; the topics `discounts/redeemcode_added` and `/redeemcode_removed`, at their `WebhookSubscriptionTopic` values; the Function API's entered-code operations.
- Salla `GET /coupons/codes` (the child coupons of a parent coupon, by `coupon_id`) and its `ChildCouponCodes`, the answer of that call, and `POST /coupons`' group fields.
- Zid, WooCommerce and BigCommerce hold no code apart from their coupon: the coupon carries its own code (DRF-MKT-26, DR-MKT-1). Their cells here are `not held`, except where they hold the buyer's act of entering a code (DRA-MKT-1) and the store's setting for it (DRT-MKT-8).

## cap_ids (a reading)

`CM-MKT-002`.

## Counts

- Class items Shopify alone holds: 4 (DRF-MKT-29, DRE-MKT-6, DRE-MKT-7, DRX-MKT-5).
- Extract rows: 30 cited here (see DR-MKT-1's notes for the part's total). Left: `DiscountRedeemCode.id` and `asyncUsageCount`, the bulk creation's `id`, `codes` and `createdAt`, `ChildCouponCodes.id`, the codes answer's other members (type, currency, amount, dates: the parent coupon's terms repeated per code) and its pagination, `EnteredDiscountCodesAcceptOperation.codes`, `EnteredDiscountCodesRejectOperation.codes`, the delivery operations' copies of the entered-code operations, and the CLI rows of the two topics.

## Readings, for the review

- **Root types.** Shopify `DiscountRedeemCode`: "A code that a customer can use at checkout to receive a discount." Salla: the generated codes of a group coupon, listed by `GET /coupons/codes` ("all the child coupons of the parent coupon"), each with an id and a code. `ChildCouponCodes` itself has no description, so the record cell cites the operation.
- **DR-MKT-2**, `declared meaning: shopify, salla`, `differ`: Shopify holds every code apart from its discount; Salla only a group coupon's generated codes, while a single coupon carries its code (DRF-MKT-26).
- **DRF-MKT-27, DRF-MKT-28**, `same`; **DRF-MKT-30**, `differ` (Shopify's bulk creation is a queued operation with counts of codes created and failed; Salla's group coupon is created with a count and a suffix).
- **DRA-MKT-1**, `declared meaning: shopify, salla, woocommerce; role: zid, bigcommerce`, `same`: the buyer enters a code. Shopify at checkout; Salla in the cart (and at checkout, DRT-MKT-8); WooCommerce from the cart and checkout pages; Zid's applying method `CODE`; BigCommerce's coupons "for customers who enter a given code". The authority is not stated.
- **DRS-MKT-15** is one store's answer (`status: active` for each generated code); no enum states a code's statuses.

## Statements read

Counted in DR-MKT-1's notes. Used here: SH-S-5978 and SH-S-5979 (through their enum twins, DRE-MKT-6, DRE-MKT-7); SA-E-e231b15c and SA-E-ec8b2d2d (DRT-MKT-8, DRA-MKT-1); WC-E-f244a1d8 (DRT-MKT-8, DRA-MKT-1). Left: Salla's coupon-group flag and plan pages (DRR-MKT-13 cites the flag), Zid's `promotions_analytics.number_of_discount_codes` and "Number of Discount Codes" plan feature (a count by plan, its value not held).

## Where "not stated" was written, after a search

- Zid, WooCommerce, BigCommerce: a code held apart from its discount. Their coupon schemas hold the code as a field (DRF-MKT-26); their skeletons hold no code resource. Not held.
- How many codes a Zid, WooCommerce or BigCommerce coupon has: one code field per coupon in Zid's and WooCommerce's schemas; for BigCommerce, not stated.
- A code's states (Shopify): not stated; Salla's only as answered (DRS-MKT-15).
- Who creates codes: Shopify names the app that created a code (DRF-MKT-29); the "who may" is the scope `write_discounts` (EXT-B's, DRA-EXT-44). Elsewhere not stated.

## The coordinator's questions

**2. How a code relates to its discount.** Shopify: codes are their own records, several per code discount, counted (DRF-MKT-28), created one by one or in bulk (DRF-MKT-30), each naming the app that created it (DRF-MKT-29), added and removed with their own events (DRE-MKT-6, DRE-MKT-7); an app's function may accept or reject codes a buyer entered (DRX-MKT-5). Salla: a single coupon carries its own code and terms (DRF-MKT-26); a group coupon generates a counted set of child codes with a suffix that may hold no spaces or numbers (DRF-MKT-28, DRF-MKT-30, DRR-MKT-16). Zid and WooCommerce: the coupon carries its own code and terms (DRF-MKT-26). BigCommerce: a coupon for a code (DRF-MKT-4); not stated further. Buyers may enter codes at checkout or in the cart where the store allows it (DRT-MKT-8, DRA-MKT-1).

The other questions are answered in DR-MKT-1's notes.

## Records proposed

None.
