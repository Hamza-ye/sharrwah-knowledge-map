# The domain's records: their design, for the coordinator (12 December 2026, revised after inspection; changed on 27 December and revised after its inspection, section 15)

**What this is.** The design of [`PLAN.md`](../../../PLAN.md), Stage 4A, "The domain's records, before GM" (the founder, 12 December; [`founder-decisions.tsv`](../../../founder-decisions.tsv)).
- **Inspected before anything runs.** It was inspected ([`studies/class-model/inspection-DR.md`](../inspection-DR.md), 18 findings). This version takes every finding. Section 14 says where each one went.
- **Run brief:** [`DR-domain.md`](DR-domain.md), for the agents, is written from this design.
- **Marks:** counts are from the files at this commit; each judgement is marked *a reading* or *an assumption*.
- **Changed on 27 December** ([`STATE.md`](../../../STATE.md)'s queue, item 1): each cell records how the platform realizes the item, three rules with no measure behind them are removed, and an absence is written only after the platform's own organization is read. Section 15 gives the measures and the migration. *Proposed until its inspection and migration:* the method in force is this text as of 26 December.

## 1. The design in one view

- **What is read.** The class's *how* for six hub records and three mechanisms:
  - each record's fields and relations, and its states and transitions;
  - its events and extension points;
  - its settings;
  - the rules and bounds that hold on it;
  - the actors who act on it, with their authority.
- **From where.** The platforms' own API references, schemas, event lists, permission lists, and the answers and deliveries their runs captured, found one level down in each repository (section 2). Then the statements the model already cites, selected by each record's own identifiers.
- **How.**
  - A script extracts what is held in a platform's own shape.
  - A skeleton of every record is extracted first.
  - Agents then name the class's items from what the platforms declare in common, and match each platform to them on declared meaning, never on a name alone (Rahm & Bernstein 2001).
  - Agents align each platform to those items on a closed list of bases, and state the rules and actors the schemas don't.
- **Into what.** Rows of the class's model in [`studies/class-model/domain/`](../domain), one part file per record, merged and checked by script (section 3).
- **In what order.** Money first, with the money-bearing parts of the order, the owner and the market, and the event and extension contract. Together these answer the founder's T6a (Decision 1). Then the rest (section 5).
- **Done when.** Each record passes [`method/check_domain.py`](../../../method/check_domain.py); E3 and E4 of the fitness test are recomputed for every decision whose list meets it; and Q3's rows on its capabilities are scored again (section 10).

## 2. What is held, and where step 0 looks

The design's first table missed held shapes, most of them for money ([`inspection-DR.md`](../inspection-DR.md), DR-1, appendix A). This is the corrected view. **Step 0** re-derives it by script, one level down in each repository, and replaces it:
- each repository's guides first;
- then its register or catalogue;
- then the items inside it.

The record each item serves is an agent's assignment: a reading, reviewed, never a match on names.

| Platform | Its reference for records | Its instances | Other |
| --- | --- | --- | --- |
| Shopify | [`admin-graphql-schema/2026-10`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10) (the capture of 30 September, which the model cites 79 times); [`payments-apps-graphql-schema/2026-10`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/payments-apps-graphql-schema/2026-10) (PaymentSession, CaptureSession and their states); `customer-account-graphql-schema`; `functions-graphql-schema` | admin-webhook-topics and cli-webhook-topics; sample payloads; 754 webhook deliveries of the order journey (of 762 requests received), 58 more in a second folder, and 230 triggered from the CLI; run answers and `derived/` operation catalogues | the access scopes, held only as the scope picker's page (`dev-dashboard-scopes`, 174 names); `admin-assignable-permissions` (124), `admin-role-permissions` (768), `admin-permission-tree` (143); `business-entity-types` (237); `plan-feature-set`; `shop-request-details` |
| Salla | `docs-operations`: 285 OpenAPI documents of the Merchant API (Order with 40 properties; OrderStatus; ProductDetails with 56; Transaction; Settlement; inventory quantities, audit and branch allocation; countries). `docs-dataschemas` (409 definitions, mixing the theme engine and App Functions) is a cross-check only | [`index/rest-endpoints.tsv`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/index/rest-endpoints.tsv); the store-wallet answers (balance, a payout schedule with a 100 SAR threshold, withdrawal blocked until the store is documented); `/admin/v2/inventory` answers; app-webhook-deliveries | `staff-permission-groups` (201 permissions in 16 groups); `kyc-schema`; `settings-center` (Markets); `dashboard-countries`; the event lists `portal-webhook-events` (79), `dashboard-webhook-events` (63) and `docs-event-lists` (37 lists) |
| Zid | its API reference, held in this repository's [`evidence/product-class/runs/`](../../../evidence/product-class/runs): 53 OpenAPI operations across 4 runs (78 docs.zid.sa pages): orders, returns, locations, webhooks, payments | its runs' answers: orders, statuses, ZidPay transactions and deposits, customers, locations, kyc, moderators | `store-permissions`; `store-plan-policies`; `store-feature-flags`; `plans-offered`; its webhooks page |
| WooCommerce | the release 11.2.1 source: the Version3 REST controllers (24 of 53 define `get_item_schema`, 6 from `parent::`), the literal functions their enums call (`wc_get_order_statuses`), and the literal SQL | the test store's answers | WooPayments' code (held inside an archive, 1,681 members); the webhook topic-to-hook map; capabilities; 6 database dumps (53 tables each, and `options.tsv`); `payments-providers`, `woopayments-onboarding`, `woopayments-onboarding-fields`, `woopayments-supported-countries`; its REST API documentation page |
| BigCommerce | no schema; 76 API reference pages held as Markdown in this repository's runs, some stating the endpoint, OAuth scopes and fields | its runs' localization and payments answers (`/payments/profiles`, `/admin/payments/providers`, currencies) | `payment-gateways`; `localization-countries`; `plan-comparison`; `settings-list`; `standard-formats`; `tax-services`; `channel-catalog`; `contracting-entities` |

**The rule for surfaces:**
- **Where fields come from.** A record's fields come from its platform's admin or merchant API reference.
- **What the other surfaces evidence:** the theme engine, App Functions, the storefront, an instance, or a delivery. Each is evidence for an event, or for a view of the record.
- **An instance is not a list.** Absence from an answer is not absence from the platform.

## 3. What a row holds

**Where rows live.** All files are in [`studies/class-model/domain/`](../domain).
- Each record is written as a part folder, `parts/<record>/`, by its agents.
- [`method/domain_merge.py`](../../../method/domain_merge.py) merges the parts into the files below, as [`class_merge.py`](../../../method/class_merge.py) does for the extent. That way up to four agents at once never write one file.
- **Ids,** apart from the subjects' and statements' prefixes, with one part folder per record (`parts/<record id>/`). The hubs are PAY (money), ORD (the order), CAT (products and variants), INV (inventory and locations), CUS (customers), STO (the store, its owner and staff), EXT (the event and extension contract), MKS (the market-parameter mechanism) and CFG (configuration and plan limits):
  - `DR-<hub>-<n>` for a record;
  - `DRF-`, `DRS-`, `DRE-`, `DRX-`, `DRT-`, `DRR-` and `DRA-` for its fields, states, events, extension points, settings, rules and actors.

| File | One row is | Its own columns |
| --- | --- | --- |
| [`records.tsv`](../domain/records.tsv) | a record of the class | hub, record, its root types per platform (an agent's reading, reviewed), `cap_ids` |
| [`fields.tsv`](../domain/fields.tsv) | a field or relation | record, field, kind (value, relation, money, state), `shape` |
| [`states.tsv`](../domain/states.tsv) | a state or a transition | record, state or `from → to`, `fired_by` |
| [`events.tsv`](../domain/events.tsv) | an event | record, the transition it reports, each platform's topic, its delivery terms |
| [`extensions.tsv`](../domain/extensions.tsv) | an extension point | what it reads or changes, its authority |
| [`settings.tsv`](../domain/settings.tsv) | a setting | record, its scope (store, market, plan), its plan gate |
| [`rules.tsv`](../domain/rules.tsv) | a rule or a bound of the class's own | record, the rule in the platform's words, kind (invariant, policy, bound, exception) |
| [`actors.tsv`](../domain/actors.tsv) | an actor's action | record, actor (buyer, merchant, staff, app, partner, platform, outside party), action, authority |
| [`references.tsv`](../domain/references.tsv) | a reference's place on the founder's four axes | reference, axis, value, evidence, status. A lens the founder can revise at any time (the founder, 12 December) |
| `extract/<platform>.tsv` | what a script extracted | platform, surface, source, item, type, description, key. Mechanical, never edited by hand |

**Every row of the first eight files also carries:**
- one cell per platform: `<the platform's own value> | <how held>`, or `<the platform's own value> | <how held> | <how realized>` where the platform realizes the item another way than as the item itself (section 15, "How realized"). How held is one of:
  - stated in a complete list;
  - stated on a page;
  - seen in an instance;
  - observed in a delivery or a run;
  - absent from a complete list at its commit;
  - not held;
- the alignment `basis` (below);
- `scope`: general, or a market's;
- `vp_id` and `binding_time`, where a subject's variation point lands on it (Stage 4A; [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), "binding time");
- `status`, `closes_by` and `settled_when`;
- the evidence keys.

**The row's status is computed by script from its cells, basis and meanings** ([`method/domain_merge.py`](../../../method/domain_merge.py)). The rule below was settled on 12 December where the first version left cases undecided. These are the coordinator's rulings, listed for the founder's veto:
- **held:** a platform holds an item when its cell is anything other than "not held". Being seen in an instance, or observed in a delivery or a run, counts, as stated does. Meaning still comes only from the basis;
- **`meanings`** is the agent's reading wherever two or more platforms hold the item: `same`, `differ` or `conflict`. It is a column of every row, beside `basis`. With two or more holders and no basis, the check fails.

In this order, the first that applies:
- **disputed:** `meanings` is `conflict`. The evidence conflicts, between references or within one;
- **varies:** `meanings` is `differ`, or presence differs: at least one platform holds the item and at least one is absent from a complete list at its commit. A Salla or Zid absence falls here. Each meaning is kept with its scope, and none is the class's default;
- **inferred:** every group of the basis is `role`, a reading. It can't be established;
- **Under change (27 December):** a need's place in the model is not to wait on platforms agreeing ([`STATE.md`](../../../STATE.md), "Resume here", item 0). No new step builds on this rule; it stands only until the change lands.
- **established:** one group of the basis, of standard, link or declared meaning, names two or more of the platforms that hold the item within their role for the row's hub or record ([`domain/roles.tsv`](../domain/roles.tsv): the founder's decisions of 12 and 14 December; a holder outside its role keeps its cell but isn't counted), and `meanings` is `same`. Holders in other groups count as holding, and the basis lists them. Differences of shape go in `shape`, not in the status. On a `declared meaning` group, each of its holders' evidence items must carry its own description: its extract row's, its source's, or, for an item cited by a statement's `cite_key`, the item itself, a verbatim phrase of the platform's statement. An item seen in an instance or a delivery has none: it may stand beside a holder's described item, and counts for nothing toward the join; a holder held only in instances goes in a group of its own ([`DR-domain.md`](DR-domain.md); the coordinator's ruling of 14 December, on tool fix 3). This is checked by script;
- **absent:** no platform holds the item, and at least one is absent from a complete list at its commit. It is known, so it needs no `closes_by`;
- **open:** none of the above: not held enough to say. `closes_by` names what would close it: a capture, law (the founder's, with a lawyer), or a market's practice. A product's own choice never closes a domain row: the domain holds nothing of any product's choices (section 6), so a decision that rests on an open row is traced from the decision side ([inspection-DRC.md](../inspection-DRC.md), DRC-15).

Market scope is a column, not a status. "varies" is between platforms.

**The basis** names its platforms, one group per basis: `declared meaning: shopify, salla; role: zid`. Groups are separated by `;` and platforms by `,`. Every platform it names holds the item. Wherever two or more hold it, each holder is named in exactly one group (settled on 12 December, after money's run: one basis for a whole row let a single holder seen only in an instance make every row `role`).

**Alignment, on a closed list of bases:**
- `standard`: both platforms name the same external list, such as ISO 4217;
- `link`: one platform's item points to the other's;
- `declared meaning`: both platforms' own descriptions are quoted in the row, at their commits;
- `role`: the same place in a flow, with no declared meaning. A reading.

Only the first three can make a row established. Every join on a field of kind money, state or relation goes to the independent review, all of them, not a sample.

**Naming the class's items.** They are named from what the platforms declare in common. A platform is matched to an item on declared meaning, never on a name alone: matching on names misses what a platform states in other words or realizes another way (Rahm & Bernstein 2001). Where a platform realizes the item another way, its cell records how (section 15), so an item named in one platform's words is not read as absent from another's.

## 4. How each record is read

0. **Step 0, the matrix, by script.** It covers section 2, one level down. It decides the capture requests (section 8).
1. **The skeleton of every record, by script, before any agent.** For each record and platform: its root types, relations, state enums, topics and scopes. This is cheap. It gives every record its relation targets, and it makes the measure on money representative.
2. **Extraction, by script** ([`method/domain_extract.py`](../../../method/domain_extract.py)), surface by surface:
   - **Shopify:** from the type's row in `items.jsonl` at the default capture of the API version the row cites (`2026-10@2026-11-10` for `2026-10`; `2027-01` is another version, not a newer capture of it), and from [`method/schema_type.py`](../../../method/schema_type.py) for full descriptions;
   - **Salla:** `docs-operations`' components and scopes, with `docs-dataschemas` as a cross-check;
   - **Zid:** its held OpenAPI pages, with the same code;
   - **instances and deliveries:** the JSON path, the type as seen, an example, and the file and pointer;
   - **WooCommerce:** the literal functions the schemas' enums call, the status list, the literal SQL, the capabilities, and the topic-to-hook map.

   Checks on extraction:
   - its counts equal the sources' own (Shopify's `meta.json` types, `docs-operations`' 285, `definitions`' 409);
   - the extractor is tested on a fixture before use;
   - the difference between `2026-10` and observed-sh's default is read by script, so that a later version is read only where a record changed.
3. **The record's extent.** The agent names the record's root types (a reading, reviewed). The script reaches one hop from them, with connections and payload wrappers unwrapped. Deeper types come in only through a field of kind relation, money or state. The agent sets `cap_ids` from the statements that name the record's own identifiers exactly (types, topics, scopes, paths), and the review checks them.
4. **The model's own statements, by agent,** selected by [`method/domain_statements.py`](../../../method/domain_statements.py) (settled on 12 December, after its first run matched mostly ordinary words). It takes:
   - the evidence rows whose statements name the record's identifiers exactly, where an identifier that is also an ordinary word (Order, Market, Payment…) matches only in code form;
   - for Salla and Zid, every evidence row of the record's capabilities, because their identifiers rarely appear in statements;
   - for BigCommerce and WooCommerce, every evidence row of the part's capabilities, and for Shopify every concern-map and landed-subject statement of them (rule (b′), `all platforms (b')`: the founder's go of 13 December, after money's review found the first two rules took none of BigCommerce's statements). Shopify's held-pass entries stay selected by identifier: its schema is read instead, and PAY alone holds 3,528 of them.
   - The rest are counted as misses, per platform and capability.
5. **Alignment and statement, by agent.** The agent aligns the fields of kind relation, money or state, and any value field a rule, state, event or actor row names. The rest stay in [`extract/`](../domain/extract) with their keys, counted. The agent then states the rules, bounds, events, extension points, settings and actors, each with its evidence.
   - **Qualities.** A record's qualities are read here: commitments, bounds, attestations, how its data is kept.
   - **Where they land** (ruled on 12 December, the coordinator's, for veto: [`inspection-DRB.md`](../inspection-DRB.md), DRB-6). They are written in each record's `qualities.tsv`, merged into [`domain/qualities.tsv`](../domain/qualities.tsv), and landed in the qualities pass's files with the record's id, so a quality has one home. [`rules.tsv`](../domain/rules.tsv) keeps only the class's own bounds.
6. **Omissions, by script, for the coordinator.** Two lists of candidate omissions:
   - the extracted items that serve no capability;
   - the cells of the record's areas that hold nothing where an extract holds an item.

   This is the omission control the plan moved here (Stage 4A).
6a. **Before a cell reads "not held": the repository's own guides, then the platform's own words** (section 15, "How a counterpart is reached"). A miss of a search in the domain's words is not an absence. Absent stays what a complete list shows.
7. **The check, by script** ([`method/check_domain.py`](../../../method/check_domain.py)):
   - **Keys resolve by structure,** not by searching the whole source:
     - Shopify: in observed-sh's own citation form ([`PLAN.md`](../../../PLAN.md#6-the-rules-this-plan-adopts), section 6, Evidence: the row's `at`, `--in` the field or value, and its sha256), checked by observed-sh's `capture/check.py --cite`;
     - Salla's and Zid's OpenAPI: path, method, component and property;
     - answers: file and JSON pointer.
   - **Descriptions** are then quote-checked by [`method/quote_check.py`](../../../method/quote_check.py) in `--batch`.
   - **Its test set includes a case that must fail:** a payout field quoted under type `Order`, which [`quote_check.py`](../../../method/quote_check.py) alone passes (DR-6).
   - **It also checks** ids and columns, the bases (only the closed list), the computed status, and that no open item exists only in prose.

## 5. The order

1. **Money, with the money-bearing parts of the order, the owner and the market, and the event and extension contract.** This is the evidence T6a needs:
   - on Shopify: the payments, payouts and balance records; the Order's money and merchant-of-record fields (`merchantOfRecordApp`); `BusinessEntity`, which payouts go to; what markets state about payments, if anything (Shopify's `Market` holds no payment field in `2026-10`: [`inspection-DRB.md`](../inspection-DRB.md), DRB-10); and the payments apps' records and their states;
   - on Salla: Transaction, Settlement and the store wallet, with its `store_validation` and the `kyc-schema` workflows;
   - on Zid: ZidPay's transactions and deposits, and its kyc answer;
   - on WooCommerce: refunds, payment gateways and WooPayments.

   The record names which of T6a's questions this step answers, and which wait for a later record.
2. **The order,** from checkout through fulfilment to return and refund.
3. **Products and variants;** then **inventory and locations.**
4. **Customers;** then **the store, its owner and staff.**
5. **The market-parameter mechanism.** S-02's statements of what the platforms do land here, with their `vp_id`s. Its rulings stay in its register.
6. **Configuration and plan limits.**

Money is measured (section 9) before the rest runs.

## 6. Traceability

**Which way it runs** (settled on 13 December, on established practice, the founder's pointer). The domain's records hold nothing of any product's choices. Traceability runs one way: from Sharrwah's decisions to the domain items they rest on, never from the domain to the decisions. This is product line engineering's split, where an application's artifacts refer to the domain's and the domain's don't refer back (Pohl, Böckle & van der Linden 2005). So:
- **The trace file is [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv),** outside the domain's folder. It is written by the coordinator from the decision side, never by the agents who read the platforms.
- **Its keys** (no file is reworded):
  - a founder row: its date and question, checked unique, so the founder's words stay untouched;
  - a register row: its id;
  - the architecture plan's six first decisions and its section 7 rulings: ids given in [`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md), a draft until GM.
