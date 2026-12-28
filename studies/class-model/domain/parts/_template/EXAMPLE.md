# One filled row per file ([inspection-DRB.md](../../../inspection-DRB.md) DRB-4)

These rows show the form; each passes [`python3 -I method/check_domain.py --part`](../../../../../method/check_domain.py) (tested by [`method/test_domain_check.py`](../../../../../method/test_domain_check.py)). They are not findings: whether two platforms' meanings are the same, what closes an open row, and every wording is each row's own reading. Copy the form, not the content. Each row goes in its record's folder (`parts/<record id>/`); [`references.tsv`](references.tsv) in the folder of the record it rests on. A part writes no decision links: no `depends.tsv` (the merge ignores one, with a warning).

## The rules the check applies to every row

- **A platform cell** is `<the platform's own value> | <how held>`, or `<the platform's own value> | <how held> | <how realized>` where the platform holds the item another way than as the item itself (the kinds below; design, section 15). A holder realized through `an extension it names` or `outside the platform` isn't counted toward `established`. The value holds each of its evidence items verbatim, as the extract (`extract/<platform>.tsv`, column `item`) or the statements' `cite_key` gives it. An absent cell's value is the item looked for; its evidence cites a list of [`select/complete-lists.tsv`](../../select/complete-lists.tsv), which must not name that item.
- **Evidence** is ` ;; `-separated entries `<platform> <item> <- <key>`: the item verbatim, and its key in the form [`method/domain_keys.py`](../../../../../method/domain_keys.py) gives (copy it from the extract's `key` column, or a statement's `cite_key`). Every cell other than `not held` has an entry for its platform.
- **`vp_id`, `binding_time` and `settled_when` stay empty in this run.**
- **`meanings`** is required where two or more platforms hold the item, and refused where fewer do, with one exception: a platform contradicting itself. One holder whose cell cites two or more of its own keys stating different values takes `meanings` `conflict`, and the row is `disputed` (within one reference). `same` and `differ` stay refused below two holders.
- **`basis`** names its platforms, one group per basis: `declared meaning: shopify, salla; role: zid` (groups separated by `;`, platforms by `,`). Every platform it names holds the item, and wherever two or more hold it, each holder is in exactly one group. The row is established when one group of `standard`, `link` or `declared meaning` names two or more holders counted within their role, none of them realized through an extension or outside the platform, and `meanings` is `same`; inferred when every group is `role`.
- **Roles** ([`roles.tsv`](../../roles.tsv)): a row's role is the one listing its record, else its hub. Toward `established` a holder counts only where it is one of its role's witnesses, or meets the role's exception (WooCommerce on a platform-operated service's row: every WooCommerce evidence entry from WooPayments, its REST routes under `/wc/v3/payments`, its plugin's code, its `woopayments-*` onboarding structures, or its own documentation pages on woocommerce.com, by the page's URL). A holder outside its role keeps its cell and its place in the basis; it just isn't counted.
- **`declared meaning`** needs, for each platform of its group, the holder's own description: its extract row's (or the source's), or, for an item cited by a statement's `cite_key`, the item itself, a verbatim phrase of the platform's statement. [`quote_check.py`](../../../../../method/quote_check.py) finds it at the source.
- **Quoted text** (in quotation marks) in a platform cell or a rule, beyond the evidence items, must be found verbatim in a source the row cites (for a cell, its platform's).
- **Nothing from outside the reference platforms** in a row's own text or `notes.md`: not Sharrwah as a subject, its market, the founder, its decisions, the plan's gates or the subjects' ids ([`check_domain.py`](../../../../../method/check_domain.py), OUTSIDE). `closes_by` is `capture` or `law`, never a product's choice.
- **Ids** run per hub across all its records: `DRF-PAY-1`, `DRF-PAY-2` … whichever PAY record they are on.
- **`notes.md`**, one per record folder, may name any part's ids; a sentence saying open, unknown, unclear, undecided or not known names only rows whose status is open.

## Every closed column's literal values

- **how held (a platform cell's second part):** `stated in a complete list`, `stated on a page`, `seen in an instance`, `observed in a delivery or a run`, `absent from a complete list at its commit`, `not held`
- **how realized (a platform cell's optional third part):** `elsewhere in its model`, `computed`, `an extension it names`, `outside the platform`
- **basis (`<basis>: <platform>, …`, groups `;`-separated):** `standard`, `link`, `declared meaning`, `role`
- **meanings:** `same`, `differ`, `conflict`
- **scope:** `general`, `market:<name>`
- **closes_by:** `capture`, `law`
- **binding_time (empty in this run):** `build`, `per-country data`, `store setting`
- **hubs:** `PAY`, `ORD`, `CAT`, `INV`, `CUS`, `STO`, `EXT`, `MKS`, `CFG`, `CNT`, `MKT`, `CHN`
- **fields.kind:** `value`, `relation`, `money`, `state`
- **settings.setting_scope:** `store`, `market`, `plan`
- **rules.kind:** `invariant`, `policy`, `bound`, `exception`
- **actors.actor:** `buyer`, `merchant`, `staff`, `app`, `partner`, `platform`, `outside party`
- **qualities.kind:** `commitment`, `bound`, `attestation`, `data keeping`
- **references.status:** `established`, `varies`, `inferred`, `disputed`, `open`

## [records.tsv](records.tsv)

```tsv
id	hub	record	cap_ids	shopify	salla	zid	woocommerce	bigcommerce	basis	meanings	scope	vp_id	binding_time	closes_by	settled_when	evidence
DR-PAY-1	PAY	the payment transaction	CM-PAY-002	OrderTransaction | stated in a complete list	GET /transactions Transaction | stated in a complete list	- | not held	- | not held	- | not held	role: shopify, salla	same	general					shopify OrderTransaction <- observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/admin-graphql-schema/2026-10/items.jsonl /data/__schema/types/2446 sha256:c52246c171f5a2a2b881a547f593ec57c0a3c0be4742b764628aec6cfd6cc59b ;; salla GET /transactions Transaction <- observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:structures/salla/docs-operations/md-openapi/items.jsonl /207 --in /document/components/schemas/Transaction sha256:9c2a99bfe86f5d9ccf2ac91be6ccef589a7ae179a7e32a5397888fbbc2439c04
DR-PAY-3	PAY	the payout	CM-PAY-005	ShopifyPaymentsPayout | stated in a complete list	GET api.salla.dev/admin/v2/store-wallet/wallet/summary $.data.payout_schedule_messages | seen in an instance	- | not held	- | not held	- | not held	role: shopify, salla	same	general					shopify ShopifyPaymentsPayout <- observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/admin-graphql-schema/2026-10/items.jsonl /data/__schema/types/3222 sha256:cf93f94797f6124d00e5d7165ff0d0e2f38fbc5fc1c0fe13614829817949768a ;; salla GET api.salla.dev/admin/v2/store-wallet/wallet/summary $.data.payout_schedule_messages <- observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:raw/runs/20261008T122729Z-sweep-merchant-menus-ar/responses/1722.json /data/payout_schedule_messages sha256:36352386311973fac0a08a6832b602454ce5af80a70e1af69ee1c83fc9cf4980
DR-EXT-1	EXT	the money events	CM-API-008	WebhookSubscriptionTopic | stated in a complete list	- | not held	070-docs.zid.sa order.create | stated on a page	- | not held	- | not held	role: shopify, zid	same	general					shopify WebhookSubscriptionTopic <- observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/admin-graphql-schema/2026-10/items.jsonl /data/__schema/types/3703 sha256:1997b479f106574de6e26abcf5c87f298d474e7bbf1d18db1310d58da5558944 ;; zid 070-docs.zid.sa order.create <- sharrwah-knowledge-map@8df2a239678b58e04bf6516e701e533296f1a014:evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/070-docs.zid.sa/raw.txt L26 sha256:f7647b97ca5a25556d56fcf642437f7ced556d5bdbe6cec38ec9668825eff21b
```

## [fields.tsv](fields.tsv)

```tsv
id	record	field	kind	shape	shopify	salla	zid	woocommerce	bigcommerce	basis	meanings	scope	vp_id	binding_time	closes_by	settled_when	evidence
DRF-PAY-1	DR-PAY-1	the transaction's amount and its currency	money	Shopify: a MoneyBag (shop and presentment amounts); Salla: a number, its currency beside it. Salla's amount is described only by its name ("Total amount."), which counts for nothing toward the join; its currency's description is its own (tool fix 4)	OrderTransaction.amountSet | stated in a complete list	GET /transactions Transaction.total.amount; GET /transactions Transaction.total.currency | stated in a complete list	- | not held	- | not held	- | not held	declared meaning: shopify, salla	same	general					shopify OrderTransaction.amountSet <- observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/admin-graphql-schema/2026-10/items.jsonl /data/__schema/types/2446 --in /fields/3 sha256:c6f02f66c6158417fab61ecaac462a58cf7bf364d0b596487c37a44c6559c552 ;; salla GET /transactions Transaction.total.amount <- observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:structures/salla/docs-operations/md-openapi/items.jsonl /207 --in /document/components/schemas/Transaction/properties/total/properties/amount sha256:10b53cca1cb7c136e02f6f639ac8b16610d35d5c7c1bc01aff40106e9f653b00 ;; salla GET /transactions Transaction.total.currency <- observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:structures/salla/docs-operations/md-openapi/items.jsonl /207 --in /document/components/schemas/Transaction/properties/total/properties/currency sha256:65ec77111b050fde13b60afb203a7f4d73fad1fbc307f19bbc79f0653987e3e3
```

## [states.tsv](states.tsv)

```tsv
id	record	state	fired_by	shopify	salla	zid	woocommerce	bigcommerce	basis	meanings	scope	vp_id	binding_time	closes_by	settled_when	evidence
DRS-PAY-1	DR-PAY-1	pending		OrderTransactionStatus.PENDING | stated in a complete list	GET /transactions Transaction.status.slug = pending | stated in a complete list	- | not held	- | not held	- | not held	role: shopify, salla	same	general					shopify OrderTransactionStatus.PENDING <- observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/admin-graphql-schema/2026-10/items.jsonl /data/__schema/types/2452 --in /enumValues/2 sha256:dff9e88950109b9fcf6a07a99f103020e02c499651e8cf6debe6cc8b5b3aece6 ;; salla GET /transactions Transaction.status.slug = pending <- observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:structures/salla/docs-operations/md-openapi/items.jsonl /207 --in /document/components/schemas/Transaction/properties/status/properties/slug/enum/1 sha256:12adac54ac6f7140109391b670b3cbcd51f083d8f5ee62ce26857c794ed67d36
```

## [events.tsv](events.tsv)

```tsv
id	record	transition	delivery_terms	shopify	salla	zid	woocommerce	bigcommerce	basis	meanings	scope	vp_id	binding_time	closes_by	settled_when	evidence
DRE-EXT-1	DR-EXT-1	OrderTransaction.status: SUCCESS		fake-demo-sharrwah ORDER_TRANSACTIONS_CREATE | stated in a complete list	- | not held	order_transactions/create | absent from a complete list at its commit	- | not held	- | not held			general					shopify fake-demo-sharrwah ORDER_TRANSACTIONS_CREATE <- observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/admin-webhook-topics/fake-demo-sharrwah/items.jsonl source.0.json#/data/createdByAdminWebhookSubscriptionData/webhookTopics/27 sha256:f03168a3a0109128ee5eb1a50728f9e921f775771acb9a73883dda5a8d616024 ;; zid 070-docs.zid.sa order.create <- sharrwah-knowledge-map@8df2a239678b58e04bf6516e701e533296f1a014:evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/070-docs.zid.sa/raw.txt L26 sha256:f7647b97ca5a25556d56fcf642437f7ced556d5bdbe6cec38ec9668825eff21b
```

## [extensions.tsv](extensions.tsv)

```tsv
id	record	point	reads_or_changes	authority	shopify	salla	zid	woocommerce	bigcommerce	basis	meanings	scope	vp_id	binding_time	closes_by	settled_when	evidence
DRX-EXT-1	DR-EXT-1	a payments app's payment session	changes: resolves, rejects or pends the session	the payments app	PaymentSession | stated in a complete list	- | not held	- | not held	- | not held	- | not held			general			capture		shopify PaymentSession <- observed-sh@b22c71ed1065dea228b12ab9a43aa02d9eabaae6:structures/shopify/payments-apps-graphql-schema/2026-10/items.jsonl /data/__schema/types/26 sha256:2d8b2900e6a22df2e7354bf5a980bcf81b6917fbd854784285e9d7223043b7bb
```

## [settings.tsv](settings.tsv)

```tsv
id	record	setting	setting_scope	plan_gate	shopify	salla	zid	woocommerce	bigcommerce	basis	meanings	scope	vp_id	binding_time	closes_by	settled_when	evidence
DRT-PAY-1	DR-PAY-1	the store's currencies	store		- | not held	GET /currencies Currencies | stated in a complete list	- | not held	- | not held	- | not held			general			capture		salla GET /currencies Currencies <- observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:structures/salla/docs-operations/md-openapi/items.jsonl /215 --in /document/components/schemas/Currencies sha256:b69431117760cf17a50bd70eec44f3895b25e19606cc63f212d37fe04eaca8bb
```

## [rules.tsv](rules.tsv)

```tsv
id	record	rule	kind	shopify	salla	zid	woocommerce	bigcommerce	basis	meanings	scope	vp_id	binding_time	closes_by	settled_when	evidence
DRR-PAY-1	DR-PAY-3	the epayment payout schedule, as the answer states it	policy	- | not held	GET api.salla.dev/admin/v2/store-wallet/wallet/summary $.data.payout_schedule_messages.epayment | seen in an instance	- | not held	- | not held	- | not held			general			capture		salla GET api.salla.dev/admin/v2/store-wallet/wallet/summary $.data.payout_schedule_messages.epayment <- observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:raw/runs/20261008T122729Z-sweep-merchant-menus-ar/responses/1722.json /data/payout_schedule_messages/epayment sha256:b3135b9da04eb5301835d7bd0ea6282853bd6e6c6dfb70f94233c17ed6151653
```

## [actors.tsv](actors.tsv)

```tsv
id	record	actor	action	authority	shopify	salla	zid	woocommerce	bigcommerce	basis	meanings	scope	vp_id	binding_time	closes_by	settled_when	evidence
DRA-PAY-1	DR-PAY-1	app	reads the store's transactions	the scope the operation states	- | not held	GET /transactions scope:offline_access | stated in a complete list	- | not held	- | not held	- | not held			general			capture		salla GET /transactions scope:offline_access <- observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:structures/salla/docs-operations/md-openapi/items.jsonl /207 --in /document/paths/~1transactions/get/security sha256:6af6a531da9dc3ff05c56a519db8fb92bb4ba39b051f90b03f8701e4942c351b
```

## [qualities.tsv](qualities.tsv)

```tsv
id	record	cap_id	platform	quality	value	kind	evidence
DRQ-PAY-1	DR-PAY-3	CM-PAY-005	salla	payout schedule	GET api.salla.dev/admin/v2/store-wallet/wallet/summary $.data.payout_schedule_messages.epayment	bound	salla GET api.salla.dev/admin/v2/store-wallet/wallet/summary $.data.payout_schedule_messages.epayment <- observed-sa@ef100c5dc6274cbbdd3628d140e7c83de50257e6:raw/runs/20261008T122729Z-sweep-merchant-menus-ar/responses/1722.json /data/payout_schedule_messages/epayment sha256:b3135b9da04eb5301835d7bd0ea6282853bd6e6c6dfb70f94233c17ed6151653
```

## [references.tsv](references.tsv)

```tsv
reference	axis	value	evidence	status
zid	extension locus	webhooks to an app's URL	zid 070-docs.zid.sa order.create <- sharrwah-knowledge-map@8df2a239678b58e04bf6516e701e533296f1a014:evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/070-docs.zid.sa/raw.txt L26 sha256:f7647b97ca5a25556d56fcf642437f7ced556d5bdbe6cec38ec9668825eff21b	open
```
