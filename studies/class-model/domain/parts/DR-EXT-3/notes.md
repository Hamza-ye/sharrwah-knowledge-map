# DR-EXT-3 an app's authority over money: notes

## Identifiers used

From `select/money.tsv`, part EXT:
- `scopes all` for each platform:
  - Shopify: dev-dashboard-scopes and admin-permission-tree;
  - Salla: portal-app-scopes and staff-permission-groups;
  - Zid: store-permissions;
  - WooCommerce: `WC_Install::get_core_capabilities`, read, not cited.
- `functions-graphql-schema/payment_customization/2026-10:*` (Shopify).
- Zid 029 and 040, for the scopes their operations state.
- Salla `GET /payment/methods`, for its scope.

Statements cited:
- SA-C-191/decides/SA-S-0185;
- ZD-C-071/decides/ZD-S-0870;
- SA-C-193/boundary/SA-S-1648;
- ZD-C-071/boundary/ZD-S-0073;
- SA-C-121/boundary/SA-S-5049;
- SA-C-121/decides/SA-S-3299;
- ZD-C-063/decides/ZD-S-0858;
- ZD-C-063/decides/ZD-S-0859;
- SA-E-35a61e11.

## cap_ids (a reading)

- CM-API-002 (app authorization);
- CM-API-003 (access scopes);
- CM-APP-001 (apps a store installs);
- CM-APP-005 (functions the platform hosts: the payment customization function);
- CM-PAY-019 (payment method rules written by apps);
- CM-CHK-004 (checkout extensions).

## Root types (a reading)

**Apps.**
- Shopify: the access scopes the Dev Dashboard offers an app.
- Salla: the Partners portal's scope areas, each `read` or `read_write`. Since the tools' fix, each scope is named by its area and option (`partner@en orders.read`), and the rows cite those names.
- Zid: the scopes each merchant API operation states in its description. No list of Zid's app scopes is in the selection.

**Staff.** Each platform's staff permission list: Shopify's admin permission tree, Salla's staff permission groups and Zid's store permissions.

**The app's extension point.** Shopify's payment customization function (its `Input` and its `Operation`).

## Readings to review

- **Bases, re-based per platform after the tools' fix of 13 December.** A `declared meaning` group is written only where two or more holders' own descriptions, or statement phrases, state the meaning. No `meanings` changed.
  - **DRA-EXT-10, `declared meaning: salla, zid`, `same` (now computes `established`).** Salla: "Merchants are asked to authorize you, as the service provider, to access only specific portions of their account." Zid: "The merchant will see the scopes that your application is requesting and approve (or decline)". Both statements say that the merchant grants the scopes an app asks for.
  - DRE-EXT-18 (`declared meaning: shopify, salla, zid`) and DRR-EXT-9 (`declared meaning: shopify, salla`) quote each holder's own description, but their meanings are `differ`, so they stay `varies`.
  - DRA-EXT-3 stays `role: salla, zid`, because the descriptions of Zid's two operations, which carry the page's markup, are not found by `quote_check.py`.
  - Every other multi-platform row is `role` for each holder. Scopes and permissions are joined by the action they name, never by their names. Their labels ("Orders", "Refund to original payment", "Request a Refund") name a permission and do not declare a meaning to join on.
- **Meanings, each a reading:**
  - DRA-EXT-3 is `differ`: Salla lists all available methods; Zid's two operations list payment methods and the enabled payment options.
  - DRA-EXT-4 is `same`.
  - DRA-EXT-8 is `differ`: Shopify's store credit and gift card transactions against Salla's customer wallet.
  - DRA-EXT-11 is `differ`: Zid's permission requests a refund, while Shopify's makes one. Salla's `order_refund_payment` is written in PAY's DRA-PAY-12 since the review (the run sheet: one platform item in one part).
  - DRA-EXT-13 and DRA-EXT-15 are Shopify's alone since the review. Zid's `orders.manage.payment.status` is OMM's (DRA-ORD-1, the order's payment status), and its `zidpay.view.deposits` PAY's (DRA-PAY-7, the payout).
  - DRA-EXT-14 and DRA-EXT-16 to DRA-EXT-18 are `same`.
  - DRE-EXT-18 is `differ`: Shopify fires when the scopes of an installation change; Salla when a scope is authorized; Zid when the merchant authorizes before installing.
  - DRR-EXT-9 is `differ`: an app's function in Shopify, a merchant's restriction in Salla.
  - DRT-EXT-2 is `same`.
  - The record row is `differ`.