- **Each row** links a decision to the domain items it rests on. `rests_as` says how: it binds, leaves open, assumes, or reads.

**Checks,** run from the decision side:
- **Completeness:** every architecture decision has a row, or a stated "none".
- **A newer capture:** for each cited folder, read observed-sh's [`index/structures.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structures.tsv), where `default` says "no: <newer folder>", and the other repositories' equivalents. List the domain rows that cite a superseded folder, and feed their keys to the impact check. Built for observed-sh as `method/sh_access.py newer` (27 December): it finds each cited item in the newer folder by what Shopify states about it, never by position, with one outcome each (same, moved, changed, not there, unjudged).
- **The impact check** ([`method/domain_impact.py`](../../../method/domain_impact.py)) takes a changed domain id or evidence key, and lists every decision in [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv) that rests on it. Two tests:
  - in a shadow copy, change one item's status, and the list must be exactly the dependents;
  - remove one row, and the completeness check must fail.

## 7. The founder's view

The Knowledge Map's page ([`method/km_page.py`](../../../method/km_page.py)) gains two views of the domain, generated from these files:
- **per record:** its fields, states, events, rules and actors, each with its status and its platforms' cells;
- **what is open:** every row marked varies, disputed or open, with its `closes_by` and `settled_when`. Differences of shape aren't in it, so it shows only what is open in meaning (risk 9).

