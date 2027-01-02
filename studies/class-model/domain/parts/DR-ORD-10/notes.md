# DR-ORD-10, the carrier or fulfilment service (a grouping): part ORD-B, first run

## Identifiers used

From [`select/ord.tsv`](../../select/ord.tsv), part ORD-B, for this record:
- Shopify `FulfillmentService` (1 hop), `DeliveryCarrierService`; the list [`tracking-carriers/capture-plus@return-form`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/tracking-carriers/capture-plus@return-form) (not cited: 204 carrier names a return's tracking can name, one store's form).
- Salla `GET /shipping/companies/`, `GET /shipping/companies/{company_id}`; the structure answer [`shipping-carriers/real-merchant@en`](https://github.com/Hamza-ye/observed-sa/tree/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/shipping-carriers/real-merchant@en).
- Zid the answer `GET hermod.zid.sa/v1/managers/store/shipping/store-couriers`.
- WooCommerce `WC_REST_Shipping_Methods_Controller`.
- BigCommerce `rest/integrations/shipping-provider.md`.
- Statements of [`select/ord-ORD-B-statements.tsv`](../../select/ord-ORD-B-statements.tsv) on CM-SHP-004, CM-SHP-011, CM-SHP-012, CM-SHP-015.

## cap_ids (a reading)

CM-SHP-004 (rates from a third party: DRX-ORD-506, DRT-ORD-518), CM-SHP-011 (fulfilment services: DRF-ORD-570, DRF-ORD-571, DRX-ORD-508, DRR-ORD-518), CM-SHP-012 (the fulfilment network: DRA-ORD-510), CM-SHP-015 (carriers).

## Counts

- Rows: 1 record, 8 fields, 3 events, 3 extension points, 7 settings, 10 rules, 3 actors, 2 qualities (after the corrections: DRF-ORD-573, DRT-ORD-524, DRT-ORD-525, DRT-ORD-528, DRT-ORD-532, DRR-ORD-525, DRR-ORD-527, DRR-ORD-529, DRA-ORD-511, DRA-ORD-512, DRQ-ORD-505 and DRQ-ORD-506 added).
- Class items Shopify alone holds: 6 (DRF-ORD-571, DRX-ORD-508, DRR-ORD-518, DRR-ORD-519, DRR-ORD-529, DRA-ORD-512), and two qualities (DRQ-ORD-505, DRQ-ORD-506).
- Extract rows cited here: 22. Left at their keys: Shopify's carrier service name, icon, formatted name and service discovery; the fulfilment service's handle, name, inventory and tracking flags; Salla's company name, slug and the instance's logos, descriptions, reviews and services; Zid's courier names, logos, pickup city, features label and pagination; WooCommerce's shipping method id, title and description (Flat rate, Free shipping, Local pickup: method types, not carriers); BigCommerce's headings on authentication and connection options.

## Readings, for the review

- **Root types:** Shopify `DeliveryCarrierService` (a rate provider) and `FulfillmentService` (a third-party warehouse); Salla `ShippingCompany`; Zid a store courier (instance); WooCommerce the settings section Shipping providers; BigCommerce Shipping Carrier Connections and the Shipping Provider API. Basis, after review, `declared meaning: shopify, salla, bigcommerce; role: zid, woocommerce`, `differ` (BigCommerce's pages describe carrier connections and the provider endpoints BigCommerce consumes): Shopify's carrier service returns rates to the platform; Salla's and Zid's carriers are companies a store activates to carry and label shipments; a fulfilment service stores and ships for the merchant. Carriers that receive the shipment and services that store the merchant's goods are kept in separate rows.
- **DRF-ORD-566, DRF-ORD-568, DRF-ORD-570**, `declared meaning: shopify; role: …`, `same`: Salla's and Zid's cells are instances, which carry no description.
- **DRF-ORD-569**, after review `declared meaning: salla; role: zid`, `same`: Zid's count of cash-on-delivery cities on a courier; Salla's instruction to enable cash on delivery and its agreed commission in a custom carrier's pricing, and one listed carrier naming cash on delivery among its services. The field says cash on delivery is offered with the carrier; who collects is not stated.
- **DRX-ORD-506**, after review `declared meaning: shopify, woocommerce, bigcommerce`, `same` (BigCommerce: "The Rate request is made by BigCommerce to get shipping quotes from the provider.").
- **DRT-ORD-532**, `declared meaning: salla, zid`, `same`: the store orders its carriers by priority (Salla: "Set carrier priorities from the shipping page."; Zid's shipping settings name ordering delivery companies by priority).
- **DRF-ORD-573**: Salla's carrier list holds `supports_salla_awb` and `activate_kyc_policy`, without description; read by their names only.
- **DRX-ORD-507**, `declared meaning: salla, zid`, `same`: shipping apps that integrate a carrier into the store.
- **DRA-ORD-510**, `declared meaning: shopify, zid`, `same`: providers that store the merchant's stock and fulfil orders, a party other than the platform (Zid states it does not store merchants' products itself).

## The coordinator's questions

**Question 2.** A carrier's state is whether it is active (DRF-ORD-566) and, on Salla, how it is activated (DRF-ORD-567). Events: Salla's company added, updated, removed (DRE-ORD-548 to DRE-ORD-550). Shopify, Zid, WooCommerce, BigCommerce: carrier events are not stated in their selected sources.

**Question 5, what assigns a shipment to a carrier.**
- Salla: an order is assigned to a carrier by the store's carrier priority (DRR-ORD-517, DRT-ORD-532), automatically where the store sets it (DRT-ORD-519); an order across branches goes to the lowest-cost carrier or by the carriers' priority, and free-shipping orders to a chosen carrier (DRT-ORD-502, DR-ORD-4); carriers are shown at checkout in the platform's recommended order where the store sets it (DRT-ORD-525), one in-house carrier where rates match (DRT-ORD-528); routes rank carriers at checkout (DR-ORD-9); carriers are activated automatically (DRR-ORD-525); whether a carrier takes the platform's waybills (DRF-ORD-573).
- Zid: the store orders its carriers by priority (DRT-ORD-532); the merchant assigns the order's shipping method by hand where the order states it must (DRA-ORD-511); the platform's shipping service gives the merchant several carriers (DRR-ORD-527). How the priority assigns an order, and Zid's auto-dispatch, are not stated in these rows (the shipping-prioritization page and the plan policy `order_management_new_order.auto_dispatch` are names only, left at their keys).
- Shopify: a carrier service quotes rates the buyer chooses from (DRX-ORD-506); fulfilment services accept or reject requests (DRA-ORD-501, DRX-ORD-508); the platform suggests the shipping service for each order when labels are bought (DRA-ORD-512), and the merchant's preferred carriers and services display first there (DRR-ORD-517); on a draft order that requires shipping, the merchant chooses the rate (DRA-ORD-511). How a carrier is assigned to a fulfilment otherwise: not stated.
- WooCommerce and BigCommerce: not stated beyond rates quoted by a plugin or a registered carrier (DRX-ORD-506).

**Question 6, rules and bounds.** DRR-ORD-517 to DRR-ORD-523, DRR-ORD-525, DRR-ORD-527, DRR-ORD-529 (only the app that created a fulfilment service can edit its place); delivery times and terms of two carrier services through Shopify's labels (DRQ-ORD-505, DRQ-ORD-506). Rates from a third party are gated by plan on Shopify and BigCommerce (DRT-ORD-518); a carrier service is deactivated when the store's plan no longer qualifies (DRR-ORD-519).

**Question 7, cash on delivery and the carrier.** Zid's courier states how many cities it serves with cash on delivery (DRF-ORD-569, one store's answer); Salla lets a merchant enable cash on delivery in a custom carrier's pricing with an agreed commission, and one listed carrier names it among its services (DRF-ORD-569). Who collects it: not stated. Salla's shipment holds a cash-on-delivery amount (DRF-ORD-528), described as "Shipment Cash On Delivery Amount". How the carrier remits and the platform settles: money's (DRR-PAY-9, DRR-PAY-10, DRR-PAY-11, DRR-PAY-25, DRR-PAY-44, DRF-PAY-60). A state or event marking the carrier's collection or its remittance: not stated on any platform.

## Left at their statements, and why

- Zid's and Shopify's statements that the platform is an intermediary and not responsible for carriage (`ZD-C-060/responsible/ZD-S-0839`, `ZD-S-0841`, `ZD-C-061/responsible/ZD-S-0850`, `ZD-S-0851`, `SH-C-116/responsible/SH-S-0613`, `SH-S-0614`): terms of the parties, not rows of this record.
- The fees a shipping app pays the platform (`ZD-C-061/boundary/ZD-S-0853`, `ZD-S-0854`, `ZD-C-060/boundary/ZD-S-0844`): the platform's charges, money's.
- Salla's 81 feature flags naming carriers (one store's `dashboard-features`): one is cited as an example in DRT-ORD-520; the others are CFG's plan gates.
- BigCommerce `BC-C-070/decides/BC-S-0377` (real-time rates from named carriers) has no `cite_key`: not cited.

