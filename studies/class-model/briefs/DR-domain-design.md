# The domain's records: their design, for the coordinator (12 December 2026)

**What this is.** The design of `PLAN.md`, Stage 4A, "The domain's records, before GM" (the founder, 12 December; `founder-decisions.tsv`). An agent that made none of it inspects it before anything runs (Stage 4A: "The brief is inspected before it runs"). Then a run brief, `DR-domain.md`, is written for the agents from it. Counts are from the files at this commit; each judgement is marked *a reading* or *an assumption*.

## 1. The design in one view

- **What is read.** The class's *how* for six hub records and three mechanisms:
  - its records' fields and relations;
  - their states and transitions;
  - the rules and bounds that hold on them;
  - the actors who act on them, with their authority.
- **From where.** The platforms' own schemas, event lists and permission lists, held in the evidence repositories, plus the statements the model already cites for the records' capabilities.
- **How.** Scripts extract what is held in a platform's own shape. Agents then align the platforms' items into the class's items, by evidence, and state the rules and actors the schemas don't.
- **Into what.** Rows of the class's model in `studies/class-model/domain/`, keyed to its capabilities and checked by script.
- **In what order.** Money, and the event and extension contract, come first: the founder's T6a (Decision 1) waits on them. The other records follow in section 5.
- **What it costs.** Measured on the first record before the rest runs (section 9).

## 2. What is held, per record and platform

A first count, by name in each repository's structures (*a reading*: step 0 replaces it with a script's matrix, section 4):

| Record or mechanism | Shopify | Salla | WooCommerce | Zid | BigCommerce |
| --- | --- | --- | --- | --- | --- |
| Money: payments, payouts, currency | admin schema (OrderTransaction, ShopifyPaymentsPayout, ShopifyPaymentsBalanceTransaction, MoneyV2, CurrencyCode); payments-apps schema | data schemas: Currencies, Payment Failed and Payment Info Entered events, Customer Wallet; no payout or transaction schema | REST: payment-gateways, refunds, data-currencies | none held | none held |
| Event and extension contract | admin-webhook-topics, cli-webhook-topics, functions schema, AppInstallation, WebhookSubscription | 37 webhook event models, app-webhook-deliveries (samples), App, AppFunctions models | REST: webhooks | dashboard-api-resources (calls only) | none held |
| The order, from checkout to return and refund | Order, LineItem, FulfillmentOrder, Fulfillment, Return, Refund, and their status enums | Order events (Completed, Updated, Refunded, Cancelled), Shipment, Invoice events | REST: orders, order-notes, order-refunds, refunds | none held | none held |
| Products and variants | Product, ProductVariant, SellingPlan | ProductVariant, Product events | REST: products, variations, attributes | none held | none held |
| Inventory and locations | InventoryItem, InventoryLevel, Location | Branch; no stock schema | stock fields on products | none held | none held |
| Customers | Customer, CustomerAccount schema | Customer, customer events | REST: customers | none held | none held |
| The store, its owner and staff | Shop, StaffMember, access scopes | Store, staff-permission-groups (192 permissions in 16 groups) | settings, system status | store-permissions | none held |
| The market-parameter mechanism | Market and its types | none as schema; S-02's statements | data-countries, data-continents | none held | none held |
| Configuration and plan limits | Shop settings types; plan | store plan, feature flags | setting-options, options | store-plan-policies, store-feature-flags, plans-offered | plan-comparison |

**What follows** (*a reading*):
- **Shopify and Salla** give two platforms for most records.
- **WooCommerce's release source** gives a third.
- **Zid and BigCommerce hold no data schema.** Where a record's shape can't meet the rule of two platforms, one of them Salla or Zid, the gap becomes a capture request (section 7), not a reason to read Shopify alone.

## 3. What a row holds

All files live in `studies/class-model/domain/`. Ids are `DR-<hub>-<n>` for records, and `F-`, `S-`, `R-` and `A-` with the record's id for its fields, states, rules and actors. Every row carries its evidence keys: the model's existing key forms, or a quote_check citation at its commit.

