# Where the class varies: the architecture's reading of the domain's records

**What this is.** For each hub whose records have landed, the places where the reference platforms differ in a way that cuts across several of the hub's rows, read for architecture. The domain's rows hold the facts, each platform's cell at its evidence. This file holds the architect's reading of them. It sits on architecture's side, and nothing in it is written back into the domain's rows (`studies/class-model/briefs/DR-domain-design.md`, section 6).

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

**How it is used.** It is a source for `architecture/plan.md`:
- section 1, "what varies";
- section 4, the options kept and their binding times;
- section 5, the change scenarios.

The choice among variants is made there, on the decision side, never here.

**What it is not, and what it reads for.** It is not a verdict on which platform is better. It reads for the property that `architecture/plan.md`, section 5, sets as change scenarios. Stores, in any country, differ in their order workflow, their money's path and their integrations. Through all of that, the core stays the same, and no store's choice reaches another store. The platform's reach is a second, weaker signal. Both are tested against the rows at each point, never assumed. Each point says what the rows show, and where they don't say.

**Words.** This file avoids "market", because the word means three things here:
- the plan's sense: a country Sharrwah serves (`PLAN.md`, section 1);
- Shopify's sense: a selling region inside a store;
- the founder's axis: a platform's reach.

So a country is written as a country, a store's selling region is named so, and a platform's reach is its reach.

**When.** It is written after each hub's rows are merged and checked. The hub's runs don't wait for it. Each judgement is *a reading*, citing the rows and their status at the commit given. The independent review of the architecture plan before GM checks it.

## Money (DR-PAY-1 to DR-PAY-5, DR-ORD-1, DR-STO-1, DR-MKS-1, DR-EXT-1 to DR-EXT-3), at `d6e65a76`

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
- *A reading:* this is where stores most need to differ, and where the platforms differ most. At Salla and Zid, a store can switch on a whole platform-run flow; at Shopify and WooCommerce, it gets an offline method and nothing more. Neither is the class's default. For a model that lets each store differ, the order and the payment need a cash-on-delivery path that assumes neither. The flow's own states are not yet held; the order's run reads them (`DR-run-ord.md`, question 7).

### V-PAY-5. Currency: one amount, or the store's and the buyer's

- **Variants:**
  - **Every platform:** a currency carried with each amount (DRF-PAY-50, established) and an ISO 4217 code (DRF-PAY-51, established).
  - **The order:** keeps the buyer's and the store's currency, and the rate (DRF-ORD-12 to DRF-ORD-14, established). The payment side converts (DRR-PAY-52, established).
  - **Shopify:** gives every money field both amounts (DRF-PAY-52, open, Shopify) and pays out in several currencies (DRT-PAY-12, established: Shopify, WooCommerce).
  - **Zid:** charges prices shown in another currency in the store's currency (DRR-PAY-51).
  - **WooCommerce:** one base currency per store (DRR-PAY-88).
- **Can a store differ?** Yes:
  - each store sets its currencies, its default and its rates (DRT-PAY-8 to DRT-PAY-10, established);
  - its base currency is fixed: one per store at WooCommerce (DRR-PAY-88), and changed after the first sale only through support at Shopify (DRR-PAY-87).
- **Binds at:** a store's setting, and the buyer's location for what is shown (DRR-PAY-50, Salla).
- **Realised as:** settings, with conversion done by the payment side.
- **Couples:** every amount, the prices, the payouts and the reports.
- `architecture/plan.md`, section 4, already keeps the currency record as an option.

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

## The order (DR-ORD-1 to DR-ORD-10), at `a65cff18`

Read after the order's review and its corrections. The statuses are the merge's, before the role rule (`domain/roles.tsv`), which doesn't touch the order's rows.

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
  - downloads (DRT-ORD-12, WooCommerce);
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

## What the reading doesn't cover yet

- **Each platform's reach** (the founder's axis, "market scope") is not yet recorded. The design's `references.tsv` holds a reference's place on the founder's four axes (decided 12 December), and it is empty. The store's, the market's and the extension contract's runs fill it (`DR-run-sto.md`, `DR-run-mks.md`, `DR-run-ext.md`). Until then, the lens above rests on the rows alone.
