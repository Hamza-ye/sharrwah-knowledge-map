# DR-EXT-1 the money events: notes

## Identifiers used

From [`select/money.tsv`](../../select/money.tsv), part EXT: `admin-graphql-schema/2026-10:WebhookSubscriptionTopic` (Shopify); `topics all` for Shopify, Salla, Zid and WooCommerce; the Shopify deliveries `order_transactions/create` (the others, `orders/paid`, `orders/create`, `tender_transactions/create` and `refunds/create`, were read but not cited); `zid topics all` (the webhooks page, 070). Salla's deliveries `order.updated` and `order.status.updated` were read; they carry the order's fields (OMM's), so no row cites them. BigCommerce: no event identifier is in the selection.

Statements cited: SA-C-192/reason/SA-S-5092; ZD-C-022/boundary/ZD-S-0074; ZD-I-0079; ZD-I-0081.

Added after the review: Salla's App Functions event list (`app-functions.supported-events`: Payment Info Entered, DRE-EXT-19; Order Payment Updated, in DRE-EXT-2); and, for WooCommerce, `wc_is_webhook_valid_topic` (includes/wc-webhook-functions.php L113) and `WC_Order::payment_complete` (includes/class-wc-order.php L186).

## cap_ids (a reading)

CM-API-008 (webhooks), CM-API-009 (webhooks set up in the admin), CM-API-010 (conditional webhooks), CM-APP-004 (app lifecycle events, for the app charge events). The rows cite the app-facing lists; the admin's own webhook lists (Shopify admin-webhook-topics, Salla dashboard-webhook-events) were read, not cited.

## Root types (a reading)

Shopify `WebhookSubscriptionTopic` (the Admin API's enum); Salla the Partners portal's event list ([`portal-webhook-events/partner@en`](https://github.com/Hamza-ye/observed-sa/tree/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/portal-webhook-events/partner@en)); Zid the webhooks page of docs.zid.sa (070); WooCommerce `WC_Webhook::get_default_topic_hooks`. The record row DR-EXT-1 names one money topic of each list beside Shopify's enum.

WooCommerce's topic-to-hook map is not a complete list of its topics: `wc_is_webhook_valid_topic` accepts any `action.woocommerce_*` or `action.wc_*` hook as a topic, and the release fires hooks the map does not name, such as `woocommerce_payment_complete`. Since the review its topics are `stated on a page` (DR-EXT-1, DRE-EXT-1, DRE-EXT-6), and no WooCommerce cell is absent from it.

## Readings to review

- Bases, re-based per platform after the tools' fix of 13 December (each holder in one group; a `declared meaning` group only where two or more holders' own descriptions state the meaning):
  - the record row DR-EXT-1 is `role` for all four holders: it groups different topics, so no description joins them;
  - DRE-EXT-1 and DRE-EXT-6 are `declared meaning` for Shopify, Salla and Zid, each topic's own description quoted in its extract row, and `role` for WooCommerce, whose topics carry no description;
  - DRE-EXT-2 is `declared meaning` for Shopify and Zid, and `role` for Salla and WooCommerce (since the review). Salla's topic is described as a payment method updated, which these notes read as joining by role. WooCommerce holds it by role through the hook fired when the order's payment completes, which an `action.woocommerce_payment_complete` topic would deliver; no such delivery was observed;
  - DRE-EXT-9 is `declared meaning` for Shopify and Salla, and `role` for Zid: of Zid's three statements only one describes its topic, and two (ZD-I-0079, ZD-I-0081) give the topic's name alone;
  - DRE-EXT-11 is `declared meaning` for Shopify and Salla, as before;
  - DRE-EXT-19 (Salla; Shopify since step 6, its web pixels event payment_info_submitted): the App Functions event Payment Info Entered, "Customer enters payment information", a step at checkout.
- Meanings (none changed in the re-basing):
  - DRE-EXT-1 `same`: each list's "order created" (Shopify "Occurs whenever an order is created", Salla "This event is triggered when an order has been created.", Zid "Triggered when a new order is created."). With the per-platform basis it computes `established` on the `declared meaning` group of Shopify, Salla and Zid.
  - DRE-EXT-2 `differ`: Shopify reports the order paid; Zid reports the payment status changing to `paid` or `unpaid`; Salla's `order.payment.updated` is described in the Partners list as "an order's payment method has been updated" and in the docs list as "an order payment has been updated". Joining Salla's topic here is a reading by role, its own descriptions quoted.
  - DRE-EXT-6 `differ`: Shopify a refund created; Salla an order refunded; Zid the payment status to `unpaid`, which includes `refunded` (DRQ-EXT-5); WooCommerce `order.updated`, fired by the hook `woocommerce_order_refunded`.
  - DRE-EXT-9 `differ`: Shopify reports the app charge updated; Salla and Zid report each step (started, renewed, refunded).
  - DRE-EXT-11 `same`: Shopify's subscription billing attempts and Salla's subscription charges, both described as a recurring payment succeeding or failing. Since the review, the transition no longer says whose subscription: Salla's descriptions do not state it.
- Absence: WooCommerce's cells in DRE-EXT-3, DRE-EXT-7 and DRE-EXT-8 are `not held` since the review, not absent: its topic map is not a complete list. Zid's cells in DRE-EXT-3 (`transaction`) and DRE-EXT-8 (`payout`) were `not held` in the first run only because Zid's complete lists overlapped. Re-judged against the webhooks page (070) alone, neither word is on it, so both cells are now absent from that list. The looked-for values (`order.paid`, `transactions`, `transaction`, `dispute`, `payout`, `PAYOUT`, `STORE_CREDIT`) are words in each list's own naming style. For Shopify's enum the check compares whole names only; I also searched the enum's values for the substrings PAYOUT and STORE_CREDIT and found none.

## The added pass (part OMX-b): readings, for the review

- **DRE-EXT-1**, BigCommerce joins the `declared meaning` group, `same`: `store/order/created`, "Fires when an order is created from the storefront, using the control panel, an app, or the API." (`BC-C-018/boundary/BC-S-0107`, a statement of the OMM file, whose event is this part's). It also fires for incomplete orders, "including failed payment and payment not processed orders": the order created doesn't mean paid on BigCommerce, as on the others.
- **DRE-EXT-2** (superseded by the whole review, below), BigCommerce by `role`, `differ` as before: `store/order/statusUpdated` "Fires only if the order status has changed", its example Pending to Awaiting Payment (`BC-C-018/boundary/BC-S-0108`). BigCommerce's payment states are values of the order's status (DRS-ORD-1), so a payment change arrives as a status change.
- **DRE-EXT-20** (Shopify): the four `finance_app_staff_member/*` topics: a staff member's access to the finance app granted, revoked, updated or removed, each requiring `read_financial_kyc_information` (DRA-STO-5).
- **Qualities:** how a delivery is verified, Shopify's HMAC signature and its delivery id for duplicates (DRQ-EXT-7) and WooCommerce's signature header, generated from the body in `WC_Webhook::deliver` (DRQ-EXT-8); BigCommerce blocklists a destination's domain for three minutes when its success ratio dips below 90% in a two-minute window (DRQ-EXT-9). A third statement on delivery, that a webhook is deactivated after 48 hours of retries (`BC-C-058/decides/BC-S-0318`), has no `cite_key`.
- **Already held, left:** WooCommerce's `order.created` and `order.updated` (fired by `woocommerce_order_refunded`) are in DRE-EXT-1 and DRE-EXT-6 from the release's topic map; Shopify's `orders/paid`, `app_subscriptions/update`, `app/scopes_update` and `finance_kyc_information/update` are in DRE-EXT-2, DRE-EXT-9, DRE-EXT-18 and DRE-EXT-17 from its enum.

## What the rows let a reader answer

**Question 1 (the money's path, where an event shows it).** For BigCommerce, the order created (DRE-EXT-1), which also fires for orders whose payment failed or was not processed, and the order's status changing (DR-ORD-1's DRE-ORD-2 since the whole review), its statuses carrying the payment's state. For Shopify, the events that mark each step are: the order created (DRE-EXT-1), a transaction created or its status updated (DRE-EXT-3), a tender transaction (DRE-EXT-4), and the order paid (DRE-EXT-2). One delivered sale transaction (DRE-EXT-5) shows kind `sale`, status `success`, through the test gateway `bogus`. For Salla and Zid, the order's created and payment events mark the steps (DRE-EXT-1, DRE-EXT-2); at Salla, the buyer entering payment information at checkout is an App Functions event (DRE-EXT-19). For WooCommerce, the order created (DRE-EXT-1), and the hook fired when the order's payment completes, which a topic `action.woocommerce_payment_complete` would deliver (DRE-EXT-2, held by role). Refunds are marked by DRE-EXT-6. Disputes have topics only in Shopify's enum (DRE-EXT-7). Shopify's, Salla's and Zid's lists have no topic for a payout (DRE-EXT-8, absent for each); nor do Salla's or Zid's lists have a transaction topic (DRE-EXT-3). For WooCommerce these are not absences: any `action.woocommerce_*` hook is a valid topic, and these rows hold none for a payout, a dispute or a transaction (DRE-EXT-8, DRE-EXT-7, DRE-EXT-3, WooCommerce not held). These events name no account or balance the money passes through; the payloads carry the order's fields, which are OMM's. For the provider's leg, see DR-EXT-2's notes.

**Question 3:** see DR-EXT-2's notes.

Rows whose status is open: DRE-EXT-4, DRE-EXT-5, DRE-EXT-10, DRE-EXT-15, DRE-EXT-16, DRE-EXT-17, DRE-EXT-20 (each held by one platform, the others not held; capture would close them).

## Class items Shopify alone holds

9 of this record's 19 event rows: DRE-EXT-3, DRE-EXT-4, DRE-EXT-5, DRE-EXT-7, DRE-EXT-10, DRE-EXT-15, DRE-EXT-16, DRE-EXT-17, DRE-EXT-20. Salla alone holds DRE-EXT-12 and DRE-EXT-13; DRE-EXT-14 and DRE-EXT-19 are Salla's and, since step 6, Shopify's.

## Extract rows left at their keys

Of the part's 5,591 extract rows (`domain_extract.py --show money --part-name EXT`, after the tools' fix), this record cites 39, and the whole part cites 143. 5,448 stay at their keys. Among them are:
- Shopify's delivery rows: 1,040 of 1,043.
- Salla's delivery rows: all 849.
- The admin-side and CLI topic lists: Shopify 99 + 230, Salla 63 + 58 + 76.
- The non-money topics of every list.

## What BigCommerce's and WooCommerce's cells reflect

- The first run read no BigCommerce statement and 1 of WooCommerce's on EXT's capabilities. The added pass read the 345 statements of [`select/money-EXT-statements.tsv`](../../select/money-EXT-statements.tsv) selected by rule (b′): BigCommerce 105, WooCommerce 150, Shopify 90. They serve DR-EXT-1, DR-EXT-2 and DR-EXT-3 together:
  - BigCommerce, 105: 2 filled a cell, 9 added rows, 94 left.
  - WooCommerce, 150: 2 filled a cell, 10 added rows, 138 left.
  - Shopify, 90: 3 filled a cell, 19 added rows, 68 left.
  A statement cited under two capabilities is two rows of the file, and is counted twice. Two BigCommerce statements of the OMM file (`BC-S-0107`, `BC-S-0108`) filled this record's cells; they are counted in DR-ORD-1's notes.
- In this record: BigCommerce now holds DRE-EXT-1 (DRE-EXT-2's topic moved to DRE-ORD-2 after the whole review) and a delivery bound (DRQ-EXT-9); WooCommerce a delivery signature (DRQ-EXT-8). BigCommerce's statements name no transaction, refund, dispute or payout topic: its `not held` cells in DRE-EXT-3 and DRE-EXT-6 to DRE-EXT-8 say that of its statements read, not of its topic list, which is not in the selection.
- Left: the statements on webhooks at large (their APIs, delivery endpoints, limits, the default scope, the deletion on uninstall, the delivery-exception hook) and the non-money topics of WooCommerce's map (coupon, customer and product topics).

## Proposed records

None for this record. Shopify's disputes (DRE-EXT-7) report a record that belongs to PAY, if PAY holds one.

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- DRE-EXT-11: Zid `subscription.charge`, absent from its merchant event list (webhooks page, L26 cited): the list holds no subscription or recurring-payment event; its app subscription events (025) are the app's own billing. Status: established to varies.

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **DRE-EXT-2:** BigCommerce's `store/order/statusUpdated` is described as firing "only if the order status has changed", any status. It now sits in DR-ORD-1's DRE-ORD-2 (the order's status changes), where its description joins Zid's `order.status.update`. The merge lets a key be written once in events, so DRE-EXT-2 no longer cites it and leaves BigCommerce `not held`; a payment change at BigCommerce arrives as one value of the order's status (DRS-ORD-1). DRE-EXT-2 keeps Shopify and Zid declared, Salla and WooCommerce by role, `differ`.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-LOY-001`: held by DRE-EXT-12 (Q3 rows SEL-02).
