# How the class handles a country

What five reference platforms hold about a country, read from their evidence: Shopify (observed-sh), BigCommerce,
Zid and WooCommerce (other-product-class, and the WooCommerce 11.2.1 release), and Salla (observed-sa). Every fact
here is a row of [`evidence.tsv`](evidence.tsv), beside this file. Each row gives the platform's own words, a key that resolves to them,
and how the country is held. Each row is cited below by its platform and a few of its words in quotation marks. Of the
120 rows, 96 carry a key in the form [`method/domain_keys.py`](../../../method/domain_keys.py) documents. Each of those resolves at its pinned commit to
the sha256 it gives. The other 24 rows cite a domain row (`DRF-…`, `DRR-…`, `DRT-…`, `DRA-…`) whose evidence column
holds the key. A sentence marked *(reading)* is my reading. Anything else is what a row shows. "Not stated" means
nothing held states it.

Words used for `held_as`:
- **value**: one field or answer value.
- **list**: an enumeration of countries.
- **setting**: a value the merchant sets.
- **gate**: a condition that opens or closes something.
- **record**: a separate record or document.
- **flow**: different steps or a precondition.

## 1. Where a country appears

**Shopify.**
- *The store's own country.* Shopify holds the store's country in several places:
  - On two addresses of one type: `Shop.billingAddress` and `Shop.shopAddress`, each a `ShopAddress` with
    `countryCodeV2`.
  - On the business entity: `BusinessEntityAddress.countryCode`, a non-null `CountryCode`. A business entity is a
    record of its own. "Additional entities enable international operations by establishing legal presence in
    multiple countries".
  - At sign-up: "I'm located in:" offers 233 options.
  - In the admin's store answer: `billingAddress {countryCodeV2: YE}` sits beside `currencyCode` YER.
  - In the terms: the merchant "must maintain an accurate location … If you change jurisdictions you must promptly
    update your location".
- *Countries sold into.* `Shop.shipsToCountries`; a market's regions (`MarketRegionCountry.code`, DRF-MKS-1); the
  backup region, "automatically set to your store's home country" (DRR-MKS-11); privacy settings "for each country
  and region where you sell to" (DRT-CUS-17); a discount's destination countries (DRF-MKT-12).
- *The buyer's country.* `MailingAddress.countryCodeV2`. At checkout, the answer `CountryDetails` was fetched for SA,
  AE, JP, BR, IT and US.
- *Countries a platform-run service is open to.* Each service has its own list:
  - Shopify Payments: 41 country pages, "if your business is located in one of the supported countries".
  - Capital: nine countries.
  - Shopify Tax: by store location.
  - Managed Markets: "businesses based in the continental United States, and … certain stores in Canada and the
    United Kingdom".
  - Shipping labels: carriers by the fulfilment location's country.
  - `ShopifyPaymentsAccount.country`.
- *Countries the platform serves or refuses.* Shopify publishes a refusal list: Cuba, Iran, North Korea, Syria and
  regions of Ukraine. It publishes no list of the countries it serves. Every country field uses one closed list, the
  `CountryCode` enum of 245 values, which includes CU, IR, KP and SY.

**BigCommerce.**
- *The store's own country.* One setting: Localization's "Default country", whose description is "Determines
  available payment options". Its answer is `store_country` in `v3/settings/store/locale`. The trial sign-up asks no
  country, only "Where should your store be hosted?". The store profile has a free-text address and no country field.
- *Countries sold into.* Per storefront under Multi-Storefront: "The selected country determines tax and shipping
  zone settings". DRR-MKS-2: "each country has its own language, currency, payment methods … This requires a
  Multi-Storefront (MSF) setup". Shipping zones (DRF-ORD-550).
- *The buyer's country.* A transactional currency's "shoppers in associated countries" (DRT-PAY-11). The geography
  list has 245 countries, each with `hasPostalCodes`, `requiresState` and `subdivisions`.
- *Service countries.* BigCommerce Payments: "Your store must be located in the United Kingdom or the United States".
  Channels "based on your store's country and currency settings". Outside offerings by country (DRR-EXT-6,
  DRR-EXT-16).
- *Platform's countries.* A sanctions clause naming Iran, Cuba, North Korea, Syria and Crimea (DRR-CFG-11). No list of
  served countries is held.