The domain's views show no decision. A view of Sharrwah's decisions, with the domain items each rests on, belongs with the decisions, generated from [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv), outside the domain's views.

**The veto list at GM** (the founder, 12 December): [`method/veto_list.py`](../../../method/veto_list.py) (to be built) writes it from [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv). It takes every ruling whose `rests_as` is `binds` on a domain item, with what it rests on, what it binds and leaves open, why, its risk and its alternative. Nothing else is listed. Every other ruling stays in the files, open to veto.

## 8. Capture requests

Each is written only after step 0, only where it names the rows it could change, by [`handoffs/README.md`](../../../handoffs/README.md)'s form. The founder hands it on.
- **Salla:** none. Its Merchant API reference and its store-wallet answers are held.
- **Zid:** narrowed to what neither its 70 held pages nor its answers hold. Named after step 0.
- **BigCommerce:** its API reference, for the rows it could change. That BigCommerce publishes one as OpenAPI documents is *an assumption*, to be checked before the request goes.
- **WooCommerce:** the resolved REST schemas, saved from the test store the local agent already runs. A held answer shows WordPress returning a route's schema (`wp/v2/settings`, run [`20261029T020454Z-store-setup-en`](https://github.com/Hamza-ye/other-product-class/tree/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/woocommerce/raw/runs/20261029T020454Z-store-setup-en)), so the route exists. The request is written only for the money rows the literal functions can't settle.