| File | One row is | Columns |
| --- | --- | --- |
| `records.tsv` | a record of the class | id, hub, record (the class's name), each platform's own name for it, the capabilities it serves (`cap_ids`), status, evidence |
| `fields.tsv` | a field or relation of a record | id, record, field, kind (value, relation, money, state), each platform's field, its type and its key, status, basis of the alignment |
| `states.tsv` | a state or a transition | id, record, state or `from → to`, trigger, each platform's own value, status, evidence |
| `rules.tsv` | a rule or a bound on a record | id, record, the rule in the platform's words where held, kind (invariant, policy, bound, exception), scope (general, or a market's), platforms, status, evidence |
| `actors.tsv` | an actor's action on a record | id, record, actor (buyer, merchant, staff, app, partner, platform, outside party), action, authority (the platform's permission or scope), platforms, evidence |
| `extract/<platform>.tsv` | what a script extracted | platform, source (type or schema), item, type, description, key. Mechanical only, never edited by hand |
| `depends.tsv` | a decision resting on a domain item | decision (a founder row, a register row, an architecture decision), domain id, how it rests on it |

**Status, one of five:**
- **established:** stated by the platforms that hold it, named;
- **varies:** the platforms state it differently. Each variant is kept with its scope, and none is the class's default;
- **inferred:** a reading from structure, such as a relation implied by a field's type, not stated in words;
- **disputed:** one platform's evidence conflicts with itself, or two readings of it stand;
- **open:** not held for any platform, or no platform can tell (law, a market's practice, Sharrwah's choice).

**Alignment.** Items of two platforms are joined only by what the platforms themselves state: the same key, a link, a declared meaning. Never by a similar name alone (observed-sh's practice; Q1's joins). The basis is written in the row, and a join on meaning is marked as a reading.

## 4. How each record is read

0. **Step 0, the matrix, by script.** For each record and platform: the structures held, with paths and commits, from each repository's `structures/REGISTER.tsv` and indexes. It replaces section 2's table, and it decides the capture requests.
1. **Extraction, by script** (`method/domain_extract.py`, to be built and tested on a fixture before use):
   - Shopify's GraphQL types and enums, through `method/schema_type.py`;
   - Salla's data schemas, from `docs-dataschemas/definitions`;
   - the webhook topics and event lists;
   - the permission and scope lists;
   - WooCommerce's REST item schemas, where the PHP gives them as literal arrays. The rest are listed for agents.

   Each row goes into `extract/<platform>.tsv` with its key.
