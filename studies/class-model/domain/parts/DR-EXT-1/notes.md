# DR-EXT-1 the money events: notes

## Identifiers used

From `select/money.tsv`, part EXT: `admin-graphql-schema/2026-10:WebhookSubscriptionTopic` (Shopify); `topics all` for Shopify, Salla, Zid and WooCommerce; the Shopify deliveries `order_transactions/create` (the others, `orders/paid`, `orders/create`, `tender_transactions/create` and `refunds/create`, were read but not cited); `zid topics all` (the webhooks page, 070). Salla's deliveries `order.updated` and `order.status.updated` were read; they carry the order's fields (OMM's), so no row cites them. BigCommerce: no event identifier is in the selection.

Statements cited: SA-C-192/reason/SA-S-5092; ZD-C-022/boundary/ZD-S-0074; ZD-I-0079; ZD-I-0081.

## cap_ids (a reading)

CM-API-008 (webhooks), CM-API-009 (webhooks set up in the admin), CM-API-010 (conditional webhooks), CM-APP-004 (app lifecycle events, for the app charge events). The rows cite the app-facing lists; the admin's own webhook lists (Shopify admin-webhook-topics, Salla dashboard-webhook-events) were read, not cited.

## Root types (a reading)

Shopify `WebhookSubscriptionTopic` (the Admin API's enum); Salla the Partners portal's event list (`portal-webhook-events/partner@en`); Zid the webhooks page of docs.zid.sa (070); WooCommerce `WC_Webhook::get_default_topic_hooks`. The record row DR-EXT-1 names one money topic of each list beside Shopify's enum.

## Readings to review

- Bases: every `role` row (DR-EXT-1, DRE-EXT-1, DRE-EXT-6, DRE-EXT-9) is a reading: WooCommerce's topics carry no description of their own, and Zid's app events come from statements, so those rows cannot be `declared meaning`.
- Meanings:
  - DRE-EXT-1 `same`: each list's "order created".
  - DRE-EXT-2 `differ`: Shopify reports the order paid; Zid reports the payment status changing to `paid` or `unpaid`; Salla's `order.payment.updated` is described in the Partners list as "an order's payment method has been updated" and in the docs list as "an order payment has been updated". Joining Salla's topic here is a reading by role, its own descriptions quoted.
  - DRE-EXT-6 `differ`: Shopify a refund created; Salla an order refunded; Zid the payment status to `unpaid`, which includes `refunded` (DRQ-EXT-5); WooCommerce `order.updated`, fired by the hook `woocommerce_order_refunded`.
  - DRE-EXT-9 `differ`: Shopify reports the app charge updated; Salla and Zid report each step (started, renewed, refunded).
  - DRE-EXT-11 `same`: Shopify's subscription billing attempts and Salla's subscription charges, both described as a recurring payment succeeding or failing. That Salla's `subscription` is the buyer's subscription to the store is a reading from its place in the store's own webhook list; the row computes `established`, so the review should check this reading first.
- Absence: the looked-for values (`order.paid`, `transactions`, `transaction`, `dispute`, `payout`, `PAYOUT`, `STORE_CREDIT`) are words in each list's own naming style. For Shopify's enum the check compares whole names only; I also searched the enum's values for the substrings PAYOUT and STORE_CREDIT and found none.

## What the rows let a reader answer

**Question 1 (the money's path, where an event shows it).** For Shopify, the events that mark each step are: the order created (DRE-EXT-1), a transaction created or its status updated (DRE-EXT-3), a tender transaction (DRE-EXT-4), and the order paid (DRE-EXT-2). One delivered sale transaction (DRE-EXT-5) shows kind `sale`, status `success`, through the test gateway `bogus`. For Salla and Zid, the order's created and payment events mark the steps (DRE-EXT-1, DRE-EXT-2). Refunds are marked by DRE-EXT-6. Disputes have topics only in Shopify's enum (DRE-EXT-7). No list held has a topic for a payout (DRE-EXT-8, absent for Shopify, Salla and WooCommerce). These events name no account or balance the money passes through; the payloads carry the order's fields, which are OMM's. For the provider's leg, see DR-EXT-2's notes.

**Question 3:** see DR-EXT-2's notes.

Rows whose status is open: DRE-EXT-4, DRE-EXT-5, DRE-EXT-10, DRE-EXT-13, DRE-EXT-14, DRE-EXT-15, DRE-EXT-16, DRE-EXT-17 (each held by one platform, the others not held; capture would close them).

## Class items Shopify alone holds

8 of this record's 17 event rows: DRE-EXT-3, DRE-EXT-4, DRE-EXT-5, DRE-EXT-7, DRE-EXT-10, DRE-EXT-15, DRE-EXT-16, DRE-EXT-17. Salla alone holds DRE-EXT-12, DRE-EXT-13 and DRE-EXT-14.

## Extract rows left at their keys

Of the part's 5,495 extract rows (`domain_extract.py --show money --part-name EXT`), this record cites 39, and the whole part cites 132. 5,363 stay at their keys. Among them are:
- Shopify's delivery rows: 1,040 of 1,043.
- Salla's delivery rows: all 849.
- The admin-side and CLI topic lists: Shopify 99 + 230, Salla 63 + 58 + 76.
- The non-money topics of every list.

## Proposed records

None for this record. Shopify's disputes (DRE-EXT-7) report a record that belongs to PAY, if PAY holds one.