## 9. Cost ([`PLAN.md`](../../../PLAN.md#8-when-work-stops-and-comes-to-the-founder), section 8)

**Factors:**
- agent tokens ([`method/count_tokens.py`](../../../method/count_tokens.py));
- running time;
- the founder's attention: the veto list, and the page's open view;
- captures by the local agent;
- the rework a weaker result would cause.

**Routes weighed** (*readings*):

| Route | Cost | Result |
| --- | --- | --- |
| Agents read pages, record by record (the second stage's route) | about 660,000 tokens a row on Zid's first part ([`method-report.md`](../method-report.md)) | no better than a script's where a reference is held; rejected there |
| Scripts alone | low | can't name the class's items, align on meaning, or state rules: not enough |
| Scripts first (step 0, the skeleton, extraction by surface), then agents on the selected grain | a script's cost, plus agents on relation, money and state fields and on the statements that name the record's identifiers | chosen |
| Held OpenAPI references parsed by script, not read by agents | none in agent tokens | the same as an agent's reading, exactly; taken (Salla, Zid) |
| Statements selected by the record's own identifiers, not every row of its capabilities | a fraction of PAY's 3,528 rows | the same where the identifiers are exact; taken, with the misses counted by step 6 |

**Estimate** (*an assumption*, to be replaced by money's measure):
- **Scripts:** step 0, the skeleton and extraction cost the coordinator's running time and few agent tokens.
- **Agents:**
  - 30 to 80 million tokens for money with its parts and the contract;
  - 15 to 50 million for each later part;
  - about 150 to 450 million for all nine.

**What governs it** ([`PLAN.md`](../../../PLAN.md#8-when-work-stops-and-comes-to-the-founder), section 8; the founder, 12 December): money's measured cost goes to the founder before the rest runs if it passes this estimate's top, with a re-planned route. Nothing is added or widened without the founder's go, and a cheaper route that gives a weaker result goes to the founder with both.

**The measure on money reports:**
- tokens;
- the share of rows written by script;
- the agent tokens per aligned item;
- the running time;
- the done-when measures of section 10, so that "the same result" is measured, not asserted.

## 10. Done when

A record, or a mechanism, is done when:
- [`method/check_domain.py`](../../../method/check_domain.py) passes;
- E3 and E4 of the fitness test are recomputed for each decision whose capability list meets it;
- Q3's rows on its capabilities are scored again: how many its records now answer with their *how* and evidence ([`reports/domain-foundation.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/reports/domain-foundation.md), section 8).

## 11. Risks and their controls

| Risk | Control |
| --- | --- |
| The comparison under-reads Shopify (F2; in a sample, 41 of 50 "not held" cells have a counterpart, one reader's readings) | Each cell records how the platform realizes the item; an absence only after the repository's guides and the platform's words are read (step 6a); matching on declared meaning, never names |
| A row is established while a holder's meaning is read only by role (the 9 rows the removed guard held) | Their Salla and Zid cells are read for declared meaning in the migration's first part; where a meaning differs, the row varies |
| Anything an app could do is read as held | A holder realized through an extension or outside the platform isn't counted toward established (section 15) |
| A script misreads a source | Extract counts equal the sources' own; keys resolve by structure; a test that must fail |
| Joins on similar names | The closed list of bases; `role` can't establish; every money, state and relation join is reviewed |
| Scope creeps past the founder's nine, or shrinks below them | The nine are fixed by the founder's decision; checkout and the owner are inside them (the order, the store); step 6 lists candidate omissions |
| What is open is lost in prose | Open is a status in a row, with `closes_by`; no prose file holds items; the checker reads the rows |
| The rows drift from newer captures | The newer-capture check (section 6) |
| Schemas of the same name from different surfaces of one platform | The `surface` column, and the rule that fields come from the admin or merchant API |
| An instance read as a list | "seen in an instance" is its own kind of holding; absence from an answer isn't absence |
| The founder's open view overloaded by differences of shape | Shape is a column, not a status; the open view shows meaning only |
| Up to four agents writing one file | Part files per record, merged by script |

## 12. Rulings this design makes, listed for the founder's veto

1. The statuses, computed by script, with "varies" naming no default and "inferred" never established.
2. The closed list of alignment bases.
3. Money with its order, owner and market parts, and the contract, first, because T6a waits on them.
4. Rows live in the class's model, in part files merged by script, not in a separate document.
5. A subject's statements of what the platforms do land on these rows, and its register keeps Sharrwah's rulings.
6. The founder's four axes are held in [`references.tsv`](../domain/references.tsv) as a lens the founder can revise. *Decided by the founder, 12 December:* the platforms witness by role on these axes, and what Shopify and Salla share stays the class's ([`founder-decisions.tsv`](../../../founder-decisions.tsv)). On how a platform runs stores, the platform-operated references are the witnesses. On commerce concepts, all five are. Rows name the platforms behind each item, and no count decides.
7. *27 December:* each cell records how a platform realizes an item it holds another way, on section 15's list, and a holder realized through an extension or outside the platform isn't counted toward established.
8. *27 December:* the status no longer requires Salla or Zid in the establishing group. The reading rule that required them among the platforms read, the naming rule that read them beside Shopify, and its count of items Shopify alone holds are removed (section 15).

## 13. Open questions, each with a proposed answer

- **Which Shopify folder?** *Answered on 27 December:* the registry's default. A row citing a superseded folder is found by the newer-capture check (section 6) and re-cited (section 15).
- **WooCommerce's schemas built by inheritance or by function calls.** *Proposed:* follow the literal functions; ask for the resolved schemas from the test store if the OPTIONS route proves out.
- **Salla's App Functions and theme-engine schemas.** *Proposed:* evidence for events and views only, never for a record's fields.

## 14. What the inspection changed

| Finding | Taken in |
| --- | --- |
| DR-1, held shapes missed; requests for what is held | Section 2 rewritten; step 0 one level down; section 8 |
| DR-2, the wrong Salla source; no Zid, instance or code extraction | Section 2's rule for surfaces; step 2 |
| DR-3, T6a's evidence beyond money and events | Section 5, step 1 |
| DR-4, statuses and per-platform state | Section 3: cells with how held; status computed; `closes_by`, `settled_when`; actors' status; `fired_by` |
| DR-5, alignment on meaning | Section 3's closed list; every money, state and relation join reviewed; section 8 no longer pairs settlements with payouts |
| DR-6, the key check | Step 7: keys by structure; the must-fail test |
| DR-7, qualities, omissions, checkout, owner | Step 5's qualities; step 6; checkout in the order, the owner in the store and money |
| DR-8, keys and checks for `depends.tsv` | Section 6 |
| DR-9, a record's extent, `cap_ids`, the grain | Steps 3 and 5 |
| DR-10, events, extensions, settings | [`events.tsv`](../domain/events.tsv), [`extensions.tsv`](../domain/extensions.tsv), [`settings.tsv`](../domain/settings.tsv) |
| DR-11, variation points | `vp_id`, `binding_time`; market scope a column |
| DR-12, which "2026-10" | Section 13; step 2 reads the difference |
| DR-13, cost | Section 9: estimate, routes with cost and result, what it counts against, the trigger |
| DR-14, done when | Section 10 |
| DR-15, controls and missing risks | Section 11 |
| DR-16, counts | Section 2: 201 permissions; the event-model count dropped; the claims about Zid and BigCommerce marked |
| DR-17, no `REGISTER.tsv` in observed-sh | Step 0 reads each repository's own guides and catalogues, whatever they are named |
| DR-18, id prefixes | The `DR`-prefixed ids of section 3 |

## 15. The change of 27 December: realization, and three rules removed

Inspected before anything is migrated ([`studies/class-model/inspection-DR2.md`](../inspection-DR2.md), 12 findings; taken in [`inspection-DR2-taken.tsv`](../inspection-DR2-taken.tsv)).

**Why** ([`STATE.md`](../../../STATE.md), risk F2). Three rules were added on 31 October to keep Shopify's shape from becoming the class's, with no measure behind them. The measure taken since points the other way.
- **The comparison under-reads Shopify.** In a sample of 50 of the 813 rows where Shopify was "not held" while another platform held the item, 41 have a Shopify counterpart: 82%, 69% to 90% ([`domain/review/shopify-not-held-sample.md`](../domain/review/shopify-not-held-sample.md)). Counting its three loosest readings as unclear, 76%, 63% to 86%. 12 were held directly and missed, and 29 held another way. The readings are one reader's, unchecked.
- **The domain's words find little of Shopify.** The access layer's lookup, asked in the domain's words, finds the expected item in the first 10 results for 3 of 27 development rows ([`access/recall-development.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/87610fdb471ca849e250bd865993b06402a72302/studies/class-model/access/recall-development.tsv), at [`87610fdb`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/87610fdb471ca849e250bd865993b06402a72302)) and 2 of 20 held-out rows. Asked in Shopify's words, 16 of the 18 held-out misses rank in the first 20 ([`inspection-access.md`](../inspection-access.md)); that is an upper bound, since the words came from each row's own evidence. *A reading:* words are one cause of the misses.
- **The rules' own effect.** The status guard holds 9 of 1,960 rows at open that would otherwise be established: DRF-CAT-24, DRF-CAT-30, DRF-ORD-33, DRF-ORD-73, DRF-ORD-74, DRF-ORD-76, DRF-ORD-551, DRF-ORD-554, DRA-STO-104 (recomputed by the inspection from the code). The reading rule and the naming rule measure nothing about the class.
- [`PLAN.md`](../../../PLAN.md#9-keeping-it-coherent-across-sessions), section 9: a method rule that changes where agents look, what counts as held, or how an item is named rests on a measure on this work's evidence. These three have none, so they go.

**The three rules, and every place they stand:**
- the reading rule's clause, "one of them Salla or Zid where held": [`PLAN.md`](../../../PLAN.md), Stage 4A;
- the naming rule, with its count of the items Shopify alone holds: this design (sections 1, 3 and 11) and [`DR-domain.md`](DR-domain.md);
- the status guard: [`method/domain_merge.py`](../../../method/domain_merge.py) (`establishing_group`), [`method/check_domain.py`](../../../method/check_domain.py), and the test that enforces it in [`method/test_domain_check.py`](../../../method/test_domain_check.py) ("MUST NOT establish: the aligning group holds neither Salla nor Zid"), which is inverted;
- the same clause as the fitness test's E3 ([`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-test.md), [`architecture/fitness-recomputed.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-recomputed.md)), marked under revision there and re-derived in [`STATE.md`](../../../STATE.md)'s queue item 1b.

**How realized.** Where a platform holds an item another way than as the item itself, its cell records how, as a third part. The kinds follow schema matching, which names matches that are not one element to one element, a value computed from others among them (Rahm & Bernstein 2001), and product line engineering's split between the platform's own assets and what binds to it through its extension points (Pohl, Böckle & van der Linden 2005).

| Kind | What it means | The value names |
| --- | --- | --- |
| `elsewhere in its model` | another record, or another kind of item (a field for a state, a record for a setting), of the platform's own model holds it, whoever writes it, apps included. A document, or an app that only renders or reads a stored record, is held where the record is | where |
| `computed` | no stored item holds it: the platform calculates it from other items when needed | from what |
| `an extension it names` | an app or extension does what the platform's own model doesn't hold, and the platform's own pages name that app or extension for this item, its own (such as Flow) or a partner's. That an app could do it is not enough | which |
| `outside the platform` | a service outside the platform, named on its pages, that it hands the item to | which |

- **Not kinds:** a page that states the item with no field is how it is held ("stated on a page"), and a different limit, value or trigger of the same item is a difference of meaning.
- **Measured on 27 December.** The coordinator and a second reader, who saw only the definitions and the rows, classified the sample's 29 rows ([`domain/review/realization-kinds-reader1.tsv`](../domain/review/realization-kinds-reader1.tsv), [`realization-kinds-reader2.tsv`](../domain/review/realization-kinds-reader2.tsv); [`briefs/IN-realization-kinds.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/IN-realization-kinds.md)). They agreed on 23. Cohen's kappa is 0.62, against the 0.61 set before measuring for "substantial" (Cohen 1960; Landis & Koch 1977). With 29 rows the measure is loose: *a normal approximation* puts its interval at about 0.34 to 0.89.
- **The six disagreements fell on three boundaries,** and the definitions above now state each one:
  - a stored record that an app writes, or that a document renders, against an app or a computed value (DRA-EXT-20, DRX-CHN-2, DRF-ORD-105, DRF-ORD-106);
  - a feature the platform's page sends to apps, against its own partial feature (DRR-ORD-16);
  - a different trigger of the same rule (DRR-ORD-31).

  Each was settled by the sharpened definitions, the second reader's call in all six.
- **The settled classification:**
  - `elsewhere in its model` (20): DRA-EXT-20, DRA-PAY-11, DRA-STO-125, DRA-STO-36, DRE-CFG-1, DRX-CHN-2, DRF-ORD-105, DRF-INV-17, DRF-CHN-19, DRF-ORD-102, DRF-STO-7, DRF-ORD-106, DRF-CUS-3, DRR-PAY-54, DRR-ORD-506, DRT-ORD-504, DRT-MKS-16, DRS-ORD-14, DRS-CFG-4, DRS-ORD-11;
  - `computed` (2): DRE-EXT-26, DRS-MKT-9;
  - `an extension it names` (3): DRF-INV-8, DRR-ORD-16, DRT-INV-5;
  - `outside the platform` (1): DRA-STO-3;
  - not a realization (3): DRR-CAT-36, DRR-ORD-31, DRS-PAY-27.
- **Measured on the migration's first part (27 December):** a blind second reader of 17 rows agreed on 12, kappa 0.52, below 0.61. Four of the five disagreements fell between `held as itself` and `elsewhere in its model`, where "under another name" can't decide, since Shopify's words differed from the row's in 23 of the 27 rows found (R-14). So held as itself is now structural: an item of the same kind on the record that corresponds, whatever its name; a narrower scope is a difference of meaning (Rahm & Bernstein 2001: a one-to-one match against a match across elements). The fifth fell on an app that only renders a stored record, now `elsewhere in its model`. The five were settled by the sharpened definitions, and agreement is measured again on the next part.
- **Measured again on new rows.** The definitions changed after the measure, and 29 rows give a loose one. So the migration's first part measures agreement again: its second reader classifies, blind, the realizations of the rows the first part writes as held another way. If kappa is below 0.61, the list is revised before the rest runs.
- **How it bears on the status.** A cell with a realization counts as held, and its meaning is read as any holder's. A holder realized through `an extension it names` or `outside the platform` keeps its cell but isn't counted toward established, as a holder outside its role isn't (section 3). The platform holds the slot, not the item. 4 of the sample's 29 are such.
- **How a cell parses.** The third part is read as how realized only where it is one of the four kinds; otherwise the cell parses as today. A test checks that every existing cell parses as before, the 36 with " | " inside their value among them.
- **It feeds the variability readings:** how each platform serves an item is counted there ([`STATE.md`](../../../STATE.md), queue item 1).

**How a counterpart is reached** (step 6a). First, each evidence repository's own guides and organization ([`CLAUDE.md`](../../../CLAUDE.md)), then the item searched in the platform's own words as well as the domain's.
- Shopify: [`studies/class-model/access/reading-guide.md`](../access/reading-guide.md), the help center's manual tree (`method/sh_access.py tree`), the schema type the topic names ([`method/schema_type.py`](../../../method/schema_type.py)), and `method/sh_access.py lookup`.
- Salla: observed-sa's [`README.md`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/README.md) and [`docs/READING.md`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/docs/READING.md), then its Merchant API reference (`docs-operations`).
- Zid and BigCommerce: other-product-class's guides, and this repository's held runs.
- WooCommerce: the release's REST controllers and source, through [`method/held_index.py`](../../../method/held_index.py) and [`method/corpus_search.py`](../../../method/corpus_search.py).
- *A hypothesis until measured:* the order. The migration's first part records, for each counterpart found, the route that found it, and a second reader checks a seeded sample of its "not held" verdicts.
- What was read for each "not held" cell goes in [`domain/review/not-held-reads.tsv`](../domain/review/not-held-reads.tsv) (id, platform, the places read). The checker requires a line for every "not held" cell the migration writes.

**Names are kept.** An item's name is a label, and matching is on declared meaning. A name made under the removed naming rule stays, unless the migration finds it misleads; then it is renamed, and its id kept.

**The migration.** No row stays under the rules removed ([`PLAN.md`](../../../PLAN.md#9-keeping-it-coherent-across-sessions), section 9). In order:
1. **The tools first,** together: the parser's third part and the four kinds, the status without the clause, and the realized holder's count in [`method/domain_merge.py`](../../../method/domain_merge.py) and [`method/check_domain.py`](../../../method/check_domain.py); the inverted test; the new tests that must fail without each change; the checker's [`not-held-reads.tsv`](../domain/review/not-held-reads.tsv) line; and [`DR-domain.md`](DR-domain.md)'s status, naming and reporting lines. The brief is inspected before step 6 runs ([`PLAN.md`](../../../PLAN.md#3-who-does-what), section 3).
2. **The statuses recomputed.** 9 rows move from open to established. The clause is removed from [`PLAN.md`](../../../PLAN.md) Stage 4A, and E3 is marked under revision.
3. **Newer captures, by script.** Of the 1,103 keys in 759 rows that cite a superseded capture, the 947 holding the same value and the 48 that moved are re-cited at the newer capture ([`access/newer-captures.tsv`](../access/newer-captures.tsv), `newer_key`). The 108 that changed, in 95 rows, are re-read in step 6.
4. **This repository's own captures, by script.** 777 rows cite 19 runs in [`evidence/product-class/runs/`](../../../evidence/product-class/runs). A cited file is matched in observed-sh, observed-sa or other-product-class by the file's sha256 (not the key's, which is of the value), and by its URL where both state one. 31 of the 336 cited files share their bytes with another, so a file that matches more than one home file is matched by URL, or stays cited here and is listed. The count matched is measured before any agent reads.
5. **The kinds measured:** done on 27 December, kappa 0.62 on 29 rows, and measured again in step 6's first part.
6. **Shopify's "not held" cells, by agents.** 811 by today's merge, through step 6a, each written held (with how realized), absent from a complete list, or not held with its line in [`not-held-reads.tsv`](../domain/review/not-held-reads.tsv). Where the item Shopify holds is already written in another row (one item, one part), the cell stays not held and the run log names that row (`held in another row`; part 2 found six). The 95 rows with a changed capture, and the 9 rows' Salla and Zid cells, are read in the same pass. The rows architecture's decisions rest on go first ([`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv), through [`method/domain_impact.py`](../../../method/domain_impact.py)). The first part, 50 rows, is measured before the rest.
7. **The other platforms' "not held" cells, sampled first.** Today: Salla 1,059, Zid 1,312, BigCommerce 1,647 and WooCommerce 1,562. A seeded sample of 50 per platform, read as step 6 reads Shopify's, decides whether that platform needs a full pass. The founder sees the samples' rates before any full pass runs.
8. **The counts measured again,** after each row logged `held in another row` is decided against the row it names. Where Shopify's item is the same item, the two rows are one, merged, or two, its cell left not held where the meanings differ. Where it is a broader item (one permission gating what another platform gates action by action), both rows stand, and how Shopify's cell counts is designed and inspected before the counts: left not held, it under-counts Shopify (risk F2). Parts 2 to 6 logged 100 such rows, and from part 7 the run log says which case each is. Before the counts, the meanings are measured as the kinds were: a blind second reader judges `same` or `differ` on a seeded 50 of the rows two or more platforms hold, Cohen's kappa against 0.61, and below it the definitions are sharpened and the rows read again (risk F9, [`STATE.md`](../../../STATE.md)); and a seeded sample of the migrated rows reviewed by an agent that made none of them.

**Cost** ([`PLAN.md`](../../../PLAN.md#8-when-work-stops-and-comes-to-the-founder), section 8). Each estimate states its base. The rate a request on this work's agents, measured on 26 and 27 December, ran from about 130,000 tokens (a short re-check) to 296,000 (a long build).
- step 1's brief inspection, step 5's second reader (measured: 0.4 million over 5 requests), step 6's second reader of its "not held" verdicts and realizations, and step 8's review: at most 25, 10, 15 and 25 requests, about 7, 2, 4 and 7 million;
- steps 1 to 4: the coordinator's scripts and edits, a few million;
- step 6's first part, 50 rows: 3 to 8 million. Its bases disagree: the sample's own estimate of 1.5 to 2.5 million, never measured, and the 5.8 million [`STATE.md`](../../../STATE.md) recorded for it on 15 December, whose transcript isn't held here. The first part's measure sets the rest. At 50 rows for 3 to 8 million, the 811 come to about 50 to 130 million;
- step 7's samples: 200 rows, about 12 to 32 million at the same rate.

That is about 85 to 195 million before any full pass of step 7, which the samples decide.

**Measured since** (27 December, [`method/count_tokens.py`](../../../method/count_tokens.py)): step 6's first part, 10.0 million for 50 rows (200 thousand a row), its second reader 2.5 million; part 2, 11.8 million for 65 rows (182 thousand a row), its second reader 1.8 million. At 182 to 200 thousand a row, parts 3 to 9's 699 rows come to about 127 to 140 million and their seven second readers to 13 to 25, so step 6 comes to about 155 to 180 million against the 95 to 130 its re-planned route set; step 7's 200 rows come to about 36 to 40 million, past its 12 to 32.

**Step 6, measured** (27 December): 811 rows, 166.3 million in all with every second reader and the closing pass, within the 155 to 180 above. Parts 7 to 9 ran at 110 thousand a row and the closing pass at 169 thousand; at 110 to 170 thousand a row, step 7's 200 rows come to about 22 to 34 million before their second readers.

**The stop rule:** a step whose first part passes its estimate's top comes to the founder with its measure and a re-planned route before the rest runs.

**Done when:** no row carries a removed rule's effect; every key citing a superseded capture is re-cited or re-read; every Shopify "not held" cell is read through step 6a, with its line where it stays not held; the kinds' agreement is measured; the samples of step 7 are reported; [`method/check_domain.py`](../../../method/check_domain.py) passes; and the counts are measured again.

**What this removes or weakens:** the three rules' guard against one platform's shape becoming the default. **Its risks:** a row established while a holder's meaning is read only by role, which step 6 reads for the 9 rows; anything an app could do read as held, which the count rule above prevents; a need only another reference serves lost, which every platform's realization in its cell, "varies" naming no default, and the clean-room comparison ([`STATE.md`](../../../STATE.md), queue item 1c) guard.
