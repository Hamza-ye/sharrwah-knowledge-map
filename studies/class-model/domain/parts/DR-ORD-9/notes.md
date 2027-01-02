# DR-ORD-9, the shipping zone and rate (a grouping): part ORD-B, first run

## Identifiers used

From [`select/ord.tsv`](../../select/ord.tsv), part ORD-B, for this record:
- Shopify `DeliveryProfile`, `DeliveryLocationGroupZone` (1 hop each); the Functions schema `delivery_customization/2026-10` (`Input`, `CartDeliveryOptionsTransformRunResult`, `Operation`, `CartDeliveryGroup`, `CartDeliveryOption`); the topics `profiles/create`, `profiles/update`, `profiles/delete`, `delivery_promise_settings/update` of `cli-webhook-topics`.
- Salla `GET /shipping/zones`, `GET /shipping/zones/{zone_id}`, `GET /shipping/routes`, `GET /shipping/routes/{id}`, `GET /delivery-promises`.
- Zid `042-docs.zid.sa` (`GET /v1/managers/store/delivery-options`).
- WooCommerce `WC_REST_Shipping_Zones_Controller`, `WC_REST_Shipping_Zone_Locations_Controller`, `WC_REST_Shipping_Zone_Methods_Controller`; the tables `woocommerce_shipping_zones`, `woocommerce_shipping_zone_locations`, `woocommerce_shipping_zone_methods`.
- BigCommerce `rest/admin/management/shipping.md`.
- Statements of [`select/ord-ORD-B-statements.tsv`](../../select/ord-ORD-B-statements.tsv) on CM-SHP-001, CM-SHP-013, CM-SHP-016, CM-SHP-018, CM-SHP-019.

## cap_ids (a reading)