**Salla.**
- *The store's own country.* "دولة المتجر": the country chosen at registration, which "يحدد الوثائق الحكومية"
  (decides the government documents). The store's API record `GET /store/info` lists currency and no country.
- *Countries sold into.* A market (store scope) is made of countries, regions or cities (DRF-MKS-1). A market has a
  tax profile with its country and tax number (DRF-MKS-8). "Taxes are calculated based on the country assigned to
  each market" (DRT-MKS-12). Activating a country's currency activates shipping to it (DRR-ORD-515).
- *The buyer's country.*
  - "Customers can only shop in the market that matches their country" (DRT-MKS-11).
  - The currency shown follows the buyer's location (DRR-PAY-50).
  - Sign-in codes are limited to chosen countries (DRT-CUS-6).
- *Service countries.*
  - Two feature entries carry a `countries` list: `kyc_new_workflow` [AE, SA, KW, QA, OM, BH] and
    `shipping-tier-pricing-system` [SA, AE].
  - There are country articles for the UAE and Kuwait: verification, payments, payouts and own-contract shipping.
  - Kuwait payouts have their own cycle. Wallet tracking is "قريبًا لمتاجر الكويت" (soon for Kuwait stores).
- *Platform's countries.* "We're currently available in Saudi Arabia and the UAE" (DRR-CFG-11). The dashboard's
  country list has 242 entries.

**Zid.**
- *The store's own country.* The profile's `business_location.country` (for example Egypt), set on Business address.
  Operating countries come from `GET /v1/managers/countries` (DRT-MKS-16).
- *Countries sold into.* A market's `countries` (DRF-MKS-1), with its own currency (DRT-MKS-2).
- *The buyer's country.* A coupon condition's `countries` (DRF-MKT-12).
- *Service countries.* Zid Pay: "متاح لتجار المملكة العربية السعودية و دولة الكويت" (open to merchants in Saudi Arabia
  and Kuwait). Tap is open to six Gulf countries and Paymob to three (DRR-EXT-6).
- *Platform's countries.* Three statements of different dates (DRR-CFG-11):
  - Saudi Arabia and the Gulf only (a help page updated August 2023).
  - Expanded to Egypt (a help page updated March 2026).
  - A site list: Egypt, UAE, Kuwait, Oman, Syria.

**WooCommerce.**
- *The store's own country.* The option `woocommerce_default_country`, "Country / State … in which your business is
  located", default `US:CA`. A second country exists for payments only: the business location, held per user.
  "If the user didn't set a location, the WC base location country code is used."
- *Countries sold into.* "Selling location(s): This option lets you limit which countries you are willing to sell
  to", and ship-to countries. No market record is held (DRF-MKS-1).
- *The buyer's country.* One set of address fields. The country locale "override[s] the default country selections
  after a country is chosen".
- *Service countries.* WooPayments' 39-country constant list. The provider list differs per business location.
  Free features differ per store country.
- *Platform's countries.* For the software itself: not stated. The capability map's cell CM-ACC-008 reports
  Automattic's sanctions terms; I did not re-locate their bytes, so no row holds them.

## 2. What differs for a store by its country

| | Contracting company | Services and providers | Features gated | Currency | Tax |
|---|---|---|---|---|---|
| Shopify | A table by the billing address's region, 3 regions (list). | Per-service country lists; per-country requirements, payment methods and payouts pages; China adds a WorldFirst account (list, flow). | Booleans in the store's features map, e.g. `threeDSecureEligibilityForCountry`; an eligibility answer with reason `UNSUPPORTED_REGION` (gate). | Billing currency options "determined by your business country"; plan price $39 (US) or $27 (Yemen) (value, list). | Tax services by store location; the admin route `taxes/:countryCode` (list, setting). |
| BigCommerce | A table by the merchant's country of residence, 5 rows (list). | BigCommerce Payments UK and US only; channels by country and currency (list, gate). | "Default country: Determines available payment options" (gate). | Not changed by the country: still OMR after saving United States (value). | Tax services: the same answer for United States, Oman, United Kingdom and Saudi Arabia (list). |
| Salla | One Saudi company in the terms; per country: not stated. | Separate UAE and Kuwait articles; Kuwait's own payouts (flow, value). | `countries` lists on two feature entries (gate). | `currency` on the store record; how country sets it: not stated. | Per market country (DRT-MKS-12). |
| Zid | "شركة زد" in both Zid Pay terms; a separate Zid Pay terms document for Kuwait (record). | Zid Pay in SA and KW; gateways by country (list). | "Multiple taxes by country" is a plan feature (gate). | Store currency stays SAR after changing the country; Zid's own plan billed in EGP, QAR, KWD and so on (value). | `is_vat_required_in_subscription` for the Kuwait store (value). |
| WooCommerce | Not stated for a contract. The privacy policy names a controller by residence. | WooPayments supported by business location; suggested providers per location; onboarding steps per location (gate, list, flow). | Free features per country (list). | `woocommerce_currency` unchanged by a country change (value). | Tax rate rows carry their own country, unchanged by the store's country (record rows). |