2. **The model's own statements first, by agent.** For the record's capabilities, the cells' evidence rows already quote the rules, actors and states the platforms state (31,927 rows across the model). The agent reads those before any page.
3. **Alignment and statement, by agent.** The agent writes the class's items, aligns each platform's items to them, and states the rules, bounds and actors with their evidence. A bound is a quality (Stage 4A's qualities pass), so the record's qualities are read here.
4. **Gaps.** Where a record can't meet the rule of two platforms, one of them Salla or Zid where held, the agent names what would change the row. The coordinator turns that into a capture request.
5. **The check, by script** (`method/check_domain.py`, to be built):
   - ids and columns;
   - every key resolves, and every quote is found at its commit (`method/quote_check.py`);
   - every alignment states its basis;
   - "established" counts only the platforms the evidence names;
   - no open item exists only in prose.

## 5. The order

1. **Money:** payments, payouts and every amount's currency. Then **the event and extension contract**, including the payments apps' schema. Together these give T6a its evidence: the platforms' own payment services, merchant of record (CM-MKS-003), and how providers plug in.
2. **The order,** from checkout through fulfilment to return and refund.
3. **Products and variants;** then **inventory and locations.**
4. **Customers;** then **the store, its owner and staff.**
5. **The market-parameter mechanism.** S-02's rulings are its first part: its statements of "What the platforms do" land here, and its rulings stay in its register.
6. **Configuration and plan limits.**

The first record, money, is measured (section 9) before the rest run.

## 6. Traceability and the founder's view

- **`depends.tsv`** links each decision to the domain items it rests on. Its first rows are:
  - the founder's rows on Decision 1, for T6a;
  - S-01's and S-02's register rows;
  - the architecture plan's six first decisions, whose capability lists (`architecture/fitness-test.md`, appendix) map through `records.tsv`'s `cap_ids`.
- **`method/domain_impact.py`** (to be built): given a changed domain id or evidence key, it lists every decision that rests on it, directly or through a record. Its test: in a shadow copy, change one item's status, and the list must hold exactly the decisions `depends.tsv` gives.
- **The Knowledge Map's page** (`method/km_page.py`) gains three views from these files:
  - per area: its records, states, rules and actors, each with its status;
  - per decision: the domain items it addresses, what it binds and what it leaves open;
  - what is open: every item marked varies, disputed or open, with its trigger.

## 7. Capture requests

- **Zid:** its merchant API reference (records, fields and webhook events). Zid publishes one. It is not held: Zid's structures are its dashboard's routes, locales, API calls, permissions and plans.
- **BigCommerce:** its API reference (its OpenAPI documents).
- **Salla, where its data schemas hold no shape:** stock and inventory, payouts and settlements, returns. Its API reference pages first, through observed-sa's guides.

Each request is written only where the row it could change is named, by `handoffs/README.md`'s form, and the founder hands it on.

## 8. Risks of this design, and their controls

| Risk | Control |
| --- | --- |
| Shopify's shape becomes the class's (F2), because it is the deepest held | The rule of two platforms, one of them Salla or Zid where held; "varies" names no default; capture requests where the region isn't held |
| A script mis-extracts, and the error spreads into every record | The extractor is tested on a fixture before use; its rows are never edited by hand; the checker resolves every key |
| An agent joins items on similar names | Every alignment states its basis, a join on meaning is marked as a reading, and the independent review samples the alignments |
| Scope creeps past the founder's list | The nine records and mechanisms are fixed by the founder's decision; a record outside them needs the founder's go |
| What is open is lost in prose | Open is a status in a row; the checker fails an open item found only in prose; the page's open view lists them |
| The rows drift from the evidence | They live in the model and are checked by its checkers, at the same commits |

## 9. Cost factors, and the routes weighed (`PLAN.md`, section 8)

**Factors:**
- agent tokens (`method/count_tokens.py`);
- running time;
- the founder's attention: the veto list, and the page's open view;
- captures by the local agent (section 7);
- the rework a weaker result would cause: architecture building on a shape read from one platform, or a rule missed.

**Routes weighed** (*readings*):
- **Agents read pages, record by record.** This was the held pass's second-stage route, measured at about 660,000 tokens a row on Zid's first part (`method-report.md`). It is rejected where a schema is held: it reads by hand what a script extracts exactly.
- **Scripts alone.** They extract fields, enums, events and permissions, but they can't align across platforms or state rules the schemas don't carry. Not enough on its own.
- **Scripts first, then agents.** Scripts extract, and agents align, rule and state, reading the model's own statements before pages. Chosen.

**The measure.** On the first record (money), count:
- the tokens per record;
- the share of rows a script wrote;
- the agent tokens per aligned item;
- the running time.

The estimate for the rest is made from that measure, an assumption until then. If the measure shows that a cheaper route gives the same result, it is taken. If a cheaper route gives a weaker result, it goes to the founder with both (section 8 of the plan).

## 10. Rulings this design makes, listed for the founder's veto

1. The five statuses, and "varies" naming no default.
2. Money and the event and extension contract run first, because T6a waits on them.
3. Rows live in the class's model (`studies/class-model/domain/`), not in a separate document.
4. A subject's statements of what the platforms do land on these rows; its register keeps Sharrwah's rulings.

## 11. Open questions, each with a proposed answer

- **Which Shopify API version?** *Proposed:* `2026-10`, the version held at the work's pins, with later versions read only where a record changed between them (observed-sh holds `2027-01` and `unstable`).
- **WooCommerce's schemas given in PHP that isn't literal.** *Proposed:* listed by the script, read by the agent from the release source, and cited by file and line in the release the path pins by checksum.
- **Salla's data schemas that describe events, not records** (many of the 409 are event payloads). *Proposed:* an event's payload is evidence for the record it carries, aligned like any other.
