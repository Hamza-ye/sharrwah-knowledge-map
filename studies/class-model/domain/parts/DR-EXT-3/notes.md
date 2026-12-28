# DR-EXT-3 an app's authority over money: notes

## Identifiers used

From [`select/money.tsv`](../../select/money.tsv), part EXT:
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
  - DRA-EXT-3 stays `role: salla, zid`, because the descriptions of Zid's two operations, which carry the page's markup, are not found by [`quote_check.py`](../../../../../method/quote_check.py).
  - Every other multi-platform row is `role` for each holder. Scopes and permissions are joined by the action they name, never by their names. Their labels ("Orders", "Refund to original payment", "Request a Refund") name a permission and do not declare a meaning to join on.
- **Meanings, each a reading:**
  - DRA-EXT-3 is `differ`: Salla lists all available methods; Zid's two operations list payment methods and the enabled payment options.
  - DRA-EXT-4 is `same`.
  - DRA-EXT-8 is `differ`: Shopify's store credit and gift card transactions against Salla's customer wallet.
  - The refund, marking-paid and payout permissions are no longer on this record (the whole review): refunds are DRA-PAY-12, marking an order paid DRA-ORD-1, viewing payouts DRA-PAY-7.
  - DRA-EXT-14 and DRA-EXT-16 to DRA-EXT-18 are `same`.
  - DRE-EXT-18 is `differ`: Shopify fires when the scopes of an installation change; Salla when a scope is authorized; Zid when the merchant authorizes before installing.
  - DRR-EXT-9 is `differ`: an app's function in Shopify, a merchant's restriction in Salla.
  - DRT-EXT-2 is `same`.
  - The record row is `differ`.
- **Payouts and settlements are kept apart.** Shopify's payout scope (DRA-EXT-5) and Salla's settlements scope area (DRA-EXT-6) are separate rows. The operations that require Salla's settlements scopes state what they are, and DRA-EXT-6 cites them since the review: instant settlements, amounts a dropshipping app holds from the merchant's wallet for settlement, allowed only for dropshipping applications. They are a partner's holds, not the merchant's payouts, so they are not paired.
- **The staff rows** (DRA-EXT-12, DRA-EXT-14, DRA-EXT-16 to DRA-EXT-18) are on this record because the selection put the staff permission lists in EXT. They are a staff member's authority, not an app's.

## The added pass (part OMX-b): readings, for the review

