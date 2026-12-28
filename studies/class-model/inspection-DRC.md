# Inspection of the run sheets for the domain's seven later records (13 December 2026)

**What was read**, at [`642b987b57059c09f2511de007075bafb3a7591b`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/642b987b57059c09f2511de007075bafb3a7591b) (HEAD), with the worktree's uncommitted state:
- [`briefs/DR-domain-design.md`](briefs/DR-domain-design.md#3-what-a-row-holds) (sections 3, 4, 5, 9, 11); [`briefs/DR-domain.md`](briefs/DR-domain.md), and its diff since [`0befb056`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/0befb056c27e666bb7a7b2e0ec8d2bd6cb2dae76);
- the run sheets `briefs/DR-run-{ord,cat,inv,cus,sto,mks,cfg,ext}.md`, and [`DR-run-money.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-money.md);
- **uncommitted:**
  - the selections `domain/select/{ord,cat,inv,cus,sto,mks,cfg,ext}.tsv` and their `-parts.tsv` (untracked);
  - [`domain/review/money.tsv`](domain/review/money.tsv) and [`money-notes.md`](domain/review/money-notes.md) (untracked);
  - [`parts/_template/EXAMPLE.md`](domain/parts/_template/EXAMPLE.md) and [`select/complete-lists.tsv`](domain/select/complete-lists.tsv) (modified);
  - [`method/domain_extract.py`](../../method/domain_extract.py), [`domain_statements.py`](../../method/domain_statements.py), [`domain_merge.py`](../../method/domain_merge.py) and [`domain_keys.py`](../../method/domain_keys.py) (modified, being changed by another agent: findings marked **[method]** depend on them as they stood);
- [`inspection-DRB.md`](inspection-DRB.md); [`merged/capabilities.tsv`](merged/capabilities.tsv);
- **beyond the list**, to name money's overlaps exactly: the `transition` and platform columns of [`parts/DR-EXT-1/events.tsv`](domain/parts/DR-EXT-1/events.tsv), and the `actor` and `action` columns of [`parts/DR-EXT-3/actors.tsv`](domain/parts/DR-EXT-3/actors.tsv).

**What was run.** All with `python3 -I`, nothing written in the repository:
- `domain_extract.py --show` for every part (money's three included). Output went to the scratchpad.
- `domain_statements.py <sel> --part-name <part> --out <scratch>` for the nine new parts.
- `domain_keys.check_key` on two rows per platform and surface of six parts' extracts.

**Marks.** Every count is a fact from those runs or files. Each judgement is marked *a reading*.

## Findings

| Id | Severity | In one line |
| --- | --- | --- |
| DRC-1 | blocking | The selections number and name the records differently from the run sheets: in ord, cus, sto, mks, cfg, inv and cat |
| DRC-2 | blocking | ORD-A and ORD-B write one hub at once, and both "continue after the highest id": their ids will collide |
| DRC-3 | blocking | Money's rows that the new parts will write again are not named. The ORD sheet sends order events to DR-ORD's own [`events.tsv`](domain/events.tsv), but DR-EXT-1 already holds them |
| DRC-4 | blocking | "One platform item in one part" is gone from the brief and from every new run sheet. Six identifiers are selected for two parallel parts, with no owner |
| DRC-5 | blocking | No part's statements file exists, and no one is told to make it. Nothing says whether rule (b') applies. BigCommerce gets 0 statements in every part |
| DRC-6 | should | The brief still says "one part of three" |
| DRC-7 | should | Nine records are "X or Y" pairs, but no sheet names a grouping as the brief requires |
| DRC-8 | should | Record names and questions in Shopify's vocabulary, and questions that presume an answer |
| DRC-9 | should | MKS puts a generic per-market override at scope `market:<name>` |
| DRC-10 | should | CFG asks for scopes (location, channel) that the closed `setting_scope` list can't hold |
| DRC-11 | should | Sign-in settings: the CUS sheet gives them to CFG, the selection to CUS, and CFG has no capability for them |
| DRC-12 | should | The capability lists: what each part lacks, and what it holds that serves none of its records |
| DRC-13 | should | The channel is asked about in three sheets but held by no record. Discounts, taxes and gift cards on the order have no stated place |
| DRC-14 | should | Money's lessons: four of the seven kinds are not guarded |
| DRC-15 | should | `closes_by: Sharrwah's decision` puts Sharrwah into rows, against design section 6 |
| DRC-16 | should | Cost: no sheet carries a measure. CFG's extract is 1.7 times all of money's |
| DRC-17 | should | The sheets say "add to it, rewrite none" on records whose money rows have open review corrections. DR-STO-1 is redefined |
| DRC-18 | should | Some complete lists aren't complete, and the 13 December additions are unreviewed |
| DRC-19 | note | Statement `cite_key`s that don't resolve |
| DRC-20 | note | Stale headers in the selections: readers they say don't exist now do |
| DRC-21 | note | "the founder's veto" in every sheet's header |

---

### DRC-1. Blocking: the selections' record numbers and names contradict the run sheets

**Evidence** (facts). Each selection's header and every `named_in` cell begin with a record id. Each `-parts.tsv` `why` names records. They follow a split that the run sheets later changed. The agent reads the selection first (brief:31).

| Selection | Selection says | Run sheet says |
| --- | --- | --- |
| `ord.tsv:1-3` | ORD-4 "the fulfilment or shipment", ORD-5 "the return"; DraftOrder under DR-ORD-1 | [`DR-run-ord.md:9-10`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-ord.md?plain=1#L9-L10): ORD-4 fulfilment order, ORD-5 fulfilment or shipment, ORD-6 return, ORD-7 draft order, ORD-8 to ORD-10 new |
| [`ord-parts.tsv:46`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/ord-parts.tsv?plain=1#L46) | `CM-RET-003 … DR-ORD-5` | the return is DR-ORD-6 |
| [`ord-parts.tsv:41`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/ord-parts.tsv?plain=1#L41) | `CM-SHP-017 shipment tracking: DR-ORD-4's tracking` | the shipment is DR-ORD-5 |
| [`ord-parts.tsv:29`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/ord-parts.tsv?plain=1#L29) | "the zones and rates themselves are proposed as a record" | DR-ORD-9 already exists |
| [`cus.tsv:1-2`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/cus.tsv?plain=1#L1-L2), [`cus-parts.tsv:10-13`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/cus-parts.tsv?plain=1#L10-L13) | DR-CUS-3 "the customer's account and sign-in" | [`DR-run-cus.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-cus.md?plain=1#L9): only CUS-1 and CUS-2; account and sign-in are CUS-1's fields and states |
| [`sto.tsv:1-2`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/sto.tsv?plain=1#L1-L2), [`sto-parts.tsv:2`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/sto-parts.tsv?plain=1#L2) | DR-STO-1 "the owner and business entity"; `CM-ACC-001 the owner: DR-STO-1` | [`DR-run-sto.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-sto.md?plain=1#L9): STO-1 the business entity, STO-3 the staff member "the owner among them", STO-5 new |
| [`mks.tsv:1-2`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/mks.tsv?plain=1#L1-L2), `mks-parts.tsv:3,5,6,8` | DR-MKS-2 "a setting's value for a market"; web presence, prices, languages and catalogs all "DR-MKS-2" | [`DR-run-mks.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-mks.md?plain=1#L9): MKS-2 catalog or price list, MKS-3 web presence; a per-market value is a settings row |
| [`cfg.tsv:1-2`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/cfg.tsv?plain=1#L1-L2) | CFG-1 and CFG-2 only | adds DR-CFG-3, the feature and its gate |
| [`inv.tsv:1-2`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/inv.tsv?plain=1#L1-L2) | INV-1 to INV-3 | adds INV-4, inventory item, and INV-5, purchase order |
| `cat.tsv:1-2`, `cat-parts.tsv:6,13` | CAT-5 "the selling model"; brand "a relation of the product"; subscriptions "DR-CAT-5" | CAT-5 selling plan, CAT-6 subscription contract, CAT-7 brand |

*A reading:* agents set `cap_ids` and roots from these cells. An ORD-B agent reading "DR-ORD-5: the return" would write return rows into the fulfilment's folder.

**Change.** The coordinator rewrites each selection's header, each `named_in` record prefix and each `-parts.tsv` `why` to the run sheet's numbering before the run. If that waits, add to each affected sheet, under its table:
> "The record ids in `select/<sel>.tsv` (`named_in`) and in `select/<sel>-parts.tsv` (`why`) predate this sheet. This sheet's records govern: <the old id → new id map>."

### DRC-2. Blocking: two parts of one hub will issue the same ids

**Evidence** (facts).
- [`DR-domain.md:19-21`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-domain.md?plain=1#L19-L21): ids run per hub, and you "Continue after the highest id the hub already has."
- ORD-A and ORD-B both write `DRF-ORD-`, `DRS-ORD-` and so on ([`DR-run-ord.md:9-10`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-ord.md?plain=1#L9-L10)). A part's agent sees only what exists when it starts.
- [`domain_merge.py:274-276`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/method/domain_merge.py#L274-L276) refuses a repeated id at the merge ("id … is also in parts/…") **[method]**. Each part's `--part` check passes alone.
- Money had no such case: PAY, OMM and EXT wrote different hubs.

**Change.** In [`DR-run-ord.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-ord.md), under "Who owns…":
> "Ids: ORD-A continues after the highest id the hub holds. ORD-B numbers its items from 501 (`DRF-ORD-501`, `DRS-ORD-501` …)."

### DRC-3. Blocking: money's rows that the new parts would write again are not named, and the ORD sheet points the wrong way

**Evidence** (facts).
- **ORD.** [`DR-run-ord.md:16`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-ord.md?plain=1#L16): "An event about one of these records goes in that record's own [`events.tsv`](domain/events.tsv)." DR-EXT-1 already holds:
  - DRE-EXT-1, "the order is created" (`ORDERS_CREATE`, Salla `order.created`, Zid `order.create`);
  - DRE-EXT-2, the order paid;
  - DRE-EXT-6, a refund created;
  - DRE-EXT-13, `invoice.created` (DR-ORD-8's);
  - DRE-EXT-14, `order.total.price.updated`.

  ORD-A's selection takes `orders/create` (`ord.tsv:29`), Salla `order.updated` and `order.status.updated` (`:154-155`), and WooCommerce `order.updated` (`:214`). The same identifiers are in `money.tsv` (EXT).
- **The other hubs' events in DR-EXT-1:**
  - DRE-EXT-11, subscription billing attempts: CAT's DR-CAT-6;
  - DRE-EXT-12, the customer wallet, and DRE-EXT-16, customer payment methods: CUS's;
  - DRE-EXT-17, `FINANCE_KYC_INFORMATION_UPDATE`: DR-STO-1's.

  No sheet names them.
- **STO.** [`DR-run-sto.md:13`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-sto.md?plain=1#L13) gives "Staff permissions and roles" to DR-STO-4. Money wrote staff permissions on money as actors: DRA-EXT-11 to DRA-EXT-18 (staff refunds, captures, marks paid, manages payment settings, views payouts, edits the IBAN, approves app charges). The review also names DRA-PAY-2, DRA-PAY-7 and DRA-ORD-1 ([`review/money.tsv`](domain/review/money.tsv), DRA-EXT-11/13/15). The STO sheet names none of them.
- **EXT.** [`DR-run-ext.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-ext.md?plain=1#L9) calls DR-EXT-3 "money's slice of DR-EXT-5". But DR-EXT-3 holds staff actors, not only an app's authority (DRA-EXT-11 to DRA-EXT-18 above).
- **MKS.** [`mks-parts.tsv:4-5`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/mks-parts.tsv?plain=1#L4-L5) take CM-MKS-005 and CM-MKS-006 (currency, prices in the buyer's currency), which [`money-parts.tsv`](domain/select/money-parts.tsv) gives to PAY. The review cites the currency settings DRT-PAY-8 to DRT-PAY-11 (`Shop.currencySettings`, `CurrencySetting.manualRate`). [`DR-run-mks.md:13`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-mks.md?plain=1#L13) names only "What markets state about payments … DR-MKS-1".
- **CFG.** DR-CFG-2, the plan, against DR-PAY-4's plan prices: DRF-PAY-43, DRF-PAY-45 and DRF-PAY-46 (Salla's plan price and plan type; [`review/money.tsv`](domain/review/money.tsv)). [`DR-run-cfg.md:13`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-cfg.md?plain=1#L13) says nothing of them.
- **ORD-A.** [`ord-parts.tsv:16`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/ord-parts.tsv?plain=1#L16) gives ORD-A CM-ORD-015, "payment status: written by money; its non-money transitions here". The payment status's states are OMM's (DRS-ORD-4, DRS-ORD-6 and DRS-ORD-9 in the review). "Non-money transitions" of a payment status is undefined.
- **The check catches only some of this.** `written_twice` ([`domain_merge.py:303-330`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/method/domain_merge.py#L303-L330)) **[method]** catches only the same key in the same file. An ORD-A event citing a delivery's key, beside DRE-EXT-1 citing the topic enum, passes.

**Change.** Add to each sheet's "Who owns…" section:
- **ORD:** "Money's run wrote these events in DR-EXT-1: DRE-EXT-1 (order created), DRE-EXT-2 (order paid), DRE-EXT-6 (refund created), DRE-EXT-13 (invoice created), DRE-EXT-14 (order total updated). Don't write them again; name them in notes.md. Only a topic DR-EXT-1 doesn't hold goes in your record's [`events.tsv`](domain/events.tsv). The payment status, its states and its events are money's (DR-ORD-1, DR-EXT-1): write none of them."
- **CAT:** "DRE-EXT-11 (subscription billing attempts) is money's: point to it."
- **CUS:** "DRE-EXT-12 (customer wallet) and DRE-EXT-16 (customer payment methods) are money's: point to them."
- **STO:** "DRE-EXT-17 (finance KYC) is money's. The staff permissions money wrote as actors (DRA-EXT-11 to DRA-EXT-18, DRA-PAY-2, DRA-PAY-7, DRA-ORD-1) stay where they are: don't write those permissions again."
- **EXT:** replace "is money's slice of DR-EXT-5" with "holds money's app scopes and the staff permissions on money (DRA-EXT-11 to DRA-EXT-18); point to them, rewrite none".
- **MKS:** "The store's currencies, their exchange rates and their enabled state are DR-PAY-5's settings (DRT-PAY-1, DRT-PAY-8 to DRT-PAY-11): point to them."
- **CFG:** "A plan's price and type are DR-PAY-4's (DRF-PAY-43, DRF-PAY-45, DRF-PAY-46): point to them."

### DRC-4. Blocking: "one item, one part" is gone, and parallel parts share identifiers with no owner

**Evidence** (facts).
- **The rule is gone.** [`DR-run-money.md:25`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-money.md?plain=1#L25) said "Never write the same platform item in two parts." It is in neither [`DR-domain.md`](briefs/DR-domain.md) nor any new sheet. The review found 4 rows that broke it (DRA-EXT-11, DRA-EXT-13, DRA-EXT-15, DRR-EXT-8).
- **The same identifier is selected for two new parts:**
  - Shopify `Shop`: [`sto.tsv:10`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/sto.tsv?plain=1#L10) and [`cfg.tsv:13`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/cfg.tsv?plain=1#L13);
  - Zid `managers/account/profile`: [`sto.tsv:53`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/sto.tsv?plain=1#L53) and [`cfg.tsv:42`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/cfg.tsv?plain=1#L42). Its extract is 5,145 rows in STO and 5,158 in CFG;
  - Zid `store/feature-flags`: [`cfg.tsv:39`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/cfg.tsv?plain=1#L39) and [`mks.tsv:44`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/mks.tsv?plain=1#L44);
  - `WC_REST_Product_Variations_Controller` and `wc_product_meta_lookup`: `cat.tsv:112,120` and `inv.tsv:92,89`;
  - Shopify `scopes all`: [`ext.tsv:20`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/ext.tsv?plain=1#L20) and [`sto.tsv:22`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/sto.tsv?plain=1#L22), and in money's EXT. The scopes reader returns the app scopes and the staff permission tree together, so STO's extract holds app scopes and EXT-B's holds staff permissions.
- **Shared extract items** (platform and item, `--show`):
  - CFG and STO: 5,241;
  - money EXT and STO: 821, of which 214 are Zid store-permissions, 201 Salla staff-permission-groups, 174 dev-dashboard-scopes and 131 the permission tree;
  - EXT-B and money EXT: 554;
  - CAT and INV: 405;
  - ORD-A and ORD-B: 1,163, mostly shared enums.
- **Ownership is stated once.** Only [`DR-run-sto.md:13`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-sto.md?plain=1#L13) says who owns which: "An app's scopes and authority are DR-EXT's". The EXT sheet doesn't say it.

**Change.**
- **In [`DR-domain.md`](briefs/DR-domain.md), after line 27:**
  > "**One item, one part.** Never write the same platform item in two parts or two records. Where your extract holds an item your run sheet gives to another record, leave it, and name it in notes.md if it matters. The check finds a repeat only at the merge."
- **In [`DR-run-sto.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-sto.md) and [`DR-run-cfg.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cfg.md):**
  > "Shop's identity, addresses, owner and status are DR-STO-2's. Its settings (currencies aside: DRC-3), its plan, features and resource limits are CFG's. In Zid's profile answer, `user` is DR-STO-3's; `user.store.subscription` and its plan policies are DR-CFG-2's."
- **In [`DR-run-sto.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-sto.md) and [`DR-run-ext.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-ext.md):**
  > "The scopes reader returns app scopes and staff permissions together. App scopes are DR-EXT-5's; staff permissions are DR-STO-4's."
- **In [`DR-run-cat.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cat.md) and [`DR-run-inv.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-inv.md):**
  > "A product's or variant's stock fields (stock quantity, stock status, managing stock, backorders, inventory policy) and its cost are INV's. Its identity, options and prices are CAT's."
- **In [`DR-run-cfg.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cfg.md) and [`DR-run-mks.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-mks.md):**
  > "Zid's feature flag `must_use_markets_pricing` is DR-MKS's; the other flags are DR-CFG-3's."

### DRC-5. Blocking: the statements files don't exist, and which rules make them is undecided **[method]**

**Evidence** (facts).
- [`DR-domain.md:34`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-domain.md?plain=1#L34) has the agent read `select/<selection>-<your part>-statements.tsv`. [`select/`](domain/select) holds only money's.
- No sheet says who makes them, or whether `--all-platforms`, rule (b'), applies. [`domain_statements.py`](../../method/domain_statements.py) docstring: "PENDING THE FOUNDER'S GO and not the default".
- Under rules (a) and (b), at this state:

| Part | BigCommerce | WooCommerce | Shopify |
| --- | --- | --- | --- |
| ORD-A | 0 of 35 | 10 of 151 | 17 of 801 |
| ORD-B | 0 of 49 | 0 of 129 | 31 of 1,264 |
| CAT | 0 of 40 | 18 of 141 | 7 of 428 |
| INV | 0 of 21 | 0 of 31 | 6 of 351 |
| CUS | 0 of 36 | 7 of 96 | 27 of 459 |
| STO | 0 of 31 | 0 of 29 | 2 of 817 |
| MKS | 0 of 42 | 0 of 70 | 3 of 434 |
| CFG | 0 of 23 | 0 of 72 | 3 of 1,160 |
| EXT-B | 0 of 38 | 1 of 62 | 2 of 277 |

  Salla and Zid: every row selected. This is the review's last finding, that BigCommerce's emptiness comes from the selection, again.

**Change.** The coordinator runs `domain_statements.py <sel> --part-name <part>` for every part before the run, with or without (b') as the founder rules. Each sheet states which:
> "Statements: `select/<sel>-<part>-statements.tsv`, made by the coordinator under rules (a) and (b)[, and (b')]. It selects none of BigCommerce's statements[, and N of WooCommerce's]. Their cells say what their extract rows hold, not what their statements might."

### DRC-6. Should: "one part of three"

**Evidence.** [`DR-domain.md:3`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-domain.md?plain=1#L3): "A brief for one agent, one part of three." The new sheets have one part each, or two (ORD).

**Change.** "A brief for one agent, working one part of a run sheet."

### DRC-7. Should: "X or Y" records are not named as groupings

**Evidence** (facts). [`DR-domain.md:15`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-domain.md?plain=1#L15): "The run sheet names any record that is a grouping instead." No new sheet does. Yet these pair two things that some platform keeps as separate records with ids:
- DR-ORD-3, the checkout or cart: Shopify's storefront `Cart` and admin `AbandonedCheckout`, both in `ord.tsv`;
- DR-ORD-8, the invoice or credit note;
- DR-ORD-9, the shipping zone and rate;
- DR-MKS-2, the catalog or price list;
- DR-CUS-2, the group or segment;
- DR-INV-3, the transfer, adjustment or count;
- DR-EXT-4, the subscription and its delivery;
- DR-CFG-1, the setting, and DR-CFG-3, the feature and its gate.

*A reading:*
- A query-defined segment and a membership group are the "pairing by name" that [`DR-domain.md:72`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-domain.md?plain=1#L72) forbids.
- DR-ORD-8 risks pairing the store's invoice to its buyer with the platform's bill to the merchant (CM-PLN-004, unselected).

**Change.** In each sheet, mark each such record:
> "(a grouping: each platform's records under it stay apart, joined only on a basis)"

In [`DR-run-ord.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-ord.md) also add:
> "DR-ORD-8 is the store's document to its buyer; the platform's bill to the merchant is not it."

### DRC-8. Should: Shopify's vocabulary, and questions that presume an answer

**Evidence** (facts for the names, *readings* for the lean).
- **Record names that are Shopify's type names:**
  - "selling plan" (`SellingPlan`, [`DR-run-cat.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-cat.md?plain=1#L9)) and "subscription contract";
  - "fulfilment order (the work assigned to a place)" (`FulfillmentOrder`, [`DR-run-ord.md:10`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-ord.md?plain=1#L10));
  - "inventory item" (`InventoryItem`, [`DR-run-inv.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-inv.md?plain=1#L9));
  - "web presence" (`Market.webPresence`, [`DR-run-mks.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-mks.md?plain=1#L9));
  - "catalog or price list" (`Catalog`, `PriceList`);
  - "the organization above the store" ([`DR-run-sto.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-sto.md?plain=1#L9)).

  Design section 3 names the class's items "from what the platforms declare in common" (F2).
- **Questions that presume:**
  - [`DR-run-cat.md:18`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-cat.md?plain=1#L18), "chosen by hand, or by conditions?": the frame of Shopify's `Collection.ruleSet`.
  - [`DR-run-mks.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-mks.md?plain=1#L9), "A value set per market, overriding the store's", and `:18`, "which one wins, and what combines?": they presume an override model.
  - [`DR-run-cus.md:18`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-cus.md?plain=1#L18), "one per store, or one across stores?": a two-way product frame.
  - [`DR-run-sto.md:18`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-sto.md?plain=1#L18), "what can only the owner do?": presumes owner-only actions exist.
  - [`DR-run-inv.md:17`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-inv.md?plain=1#L17), "(available, committed, on hand, incoming, reserved)": Shopify's quantity names, though Salla's inventory answer also holds `committed`.

**Change.**
- After each sheet's table:
  > "Record names are the coordinator's labels, some of them Shopify's type names. Name the class's items from what the platforms declare in common, and give each platform's own name in its cell."
- Rewrite the questions:
  - CAT Q2: "How are products grouped (collections, categories, tags, brands), and what do the records state decides a product's membership?"
  - MKS line 9: "A value the records set per market is a row of [`settings.tsv`](domain/settings.tsv) in the record the setting belongs to."
  - MKS Q2: "Which values do the records let a market set, and what do they state about how a market's value relates to the store's?"
  - CUS Q2: "How do buyers sign in, and what accounts do the records show? What do they state about which stores an account reaches, and with what states?"
  - STO Q2: "Who is the owner on the records, and what do the records state the owner can do that other staff can't, if anything?"
  - INV Q1: "How do the records state stock: per item, per place, and which quantities, by each platform's own names, do they distinguish?"

### DRC-9. Should: MKS's scope for a per-market value

**Evidence.**
- [`DR-run-mks.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-mks.md?plain=1#L9): "a row of [`settings.tsv`](domain/settings.tsv) with its scope `market:<name>`".
- [`EXAMPLE.md:23`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/parts/_template/EXAMPLE.md?plain=1#L23): `scope` is `general` or `market:<name>`, a value holding in one named market (as for Salla's Saudi minimum, [`review/money.tsv`](domain/review/money.tsv) DRR-PAY-21). `setting_scope` ([`EXAMPLE.md:28`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/parts/_template/EXAMPLE.md?plain=1#L28)) is `store`, `market` or `plan`.
- A setting that any market may set isn't one named market's.

**Change.**
> "A value the records let each market set is a row of [`settings.tsv`](domain/settings.tsv) with `setting_scope` `market` and `scope` `general`. `scope` `market:<name>` is only for a value a platform states for one named market."

### DRC-10. Should: CFG's scopes don't fit the closed list

**Evidence.**
- [`DR-run-cfg.md:17`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-cfg.md?plain=1#L17): "at which scope (store, market, location, channel, other)".
- [`EXAMPLE.md:28`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/parts/_template/EXAMPLE.md?plain=1#L28) and [`domain_merge.py:112`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/method/domain_merge.py#L112) allow only `store`, `market` and `plan`.

**Change.** Either the coordinator widens the list (a design change, listed for veto), or Q1 reads:
> "…at which scope the records state. `setting_scope` takes store, market or plan; any other scope a platform states goes in the setting's text and in notes.md."

### DRC-11. Should: who owns the sign-in settings

**Evidence.**
- [`DR-run-cus.md:13`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-cus.md?plain=1#L13): "The store's sign-in settings are DR-CFG-1's."
- [`cus-parts.tsv:12`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/cus-parts.tsv?plain=1#L12) gives CM-CUS-012, "reCAPTCHA at sign-in", to CUS as "DR-CUS-3's setting".
- [`cfg-parts.tsv`](domain/select/cfg-parts.tsv) holds no sign-in capability.
- Salla's `settings-center/settings/customer…` answers are in CUS's extract.

**Change.** Either move CM-CUS-012 to [`cfg-parts.tsv`](domain/select/cfg-parts.tsv), or in [`DR-run-cus.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cus.md):
> "The store's sign-in settings (methods offered, reCAPTCHA, verification codes) are this part's, in DR-CUS-1's [`settings.tsv`](domain/settings.tsv)."

### DRC-12. Should: does each part's capability list fit its records?

Each item is *a reading*, from the capability's own name and note ([`merged/capabilities.tsv`](merged/capabilities.tsv)).

| Part | Lacks | Holds, serving none of its records |
| --- | --- | --- |
| ORD-A | CM-RET-004, the buyer's withdrawal of an order (its Q3, given to ORD-B) | CM-SEL-004, bookings: Salla's booking is a kind of product (CAT) |
| ORD-B | CM-SHP-016, Salla's shipping routes (DR-ORD-9); CM-SHP-012, the fulfilment network (DR-ORD-10); CM-SHP-018, delivery promises | — |
| CAT | CM-CHN-001, sales channels and publishing (Q4: "published"); CM-CHN-004, listings | CM-CAT-012, product cost: DR-INV-4's on Shopify (`InventoryItem`); see DRC-4 |
| INV | — | CM-INV-009, withdrawal priority, which assigns stock to an order's place: [`DR-run-inv.md:13`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-inv.md?plain=1#L13) gives that to DR-ORD (CM-SHP-005 in ORD-B). CM-INV-010, products shown by city: a storefront view |
| CUS | CM-TRU-005 and CM-TRU-006, privacy settings and consent (Q4); CM-B2B-002, companies (business buyers: no hub holds them) | CM-CUS-012: see DRC-11 |
| STO | — | CM-ACC-006 is also CFG's ([`sto-parts.tsv:6`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/sto-parts.tsv?plain=1#L6), [`cfg-parts.tsv:2`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/cfg-parts.tsv?plain=1#L2)): see DRC-4 |
| MKS | CM-CHN-001 (Q1: channels as a market's condition) | CM-MKS-005 and CM-MKS-006 are PAY's too: see DRC-3 |
| CFG | CM-ACC-008, the countries the platform serves (Q3's country gate); CM-API-005, rate limits by plan (Q2) | CM-CNT-002, custom data: merchant-defined fields on any record, not a setting, a plan or a feature |
| EXT-B | CM-API-006, versioning (a subscription's API version, Q1); CM-APP-002, the app store's review before install (Q2) | — |

**Change.** The coordinator settles each row in `-parts.tsv` before the run, as a ruling listed for veto.

### DRC-13. Should: records that no hub holds, though the sheets ask about them

**Evidence** (facts).
- **The channel.** "the channel" ([`DR-run-ord.md:20`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-ord.md?plain=1#L20)), "channel" ([`DR-run-cfg.md:17`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-cfg.md?plain=1#L17)) and "channels" ([`DR-run-mks.md:17`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-mks.md?plain=1#L17)) are asked about. No record holds a channel, and CM-CHN-001 to CM-CHN-006 are in no selection. Shopify's `Publication` and Salla's sales channels have their own places (CM-CHN-001's note).
- **The order's other amounts.** Discounts (CM-MKT-001 to CM-MKT-004), taxes (CM-TAX-001 to CM-TAX-009) and gift cards or store credit (CM-LOY-001, CM-LOY-002) are in no part. ORD's Q1 asks for the order's "amounts".

**Change.** In [`DR-run-ord.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-ord.md):
> "The order's and line's discount, tax and gift-card amounts are fields of DR-ORD-1 and DR-ORD-2, of kind money or relation, naming the target by the platform's own type. The discount, tax and gift-card records themselves are no record of this run: propose them in notes.md."

For the channel: name its owner in one sheet (*a reading:* MKS, beside DR-MKS-3), or have each sheet say "a channel is named by its platform's type in a relation field; propose it in notes.md".

### DRC-14. Should: money's lessons

| Kind | Guarded? Where | Sentence to add |
| --- | --- | --- |
| Joining two things by name | In part: [`DR-domain.md:67`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-domain.md?plain=1#L67) (names) and `:72` (the party who receives). Money's errors were joins of different kinds or purposes (a store wallet with the sales balance; a recorded creator with a permission; an entity with a verification form) | After `:72`: "Join only items of the same kind (a record with a record, a field with a field, a permission with a permission) whose own descriptions state the same purpose and the same party. A balance a platform states is for its own services is not a balance of the merchant's sales." |
| Reading only an array's first element | No. The extract keeps "as first seen" ([`domain_extract.py`](../../method/domain_extract.py) docstring), so its example is one element | After `:32`: "An answer's extract row shows the first value seen, as an example. Where its path runs through an array (`[]`), read the answer at its key, every element, before naming what it holds: one array's elements may be different things (wallets by type, statuses by slug)." |
| A platform contradicting itself, written as agreement | No. [`EXAMPLE.md:10`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/parts/_template/EXAMPLE.md?plain=1#L10) refuses `meanings` below two holders, so a single holder's self-contradiction can't reach `disputed`, though the design's status rule says "between references or within one" | After `:68`: "Where one platform's own sources state different values for one item, cite every one in the cell and the evidence, and say so in the row's text and in notes.md; with two or more holders, write `meanings` `conflict`. Never cite one value and leave the other." For the coordinator: let a single holder's conflict compute `disputed`, or say where it goes **[method]** |
| A list taken as complete when it isn't | In part: `:54` requires a listed list. The WooCommerce topic map was dropped ([`complete-lists.tsv:7-11`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/select/complete-lists.tsv?plain=1#L7-L11)). See DRC-18 | Add to `:54`: "Search the list for the item under any name the platform uses; an item held under another name is held (money: Salla's `payment_actions`)." |
| An item written in two parts | No (DRC-4) | DRC-4's sentence |
| "not held" where the schema holds it | No | After `:35`: "Before writing `not held`, search your part's extract and the platform's skeleton (`extract/skeleton/<platform>.tsv`) for the item under any name: a type your selection didn't name can still hold it. Say in notes.md where you looked." |
| Answers claiming more than their rows hold | In part: `:3` ("stops there") and `:78` (row ids only) | Add to `:78`: "Name the platforms behind each claim; don't state of the class what only some hold. Where a platform's cells are `not held` because none of its statements was selected, say that, not that the platform holds nothing." |

### DRC-15. Should: `Sharrwah's decision` reaches rows

**Evidence** (steering hits, quoted).
- [`DR-domain.md:74`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-domain.md?plain=1#L74): "write `closes_by`, one of `capture`, `law`, `market practice` or `Sharrwah's decision`".
- [`EXAMPLE.md:14`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/parts/_template/EXAMPLE.md?plain=1#L14): "`closes_by` may be `Sharrwah's decision`".
- [`EXAMPLE.md:24`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/domain/parts/_template/EXAMPLE.md?plain=1#L24): "**closes_by:** `capture`, `law`, `market practice`, `Sharrwah's decision`".

*A reading:*
- An agent who classifies a platform item as awaiting "Sharrwah's decision" writes a product frame into a domain row.
- Design section 6 says "The domain's records hold nothing of any product's choices", and that traceability runs only from the decisions to the domain.
- Money wrote none ([`review/money-notes.md`](domain/review/money-notes.md): "Every `closes_by` is `capture`").

**Change.** In [`DR-domain.md:74`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-domain.md?plain=1#L74):
> "write `closes_by` as `capture`, `law` or `market practice`. `Sharrwah's decision` is set only by the coordinator, from the decision side."

### DRC-16. Should: cost, with no measure in any sheet

**Evidence** (facts). No run sheet states its extract size, its statements, its records' count, a budget or a stop point. Measured here:

| Part | Extract rows | Extract MB | Statements (a, b) |
| --- | --- | --- | --- |
| money PAY | 3,058 | 1.4 | 878 |
| money OMM | 3,666 | 1.8 | 528 |
| money EXT | 5,591 | 2.4 | 514 |
| ORD-A | 14,465 | 6.6 | 917 |
| ORD-B | 7,498 | 3.4 | 826 |
| CAT | 7,628 | 3.3 | 676 |
| INV | 2,743 | 1.2 | 399 |
| CUS | 3,868 | 1.7 | 331 |
| STO | 14,008 | 7.9 | 479 |
| MKS | 2,279 | 1.0 | 215 |
| CFG | 21,364 | 10.3 | 298 |
| EXT-B | 9,321 | 5.8 | 406 |

Where the bulk comes from (facts):
- **CFG:**
  - Zid's profile answer: 5,158 rows, repeated in STO;
  - Salla's `user/features`: 5,161 rows;
  - Salla's `dashboard-features`: 4,433 rows;
  - WooCommerce's `settings/general`: 2,485 rows, mostly its country and state option lists.
- **ORD-A:** the two whole Function schemas (`ord.tsv:27-28`, `:*`), 1,025 and 973 rows.
- **ORD-B:**
  - three more `:*` Function schemas (`ord.tsv:61-63`);
  - 1,755 rows of Shopify's `CountryCode`, `CurrencyCode`, `LanguageCode` and `LocalizedFieldKey` values.
- **EXT-B:** the two webhook-subscription answers, 4,492 and 2,960 rows.

*A reading:* `:*` takes every type of a schema, against design section 4, step 3 ("one hop … deeper types come in only through a field of kind relation, money or state").

The ~40M-token estimate is "per record". The sheets hold 31 new record folders over 9 parts. Design section 9 says "15 to 50 million for each later record", meaning a selection. The unit is stated nowhere.

**Change.** Add to each sheet:
> "## Measures
> Extract rows (`--show`): N. Statements: N. Records: N. Estimate for this part: N tokens (unit: this part). The coordinator counts the run with [`method/count_tokens.py`](../../method/count_tokens.py). Stop and report at twice the estimate."

Before the run, the coordinator trims or splits CFG, STO and ORD-A. Two options (*readings*):
- read enum values and `:*` Function schemas as lists, at their keys;
- give one part each of the answers shared by STO and CFG.

### DRC-17. Should: "add to it, rewrite none" on records with open corrections

**Evidence** (facts).
- [`DR-run-ord.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-ord.md?plain=1#L9), [`DR-run-sto.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-sto.md?plain=1#L9) and [`DR-run-mks.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-mks.md?plain=1#L9) say "add to it, rewrite none". [`DR-domain.md:13`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-domain.md?plain=1#L13): "never rewrite or renumber another run's rows".
- The review's corrections stand open on DR-ORD-1 (DRF-ORD-16, DRF-ORD-18, DRF-ORD-19, DRF-ORD-20, DRS-ORD-4 and DRS-ORD-6) and on DR-STO-1 ("An entity record and a verification form are different records").
- DR-STO-1 itself is renamed:
  - [`DR-run-money.md:16`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-money.md?plain=1#L16): "the store's owner and business entity";
  - [`DR-run-sto.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-run-sto.md?plain=1#L9): "the business entity", with the owner moved to DR-STO-3.

**Change.** The coordinator applies the review's corrections to DR-ORD-1, DR-STO-1 and the EXT rows before ORD, STO and EXT run, and renames DR-STO-1's records row. Each sheet says:
> "Money's rows in this folder stand as corrected by [`review/money.tsv`](domain/review/money.tsv)."

### DRC-18. Should: complete lists that aren't **[method]**

**Evidence** (facts; [`complete-lists.tsv`](domain/select/complete-lists.tsv) is being changed).
- **Unreviewed.** The header (`:5-6`) marks the 13 December additions as "the selecting agent's proposals". No sheet says they are unreviewed.
- **"zid OpenAPI set".** It is "the docs.zid.sa pages held, 53 of them". Design section 8 asks for a capture of what the held pages lack. Absence from the held pages is not absence from Zid's API.
- **"woocommerce REST controllers".** It is `includes/rest-api/Controllers/Version*/*.php`. ORD-A itself reads the Store API's schemas ([`src/StoreApi`](https://github.com/woocommerce/woocommerce/tree/11.2.1/plugins/woocommerce/src/StoreApi)), which that glob doesn't reach.
- **"salla dashboard-features".** It is one store's answer (`demo@en`).

**Change.**
- Narrow "zid OpenAPI set" to one held page's own document, by its locator: complete for that operation only.
- Mark the 13 December additions reviewed or remove them before the run.
- In the brief, at `:54`: "A list is complete only for what it lists: one page's operations, one store's answer."

### DRC-19. Note: statement keys that don't resolve

The scratch statements runs report "shopify does not resolve": 27 in ORD-B, 10 in CAT and 7 in CUS. Zid "the quote is on no line" counts 1 to 6 per part. Agents citing those rows fail the check.

**Change.** Fix them, or blank their `cite_key` with a `cite_note`, before the run.

### DRC-20. Note: stale selection headers

Every new selection header says the `topic` and `page` readers are ones "[method/domain_extract.py](../../method/domain_extract.py) reads neither at this commit". [`sto.tsv`](domain/select/sto.tsv) says of `create_roles`: "the extractor reads no rows from it at this commit". With the uncommitted [`method/`](../../method), all three are read: `--show` printed no `not read` line for any part, and STO's extract holds `WC_Install::create_roles` rows.

**Change.** Correct the headers once [`method/`](../../method) is committed.

### DRC-21. Note: "the founder's veto"

Every new sheet's line 3 says "The records are the coordinator's, listed for the founder's veto". [`DR-domain.md:3`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c548009eaaffaae83c2bbefbb84a8e32febf4012/studies/class-model/briefs/DR-domain.md?plain=1#L3) and `:78` say the same. It doesn't reach a row's text, and the check's OUTSIDE pattern would refuse it there.

**Change.** None needed. Moving it out of the agents' text would make the brief match its own line 3.

## What held

- **Coverage.** The eight sheets' records cover all eight hubs named (ORD, CAT, INV, CUS, STO, MKS, CFG, EXT). No record id is given to two new parts.
- **Money's folders.** Each record that extends one (DR-ORD-1, DR-STO-1, DR-MKS-1, DR-EXT-3) is marked "add to it, rewrite none".
- **Extraction.** `--show` runs for every part with exit 0 and no `not read` identifier **[method]**.
- **Keys.** Two rows per platform and surface of ORD-A, CAT, CUS, STO, CFG and EXT-B resolve under `domain_keys.check_key`: all ok.
- **The brief agrees with [`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md)** on the cell form, how-held values, bases, meanings, `closes_by` values, the evidence and key form, and the part folder.
- **The statements selector writes per part** (DRB-1 fixed).
- **Steering.** No sheet or selection names Yemen, a Decision by number, G0–G4 or GM, S-01 to S-11, or T6a. The only hits are DRC-15 and DRC-21. "fake-demo-sharrwah" appears only as a capture store's name in identifiers and keys.
- **The money brief's lessons kept.** The never-by-name rule, the closed bases, absence only against a listed list, and "Not stated is an answer" are all in the brief.
