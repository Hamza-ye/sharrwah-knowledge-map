# DR-CAT-6, the subscription contract (part CAT, first run)

## Identifiers used

Shopify `SubscriptionContract`, `SubscriptionContractSubscriptionStatus`, `SubscriptionBillingPolicy`, `SubscriptionLine` (hops 1); its deliveries `subscription_contracts/create|update|activate|pause|cancel` and topics `subscription_contracts/expire|fail`; Salla `POST /admin/v2/subscriptions/{subscription_id}/charge`, `PUT` and `DELETE /admin/v2/subscriptions/{subscription_id}`, the topics `subscription.created|updated|cancelled`.

## cap_ids (a reading)

CM-SEL-001.

## Counts

- Rows: 1 record, 10 fields, 8 states, 7 events, 4 rules, 1 setting (after the corrections below).
- Class items Shopify alone holds: 19 (DRF-CAT-50, DRF-CAT-51, DRF-CAT-53, DRF-CAT-54, DRF-CAT-56 to DRF-CAT-59, DRS-CAT-12, DRS-CAT-14 to DRS-CAT-17, DRE-CAT-27, DRE-CAT-28, DRE-CAT-30, DRE-CAT-31, DRR-CAT-32, DRR-CAT-33).
- Extract rows: 40 cited here; the part leaves 7,112 distinct keys (DR-CAT-1's notes), among them the contract's discounts, billing attempts (DR-EXT-1's money events), projected totals and error types.

## Readings, for the review

- **Root types:** Shopify `SubscriptionContract`; Salla's subscription as its operations state it (no schema of its own is held). `role`, meanings `same`.
- **Who owns what:** a charge's order is DR-ORD's and its money DR-PAY's (DRF-CAT-52 points to the orders); the charge's success or failure is DRE-EXT-11, not written here.
- **`declared meaning`, `same`:** DRF-CAT-52 (Shopify's origin order and orders; Salla's charge "creates a final order"), DRS-CAT-13 (Shopify "ended by an unplanned customer action"; Salla "cancelled by the system or the user", its documentation's event list); DRE-CAT-25, DRE-CAT-26 and DRE-CAT-29 (Shopify's topic descriptions in its schema, Salla's in its partner portal list).
- **`role`:** Salla's states from its operations (DRS-CAT-11: "Updates payment method for an active subscription"; DRS-CAT-18: "Cancel an active subscription immediately"); Salla's payment-method operation (DRF-CAT-55); Shopify's delivery (DRS-CAT-18).
- **Moves:** DRS-CAT-16 and DRS-CAT-18 rest on Shopify's deliveries of one contract in sequence (active, paused, paused, active, cancelled) and, for DRS-CAT-18, on Salla's cancel operation. That a delivery shows the move is a reading. DRS-CAT-17 (paused or failed → active) is also stated by `subscriptionContractActivate`: "Contract status must be either active, paused, or failed." No source here states the starting state of a pause (DRS-CAT-16).
- **DRT-CAT-5** cites one statement that states both the default and who enables it; an actor row for it would cite the same key, so the actor (the merchant or an authorized app) is in the setting's text.
- **Shopify's next billing date** "is managed by the apps" (DRF-CAT-57); no actor row is written for it.

## The coordinator's questions

**3. What a subscription adds.** Shopify: a contract with a customer, lines from selling plans, billing and delivery policies, a payment method, a delivery price, orders it creates (DRF-CAT-50 to DRF-CAT-59). Salla: a subscription charged, cancelled or given a new payment method through its operations (DRF-CAT-52, DRF-CAT-55, DRR-CAT-31), recurring payments disabled by default (DRT-CAT-5). WooCommerce: a premium extension (DRR-CAT-34). Zid: an app market category for bookings and subscriptions only (`ZD-I-0438`, not cited). BigCommerce: gateways that support recurring payments (its statements under CM-SEL-001, money's).

**4. States.** Shopify active, paused, cancelled, expired, failed (DRS-CAT-11 to DRS-CAT-15); Salla active and cancelled (DRS-CAT-11, DRS-CAT-13). Moves: active → paused (DRS-CAT-16), paused or failed → active (DRS-CAT-17), active → cancelled (DRS-CAT-18).

**Who pauses or resumes a Shopify contract.** An app with the scope `write_own_subscription_contracts`, for a user with the permission `manage_orders_information`: `subscriptionContractPause` and `subscriptionContractActivate` each "Requires `write_own_subscription_contracts` access scope. Also: The user must have manage\_orders\_information permission." ([`observed-sh@e4984072995bf730a98292a1903de1a49390229a:structures/shopify/dev-access-lines/shopify.dev_md/items.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/e4984072995bf730a98292a1903de1a49390229a/structures/shopify/dev-access-lines/shopify.dev_md/items.jsonl) /701 and /695). The customer, through the Customer Account API, which offers the same mutations with "Requires the `write_own_subscription_contracts` scope." (/1626 and /1623). The scope's row is EXT-B's, DRA-EXT-69 (DR-EXT-5); the permission is STO's (DRA-STO-16 names it for orders). These lines are outside the CAT selection.

**"Not stated":** Salla's subscription fields (customer, lines, schedule); a subscription contract on Zid and BigCommerce.

## Records proposed

None.

## Corrections after review

From the independent review ([`review/cat.tsv`](../../review/cat.tsv)); each finding's outcome is in [`review/cat-corrections.tsv`](../../review/cat-corrections.tsv).

- **DRE-CAT-25, DRE-CAT-26 and DRE-CAT-29.** Shopify is now cited by its schema's `WebhookSubscriptionTopic.SUBSCRIPTION_CONTRACTS_CREATE`, `_UPDATE` and `_CANCEL` ("Occurs whenever a subscription contract is created." / "is updated."; "Occurs when a subscription contract is canceled."), declared meaning with Salla. The deliveries the rows cited before (`subscription_contracts/create|update|cancel $`, files 0469, 0532 and 0546 of [`observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/webhook-deliveries/demo-fake-dev-store@2026-11-02-order-journeys/payloads.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/webhook-deliveries/demo-fake-dev-store@2026-11-02-order-journeys/payloads.jsonl)) stay at their keys. The same words are in the dev-access lines /243, /247 and /242. The review placed them one line too high, at /244, /248 and /243.
- **DRE-CAT-29, Salla.** `partner@en subscription.cancelled` (/76) moves here from the state, beside the cancel operation, which states "A webhook `subscription.cancelled` is emitted." The row's delivery terms already said so.
- **DRS-CAT-13, Salla** is now cited at its documentation's event list ([`docs-event-lists/recurring-payments.webhook-events`](https://github.com/Hamza-ye/observed-sa/tree/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-event-lists/recurring-payments.webhook-events) /3), whose words state who cancels. The cancel operation is DRS-CAT-18's.
- **DRS-CAT-17** now reads "paused or failed → active". It cites `Mutation.subscriptionContractActivate` beside the delivery, which states the failed → active move as well. The mutation is written in this row only.
- **DRF-CAT-55, Salla.** The cell names the operation "Updates payment method for an active subscription", in `role`. The checkout URL it answers with is not the payment method, and it is named only in the shape.
- **The answer** on who pauses or resumes a Shopify contract is corrected above. The review's line numbers for it (/702, /696, /1627, /1624) are one line too high: /702 is `subscriptionContractProductChange` and /696 `subscriptionContractAtomicCreate`.

## Sweep, 14 December

A sweep for three kinds of gap (absences a complete list shows, statements newly cited, the corrections' leftovers); each input and its outcome is a row of [`review/sweep-b.tsv`](../../review/sweep-b.tsv).

- **Absent from a complete list:** Zid's webhooks page lists no subscription event (DRE-CAT-25, DRE-CAT-26, DRE-CAT-29); the WC REST controllers name no subscription (DRF-CAT-52, DRS-CAT-13), within their bound: subscriptions come from an extension. These rows now vary.

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- The pointer to the scope `write_own_subscription_contracts` is now DRA-EXT-69 (DR-EXT-5), which holds it.
