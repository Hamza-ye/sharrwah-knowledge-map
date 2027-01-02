# DR-ORD-3, the checkout or cart (a grouping; part ORD-A, run `ord`)

Each platform's records stay apart under this grouping, joined only on a basis.

## Identifiers used

- Shopify: `AbandonedCheckout`, `Abandonment` (admin-graphql-schema 2026-10); the Storefront API's `Cart`; the functions `cart_transform` and `cart_checkout_validation` (their inputs, results and operations); the deliveries checkouts/create, checkouts/update, carts/create, carts/update; the CLI topic checkouts/delete.
- Salla: `GET /carts/abandoned`, `GET /carts/abandoned/{cart-id}`, the Checkout API (`POST /generate`, `GET /{id}`, `POST /{id}/assign`, `POST /{id}/guest`); topics abandoned.cart, abandoned.cart.update, abandoned.cart.status.changed, abandoned.cart.purchased.
- Zid: 034 (List Carts), 065 (Validate Abandoned Cart Messages, not cited), the answers `GET hermod.zid.sa/v1/managers/store/abandoned-carts/` and checkout-constraints (an empty list, left); topics abandoned_cart.created and abandoned_cart.completed.
- WooCommerce: the table `woocommerce_sessions`; the Store API's cart routes and schemas.
- BigCommerce: the Carts and Abandoned carts pages (headings), and statements BC-C-014/boundary/BC-S-0086 and BC-C-015/boundary/BC-S-0091.
- Statements cited: BC-C-014/boundary/BC-S-0086, BC-C-015/boundary/BC-S-0091, ZD-C-100/decides/ZD-S-0965, SH-C-046/decides/SH-S-7484, SH-C-046/reason/SH-S-7489, SH-C-059/decides/SH-S-0750, SA-E-594c8762, SA-E-0691cff1, SA-E-0e79bbe8, SA-E-e657bf0a, SA-C-100/reason/SA-S-5139, and WooCommerce's guest checkout setting (WC-E-f3690d3b, WC-C-072/decides/WC-S-0928, cited at its lines).

## cap_ids (a reading)

CM-CHK-001 (checkout, DRT-ORD-15, DRR-ORD-23, DRR-ORD-24), CM-CHK-002 (cart, DRF-ORD-76, DRF-ORD-77, DRF-ORD-83, DRF-ORD-84, DRE-ORD-19, DRE-ORD-20), CM-CHK-005 (validation, DRX-ORD-3), CM-CHK-007 (abandoned carts and checkouts, DRF-ORD-78 to DRF-ORD-82, DRS-ORD-42 to DRS-ORD-44, DRE-ORD-21 to DRE-ORD-24, DRR-ORD-20), CM-CHK-008 (quick checkout, DRT-ORD-19), CM-CHK-010 (persistent cart, DRT-ORD-18), CM-CHK-011 (order limits, DRT-ORD-16, DRT-ORD-17, DRR-ORD-21, DRR-ORD-22).

## Counts

- Rows: 1 record, 9 fields (DRF-ORD-76 to DRF-ORD-84), 3 states (DRS-ORD-42 to DRS-ORD-44), 9 events (DRE-ORD-16 to DRE-ORD-24), 6 rules (DRR-ORD-20 to DRR-ORD-25), 5 settings (DRT-ORD-15 to DRT-ORD-19), 3 extension points (DRX-ORD-3 to DRX-ORD-5).
- Class items Shopify alone holds: 10 (DRS-ORD-43, DRE-ORD-16, DRE-ORD-17, DRE-ORD-18, DRE-ORD-20, DRR-ORD-22, DRR-ORD-23, DRR-ORD-37, DRT-ORD-17, DRX-ORD-3).
- Extract rows: by source (a reading) about 1,787; 63 are cited; about 1,724 stay at their keys: the Checkout API's cart components repeated by each of its six operations, the delivery rows of checkouts and carts, the functions' shop and localization inputs, Zid's notification-message validator (065), the storefront answers of Salla's and Zid's carts, and the Store API's address and image schemas.

## Readings, for the review