## Records proposed

- **The fulfilment service** (Shopify `FulfillmentService`) apart from the carrier: held here in the same grouping; a record of its own would keep warehouses that store the merchant's goods apart from carriers.
- **Salla's branch as a fulfilment centre** (`POST /branches Branch.fulfillment_center` in [`extract/skeleton/salla.tsv`](../../extract/skeleton/salla.tsv)): the branch is DR-INV's; named here only.

## Corrections after review ([`review/ord.tsv`](../../review/ord.tsv), [`review/ord-corrections.tsv`](../../review/ord-corrections.tsv))

- DR-ORD-10 and DRX-ORD-506 (now established): BigCommerce's, and WooCommerce's, own descriptions put them in the `declared meaning` group. DRF-ORD-569: Salla's phrase is its description (`declared meaning: salla; role: zid`, now open), and its name no longer says the carrier collects.
- DRR-ORD-517 and DRT-ORD-519: Zid's cells (a dashboard route and a plan policy key) are taken out; they were joined to Salla's by their names. Both rows are Salla's alone.
- Added from the review: DRA-ORD-511 (Zid's `should_merchant_set_shipping_method`) and DRF-ORD-573 (Salla's `supports_salla_awb`, `activate_kyc_policy`).
- The re-read of ORD-B's long statements added DRA-ORD-512, DRQ-ORD-505, DRQ-ORD-506, DRR-ORD-525, DRR-ORD-527, DRR-ORD-529, DRT-ORD-524, DRT-ORD-525, DRT-ORD-528, DRT-ORD-532, and Salla's carrier service in DRF-ORD-569.