CM-SHP-001 (zones and rates), CM-SHP-013 (delivery customization: DRX-ORD-504), CM-SHP-016 (Salla's shipping routes: DRF-ORD-553, DRF-ORD-561 to DRF-ORD-564, DRT-ORD-514, DRR-ORD-516), CM-SHP-018 (delivery promises: DRF-ORD-565, DRT-ORD-515, DRE-ORD-547), CM-SHP-019 (delivery option generators: DRX-ORD-505).

## Counts

- Rows: 1 record, 16 fields, 4 events, 2 extension points, 5 settings, 3 rules, 1 quality (after the corrections: one setting removed as written twice, DRT-ORD-529 added).
- Class items Shopify alone holds: 6 (DRF-ORD-559, DRE-ORD-546, DRE-ORD-547, DRX-ORD-504, DRX-ORD-505, DRR-ORD-514).
- Extract rows cited here: 55. Left at their keys: Salla's zone country and city sub-fields, fee type and weight unit, routes' list, pagination and error components, branded route pricing, condition operators and values, the delivery promise's location, status, lock and dates; Zid's city fields; WooCommerce's method title, description, order, instance id and settings' sub-fields, and the three tables' columns; Shopify's profile counts and version, `DeliveryProfileItem`, `DeliveryProfileLocationGroup`, `SellingPlanGroup` and the Functions' cart types.

## Readings, for the review

- **Root types:** Shopify `DeliveryProfile` with `DeliveryZone`; Salla `ShippingZone`; Zid `LegacyDeliveryOptionPresenter`; WooCommerce the zones controller and table; BigCommerce Shipping V2's zones. Basis, after review, `declared meaning: shopify, bigcommerce; role: salla, zid, woocommerce`, meanings `differ` (BigCommerce's page: "The Shipping Zone object and endpoints manage shipping zones within countries."; Salla's `ShippingZone` is described only by its name): Shopify's zone is a group of countries inside a profile's location group, with rates as method definitions; Salla's zone belongs to one shipping company and holds its fees and cash-on-delivery terms (its events say a zone is created "for a custom shipping company", DRE-ORD-544); Zid's unit is a delivery option with its cities; WooCommerce's a zone with typed locations and methods.
- **DRF-ORD-550**, **DRF-ORD-553**, **DRF-ORD-560**: `differ` (granularity of places; Shopify's conditions apply a rate to an order, Salla's activate a route; a profile's location groups against one store address).
- **DRF-ORD-551**, after review `declared meaning: shopify, bigcommerce; role: salla, zid, woocommerce`, `same`: BigCommerce's page describes its methods as managing "shipping rules within Shipping Zones"; WooCommerce's "Shipping method ID." only restates the name.
- **DRF-ORD-550**, after review `declared meaning: shopify, woocommerce; role: salla, zid`; **DRF-ORD-554**, `declared meaning: shopify, woocommerce; role: zid`; **DRF-ORD-560**, `declared meaning: shopify, woocommerce`, `differ`: WooCommerce's descriptions ("Shipping zone location code.", "Shipping method enabled status.", the store address that "Tax rates and shipping rates will use").
- **DRF-ORD-552**, `declared meaning: shopify, salla`, `same`: Shopify's rate provider and Salla's "Amount due for shipping services".
- **DRE-ORD-544, DRE-ORD-545**, `differ`: a Shopify profile against a Salla zone of a custom carrier.
- **DRT-ORD-515**, `role: salla, zid`, `same`, a reading: both cells are names, Salla's plan feature-list entry and Zid's plan policy key; the setting's own text says so.
- **DRT-ORD-513** cites, after review, Salla's own description: "Set rules that control what shipping options appear to customers." Zid's shipping-settings statement (`ZD-C-062/where/ZD-S-0855`) also names restrictions per product or region and free-shipping conditions; its one key is cited once, in DR-ORD-10's DRT-ORD-532 (the carriers' priority), because one key is written in one part only.

## The coordinator's questions

**Question 2.** Zones and rates have no lifecycle states in the records held; whether a rate or method is active is a field (DRF-ORD-554). Events: DRE-ORD-544 to DRE-ORD-547.

**Question 4.** A checkout uses the zones' rates (Salla can hide the express delivery tag there without changing the carrier, DRT-ORD-529): Shopify's delivery customization function acts on the delivery options offered at checkout (DRX-ORD-504); Salla's routes decide when and how shipping options show at checkout (DRT-ORD-514, DRF-ORD-562, DRF-ORD-564). The option chosen is kept on Shopify's fulfilment order (DRF-ORD-510) and Salla's shipment (DRF-ORD-531).

**Question 5, zones, rates and carriers.**
- Shopify: profiles hold products (DRF-ORD-559) and location groups (DRF-ORD-560); zones are groups of countries (DRF-ORD-550); rates are method definitions with conditions (DRF-ORD-551, DRF-ORD-552, DRF-ORD-553). A buyer can order only to a destination inside a zone (DRR-ORD-514).
- Salla: a zone is a carrier's coverage with fees, duration and cash-on-delivery terms (DRF-ORD-550, DRF-ORD-552, DRF-ORD-555 to DRF-ORD-558); routes choose which carriers show, by type, priority, conditions and ranking strategy (DRF-ORD-553, DRF-ORD-561 to DRF-ORD-564, DRR-ORD-516).
- Zid: delivery options with their cities and status (DRF-ORD-550, DRF-ORD-551, DRF-ORD-554); activating a country's currency activates shipping to it (DRR-ORD-515).
- WooCommerce: zones in order, locations typed postcode, state, country or continent, and methods with settings (DRF-ORD-550, DRF-ORD-551, DRF-ORD-561); the countries shipped to are MKS's DRT-MKS-15.
- BigCommerce: zones and methods named on its API page (DR-ORD-9, DRF-ORD-551); their fields are not held in its selected sources.

**Question 6, rules and bounds.** DRR-ORD-514 to DRR-ORD-516; Shopify counts a profile's variants up to 500 (DRQ-ORD-504). Salla's ranking strategies quota and ratio are on the Special plan only (DRF-ORD-564's shape). Zid's shipping and payment restrictions by plan are DRT-EXT-2's (EXT), not written again.

**Question 7, cash on delivery in a zone.** Salla's zone states whether cash on delivery is offered and its fee (DRF-ORD-556, DRF-ORD-557). The fee the buyer pays, raised or lowered from the carrier's, is money's DRT-PAY-7. Shopify, Zid, WooCommerce and BigCommerce: not stated in their zone or rate records. Zid's plan policy `customize_shipping_options.cod_activation_deactivation` (one store, disabled) is CFG's.

## Left at their statements, and why

- Free shipping (Salla's free-shipping pages and flags, Zid's `auto_discounts.free_shipping_and_delivery`, WooCommerce's free shipping method): a discount, no record of this run.
- Salla's `shipping_rules_management` and `shipping_options_management`, Zid's `shipping.and.delivery.*` and `payment.and.shipping.constraints.*`, Shopify's `MANAGE_DELIVERY_SETTINGS`: staff permissions, STO's. Shopify's `read_shipping`, `write_shipping`, `write_delivery_customizations`, `*_delivery_promises`, `write_delivery_option_generators`; Zid's `shipping.read`; Salla's `shippings`: app scopes, EXT-B's.
- WooCommerce statements without a `cite_key` (`WC-C-075/boundary/WC-S-0687` to `WC-S-0690`, the zones, locations, methods and shipping methods APIs) and BigCommerce's `BC-C-070/decides/BC-S-0378` (zones designate where a merchant ships): not cited.

## Records proposed

- **Salla's shipping route** (`GET /shipping/routes/{id}`, with its own id): held here as fields DRF-ORD-553, DRF-ORD-561 to DRF-ORD-564.
- **Salla's delivery promise** (`GET /delivery-promises`, each with its own id): held here as DRF-ORD-565.
- **Shopify's method definition** (`DeliveryMethodDefinition`, with its own id): held here within DRF-ORD-551 to DRF-ORD-554.
- **The discount** (free shipping rules of Salla, Zid and WooCommerce): no record of this run; no row here.

## Corrections after review ([`review/ord.tsv`](../../review/ord.tsv), [`review/ord-corrections.tsv`](../../review/ord-corrections.tsv))

- DR-ORD-9, DRF-ORD-550, DRF-ORD-551, DRF-ORD-554, DRF-ORD-560: the descriptions now in the extract put BigCommerce or WooCommerce in the `declared meaning` group; statuses unchanged.
- DRT-ORD-513 cites its own description (SA-E-394853c8), not only the page's address.
- The setting of the countries a store ships to (WooCommerce's `woocommerce_ship_to_countries`) is removed: the check found the same item in MKS's DRT-MKS-15, written earlier.
- DRR-ORD-515's statement (Zid, `ZD-S-0745`) is cited by this row only; DR-MKS-1's notes point to DRR-ORD-515 for it.
- The re-read of ORD-B's long statements added DRT-ORD-529 (`SA-E-8a23f3c2`); Salla's free-shipping setting (`SA-E-5935bc04`) is left as the discount's, as above.

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- DRF-ORD-550: BigCommerce's zones designate where the merchant ships (BC-S-0378), `declared meaning`. DRF-ORD-560: BigCommerce's shipping origin address (BC-S-0375), `role`. DRX-ORD-504: BigCommerce's custom checkout controls the shipping options in wallet interfaces (BC-S-0164), `role`, differ; varies now.
- DRF-ORD-552: WooCommerce stays `not held`: a rate's cost is a member of a shipping method's own settings, defined outside the REST controllers (v3 and v4).

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- The line on DRR-ORD-515 no longer says MKS's DRR-MKS-17 cites its statement: DRR-MKS-17 cites only Shopify's `PriceList` and BigCommerce's price-list lines. DR-MKS-1's notes point to DRR-ORD-515 for Zid's statement.
