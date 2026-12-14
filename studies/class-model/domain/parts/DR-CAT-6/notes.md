# DR-CAT-6, the subscription contract (part CAT, first run)

## Identifiers used

Shopify `SubscriptionContract`, `SubscriptionContractSubscriptionStatus`, `SubscriptionBillingPolicy`, `SubscriptionLine` (hops 1); its deliveries `subscription_contracts/create|update|activate|pause|cancel` and topics `subscription_contracts/expire|fail`; Salla `POST /admin/v2/subscriptions/{subscription_id}/charge`, `PUT` and `DELETE /admin/v2/subscriptions/{subscription_id}`, the topics `subscription.created|updated|cancelled`.

## cap_ids (a reading)

CM-SEL-001.

## Counts

- Rows: 1 record, 10 fields, 8 states, 7 events, 4 rules, 1 setting.
- Class items Shopify alone holds: 20 (DRF-CAT-50, DRF-CAT-51, DRF-CAT-53, DRF-CAT-54, DRF-CAT-56 to DRF-CAT-59, DRS-CAT-12, DRS-CAT-14 to DRS-CAT-17, DRE-CAT-27 to DRE-CAT-31, DRR-CAT-32, DRR-CAT-33).
- Extract rows: 40 cited here; the part leaves 7,112 distinct keys (DR-CAT-1's notes), among them the contract's discounts, billing attempts (DR-EXT-1's money events), projected totals and error types.

## Readings, for the review

- **Root types:** Shopify `SubscriptionContract`; Salla's subscription as its operations state it (no schema of its own is held). `role`, meanings `same`.
- **Who owns what:** a charge's order is DR-ORD's and its money DR-PAY's (DRF-CAT-52 points to the orders); the charge's success or failure is DRE-EXT-11, not written here.
- **`declared meaning`, `same`:** DRF-CAT-52 (Shopify's origin order and orders; Salla's charge "creates a final order"), DRS-CAT-13 (Shopify "ended by an unplanned customer action"; Salla "cancelled by the system or the user").
- **`role`:** Salla's states from its operations (DRS-CAT-11: "Updates payment method for an active subscription"; DRS-CAT-18: "Cancel an active subscription immediately"); Shopify's deliveries (DRE-CAT-25, DRE-CAT-26, DRS-CAT-18).
- **Moves:** DRS-CAT-16 to DRS-CAT-18 rest on Shopify's deliveries of one contract in sequence (active, paused, paused, active, cancelled) and, for DRS-CAT-18, on Salla's cancel operation. That a delivery shows the move is a reading.
- **DRT-CAT-5** cites one statement that states both the default and who enables it; an actor row for it would cite the same key, so the actor (the merchant or an authorized app) is in the setting's text.
- **Shopify's next billing date** "is managed by the apps" (DRF-CAT-57); no actor row is written for it.

## The coordinator's questions

**3. What a subscription adds.** Shopify: a contract with a customer, lines from selling plans, billing and delivery policies, a payment method, a delivery price, orders it creates (DRF-CAT-50 to DRF-CAT-59). Salla: a subscription charged, cancelled or given a new payment method through its operations (DRF-CAT-52, DRF-CAT-55, DRR-CAT-31), recurring payments disabled by default (DRT-CAT-5). WooCommerce: a premium extension (DRR-CAT-34). Zid: an app market category for bookings and subscriptions only (`ZD-I-0438`, not cited). BigCommerce: gateways that support recurring payments (its statements under CM-SEL-001, money's).

**4. States.** Shopify active, paused, cancelled, expired, failed (DRS-CAT-11 to DRS-CAT-15); Salla active and cancelled (DRS-CAT-11, DRS-CAT-13).

**"Not stated":** Salla's subscription fields (customer, lines, schedule); who pauses or resumes a Shopify contract; a subscription contract on Zid and BigCommerce.

## Records proposed

None.
