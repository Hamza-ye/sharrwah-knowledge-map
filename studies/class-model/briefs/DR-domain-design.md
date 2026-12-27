# The domain's records: their design, for the coordinator (12 December 2026, revised after inspection; changed on 27 December, section 15)

**What this is.** The design of `PLAN.md`, Stage 4A, "The domain's records, before GM" (the founder, 12 December; `founder-decisions.tsv`).
- **Inspected before anything runs.** It was inspected (`studies/class-model/inspection-DR.md`, 18 findings). This version takes every finding. Section 14 says where each one went.
- **Run brief:** `DR-domain.md`, for the agents, is written from this design.
- **Marks:** counts are from the files at this commit; each judgement is marked *a reading* or *an assumption*.
- **Changed on 27 December** (`STATE.md`'s queue, item 1): each cell records how the platform realizes the item, three rules with no measure behind them are removed, and an absence is written only after the platform's own organization is read. Section 15 gives the measures and the migration. *Proposed until its inspection and migration:* the method in force is this text as of 26 December.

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
- **Into what.** Rows of the class's model in `studies/class-model/domain/`, one part file per record, merged and checked by script (section 3).
- **In what order.** Money first, with the money-bearing parts of the order, the owner and the market, and the event and extension contract. Together these answer the founder's T6a (Decision 1). Then the rest (section 5).
- **Done when.** Each record passes `method/check_domain.py`; E3 and E4 of the fitness test are recomputed for every decision whose list meets it; and Q3's rows on its capabilities are scored again (section 10).

## 2. What is held, and where step 0 looks

The design's first table missed held shapes, most of them for money (`inspection-DR.md`, DR-1, appendix A). This is the corrected view. **Step 0** re-derives it by script, one level down in each repository, and replaces it:
- each repository's guides first;
- then its register or catalogue;
- then the items inside it.

The record each item serves is an agent's assignment: a reading, reviewed, never a match on names.

| Platform | Its reference for records | Its instances | Other |
| --- | --- | --- | --- |
| Shopify | `admin-graphql-schema/2026-10` (the capture of 30 September, which the model cites 79 times); `payments-apps-graphql-schema/2026-10` (PaymentSession, CaptureSession and their states); `customer-account-graphql-schema`; `functions-graphql-schema` | admin-webhook-topics and cli-webhook-topics; sample payloads; 754 webhook deliveries of the order journey (of 762 requests received), 58 more in a second folder, and 230 triggered from the CLI; run answers and `derived/` operation catalogues | the access scopes, held only as the scope picker's page (`dev-dashboard-scopes`, 174 names); `admin-assignable-permissions` (124), `admin-role-permissions` (768), `admin-permission-tree` (143); `business-entity-types` (237); `plan-feature-set`; `shop-request-details` |
| Salla | `docs-operations`: 285 OpenAPI documents of the Merchant API (Order with 40 properties; OrderStatus; ProductDetails with 56; Transaction; Settlement; inventory quantities, audit and branch allocation; countries). `docs-dataschemas` (409 definitions, mixing the theme engine and App Functions) is a cross-check only | `index/rest-endpoints.tsv`; the store-wallet answers (balance, a payout schedule with a 100 SAR threshold, withdrawal blocked until the store is documented); `/admin/v2/inventory` answers; app-webhook-deliveries | `staff-permission-groups` (201 permissions in 16 groups); `kyc-schema`; `settings-center` (Markets); `dashboard-countries`; the event lists `portal-webhook-events` (79), `dashboard-webhook-events` (63) and `docs-event-lists` (37 lists) |
| Zid | its API reference, held in this repository's `evidence/product-class/runs/`: 53 OpenAPI operations across 4 runs (78 docs.zid.sa pages): orders, returns, locations, webhooks, payments | its runs' answers: orders, statuses, ZidPay transactions and deposits, customers, locations, kyc, moderators | `store-permissions`; `store-plan-policies`; `store-feature-flags`; `plans-offered`; its webhooks page |
| WooCommerce | the release 11.2.1 source: the Version3 REST controllers (24 of 53 define `get_item_schema`, 6 from `parent::`), the literal functions their enums call (`wc_get_order_statuses`), and the literal SQL | the test store's answers | WooPayments' code (held inside an archive, 1,681 members); the webhook topic-to-hook map; capabilities; 6 database dumps (53 tables each, and `options.tsv`); `payments-providers`, `woopayments-onboarding`, `woopayments-onboarding-fields`, `woopayments-supported-countries`; its REST API documentation page |
| BigCommerce | no schema; 76 API reference pages held as Markdown in this repository's runs, some stating the endpoint, OAuth scopes and fields | its runs' localization and payments answers (`/payments/profiles`, `/admin/payments/providers`, currencies) | `payment-gateways`; `localization-countries`; `plan-comparison`; `settings-list`; `standard-formats`; `tax-services`; `channel-catalog`; `contracting-entities` |

**The rule for surfaces:**
- **Where fields come from.** A record's fields come from its platform's admin or merchant API reference.
- **What the other surfaces evidence:** the theme engine, App Functions, the storefront, an instance, or a delivery. Each is evidence for an event, or for a view of the record.
- **An instance is not a list.** Absence from an answer is not absence from the platform.

## 3. What a row holds

**Where rows live.** All files are in `studies/class-model/domain/`.
- Each record is written as a part folder, `parts/<record>/`, by its agents.
- `method/domain_merge.py` merges the parts into the files below, as `class_merge.py` does for the extent. That way up to four agents at once never write one file.
- **Ids,** apart from the subjects' and statements' prefixes, with one part folder per record (`parts/<record id>/`). The hubs are PAY (money), ORD (the order), CAT (products and variants), INV (inventory and locations), CUS (customers), STO (the store, its owner and staff), EXT (the event and extension contract), MKS (the market-parameter mechanism) and CFG (configuration and plan limits):
  - `DR-<hub>-<n>` for a record;
  - `DRF-`, `DRS-`, `DRE-`, `DRX-`, `DRT-`, `DRR-` and `DRA-` for its fields, states, events, extension points, settings, rules and actors.

| File | One row is | Its own columns |
| --- | --- | --- |
| `records.tsv` | a record of the class | hub, record, its root types per platform (an agent's reading, reviewed), `cap_ids` |
| `fields.tsv` | a field or relation | record, field, kind (value, relation, money, state), `shape` |
| `states.tsv` | a state or a transition | record, state or `from → to`, `fired_by` |
| `events.tsv` | an event | record, the transition it reports, each platform's topic, its delivery terms |
| `extensions.tsv` | an extension point | what it reads or changes, its authority |
| `settings.tsv` | a setting | record, its scope (store, market, plan), its plan gate |
| `rules.tsv` | a rule or a bound of the class's own | record, the rule in the platform's words, kind (invariant, policy, bound, exception) |
| `actors.tsv` | an actor's action | record, actor (buyer, merchant, staff, app, partner, platform, outside party), action, authority |
| `references.tsv` | a reference's place on the founder's four axes | reference, axis, value, evidence, status. A lens the founder can revise at any time (the founder, 12 December) |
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
- `vp_id` and `binding_time`, where a subject's variation point lands on it (Stage 4A; `architecture/plan.md`, "binding time");
- `status`, `closes_by` and `settled_when`;
- the evidence keys.

**The row's status is computed by script from its cells, basis and meanings** (`method/domain_merge.py`). The rule below was settled on 12 December where the first version left cases undecided. These are the coordinator's rulings, listed for the founder's veto:
- **held:** a platform holds an item when its cell is anything other than "not held". Being seen in an instance, or observed in a delivery or a run, counts, as stated does. Meaning still comes only from the basis;
- **`meanings`** is the agent's reading wherever two or more platforms hold the item: `same`, `differ` or `conflict`. It is a column of every row, beside `basis`. With two or more holders and no basis, the check fails.

In this order, the first that applies:
- **disputed:** `meanings` is `conflict`. The evidence conflicts, between references or within one;
- **varies:** `meanings` is `differ`, or presence differs: at least one platform holds the item and at least one is absent from a complete list at its commit. A Salla or Zid absence falls here. Each meaning is kept with its scope, and none is the class's default;
- **inferred:** every group of the basis is `role`, a reading. It can't be established;
- **established:** one group of the basis, of standard, link or declared meaning, names two or more of the platforms that hold the item within their role for the row's hub or record (`domain/roles.tsv`: the founder's decisions of 12 and 14 December; a holder outside its role keeps its cell but isn't counted), and `meanings` is `same`. Holders in other groups count as holding, and the basis lists them. Differences of shape go in `shape`, not in the status. On a `declared meaning` group, each of its holders' evidence items must carry its own description: its extract row's, its source's, or, for an item cited by a statement's `cite_key`, the item itself, a verbatim phrase of the platform's statement. An item seen in an instance or a delivery has none: it may stand beside a holder's described item, and counts for nothing toward the join; a holder held only in instances goes in a group of its own (`DR-domain.md`; the coordinator's ruling of 14 December, on tool fix 3). This is checked by script;
- **absent:** no platform holds the item, and at least one is absent from a complete list at its commit. It is known, so it needs no `closes_by`;
- **open:** none of the above: not held enough to say. `closes_by` names what would close it: a capture, law (the founder's, with a lawyer), or a market's practice. A product's own choice never closes a domain row: the domain holds nothing of any product's choices (section 6), so a decision that rests on an open row is traced from the decision side (inspection-DRC.md, DRC-15).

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
2. **Extraction, by script** (`method/domain_extract.py`), surface by surface:
   - **Shopify:** from the type's row in `items.jsonl` at the registry's default folder, and from `method/schema_type.py` for full descriptions;
   - **Salla:** `docs-operations`' components and scopes, with `docs-dataschemas` as a cross-check;
   - **Zid:** its held OpenAPI pages, with the same code;
   - **instances and deliveries:** the JSON path, the type as seen, an example, and the file and pointer;
   - **WooCommerce:** the literal functions the schemas' enums call, the status list, the literal SQL, the capabilities, and the topic-to-hook map.

   Checks on extraction:
   - its counts equal the sources' own (Shopify's `meta.json` types, `docs-operations`' 285, `definitions`' 409);
   - the extractor is tested on a fixture before use;
   - the difference between `2026-10` and observed-sh's default is read by script, so that a later version is read only where a record changed.
3. **The record's extent.** The agent names the record's root types (a reading, reviewed). The script reaches one hop from them, with connections and payload wrappers unwrapped. Deeper types come in only through a field of kind relation, money or state. The agent sets `cap_ids` from the statements that name the record's own identifiers exactly (types, topics, scopes, paths), and the review checks them.
4. **The model's own statements, by agent,** selected by `method/domain_statements.py` (settled on 12 December, after its first run matched mostly ordinary words). It takes:
   - the evidence rows whose statements name the record's identifiers exactly, where an identifier that is also an ordinary word (Order, Market, Payment…) matches only in code form;
   - for Salla and Zid, every evidence row of the record's capabilities. They are the regional witnesses, their identifiers rarely appear in statements, and the rule of two needs them;
   - for BigCommerce and WooCommerce, every evidence row of the part's capabilities, and for Shopify every concern-map and landed-subject statement of them (rule (b′), `all platforms (b')`: the founder's go of 13 December, after money's review found the first two rules took none of BigCommerce's statements). Shopify's held-pass entries stay selected by identifier: its schema is read instead, and PAY alone holds 3,528 of them.
   - The rest are counted as misses, per platform and capability.
5. **Alignment and statement, by agent.** The agent aligns the fields of kind relation, money or state, and any value field a rule, state, event or actor row names. The rest stay in `extract/` with their keys, counted. The agent then states the rules, bounds, events, extension points, settings and actors, each with its evidence.
   - **Qualities.** A record's qualities are read here: commitments, bounds, attestations, how its data is kept.
   - **Where they land** (ruled on 12 December, the coordinator's, for veto: `inspection-DRB.md`, DRB-6). They are written in each record's `qualities.tsv`, merged into `domain/qualities.tsv`, and landed in the qualities pass's files with the record's id, so a quality has one home. `rules.tsv` keeps only the class's own bounds.
6. **Omissions, by script, for the coordinator.** Two lists of candidate omissions:
   - the extracted items that serve no capability;
   - the cells of the record's areas that hold nothing where an extract holds an item.

   This is the omission control the plan moved here (Stage 4A).
6a. **Before a cell reads "not held": the platform's own organization, then its own words** (section 15, "How a counterpart is reached"). The agent reads where the platform places the topic: for Shopify, the help center's manual tree under it (`method/sh_access.py tree`) and the schema type it names (`method/schema_type.py`); for the others, their reference's own navigation. Then it looks the item up in the words the platform uses there (`method/sh_access.py lookup` for Shopify). A miss of a lookup in the domain's words is not an absence. Absent stays what a complete list shows.
7. **The check, by script** (`method/check_domain.py`):
   - **Keys resolve by structure,** not by searching the whole source:
     - Shopify: in observed-sh's own citation form (`PLAN.md`, section 6, Evidence: the row's `at`, `--in` the field or value, and its sha256), checked by observed-sh's `capture/check.py --cite`;
     - Salla's and Zid's OpenAPI: path, method, component and property;
     - answers: file and JSON pointer.
   - **Descriptions** are then quote-checked by `method/quote_check.py` in `--batch`.
   - **Its test set includes a case that must fail:** a payout field quoted under type `Order`, which `quote_check.py` alone passes (DR-6).
   - **It also checks** ids and columns, the bases (only the closed list), the computed status, and that no open item exists only in prose.

## 5. The order

1. **Money, with the money-bearing parts of the order, the owner and the market, and the event and extension contract.** This is the evidence T6a needs:
   - on Shopify: the payments, payouts and balance records; the Order's money and merchant-of-record fields (`merchantOfRecordApp`); `BusinessEntity`, which payouts go to; what markets state about payments, if anything (Shopify's `Market` holds no payment field in `2026-10`: `inspection-DRB.md`, DRB-10); and the payments apps' records and their states;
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
- **The trace file is `architecture/depends.tsv`,** outside the domain's folder. It is written by the coordinator from the decision side, never by the agents who read the platforms.
- **Its keys** (no file is reworded):
  - a founder row: its date and question, checked unique, so the founder's words stay untouched;
  - a register row: its id;
  - the architecture plan's six first decisions and its section 7 rulings: ids given in `architecture/plan.md`, a draft until GM.
- **Each row** links a decision to the domain items it rests on. `rests_as` says how: it binds, leaves open, assumes, or reads.

**Checks,** run from the decision side:
- **Completeness:** every architecture decision has a row, or a stated "none".
- **A newer capture:** for each cited folder, read observed-sh's `index/structures.tsv`, where `default` says "no: <newer folder>", and the other repositories' equivalents. List the domain rows that cite a superseded folder, and feed their keys to the impact check. Built for observed-sh as `method/sh_access.py newer` (27 December): it finds each cited item in the newer folder by what Shopify states about it, never by position, with one outcome each (same, moved, changed, not there, unjudged).
- **The impact check** (`method/domain_impact.py`) takes a changed domain id or evidence key, and lists every decision in `architecture/depends.tsv` that rests on it. Two tests:
  - in a shadow copy, change one item's status, and the list must be exactly the dependents;
  - remove one row, and the completeness check must fail.

## 7. The founder's view

The Knowledge Map's page (`method/km_page.py`) gains two views of the domain, generated from these files:
- **per record:** its fields, states, events, rules and actors, each with its status and its platforms' cells;
- **what is open:** every row marked varies, disputed or open, with its `closes_by` and `settled_when`. Differences of shape aren't in it, so it shows only what is open in meaning (risk 9).

The domain's views show no decision. A view of Sharrwah's decisions, with the domain items each rests on, belongs with the decisions, generated from `architecture/depends.tsv`, outside the domain's views.

**The veto list at GM** (the founder, 12 December): `method/veto_list.py` (to be built) writes it from `architecture/depends.tsv`. It takes every ruling whose `rests_as` is `binds` on a domain item, with what it rests on, what it binds and leaves open, why, its risk and its alternative. Nothing else is listed. Every other ruling stays in the files, open to veto.

## 8. Capture requests

Each is written only after step 0, only where it names the rows it could change, by `handoffs/README.md`'s form. The founder hands it on.
- **Salla:** none. Its Merchant API reference and its store-wallet answers are held.
- **Zid:** narrowed to what neither its 70 held pages nor its answers hold. Named after step 0.
- **BigCommerce:** its API reference, for the rows it could change. That BigCommerce publishes one as OpenAPI documents is *an assumption*, to be checked before the request goes.
- **WooCommerce:** the resolved REST schemas, saved from the test store the local agent already runs. A held answer shows WordPress returning a route's schema (`wp/v2/settings`, run `20261029T020454Z-store-setup-en`), so the route exists. The request is written only for the money rows the literal functions can't settle.

## 9. Cost (`PLAN.md`, section 8)

**Factors:**
- agent tokens (`method/count_tokens.py`);
- running time;
- the founder's attention: the veto list, and the page's open view;
- captures by the local agent;
- the rework a weaker result would cause.

**Routes weighed** (*readings*):

| Route | Cost | Result |
| --- | --- | --- |
| Agents read pages, record by record (the second stage's route) | about 660,000 tokens a row on Zid's first part (`method-report.md`) | no better than a script's where a reference is held; rejected there |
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

**What governs it** (`PLAN.md`, section 8; the founder, 12 December): money's measured cost goes to the founder before the rest runs if it passes this estimate's top, with a re-planned route. Nothing is added or widened without the founder's go, and a cheaper route that gives a weaker result goes to the founder with both.

**The measure on money reports:**
- tokens;
- the share of rows written by script;
- the agent tokens per aligned item;
- the running time;
- the done-when measures of section 10, so that "the same result" is measured, not asserted.

## 10. Done when

A record, or a mechanism, is done when:
- `method/check_domain.py` passes;
- E3 and E4 of the fitness test are recomputed for each decision whose capability list meets it;
- Q3's rows on its capabilities are scored again: how many its records now answer with their *how* and evidence (`reports/domain-foundation.md`, section 8).

## 11. Risks and their controls

| Risk | Control |
| --- | --- |
| The comparison under-reads Shopify (F2, measured: 41 of 50 sampled "not held" cells have a Shopify counterpart) | Each cell records how the platform realizes the item; an absence only after the platform's own organization and words are read (step 6a); matching on declared meaning, never names |
| A need only one reference serves is lost | Every platform's realization is kept in its cell; "varies" names no default; the clean-room comparison (`STATE.md`, queue item 1c) |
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
6. The founder's four axes are held in `references.tsv` as a lens the founder can revise. *Decided by the founder, 12 December:* the platforms witness by role on these axes, and what Shopify and Salla share stays the class's (`founder-decisions.tsv`). On how a platform runs stores, the platform-operated references are the witnesses. On commerce concepts, all five are. Rows name the platforms behind each item, and no count decides.
7. *27 December:* each cell records how a platform realizes an item it holds another way, on the closed list of section 15.
8. *27 December:* the status no longer requires Salla or Zid in the establishing group. The naming rule that read them beside Shopify, and the count of items Shopify alone holds, are removed (section 15).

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
| DR-10, events, extensions, settings | `events.tsv`, `extensions.tsv`, `settings.tsv` |
| DR-11, variation points | `vp_id`, `binding_time`; market scope a column |
| DR-12, which "2026-10" | Section 13; step 2 reads the difference |
| DR-13, cost | Section 9: estimate, routes with cost and result, what it counts against, the trigger |
| DR-14, done when | Section 10 |
| DR-15, controls and missing risks | Section 11 |
| DR-16, counts | Section 2: 201 permissions; the event-model count dropped; the claims about Zid and BigCommerce marked |
| DR-17, no `REGISTER.tsv` in observed-sh | Step 0 reads each repository's own guides and catalogues, whatever they are named |
| DR-18, id prefixes | The `DR`-prefixed ids of section 3 |

## 15. The change of 27 December: realization, and three rules removed

**Why** (`STATE.md`, risk F2). Three rules were added on 31 October to keep Shopify's shape from becoming the class's. No measure stood behind them. The measure taken since points the other way.
- **The comparison under-reads Shopify.** In a sample of 50 of the 813 rows where Shopify was "not held" while another platform held the item, 41 have a Shopify counterpart: 82%, between 69% and 90% (`domain/review/shopify-not-held-sample.md`). 12 were held directly and missed, and 29 were held another way. 8 of the 12 direct misses were in the help center only.
- **Words are the cause.** A lookup in the domain's words finds the expected Shopify item in the first 10 results for 3 of 27 development rows and 2 of 20 held-out rows. In Shopify's own words, 16 of the 18 held-out misses rank in the first 20 (`inspection-access.md`).
- **The rules' own effect.** The status guard holds 9 of 1,960 rows at open that would otherwise be established: DRF-CAT-24, DRF-CAT-30, DRF-ORD-33, DRF-ORD-73, DRF-ORD-74, DRF-ORD-76, DRF-ORD-551, DRF-ORD-554, DRA-STO-104. The naming rule and the count measure nothing about the class.
- `PLAN.md`, section 9: a method rule that changes where agents look, what counts as held, or how an item is named rests on a measure on this work's evidence. These three have none, so they go. The realization column and step 6a rest on the measures above.

**How realized.** Svahnberg, van Gurp & Bosch (2005) classify how a product line realizes a variation; schema matching names the matches that are not one element to one element (Rahm & Bernstein 2001). The kinds below are those the sample's 29 "held another way" rows show (`shopify-not-held-sample.tsv`, column `shopify_way`; *the coordinator's reading of that column*). The list is closed. An agent that meets a case none fits reports it, and the coordinator adds it to this list with the case.

| Kind | What it means | Examples in the sample |
| --- | --- | --- |
| `another field` | another field or relation of the same record holds it | DRF-ORD-102 (`Order.taxLines`), DRR-PAY-54 (`MoneyBag`) |
| `another record` | a different record holds it | DRA-STO-36 (`FulfillmentEvent`), DRE-CFG-1 (`Shop`), DRF-STO-7, DRT-MKS-16, DRR-ORD-506 |
| `derived` | computed from other items, not stored | DRE-EXT-26, DRF-ORD-105, DRF-ORD-106, DRF-CUS-3, DRS-MKT-9 |
| `a setting` | a store or market setting | DRR-ORD-31, DRA-PAY-11 |
| `a template` | an editable template | DRT-ORD-504 |
| `a plan` | a plan, or a plan's state | DRF-INV-17, DRS-CFG-4 |
| `an app` | an app, the platform's own or a partner's, through the extension contract; the value names it | DRX-CHN-2, DRF-CHN-19, DRR-ORD-16, DRF-INV-8, DRT-INV-5, DRA-EXT-20, DRA-STO-125 |
| `an outside party` | a service outside the platform it hands to | DRA-STO-3 |
| `another bound` | a different limit | DRR-CAT-36 |
| `another status axis` | a separate set of states | DRS-ORD-11, DRS-ORD-14 |
| `stated only` | stated in the platform's help, with no field | DRS-PAY-27 |

- **Realization doesn't decide the status.** The status is computed as before, from cells, basis and meanings. A realization through `an app` or `an outside party` is aligned by `role`, unless the platform's own pages declare the item's meaning.
- **It feeds the variability readings:** how each platform serves an item is counted there as a measure (`STATE.md`, queue item 1).

**How a counterpart is reached** (step 6a). It runs Shopify's organization first, then Shopify's words, because the measure above shows that the domain's words miss and Shopify's find. observed-sh is read through its own guides and registry (`studies/class-model/access/reading-guide.md`).

**The migration.** No row stays under the rules removed (`PLAN.md`, section 9). In order:
1. **The status rule, by script.** `establishing_group` loses its Salla-or-Zid clause, in `method/domain_merge.py` and `method/check_domain.py`, with a test that must fail if the clause comes back. The statuses are recomputed. Measured: 9 rows move from open to established.
2. **Newer captures, by script.** Of the 1,103 keys in 759 rows that cite a superseded folder, the 947 holding the same value and the 48 that moved are re-cited at the newer folder (`access/newer-captures.tsv`, `newer_key`). The 108 that changed, in 95 rows, are re-read in step 4.
3. **This repository's own captures, by script first.** 777 rows cite 19 runs in `evidence/product-class/runs/`. Where observed-sh, observed-sa or other-product-class holds the same bytes, by sha256, the key is re-cited there. The rest are listed and stay cited here. The count found is measured before any agent reads.
4. **Shopify's "not held" cells, by agents.** 811 cells by today's merge, read through step 6a, each written held (with how realized), absent from a complete list, or not held with what was read. The 95 rows with a changed newer capture are read in the same pass. The rows that architecture's decisions rest on go first (`architecture/depends.tsv`, through `method/domain_impact.py`), so that GM's counts move earliest.
5. **The other platforms' "not held" cells, sampled first.** Today: Salla 1,059, Zid 1,312, BigCommerce 1,647 and WooCommerce 1,562. A seeded sample of 50 per platform, read as step 4 reads Shopify's, decides whether a full pass is needed for that platform. The founder sees the samples' rates before any full pass runs.
6. **The brief, the template and the checker change together** (`DR-domain.md`: its status, naming and reporting lines; the cell's third part in `method/domain_merge.py`'s parser and in `method/check_domain.py`). The brief is inspected before step 4 runs (`PLAN.md`, section 3).
7. **The counts measured again,** and a seeded sample of the migrated rows reviewed by an agent that made none of them.

**Cost** (`PLAN.md`, section 8; estimated as requests times the measured cost of a request, about 280,000 tokens on the access layer's rounds, or from a measured rate a row):
- this design's inspection: at most 25 requests, about 7 million;
- steps 1 to 3: the coordinator's scripts, a few million;
- step 6's brief inspection: at most 25 requests, about 7 million;
- step 4: the sample read 50 rows for 5.8 million, about 116,000 a row, without the access layer, so 811 cells come to about 94 million at that rate. Its first part, 50 rows, is measured before the rest runs. If that part passes this estimate, it comes to the founder with a re-planned route;
- step 5's samples: 200 rows, about 23 million at the same rate;
- step 7's review: at most 25 requests, about 7 million.

That is about 140 million before any full pass of step 5, which the samples decide.

**Done when:** no row carries the removed clause's effect; every key citing a superseded folder is re-cited or re-read; every Shopify "not held" cell is read through step 6a; the samples of step 5 are reported; `method/check_domain.py` passes; and the counts are measured again.

**What this removes or weakens:** the three rules' guard against one platform's shape becoming the default. **Its risk:** a need only another reference serves is lost. **Where that risk goes:** to every platform's realization kept in its cell, to "varies" naming no default, and to the clean-room comparison (`STATE.md`, queue item 1c).
