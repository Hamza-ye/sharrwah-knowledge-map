# Inspection of the coordinator's edits to the brief and the eight run sheets (13 December 2026)

**What was read**, at [`e7e90582`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/e7e905823121be56e2e18b1ad70f0e245b6559ea) (HEAD of `capability-map`), with nothing uncommitted under [`studies/class-model/briefs/`](briefs):
- [`inspection-DRC.md`](inspection-DRC.md), whose findings the edits were meant to take;
- `git diff 642b987b HEAD` of [`briefs/DR-domain.md`](briefs/DR-domain.md), [`DR-domain-design.md`](briefs/DR-domain-design.md) and `DR-run-{ord,cat,inv,cus,sto,mks,cfg,ext}.md`, then each of those files whole at HEAD;
- [`domain/parts/_template/EXAMPLE.md`](domain/parts/_template/EXAMPLE.md);
- each part's `select/<sel>.tsv` (headers and `named_in` prefixes), `<sel>-parts.tsv` and `<sel>-<part>-statements.tsv`;
- money's merged rows, `domain/*.tsv`, only to check the ids the sheets name;
- **beyond the list**, to settle two points: the header and `bound`/`ruling` columns of [`select/complete-lists.tsv`](domain/select/complete-lists.tsv) (the brief, line 61, sends agents there), and the `git log` of money's part folders and [`review/`](domain/review) (DRC-17).

**What was run.** All with `python3 -I`, nothing written in the repository:
- `method/domain_extract.py --show <sel> --part-name <part>` for all nine parts, into `/tmp/claude-0/s/175695490003/scratchpad/drd/`. Every run exited 0, with no `not read` line.
- Counts of the statements files by `selected_by`, platform and empty `cite_key`.
- Searches of the ORD-A and ORD-B extracts and statements for cash on delivery.

**Marks.** Counts and ids are facts from those files and runs. Each judgement is marked *a reading*.

## Findings

| Id | Severity | In one line |
| --- | --- | --- |
| DRD-1 | blocking | CFG's "a plan's price and type are DR-PAY-4's (DRF-PAY-43, 45, 46)": those rows are an app's charges, not the store's plan. The plan's price is left to no one, and an agent is invited to pair an app's plan with the store's plan |
| DRD-2 | blocking | Cash on delivery: money already wrote it on DR-ORD-1 (DRF-ORD-7, DRT-ORD-1, and DRT-PAY-7 on PAY), and the sheet names none of these. Q7's "amount to collect" invites a second reading of the item DRF-ORD-7 already holds |
| DRD-3 | blocking | The permission rule can't be served. Staff permission lists are only in STO's extract, but the rule has the owning parts write them, and STO is told not to list them. "Who may" questions in four sheets have no source |
| DRD-4 | should | MKS names DRT-PAY-1 among the currency settings. It is the refund-status setting |
| DRD-5 | should | STO's list of "staff permissions on money" holds two rows that aren't permissions (DRA-PAY-2, half of DRA-ORD-1) and leaves out three that are (DRA-PAY-5, DRA-PAY-12, DRA-PAY-16) |
| DRD-6 | should | EXT says "Staff permissions are DR-STO-4's", against the brief's rule and STO's own line |
| DRD-7 | should | Q7's split by part leaves cash-on-delivery items on DR-ORD-8, DR-ORD-9 and Zid's plan policies outside both parts, or in two parts at once |
| DRD-8 | should | [`ord-parts.tsv`](domain/select/ord-parts.tsv) gives CM-RET-004 to ORD-B, but writes it on DR-ORD-1, which is ORD-A's |
| DRD-9 | should | Zid's profile answer: "`user` is DR-STO-3's" takes in `user.store` (the store) and `user.roles`. "Shop's … owner" is given to DR-STO-2 while the owner is DR-STO-3 |
| DRD-10 | should | DR-STO-1 still reads "the store's owner and business entity", with CM-ACC-001 (DRC-17 left) |
| DRD-11 | should | Rule (b′) is applied, but the design still says "and nothing else", the brief never defines (b′), and the Measures label doesn't match the `selected_by` value |
| DRD-12 | should | Complete lists: unruled additions can still be cited for absence. The brief's bound examples aren't the column's values, and nothing says a `one store` list can't support absence |
| DRD-13 | should | Invitations to guess: states, moves, `fired_by`, authority, "who may", relation and cardinality questions with no "not stated" fallback (13 items) |
| DRD-14 | should | "Or that an earlier run already wrote" doesn't say where an agent looks |
| DRD-15 | note | The brief says the merge refuses any item written twice; DRC-3's evidence says it catches only the same key in the same file |
| DRD-16 | note | "As corrected by [`review/money.tsv`](domain/review/money.tsv)" reads as an instruction. The corrections were applied, and they are recorded in [`review/money-corrections.tsv`](domain/review/money-corrections.tsv) |
| DRD-17 | note | `must_use_markets_pricing` is given to "MKS's" with no record. DR-CFG-1 is not marked a grouping, and no file says why |
| DRD-18 | note | The stop rule differs from DRC-16's. The design's estimate unit ("each later record") still differs from the sheets' (each part) |

---

## 1. DRC-1 to DRC-21: taken as meant?

