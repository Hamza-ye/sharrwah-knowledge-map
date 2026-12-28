# Inspection: where the country framing shapes the work

**What this is.** An inspection of the working files for one kind of defect: a framing from the general knowledge of the time (countries and "markets" in Sharrwah's business sense, "entering a country", the first target country and its "Yemen row", politics and sanctions, and arrangements outside the platform: licences, a contracting company, local providers) that shapes a requirement, a record, a question, a binding time, a variation point, a module, a risk or a gate, or is stated as Sharrwah's need without evidence from the class. It was made by an agent that wrote none of the files, and it changes none of them.

**What was read.** [`PLAN.md`](../../PLAN.md), [`STATE.md`](../../STATE.md), [`founder-decisions.tsv`](../../founder-decisions.tsv) (each row whole); [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), [`architecture/variability.md`](../../architecture/variability.md), [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-test.md), [`architecture/fitness-recomputed.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-recomputed.md); [`studies/subjects/subjects.tsv`](../subjects/subjects.tsv) and the one subject frame that exists ([`studies/subjects/S-02/frame.md`](../subjects/S-02/frame.md); S-01 has none), with S-02's [`decisions.md`](../subjects/S-02/decisions.md) read only where a working file relies on D8, D9 or E1 to E5; [`studies/class-model/discovery.tsv`](discovery.tsv); `studies/class-model/briefs/DR-*.md`; and the domain's merged files `studies/class-model/domain/*.tsv` (text columns by script, and every value of `scope`, `vp_id`, `binding_time`, `closes_by` and `settled_when`). The G0 text of [`PLAN.md`](../../PLAN.md) was checked at [`79c866c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/79c866c5fdc22dff0c6402a2998cd7a73fcaf4b0), the commit row 1 names. Line numbers are at the working tree as read on 14 December 2026 (HEAD [`f7c31ae4`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/f7c31ae4b33e93ff39ae47a04db29192e1d58de6)). The plan's section 11 log is history and is cited only where a current section rests on it.

**How the class models a country** (facts from the domain's merged rows, the yardstick for every finding below):
- **The platform's own list of countries it serves** (DRR-CFG-11, disputed: Shopify, Salla, Zid stated; BigCommerce by its sanctions representation). [`architecture/variability.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/variability.md?plain=1#L411) L411: "The platform's countries, the ones it serves, are configuration's (DRR-CFG-11)."
- **The merchant's or store's country, as data, which keys the platform's own rules:** payout timing (DRR-PAY-65, established: Shopify, WooCommerce), which outside gateways are offered (DRR-EXT-6, established: Zid, BigCommerce), the fee by country (DRR-PAY-76, established), Salla's per-country payout rules (DRR-PAY-22, DRR-PAY-23, DRR-PAY-55; Zid DRR-PAY-56), the platform's contracting entity by the merchant's country (DRF-STO-9, open, BigCommerce), and a feature's countries at Salla (V-CFG-3: DRF-CFG-9, DRF-CFG-10).
- **The platform's own services, switched on where the platform runs them:** Shopify acts as payment facilitator "in the countries its terms name" (DRA-PAY-13, DRA-PAY-14, open); verification is a condition of the platform's payments (DRR-STO-1, established: Shopify, Salla, Zid, WooCommerce), with the verification schema inside the platform (DR-STO-1: Salla's `merchants_saudi_kyc`; Zid's Nafath requirement in DRR-STO-1's cell); sanctions as a terms condition (DRR-STO-10, open, Shopify).
- **Slots filled per store, within what its plan and country allow:** "each store turns its payment service, its gateways and its offline methods on or off, within what its plan and its country allow" (V-PAY-1, DRT-EXT-1); providers through the provider contract (DR-EXT-2).
- **The class's market is the store's selling region,** an overlay of buyer-facing values the store sets itself (V-MKS-1; founder row 48). Shopify's `Market` holds no payment field in `2026-10` ([`DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/class-model/briefs/DR-domain-design.md?plain=1#L154) L154, citing inspection DRB-10).
- **Every amount carries its currency as an ISO 4217 code** (DRF-PAY-50 and DRF-PAY-51, established on all five).
- **Nothing in the domain's rows holds a licence, a per-country port, a per-country team, a country's data-residency law, or an area within a country that keys payments or currency.** A search of every text column found none (searched: `yemen|sharrwah|licen[cs]|sanction|contracting|enter(ed|ing) a|served|serves|politic|launch|first market`; the hits are the rows named above). `vp_id` and `binding_time` are empty in every row of every file; `scope` is `general` everywhere except six rules.

**Classifications.** (a) consistent with the class, wording only; (b) a framing that departs from or adds to the class without a founder decision; (c) a founder decision that departs from the class; (d) a concern with no class support, which belongs isolated as a possible product gap.

## Findings, most consequential first

### IC-1. Every amount points to a currency entry, from a Yemen-only need (d)

- **Where:**
  - [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L257) L257: "every amount in the platform's money records (prices, stored amounts and reports) points to an entry in one table of currencies, instead of holding a bare currency code such as SAR"; L259: "The need came from one market alone (S-02's D9)"; the same at L12, and the worked example L204 to L213 ("Its need comes from one market alone (S-02's D9)", L213).
  - [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/PLAN.md?plain=1#L68) L68 and L255: keeping room is defined "with S-02's D9 as its worked example".
  - [`architecture/fitness-recomputed.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/fitness-recomputed.md?plain=1#L17) L17: the need "An amount with its currency entry" is marked answered by DRF-PAY-49 to DRF-PAY-51, without saying that the rows hold a bare code.
  - [`studies/subjects/subjects.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/subjects.tsv?plain=1#L10) L10 (S-09's status): "the currency record is architecture's ([architecture/plan.md](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), section 7)".
  - Its source, [`studies/subjects/S-02/decisions.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/S-02/decisions.md?plain=1#L155) L155 and L166: "two currency areas of one country, with different notes and exchange rates" ([`yemen-row.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/S-02/yemen-row.tsv?plain=1#L35) line 35); "The need comes from the Yemen row alone."
- **What the framing does:** record and field (every money record's currency field), module (one table of currencies), and a decision taken before its subject (S-09).
- **Class:** against it. All five carry the currency with the amount as an ISO 4217 code (DRF-PAY-50, DRF-PAY-51, established; V-PAY-5). S-02's own reading: "The standards and platforms read identify a currency by its code alone" ([`decisions.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/S-02/decisions.md?plain=1#L157) L157). The need is Yemen's split currency, a political condition.
- **Founder decision:** none states the step. Row 28 (2026-10-30, GM) names the example only: "Your D9 ruling is the worked example." Row 29 (2026-10-30, G3 (S-02)): "No veto on D1 to D9 or E1 to E5", and D9 as ruled left the currency record to S-09; the step that moves it into every amount now is engineering's, listed for veto ([`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L254-L260) L254 to L260).
- **Classification: (d).** A need with no class support, from the first target country alone, that now reshapes the baseline of every money record. Isolated, it would be a product gap assessed on its own; as written it sets the core's currency field against the class's.

### IC-2. "Entering a country" as the architecture's unit of variation (c)

- **Where:**
  - [`founder-decisions.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/founder-decisions.tsv?plain=1#L44) L44 (row 43).
  - [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L35) L35, the binding time "when a country is entered (at the boundary, section 3)"; L156, "leaves to a country's boundary what is filled when the country is entered"; L158 to L165, a column "What is filled at a country's boundary when the country is entered" for each of the six first decisions; L167, "A country is entered ... by adding its adapters and settings at the platform's boundary. No store, order or payout in another country notices it, and at most the team at that boundary makes the links"; L219, the change scenario "a second market, entered by adding its adapters and settings at the boundary".
  - [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/PLAN.md?plain=1#L15) L15 ("set up at the platform's boundary when it is entered"), L261 and L760.
  - [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/STATE.md?plain=1#L40) L40 (F3) and L69.
  - [`studies/subjects/subjects.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/subjects.tsv?plain=1#L4) L4, L5, L7, L8, L10 to L12 (status: "an arrangement made when the country is entered").
  - [`architecture/variability.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/variability.md?plain=1#L424) L424: "Entering a country is the platform's act at its boundary".
- **What the framing does:** binding time; module boundary; requirement (no other country notices); and the route by which six subjects leave the model's path.
- **Class:** partly. The class has the platform's list of served countries (DRR-CFG-11) and rules keyed on the merchant's country (DRR-PAY-65, DRR-EXT-6, DRR-PAY-76, DRF-STO-9). Read that way, "set when a country is served" matches the class's binding "per country", which [`variability.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/variability.md?plain=1#L10) L10 lists. No class evidence found for the country as a set of adapters with its own boundary team.
- **Founder decision:** row 43 (2026-12-14, Subjects (T6b); the architecture's aim), applied by the coordinator on the founder's go: "What fills a slot in a country (its contracting company, licence holder, providers, couriers, verifier, the collector of Sharrwah's charges) is an arrangement made at the boundary when the country is entered ... Entering a country adds its adapters and settings at the boundary: no store, order or payout in another country notices it, and at most the team at that boundary makes the links." Its basis quotes the founder: "just like shopify when it decideds to work in japan, it just work on japan with no ... merchants, orders, or payouts on other places noticing". The founder's words point to the class (Shopify); the row's "adapters" and "arrangement made at the boundary" are the coordinator's wording.
- **Classification: (c).** A founder decision whose wording goes beyond the class's own model of a country. *A reading:* the founder's basis asks for the class's behaviour, so the row's wording is the place to check against the rows above. The rule in [`CLAUDE.md`](../../CLAUDE.md): "A row that would block what the evidence supports goes back to the founder with that evidence".

### IC-3. Each country's slot as a port, and the per-country fills in the first decisions (b)

- **Where:**
  - [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L170) L170: "each country's slot is a port in the core, and the country's provider, courier, tax authority or verifier is an adapter behind it"; L173, the check "no core module depends on a country's adapter".
  - L160: "which region a country's stores use, under its law"; L164: "which providers and couriers plug into those ports".
  - L74, what architecture can't tell: "A market not yet studied"; L125, stakeholders: "the teams who set up each market"; L129, the view "where data lives: per market and store".
- **What the framing does:** module (a port per country), rule (a dependency check), and the content of each first decision's per-country column.
- **Class:** against it, in part. The class's slots are the platform's, filled per store: "each store turns its payment service, its gateways and its offline methods on or off, within what its plan and its country allow" (V-PAY-1; DRT-EXT-1; DR-EXT-2). The country keys availability (DRR-EXT-6); it is not where the port sits. A store's data region is per store at BigCommerce ([`references.tsv`](domain/references.tsv), operating model: `infrastructure_region`) and by default by merchant location at Shopify (`SH-C-181/where/SH-S-0638`, cited in [`fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/fitness-test.md?plain=1#L116) L116). "Under its law" has no class evidence. L74 ("a market not yet studied") contradicts the plan's own L168: "no part is researched or reviewed country by country".
- **Founder decision:** row 43 says "adds its adapters and settings at the boundary". It doesn't say that slots are per country, set the dependency rule, or say that data region follows a country's law.
- **Classification: (b).** The coordinator's elaboration beyond row 43 and the class.

### IC-4. Who holds sellers' money: "a market's setting", then "an arrangement made per country" (c)

- **Where:**
  - [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L115) L115, among the design's constraints: "Decision 1 (C in every market at launch, with its three defaults); E1 and E2 (who holds sellers' money is a market's setting ...)", and "the law where a market's law binds"; L202: "A and B ... are kept by your E1 and E2".
  - [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/STATE.md?plain=1#L9) L9: "C, with the three defaults, in every market at launch"; L68.
  - [`studies/subjects/S-02/frame.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/S-02/frame.md?plain=1#L18) L18: "That setting needs a market to be held on"; L46, L79.
  - The question this put to the evidence: [`briefs/DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/class-model/briefs/DR-domain-design.md?plain=1#L154) L154 ("what markets state about payments, if anything"); [`briefs/DR-run-money.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/class-model/briefs/DR-run-money.md?plain=1#L16) L16 ("`DR-MKS-1` the market ... what markets state about payments"); [`briefs/DR-run-mks.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/class-model/briefs/DR-run-mks.md?plain=1#L15) L15.
  - [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/fitness-test.md?plain=1#L340) L340: "That is an arrangement your Decision 1 rules out at launch: under C, the courier holds it", said of Zid's own collection on delivery.
- **What the framing does:** a constraint on every design, a variation point (who holds the money, bound per market), and a question asked of the evidence.
- **Class:** partly.
  - **Against the "market's setting" shape:** the class's market holds no payment field (DRB-10, recorded at [`DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/class-model/briefs/DR-domain-design.md?plain=1#L154) L154); payment processing binds to the business entity (DRR-STO-14, open, Shopify; S-02's E5).
  - **For keying on the country:** the money's path binds at the store's setting, the plan and the merchant's country (V-PAY-1: DRT-EXT-1, DRR-EXT-6, DRR-PAY-65). The platform runs its own balance where it runs payments (DRR-PAY-8, established), and Shopify facilitates payments in the countries its terms name (DRA-PAY-13 and DRA-PAY-14). No class row holds a licence condition.
- **Founder decision:**
  - Row 15 (2026-10-25, G1): "C, with the three defaults, in every market at launch".
  - Row 18 (2026-10-26, G3 (S-01)): "Who holds sellers' money is a market's setting, with C everywhere at launch (E1)".
  - Row 19 (2026-10-26, G3 (S-01)): "At launch: while a market runs only C".
  - Row 42 (2026-12-14, Decision 1 (T6a)) replaces the launch default: "Deferred ... Who holds sellers' money is an arrangement made per country: A or B is switched on in a country only by the founder's decision (the guard, 18 October), where Sharrwah or a partner holds the licence, or a processor holds funds in accounts opened through Sharrwah; C stands where no such arrangement exists."
- **Classification: (c).** Founder decisions. Row 18's "market's setting" departs from the class's shape. Row 42's per-country keying matches the class's merchant-country keying, and its licence condition is a business condition on the founder's list (row 25). [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L115) L115 and [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/STATE.md?plain=1#L9) L9 still state row 15's superseded default and row 18's "market's setting".

### IC-5. A seller's area within a country, held as a dated field of the business record (d)

- **Where:**
  - [`studies/subjects/S-02/decisions.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/S-02/decisions.md?plain=1#L137) L137: "the areas of one country can answer to different rules for payment services, the currency and the exchange rate" ([`yemen-row.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/S-02/yemen-row.tsv?plain=1#L13) lines 13 and 14); L145: "The area is held from the start as a dated field at two levels (the business record, and the locations a store fulfils from ...)"; L180, E2: "with D8 the entry point also takes an area".
  - It reaches the working files through [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L152) L152 (first decision 4 rests on "S-02's two entry points (E1, E2) and the business record (D1)") and [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/STATE.md?plain=1#L155) L155 and L162.
- **What the framing does:** record and field (an area on the business record and on locations); rule (a move's checks on an area change); the entry point of every rule keyed on the seller's place.
- **Class:** none for the need. S-02's own reading, L139: "None ties payment services, the currency or the rate to such an area, or runs a move's checks when it changes." The class ties tax to a province or state (Shopify, WooCommerce), which supports areas for tax only. The need is Yemen's divided authorities, a political condition.
- **Founder decision:** row 29 (2026-10-30, G3 (S-02)): "No veto on D1 to D9 or E1 to E5". It passes engineering's ruling without stating the need.
- **Classification: (d).** A first-market concern with no class support, built into the business record from the start rather than isolated.

### IC-6. Gates on licences and screening, and the contracting company as a variation point (b)

- **Where:**
  - [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L177-L183) L177 to L183: the parts wait for subjects, including "licences (S-06) before any part that runs a regulated activity", "seller verification and screening (S-07) before onboarding (ONB) and trust (TRU)", PAY after S-04, SHP after S-10, PLN after S-11.
  - L185: "S-03's contracting company and S-09's currency of records bind every area that holds a contract or an amount. Each is kept open in the first decisions, as a variation point, until its subject has run."
  - L241: "such as S-09's currency of records or S-03's contracting company, keeps that variation point open until the subject has run".
- **What the framing does:** gates on whole parts, and a variation point across every area.
- **Class:**
  - The contracting entity is the platform's, by the merchant's country (DRF-STO-9, open, BigCommerce; DRA-STO-7, open, Shopify: the store owner is the contracting party). Neither is a variable binding every record that holds a contract.
  - No class row on licences was found.
  - Screening is a terms condition of the platform's payments (DRR-STO-10, open). Verification is read in DR-STO-1 (DRR-STO-1, established).
- **Founder decision:** none states it. Row 43 (2026-12-14) says the opposite: "The shape parts of S-03, S-04, S-07, S-09, S-10 and S-11 are read in the domain's records; S-06 and the per-country fillers of the rest leave the model's path." The plan's own L174 says S-06 is such an arrangement. These lines were not brought into line with row 43.
- **Classification: (b).**

### IC-7. Where data lives, bound by a country's law (d)

- **Where:**
  - [`studies/subjects/subjects.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/subjects.tsv?plain=1#L9) L9 (S-08): "Where do sellers' and buyers' data live and get processed, under which law".
  - [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/STATE.md?plain=1#L41) L41 (F7): "No market's law has been read"; L161: "1 is a redesign: data held in-country, a hypothesis for S-08".
  - [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/fitness-test.md?plain=1#L97) L97: "by market: where personal data must stay, whether sending it abroad needs consent or a licence"; L100 to L107, the laws of four countries, and "That Yemen has no comprehensive data protection law is an assumption to check"; L146: "S-08's answer then becomes a setting per market".
  - [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L160) L160: "which region a country's stores use, under its law".
- **What the framing does:** a requirement (data placed by country law), a risk (F7), a binding time, and a subject's question.
- **Class:** the shape is supported, the driver isn't. A store's home region exists (BigCommerce's `infrastructure_region`, [`references.tsv`](domain/references.tsv); Shopify's European default, `SH-C-181/where/SH-S-0638`). No class row holds hosting inside a country by law. [`fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/fitness-test.md?plain=1#L153) L153: "*A reading:* hosting inside a country isn't a feature of the class."
- **Founder decision:** row 43 (2026-12-14) keeps S-08 on the path: "S-08 (where data lives) and S-05 ... stay on the model's path, in that order". It speaks of where data lives, not of a country's law.
- **Classification: (d)** for the country-law driver, which belongs isolated as a possible product gap. The store's home region is class-supported.

### IC-8. The seller's verifier as a slot filled per country (c)

- **Where:**
  - [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L161) L161: "who verifies sellers, and screens them, in that country".
  - [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/fitness-test.md?plain=1#L184) L184: "by market: who verifies the owner, with which documents, which calendar the dates use"; L223; L229: "Seller verification is a slot per market (S-07)"; L243: "the code's channel and sender must be slots per market"; L244: "verifying the owner must be a slot that each market's state identity provider fills".
  - [`studies/subjects/subjects.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/subjects.tsv?plain=1#L8) L8 (S-07).
- **What the framing does:** a module (a verification slot) and a requirement on identity.
- **Class:** partly. Verification is the platform's own condition of its payments (DRR-STO-1, established), held in the platform's own record (DR-STO-1), with country-specific schemas inside it: Salla's `merchants_saudi_kyc`, and Zid's requirement to pass Nafath (DRR-STO-1's Zid cell). The class shows a state identity service integrated by the platform for its home country. It does not show an outside slot that each country fills.
- **Founder decision:** row 43 (2026-12-14) names the "verifier" among "What fills a slot in a country".
- **Classification: (c).**

### IC-9. The Yemen row in every decision (c)

- **Where:** [`PLAN.md`](../../PLAN.md):
  - L24, the safe shore: "every decision in scope has its Yemen row: what each option needs in Yemen today, and whether that exists";
  - L35, L185 and L199; L196: depth "where the references agree and Yemen's facts don't bear on it";
  - L303: the decision item carries "the decision's Yemen row";
  - L360, step 6: "what each option needs in Yemen today, and whether that exists: a provider, a partner, a licence, a way to pay";
  - L434, risk 10: "Yemen evidence is thin";
  - L48, the founder's tasks: "capturing from inside Yemen".
  - Also [`studies/subjects/README.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/README.md?plain=1#L7) L7 and L26 (outside the reading list, noted).
- **What the framing does:** a question asked of every decision; a condition of the safe shore; a risk.
- **Class:** none. It asks what the first target country has, not what the class does.
- **Founder decision:** row 14 (2026-10-25, Frame): "Cut the scenarios. After its analysis, each decision gets one Yemen row: what each option needs in Yemen today, and whether that exists, each fact checked against its source." Stage 1 and "capturing from inside Yemen" were in the G0 text (row 1, 2026-10-12, G0: "Go on [PLAN.md](../../PLAN.md), including the rules in its section 6"; [`79c866c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/79c866c5fdc22dff0c6402a2998cd7a73fcaf4b0), L41 and L102).
- **Classification: (c).** It made D8 and D9 (IC-1, IC-5).

### IC-10. The test form turns a regional pattern into a variation point bound per market (c)

- **Where:** [`PLAN.md`](../../PLAN.md):
  - L336, step 3's cause: "market, pattern: Salla and Zid agree with each other and differ from Shopify and BigCommerce";
  - L354, step 5: "D with a market cause: a variation point bound per market"; L352: "B: a variation point behind one interface, bound per market, store or plan";
  - L206 and L306: a deferred decision's "variation point stays open and is set per market".
- **What the framing does:** a variation point and a binding time, set by Sharrwah's "market" (a country it serves).
- **Class:** not as stated. The class binds by the merchant's country, by the store's selling region, by plan or by store ([`variability.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/variability.md?plain=1#L10) L10). Two regional platforms agreeing is read in the architecture as the platforms' reach ("a platform built for one country may fix that country's common case in its core", [`variability.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/variability.md?plain=1#L17) L17; [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L234) L234), not as a country's rule. Row 48 removes "a reading of 'bound per market' as a layer of the platform's own" ([`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/PLAN.md?plain=1#L768) L768), but these lines still bind per market.
- **Founder decision:** row 1 (2026-10-12, G0): "Go on [PLAN.md](../../PLAN.md), including the rules in its section 6". The text at [`79c866c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/79c866c5fdc22dff0c6402a2998cd7a73fcaf4b0) L222, L238 and L240 carries these rules.
- **Classification: (c).** Approved with the plan at G0.

### IC-11. "By market" as a requirement level, and "Sharrwah's setup of a market" as a configuration level (b)

- **Where:** [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-test.md):
  - each decision's "what varies" list carries a "by market" level: L97, L184, L281, L369, L430 ("by market: which providers fill each slot"), L503 ("by market: defaults, and limits set by law");
  - "The law (readings ...)" per country: L100, L187, L283, L372, L433 and L434 ("a provider's licence (S-06)");
  - D6, L487: "its levels: the platform's default, Sharrwah's setup of a market, the store, the store's market"; L488: "when it is fixed: at build, at a market's setup, or by the store";
  - D4, L355: "the contracting company in each market (S-03)"; L363: "Sharrwah setting up a market: its providers, its law and its defaults";
  - L544 to L550, the table of what each subject would fill, such as "which activities need a licence in a market" and "which providers must be licensed" (L547).
- **What the framing does:** requirements for the six first decisions; a configuration level; a binding time.
- **Class:** partly. For money, "what varies by market" was answered by country rows ([`fitness-recomputed.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/fitness-recomputed.md?plain=1#L25) L25: DRR-PAY-65, DRR-PAY-76, DRR-EXT-6). The class's settings have a scope chain of store, then market (selling region) or channel (V-CFG-1). The platform keeps a feature's countries (V-CFG-3). No class row holds a per-country defaults level between the platform and the store, a licence, or a per-country law.
- **Founder decision:** none. Row 48 (2026-12-14, Words (section 1)): "Sharrwah adds no domain layer of its own for it."
- **Classification: (b).** [`fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/fitness-test.md?plain=1#L5) L5 marks each list as "a reading of established practice", and [`fitness-recomputed.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/fitness-recomputed.md?plain=1#L7) L7 notes it was never independently reviewed.

### IC-12. The subject list comes from concerns named before the evidence, asked "in each market" (c)

- **Where:**
  - [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/PLAN.md?plain=1#L157-L166) L157 to L166, Stage 3's candidates: "the seven concerns Q1 names: ... licences and regulated activity; legal entities per country; sanctions and screening ..." (from [`questions/Q1-concern-map.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/questions/Q1-concern-map.md?plain=1#L22-L29) L22 to L29: "Go deep on the concerns that shape the architecture in every market").
  - [`studies/subjects/subjects.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/subjects.tsv?plain=1#L4-L12) L4 to L12, the questions "in each market" (S-03: "the contracting company for sellers in each market, and under which law"; S-06: "the licence for each regulated activity ... in each market"; S-07: "sanctions ... and which countries are served"), and `in_scope_by` "Q1's named concerns: ...".
- **What the framing does:** questions asked of the evidence; the subjects' existence and rank ("expensive_because": legal structure, partner contracts).
- **Class:** partly.
  - The shape parts are in the class: the contracting entity (DRF-STO-9), sanctions (DRR-STO-10), countries served (DRR-CFG-11), the provider's port (DR-EXT-2) and verification (DR-STO-1).
  - The fillers (who is the company, who holds a licence) are arrangements, not class shapes.
- **Founder decision:**
  - Row 1 (2026-10-12, G0): the plan's Stage 3 at [`79c866c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/79c866c5fdc22dff0c6402a2998cd7a73fcaf4b0).
  - Row 17 (2026-10-26, G2): "Evidence for all ten: each runs on the evidence, in the list's order".
  - Row 43 (2026-12-14) narrows it: "A subject's question is researched on the model's path only where its answer changes a record's shape or states, whether a module exists, or a binding time ... This replaces G2's 'in the list's order'."
- **Classification: (c),** narrowed by row 43. The questions' wording in [`subjects.tsv`](../subjects/subjects.tsv) is unchanged.

### IC-13. The scenario walk: a second country, the company based elsewhere, the first market dropped (b)

- **Where:**
  - [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/PLAN.md?plain=1#L361) L361, step 7: "a second market whose conditions differ on the decision's question; the company based in another country, such as Oman or Egypt; and the first market dropped" ("the founder's proposal, 26 October").
  - [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L219) L219: "the company based elsewhere; the first market dropped".
  - [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/STATE.md?plain=1#L161) L161: S-02's 51 scenarios.
- **What the framing does:** the change scenarios each root decision and the architecture are evaluated against.
- **Class:** none for the company's base or the first market. The class has no record of the platform company's country beyond its contracting entity by the merchant's country (DRF-STO-9).
- **Founder decision:** none in [`founder-decisions.tsv`](../../founder-decisions.tsv). No row of 26 October records it. Rows 17 to 21 are G2, Decision 1's follow-ons, the Shopify-alone test and B1 to B8. It is credited to "the founder's proposal", as the two rules corrected on 12 December were credited without a row ([`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/PLAN.md?plain=1#L748-L752) L748 to L752).
- **Classification: (b).**

### IC-14. Coverage of Sharrwah's target countries as a risk to the class's model (b)

- **Where:**
  - [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/STATE.md?plain=1#L39) L39 (F2): "Nothing is scoped to Morocco, Algeria, Tunisia, Jordan or Lebanon."
  - [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/fitness-test.md?plain=1#L35) L35: "nothing in the model is scoped to Morocco, Algeria, Tunisia, Jordan or Lebanon, and no regional reference serves them"; L388: "North Africa and the Levant | Not held by any regional reference"; L403: "your North African and Levant markets have no regional reference".
- **What the framing does:** a risk on the live register, and a gap in the model's evidence.
- **Class:** none for this as a requirement. The class's extent comes from the references, which serve the countries they serve (DRR-CFG-11).
- **Founder decision:**
  - Row 24 (2026-10-28, Scope (standing)) names the markets: "MENA: the GCC and North Africa (Egypt, Morocco, Algeria, Tunisia), Jordan, Lebanon and others ... These markets are not necessarily in launch scope".
  - Row 25 (2026-10-29, Intent (standing)), which takes in row 24: "Its extent comes from the class, not from the launch. What the class establishes, and the slots it leaves for outside parties, belong to the platform. What fills a slot in a market ... is that market's setup".
  - Neither makes the model's coverage of a target country a requirement.
- **Classification: (b).**

### IC-15. The company's ties and sanctions screening, carried into S-07 (d)

- **Where:**
  - [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/STATE.md?plain=1#L93) L93: "F-01, the company's ties, where a subject needs them, such as S-07's sanctions and screening".
  - [`studies/subjects/subjects.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/subjects.tsv?plain=1#L8) L8, S-07's note: "Carries B3 and B6 of the founder's G1 intent".
- **What the framing does:** a question kept for a subject.
- **Class:** for sanctions as the platform's terms condition, yes (DRR-STO-10, open; BigCommerce's representation in DRR-CFG-11). For the platform company's own ties (politics), no class evidence was found.
- **Founder decision:**
  - Row 11 (2026-10-25, Reset): F-00 to F-06 and O-01 "bind nothing: what they raise is decided when a subject reaches it".
  - Row 21 (2026-10-26): "B1 to B8 stay in history ... the questions they raise come with the subjects that cover them (B3 and B6 in S-07...)".
  - Row 43 then takes S-07's per-country filler off the path.
- **Classification: (d).** The political part belongs isolated. It shapes nothing on the model's path today, but it is still routed as a question.

### IC-16. Domain columns built for Sharrwah's variation points and for closing by a market's practice (b)

- **Where:**
  - [`briefs/DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/class-model/briefs/DR-domain-design.md?plain=1#L80) L80: "`vp_id` and `binding_time`, where a subject's variation point lands on it"; L163: "S-02's statements of what the platforms do land here, with their `vp_id`s"; L94: `closes_by` may be "law (the founder's, with a lawyer), or a market's practice".
  - [`briefs/DR-domain.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/class-model/briefs/DR-domain.md?plain=1#L85) L85: "write `closes_by` as `capture`, `law` or `market practice`".
- **What the framing does:** fields of every domain row.
- **Class:** not applicable. These are fields for Sharrwah's subjects (S-02's market points) and for a country's practice, inside records that "hold nothing of any product's choices" ([`DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/class-model/briefs/DR-domain-design.md?plain=1#L170) L170). In the data, `vp_id` and `binding_time` are empty in all 1,957 rows, and `closes_by` takes only `capture` or blank.
- **Founder decision:** none.
- **Classification: (b),** of low consequence: the fields hold nothing today.

### IC-17. `scope` values `market:SA`, `market:KW`, `market:AE` in the domain's rules (a)

- **Where:**
  - [`studies/class-model/domain/rules.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/class-model/domain/rules.tsv?plain=1#L145) L145 (DRR-INV-4), L236 (DRR-ORD-507), L285 to L288 (DRR-PAY-55, DRR-PAY-56, DRR-PAY-22, DRR-PAY-23).
  - [`briefs/DR-run-mks.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/class-model/briefs/DR-run-mks.md?plain=1#L11) L11: "`scope` `market:<name>` is only for a value a platform states for one named market"; [`briefs/DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/class-model/briefs/DR-domain-design.md?plain=1#L79) L79: "`scope`: general, or a market's".
- **What the framing does:** a field's vocabulary. The values name countries.
- **Class:** yes. Each row is a platform's own statement scoped to a country (Salla's Saudi short address, Salla's and Zid's payouts by country).
- **Founder decision:** row 48 (2026-12-14, Words (section 1)): "The class's market is a store's selling region". The label uses Sharrwah's word for a country.
- **Classification: (a),** wording only. "country:SA" would match row 48.

### IC-18. The markets' hub named "the market-parameter mechanism" (a)

- **Where:** [`briefs/DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/class-model/briefs/DR-domain-design.md?plain=1#L53) L53 ("MKS (the market-parameter mechanism)") and L163; [`briefs/DR-run-mks.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/class-model/briefs/DR-run-mks.md?plain=1#L1) L1.
- **Class:** the rows read the class's market, the store's selling region (V-MKS-1; DR-MKS-1 to DR-MKS-3).
- **Founder decision:**
  - Row 34 (2026-12-12, Stage 4A (before GM)) used the name: "The mechanisms: the event and extension contract; the market-parameter mechanism; configuration and plan limits."
  - Row 48 (2026-12-14) defines the class's market. [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/PLAN.md?plain=1#L237) L237 now names it "the store's markets, its selling regions".
- **Classification: (a),** wording only.

### IC-19. The word "market" defined as a country Sharrwah serves (a)

- **Where:**
  - [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/PLAN.md?plain=1#L14) L14 and L15; [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L35) L35; [`architecture/variability.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/variability.md?plain=1#L26-L33) L26 to L33.
  - Uses that read as a country: [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/PLAN.md?plain=1#L210) L210 ("where the class varies by market"); [`architecture/fitness-recomputed.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/fitness-recomputed.md?plain=1#L25) L25 ("What varies by market, and by store", answered by country rows).
- **Class:** consistent once read as a country.
- **Founder decision:** row 48 (2026-12-14, Words (section 1)): "The plan's 'market' is Sharrwah's own working term for a country it serves ... Sharrwah adds no domain layer of its own for it."
- **Classification: (a).**

### IC-20. Regional providers as slot fillers (a)

- **Where:**
  - [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/fitness-test.md?plain=1#L472) L472: "their slots are filled by regional providers ... Slot fillers carry no market"; L473: "the slot contracts must take the region's providers as first-class".
  - [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L219) L219: "a market's local payment provider or courier plugs into its slot with no change to the core".
- **Class:** yes. Regional platforms fill their slots with regional providers (DRR-EXT-4: Tamara and Tabby at Zid; DRR-EXT-6: Paymob by country).
- **Founder decision:** row 24 (2026-10-28, Scope (standing)): "Sharrwah competes on regional fit, through strong support for local ecosystems and partners".
- **Classification: (a).**

### IC-21. The guard on the first market, and the product-gap rule (a)

- **Where:**
  - [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/PLAN.md?plain=1#L19) L19: "a gap only Yemen shows is written without Yemen's name"; L359.
  - [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L233) L233 and L250.
- **What the framing does:** a rule that isolates a first-market need.
- **Class:** consistent with the rule that a concern without class support is isolated.
- **Founder decision:** row 25 (2026-10-29, Intent (standing)), added line (1): "A need one of my markets shows that the class doesn't meet is a product gap: building it goes with that market's setup, and it never defines the platform. How the platform keeps room for it is engineering's." Row 21 refers to "the plan's aim and its guard on the first market".
- **Classification: (a).** *A reading:* "how the platform keeps room for it is engineering's" is the opening through which D8 and D9 entered the core (IC-1, IC-5). The rule isolates, and its application did not.

### IC-22. Yemen as the first market, and the founder's list of markets (a)

- **Where:**
  - [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/PLAN.md?plain=1#L9) L9: "Yemen is its first market, not its design target"; L29; L43.
  - [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L9) L9.
  - [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/STATE.md?plain=1#L84) L84 and L468.
  - [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/fitness-test.md?plain=1#L131) L131.
- **Class:** not a claim about the class. Which markets, and in what order, is the founder's business.
- **Founder decision:**
  - Row 24 (2026-10-28): "Yemen is one of Sharrwah's markets ... Yemen's present circumstances and today's business capacity don't become permanent product or architectural constraints without a genuine, justified reason".
  - Row 25 (2026-10-29): "Yemen is the first market set up on it ... I decide which markets, in what order and when".
- **Classification: (a).**

### IC-23. S-02's question, "What fills 'a market' in Sharrwah" (a)

- **Where:**
  - [`studies/subjects/S-02/frame.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/S-02/frame.md?plain=1#L14) L14 and [`studies/subjects/subjects.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/subjects.tsv?plain=1#L3) L3: "What fills 'a market' in Sharrwah: which settings bind per market".
  - [`frame.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/S-02/frame.md?plain=1#L17) L17: "which countries Sharrwah serves, and when, is the founder's business question".
- **What the framing does:** a question asked of the evidence, premised on Sharrwah's market.
- **Class:** the frame answers it from the class's own two senses, the store's country and the markets a store sells into (L20 to L46), and its root decisions RD1 to RD3 (L54 to L56) are class concepts.
- **Founder decision:** row 17 (2026-10-26, G2): "Evidence for all ten". Row 48 settles the word.
- **Classification: (a),** for the frame's question. Its reliance on E1 is IC-4.

### IC-24. The invoice and its submission, as tax authorities require (a)

- **Where:**
  - [`studies/subjects/subjects.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/subjects/subjects.tsv?plain=1#L6) L6 (S-05: "the invoice record and its submission states, as tax authorities require").
  - [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/STATE.md?plain=1#L42) L42 (F8).
  - [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/plan.md?plain=1#L162) L162 ("its tax authority's adapter").
  - [`studies/class-model/discovery.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/class-model/discovery.tsv?plain=1#L7) L7 (SC-6).
- **Class:** yes, regionally. Sending invoices to the tax authority is held through Salla and Zid (CM-TAX-007; [`architecture/variability.md`](../../architecture/variability.md) V-ORD-6; [`fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/architecture/fitness-test.md?plain=1#L315) L315 and L339).
- **Founder decision:** row 43 (2026-12-14): "S-05 (the invoice record and its submission, as tax authorities require) stay on the model's path".
- **Classification: (a).** The tax authority as a per-country adapter is part of IC-3.

## Counts

| Classification | Findings | Count |
| --- | --- | --- |
| (a) consistent with the class, wording only | IC-17 to IC-24 | 8 |
| (b) departs from or adds to the class without a founder decision | IC-3, IC-6, IC-11, IC-13, IC-14, IC-16 | 6 |
| (c) a founder decision that departs from the class | IC-2, IC-4, IC-8, IC-9, IC-10, IC-12 | 6 |
| (d) a concern with no class support, to be isolated | IC-1, IC-5, IC-7, IC-15 | 4 |
| **All** | | **24** |

[`studies/class-model/discovery.tsv`](discovery.tsv) and the domain's text columns were found clean of the framing, apart from IC-16 and IC-17. [`architecture/variability.md`](../../architecture/variability.md) reads countries from the rows throughout and is wording only (IC-2's L424 aside).

## Where the framing still shapes the work (a reading)

*This section is a reading.*

The domain's records are largely free of it. They were written under a rule that forbids Sharrwah's choices in any row ([`briefs/DR-domain.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/446312d3d0c799a18ac1057f76b0f1ad51ccecf5/studies/class-model/briefs/DR-domain.md?plain=1#L84) L84), and the rows show how the class places a country:
- a list the platform serves;
- the merchant's country as data, keying the platform's own rules and services;
- slots filled per store within what that country allows;
- a market that is the store's own selling region.

The framing lives on the decision side, in three places:
1. **The core's shape, through the first target country's product gaps.** D9 and D8 came from the Yemen row alone, which is a founder decision (row 14). They were not kept isolated. Through engineering's "keeping room" (row 25's line 1, row 28's worked example), D9's currency record is now proposed for every amount, against the class's ISO code on all five (IC-1). D8's dated area sits on the business record and in the entry point every country-keyed rule reads (IC-5). These are the two places where a concern with no class support reshapes the baseline.
2. **The architecture plan's unit of variation.** Row 43 asks for the class's behaviour ("just like shopify when it decides to work in japan"), but its wording, and the architecture plan more so, make the country the architecture's unit: a binding time "when a country is entered", a port per country, a team per country, and a column of per-country fills on every first decision (IC-2, IC-3). The class reaches the same effect by keying on the store's or merchant's country. The two readings give the same result for most fills, but not for where providers plug in (per store in the class) or for verification (inside the platform in the class) (IC-8).
3. **Lines not brought into line with the later decisions.** The architecture plan still has:
   - gates on licences and screening;
   - the contracting company as a variation point across every area (IC-6);
   - Decision 1's launch default and E1's "market's setting" as constraints (IC-4).

   The fitness test's needs lists still carry a "by market" level, a "Sharrwah's setup of a market" configuration level and country law throughout (IC-11). Those lists feed the first decisions.

The test form's market causes (IC-10), the Yemen row (IC-9) and the scenario walk (IC-13) are method that will shape every later subject's questions unless they are revisited. Of the four, only the scenario walk lacks a founder row.