In detail:
- **Shopify.**
  - *Company:* three rows by billing-address region. "All other jurisdictions (including … the Middle East …)" is
    Shopify International Limited.
  - *Services:* each service has its own country list; this is data. Shopify Payments' country pages give each
    country its own requirements. In the UAE example: a CRN, no non-profits, and an AED account at a UAE bank. *(reading)*
    The verification's fields differ by country, as a flow. China adds an outside party's account, as a flow.
  - *Features:* country-named booleans in the admin's store answer. Eligibility answers name `UNSUPPORTED_REGION`. In
    the UAE, Shopify Payments was open only to Plus, then to Advanced too: a gate on country and plan together.
  - *Currency and price:* the plan price differs by business location ($39 against $27). The billing currency options
    follow the business country.
  - *Tax:* the services offered differ by region. The tax settings route takes the country as a parameter.
- **BigCommerce.** Two things are held, not three.
  - The company by country of residence (list).
  - The services through "Default country", a setting said to decide payment options, and through the BigCommerce
    Payments and channels conditions.
  - Changing the default country changed neither the currency (OMR) nor the tax services offered (one answer at every
    country tried).
- **Salla.**
  - The store country decides the documents, as a flow.
  - Verification is a workflow named `merchants_saudi_kyc`. *(reading)* A country selects a workflow. Only the Saudi
    one is held, so what another country's workflow holds is not stated.
  - The UAE and Kuwait have their own help articles for verification, payments, payouts and shipping contracts.
  - Payout terms for Kuwait are values of their own.
- **Zid.**
  - The country is a value on the business location.
  - Zid's own billing changes currency, amount and VAT with it. The checkout answer's keys stay the same.
  - Zid Pay is a list of two countries, with a terms document of its own for Kuwait. The party it names is the same.
  - Tax by country is a plan feature.
- **WooCommerce.**
  - The store's country is one setting. Changing it changed nothing else held: currency, tax rates, orders, and
    WooPayments' answer.
  - A second country, the payments business location, decides several things:
    - whether WooPayments is supported;
    - which providers are suggested (Mastercard for SA and EG, Paymob for OM, Visa Acceptance Solutions for YE,
      PayPal for the others);
    - which onboarding steps exist (no `payment_methods` for SA, OM, YE or EG; no `test_account` for AE).
  - The payments account's country "can't be changed after your account is created".

## 3. Adding or removing a country

- **A service opening in a new country.**
  - *Shopify* announces each opening in its changelog: "Shopify Payments available in Mexico", "Shopify Capital
    launches in Spain", "Shopify Tax has expanded to Canada". It also announces a change of gate within a country:
    UAE Payments, from Plus to Advanced.
  - *Zid's* help pages, read by their update dates, move from "Saudi Arabia and the Gulf only" (2023) to "expanded to
    Egypt" (2026).
  - *Salla's* onboarding says "Saudi Arabia and the UAE", while help articles exist for Kuwait stores.
  - *BigCommerce, WooCommerce:* not stated.
- **The platform's own lists.** Shopify's Payments list (41 country pages), the Capital list (9) and the unsupported
  list (5 entries). BigCommerce Payments (2 countries). Salla's two feature country lists and its "available in".
  Zid Pay (2), Tap (6). WooPayments (39, a constant in its code).