- **Payouts and settlements are kept apart.** Shopify's payout scope (DRA-EXT-5) and Salla's settlements scope area (DRA-EXT-6) are separate rows. The operations that require Salla's settlements scopes state what they are, and DRA-EXT-6 cites them since the review: instant settlements, amounts a dropshipping app holds from the merchant's wallet for settlement, allowed only for dropshipping applications. They are a partner's holds, not the merchant's payouts, so they are not paired.
- **The staff rows** (DRA-EXT-11 to DRA-EXT-18) are on this record because the selection put the staff permission lists in EXT. They are a staff member's authority, not an app's.

## What the rows let a reader answer

**Question 3, the authority part.**
- *Shopify:* an app reads payouts, the payments account and its bank accounts, and disputes only with the scopes named in DRA-EXT-5 and DRA-EXT-7, each open. It reads orders, and is told of transactions, with `read_orders` (DRA-EXT-4). It writes payment customizations with their scopes (DRA-EXT-9, open), through a function that hides, moves or renames payment methods and sets payment terms (DRX-EXT-6, open).
- *Salla:* scope areas, each read or read and write, cover orders, transactions, settlements, payments and the customer wallet (DRA-EXT-4, DRA-EXT-6, DRA-EXT-8, DRA-EXT-3). The settlements scopes govern a dropshipping app's instant settlements on the merchant's wallet (DRA-EXT-6). An access token lasts 14 days (DRQ-EXT-6).
- *Zid:* scopes are stated per operation (DRA-EXT-3). The merchant approves the scopes an app requests (DRA-EXT-10).
- *WooCommerce and BigCommerce:* no app authority over money is held in these rows. That is true of the rows, not of the platforms (below).

**Question 1:** not answered by these rows.

Rows whose status is open: DRA-EXT-5, DRA-EXT-6, DRA-EXT-7, DRA-EXT-9, DRA-EXT-12, DRA-EXT-13, DRA-EXT-15, DRX-EXT-6, DRX-EXT-7, DRR-EXT-10 (each held by one platform; capture would close them).

## Class items Shopify alone holds

8: DRA-EXT-5, DRA-EXT-7, DRA-EXT-9, DRA-EXT-12, DRA-EXT-13, DRA-EXT-15, DRX-EXT-6, DRX-EXT-7.

## Extract rows left at their keys

This record cites 51 extract rows. The rest stay at their keys:
- Shopify's payment customization schema: 1,028 of 1,034.
- Shopify's Dev Dashboard scopes: 162 of 174.
- Shopify's permission tree: 134 of 143.
- Salla's scope rows: 65 of 72.
- Salla's staff permissions: 197 of 201.
- Zid's store permissions: 207 of 215.
- WooCommerce's capabilities: 20 of 20.

## What BigCommerce's and WooCommerce's cells reflect

- BigCommerce's and WooCommerce's cells in this record reflect the selection, not the platform. The selection took none of BigCommerce's 339 statements on the money capabilities and 4 of WooCommerce's 767 (`select/money-PAY-misses.tsv`, `money-OMM-misses.tsv`, `money-EXT-misses.tsv`).
- So a `not held` in their cells, and any answer below that these rows hold nothing of them, says what the rows hold, not what BigCommerce or WooCommerce hold. Their statements were not read in this correction; a separate pass may read them.

## Proposed records

- **A staff member's authority over money.** The staff permission rows DRA-EXT-11 to DRA-EXT-18 would move to it, beside the store's owner (OMM's DR-STO-1).
- **The payment rule, or restriction.** Shopify's `PaymentCustomization`, Salla's payment restrictions (`/payments/rules`) and Zid's payment and shipping constraints (`settings/constraints/:type/:id`) are each stored with an identity. DRX-EXT-6, DRX-EXT-7, DRR-EXT-9, DRR-EXT-10 and DRT-EXT-2 would move to it.
