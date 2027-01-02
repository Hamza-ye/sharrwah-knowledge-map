# DR-EXT-4 the webhook subscription and its delivery: notes

A grouping: each platform's subscription record stays apart, joined only on a basis. The money topics are DR-EXT-1's; this record states how a subscription is made, kept and delivered, not every topic.

## Identifiers used

From [`select/ext.tsv`](../../select/ext.tsv), part EXT-B:
- Shopify: `admin-graphql-schema/2026-10:WebhookSubscription` (hop 1), [`webhook-subscription-answers/demo-fake-dev-store@2026-11-02`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/webhook-subscription-answers/demo-fake-dev-store@2026-11-02) (the create, create-after-scopes and delete answers).
- Salla: `POST /webhooks/subscribe`, `GET /webhooks`, `PUT /webhooks/{id}`, `DELETE /webhooks/unsubscribe`, `GET /webhooks/events` (read, not cited); the answers `GET api.salla.dev/admin/v2/webhooks`, `POST` and `GET api.salla.dev/partners/v1/api/app/{id}/webhooks`, `.../webhooks/secret-regenerate`; the delivery `app.installed` (for the delivery's envelope).
- Zid: 014 (Create Webhook), 022 (Delete Webhook By subscriber), 032 (Health Summary), 055 (Recover Broken Webhooks), and the page `webhook-health-tracking` (069).
- WooCommerce: `WC_REST_Webhooks_Controller`, the table `wc_webhooks`, and `wc_get_webhook_statuses`.
- BigCommerce: the page `rest/integrations/webhooks.md` (061).

Beyond the extract (step 6, a source through a row's key): WooCommerce's [`includes/class-wc-webhook.php`](../../../../../evidence/product-class/woocommerce-11.2.1/files/includes/class-wc-webhook.php), the file DRQ-EXT-8 (DR-EXT-1) cites, for `WC_Webhook::deliver`, `WC_Webhook::failed_delivery` and `WC_Webhook::get_status` (DRS-EXT-7, DRS-EXT-8, DRE-EXT-21, DRQ-EXT-15 to DRQ-EXT-17); [`includes/rest-api/Server.php`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/dc5df8eaa8a54917e839de8d0c07c3089e17b1b1/evidence/product-class/woocommerce-11.2.1/files/includes/rest-api/Server.php#L84) L84 and [`includes/admin/settings/class-wc-settings-advanced.php`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/dc5df8eaa8a54917e839de8d0c07c3089e17b1b1/evidence/product-class/woocommerce-11.2.1/files/includes/admin/settings/class-wc-settings-advanced.php#L59) L59, the lines statements WC-S-0080 and WC-S-0025 cite, re-keyed as code items (the check reads every release key as code).

Statements cited: SH-S-0685, SH-S-0690, SH-S-0691, SH-S-0697, SH-S-1197, SH-S-1203, SH-S-1356, SH-S-6111, SH-S-7142, SH-S-7256; SA-S-0207, SA-S-0208, SA-S-3078, SA-E-f3a4f1c6; ZD-S-0880, ZD-S-0881; WC-S-0885; BC-S-0317, BC-S-0320, BC-S-0321, BC-S-0323. Their counts, with DR-EXT-5's, are in DR-EXT-5's notes.

## cap_ids (a reading)

CM-API-008 (webhooks), CM-API-009 (webhooks set up in the admin: DRA-EXT-21, DRT-EXT-5), CM-API-010 (conditional webhooks: DRF-EXT-18, DRR-EXT-28), CM-API-011 (privacy compliance webhooks: DRE-EXT-22, DRR-EXT-30), CM-API-006 (API versioning: DRF-EXT-17, DRR-EXT-27, DRQ-EXT-20 to DRQ-EXT-23).

## Root types (a reading)

- Shopify `WebhookSubscription` (Admin API); the Admin API's `webhookSubscriptionCreate` and `webhookSubscriptionDelete` answers as instances.
- Salla the merchant API's `Webhook` (`POST /webhooks/subscribe`), a store's webhook. Apart from it, the Partners portal keeps an app's own webhook URL, secret and events (`partners/v1/api/app/{id}/webhooks`, seen), which DRX-EXT-11 holds; the two are not joined.
- Zid `WebhookPresenter` (`POST /v1/managers/webhooks`), a store's webhook registered by an app.
- WooCommerce the REST webhook (`WC_REST_Webhooks_Controller::get_item_schema`), stored in `wc_webhooks`.
- BigCommerce the Webhooks v3 page, whose extract holds only the delivery's fields (producer, hash, created_at, store_id, scope, data). No BigCommerce subscription field is in the selection, so its subscription cells are `not held` for that reason.

The record row is `role` for all five and `differ`.

## Readings to review

- **Bases.**
  - `declared meaning` groups, each holder's own description quoted in its extract row or statement: DRF-EXT-11 (Shopify, Salla, Zid), DRF-EXT-12 (all four holders), DRF-EXT-17 (Shopify, Salla), DRF-EXT-18 (Shopify, Salla, Zid), DRS-EXT-6 (Salla's "active webhooks", Zid's `active`), DRS-EXT-8 (Zid's `broken`, WooCommerce's `failed_delivery` docblock: "automatically disable the webhook"), DRX-EXT-10 (all five).
  - `role` for every other holder: WooCommerce's `topic` ("Webhook topic.") and `status` ("Webhook status.") name the item without a meaning; BigCommerce's page rows give a type and an example only; Salla's `security_strategy` and `secret` are described by validation strings; the delivery fields (DRF-EXT-21, DRF-EXT-22) are seen, not described.
- **Meanings.**
  - `same`: DRF-EXT-11, DRF-EXT-12, DRF-EXT-18 (each filters which events are delivered; the shapes differ), DRF-EXT-21, DRF-EXT-22, DRS-EXT-6, DRS-EXT-8 (delivery suspended after failures; thresholds differ: Zid 30 in a sliding hour, WooCommerce more than 5 consecutive, DRQ-EXT-16), DRX-EXT-10, DRX-EXT-11 (an app declares its subscriptions in its own configuration: Shopify's `shopify.app.toml` for the compliance topics, Salla's Partners portal; a reading), DRA-EXT-21.
  - `differ`: the record row, DRF-EXT-13, DRF-EXT-15 (Zid's count in a sliding hour, its notification column "Total failure count"; WooCommerce's consecutive count), DRF-EXT-16 (Basic authentication, a token or signature with Salla's custom headers, a body hash), DRF-EXT-17 (an API version handle against a webhook version 1 or 2), DRF-EXT-19 (an app against a user), DRS-EXT-7, DRE-EXT-21, DRR-EXT-22 (Shopify refuses a second subscription to a topic at one address; Salla updates or restores), DRR-EXT-23, DRR-EXT-27.
- **A platform contradicting itself** (`conflict`, each source cited):
  - DRF-EXT-20, Zid: `original_id` is "A unique identifier for the app that created this webhook." in the request and "Identifier of the related resource for the webhook event." in the response. In the same response, `store_id` is described as "A unique identifier for the app that created this webhook.", not cited (no row reads it).
  - DRR-EXT-26, Salla: the create operation says the URL "**must** accept `POST` requests", the update operation "`PUT` requests".
  - DRR-EXT-29, Zid: the page says a broken webhook is recovered with a new target URL that the partner provides, and that Zid soft-deletes it and creates a new one; operation 055 says it updates outdated target URLs to "the currently configured and valid endpoint URL for the application". The page's card also names the path `/manager/v1/webhooks/recover`, its API reference `/v1/managers/webhooks/broken/recover`.
- **Moves.** Written only where a source states them: WooCommerce active → disabled in `WC_Webhook::failed_delivery` (DRS-EXT-8); Zid broken → a new healthy webhook by recovery (DRS-EXT-10, DRR-EXT-29). The page's bullets under "How Failures Are Counted" (10 failures → degraded, 30 → broken, a success → healthy) and "the webhook remains broken until you explicitly recover it" are not page items the extract keys, so no row cites them; the table rows DRS-EXT-8 to DRS-EXT-10 state each state's threshold.
- **fired_by.** Written as the sources state it: Zid's "automatically monitors" (the platform), WooCommerce's `failed_delivery` and "paused by admin", Salla's unsubscribe operation (the app). Elsewhere empty.
- **Shopify's instance rows.** DRR-EXT-22 cites the create-after-scopes answer, where 40 of 59 aliases answer "Address for this topic has already been taken". The first create answer's "You cannot create a webhook subscription with the specified topic" (24 to 45 aliases a batch) is not cited: these notes read it as topics whose scopes were not yet granted, which the answer does not state.

## What the rows let a reader answer

**Question 1. How an app or another party subscribes, and how deliveries are made.**
- *Subscribing.* An outside service gives a URL and is told of events there, on all five (DRX-EXT-10, established). A subscription names its event (DRF-EXT-11, established; BigCommerce's delivery names it, DRF-EXT-21) and its destination (DRF-EXT-12, established on Shopify, Salla, Zid and WooCommerce). Shopify, Salla and Zid let it filter which events are delivered (DRF-EXT-18, established); Zid accepts conditions only for `order.create` and `order.status.update`, and Shopify requires a filter on its metaobjects topics (DRR-EXT-28). Shopify and Salla also let an app declare its subscriptions in its own configuration (DRX-EXT-11). A merchant sets webhooks up in the admin on Shopify, Salla and WooCommerce (DRA-EXT-21); on Salla only on the pro and special plans (DRT-EXT-5). The app scopes that gate it are DR-EXT-5's DRA-EXT-52 (Salla `webhooks.read_write`, Zid `third_webhook_read`, `third_webhook_write`, `webhooks.read_write`, BigCommerce the default scope); at Shopify each topic needs its own scope, and some topics only an app can subscribe to (DRR-EXT-25). Shopify refuses a second subscription to a topic at one address, while Salla updates or restores it (DRR-EXT-22). Salla and Zid remove subscriptions in bulk (DRR-EXT-23), and BigCommerce deletes an app's subscriptions when it is uninstalled (DRR-EXT-24).
- *Format.* WooCommerce sends an HTTP POST with a JSON body (DRQ-EXT-17). Salla's own two operations disagree on the request method the URL must accept (DRR-EXT-26, disputed). For BigCommerce, the delivery's envelope is producer, hash, created_at, store_id, scope and data (DRF-EXT-21, DRF-EXT-22), and BigCommerce delivers to more than one kind of endpoint (DRQ-EXT-19). For Salla, a delivery carries event, merchant, created_at and data (DRF-EXT-21, DRF-EXT-22). The version that shapes a delivery: Shopify an API version inherited from the app, Salla version 2 unless 1 is asked, WooCommerce a stored api_version (DRF-EXT-17, DRR-EXT-27). Shopify's delivery format: not stated in these rows (`WebhookSubscriptionFormat` is left at its key).
- *Signing.* Zid sends Basic authentication from a username and password given at creation (DRF-EXT-16, DRQ-EXT-14). Salla uses a token or a signature with a secret, and sends the headers a subscription names, Authorization among them, with each delivery (DRF-EXT-16; DRQ-EXT-1 of DR-EXT-1). A partner can regenerate the secret its app's deliveries are verified with (DRA-EXT-22). WooCommerce sends a signature header from a secret (DRF-EXT-16; DRQ-EXT-8), and Shopify an HMAC (DRQ-EXT-7 of DR-EXT-1).
- *Retries and failures.* Zid retries three times, after 1, 5 and 15 minutes (DRQ-EXT-12), and tracks health: healthy, degraded at 10 failures in the past hour, and broken at 30 (DRS-EXT-8 to DRS-EXT-10, DRF-EXT-14, DRF-EXT-15). Once a webhook is broken, Zid drops its pending events (DRQ-EXT-13), emails the partner hourly (DRE-EXT-21), and recovers it only through a recovery that its own sources describe two ways (DRR-EXT-29, disputed). WooCommerce disables a webhook after more than 5 consecutive failures (DRS-EXT-8, DRQ-EXT-16) and fires an action when it does (DRE-EXT-21). A person can stop a webhook: WooCommerce pauses it, and Salla unsubscribes it (DRS-EXT-7). BigCommerce sends a separate deliveryException hook to another destination (DRE-EXT-21), and blocklists a failing domain for three minutes (DRQ-EXT-9 of DR-EXT-1). Salla keeps failed events in the partner's Webhooks Log (DRQ-EXT-18). For Shopify and Salla, how many times a delivery is retried is not stated in these rows. For BigCommerce, it is stated only by a statement with no cite key (below).
- *Ordering.* Not stated by any platform in these rows.
- *How deliveries are identified.* WooCommerce sends the webhook's id and a delivery id with each delivery (DRQ-EXT-15). Shopify sends `X-Shopify-Webhook-Id`, to ignore duplicates (DRQ-EXT-7 of DR-EXT-1). For Salla, Zid and BigCommerce it is not stated in these rows: BigCommerce's envelope has a `hash` field, but the page gives it no description, and it is left at its key.
- *Privacy compliance topics.* Shopify's three topics (DRE-EXT-22), which an app distributed through the App Store must answer (DRR-EXT-30). The other platforms hold none in these rows.

**Questions 2 and 3:** see DR-EXT-5's notes.

Rows whose status is open: DRE-EXT-22, DRR-EXT-25, DRR-EXT-30 (each held by one platform; capture would close them).

## Class items Shopify alone holds

3: DRE-EXT-22, DRR-EXT-25, DRR-EXT-30. Zid alone holds DRF-EXT-14, DRS-EXT-9, DRS-EXT-10; BigCommerce alone DRR-EXT-24; Salla alone DRT-EXT-5, DRA-EXT-22.

## Extract rows left at their keys

Of the part's 2,329 extract rows, this record cites 61, and DR-EXT-5 cites 69, for 130 in all. The other 2,199 stay at their keys. Of them, the ones this record leaves are:
- Shopify's subscription answers: 780 rows, all but one. They repeat one shape per alias, and include the 66 delete aliases.
- `WebhookSubscriptionTopic`'s values. They are DR-EXT-1's, apart from APP_UNINSTALLED (DRE-EXT-24).
- The value fields that no rule, state, event or actor row names: Shopify `name`, `includeFields`, `metafieldNamespaces`, `metafields`, `createdAt`, `updatedAt`, `format`, `legacyResourceId`; Salla `name`, `type`; Zid `store_name`, `store_url`, `doc`, `last_failed_at`, `last_success_at`, `broken_at`; WooCommerce `name`, `resource`, `event`, `hooks`, and the dates; BigCommerce `hash`, `created_at`, `data`.
- Error envelopes and pagination.

## Not held, where looked

- Shopify, a subscription status: `WebhookSubscription` has none. Retries and ordering: not in my extract or my statements; Shopify's skeleton was searched for `retry` and `retries` and holds none on webhooks.
- Salla, retries: only the feature flag `webhook-retry` (SA-E-14401946), read by its label; Salla's skeleton holds none on webhooks.
- BigCommerce, its subscription fields: no subscription answer or schema is in the selection.

Statements without a cite key that would matter here, not cited:
- BC-S-0318: a webhook is deactivated after its final retry, 48 hours after the first attempt, and the app's email is notified.
- WC-S-0683: the webhooks API creates, views, updates and deletes webhooks one at a time or in a batch.

## Proposed records

None.

## Corrections after review

As [`review/sto-ext-corrections.tsv`](../../review/sto-ext-corrections.tsv) lists them:
- DRF-EXT-16 now holds Salla's `Webhook.headers` and `Webhook.headers.Authorization` (the subscribe operation's own headers, "Details included in webhook requests, such as authentication and content metadata"), part of how a delivery is verified.
- Question 1 no longer answers Shopify's delivery format, which no row holds.

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- DRF-EXT-18: WooCommerce `webhook_filter`, absent from the webhooks controller; no `src/` controller holds webhooks. Established to varies.
- DRS-EXT-6 and DRS-EXT-8: Shopify `WebhookSubscription.status`, absent (WebhookSubscription has no status); DRS-EXT-8: Salla `deactivated`, absent from the webhook operations. Both established to varies.
- DRS-EXT-8: BigCommerce's cell from BC-S-0318 (deactivated after the final retry), in `declared meaning` beside Zid; WooCommerce's `disabled` restates its name and moves to `role`. DRQ-EXT-29 (new quality): the 48-hour retry window and the email to the app's registered address.