| DRC | Verdict | Where |
| --- | --- | --- |
| 1 record ids in selections | **taken** | Each selection's header now names the sheet's records and says they govern (`ord.tsv:1-5`, `cat.tsv:1-3` …). Every `named_in` prefix is a record the sheet gives that part (tallied over all eight selections). `-parts.tsv` `why` cells use the new ids |
| 2 ORD id collision | **taken** | [`DR-run-ord.md:14`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ord.md?plain=1#L14), [`DR-domain.md:22`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L22) |
| 3 money's rows named | **partly, with errors** | `DR-run-ord.md:18,21`; `cat:15`; `cus:14`; `sto:15-16`; `ext:9`; `mks:16`; `cfg:15`. Three of the named sets are wrong or incomplete (DRD-1, DRD-4, DRD-5); DRC-3's own proposed text carried the CFG and MKS errors |
| 4 one item, one part | **taken** | [`DR-domain.md:31`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L31); `sto:13-14`, `cfg:14,16`, `ext:14`, `cat:16`, `inv:16`, `mks:17`. Measured: shared extract items STO–CFG are now 83 (they were 5,241), and Zid's profile answer is split by subtree (`user.store.subscription`: 647 rows in CFG, 3 in STO). The brief overstates what the merge refuses (DRD-15) |
| 5 statements files | **partly** | All nine exist. Their counts are in each sheet's Measures, and every platform has statements (BigCommerce 21 to 63 per part). Not taken: the sentence saying which rules made them, and the design's step 4 (DRD-11) |
| 6 "one part of three" | **taken** | [`DR-domain.md:3`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L3) |
| 7 groupings | **taken, but one record left** | Marked: ORD-3, ORD-5, ORD-8 (with DRC-7's sentence), ORD-9, ORD-10, CAT-3, CAT-4, INV-3, CUS-2, MKS-2, EXT-4, CFG-3; the definition is at [`DR-domain.md:15`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L15). DR-CFG-1, on DRC-7's list, is unmarked, and no file says why (DRD-17) |
| 8 vocabulary, presuming questions | **taken** | The caveat is moved to the brief ([`DR-domain.md:16`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L16)) instead of every sheet. All six question rewrites are verbatim (`cat:22`, `mks:11`, `mks:23`, `cus:20`, `sto:21`, `inv:20`). The record names are kept under the caveat |
| 9 MKS scope | **taken** | [`DR-run-mks.md:11`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-mks.md?plain=1#L11); [`mks.tsv`](domain/select/mks.tsv) header |
| 10 CFG scope | **taken** | [`DR-run-cfg.md:20`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-cfg.md?plain=1#L20) |
| 11 sign-in settings | **taken** | [`DR-run-cus.md:13`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-cus.md?plain=1#L13), [`DR-run-cfg.md:16`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-cfg.md?plain=1#L16), [`cus-parts.tsv`](domain/select/cus-parts.tsv) CM-CUS-012 |
| 12 capability lists | **taken, one new problem** | Each row is ruled in `-parts.tsv` ("the coordinator's ruling of 13 December"). CM-RET-004 went to ORD-B but onto ORD-A's record (DRD-8) |
| 13 channel, discounts, taxes | **taken** | [`DR-run-ord.md:19`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ord.md?plain=1#L19); [`DR-domain.md:30`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L30); `cat:17`, `mks:18`, `cus:15` |
| 14 money's lessons | **taken** | [`DR-domain.md:31`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L31) (two parts), `:37` (arrays), `:41` (not held), `:61-62` (lists), `:77` (self-contradiction, with [`EXAMPLE.md:10`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/domain/parts/_template/EXAMPLE.md?plain=1#L10)), `:82` (joins), `:88` (claims) |
| 15 `Sharrwah's decision` | **taken** | [`DR-domain.md:84`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L84), `EXAMPLE.md:14,24`, design `:94`. No file in the set offers a fourth value |
| 16 cost | **partly** | Every sheet has a Measures table, and every count matches (section 5). STO is trimmed 14,008 → 3,549 and CFG 21,364 → 5,206; ORD-A only 14,465 → 12,219. The stop rule differs from DRC-16's, and the design's unit is unchanged (DRD-18) |
| 17 open corrections | **partly** | The corrections were applied ([`ae697aa3`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/ae697aa397f39db0bb3c544545ece9d255e52943), recorded in [`review/money-corrections.tsv`](domain/review/money-corrections.tsv)). DR-STO-1's records row is not renamed (DRD-10) |
| 18 complete lists | **partly** | [`complete-lists.tsv`](domain/select/complete-lists.tsv) gained `bound`, `what it does not list` and `ruling`. "zid OpenAPI set" is narrowed to `per file`. The 13 December additions are still "not ruled", and nothing stops an agent citing them (DRD-12) |
| 19 cite keys | **taken** | Statements without a key carry a `cite_note`, and each Measures table counts them |
| 20 stale headers | **taken** | Each selection now says its readers read "at this commit" |
| 21 "the founder's veto" | **taken** (removed, beyond DRC's "none needed") | Sheet line 3, [`DR-domain.md:88`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L88) |

## 2. Findings

### DRD-1. Blocking: CFG points the plan's price at an app's charges

**File:** [`DR-run-cfg.md:15`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-cfg.md?plain=1#L15): "A plan's price and type are DR-PAY-4's (DRF-PAY-43, DRF-PAY-45, DRF-PAY-46): point to them."

**Evidence** (facts, [`domain/fields.tsv`](domain/fields.tsv)):
- DR-PAY-4 is "the charge (fees, app charges and other charges on the money's path)".
- DRF-PAY-43 is "an app's recurring price" (`AppRecurringPricing.price`, Salla `SubscriptionDetailResponse.price`).
- DRF-PAY-45 is "an app's usage charge" (`AppUsageRecord.price`).
- DRF-PAY-46 is "an app's one-time charge" (`AppPurchaseOneTime.price`, Salla `SubscriptionDetailResponse.plan_type`).
- None of them is the store's subscription to the platform. That is DR-CFG-2, "the plan and its limits", whose items CFG's extract holds: Zid `user.store.subscription` (647 rows), `store-plan-policies`, and Shopify `plan-feature-set` (355 rows).

**Consequence** (*a reading*):
- A CFG agent told to "point to" these rows writes no price for the platform's plans. Nothing else owns that price.
- The sentence pairs an app's "plan" with the store's plan by name, the error [`DR-domain.md:81-82`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L81-L82) forbids.
- The text comes from DRC-3's proposal, which made the same mistake.

**Fix.** Replace the sentence with:
> "An app's charges to the store (its recurring, usage and one-time prices, DRF-PAY-43, DRF-PAY-45, DRF-PAY-46) are DR-PAY-4's: they are not the store's plan. The price and term of the store's own plan with the platform are DR-CFG-2's fields."

### DRD-2. Blocking: cash on delivery is already on DR-ORD-1, and the sheet doesn't say so

**File:** [`DR-run-ord.md:23`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ord.md?plain=1#L23) and `:33`.

**Evidence** (facts):
- **DRF-ORD-7** (DR-ORD-1) is "fees added to the order's amount". Its Salla cell is `GET /orders/{order_id} OrderDetails.amounts.cash_on_delivery`, read by money as "the cash on delivery fee".
  - ORD-A's extract holds the same item at 30 or more keys (`POST /orders Order.amounts.cash_on_delivery`, `PUT /orders/{order_id} …`, and instances).
- **DRT-ORD-1** (DR-ORD-1) is "set an order's status to completed on placement, by the payment's kind (online, cash on delivery …)". Its evidence key, [`dashboard-translations/en/settings.json /orders~1auto_complete`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-translations/en/settings.json), is the key of SA-E-08be766a (`cod_enabled`) and SA-E-7fd8ccd2 (`cod.product_types`). Both are in [`ord-ORD-A-statements.tsv`](domain/select/ord-ORD-A-statements.tsv).
- **DRT-PAY-7** (DR-PAY-4) is "the cash-on-delivery fee the buyer pays, raised or lowered from the carrier's".
- Line 23 names only DRR-PAY-9, -10, -11, -25, -42 and DRF-PAY-60. It then gives ORD-A "the amount to collect" on the order.

**Consequence** (*a reading*):
- ORD-A will write `Order.amounts.cash_on_delivery` again, as "the amount to collect". Its keys differ from DRF-ORD-7's (POST against GET), so the merge's same-key test passes.
- Two rows would then give two meanings for one Salla item: a fee, and the amount to collect.
- The same holds for `cod_enabled` against DRT-ORD-1.

**Fix.** At the end of [`DR-run-ord.md:23`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ord.md?plain=1#L23), add:
> "Money's run already wrote, on DR-ORD-1: DRF-ORD-7 (fees added to the order's amount; Salla's `amounts.cash_on_delivery`, which it reads as the cash-on-delivery fee) and DRT-ORD-1 (the order's status set on placement by payment kind, Salla's `cod_enabled`); on DR-PAY-4, DRT-PAY-7 (the cash-on-delivery fee the buyer pays). Don't write these items again. Where your reading of one of them differs from money's (for example, that an amount is the amount to collect, not a fee), say so in `notes.md` with both keys; don't write a second row."

### DRD-3. Blocking: the permission rule's rows have no writer that can see them

**Files:**
- [`DR-domain.md:29`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L29): "A staff permission or an app scope that gates an action is written as an actor row in the record the action acts on, by the part that owns that record … they don't list every permission. The permission lists stay at their keys, counted."
- [`DR-run-sto.md:14-15`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-sto.md?plain=1#L14-L15) and [`DR-run-ext.md:15`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ext.md?plain=1#L15) say the same.

**Evidence** (facts, `--show` at HEAD). Items whose source or item names a permission, role or scope list:

| Part | Shopify | Salla | Zid |
| --- | --- | --- | --- |
| STO | 335 (`admin-assignable-permissions` 124, `collaborator-access-permissions` 250, `admin-permission-tree` 20, `admin-role-permissions` 15) | 293 (`staff-permission-groups` 201, `portal-app-scopes` 72) | 294 (`store-permissions` 215) |
| ORD-A, ORD-B, CAT, INV, CUS, MKS | 0 | 8 to 37, all per-operation `scope:` items (`scope:offline_access`) | 0 to 2 |
| CFG | 5 | 9 | 2 |

- No permission-list source appears in any extract but STO's and EXT-B's (`admin-permission-tree`, 20, and one `dev-dashboard-scopes` row).

**Consequence** (*a reading*):
- The parts the rule makes writers can't see the permissions.
- The one part that sees them, STO, is told to state only how permissions are grouped.
- So staff permissions on orders, stock, customers, settings and the rest are written by no one. The answers to ORD Q3 ("Who may do each"), INV Q3 ("Who may move it"), CFG Q1 ("who may change them") and STO Q3 ("by whom") will read "not stated" for items STO's extract holds.
- Permissions on money's records (PAY) and on things no record holds (discounts, themes, reports) have no owning part in this round at all.

**Fix.** The coordinator chooses one; both are text.
- (a) Add each permission list's rows for a hub to that hub's selection (a selection change, before the run).
- (b) Make STO the writer. Replace [`DR-domain.md:29`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L29) with:
  > "**A permission or a scope.** STO writes each staff permission a platform's permission list states, as an actor row in DR-STO-4, its `action` naming the record it acts on by id (`DR-ORD-1`) or, where no record holds the thing, by the platform's own name. EXT-B does the same for app scopes, in DR-EXT-5. Other parts don't write permission rows; where a 'who may' question needs one, name the STO or EXT row in `notes.md`. Where neither STO nor EXT holds a permission for an action, the answer is 'not stated'."

  Then change [`DR-run-sto.md:15`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-sto.md?plain=1#L15) and [`DR-run-ext.md:15`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ext.md?plain=1#L15) to match.

### DRD-4. Should: DRT-PAY-1 is not a currency setting

**File:** [`DR-run-mks.md:16`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-mks.md?plain=1#L16): "The store's currencies, their exchange rates and their enabled state are DR-PAY-5's settings (DRT-PAY-1, DRT-PAY-8 to DRT-PAY-11)".

**Evidence.** DRT-PAY-1 is on DR-PAY-1: "the order statuses at which a refund may be issued" ([`settings.tsv`](domain/settings.tsv)). DRT-PAY-8 to -11 are DR-PAY-5's: the currencies enabled, the default currency, the exchange rate, and the payment currency. The error came from DRC-3, which read [`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md)'s template row (also DRT-PAY-1) as the merged one.

**Fix.** "(DRT-PAY-8 to DRT-PAY-11)".

### DRD-5. Should: STO's list of money's staff permissions

**File:** [`DR-run-sto.md:15`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-sto.md?plain=1#L15): "Money's run wrote the staff permissions on money (DRA-EXT-11 to DRA-EXT-18, DRA-PAY-2, DRA-PAY-7, DRA-ORD-1)".

**Evidence** ([`actors.tsv`](domain/actors.tsv)).
- **Not permissions:**
  - DRA-PAY-2 is "creates a refund, which records who created it" (`Refund.staffMember`, WooCommerce `refunded_by`): a field recording who acted. [`DR-domain.md:82`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L82) says exactly that this "is not" a permission.
  - DRA-ORD-1's Shopify cell is `Order.canMarkAsPaid`, a field, beside Zid's permission `orders.manage.payment.status`.
- **Missing:** DRA-PAY-5 ("manages the wallet", a staff permission), DRA-PAY-12 ("issues a refund, under a staff permission") and DRA-PAY-16 (staff adds a payment currency).

**Fix.**
> "Money's run wrote staff actor rows on money: the permissions DRA-EXT-11 to DRA-EXT-18, DRA-PAY-5, DRA-PAY-7, DRA-PAY-12 and DRA-PAY-16, and Zid's in DRA-ORD-1; and DRA-PAY-2, which records who created a refund, not a permission. They stay where they are."

### DRD-6. Should: EXT contradicts the permission rule

**File:** [`DR-run-ext.md:14`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ext.md?plain=1#L14): "Staff permissions are DR-STO-4's."

**Evidence.** These say otherwise:
- [`DR-domain.md:29`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L29): the actor rows go in the record acted on; STO-4 states how permissions are grouped and granted, and "don't list every permission".
- [`DR-run-sto.md:14`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-sto.md?plain=1#L14): "Roles, and how staff permissions are grouped, granted and limited, are DR-STO-4's."

Money's DRA-EXT-11 to -18 sit in DR-EXT-3, under neither rule. *A reading:* an EXT-B agent leaves staff items in its extract to STO-4, and STO-4 leaves them to the records acted on.

**Fix.** "Roles, and how staff permissions are grouped, granted and limited, are DR-STO-4's." Change it further if DRD-3's option (b) is taken.

### DRD-7. Should: Q7's split by part misses records and double-owns Zid's policies

**Files:** [`DR-run-ord.md:23`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ord.md?plain=1#L23) ("ORD-A writes those on the order and the checkout; ORD-B writes those on the shipment and the carrier") and `:36-37`.

**Evidence** (facts):
- **Salla, invoice:** `Invoice.cod_cost` and `InvoiceDetails.cod_cost` (7 rows, ORD-A) are on DR-ORD-8, the invoice, which is neither the order nor the checkout.
- **Salla, shipping zone:** `ShippingZone.cash_on_delivery.status` and `.fees` (6 rows, ORD-B) are on DR-ORD-9, the shipping zone, which is neither the shipment nor the carrier.
- **Salla, pickup branch:** `pickup_branch.cod_cost` (ORD-A) is on the pickup branch.
- **Zid, plan policies:** ZD-E-def68484 (`cod_activation_deactivation`), ZD-E-f1e4176f (`zidship.amounts_due_for_cod`), ZD-E-e7a6e9fd (`zidship.payment_cod`) and ZD-E-66aaea57 (`zidship.service_collections_cod`) are in [`ord-ORD-B-statements.tsv`](domain/select/ord-ORD-B-statements.tsv). ZD-E-3fd93868 (`payment_methods: [bt, pl, cod, cop]`, Enterprise) is in ORD-A's.
  - All five are rows of [`zid/structures/store-plan-policies`](https://github.com/Hamza-ye/other-product-class/tree/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/zid/structures/store-plan-policies). CFG's extract holds that source (5 of its rows name these keys), and [`DR-run-cfg.md:14`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-cfg.md?plain=1#L14) gives Zid's plan policies to DR-CFG-2.
- **Remittance:** "the carrier's collection and remittance" are given to ORD-B as fields (line 23), while Q7 asks "how the collected money is remitted and settled", which line 23's last sentence gives to money.

**Fix.**
- Replace the second sentence of `:23` with: "Each part writes them on its own records, wherever they sit (ORD-A: the order, the checkout, the draft order, the invoice; ORD-B: the shipment, the shipping zone and rate, the carrier). A plan policy or feature flag that names cash on delivery is DR-CFG's: name it in `notes.md`. The carrier's collection is a field only where a shipment or carrier record holds one; how the money then moves and settles is money's rules (below)."
- Make `:36-37` read "7 as its records hold it".

### DRD-8. Should: CM-RET-004 is given to ORD-B on ORD-A's record

**File:** [`select/ord-parts.tsv`](domain/select/ord-parts.tsv), the CM-RET-004 row: "a buyer's request to withdraw from an order (DR-ORD-1) … it moves the order, as ORD-B's question 2 asks".

**Evidence.** DR-ORD-1 is ORD-A's ([`DR-run-ord.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ord.md?plain=1#L9)). [`DR-domain.md:13`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L13) says "Write only into your part's record folders." Question 2 is both parts'.

**Fix.** Move the row to ORD-A, with "a buyer's request to withdraw from an order: DR-ORD-1's states and actors". Or keep it in ORD-B with "a buyer's request to withdraw from an order, where a platform keeps it as a request record: DR-ORD-6; its effect on the order's states is ORD-A's".

### DRD-9. Should: Zid's `user`, and Shop's owner

**Files:** [`DR-run-sto.md:13`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-sto.md?plain=1#L13), [`DR-run-cfg.md:14`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-cfg.md?plain=1#L14).
- "In Zid's profile answer, `user` is DR-STO-3's; `user.store.subscription` and its plan policies are DR-CFG-2's."
- "Shop's identity, addresses, owner and status are DR-STO-2's."

**Evidence** (STO's extract of `managers/account/profile`):
- `$.user.store` (331 rows) and `response:200.user.store` (255) are the store.
- `$.user.permissions[]` (12) and `$.user.roles[]` (4) are permissions and roles.
- "`user` is DR-STO-3's" takes all of these into the staff member.
- [`DR-run-sto.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-sto.md?plain=1#L9) and [`sto-parts.tsv`](domain/select/sto-parts.tsv) (CM-ACC-001) put the owner in DR-STO-3. Line 13 gives "Shop's … owner" to DR-STO-2. "Shop" is also unqualified (Shopify's `Shop`).

**Fix.**
> "Shopify's `Shop`: its identity, addresses and status are DR-STO-2's; its fields naming the owner are DR-STO-2's relation fields to DR-STO-3, where the owner is. In Zid's profile answer, `user`'s own fields are DR-STO-3's, `user.roles` and `user.permissions` DR-STO-4's, `user.store` DR-STO-2's, and `user.store.subscription` with its plan policies DR-CFG-2's."

### DRD-10. Should: DR-STO-1's records row still names the owner

**Evidence.**
- Both [`parts/DR-STO-1/records.tsv`](domain/parts/DR-STO-1/records.tsv) and [`domain/records.tsv`](domain/records.tsv) read: "DR-STO-1 STO the store's owner and business entity CM-ACC-001;…".
- [`DR-run-sto.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-sto.md?plain=1#L9) calls DR-STO-1 "the business entity", with the owner in DR-STO-3. [`sto-parts.tsv`](domain/select/sto-parts.tsv) gives CM-ACC-001 to DR-STO-3.
- The STO agent may not change the row ("add to it, rewrite none"). The merge will hold CM-ACC-001 on two records, and a record named for the owner beside the owner's record.

**Fix.** Before STO runs, the coordinator renames DR-STO-1's row to "the business entity" and drops CM-ACC-001 from its `cap_ids`, as DRC-17 asked.

### DRD-11. Should: rule (b′) runs, but the design and brief don't say so

**Evidence.**
- Every statements file has `selected_by` values `identifier`, `regional witness` and `all platforms (b')`. Under the last: ORD-A 263, ORD-B 349, CAT 232, INV 91, CUS 220, STO 153, MKS 167, CFG 156, EXT-B 206.
- Design [`DR-domain-design.md:129-132`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain-design.md?plain=1#L129-L132) (step 4) lists two rules and then "and nothing else". `:16` says statements are "selected by each record's own identifiers".
- [`DR-domain.md:39`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L39) says "Your run sheet says which rules selected them". No sheet says so in words, and no file the agent reads defines (b′).
- Each Measures header labels it "rule (b′)" (U+2032). The files write `all platforms (b')`, so a search on the sheet's label finds nothing.

**Fix.**
- Design `:132`: replace "and nothing else" with "and, for every platform, the evidence rows of the part's capabilities (`all platforms (b')`, the founder's go of 13 December). The rest are counted as misses."
- In each Measures table header: "by identifier / regional witness / all platforms (b')".
- [`DR-domain.md:39`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L39), after "row by row": "`identifier` rows name one of your identifiers; `regional witness` rows are every Salla and Zid statement on your capabilities; `all platforms (b')` rows are the other platforms' statements on your capabilities."

### DRD-12. Should: complete lists that aren't ruled, and bounds the brief misnames

**Evidence.**
- [`complete-lists.tsv`](domain/select/complete-lists.tsv)'s `ruling` column marks 21 lists "the selecting agent's proposal of 13 December, not ruled". Among them are `store-plan-policies`, `plan-feature-set`, `settings-list`, `core capabilities` and `inventory-adjustment-reasons`.
- [`DR-domain.md:60`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L60) lets a cell cite "one of the lists", with no word on ruling.
- [`DR-domain.md:61`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L61) gives bounds as "(one page's operations, one store's answer, one version's API)". The column's values are `platform`, `surface: <what>`, `per file`, `one store` and `one persona`. The header says `check_domain.py --complete refuses an absent cell resting on` a `one store` list. The brief doesn't.

**Fix.**
- [`DR-domain.md:61`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L61): "A list is complete only within its `bound`: `platform`; `surface: <what>`, that surface only; `per file`, the one file your key cites; `one store` or `one persona`, which never supports absence. Cite for absence only a list whose `ruling` is the coordinator's."
- Or rule the 21 additions before the run.

### DRD-13. Should: instructions and questions that invite a guess

The brief's general line, "Not stated is an answer" (`:3`), is not repeated where it is needed most. Q7 ([`DR-run-ord.md:33`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ord.md?plain=1#L33)) is the only question with a fallback.

**One sentence for the brief** covers most of the items below. Add after [`DR-domain.md:79`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L79):
> "**What the records rarely state.** Write a state only where an enum, a field or a statement names it. Write a move (`from → to`) only where a record or a statement states that move: an enum's order is not a sequence. Write `fired_by`, an actor or an authority only as a source states it; otherwise leave `fired_by` empty and write the authority as `not stated`. A relation's cardinality, an owner, a reason or how a match is made is written only as a source states it. An answer that needs any of these, where none is stated, says 'not stated' for that platform."

**Per item:**

| # | File:line | Quoted | Fix (exact words) |
| --- | --- | --- | --- |
| 1 | [`DR-domain.md`](briefs/DR-domain.md) (no line); [`EXAMPLE.md:53`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/domain/parts/_template/EXAMPLE.md?plain=1#L53) | [`states.tsv`](domain/states.tsv) has `fired_by`; the brief never says how to fill it | The brief sentence above |
| 2 | [`DR-domain.md:29`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L29) | "an app scope that gates an action" | Add: "Write the action as the list or operation states it; where a permission's name alone suggests its action, the `authority` reads 'the permission named', and the row is `role`, a reading." |
| 3 | [`DR-run-ord.md:28`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ord.md?plain=1#L28) (Q2) | "what moves each from one state to another? Who or what moves it, and which events report it?" | Append: "Write a move, its mover or its event only where a record or a statement holds it; otherwise 'not stated'." |
| 4 | [`DR-run-ord.md:29`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ord.md?plain=1#L29) (Q3) | "Who may do each, and what does it change?" | "…Who do the records state may do each, and what do they state it changes? Where none states it, 'not stated'." |
| 5 | [`DR-run-ord.md:30`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ord.md?plain=1#L30) (Q4) | "Where does a draft order fit?" | "What relation fields link a draft order to an order, if any?" |
| 6 | [`DR-run-ord.md:31`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ord.md?plain=1#L31) (Q5) | "how is a fulfilment assigned to a place or a carrier?" | "what do the records state assigns a fulfilment to a place or a carrier? Where none states it, 'not stated'." |
| 7 | [`DR-run-ord.md:32`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ord.md?plain=1#L32) (Q6) | "how long a thing is kept" | "how long a thing is kept, where a platform states it" |
| 8 | [`DR-run-cat.md:23`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-cat.md?plain=1#L23) (Q3) | "what does each change on the product and the order?" | "what fields or states do the records show each adds to the product and the order?" |
| 9 | [`DR-run-inv.md:21-22`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-inv.md?plain=1#L21-L22) (Q2, Q3) | "how does a place relate to selling and fulfilling?"; "Who may move it, with what reasons" | "what relation fields tie a place to selling and fulfilling?"; "Who do the records state may move it, and which reasons do they list?" |
| 10 | [`DR-run-sto.md:20-23`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-sto.md?plain=1#L20-L23) (Q1, Q3, Q4) | "how does it relate to its business entities, its owner and an organization above it?"; "by whom, and with what limits?"; "what moves it between them?" | "what relation fields tie it to business entities, an owner or an organization above it, if any?"; "by whom, and with what limits, as the records state them?"; "what do the records state moves it between them? Where none states a move, 'not stated'." |
| 11 | [`DR-run-sto.md:21`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-sto.md?plain=1#L21) (Q2) | "Who is the owner on the records" | "Who, if anyone, do the records name as the owner" |
| 12 | [`DR-run-mks.md:22`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-mks.md?plain=1#L22) (Q1) | "how is a buyer matched to one?" | "what do the records state matches a buyer to one, if anything?" |
| 13 | `DR-run-cfg.md:20,22` (Q1, Q3); [`DR-run-ext.md:19-20`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ext.md?plain=1#L19-L20) (Q1, Q2) | "who may change them?"; "what states can a feature be in?"; "retries, ordering"; "who grants it" | Append to each: "as the records state it; otherwise 'not stated'." |

### DRD-14. Should: where "an earlier run already wrote" is found

**File:** [`DR-domain.md:31`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L31): "an item … that an earlier run already wrote, leave it".

**Evidence.** The brief names no place to look. The sheets name some of money's ids, but DRD-2 shows money's rows on a part's own record that no sheet names.

**Fix.** Add: "An earlier run's rows are in `studies/class-model/domain/*.tsv` and in your records' folders. Before writing an item, search them for its key."

### DRD-15. Note: what the merge refuses

**File:** [`DR-domain.md:31`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L31): "The merge refuses a field, state, event, extension point, setting or actor written twice."

**Evidence.** DRC-3 found that `written_twice` catches only the same key in the same file **[method]**. [`domain_merge.py`](../../method/domain_merge.py) was not in this inspection's reading list, and a tools commit ([`91592623`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/915926238fdbe8a4138c70d16a325483702a407e), "one item one part") came after it, so whether that still holds is unchecked here. If it still holds, the sentence tells agents the merge will catch what it won't.

**Fix**, if unchanged: "The merge refuses only the same key written twice in one file; any other repeat is yours to avoid."

### DRD-16. Note: "as corrected by [`review/money.tsv`](domain/review/money.tsv)"

**Files:** [`DR-run-ord.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ord.md?plain=1#L9), [`DR-run-sto.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-sto.md?plain=1#L9), [`DR-run-mks.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-mks.md?plain=1#L9), [`DR-run-ext.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ext.md?plain=1#L9).

**Evidence.** The corrections were applied in [`ae697aa3`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/ae697aa397f39db0bb3c544545ece9d255e52943), and each one is recorded in [`review/money-corrections.tsv`](domain/review/money-corrections.tsv). *A reading:* the phrase can be read as an instruction to apply corrections, against "rewrite none".

**Fix.** "it holds money's rows, already corrected after review: add to it, rewrite none".

### DRD-17. Note: two loose ends

- **No record named.** [`DR-run-mks.md:17`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-mks.md?plain=1#L17) gives `must_use_markets_pricing` to "MKS's", without a record. *A reading:* DR-MKS-2 (prices). Write "DR-MKS-2's".
- **DR-CFG-1.** It was on DRC-7's list and is not marked a grouping. If a setting is not an "X or Y" pair, say so in the sheet or leave it, but one line would close DRC-7.

### DRD-18. Note: cost units and the stop rule

**Evidence.**
- The sheets' stop rule is "A first measured part past its range's top comes to the founder before the rest runs". It replaces DRC-16's "stop and report at twice the estimate". That is a coordinator's choice and is stated.
- Design `:225` still reads "15 to 50 million for each later record", while each sheet estimates per part. The parts total about 225 million, which fits the design's 150 to 450.

**Fix.** Design `:225`: "15 to 50 million for each later part".

## 3. Contradictions checked (check 2)

| Point | Result |
| --- | --- |
| Ownership | Contradictions: DRD-1, DRD-6, DRD-7, DRD-8, DRD-9. Agreed between sheets: CAT/INV stock and cost (`cat:16`, `inv:16`); withdrawal place (`ord:22`, `inv:15`, [`ord-parts.tsv`](domain/select/ord-parts.tsv) CM-INV-009); sign-in settings (`cus:13`, `cfg:16`); `must_use_markets_pricing` (`mks:17`, `cfg:16`); scopes reader (`sto:14`, `ext:14`, except DRD-6) |
| Id ranges | [`DR-domain.md:22`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L22) and [`DR-run-ord.md:14`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-run-ord.md?plain=1#L14) agree. The ORD hub's highest ids now are DRF 32, DRS 9, DRR 7, DRA 2, DRT 1, so ORD-A stays far below 501 |
| `closes_by`, three values | Agree in [`DR-domain.md:84`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L84), `EXAMPLE.md:14,24` and design `:94`. No sheet uses another value |
| One item, one part | [`DR-domain.md:31`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L31) agrees with every sheet. The breaches still open: Zid's COD plan policies (DRD-7) and the permission rows (DRD-3) |
| Permission rule | [`DR-domain.md:29`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d6e65a7603d94b8b68659903f70662757eb540b1/studies/class-model/briefs/DR-domain.md?plain=1#L29), `sto:14-15` and `ext:15` agree with each other. `ext:14` disagrees (DRD-6). Money's legacy rows sit in DR-EXT-3, not in the record acted on; the sheets keep them there, which is consistent with "rewrite none" |
| Money ids named | All 34 exist. Correct as described: DRE-EXT-1, 2, 6, 11, 12, 13, 14, 16, 17; DRA-EXT-11 to 18; DRA-PAY-7; DRT-PAY-8 to 11; DRR-PAY-9, 10, 11, 25, 42; DRF-PAY-60. Wrong as described: DRF-PAY-43, 45, 46 (DRD-1), DRT-PAY-1 (DRD-4), DRA-PAY-2 and DRA-ORD-1 (DRD-5) |
| Design against brief | Statement selection (DRD-11) and the cost unit (DRD-18). The surfaces, bases, statuses and `setting_scope` agree |

## 4. Question 7, cash on delivery: can each part serve it? (check 3)

From `--show` and the statements files at HEAD.

| Platform | ORD-A (order, checkout, and in fact the invoice) | ORD-B (shipment, carrier, and in fact the zone) | States or events | Served? |
| --- | --- | --- | --- | --- |
| Shopify | `Order.paymentGatewayNames` only, whose description names "Cash on Delivery (COD)" as an example (also in ORD-B's extract). No statements | the same item only | none | Only that COD is a gateway's name. The amount, confirmation and collection are "not stated" |
| Salla | `Order.amounts.cash_on_delivery` (+`.amount`, `.currency`) at POST, GET, PUT and duplicate (**already DRF-ORD-7**); `post_order_request_body.payment.cash_on_delivery`; instances `$.data.cod.is_available`, `$.data.cod.message`; `Invoice.cod_cost`, `InvoiceDetails.cod_cost` (DR-ORD-8); `pickup_branch.cod_cost`. Statements: SA-E-08be766a `cod_enabled` (**already DRT-ORD-1**), SA-E-7fd8ccd2 `cod.product_types`, SA-E-a206a436 `restrict_cod_enabled`, SA-E-d36ad310 `restrict_cod_count` | `shipment_request_body.cash_on_delivery` (+`.amount`, `.currency`); `Shipment.cash_on_delivery`; `ShippingZone.cash_on_delivery.status`, `.fees` (DR-ORD-9); instances `shipments[].cash_on_delivery`. Statements: SA-C-139 and SA-C-141 (COD conditions), SA-S-0061 (enable COD in shipping pricing, the commission per the carrier contract), SA-S-0084 (UAE COD tracking not in the wallet), SA-E-11ed4792 | DRT-ORD-1's status setting only; no COD event in either extract | Yes: amount, offer, fee, limits; the shipment's amount to collect. Remittance points to DRR-PAY-9/10/25/42 and DRF-PAY-60 |
| Zid | `cod_confirmed` (boolean) on `DefaultOrderSerializer`, `ShortOrderSerializer` and others, and instance `$.orders[].cod_confirmed`. Statement ZD-E-3fd93868 (plan policy: `payment_methods: [bt, pl, cod, cop]`) | instance `store-couriers $.couriers[].cities_counts.cod`. Statements ZD-E-def68484, ZD-E-f1e4176f, ZD-E-e7a6e9fd, ZD-E-66aaea57 (all `store-plan-policies`: CFG's by `cfg:14`) | `cod_confirmed` is a field, not a state; no event | Confirmation yes; offer only through plan policies (ownership: DRD-7). Collection points to DRR-PAY-9, 11, 25, 42 |
| WooCommerce | instances only: `POST/GET /wc/v3/orders $.payment_method` = "cod", `$.payment_method_title` = "Cash on delivery" (seen in an instance). `WC_Gateway_COD` is in no extract | none | none | That an order was paid "cod" only. Whether it is offered is a gateway setting, money's by design `:156` |
| BigCommerce | none (extract and statements) | none | none | "not stated" |

**Ownership line against the line above it.** `:23` "A field that is the order's payment status itself is money's" agrees with `:18`. No COD item found is a payment status: Zid's `cod_confirmed` is a confirmation flag (*a reading*). The disagreements are elsewhere:
- money already holds COD items on ORD-A's own record (DRD-2);
- the parts' split misses DR-ORD-8, DR-ORD-9 and Zid's policies (DRD-7);
- "remittance" is given both to ORD-B's fields and to money's rules (DRD-7).

## 5. The Measures tables (check 5)

Extract rows are the data lines of `--show` (header excluded). Statements are the rows of `<sel>-<part>-statements.tsv`, split by `selected_by`, with those whose `cite_key` is empty.

| Part | Sheet: rows | `--show` | Sheet: statements (id / rw / b′; no key) | Files | Records |
| --- | --- | --- | --- | --- | --- |
| ORD-A | 12,219 | 12,219 | 1,285 (399 / 623 / 263; 23) | same | 5 ✓ |
| ORD-B | 5,104 | 5,104 | 1,353 (266 / 738 / 349; 27) | same | 5 ✓ |
| CAT | 7,444 | 7,444 | 952 (270 / 450 / 232; 22) | same | 7 ✓ |
| INV | 2,673 | 2,673 | 475 (140 / 244 / 91; 6) | same | 5 ✓ |
| CUS | 3,862 | 3,862 | 561 (134 / 207 / 220; 14) | same | 2 ✓ |
| STO | 3,549 | 3,549 | 560 (47 / 360 / 153; 23) | same | 5 ✓ |
| MKS | 2,279 | 2,279 | 382 (4 / 211 / 167; 19) | same | 3 ✓ |
| CFG | 5,206 | 5,206 | 466 (38 / 272 / 156; 21) | same | 3 ✓ |
| EXT-B | 2,329 | 2,329 | 833 (49 / 578 / 206; 18) | same | 2 ✓ |

**Recounts by platform:**
- ORD-A: Shopify 3,323, Salla 4,625, Zid 3,439, WooCommerce 816, BigCommerce 16.
- STO: 903, 925, 1,304, 248, 169.
- CFG: 922, 1,486, 1,531, 778, 489.

Each sums to its sheet's figure.

**The estimates** follow the stated formula (10M + 10k a statement + 1.5k a row) to the million, with ±30 % ranges. For example, ORD-A: 10 + 12.85 + 18.33 = 41.2.

**Where ORD-A's bulk comes from** (*a reading*: ORD-A is the one part DRC-16 asked to trim that stays large):
- Shopify's webhook deliveries, 2,281 rows;
- Salla's `docs-operations`, 2,683;
- Zid page 039, 1,296.

## What held

- **Ids.** Every money id a sheet names exists. ORD-B's range is stated in the sheet and allowed by the brief.
- **`closes_by`.** It takes three values everywhere: brief, design and [`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md).
- **The selections.** Their record numbering now matches the sheets. Their headers are current.
- **One item, one part, measured.** Shared extract items between STO and CFG fell from 5,241 to 83, and Zid's profile answer is split by subtree as the sheets say.
- **The statements files.** All nine exist, and every platform has statements in every part. Their keyless rows carry a `cite_note`.
- **Money's lessons** (DRC-14). All seven are in the brief.
- **`Sharrwah's decision` and "the founder's veto"** are gone from every agent-facing file. The design states why at `:94`.
- **Measures.** Every count in all nine rows matches `--show` and the statements files at HEAD.
- **Q7's fallback.** Q7 has one ("Write a state or a move only where a record or a statement holds it. A step no record holds is 'not stated'."): the model for DRD-13.
