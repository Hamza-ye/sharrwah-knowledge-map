# Where the class varies: the architecture's reading of the domain's records

**What this is.** For each hub whose records have landed, the places where the reference platforms differ in a way that cuts across several of the hub's rows, read for architecture. The domain's rows hold the facts, each platform's cell at its evidence. This file holds the architect's reading of them. It sits on architecture's side, and nothing in it is written back into the domain's rows ([`studies/class-model/briefs/DR-domain-design.md`](../studies/class-model/briefs/DR-domain-design.md#6-traceability), section 6).

**What each variation point gives** (Pohl, Böckle & van der Linden 2005, variation points and variants; Svahnberg, van Gurp & Bosch 2005, how variability is realised and when it is bound):
- **What varies,** and **the rows** it rests on.
- **Each platform's variant,** as its rows hold it. "Not stated" where they hold nothing.
- **Can a store differ here, and how?** This is the first question, for stores in any country. Does the platform fix it for all its stores, or let each store differ: by a setting, by an extension point, or by a service the store switches on?
- **Where each platform binds it:** for all stores, per plan, per country, per selling region a store sets up, by a store's setting, or per order.
- **How each platform realises it, as the rows show:**
  - a stated rule, with no setting behind it;
  - a setting, with its scope;
  - an extension point, for an app or a provider;
  - a separate platform service;
  - or nothing on the platform, where the merchant handles it outside.
- **What it couples:** the models one choice here would shape together (the records' data, their states, the permissions, the events, the money's path).
- **The platform's reach,** where the point turns on it: a platform built for one country may fix that country's common case in its core.

**How it is used.** It is a source for [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md):
- section 1, "what varies";
- section 4, the options kept and their binding times;
- section 5, the change scenarios.

The choice among variants is made there, on the decision side, never here.

**What it is not, and what it reads for.** It is not a verdict on which platform is better. It reads for the property that [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), section 5, sets as change scenarios. Stores, in any country, differ in their order workflow, their money's path and their integrations. Through all of that, the core stays the same, and no store's choice reaches another store. The platform's reach is a second, weaker signal. Both are tested against the rows at each point, never assumed. Each point says what the rows show, and where they don't say.

**Words.** This file avoids "market", because the word means three things here:
- the plan's sense: a country Sharrwah serves ([`PLAN.md`](../PLAN.md#1-the-aim-and-the-safe-shore), section 1);
- Shopify's sense: a selling region inside a store;
- the founder's axis: a platform's reach.

So a country is written as a country, a store's selling region is named so, and a platform's reach is its reach.

**When.** It is written after each hub's rows are merged and checked. The hub's runs don't wait for it. Each judgement is *a reading*, citing the rows and their status at the commit given. The independent review of the architecture plan before GM checks it.

## Money (DR-PAY-1 to DR-PAY-5, DR-ORD-1, DR-STO-1, DR-MKS-1, DR-EXT-1 to DR-EXT-3), at [`d6e65a76`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/d6e65a7603d94b8b68659903f70662757eb540b1)

### V-PAY-1. The money's path: who holds the proceeds before they reach the merchant

- **Variants:**
  - **A balance held for the merchant, settled by a processor.** Shopify, Salla, Zid and WooCommerce put a payment through their own payments service into a balance before payout (DRR-PAY-8, established). A processor, not the platform, settles it (DRR-PAY-60, established: Shopify, WooCommerce, BigCommerce). Shopify routes each payment to a processor as the merchant's agent, and acts as payment facilitator in the countries its terms name (DRA-PAY-13 and DRA-PAY-14, open, Shopify).
  - **An outside provider on the path.** Where the provider sits varies (DRR-EXT-3). Salla and Zid exclude their own payments and an outside gateway from each other, except Tamara and Tabby at Zid (DRR-EXT-4). Shopify and BigCommerce charge a fee on sales through an outside provider (DRF-PAY-74, DRR-PAY-73, DRR-PAY-74).
  - **Outside the platform's money entirely:**
    - a bank transfer into the merchant's own account (DRR-PAY-12, established: Salla, Zid);
    - pay-later providers that pay the merchant themselves at Salla (DRR-PAY-13, DRR-PAY-32);
    - cash on delivery under the merchant's own carrier (DRR-PAY-10, Salla).
- **Binds at:**
  - a store's setting, which payment service and gateways are on;
  - the plan, for an outside gateway at Salla and Zid (DRT-EXT-1, inferred);
  - the merchant's country, for availability and timing (DRR-EXT-6, DRR-PAY-65, both established).
- **Can a store differ?** Yes:
  - each store turns its payment service, its gateways and its offline methods on or off, within what its plan and its country allow (DRT-EXT-1);
  - it sets restrictions on its payment methods (DRT-EXT-2, inferred: Salla, Zid);
  - at Shopify, an app can hide a method in checkout (DRT-EXT-4, open).
- **Realised as:** a separate platform service (the payments service and its balance), an extension point for providers (DR-EXT-2), and nothing on the platform for offline methods.
- **Couples:**
  - the order's payment status (DRS-ORD-1, DRS-ORD-4, DRS-ORD-6);
  - the transaction (DR-PAY-1);
  - the balance and the payout (DR-PAY-2, DR-PAY-3);
  - the provider's connection (DR-EXT-2);
  - the money events (DR-EXT-1);
  - the business entity's verification, a condition of the payments service (DRR-STO-1, established; DRA-STO-4, established).
- *A reading:* every platform that runs its own payments also keeps routes that bypass its balance. So the order and the transaction never assume a balance; the balance is a layer on top of them. This is the variation point under the decision on who holds sellers' money.

### V-PAY-2. Payout terms: schedule, minimum and holds

- **Variants:**
  - **Shopify and WooCommerce:** timing by the merchant's country (DRR-PAY-65, established), a payout schedule as a setting (DRT-PAY-4, established: Shopify, Salla, WooCommerce), and a minimum (DRR-PAY-21).
  - **Salla:**
    - stated per country: the UAE (DRR-PAY-22), Kuwait (DRR-PAY-23, disputed: its own page states two minimums) and 100 riyals (DRR-PAY-55, read as Saudi Arabia's);
    - a payout cycle by plan (DRR-PAY-19).
  - **Zid:** stated days that contradict each other (DRR-PAY-20, disputed), and a Kuwaiti minimum (DRR-PAY-56).
  - **Holds and reserves on several platforms:** DRR-PAY-14, DRR-PAY-15 and DRR-PAY-62; DRR-STO-9 at Shopify, while its partners verify the business.
- **Can a store differ?** Only in its schedule (DRT-PAY-4). On every platform, the terms around the schedule and the holds are the platform's, by country and plan.
- **Binds at:** country, plan, and a store's setting (its schedule).
- **Realised as:** at Salla and Zid, help-page rules stated country by country. At Shopify and WooCommerce, a setting plus rules by country.
- **Couples:** the payout record, the balance, the business entity (each entity has its own payments account and bank account at Shopify, DRR-STO-14), and verification.
- *A reading:* a store can't differ here, beyond its schedule. On the second signal, the rows lean one way:
  - Salla and Zid state their terms country by country, as rules, and their own pages contradict each other;
  - Shopify and WooCommerce keep one setting, varied by country.

  The pages can't say how either platform holds these terms internally.

### V-PAY-3. Instalments: whose money until the merchant is paid

- **Variants:**
  - **Salla:** the provider collects and pays the merchant itself, outside the balance (DRR-PAY-13, established; DRR-PAY-32).
  - **Shopify and BigCommerce:** the payment is paid to the merchant in full with the platform's payouts, while the buyer owes the lender (DRR-PAY-69, established).
  - **Zid:** Tamara and Tabby are the exception to its gateway rule (DRR-EXT-4).
- **Can a store differ?** In which providers it offers, but not in the money's path. Each provider's path is fixed by the platform's arrangement with it, not by the store.
- **Binds at:** the provider, and where it is offered.
- **Realised as:** an extension point for providers.
- **Couples:** the transaction, the balance, the payout, and the refund, which is taken from the provider at Salla (DRR-PAY-5).
- *A reading:* the same buyer's choice puts the money on two different paths. A design that records an instalment payment only as a transaction on the balance would miss Salla's route.

### V-PAY-4. Cash on delivery: a platform service, or an offline method

- **Variants:**
  - **Salla and Zid: a platform service.** It has its own transfer schedule (DRR-PAY-25, varies) and its own fee (DRR-PAY-42, inferred). Money collected under the platform's shipping is transferred to the merchant (DRR-PAY-9, established). At Zid, the merchant takes no amount directly (DRR-PAY-11). Salla keeps a balance for it (DRF-PAY-60) and a setting that sets the order's status on placement by payment kind (DRT-ORD-1). The extracts also hold:
    - Salla's amount per order and per shipment, and its zone's terms;
    - Zid's `cod_confirmed`.
  - **Under the merchant's own carrier,** settled outside the platform (DRR-PAY-10, Salla).
  - **Shopify and WooCommerce:** a manual payment method. The order starts not yet paid (DRR-ORD-6, varies) and is marked paid later (DRR-ORD-1). The rows hold no service, balance, schedule or fee.
- **Can a store differ?**
  - **Salla and Zid:** a store switches the platform's service on. At Salla it is a store setting and per shipping zone; at Zid it goes by plan, through its plan policies. At Salla, a store also raises or lowers the fee its buyers pay (DRT-PAY-7). The transfer schedule and the platform's own fee stay the platform's.
  - **Shopify and WooCommerce:** a store turns an offline method on. Any further step is the merchant's own or an app's, and outside the rows: a confirmation call, or tracking what the courier collected.
- **Binds at:** a store's setting, the shipping zone (Salla), and the plan (Zid's plan policies, CFG's).
- **Realised as:** a separate platform service at Salla and Zid; nothing on the platform at Shopify and WooCommerce.
- **Couples:** the order's payment status, the shipment and the carrier (ORD-B), the balance and the payout.
- *A reading:* this is where stores most need to differ, and where the platforms differ most. At Salla and Zid, a store can switch on a whole platform-run flow; at Shopify and WooCommerce, it gets an offline method and nothing more. Neither is the class's default. For a model that lets each store differ, the order and the payment need a cash-on-delivery path that assumes neither. The flow's own states are not yet held; the order's run reads them ([`DR-run-ord.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-ord.md), question 7).

### V-PAY-5. Currency: one amount, or the store's and the buyer's

- **Variants:**
  - **Every platform:** an ISO 4217 code for the currency (DRF-PAY-51, established).
  - **Shopify, Salla and Zid:** a currency carried with each amount (DRF-PAY-50, established). WooCommerce keeps one base currency per store (DRR-PAY-88, open); BigCommerce's is not held in the rows.
  - **The order:** keeps the currency it was placed in (DRF-ORD-12, established), the store's own currency (DRF-ORD-13, varies: Shopify, Salla and Zid; WooCommerce absent from its complete list) and the rate (DRF-ORD-14, varies: Salla and Zid; Shopify's `Order.exchangeRate` and WooCommerce absent from their complete lists). The payment side converts (DRR-PAY-52, established).
  - **Shopify:** gives every money field both amounts (DRF-PAY-52, open, Shopify) and pays out in several currencies (DRT-PAY-12, established: Shopify, WooCommerce).
  - **Zid:** charges prices shown in another currency in the store's currency (DRR-PAY-51).
  - **WooCommerce:** one base currency per store (DRR-PAY-88).
- **Can a store differ?** Yes:
  - each store sets its currencies, its default and its rates (DRT-PAY-8 to DRT-PAY-10, established);
  - its base currency is fixed: one per store at WooCommerce (DRR-PAY-88), and changed after the first sale only through support at Shopify (DRR-PAY-87).
- **Binds at:** a store's setting, and the buyer's location for what is shown (DRR-PAY-50, Salla).
- **Realised as:** settings, with conversion done by the payment side.
- **Couples:** every amount, the prices, the payouts and the reports.
- [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), section 7, carries the ISO 4217 code with every amount, Shopify's shape, held by Shopify, Salla and Zid, with the code ISO 4217 on all five; section 4 keeps the currency record only as a product gap's option ([`studies/class-model/product-gaps.tsv`](../studies/class-model/product-gaps.tsv), PG-2; the founder, 14 December).

### V-PAY-6. The merchant of record: the merchant, or a service that takes it over

- **Variants:**
  - **Shopify:**
    - its terms make the merchant the merchant of record for all sales, and its markets page says "most merchants" are (DRR-ORD-7, disputed);
    - under its Managed Markets service, Global-e becomes the merchant of record and holds the money (DRR-MKS-4), gated by a setting (DRT-MKS-1), with a disclaimer the merchant can't hide (DRR-MKS-5).
  - **Salla:** states a service that acts as merchant of record for merchants selling abroad (DRA-MKS-1, varies: Shopify, Salla).
  - **Zid, WooCommerce and BigCommerce:** not stated in the rows.
- **Can a store differ?** A store can opt into the service (DRT-MKS-1, Shopify), gated by its plan and its country. Otherwise the merchant is the merchant of record.
- **Binds at:** selling to other countries, the plan and the store's setting.
- **Realised as:** a separate service, by a partner.
- **Couples:**
  - the order's merchant of record and business entity (DRF-ORD-22, DRF-ORD-23);
  - the money's path (V-PAY-1);
  - the business entity;
  - tax, which is not read before GM.
- *A reading:* a global and a regional platform both state this. A store selling to other countries can hand the seller's role to a service, and with it the order's attribution and where the money sits.

## The order (DR-ORD-1 to DR-ORD-10), at [`a65cff18`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/a65cff18ddc7d42c701cbaac4ba9898a899f7d3d)

Read after the order's review and its corrections. The statuses are the merge's, before the role rule ([`domain/roles.tsv`](../studies/class-model/domain/roles.tsv)), which doesn't touch the order's rows.

### V-ORD-1. The order's lifecycle: one status a store can extend, or separate tracks

- **Variants:**
  - **Salla:** one status, with the platform's own statuses and the store's custom ones nested under them (`status.customized`; each status's `original` and `parent`). The statuses run from under review (DRS-ORD-11), through in progress (DRS-ORD-12), to completed (DRS-ORD-17). Completed is the parent of shipped (DRS-ORD-14), in delivery (DRS-ORD-15) and delivered (DRS-ORD-16). It also has a closed of its own (DRS-ORD-19), cancelled (DRS-ORD-20), restoring and restored (DRS-ORD-21, DRS-ORD-22), a price quote (DRS-ORD-28) and deleted (DRS-ORD-29).
  - **Zid:** one status, with predefined codes and a custom one. The statuses run from new (DRS-ORD-10) and preparing, to ready for the carrier (DRS-ORD-13), in delivery and delivered. It also has cancelled, reversed and partly reversed (DRS-ORD-21, DRS-ORD-23), and reactivated (DRS-ORD-48).
  - **WooCommerce:** one status list: on hold, processing, completed, cancelled, and a checkout draft (DRS-ORD-11, DRS-ORD-12, DRS-ORD-17, DRS-ORD-20, DRS-ORD-30).
  - **Shopify:** no single status. It keeps separate tracks, and what is specific to a store goes into tags, notes and automation (DRA-ORD-13). The tracks:
    - payment (money's DRS-ORD-1 to DRS-ORD-9);
    - fulfilment (DRS-ORD-31 to DRS-ORD-38);
    - return (DRS-ORD-21 to DRS-ORD-27);
    - the buyer's requested edits (DRS-ORD-39 to DRS-ORD-41);
    - closed (DRS-ORD-18), when every line is fulfilled or cancelled and every transaction is settled (DRR-ORD-8).
  - **BigCommerce:** its statuses are not stated in the rows.
- **Can a store differ?**
  - At Salla and Zid, yes, in the status itself: a store adds statuses, mapped to the platform's own.
  - At Shopify, not in the status. A store differs through tags, notes and automation beside the platform's tracks.
  - WooCommerce: not stated.
- **What a status carries, at the regional platforms:**
  - the buyer's cancel and edit windows (DRT-ORD-5, DRT-ORD-6; DRR-ORD-16, DRR-ORD-17);
  - stock returned at chosen statuses (DRT-ORD-9);
  - downloads (DRT-CAT-1, WooCommerce);
  - the invoice, created at completed or restored (DRR-ORD-31);
  - notifications (DRT-ORD-8);
  - the carrier moving the order's status from the shipment's (DRT-ORD-10, DRT-ORD-506, DRA-ORD-8);
  - cash-on-delivery orders placed under review (DRR-ORD-15).
- **Couples:** the order's data, its events (each platform's status topic), the permissions to move it, stock, invoices, notifications and the carrier's integration.
- *A reading:*
  - **Salla and Zid** load one status with many behaviours, and let a store extend it.
  - **Shopify** keeps each concern on its own track, so the tracks stay stable, and leaves a store's own workflow outside them.
  - **For a model where stores differ** without the core changing, the class shows both halves: Shopify's tracks as the core, and Salla's mapped layer as the store's own stages. Each custom status names the core state it sits under. Behaviour that must hold for every store (stock, invoice, payment) then binds to the core tracks' moves, never to a store's custom status.

### V-ORD-2. Who moves an order, and through what

- **Variants:**
  - **Carriers:**
    - at Salla and Zid, a carrier moves the order's status from the shipment's (DRA-ORD-8; DRT-ORD-10 and DRT-ORD-506 at Salla);
    - at Shopify, a fulfilment service works on its own record, the fulfilment order, and never on the order's status (DRA-ORD-501, DRS-ORD-508 to DRS-ORD-515).
  - **The buyer:**
    - cancels or edits within a window the store sets, at Salla (DRT-ORD-5, DRT-ORD-6);
    - asks for edits the merchant acts on, at Shopify (DRS-ORD-39 to DRS-ORD-41, DRA-ORD-7).
  - **Automation:**
    - Shopify's automation cancels, archives, tags, holds and requests (DRA-ORD-13, DRA-ORD-504, DRA-ORD-506, DRA-ORD-509);
    - Salla assigns orders to staff by rules (DRT-ORD-14).
  - **The platform:** WooCommerce cancels an unpaid order when the stock-holding time ends (DRA-ORD-9, DRR-ORD-13).
- **Can a store differ?** Yes: by settings at Salla, and through automation, an extension, at Shopify.
- **Couples:** the permissions (STO's rows), the events, and the order's lifecycle (V-ORD-1).
- *A reading:* where an outside party moves a record matters for integration. Shopify gives the outside party its own record. Salla and Zid let it move the order itself.

### V-ORD-3. Where an order is fulfilled from

- **Variants:**
  - **Shopify:**
    - a fulfilment order per place (DRR-ORD-502);
    - a routing rule function and a constraints function (DRX-ORD-502, DRX-ORD-501);
    - holds (DRS-ORD-504, DRR-ORD-501), and a request lifecycle with fulfilment services.
  - **Salla:**
    - a warehouse priority (DRT-ORD-501) and how a split order ships (DRT-ORD-502);
    - assignment by the buyer's city (DRT-ORD-503, DRR-ORD-504), and the buyer's own choice of branch (DRT-ORD-522);
    - a default warehouse (DRR-ORD-526).
  - **Zid:** a withdrawal priority, warehouse by warehouse (DRT-ORD-501, DRR-ORD-524).
- **Can a store differ?** Yes: by settings at Salla and Zid, and by functions, extension points, at Shopify.
- **Couples:** the stock (DR-INV), the shipment, the fulfilment services, and the events.

### V-ORD-4. Shipping: zones and rates, or carriers and routes

- **Variants:**
  - **Shopify:** an order only to a destination inside the store's zones (DRR-ORD-514), and rates by a carrier's service (DRX-ORD-506: Shopify, WooCommerce, BigCommerce). The delivery options are a function (DRX-ORD-504, DRX-ORD-505).
  - **Salla:**
    - shipping rules and routes (DRT-ORD-513, DRT-ORD-514, DRR-ORD-516);
    - carriers activated by the platform, with the store adjusting the prices its buyers see (DRR-ORD-525);
    - the merchant's own carrier contract (DRR-ORD-522).
  - **Zid:**
    - a carrier priority (DRT-ORD-532, also Salla);
    - the platform's shipping service, whose fees come out of the settlement (DRR-ORD-527);
    - a fee per shipment where the merchant links its own contract (DRR-ORD-523).
- **Can a store differ?** Yes, in all its parts, through settings and its own contracts.
- **Couples:** the checkout, the shipment, cash on delivery, and the money's path (the platform's shipping fees, V-PAY-1).

### V-ORD-5. Cash on delivery, on the order and the shipment

This completes V-PAY-4.
- **Variants:**
  - **Salla:**
    - the order is placed under review (DRR-ORD-15);
    - cash on delivery is unavailable without shipping data (DRR-ORD-35);
    - a limit on cash-on-delivery orders per customer and per day (DRT-ORD-4);
    - the shipment carries an amount (DRF-ORD-528), and the zone says whether cash on delivery is offered and at what fee.
  - **Zid:** the order carries its confirmation (`cod_confirmed`).
  - **Shopify and WooCommerce:** a manual method's name only.
  - **Every platform:** no state of the collection or the remittance is stated.
- **Can a store differ?** At Salla and Zid, by settings, zones and plan. At Shopify and WooCommerce, only outside the platform.
- *A reading:* at the regional platforms, cash on delivery runs through the order's review, the zones, the shipment and the settlement. A model where stores differ gives it a path of its own beside the order's payment track: confirmation, collection by the carrier, remittance and settlement. The states the platforms don't state are Sharrwah's to design, from the decision side, not evidence.

### V-ORD-6. The invoice: issued as a record tied to the order's status, or not held

- **Variants:**
  - **Salla:** an invoice created when the order reaches completed or restored (DRR-ORD-31), sent automatically (DRT-ORD-21), with the store's prefix (DRT-ORD-22).
  - **Zid:**
    - credit and debit notes issued when an order is cancelled or changed, linked to an original invoice that stays unchanged (DRR-ORD-32, DRR-ORD-33);
    - a setting for whether the platform or another system issues the store's invoices (DRT-ORD-20).
  - **Shopify, WooCommerce and BigCommerce:** not stated in the rows.
- **Can a store differ?** In who issues them (Zid), and when and how they're sent (Salla).
- **Couples:** the order's lifecycle (V-ORD-1), tax, numbering and the events.
- *A reading:* Zid's notes linked to an unchanged invoice are the practice that money is never changed in place. The invoice's submission to a tax authority is S-05's, on the model's path.

## The store (DR-STO-2 to DR-STO-5), at [`281fb501`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/281fb5011802d0c8e91693e8869b9e10b04b59b0)

Read after the store's review and its corrections. DR-STO-1, the business entity and its verification, is money's, read under V-PAY-6.

**The shape the rows show,** before what varies:
- A store record holds the store's identity and contact details, its staff, its business entities, and, at Shopify and BigCommerce, the account or organization above it (DRF-STO-11 to DRF-STO-14).
- A staff member is an account with a role and permissions (DRF-STO-22, DRF-STO-23). The owner is a staff member with a mark, not a record of its own: a flag (Shopify), a role (Zid), an email on the store (BigCommerce) (DRF-STO-19, DRF-STO-11).
- A permission is one action on one record, from the platform's list. Each of the 111 and more staff-permission rows names the record it acts on (DR-STO-4). No such row is `established`: the names agree, but no description joins them, so each is `role` (the review's finding, taken).
- The store's states are few. The platform restricts, suspends or removes a store (DRS-STO-5, DRS-STO-6, DRR-STO-16). The merchant opens or closes the storefront (DRS-STO-8, DRS-STO-9).

### V-STO-1. What stands above the store

- **Variants:**
  - **Shopify:** an organization. It holds the users and their roles (DRA-STO-10), gives collaborators access to its stores (DRA-STO-11), and manages its stores (DRA-STO-107) and business entities (DRR-STO-36).
  - **BigCommerce:** an account. It holds the stores, the users and each store's users (DRF-STO-14, DRF-STO-34, DRF-STO-35), with an Account Administrators group (DRR-STO-35). An app's account scopes reach the account's stores and users (DRA-EXT-62, DRA-EXT-65).
  - **Salla:** no record above the store. A user holds the stores it can sign in to (DRF-STO-24), and the user's accounts are merged under one email (DRR-STO-34).
  - **WooCommerce:** one store per WordPress site. Each site of a multisite network is an independent store (the tenancy row, [`references.tsv`](../studies/class-model/domain/references.tsv)).
  - **Zid:** not stated.
- **Can a store differ?** No. The platform fixes this for all its stores.
- **Couples:** sign-in, the staff and their permissions, the app scopes at account level, and the business entities.
- *A reading:* what sits above the store holds people and their access across stores, and at Shopify the business entities. In these rows it holds none of a store's products, orders or customers. For a model where no store's choice reaches another store, the store stays the boundary of every commerce record, and the layer above it is identity and access.

### V-STO-2. Roles and permissions: who composes them, and at what grain

- **Variants:**
  - **Shopify:** roles by scope (store, point of sale, organization, partner), the platform's or the merchant's (DRF-STO-30). Each permission has an access level: allow, deny, or approval required (DRF-STO-27, DRR-STO-25). Custom user groups depend on the plan (DRR-STO-23).
  - **Salla:** roles with permissions and restrictions (DRF-STO-27 to DRF-STO-29). A role's view of orders can be limited by status, branch or warehouse, country, city, selling region or channel (DRR-STO-26), and a role can be kept to some products, to drafts only, or out of the control panel (DRR-STO-27 to DRR-STO-29). Creating roles needs a plan that has it (DRR-STO-22).
  - **Zid:** permissions tied to the role (DRR-STO-24), some restricted to plans (DRF-STO-32). The store owner creates staff accounts and assigns their permissions (DRA-STO-104).
  - **WooCommerce:** WordPress roles; the shop manager may edit only customers (DRR-STO-30).
  - **BigCommerce:** permissions on each user, set by the owner or a user holding the permission to manage users (DRA-STO-104). Its guidance is permissions limited to each user's area (DRR-STO-31).
  - The number of staff accounts is bounded by plan (DRR-STO-18).
- **Can a store differ?** Yes. A store composes its own roles, where its plan allows, from the platform's list of permissions. The list itself is the platform's, the same for every store.
- **Binding:**
  - the permission list: for all stores;
  - the roles: by the store's setting;
  - creating roles and the number of staff: per plan.
- **Couples:** every record's actions (each permission row names its record), the plan (DR-CFG-2), and the app scopes (V-EXT-2), which list the same kind of thing for apps.
- *A reading:* the class holds one vocabulary of actions on records, the platform's. A store composes roles from it and never changes it. Salla's restrictions, which limit a role to some orders or some products, are the one place a permission also carries a scope of data.

### V-STO-3. The store's states, and who moves them

- **Variants:**
  - **Shopify:** restricted access when the platform detects activity that might not be legitimate commerce (DRS-STO-5); suspension after fees go unpaid for 28 days (DRS-STO-6); cancellation by the merchant through support (DRS-STO-7).
  - **Salla:** active, inactive and suspended. A violation not corrected within 24 hours stops the store (DRS-STO-6). The merchant puts the store in maintenance mode (DRS-STO-8).
  - **Zid:** suspended and maintenance mode, both with what moves them not stated; closed for a time through the store's working times (DRS-STO-9); selling blocked (DRF-STO-17).
  - **BigCommerce:** cancelled, from the topic that tells apps of a store's cancellation (DRS-STO-7).
  - **WooCommerce:** not stated.
- **Can a store differ?** Only in whether its storefront is open: maintenance mode, working times, and a new store hidden until launch (DRR-CFG-1). Restriction and suspension are the platform's acts, the same for all stores.
- **Couples:** the plan's billing (DR-CFG-2), the business's verification (DR-STO-1), and the storefront.
- *A reading:* the platform holds the store's operating state, and the merchant holds only whether the storefront is open to buyers. The two are kept apart on every platform that states both.

## The app installation and the webhook (DR-EXT-4, DR-EXT-5), at [`281fb501`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/281fb5011802d0c8e91693e8869b9e10b04b59b0)

Read after their review and corrections. DR-EXT-1 to DR-EXT-3 are money's.

**The shape the rows show,** before what varies:
- **A subscription** names an event and a destination. An outside service gives a URL and is told of events there, on all five (DRX-EXT-10, DRF-EXT-11, DRF-EXT-12, each `established`). It is an integration point all five hold the same way.
- **An app** is installed by the merchant, on all five (DRA-EXT-23). It gets the scopes the merchant grants (DRF-EXT-24), calls the API with a token, and keeps its settings per store. The platform tells it when it is installed and uninstalled (DRE-EXT-23, DRE-EXT-24).
- **A store** can also connect its own system without an app from the store, on all five (DRA-EXT-25, DRA-EXT-26; V-EXT-4).

### V-EXT-1. How an outside system is told of changes: the delivery

- **Variants:**
  - **Signing** (DRF-EXT-16):
    - Zid: Basic authentication from a username and password;
    - Salla: a token, or a signature with a secret, plus the headers the subscription names;
    - WooCommerce: a signature header from a secret;
    - Shopify: an HMAC (money's DRQ-EXT-7).
  - **Failures:**
    - Zid retries three times, after 1, 5 and 15 minutes (DRQ-EXT-12). It marks a webhook degraded at 10 failures in an hour and broken at 30, then drops its pending events (DRS-EXT-8 to DRS-EXT-10, DRQ-EXT-13).
    - WooCommerce disables a webhook after more than 5 consecutive failures (DRS-EXT-8, DRQ-EXT-16).
    - BigCommerce sends a separate hook to another destination (DRE-EXT-21), and blocklists a failing domain for three minutes (money's DRQ-EXT-9).
    - Salla keeps failed events in a log (DRQ-EXT-18).
  - **The version that shapes a delivery** (DRF-EXT-17): Shopify's comes from the app, Salla's is version 2 unless 1 is asked, and WooCommerce stores one.
  - **Filters on which events are delivered:** Shopify, Salla and Zid (DRF-EXT-18).
  - **An id on each delivery, so duplicates can be ignored:** WooCommerce and Shopify.
  - **Ordering:** stated by none.
- **Can a store differ?** Yes in which events go where, per subscription: an app's, or the merchant's own in the admin at Shopify, Salla and WooCommerce (DRA-EXT-21), at Salla only on some plans (DRT-EXT-5). No in how deliveries are made: signing, retries and health are the platform's, the same for every store.
- **Couples:** every hub's events, the app scopes (at Shopify each topic needs its own, DRR-EXT-25), and the API's versions.
- *A reading:*
  - The subscription is settled across the class. The delivery's guarantees are what differs, and each platform fixes them for all its stores.
  - No platform states ordering, so a consumer can rely on no order of arrival on any platform as held. What it can rely on is the record's own state, and, at WooCommerce and Shopify, the delivery's id.

### V-EXT-2. An app's authority: scopes granted per store

- **Variants:**
  - **Shopify:**
    - scopes required or optional;
    - restricted scopes approved before an app may declare them (DRR-EXT-19), and protected customer data;
    - each topic needs its scope.
  - **Salla:** scope areas, read or read and write.
  - **Zid:**
    - a scope per operation, each approved with its justification (DRR-EXT-37);
    - the partner's token beside the store's on every call.
  - **BigCommerce:**
    - scopes per API account;
    - a store-level account's scopes fixed once created (DRR-EXT-20);
    - account-level scopes reaching the account's stores and users (DRA-EXT-62, DRA-EXT-65).
  - **WooCommerce:** no scopes. A REST API key has a permission level and acts for a user (DRF-EXT-34, DRF-EXT-35).
- **Can a store differ?** Yes. Each store grants what an app asks, at install (DRF-EXT-24). The list of scopes is the platform's, the same for every store.
- **Binding:**
  - the scope list: for all stores;
  - a grant: per installation;
  - which scopes an app may ask: at the platform's review of the app (DRR-EXT-31).
- **Couples:** every record's operations (each scope row names its record), the staff permissions (V-STO-2), and the app store's review.
- *A reading:* the scope list and the staff-permission list are the same kind of thing: the platform's vocabulary of actions on records, held once and granted per store, to a person or to an app.

### V-EXT-3. Where an extension runs, and what it can change

- **Variants:**
  - **Shopify:**
    - apps call the APIs and receive webhooks;
    - functions the platform runs inside the buyer's journey: payment methods, cart lines, checkout validation, delivery options and fulfilment (the extension rows DRX-EXT-6 and DRX-ORD-*);
    - pages embedded in the admin (DRX-EXT-14).
  - **Salla:**
    - apps that act through the APIs;
    - an app's page in the dashboard (DRX-EXT-14);
    - the shipment app function (DRX-ORD-503).
  - **Zid:**
    - apps through the APIs;
    - embedded pages;
    - a script the app adds to the store's pages (DRX-EXT-15).
  - **BigCommerce:** apps through the APIs, installed and opened through their own URLs (DRX-EXT-12).
  - **WooCommerce:** a plugin installed into the store itself.
  - The extension-locus rows ([`references.tsv`](../studies/class-model/domain/references.tsv)) hold these as their lines state them, each `inferred`.
- **Can a store differ?** Yes, by the apps it installs.
- **Binding:** per installation.
- **Realised as:** three kinds of extension point on the hosted four:
  - the app calls in, and is called back by webhooks;
  - the platform calls the app's function at a named point in a flow;
  - the platform shows the app's page or script.

  WooCommerce's plugin is code inside the store, the self-hosted case (the operating-model rows).
- **Couples:** the checkout's and the fulfilment's flows (the order's extension rows), the payment methods (DRX-EXT-6), and the storefront.
- *A reading:* the four hosted platforms keep the app's code outside the store, and run or show it only at named points. A store adds its own behaviour and its own outside systems there, and the core doesn't change. That is the third store-level change scenario of [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), section 5. No cited line states where an app's own code runs, so this stays a reading.

### V-EXT-4. Access apart from an app in the app store

- **Variants:**
  - **WooCommerce:** a REST API key the merchant generates (money's DRA-EXT-20).
  - **BigCommerce:** a store-level API account the merchant creates (DRA-EXT-25).
  - **Shopify:** custom apps developed in the admin, on every plan, with limited data access on the first (DRA-EXT-25, DRT-EXT-6).
  - **Zid:** a direct API integration page, and private apps on the Professional or Enterprise plan or with API Access (DRA-EXT-25, DRT-EXT-6).
  - **Partners:** they build apps for specific stores on Shopify, Salla and Zid (DRA-EXT-26).
- **Can a store differ?** Yes. A store makes its own credentials for its own systems. Shopify and Zid gate this by plan.
- **Couples:** the scopes (V-EXT-2) and the plan (DR-CFG-2).
- *A reading:* every platform lets a store connect its own system without listing an app, under the same scopes as an app.

## The markets (DR-MKS-1 to DR-MKS-3), at [`8ac3bf0b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/8ac3bf0bbf7c962698b28ec8c21d58c22f1599f0)

Read after the markets' review, corrections and sweep. DR-MKS-1's money rows are read under V-PAY-5.

**The shape the rows show,** before what varies:
- **A market is a store's own selling region:** a group of buyers by where they are. It sets the values a buyer meets there: currency, languages, prices, shipping and a domain.
- **Each value falls back** to the store's, or to a parent's, until the market sets its own.
- **It is the store's, not the platform's.** The platform's countries, the ones it serves, are configuration's (DRR-CFG-11). The two are kept apart throughout.

### V-MKS-1. What a market is, and what matches a buyer to one

- **Variants:**
  - **Shopify:** buyers grouped by conditions: regions (DRF-MKS-1), and sales channels, retail locations or company locations (DRF-MKS-2). A buyer is in a market when its conditions match (DRR-MKS-6).
  - **Salla:** a scope made for a country, region or city (DRR-MKS-9). The store sets how a buyer comes to a market: a top bar, a pop-up, or the buyer's address with no switching (DRT-MKS-10, DRA-MKS-2).
  - **Zid:** a market with its countries (DRF-MKS-1) and its currency (DRT-MKS-2). What matches a buyer: not stated.
  - **BigCommerce:** a storefront channel per country or region (DR-MKS-1). Its market and its channel are one record.
  - **WooCommerce:** no market. It holds store-wide countries it sells and ships to (DRT-MKS-15), and is `absent` from its REST list (DRF-MKS-1, DRS-MKS-1).
- **Can a store differ?** Yes. Each store defines its own markets. How many it may have is bounded by plan (DRR-MKS-10, DRT-MKS-14).
- **Binding:** by the store's setting.
- **Couples:** currency (V-PAY-5), prices and catalogs (V-MKS-3), domains, languages, tax, shipping (V-ORD-4) and the sales channel (V-CHN).
- *A reading:* the class's market is an overlay of buyer-facing values, keyed by where the buyer is, that a store draws for itself. It is no country of the platform's. The platform holds its countries apart from it: the store's country on its business entity, each platform-run service's list of the countries it is open to, and a short list of countries refused, read as data by the platform's services ([`studies/class-model/country/reading.md`](../studies/class-model/country/reading.md#1-where-a-country-appears), sections 1 and 3, and "What a country is in the class"; [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), section 3). A market is the store's own, set without the platform's involvement.

### V-MKS-2. How a market's value relates to the store's

- **Variants:**
  - **Salla:** a market inherits the store's sign-in defaults until its own are saved (DRT-MKS-8).
  - **Shopify:**
    - a market inherits its parent market's shipping where it sets none (DRR-MKS-14);
    - a translation with no market applies in every market (DRR-MKS-22);
    - a field may hold its own value for one market (DRT-MKS-23).
  - **Prices** are copied from the main market, converted, or entered by hand at Zid, and fixed or relative at Shopify (DRT-MKS-19).
  - **BigCommerce:**
    - falls back to the catalog price (DRR-MKS-17);
    - a channel's own settings override the store's global defaults (DRR-CFG-2).
- **Can a store differ?** Yes, value by value, market by market.
- **Binding:** per market, by the store's setting.
- **Couples:** configuration's settings (V-CFG-1), and every value a market can set.
- *A reading:* the class resolves a value in two levels: the store's default, then the market's (at BigCommerce, the channel's) override. One resolution, used by every value that can vary by market, covers what each platform does, with no case for each feature.

### V-MKS-3. A market's products and prices

- **Variants:**
  - **Shopify and BigCommerce:** a catalog or price list, with its own id, assigned to markets (DR-MKS-2, DRF-MKS-11). Shopify's catalog is active, draft or archived (DRS-MKS-3 to DRS-MKS-5). BigCommerce reports a price list's changes and assignments (DRE-MKS-5 to DRE-MKS-10).
  - **Salla and Zid:** a market's products and prices are values of the product or the market.
  - **WooCommerce:** not stated.
  - A market's products (DRF-MKS-12) and its prices (DRF-MKS-13) are each established by the platforms that hold them. Each is `varies` once WooCommerce's absence is written.
- **Can a store differ?** Yes, in what each market offers and at what price.
- **Couples:** products (V-CAT), the order's prices, the sales channel (V-CHN), and the catalogs for business buyers ([`studies/class-model/discovery.tsv`](../studies/class-model/discovery.tsv), SC-7).
- *A reading:* two shapes:
  - a catalog record assigned to markets;
  - values carried on the product.

  The record form also serves Shopify's catalogs for companies, so it covers more of the class.

## Configuration (DR-CFG-1 to DR-CFG-3), at [`8ac3bf0b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/8ac3bf0bbf7c962698b28ec8c21d58c22f1599f0)

Read after configuration's review, corrections and sweep.

**The shape the rows show,** before what varies:
- The store keeps settings, each a keyed value with a scope.
- A plan sets limits as numbers or switches, and lists its features.
- A feature is on or off.
- A setting may name the feature it depends on, and the feature its plans, at Salla (DRF-CFG-2, DRF-CFG-9).

### V-CFG-1. Settings and their scope

- **Variants:** each platform keeps the store's settings in its own shape (DR-CFG-1):
  - **Shopify:** fields of one store object, grouped into sections;
  - **Salla:** keyed settings with types;
  - **Zid:** settings under a namespace;
  - **WooCommerce:** settings in groups;
  - **BigCommerce:** resources per area.
- **Scopes:**
  - the store, for every setting read here;
  - a market at Salla (DRT-MKS-8);
  - a channel at BigCommerce, whose settings override the store's global defaults (DRR-CFG-2, DRE-CFG-2, DRE-CFG-3).
- **Can a store differ?** Yes: that is what a setting is. Who may change one is a staff permission at each platform (named in DR-CFG-1's notes; their rows are STO's).
- **Binding:** by the store's setting, at its scope.
- **Couples:** the markets (V-MKS-2) and the sales channel (V-CHN), which are the scopes besides the store.
- *A reading:* the class's settings are keyed values with a scope chain: store, then market or channel. The scope chain is the same mechanism as V-MKS-2.

### V-CFG-2. The plan: limits, features, and the subscription's states

- **Variants:**
  - **A limit is held three ways** (DRF-CFG-7):
    - as a number: Shopify's resource limits, Zid's `config.limit`, Salla's feature `limit`, BigCommerce's comparison;
    - as a switch: Shopify's entitlements, Zid's policies, Salla's feature `enabled`;
    - as a list of features per plan.
  - **What a plan bounds:**
    - API rate (DRR-CFG-6);
    - locations (DRR-CFG-10);
    - staff accounts (DRR-STO-18);
    - markets (DRT-MKS-14);
    - payment providers and webhooks (DRT-EXT-1, DRT-EXT-5);
    - BigCommerce's yearly sales, with an upgrade past them (DRR-CFG-8).
  - **The subscription:**
    - on a free trial (DRS-CFG-1), paused (DRS-CFG-2), suspended and expired (DRS-CFG-3, DRS-CFG-4);
    - a price per plan and term (DRF-CFG-4);
    - monthly or longer terms (DRR-CFG-5).
- **Can a store differ?** By the plan it chooses. The platform fixes the plans and what each holds.
- **Binding:** per plan.
- **Couples:** every hub's gate. Each gate is written as a rule of the gated record (as DRR-CAT-35), and the plan holds the gate's value.
- *A reading:* across the class, a plan is a bundle of switches and numbers read where they apply. The hubs name a gate, never a plan. So one lookup of the store's entitlements, called by each hub at the point of use, matches every platform. Plan names then never enter a hub.

### V-CFG-3. A feature and who turns it on

- **Variants:**
  - **Every platform holds whether a feature is on** (DRF-CFG-8).
  - **Salla's features** carry the plans and countries they are open to (DRF-CFG-9, DRF-CFG-10), and may belong to an app (DRF-CFG-11).
  - **Not released (Salla) and experimental (WooCommerce)** differ (DRS-CFG-5).
  - **Who turns one on:**
    - WooCommerce's admin users;
    - at Salla, the merchant in settings, or for markets the platform's account manager (a reading, DR-CFG-3's notes);
    - Shopify and Zid: not stated.
- **Can a store differ?** In the switches the platform lets it turn. The platform keeps release, plan and country.
- **Couples:** the plan (V-CFG-2) and the settings tied to features (DRF-CFG-2).
- *A reading:* a feature has two owners:
  - the platform: whether the feature is released, on which plans, in which countries;
  - the store: whether it is on.

  Keeping the two apart lets the platform roll a feature out without a store's setting changing, and a store switch it without the platform's.

## Products (DR-CAT-1 to DR-CAT-7), at [`8ac3bf0b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/8ac3bf0bbf7c962698b28ec8c21d58c22f1599f0)

Read after products' review, corrections and sweep.

**The shape the rows show,** before what varies:
- A product has options, and its variants are combinations of their values (DRR-CAT-20).
- It sits in categories or collections, names a brand and tags, holds media and prices, and has a status.
- What a product is for (a physical good, a download, a booking, a subscription) varies most: V-CAT-1.

### V-CAT-1. What a product is sold as: a kind on the product, or a selling plan beside it

- **Variants:**
  - **A closed list of kinds on the product** (DRF-CAT-4):
    - Salla's eight (among them service, digital, codes, food, donating, booking, group);
    - Zid's classes (voucher, downloadable, grouped, dynamic bundle, crowdfunding, donation);
    - WooCommerce's four.

    A kind can restrict the product's other fields (DRR-CAT-15, Zid), and some kinds are open only on some plans (DRR-CAT-2, DRR-CAT-3).
  - **Shopify:** no kind field. Selling plans sit beside the product, each in a category: subscriptions, pre-orders, try before you buy, or another by a request the platform reviews (DRF-CAT-45, DRR-CAT-29). Each has billing, delivery, pricing and inventory policies (DRF-CAT-47 to DRF-CAT-49). A subscription contract is a record of its own, with states and moves (DR-CAT-6: DRS-CAT-11 to DRS-CAT-18).
  - **BigCommerce:** pre-order fields on the product (DR-CAT-1's notes).
  - What a kind adds to the order (a booking, a download, a pre-order): not stated by any platform.
- **Can a store differ?** In which kinds or plans it uses on each product. The platform fixes the list of kinds. At Shopify, a selling plan outside its listed categories needs a request the platform reviews (DRR-CAT-29).
- **Binding:** per product. A kind's availability is per plan.
- **Couples:** the order and its fulfilment, stock (unlimited stock, DRF-INV-5), money (a subscription's recurring payment) and the plan.
- *A reading:*
  - Salla, Zid and WooCommerce fix each selling model's behaviour in the core, keyed by the product's kind.
  - Shopify keeps the product stable and attaches selling models to it, in categories it lists and reviews.
  - For a model where stores differ without the core changing, the attached selling plan is the shape that grows without changing the product's record.

### V-CAT-2. Variants and options

- **Variants:**
  - **Shopify** states that a product's option values combine to create its variants (DRR-CAT-20). Salla and WooCommerce hold the same link by role.
  - **Store-level attributes** whose values products draw on: Salla, Zid and WooCommerce (DRF-CAT-33).
  - **Bounds:** Shopify's are the shop's resource limits (DRR-CAT-19, DRR-CAT-21); the others are not stated.
- **Can a store differ?** Per product, in its options and variants. The attribute layer is the store's own where held.
- *A reading:* the class shares one shape, product to options to variants. A store-level attribute set is an optional layer above it.

### V-CAT-3. Grouping: categories the product names, or collections by rule

- **Variants:**
  - **Salla, Zid and WooCommerce:** the product names its categories (DRF-CAT-7), in a tree (DRF-CAT-37; Zid at most three levels, DRR-CAT-24).
  - **Shopify:** collections, filled by hand or by a rule set (DRF-CAT-39), with no parent. A standard taxonomy is beside them (DRF-CAT-10, DRF-CAT-43).
  - **Brands** (DRF-CAT-8) and **tags** (DRF-CAT-9) on the product.
  - Rule-based membership is stated only by Shopify.
- **Can a store differ?** Yes, in its own grouping.
- *A reading:* two mechanisms:
  - membership the product carries;
  - membership a rule computes.

  Shopify's rule form serves the storefront's dynamic groupings. The tree serves navigation.

### V-CAT-4. A product's status, apart from its availability and its stock

- **Variants:**
  - **The statuses:**
    - active (DRS-CAT-1), draft (DRS-CAT-2), archived (Shopify, DRS-CAT-3);
    - hidden (Salla, DRS-CAT-5);
    - published, pending, private (WooCommerce, DRS-CAT-19 to DRS-CAT-21);
    - deleted and restored (DRS-CAT-7, DRS-CAT-8).
  - **Salla also holds `out` (DRS-CAT-6), which is stock's state.**
  - **Availability on a channel is a publication** (DRF-CAT-2, V-CHN).
  - **Who sets a status:** an app or staff at Shopify; the author at WooCommerce, with WordPress setting the trash status; the merchant at Salla (DR-CAT-1's notes).
- **Can a store differ?** Not in the list of statuses: it is the platform's.
- *A reading:* Shopify keeps three things apart:
  - a product's lifecycle (its status);
  - where it is offered (its publications);
  - whether it can be bought (its stock).

  Salla folds stock's state into the status. Keeping the three apart lets each change without the others.

## Inventory (DR-INV-1 to DR-INV-5), at [`8ac3bf0b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/8ac3bf0bbf7c962698b28ec8c21d58c22f1599f0)

Read after inventory's review, corrections and sweep.

**The shape the rows show,** before what varies:
- Stock is a quantity of an item at a place.
- A place is a record of its own, with flags that tie it to selling and fulfilling.
- Stock changes through movements, each with a reason and an actor.
- WooCommerce holds stock per item only, with no place.

### V-INV-1. Where stock lives, and which quantities

- **Variants:**
  - **Per item and place:**
    - Shopify (an `InventoryLevel` per item and location: DRF-INV-1, DRF-INV-2);
    - Zid (a stock record per product or variant and location);
    - Salla (a quantity per branch, DRF-INV-2);
    - BigCommerce (per location: safety stock, in-stock flag, warning level: DRF-INV-21, DRF-INV-6, DRF-INV-8).
  - **Per item only:** WooCommerce (DRF-INV-4).
  - **Named quantities** (DRF-INV-3):
    - Shopify: available, on hand, committed, reserved, incoming, damaged, quality control, safety stock;
    - Salla: total, available, committed, inbound, outbound, reserved, unavailable, standby;
    - Zid: available only.
  - **Unlimited stock:** Salla and Zid (DRF-INV-5). **Whether stock is tracked:** Shopify and WooCommerce (DRF-INV-39).
  - **Selling past zero:** a choice per item at Shopify and WooCommerce (DRF-INV-7); absent at Zid.
- **Can a store differ?**
  - In its places (bounded by plan, DRR-CFG-10);
  - in tracking and selling past zero per item;
  - at BigCommerce, whether the storefront counts one location or all (DRT-INV-9).
- **Couples:** the order's fulfilment place (V-ORD-3), the market's branches (DRF-MKS-7), a place's channels (DRF-INV-18) and the plan.
- *A reading:* the class converges on stock per item and place, with named quantities. WooCommerce's stock per item is that model with a single place. What happens to selling when tracking is off is stated by no record.

### V-INV-2. What moves stock, and the record of each move

- **Variants:**
  - **Adjustments:**
    - Shopify's adjustment group, with a reason and a reference to what caused it, an order among them (DRF-INV-23, DRF-INV-27);
    - Salla's quantity change, with a mode and a reason, and a reason required to lower stock (DRF-INV-28, DRR-INV-6);
    - Zid's stock history;
    - BigCommerce's absolute or relative adjustments.
  - **Who made each move** is recorded (DRF-INV-26, DRA-INV-4).
  - **Transfers:** Shopify and Zid (DRF-INV-29 to DRF-INV-34). **Counts:** Zid (DRF-INV-35 to DRF-INV-37). **Purchase orders:** Shopify (DR-INV-5).
  - **On a sale:** BigCommerce moves stock when an order is placed, or completed or shipped, by the store's setting. Reservations before payment are the order's (DRR-ORD-13, DRR-ORD-21, DRR-ORD-28). Return to stock is by order status (DRT-ORD-9).
- **Can a store differ?** In when a sale or a return moves stock: BigCommerce's setting, and the order statuses that return stock.
- **Couples:** the order's lifecycle (V-ORD-1), returns, and the permissions on each kind of move (STO's).
- *A reading:* the class keeps a movement as a record with a reason, an actor and what caused it. The quantity is what the movements leave. A model that holds the movements and derives the quantity matches every platform that states either.

### V-INV-3. The place, shared by stock and fulfilment

- **Variants:** a place has:
  - a kind (DRF-INV-11);
  - whether it is active (DRF-INV-12);
  - an address (DRF-INV-13);
  - whether it is the default (DRF-INV-14);
  - whether it fulfils orders that ship (DRF-INV-15), offers pickup (DRF-INV-16), or sells in person (DRF-INV-17, Salla);
  - its channels (DRF-INV-18, Zid);
  - the fulfilment service behind it (DRF-INV-19).

  At BigCommerce, its enabled flag also decides whether it takes orders and counts toward what the storefront can sell.
- **Can a store differ?** Yes, in its places and their flags.
- **Couples:** fulfilment routing (V-ORD-3), pickup (V-ORD-4), the market's branches, and the channel.
- *A reading:* the place is one record that inventory and fulfilment share. Its flags decide which flows use it, so adding a flow (a pickup point, a store's counter) is a flag on the place, not a record of its own.

## Customers (DR-CUS-1 and DR-CUS-2), at [`8ac3bf0b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/8ac3bf0bbf7c962698b28ec8c21d58c22f1599f0)

Read after customers' review, corrections and sweep.

**The shape the rows show,** before what varies:
- A customer holds contact details, addresses and their orders, with tags or groups.
- How a buyer signs in is the store's setting.
- A customer belongs to one store wherever the rows state it.

### V-CUS-1. How a buyer signs in

- **Variants:**
  - **Salla:** SMS, WhatsApp, email and social accounts, each a store setting (DRT-CUS-1 to DRT-CUS-4), with at least one on (DRR-CUS-5); reCAPTCHA (DRT-CUS-7, DRT-CUS-8).
  - **Shopify:** a one-time code by email, with no password (DRR-CUS-16), and the store's own identity provider on a plan (DRT-CUS-5).
  - **WooCommerce:** a login name and password (DRF-CUS-12).
  - **BigCommerce:** an app's single sign-on (DRX-CUS-2).
  - **Guards:** sign-in before browsing or before checkout (DRT-CUS-9, DRT-CUS-10). The countries a code serves (DRT-CUS-6). Sign-in per market at Salla (DRT-MKS-8).
- **Can a store differ?** Yes, in its methods and guards, from the platform's list.
- **Binding:** by the store's setting, at Salla per market.
- *A reading:* sign-in is a store's choice from the platform's methods, and identity can come from outside (an identity provider, an app's sign-on). A model with the method as a setting, and the identity source as an extension point, covers the class.

### V-CUS-2. Which stores a buyer's account reaches

- **Variants:**
  - **Salla:** a record of the customer per store, with its own id and an approval status (DRF-CUS-10); a flag the platform sets from customers' data across its stores (DRS-CUS-12, DRA-CUS-2).
  - **BigCommerce:** the store's channels a customer can access (DRF-CUS-41), and an event when that access changes (DRE-CUS-19).
  - **WooCommerce:** a WordPress user account with a role (DRF-CUS-11, DRF-CUS-13).
  - **Shopify and Zid:** not stated.
- **Can a store differ?** BigCommerce lets a store set a customer's access by channel.
- *A reading:* the customer stays inside the store's boundary, as the store's records do (V-STO-1). The only cross-store element is the platform's own flag at Salla.

### V-CUS-3. Grouping buyers: by rule, or by membership

- **Variants:**
  - **Shopify:** a segment defined by a query on facts about customers (DRF-CUS-34), with its events (DRE-CUS-16 to DRE-CUS-18).
  - **Salla:** groups whose members are added by hand or by conditions (DRF-CUS-34 to DRF-CUS-36). Every new customer goes into the default group (DRR-CUS-12). A group carries its own payment and shipping methods (DRF-CUS-37).
  - **BigCommerce:** segments whose members are added explicitly (DRF-CUS-35), and one customer may be in one or more (page 025).
  - **Tags:** Shopify and Zid (DRF-CUS-27).
- **Can a store differ?** Yes.
- **Couples:** at Salla, the checkout's payment and shipping methods. Elsewhere, discounts (V-MKT) and marketing.
- *A reading:* two mechanisms:
  - membership the store maintains;
  - a segment a rule computes.

  Salla alone binds checkout behaviour to a group. Elsewhere a group is a target other records point to.

### V-CUS-4. Consent, and removing a customer's data

- **Variants:**
  - **Marketing consent per channel**, as the customer's fields with states and events: Shopify (DRF-CUS-22 to DRF-CUS-24, DRS-CUS-6 to DRS-CUS-11).
  - **Cookie consent as a storefront setting:** Salla and BigCommerce (DRT-CUS-16), Shopify by country and region (DRT-CUS-17). WooCommerce's privacy text (DRT-CUS-18).
  - **Removal:**
    - Shopify's redaction topics (DRE-EXT-22);
    - WooCommerce's exporters and erasers (DRA-CUS-5, DRT-CUS-23);
    - Salla's Merchant API's customer export and delete (named at their keys).
- **Can a store differ?** In its consent settings, by country at Shopify.
- *A reading:* consent is held two ways:
  - Shopify's, as a fact of the customer per channel;
  - the others', as a setting of the storefront.

  Removal is a platform mechanism a store or an app is told of.

## Custom data (DR-CNT-1 and DR-CNT-2), at [`dfd52f67`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/dfd52f675b79beaa37d3ffae7cab57d08b3f0ac9)

Read after custom data's review and corrections. It is read before GM because a store's own data on the core records is half of how stores differ while the core stays the same: the data half, beside the behaviour half of V-EXT-3 ([`studies/class-model/discovery.tsv`](../studies/class-model/discovery.tsv), SC-1).

**The shape the rows show,** before what varies: every platform lets a store put its own values on the platform's records, each under a key (DRF-CNT-1, established by the platforms that state it). Whether a value has a definition, with a type and an access level, is what varies.

### V-CNT-1. The custom field: a value with or without a definition

- **Variants:**
  - **Shopify:**
    - a definition with its own id (`MetafieldDefinition`): a namespace and key, a type, validations, access per API, capabilities (DRF-CNT-4, DRF-CNT-6, DRF-CNT-8; DRS-CNT-1 to DRS-CNT-3);
    - a value (`Metafield`) on its owner, identified by owner, namespace and key (DRR-CNT-2), stored as a string (DRR-CNT-4), pointing to its definition if it has one (DRF-CNT-3).
  - **Salla:** a group of typed fields for one kind of record (DRF-CNT-2, DRF-CNT-6), with at least one field (DRR-CNT-6). Its values: not stated.
  - **Zid:** on the product, each field holds its definition and its value together (DR-CNT-1).
  - **WooCommerce:** a key and a value on each item, with no definition (DRF-CNT-16, DRF-CNT-5).
  - **BigCommerce:** a namespace, key and value, a permission set on each value, and the API account that owns it (DRF-CNT-16, DRF-CNT-18, DRF-CNT-19). No definition.
  - **Which records carry it:** most at Shopify (DRF-CNT-2); orders and products at Salla; the product and variant at Zid; products, variations and orders at WooCommerce; the store, catalog, carts and locations at BigCommerce (DRF-CNT-1).
- **Can a store differ?** Yes: that is its purpose. The store defines its fields, where the platform holds definitions (DRA-CNT-1), and on Salla and Zid only on some plans (DRR-CNT-1).
- **Binding:** by the store, per field.
- **Who reads and writes:**
  - Shopify sets it per definition: the merchant alone, the merchant and other apps, or only the owning app (DRA-CNT-2, DRA-CNT-3, DRA-CNT-12), with storefront access set per definition (DRF-CNT-8);
  - BigCommerce sets it per value, by its permission set and owning account.
- **Couples:** every core record, the API and its scopes (DRA-EXT-70, DRA-EXT-71), the storefront, and the events (DRE-CNT-1 to DRE-CNT-6).
- *A reading:* the class shares a key and a value on a record. The definition is the richer form: it carries the type, the validation and who may read or write, so a store's own data can be shown to apps and the storefront safely. For a model where stores differ without the core changing, every core record carries a place for the store's own values, governed by a definition the store owns.

### V-CNT-2. A record type the store defines

- **Variants:** Shopify alone: a metaobject definition and its entries, draft or active, with capabilities (DR-CNT-2; DRS-CNT-4, DRS-CNT-5). Salla and WooCommerce are `absent` from their complete lists. Zid and BigCommerce: `not held`.
- **Can a store differ?** At Shopify, in record types of its own.
- *A reading:* this is the furthest reach of a store's own data. It rests on the same definition as V-CNT-1, with the definition owning entries instead of attaching to a platform record. So a model with typed definitions can add it without a new mechanism.

## Discounts (DR-MKT-1 and DR-MKT-2), at [`dfd52f67`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/dfd52f675b79beaa37d3ffae7cab57d08b3f0ac9)

Read after discounts' review and corrections.

**The shape the rows show,** before what varies: a discount is conditions and an effect, applied by a code or automatically. Conditions cover items, buyers, minimums, dates, usage limits, channels, payment methods and markets. The effect is an amount, a percentage, a free item or free shipping. A coupon is a discount with a code.

### V-MKT-1. What a discount is, and how a code relates to it

- **Variants:**
  - **Shopify:** a discount node, code or automatic (DRF-MKT-1), of four kinds: amount off, buy X get Y, free shipping, an app's (DRF-MKT-2). Its codes are kept apart, several per discount (DR-MKT-2, DRF-MKT-28).
  - **Salla:**
    - coupons that carry their own terms and code (DRF-MKT-26);
    - coupons in a counted group, and a parent coupon's child coupons, each a coupon of its own (DRF-MKT-34, DRF-MKT-35);
    - special offers of seven types;
    - bank offers (DRF-MKT-14).
  - **Zid:** coupons with their own terms, by code or automatic; bundle offers with conditions and actions (DRF-MKT-3, DRF-MKT-4, DRF-MKT-6); bank discounts.
  - **WooCommerce:** a coupon with its own terms, of three types (complete list).
  - **BigCommerce:** a promotion, its condition and action (DRF-MKT-6), automatic (DRF-MKT-1), and a coupon for a code (DRF-MKT-26).
  - **An app's discount logic** the platform runs: Shopify's discount functions and app discount types (DRX-MKT-1 to DRX-MKT-3), and its function that accepts or rejects a buyer's codes (DRX-MKT-5). WooCommerce's filter adds coupon types (DRX-MKT-4).
- **Can a store differ?** Yes. Each store composes its own discounts from the platform's conditions and effects, and at Shopify from an app's logic.
- **Binding:** per discount.
- **Couples:**
  - the order's line and its allocations (DRF-ORD-64);
  - the checkout's pricing;
  - customers' groups (V-CUS-3), markets (DRF-MKT-11) and channels (DRF-MKT-13).
- *A reading:* the general form is BigCommerce's and Zid's bundles: conditions and an action. A coupon is that form with a code. Shopify's codes as a list beside the discount cover the platforms that put one code on the coupon, as the case of one. So one record of conditions and effects, with its codes beside it, holds every platform's discount.

### V-MKT-2. How discounts combine

- **Variants:**
  - **Shopify:** combination classes on each discount (DRF-MKT-18); one product discount per cart line by default, and several codes per order (DRR-MKT-4).
  - **Salla:**
    - offers by priority, the most recent first;
    - coupons before offers, except fixed-price offers (DRR-MKT-3, DRT-MKT-1);
    - a coupon with an offer only where the offer allows it (DRR-MKT-6);
    - 1 to 5 offers and 1 to 5 coupons per cart (DRR-MKT-4).
  - **Zid:** conditions all, any or none (DRR-MKT-5), and several discounts by plan policy (DRT-MKT-2).
  - **WooCommerce:** individual use (DRF-MKT-18) and sequential calculation.
  - **BigCommerce:** not stated.
- **Can a store differ?** Yes, per discount (Shopify's classes, WooCommerce's individual use) or store-wide (Salla's priority, settings).
- **Couples:** the checkout's pricing step, tax and shipping.
- *A reading:* every platform that states it evaluates a set of eligible discounts under rules of combination and order. So the checkout holds a pricing step whose order is fixed and whose rules are the discounts' own. Where in the step discounts fall, against tax and shipping, is not stated by these rows.
- **States and events:**
  - statuses (DRS-MKT-1 to DRS-MKT-12), with Shopify's moves (DRS-MKT-13, DRS-MKT-14);
  - Salla contradicts itself on a coupon's and an offer's statuses (DRF-MKT-17, DRS-MKT-4);
  - created, updated, deleted, restored, and a coupon applied (DRE-MKT-1 to DRE-MKT-5).

## The sales channel (DR-CHN-1 and DR-CHN-2), at [`dfd52f67`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/dfd52f675b79beaa37d3ffae7cab57d08b3f0ac9)

Read after the channel's review and corrections.

**The shape the rows show,** before what varies: a channel is an outlet the store sells through. Many records carry a reference to it: the order, a location, the customer, a payment profile, a discount. Making products available on it varies most.

### V-CHN-1. What a channel is, and who creates it

- **Variants:**
  - **Shopify:** a connection to an outside platform, bound to the merchant's account there and run by an app (DRF-CHN-3, DRF-CHN-4), created by a sales-channel app for a surface it owns or represents (DRA-CHN-1, DRR-CHN-3).
  - **Salla:** five settings entries, each a channel: the store app, Mahally, Salla Point, Souq Eljomla, landing pages (DRF-CHN-1, DRF-CHN-8). One not open to the store shows disabled (DRR-CHN-4).
  - **Zid:** an id, a name, an active flag, and a type, internal or external with a reference (DRF-CHN-1, DRF-CHN-3, DRF-CHN-5, DRF-CHN-8).
  - **BigCommerce:** the channel is the market's record, a storefront per region, with types and statuses (DR-MKS-1, DRS-MKS-6 to DRS-MKS-10), created by the merchant (DRA-CHN-2).
  - **WooCommerce:** marketing channels an extension registers (DRX-CHN-2).
- **Can a store differ?** Yes, in the channels it connects, most through an app or an integration.
- **Couples:** the order's source (DRF-ORD-38), locations (DRF-INV-18), the customer's access (DRF-CUS-41), payment profiles (DRF-EXT-9), discounts (DRF-MKT-13), and the market at BigCommerce.
- *A reading:* a channel is held by reference on the records sold through it, not as a container around them. Most channels are an app's or an integration's, so a channel is where V-EXT-3's outside systems meet the catalog and the order. BigCommerce's use of the channel as its market shows the two can coincide, without either needing the other.

### V-CHN-2. How products reach a channel: a publication, or a field on the product

- **Variants:**
  - **Shopify:** a publication with its own identity, tied to channels and to a catalog (DRF-CHN-10, DRF-CHN-11), holding its products and collections (DRF-CHN-12). Each resource's publication carries a date and whether it is published or staged (DRF-CHN-14 to DRF-CHN-16, DRS-CHN-5, DRS-CHN-6). A future publish date is possible where the channel supports it (DRR-CHN-8).
  - **Salla:** a field on the product, the category and the brand (DRF-CAT-2, DRF-CAT-42, DRF-CAT-61).
  - **BigCommerce:** a channel's listings (DRF-MKS-12), and products assigned or removed (DRE-CAT-6, DRE-CAT-7).
  - **Zid:** not stated.
  - **WooCommerce:** the product's own published event (DRE-CAT-5).
- **Can a store differ?** Yes, in what each channel offers, and at Shopify when.
- **Couples:** products' status (V-CAT-4), the market's catalog (V-MKS-3), and stock per channel (V-INV-1).
- *A reading:* Shopify's publication keeps the set a channel offers apart from the product, so a product's record doesn't change as channels come and go, and a schedule or a catalog attaches to the set. A flag on the product is the same thing with the set held as one field per product.

## What the reading doesn't cover yet

- **Each platform's reach** (the founder's axis, "market scope") is recorded, with the other three axes: 20 rows in the records' [`references.tsv`](../studies/class-model/domain/references.tsv) (DR-STO-2, DR-EXT-5, DR-MKS-1), each `inferred` but Zid's tenancy, which its lines don't state. It is read where it bears, in V-STO-1, V-EXT-3 and V-MKS-1.
- **The hubs and the three discovered records are all read here.** What else discovery finds is routed in [`studies/class-model/discovery.tsv`](../studies/class-model/discovery.tsv). A record read later gets its section here when its rows are reviewed and corrected.