- **A merchant moving a store to another country.**
  - *Shopify:*
    - "Changing the store country creates a new business entity". Fees, billing currency, language and currency,
      tax and duty, shipping and access to products may change.
    - All financial services must be deactivated first.
    - The store address must be in the entity's country.
    - Observed: switching to a US entity asked for a US street address. The store's currency (Yemeni Rial) and backup
      region stayed (run note).
  - *BigCommerce:* one save of "Default country". Nothing else asked or changed in what was read.
  - *Zid:* the wallet balance must be zeroed first (DRR-CFG-3). Observed: only district and street were asked. The
    primary market kept Saudi Arabia and SAR.
  - *Salla:* not stated. The store country is chosen at registration.
  - *WooCommerce:*
    - The store's country is saved silently. The set-up warns when the chosen country differs from the visitor's
      location: "Tax and duty obligations, Payment issues, Shipping issues".
    - The payments account keeps its country. Moving it means resetting the account and making a new one (WooCommerce
      run notes).
- **A store whose country the platform does not serve.**
  - *Shopify:* "Individuals and businesses within unsupported countries and regions are prohibited from creating a
    Shopify account". The prohibition also covers access to storefronts, products from those places and orders to
    them. The sign-up's 233 options hold none of Cuba, Iran, North Korea or Syria.
  - *BigCommerce:* a sanctions representation.
  - *Zid and Salla:* lists of served countries.
  - *WooCommerce:* the set-up warns and does not refuse.
- **A platform stopping service in a country:** not stated on any of the five.

## 4. Does a country change a shape, or is it a value?

**Shopify.**
- These are values in one shape:
  - The address types: `ShopAddress`, `MailingAddress`, `BusinessEntityAddress`, all using one 245-value enum.
  - The checkout's `CountryDetails`: the same 22 keys for SA and US; the labels, required flags and zone counts are
    values.
  - The services' country lists.
  - The country-named booleans in one features map.
  - The `taxes/:countryCode` route.
- Two places are more than a value:
  - The business entity. A country change "creates a new business entity", and a store can carry several entities,
    "establishing legal presence in multiple countries". The entity is a record per country; the store's shape stays
    the same.
  - The verification and payments flow. Each Shopify Payments country states its own requirements, and China adds a
    WorldFirst account.
  - *(reading)* The country changes which records exist (entities) and which steps a flow has. It does not change the
    shape of the store.

**BigCommerce.**
- A value. The locale answer has the same three keys for every country tried; only `store_country` changes. The
  standard formats are one shape per country. The geography list is one shape for each of its 245 countries.
- *(reading)* A storefront per country under Multi-Storefront (DRR-MKS-2) makes "selling into a country" a record.
  The store's own country is still one setting.

**Salla.**
- A value or gate in the feature entries. They share one shape, `{enabled, released, plans, countries, type}`, and
  `countries` is a list.
- A flow for the store's own country: documents chosen by country, a verification workflow named for Saudi Arabia,
  and separate articles per country.
- *(reading)* The workflow name suggests a workflow per country. Only one is held.

**Zid.**
- A value. The business location is a field; the checkout answers have the same keys in every country; markets and
  coupons hold country lists.
- A record for Zid Pay in Kuwait: a separate terms document. It names the same party.
- A precondition, zeroing the wallet, on changing the country.

**WooCommerce.**
- A value or setting for the store's country, the countries sold into, the address locale (overrides of one field
  set) and the tax rate rows.
- Gates and flow on the payments business location:
  - the supported flag (one provider shape for each of 8 locations);
  - the providers suggested;
  - the onboarding's steps;
  - an account whose country is fixed at creation.

## What all five share

- The store has one country of its own:
  - Shopify: an address and an entity;
  - BigCommerce: a locale setting;
  - Salla: the registration country;
  - Zid: the business location;
  - WooCommerce: an option.
- The buyer's country is held apart from it: an address country, market matching or shipping zones.
- A platform-run or platform-listed payment service is open only in named countries:
  - Shopify Payments (41);
  - BigCommerce Payments (2);
  - Salla's UAE and Kuwait payments articles, beside Saudi Arabia;
  - Zid Pay (2);
  - WooPayments (39).