- **DRA-EXT-10**, Shopify joins the `declared meaning` group, `same`: "Merchants approve the scopes when they install it." (`SH-C-158/decides/SH-S-0755`).
- **DRA-EXT-4**, BigCommerce by `role`, `same`: the scope `store_v2_orders`, "View and modify orders" (`BC-C-018/boundary/BC-S-0106`, a statement of the OMM file, whose scope is this part's). Its orders API retrieves the order's transactions (DRF-ORD-18). It is a modify scope; the row's other holders' are read scopes too.
- **DRX-EXT-6**, WooCommerce by `role`, `differ`: the checkout block documents filtering the payment methods offered (`WC-C-087/boundary/WC-S-0784`, a link title). Shopify's function hides, moves or renames methods and sets payment terms; WooCommerce's statement names filtering only. The point is reworded from "an app's function" to "an extension".
- **DRX-EXT-9** (BigCommerce): its B2B Edition API enables, disables or updates a company's payment methods, within those the store enables (`BC-S-0193`, `BC-S-0195`). Not joined to DRX-EXT-6: it is set per buyer's company over an API, not computed at checkout.
- **DRA-EXT-20** (WooCommerce): the merchant generates an API key and enters it in the outside service (`WC-S-0888`, `WC-S-0921`). Not joined to DRA-EXT-10: no scopes are requested and approved. The key's permission levels, Read, Write and Read/Write, are in the release (`WC-S-0277` to `WC-S-0279`, in [`includes/admin/settings/views/html-keys-edit.php`](../../../../../evidence/product-class/woocommerce-11.2.1/files/includes/admin/settings/views/html-keys-edit.php)), but that view is included by a function in another file under a relative path, so [`domain_keys.py`](../../../../../method/domain_keys.py) can't resolve the key, and they are not cited.
- **Rules on scopes, each one platform's:** Shopify's apps read orders of the last 60 days unless granted `read_all_orders` (DRR-EXT-18); Shopify restricts some scopes and approves them before an app declares them (DRR-EXT-19); BigCommerce's store-level token and scopes can't be changed (DRR-EXT-20); at most 25 payment customization functions on a Shopify store (DRR-EXT-21); hiding methods in specific placements on Shopify Plus only (DRT-EXT-4).
- **Already held, left:** Shopify's `read_payment_customizations` and `write_payment_customizations` (DRA-EXT-9), `read_orders` (DRA-EXT-4) and what a payment customization does (DRX-EXT-6, DRR-EXT-9), all from the first run's extract rows.

## What the rows let a reader answer

**Question 3, the authority part.**
- *Shopify:* an app reads payouts, the payments account and its bank accounts, and disputes only with the scopes named in DRA-EXT-5 and DRA-EXT-7, each open. It reads orders, and is told of transactions, with `read_orders` (DRA-EXT-4). It writes payment customizations with the scopes of DRA-EXT-9. Its function hides, moves or renames payment methods and sets payment terms (DRX-EXT-6, `varies` since WooCommerce joined it).
- *Salla:* scope areas, each read or read and write, cover orders, transactions, settlements, payments and the customer wallet (DRA-EXT-4, DRA-EXT-6, DRA-EXT-8, DRA-EXT-3). The settlements scopes govern a dropshipping app's instant settlements on the merchant's wallet (DRA-EXT-6). An access token lasts 14 days (DRQ-EXT-6).
- *Zid:* scopes are stated per operation (DRA-EXT-3). The merchant approves the scopes an app requests (DRA-EXT-10), as on Salla and Shopify.
- *Shopify, besides:* an app reads orders of the last 60 days unless it is granted `read_all_orders` (DRR-EXT-18); some scopes need the platform's approval (DRR-EXT-19). The payments app's own scopes are in DR-EXT-2 (DRA-EXT-19), and the finance KYC scope in DR-STO-1 (DRA-STO-5).
- *BigCommerce:* an app views and modifies orders with `store_v2_orders` (DRA-EXT-4); a store-level token's scopes can't be changed (DRR-EXT-20); a business buyer's company's payment methods are set over an API (DRX-EXT-9), with no scope for it held.
- *WooCommerce:* the merchant generates an API key and enters it in the outside service (DRA-EXT-20); an extension can filter the payment methods offered in the checkout block (DRX-EXT-6). No scope narrower than the key is held in these rows.

**Question 1:** not answered by these rows.

Rows whose status is open: DRA-EXT-5, DRA-EXT-6, DRA-EXT-7, DRA-EXT-9, DRA-EXT-12, DRA-EXT-20, DRX-EXT-7, DRX-EXT-9, DRR-EXT-10, DRR-EXT-18, DRR-EXT-19, DRR-EXT-20, DRR-EXT-21, DRT-EXT-4 (each held by one platform; capture would close them).

## Class items Shopify alone holds

9: DRA-EXT-5, DRA-EXT-7, DRA-EXT-9, DRA-EXT-12, DRX-EXT-7, DRR-EXT-18, DRR-EXT-19, DRR-EXT-21, DRT-EXT-4. DRX-EXT-6 is no longer Shopify's alone. BigCommerce alone holds DRX-EXT-9 and DRR-EXT-20; WooCommerce alone DRA-EXT-20.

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

- The added pass read the 345 statements of [`select/money-EXT-statements.tsv`](../../select/money-EXT-statements.tsv) selected by rule (b′); its counts across DR-EXT-1 to DR-EXT-3 are in DR-EXT-1's notes.
- In this record:
  - BigCommerce: 3 statements used (DRX-EXT-9 from two, DRR-EXT-20), and its orders scope from the OMM file (DRA-EXT-4). Its statements on API accounts and app types (three kinds of API account; single-click and connector apps) name no money scope, and are left.
  - WooCommerce: 3 statements used (DRX-EXT-6, DRA-EXT-20). Its order capabilities (`capability: edit_{$capability_type}` and the like, 17 statements of the OMM file) are WordPress capabilities of the order post type, a user's, not an app's, and gate all of the order's editing; they are left.
  - Shopify: 5 statements used (DRA-EXT-10, DRR-EXT-19 from two, DRR-EXT-21, DRT-EXT-4), and one of the OMM file (DRR-EXT-18).
- So BigCommerce's and WooCommerce's cells here say what their statements hold, within the selection. A scope list of either is not in the selection; their `not held` cells in the scope rows say that.

## Proposed records

- **The API credential** (added pass): WooCommerce's REST API key, which the merchant generates with a permission level (DRA-EXT-20), and BigCommerce's API accounts, store-level, app-level and account-level, whose store-level token and scopes can't be changed (DRR-EXT-20). Each is stored with its own identity; DRA-EXT-20 and DRR-EXT-20 would move to it.

- **A staff member's authority over money.** The staff permission rows still here (DRA-EXT-12, DRA-EXT-14, DRA-EXT-16 to DRA-EXT-18) would move to it, with DRA-PAY-7, DRA-PAY-12 and DRA-ORD-1, beside the store's owner (OMM's DR-STO-1).
- **The payment rule, or restriction.** Shopify's `PaymentCustomization`, Salla's payment restrictions (`/payments/rules`) and Zid's payment and shipping constraints (`settings/constraints/:type/:id`) are each stored with an identity. DRX-EXT-6, DRX-EXT-7, DRR-EXT-9, DRR-EXT-10 and DRT-EXT-2 would move to it.

## Added by the coordinator after the store's and extension's review (14 December)

The review's scope findings ([`review/sto-ext.tsv`](../../review/sto-ext.tsv), findings 60 to 63) named scopes whose action is this part's rows; its corrections left them here, to this part. Added, each at its own line:
- DRA-EXT-3: BigCommerce `store_payments_methods_read` (091 L241).
- DRA-EXT-4: BigCommerce `store_v2_orders_read_only` (091 L236); Zid `orders.read`, at its List Orders page (039 L61).
- DRA-EXT-8: Zid `third_customer_wallet_write`, at its Credit Customer Wallet page (021 L22). Zid's `third_customer_wallet_read` is stated only on the cashback rules' pages, which are not a balance, so it stays at its key.
Each row's basis stays `role`, now naming the added platforms.

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

One action was held in two hubs three times, after money's corrections took one platform out of each shared row. Each action is now one row, the one its run sheet gives it to ([`DR-run-money.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-money.md): a refund is PAY's kind, the payout is PAY's, the order's payment status is OMM's), and the rows here are removed:
- **Refunds:** Shopify's `REFUND_ORDERS` and Zid's `zidpay.request.refunds` are now in DRA-PAY-12 (DR-PAY-1), beside Salla's `order_refund_payment`, Zid's `refund.zidpay.transactions` and WooCommerce's `edit_shop_orders`.
- **Marking an order paid:** Shopify's `MARK_ORDERS_AS_PAID` is now in DRA-ORD-1 (DR-ORD-1), beside Zid's `orders.manage.payment.status`.
- **Viewing payouts:** Shopify's `VIEW_PAYOUTS` is now in DRA-PAY-7 (DR-PAY-3), beside Zid's `zidpay.view.deposits` and `list.zidpay.deposits`.
Each kept row joins its holders by `role` (permission labels declare no meaning). The three removed ids are not reused.


## Capabilities added after Q3's rescoring ([`studies/class-model/q3/domain-rescore.md`](../../../q3/domain-rescore.md))

- `CM-LOY-001`: held by DRA-EXT-8 (Q3 rows SEL-02).
