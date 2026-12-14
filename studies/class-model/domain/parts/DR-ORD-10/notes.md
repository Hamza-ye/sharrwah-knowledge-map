# DR-ORD-10, the carrier or fulfilment service (a grouping): part ORD-B, first run

## Identifiers used

From `select/ord.tsv`, part ORD-B, for this record:
- Shopify `FulfillmentService` (1 hop), `DeliveryCarrierService`; the list `tracking-carriers/capture-plus@return-form` (not cited: 204 carrier names a return's tracking can name, one store's form).
- Salla `GET /shipping/companies/`, `GET /shipping/companies/{company_id}`; the structure answer `shipping-carriers/real-merchant@en`.
- Zid the answer `GET hermod.zid.sa/v1/managers/store/shipping/store-couriers`.
- WooCommerce `WC_REST_Shipping_Methods_Controller`.
- BigCommerce `rest/integrations/shipping-provider.md`.
- Statements of `select/ord-ORD-B-statements.tsv` on CM-SHP-004, CM-SHP-011, CM-SHP-012, CM-SHP-015.

## cap_ids (a reading)

CM-SHP-004 (rates from a third party: DRX-ORD-506, DRT-ORD-518), CM-SHP-011 (fulfilment services: DRF-ORD-570, DRF-ORD-571, DRX-ORD-508, DRR-ORD-518), CM-SHP-012 (the fulfilment network: DRA-ORD-510), CM-SHP-015 (carriers).

## Counts

- Rows: 1 record, 7 fields, 3 events, 3 extension points, 3 settings, 7 rules, 1 actor.
- Class items Shopify alone holds: 4 (DRF-ORD-571, DRX-ORD-508, DRR-ORD-518, DRR-ORD-519).
- Extract rows cited here: 22. Left at their keys: Shopify's carrier service name, icon, formatted name and service discovery; the fulfilment service's handle, name, inventory and tracking flags; Salla's company name, slug and the instance's logos, descriptions, reviews and services; Zid's courier names, logos, pickup city, features label and pagination; WooCommerce's shipping method id, title and description (Flat rate, Free shipping, Local pickup: method types, not carriers); BigCommerce's headings on authentication and connection options.

## Readings, for the review

- **Root types:** Shopify `DeliveryCarrierService` (a rate provider) and `FulfillmentService` (a third-party warehouse); Salla `ShippingCompany`; Zid a store courier (instance); WooCommerce the settings section Shipping providers; BigCommerce Shipping Carrier Connections and the Shipping Provider API. Basis `declared meaning: shopify, salla; role: zid, woocommerce, bigcommerce`, `differ`: Shopify's carrier service returns rates to the platform; Salla's and Zid's carriers are companies a store activates to carry and label shipments; a fulfilment service stores and ships for the merchant. Carriers that receive the shipment and services that store the merchant's goods are kept in separate rows.
- **DRF-ORD-566, DRF-ORD-568, DRF-ORD-570**, `declared meaning: shopify; role: …`, `same`: Salla's and Zid's cells are instances, which carry no description.
- **DRF-ORD-569**, `role: salla, zid`, `same`: Zid's count of cash-on-delivery cities on a courier, and Salla's instruction to enable cash on delivery and its agreed commission in a custom carrier's pricing.
- **DRX-ORD-506**, `declared meaning: shopify; role: woocommerce, bigcommerce`, `same`.
- **DRX-ORD-507**, `declared meaning: salla, zid`, `same`: shipping apps that integrate a carrier into the store.
- **DRA-ORD-510**, `declared meaning: shopify, zid`, `same`: providers that store the merchant's stock and fulfil orders, a party other than the platform (Zid states it does not store merchants' products itself).

## The coordinator's questions

**Question 2.** A carrier's state is whether it is active (DRF-ORD-566) and, on Salla, how it is activated (DRF-ORD-567). Events: Salla's company added, updated, removed (DRE-ORD-548 to DRE-ORD-550). Shopify, Zid, WooCommerce, BigCommerce: carrier events are not stated in their selected sources.

**Question 5, what assigns a shipment to a carrier.**
- Salla: an order is assigned to a carrier by the store's carrier priority (DRR-ORD-517), automatically where the store sets it (DRT-ORD-519); routes rank carriers at checkout (DR-ORD-9).
- Zid: a shipping prioritization page and an auto-dispatch policy (DRR-ORD-517, DRT-ORD-519); the rule itself is not stated.
- Shopify: a carrier service quotes rates the buyer chooses from (DRX-ORD-506); fulfilment services accept or reject requests (DRA-ORD-501, DRX-ORD-508). How a carrier is assigned to a fulfilment: not stated.
- WooCommerce and BigCommerce: not stated beyond rates quoted by a plugin or a registered carrier (DRX-ORD-506).

**Question 6, rules and bounds.** DRR-ORD-517 to DRR-ORD-523. Rates from a third party are gated by plan on Shopify and BigCommerce (DRT-ORD-518); a carrier service is deactivated when the store's plan no longer qualifies (DRR-ORD-519).

**Question 7, cash on delivery and the carrier.** Zid's courier states how many cities it serves with cash on delivery (DRF-ORD-569, one store's answer); Salla lets a merchant enable cash on delivery in a custom carrier's pricing with an agreed commission (DRF-ORD-569). The carrier collects: stated only as Salla's shipment amount to collect (DRF-ORD-528). How the carrier remits and the platform settles: money's (DRR-PAY-9, DRR-PAY-10, DRR-PAY-11, DRR-PAY-25, DRR-PAY-44, DRF-PAY-60). A state or event marking the carrier's collection or its remittance: not stated on any platform.

## Left at their statements, and why

- Zid's and Shopify's statements that the platform is an intermediary and not responsible for carriage (`ZD-C-060/responsible/ZD-S-0839`, `ZD-S-0841`, `ZD-C-061/responsible/ZD-S-0850`, `ZD-S-0851`, `SH-C-116/responsible/SH-S-0613`, `SH-S-0614`): terms of the parties, not rows of this record.
- The fees a shipping app pays the platform (`ZD-C-061/boundary/ZD-S-0853`, `ZD-S-0854`, `ZD-C-060/boundary/ZD-S-0844`): the platform's charges, money's.
- Salla's 81 feature flags naming carriers (one store's `dashboard-features`): one is cited as an example in DRT-ORD-520; the others are CFG's plan gates.
- BigCommerce `BC-C-070/decides/BC-S-0377` (real-time rates from named carriers) has no `cite_key`: not cited.

## Records proposed

- **The fulfilment service** (Shopify `FulfillmentService`) apart from the carrier: held here in the same grouping; a record of its own would keep warehouses that store the merchant's goods apart from carriers.
- **Salla's branch as a fulfilment centre** (`POST /branches Branch.fulfillment_center` in `extract/skeleton/salla.tsv`): the branch is DR-INV's; named here only.