- Each holds a full list of countries for addresses: Shopify 245, BigCommerce 245, Salla 242, WooCommerce's
  [`i18n/countries.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/i18n/countries.php) (Yemen included), and Zid's `GET /v1/managers/countries`.
- Each states countries it serves, or refuses, as a list or a clause.
- In what was observed on four platforms, changing the store's country left the store's currency as it was:
  - Shopify: the run note's Yemeni Rial;
  - BigCommerce: OMR;
  - Zid: SAR;
  - WooCommerce: USD.
  - Salla: not observed.

## Where they differ, and on what evidence

- **The company contracted with.**
  - Varies by country on Shopify (billing-address region, 3 rows) and BigCommerce (country of residence, 5 rows).
  - Salla's terms name one Saudi company.
  - Zid's Zid Pay terms name "شركة زد" in both the general and the Kuwait document.
  - WooCommerce: a controller by residence in a privacy policy, not a contracting party.
- **Changing the country.**
  - A record on Shopify: a new business entity, with financial services deactivated first.
  - A precondition on Zid: the wallet zeroed.
  - A silent save on BigCommerce and WooCommerce.
  - Not stated on Salla.
- **Which country decides payments.**
  - Shopify: the business entity, which carries the Payments account.
  - BigCommerce: "Default country".
  - WooCommerce: a separate per-user business location, not the store's country. Its run showed WooPayments' answer
    unchanged across store countries.
  - Salla and Zid: the store's country, through their country articles and lists.
- **Where the gates are held.**
  - Shopify: per-service lists in help pages, booleans in the admin's store answer, and eligibility reasons.
  - Salla: a `countries` member on its feature entries, the only platform held with a country list on the feature
    record itself.
  - BigCommerce: a setting's description and article conditions.
  - WooCommerce: per-location answers and a code constant.
  - Zid: help pages; its feature flags are booleans (DRF-CFG-8).
- **Price of the platform itself.**
  - Shopify's plan price changes with the business location.
  - Zid's plan checkout changes currency and amount with the store's country.
  - BigCommerce's plan price is in US dollars, with tax added by billing address.
  - Salla, WooCommerce: not stated.
- **Several countries in one store.**
  - Shopify: several business entities and markets on one store.
  - Salla and Zid: markets made of countries.
  - BigCommerce: a storefront per country (MSF).
  - WooCommerce: lists of countries sold to, with no market record.

## What a country is in the class

From the rows above only:
- **The store's own country** is held on all five as one value or setting on a store whose record keeps the same shape
  in every country.
  - Shopify holds it as a value on a separate record, the business entity, of which a store may have several, one per
    country of legal presence. Changing it creates a new entity.
- **What the country decides** is held mostly as data keyed by country:
  - lists of countries per service;
  - tables of contracting companies by region;
  - per-country values (prices, currencies, address labels, payout cycles);
  - booleans or reasons in eligibility answers.
- **Where the country changes more than a value**, the evidence shows three things:
  - flows whose steps differ by country (Shopify Payments' requirements and China's WorldFirst account; Salla's
    verification workflow named for Saudi Arabia; WooPayments' onboarding steps);
  - separate documents per country (Zid Pay's Kuwait terms; Shopify's and Salla's per-country help pages);
  - a record created per country (Shopify's business entity).
- *(reading)* In the class, a country is a key into lists and per-country data, read by the platform's services. It
  becomes a record only where a legal or financial presence is held, as with Shopify's business entity. It becomes a
  flow only where verification or onboarding is held, as with Shopify, Salla and WooPayments. No row shows a country
  adding or removing a field of the store record or of the buyer's address.

## Not found held

- What happens to a store when a platform stops serving its country: none of the five.
- Salla: moving a store to another country; the verification workflow of any country but Saudi Arabia; a contracting
  company by country.
- BigCommerce: a country asked at sign-up; a list of served countries; a sign-up made with a default country other
  than Oman (its GAPS).
- WooCommerce: a contracting company by country; the sanctions terms' bytes, which the capability map's cell reports
  and I did not re-locate.
- Zid: an invoice for a store outside Saudi Arabia (its GAPS).
- Shopify: the rule that sets the country-named feature booleans; a list of served countries.