## Shopify's not-held cells read again (part 5 of the not-held reading)

Each row's outcome, steps and note are in [`studies/class-model/domain/review/shopify-not-held-run5.tsv`](../../review/shopify-not-held-run5.tsv); where each row left `not held` was looked for, in [`studies/class-model/domain/review/not-held-reads-part5.tsv`](../../review/not-held-reads-part5.tsv). Every basis and `meanings` below is a reading, for the review.

- **Held as itself:** DRR-ORD-522 (rates negotiated on the merchant's connected carrier account), DRR-ORD-525 (carrier-calculated rates marked up or discounted), DRR-ORD-527 (labels from several carriers, charged to the card on the Shopify account: `declared meaning: zid, shopify`), DRT-ORD-525 (a delivery customization reorders delivery options at checkout). `role` unless named; all `differ`.
- **Absent from WebhookSubscriptionTopic:** DRE-ORD-548, DRE-ORD-549, DRE-ORD-550 (carrier services have mutations, no topics).
- **Held in another row:** DRT-ORD-519 (DRT-ORD-505, the pointer's Flow action), DRT-ORD-520 (DRT-ORD-518's plan gate), DRT-ORD-524 (DRA-INV-1, FulfillmentService.inventoryManagement), DRT-ORD-532 (DRT-ORD-525), DRX-ORD-507 (DRX-ORD-506).
- **Not held in part 5** (each read again in part 13, below): DRA-ORD-511, DRF-ORD-567, DRF-ORD-569, DRF-ORD-573, DRR-ORD-520, DRR-ORD-521, DRR-ORD-523, DRT-ORD-528.

## Shopify's not-held cells read again (part 13 of the not-held reading)

Each row's outcome, steps and note are in [`studies/class-model/domain/review/shopify-not-held-run13.tsv`](../../review/shopify-not-held-run13.tsv); where each row left `not held` was looked for, in [`studies/class-model/domain/review/not-held-reads-part13.tsv`](../../review/not-held-reads-part13.tsv). Every basis and `meanings` below is a reading, for the review.

- **Held as itself:** DRA-ORD-511 (on a draft order that requires shipping, the merchant chooses a preset rate, a custom rate, local delivery or pickup: `role: shopify, zid`), DRR-ORD-517 (preferred carriers and services display first when labels are bought, assigning no order: `role: shopify, salla`), DRR-ORD-520 (DeliveryCarrierService serves identical rate requests from Shopify's cache: `declared meaning: shopify, bigcommerce`, `same`), DRR-ORD-523 (a monthly fee adds third-party carrier-calculated shipping on the Grow plan, not a fee per shipment: `role: shopify, zid`). All `differ` unless named.
- **Held in another row:** DRF-ORD-569 (DRT-EXT-2, the payment method customization, which hides payment methods by delivery address or delivery method), DRF-ORD-573 (DRR-ORD-527, the carriers Shopify supports for labels), DRT-ORD-528 (DRT-ORD-525, the delivery customization).
- **Not held:** DRF-ORD-567, DRR-ORD-521.