- The records under the grouping, kept apart: Shopify's `AbandonedCheckout` (a checkout the buyer left, with contact information), `Abandonment` (a customer's abandoned browse, cart or checkout, with its emails) and the Storefront API's `Cart` (a live cart); Salla's abandoned cart and the Checkout API's cart; Zid's abandoned cart; WooCommerce's session row and the Store API's cart; BigCommerce's carts (pages only). Basis `role`, meanings `differ`.
- `declared meaning`, `same`: DRF-ORD-78, DRF-ORD-79, DRF-ORD-81 (Zid's order id, joined by role), DRF-ORD-83, DRE-ORD-21, DRE-ORD-24.
- The grouping's basis, after review: `declared meaning: shopify, zid, bigcommerce; role: salla, woocommerce`, `differ`. Salla's `AbandonedCartDetails` is described only by its name, so Salla stays in role though its Checkout API cart is described.
- `differ`: DRF-ORD-77 (Shopify's abandoned checkout total includes shipping, taxes and tips; Salla's is the items' prices; after review all four described), DRF-ORD-80 (Shopify: browse, cart or checkout; Zid: the checkout step), DRF-ORD-82 (an email state against a count), DRS-ORD-42 (Salla's active abandoned cart, Shopify's abandonment types, BigCommerce's hour without change).
- Mixed or `role`: DRF-ORD-76 (after review `declared meaning: shopify, woocommerce; role: salla`), DRS-ORD-44 (Zid's completed phase is seen only in a count), DRE-ORD-19.
- DRT-ORD-15, after review `declared meaning: salla, woocommerce`, `same`: both let a buyer check out without an account.

## Records proposed

- Shopify's `AbandonedCheckoutLineItem` (the abandoned checkout's lines, DRF-ORD-76's target).
- BigCommerce's checkout and cart records, should its Carts and Checkouts pages be captured beyond their headings.

## The run sheet's questions, as the checkout and cart hold them

- **Question 1:** the order names the checkout it came from (DRF-ORD-53, Shopify and Salla); an abandoned cart names the order it became (DRF-ORD-81, Zid) or whether it was purchased (Salla) or completed (Shopify).
- **Question 2:** abandoned DRS-ORD-42 and purchased DRS-ORD-44; Shopify's browse abandonment DRS-ORD-43; the step reached DRF-ORD-80. The stated moves are BigCommerce's, abandoned an hour after the last change, and Shopify's, a checkout considered abandoned after more than 10 minutes incomplete (DRS-ORD-42, DRR-ORD-20). Events DRE-ORD-16 to DRE-ORD-24.
- **Question 3:** not stated for a cart.
- **Question 6:** DRR-ORD-20 to DRR-ORD-25, DRR-ORD-37 (Shopify validates and corrects checkout addresses where it can), DRT-ORD-16, DRT-ORD-17.
- **Question 7:** whether cash on delivery is offered at checkout is held only as plan policies and payment settings (DR-CFG's and money's): not stated on these records.

- Rows of these answers, rows whose status is open: DRS-ORD-43, DRS-ORD-44, DRE-ORD-16, DRE-ORD-17, DRE-ORD-18, DRE-ORD-19, DRE-ORD-20, DRE-ORD-23, DRR-ORD-22, DRR-ORD-23, DRR-ORD-24, DRR-ORD-37, DRT-ORD-16, DRT-ORD-17, DRX-ORD-3. DRF-ORD-76 is established since 27 December, when the Salla-or-Zid guard was removed ([briefs/DR-domain-design.md](../../../briefs/DR-domain-design.md#15-the-change-of-27-december-realization-and-three-rules-removed), section 15), and Salla's cell, in role, is read again in the migration.

## Corrections after review ([`review/ord.tsv`](../../review/ord.tsv), [`review/ord-corrections.tsv`](../../review/ord-corrections.tsv))

- DR-ORD-3, DRF-ORD-76, DRF-ORD-77: the descriptions now in the extract put BigCommerce, Zid or WooCommerce in the `declared meaning` group (statuses unchanged). Salla stays in role on DR-ORD-3: one of its two items is described by its name only.
- DRT-ORD-15: `declared meaning: salla, woocommerce`, now established.
- DRR-ORD-37 added: Shopify's checkout address validation (`SH-E-c18fcaca`), the review's missed item.

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- DRE-ORD-21 and DRE-ORD-24: Shopify `CARTS_ABANDONED` and `CHECKOUTS_COMPLETED`, absent from WebhookSubscriptionTopic. DRF-ORD-83: Shopify `AbandonedCheckout.source`, absent. Each established to varies.
- WooCommerce's cells of DRF-ORD-78, DRF-ORD-79, DRF-ORD-81 and DRF-ORD-83 stay `not held`: carts are the Store API's, outside the REST controllers list's bound.
- DRF-ORD-81: Salla's description restates its name; the row is `role` for all three, established to inferred.
- New: DRX-ORD-7, a partner's checkout extension that extends the shipping step (BigCommerce, BC-S-0101); DRR-ORD-38, the add-to-cart limit setting's recommended maximum from the store's sales history (Shopify, SH-S-7483).
- New rows whose status is open: DRR-ORD-38.
