# Inspection of the run brief for the domain's first record, money (13 December 2026)

**What this is:** an inspection, before any agent runs, of [`studies/class-model/briefs/DR-domain.md`](briefs/DR-domain.md) (written at [`d357efa7`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/d357efa720980729e3b5a08b75df82227e4fb80d), the HEAD inspected). It is read against what governs it:
- its design, [`studies/class-model/briefs/DR-domain-design.md`](briefs/DR-domain-design.md);
- [`PLAN.md`](../../PLAN.md#3-who-does-what), section 3, "**Agents.**" (line 79, with the rule on quoting at line 83), and Stage 4A, "The domain's records, before GM" (lines 233 to 244);
- the tools the brief tells agents to run: [`method/domain_statements.py`](../../method/domain_statements.py), [`method/check_domain.py`](../../method/check_domain.py), [`method/domain_keys.py`](../../method/domain_keys.py), and [`method/domain_merge.py`](../../method/domain_merge.py), which the check imports;
- the template [`studies/class-model/domain/parts/_template/`](domain/parts/_template), and the inputs [`select/money.tsv`](domain/select/money.tsv), [`select/money-statements.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/studies/class-model/domain/select/money-statements.tsv), `extract/<platform>.tsv`, `extract/skeleton/<platform>.tsv` and [`matrix.tsv`](domain/matrix.tsv).

The inspector wrote none of it, and changed no file except this one. Every command that would write ran on scratch copies under `/tmp/claude-0/s/175695490003/scratchpad/inspect-drb/`: a domain folder with parts `t1` to `t8`, and a copy of [`method/`](../../method) and [`studies/`](..) at `repo/`, for the statements selector. Python ran as `python3 -I`. Line numbers are at [`d357efa7`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/d357efa720980729e3b5a08b75df82227e4fb80d): "brief:" is [`DR-domain.md`](briefs/DR-domain.md), "design:" is [`DR-domain-design.md`](briefs/DR-domain-design.md). `git status` was clean at the end.

**Marks.** Each claim is marked *fact* (checked here, with its file and line or a command) or *reading*.
- **Must fix:** agents would write wrong rows, lose each other's work, presuppose an answer, or fail the check while following the brief.
- **Should fix:** the result would be less consistent, harder to check, or more costly than it needs to be.
- **Note:** for the record.

**What holds** (facts):
- **The path works end to end.** A record of one field held by Shopify and Salla (`DR-PAY-1`, `DRF-PAY-1`: `OrderTransaction.amountSet` beside Salla's `GET /transactions Transaction.total.currency`, basis `declared meaning`, meanings `same`) passes `check_domain.py --part` with 0 problems, quote check included. On the scratch folder, the merge computes `fields DRF-PAY-1 established` and `records DR-PAY-1 inferred`, and the full check passes.
- **The tests pass.** [`test_domain_check.py`](../../method/test_domain_check.py) ("all domain_merge and check_domain tests pass") and [`test_domain_statements.py`](../../method/test_domain_statements.py) ("all domain_statements tests pass").
- **The selector reproduces the committed file.** `domain_statements.py money`, with no `--part`, rewrites [`select/money-statements.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/studies/class-model/domain/select/money-statements.tsv) byte for byte (`cmp`: same).
- **The quotes are faithful where they quote.** The cells, "An instance is not a list", the bases, the naming rule and the grain match design:72–78, 46, 100–103, 108 and 132.

**In one paragraph** (*a reading*). The brief has the right shape, and the tools hold up on a correct record. But three agents following it at once would overwrite one another's statements. Their capabilities would be set by a rule that can't reach payouts, fees, onboarding, cash on delivery or app charges, which are the places where Salla and Zid hold most on money. Their five questions are the founder's open Decision 1 and Decisions 2 to 12, in the decision's own words, with Shopify's vocabulary for providers and examples taken from single platforms. Much of what the check enforces is missing from the brief:
- the form of an evidence entry;
- the closed lists' literal values;
- that a cell must contain its evidence item;
- how to cite a statement;
- where qualities go, which the brief gets wrong;
- that `notes.md` may name only its own folder's ids.

Agents would learn these by failing the check, or would write around them. The split leaves events, refunds, payment states, payout destinations and verification each to two or three parts, with no owner named.

## The findings at a glance

| Id | Severity | In one line |
| --- | --- | --- |
| DRB-1 | must fix | [`domain_statements.py`](../../method/domain_statements.py) writes one shared file, [`select/money-statements.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/studies/class-model/domain/select/money-statements.tsv), whatever `--part` is: each part's run overwrites the last (tested) |
| DRB-2 | must fix | The `cap_ids` rule can only reach 14 capabilities. None of them is payouts, fees, onboarding, funds holding, third-party providers, cash on delivery or app charges, where Salla and Zid hold most |
| DRB-3 | must fix | The five questions and the part table presuppose: Q1 is Decision 1's own question, Q2 a point where merchant of record changes, Q3 Shopify's vocabulary, Q4 and Q5 single platforms' answers |
| DRB-4 | must fix | What the check enforces on a row is not in the brief: the evidence entry's form, the item inside the cell, and the closed lists' literal values. The template has headers only (tested) |
| DRB-5 | must fix | A statement can't be cited as the brief implies: its key fails the check, and the route to a key that passes goes through files the brief doesn't name, with an off-by-one (tested) |
| DRB-6 | must fix | Qualities: `qualities.tsv` in the part folder fails the check and the merge, contradicts the design, and has no format (tested) |
| DRB-7 | must fix | The split names no owner for shared items: events, refunds, payment states, payout destination and verification, payment methods, currency. An event can't be written on another part's record (tested) |
| DRB-8 | must fix | `notes.md`, as the brief places and uses it, fails the check: it names the part's other records, and "open" answers name rows that aren't open (tested) |
| DRB-9 | must fix | "You may create several" records, with no rule for what a record is. Item ids numbered per record pass `--part` and collide at the merge (tested) |
| DRB-10 | should fix | "The market's payment assignment" is presupposed. Shopify's `Market` has no payment field at 2026-10, and no other platform's market source is selected |
| DRB-11 | should fix | Selection gaps: app charges, `Refund`, `TenderTransaction`, scopes and permissions, the owner's entity lists. The payments-apps and functions schemas give the selector no identifier |
| DRB-12 | should fix | Step 2's filter, "`source` or `item` is one of your identifiers", matches none of the extract's forms exactly |
| DRB-13 | should fix | "payouts or settlements" pairs Salla's dropshipping settlement, paid to a partner, with payouts: the pairing inspection DR-5 removed |
| DRB-14 | should fix | "absent from a complete list": no list is named complete, and the check accepts any one row of a list as evidence of absence (tested) |
| DRB-15 | should fix | Fidelity: rules left out (the description that `declared meaning` needs, which bases can establish, "which wait for a later record"), one added unmarked, and step 4 misdescribed |
| DRB-16 | should fix | [`python3 -I method/domain_merge.py`](../../method/domain_merge.py) fails with `ModuleNotFoundError`, so the coordinator's merge doesn't run as documented |
| DRB-17 | note | "DR-PAY", "DR-OMM", "DR-EXT" at brief:66 read as record ids, and `DR-OMM-<n>` is not a valid id |
| DRB-18 | note | `money.tsv`'s `named_in` line numbers point to the design at [`d217c034`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/d217c034ee7b6ea73242f484970e6e1d42cc8683), not at HEAD |
| DRB-19 | note | Volume: most of what rule (b) and some extract sources bring is not money. The selection's flagged readings are sound |

---

## Must fix

### DRB-1. The statements selector writes one shared file, and each part's run overwrites the last.

**Found** (facts).
- **The brief** has each part run [`python3 -I method/domain_statements.py money --part studies/class-model/domain/parts/<record id>`](../../method/domain_statements.py) (brief:21). It says the tool "writes the model's own statements for that record" (brief:22), but not where.
- **The tool** always writes `studies/class-model/domain/select/RECORD-statements.tsv` and `RECORD-misses.tsv`, that is [`select/money-statements.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/studies/class-model/domain/select/money-statements.tsv) for all three parts. `--part` changes only which capabilities are read (`domain_statements.py:202–205`, `:174`).
- **Tried on the scratch copy:**
  1. A run with `--part …/DR-PAY-1` (cap_ids `CM-PAY-020;CM-PAY-005`) left 82 `CM-PAY-005` rows in the file.
  2. A run with `--part …/DR-EXT-1` (cap_ids `CM-API-010`) then replaced the file (md5 `9744a8c3…` became `6fd14dfc…`). `CM-PAY-005` was gone, and `CM-API-010` had grown from 2 to 37 rows.
- **The outputs land in a tracked file** in [`select/`](domain/select), outside every part folder, which the brief doesn't name as an output. The committed [`money-statements.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/studies/class-model/domain/select/money-statements.tsv) is the coordinator's run without `--part`.

**Why it matters** (*reading*). With up to four agents at once ([PLAN.md](../../PLAN.md):82), whichever part runs last decides what the others read if they reopen the file. A part that reads the file after another part's run states rules and actors from the wrong capabilities' statements, without knowing it. The committed input is also changed.

**Fix.**
- Give the selector an output path: `--out <part folder>/statements.tsv` and `misses.tsv`, or write into the `--part` folder by default.
- Have the merge ignore those two files, or name them in `domain_merge.FILES` as non-row files.
- Say in the brief where they land, and that [`select/`](domain/select) is not written.

### DRB-2. The rule for `cap_ids` can't reach the capabilities money's questions need.

**Found** (facts).
- **The rule.** The brief: "Set `cap_ids` from statements that name the record's own identifiers exactly, never from a capability's name" (brief:23; design:127). Statements are selected by identifier under rule (a), which uses every identifier of `money.tsv` whatever the capabilities. So the capabilities the rule can reach are those of rule (a)'s rows.
- **What rule (a) reaches.** In the committed [`money-statements.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/studies/class-model/domain/select/money-statements.tsv), its 40 rows fall in 14 capabilities: CM-API-008, API-010, APP-005, AUT-001, MKS-005, MKT-001, NTF-004, ORD-001, ORD-003, ORD-015, PAY-001, PAY-020, RET-002 and TRU-003 (`awk -F'\t' '$5=="identifier"{print $1}' … | sort | uniq -c`).
- **What is out of reach.** None of the following is reachable, though [`merged/evidence.tsv`](merged/evidence.tsv) holds Salla and Zid rows on each:
  - CM-PAY-005, payouts: Salla 43, Zid 39;
  - CM-PAY-007, fees: 15 and 11;
  - CM-PAY-003, onboarding and verification: 37 and 15;
  - CM-PAY-002, the platform's own payment service: 29 and 50;
  - CM-PAY-004, holding funds: Salla 8;
  - CM-PAY-006, reserves: 3 and 7;
  - CM-PAY-011, third-party providers: 29 and 14;
  - CM-PAY-029, cash on delivery: 40 and 24;
  - CM-APP-003, app charges: 67 and 8.
- **So rule (b) never selects them.** Rule (b) adds "every statement of Salla and Zid on the record's capabilities" (brief:22), so these rows, the regional witnesses for questions 1, 4 and 5, are never selected.
- **The first run is circular.** `--part` exits when [`records.tsv`](domain/records.tsv) has no `cap_ids` (`domain_statements.py:183–184`: "write [records.tsv](domain/records.tsv) first, or pass --areas"). The brief asks for `cap_ids` first (brief:21) and takes them from statements (brief:23). The one file holding statements before an agent's run, the committed [`money-statements.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/studies/class-model/domain/select/money-statements.tsv), is not among the files the brief names.

**Why it matters** (*reading*). The rule of two needs Salla or Zid beside Shopify. The questions on payouts, fees and holding funds would be answered without the regional statements that exist, so those rows come out `open` or Shopify-only. This is F2, the risk the design guards against (design:248).

**Fix.**
- Let `cap_ids` also come from the capabilities whose cells hold the record's selected sources, such as `/admin/v2/store-wallet/*` and Zid's `zidpay/*`, through [`merged/interfaces.tsv`](merged/interfaces.tsv) or the cells' keys. Otherwise the coordinator sets each part's `cap_ids` for money, PAY-002 to 007, 011, 029 and APP-003 among them, marked as a ruling for the founder's veto ([PLAN.md](../../PLAN.md):83).
- Name the committed [`money-statements.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/studies/class-model/domain/select/money-statements.tsv) as the input for the first `cap_ids`, or have the brief start with `--areas PAY` and narrow from there.

### DRB-3. The five questions, and the part table, lean toward answers.

**Found** (facts, then readings).
- **Q1 is the founder's open decision, in its own words.** The brief's Q1 is "Between the buyer's payment and the merchant's payout, who holds the funds?" (brief:60). Decision 1 is "who holds sellers' money between the buyer's payment and the seller's payout?" ([`founder-decisions.tsv`](../../founder-decisions.tsv), 2026-10-25, G1).
  - Q4 and Q5, on payout timing and what is deducted "from whose money", follow Decisions 2 to 12: "who settles, pays out, collects and deducts … payout timing; deducted or billed apart" (same file).
  - `STATE.md:67–69` says T6a, a change to Decision 1 the founder is weighing, "waits on" this brief.
  - The brief says nothing from the founder's files steers the reading (brief:3), yet its questions are the decision's frame. They are not quoted from any source, and not marked as the coordinator's rulings ([PLAN.md](../../PLAN.md):83).
- **Each question leans** (*readings*):

| Where | Phrase | What it presupposes | Neutral wording |
| --- | --- | --- | --- |
| brief:60 (Q1) | "Between the buyer's payment and the merchant's payout, who holds the funds?" | that every route has a payout, and that one party "holds" the funds between: a judgement schemas rarely state, which invites readings presented as answers | "For each payment route a platform's records show, what do they state about the money's path from the buyer to the merchant: which records it passes through, whose account or balance they name, and which events mark each step? Where they state nothing, say so." |
| brief:61 (Q2) | "Where does the merchant stop being the merchant of record, and who becomes it?" | that the merchant is merchant of record by default, and that there is a point where it changes | "What do the platforms' records state about an order's merchant of record: which field or statement names it, what it can be, and under what stated conditions it is someone other than the store?" |
| brief:62 (Q3), brief:11 | "its contract, its sessions and states"; "the payments apps, their sessions and states" | Shopify's model of the payments app (`PaymentSession`, `CaptureSession`) as the class's | "What does each platform hold on how a payment provider other than the platform connects: what the platform sends it, what it calls or reports back, what states the platforms record for that exchange, and with what authority?" |
| brief:63 (Q4), brief:10 | "a business entity, a verification, a threshold"; "The owner's business entity, which payouts go to, and the verification that gates payouts" | the expected answers, each from one platform: Shopify's `ShopifyPaymentsPayout.businessEntity`, Salla's `store_documents_required` and 100 SAR threshold | "Where the platforms' records show payouts: what they are paid to, on what schedule, and what conditions the platforms state before one is made." Part table: "the owner's records that payments or payouts name, and any condition the platforms state on them" |
| brief:64 (Q5), brief:9 | "What does the platform deduct, from whose money"; "The fees deducted, and from whose money" | that fees are deducted from the merchant's money, not billed apart (the founder's Decision 1, default 2, turns on that difference) | "What charges do the records show on the money's path (fees, app charges, others): what amount each applies to, and how each is collected?" |
| brief:10 | "and merchant of record (`DR-ORD-`)" | that merchant of record is a property of the order (Shopify's `Order.merchantOfRecordApp`) | "any statement of the merchant of record, on whichever record a platform places it" |

**Why it matters** (*reading*). The agents' readings will be read by a coordinator preparing a decision the founder is weighing. Questions in the decision's own frame, with one platform's answers as examples, invite rows that fit the frame. They also invite "who holds the funds" answers where the schemas state nothing, and an agent's reading there becomes an answer to a decision.

**Fix.** Take the neutral wordings above, or quote the questions from their source and mark them as the coordinator's, listed for veto. Add one line: "An answer says what the records state, and stops there. 'Not stated' is an answer."

### DRB-4. Much of what the check enforces on a row is not in the brief, and the template shows only headers.

**Found** (facts).
- **The template** (`parts/_template/*.tsv`) holds one header line per file and no example row. "as `…/_template/` shows" (brief:13) shows no id.
- **The evidence column's form is not given.** `check_domain.py:57–65` requires `<platform> <item> <- <key>` entries joined by ` ;; `. Neither the brief nor the template states it. Only `domain_merge.py:25–26` does, and the brief doesn't name that file.
- **The item must appear inside the cell's value.** `check_domain.py:274–275` requires it. The brief says only "`<the platform's own value> | <how held>`" (brief:35).
  - Tried (`t0`): a records row whose Salla cell was `Transaction | stated in a complete list`, with evidence item `GET /transactions Transaction`, failed: "evidence item 'GET /transactions Transaction' is not in salla's cell ('Transaction')". It passed once the cell held the extract's item verbatim.
- **The closed lists' values are not given.** The check holds them literally (`domain_merge.py:63–64, 86–92`; `check_domain.py:236–243`):
  - `kind`: value, relation, money, state;
  - rules' `kind`: invariant, policy, bound, exception;
  - `actor`: buyer, merchant, staff, app, partner, platform, outside party;
  - `setting_scope`: store, market, plan;
  - `binding_time`: build, market setup, store setting;
  - `scope`: `general` or `market:<name>`;
  - `closes_by`: `capture`, `law`, `market practice`, `Sharrwah's decision`.

  The brief gives only `closes_by`, and in other words: "a capture, law, a market's practice, or Sharrwah's own decision" (brief:55).
  - Tried (`t8`): `closes_by` written as "a market's practice" failed: "not one of ['capture', 'law', 'market practice', \"Sharrwah's decision\"]".
- **The records row is not explained.** A records row carries cells, `basis`, `meanings` and evidence like any other. With two holders it needs a basis and meanings (`check_domain.py:250–255`). The brief says only that the row holds the root types and `cap_ids` (brief:21).
- **`vp_id`, `binding_time` and `settled_when` are not explained.** The agents have no source for a subject's variation points (brief:3), so they can only leave them empty. The brief doesn't say so.

**Why it matters** (*reading*). Each agent learns the form by failing the check, or reads [`domain_merge.py`](../../method/domain_merge.py), which is outside its files. Where a failure message gives no fix, agents will vary. A cell's value written as a reading ("Transaction") instead of the platform's item, or `closes_by` in prose, costs a round each, three agents over.

**Fix.** Add one filled example row per file to the brief, or a [`_template/EXAMPLE.md`](domain/parts/_template/EXAMPLE.md) the brief names. Write the `t0` record above, corrected, as the example. List each closed column's literal values, and the evidence form with the rule that the item appears verbatim in its cell. Say that `vp_id`, `binding_time` and `settled_when` stay empty in this run.

### DRB-5. A statement can't be cited as the brief implies, and the route to a citable key is undocumented.

**Found** (facts).
- **What the brief says of statements.** They "carry the rules, actors and states the schemas don't" (brief:23).
- **The selector gives model keys.** It gives each statement a model evidence key: `SA-E-17608c24`, `SA-C-110/decides/SA-S-2106`, `ZD-C-004/where/ZD-S-0557` ([`money-statements.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/studies/class-model/domain/select/money-statements.tsv), column `key`).
- **The check refuses them.** It accepts only a repository citation form (`domain_keys.py:102–103`, `check_key` at `:282–286`).
  - Tried (`t4`): a rule whose Zid evidence was `zid ZD-C-004/where/ZD-S-0557 <- ZD-C-004/where/ZD-S-0557` failed: "the key is not in a citation form this check reads".
  - A rule from Salla's wallet answer (`$.data.payout_schedule_messages.epayment`, keyed as its extract row is) passed.
- **A route exists, but the brief gives none.** The held entries give a statement's source and locator: [`held/salla/entries.tsv`](held/salla/entries.tsv) gives `SA-E-17608c24` as [`observed-sa@b0bd0b163:structures/salla/docs-event-lists/conditional-webhooks/items.jsonl`](https://github.com/Hamza-ye/observed-sa/blob/b0bd0b16355f5a7de0358db4895f3e77c2e1fc96/structures/salla/docs-event-lists/conditional-webhooks/items.jsonl), `line 30`. Translated, it passes, but only from 0: locator `/29` resolves, while `/30` fails "the value does not name category.updated" (`check_key` on both).
  - The brief names neither `held/*/entries.tsv` nor the concern map's statements, which the `SA-C-`/`ZD-C-` keys resolve to.
  - [`domain_keys.py`](../../method/domain_keys.py)'s docstring, which the brief does name (brief:25), says a JSON Lines locator counts lines "from 0". It doesn't say that the held entries count from 1.

**Why it matters** (*reading*). Rules and actors, the part of the record the schemas don't hold, come mostly from statements. Without a stated route, agents will try statement keys and fail. Some will hunt sources outside their files (an unbounded read), some will miss by one line, and some will drop the rule.

**Fix.** Either let the check accept a model evidence key for statement-sourced cells, resolved through [`class_slice.py`](../../method/class_slice.py) as the selector already does (`domain_statements.py:86–97`). Or have the selector write each statement's citation key, translated, in a column of its output. Then say in the brief which column to cite.

### DRB-6. Qualities: the brief's file fails the check and the merge, contradicts the design, and has no format.

**Found** (facts).
- **The brief and the design disagree.** The brief: "write them in your folder's `qualities.tsv`, with your record's id" (brief:53). The design: "They go into the qualities pass's files with the record's id, so a quality has one home" (design:134). The qualities pass's files are `studies/class-model/qualities/<platform>/<part>.tsv`, with their own checker ([`method/ql_qualities.py`](../../method/ql_qualities.py), docstring), and [`merged/qualities.tsv`](merged/qualities.tsv).
- **The file fails.** Tried (`t1`): a `qualities.tsv` in a valid part folder failed `check_domain.py --part`: "[parts/DR-PAY-1/qualities.tsv](domain/parts/DR-PAY-1/qualities.tsv): not one of the domain's files (records, …, depends)". The merge would refuse every part for the same reason (`domain_merge.py:188–190`).
- **No format is given.** The template has no such file.
- **No home is given for fees.** The plan and the qualities tool say "a price, a fee or a rate charged [is] never a quality" ([PLAN.md](../../PLAN.md):231; [`ql_qualities.py`](../../method/ql_qualities.py), QL-R1), yet Q5 asks about fees.

**Fix.** Follow the design. Either name the qualities pass's file and its columns, and how a record's id is carried, or let the merge accept a `qualities.tsv` with stated columns and hand it to the qualities pass. Say where a fee goes: a [`rules.tsv`](domain/rules.tsv) row of kind `policy`, or a settings row. The founder's plan says the plans' terms.

### DRB-7. The split names no owner for items two or three parts will each write.

**Found** (facts, then readings).
- **Every part keeps every file.** Every record folder has [`events.tsv`](domain/events.tsv), [`states.tsv`](domain/states.tsv) and the rest (template). A part writes only its own record's rows: `record` must be the folder's id (`domain_merge.py:204–207`).
  - Tried (`t6`): an EXT part writing an event on `DR-PAY-1` failed: "DRE-EXT-1 names record DR-PAY-1: a part writes only its own record's rows". So an event reporting PAY's or ORD's state can only be written twice, once in EXT's record and once in the owner's, or tied by free text in `transition`.
- **Overlaps in the brief's own words** (brief:9–11, 66):
  - **Events and topics.** EXT covers "the events and webhook topics that report money and its states". PAY and OMM records have their own [`events.tsv`](domain/events.tsv), and `money.tsv` selects deliveries (`orders/paid`, `order_transactions/create`, `refunds/create`, Salla `order.updated`) named "the money-bearing parts of the order" (`money.tsv:21–25, 43–44`).
  - **Refunds.** PAY covers transactions (Salla `Transaction.status` = `refunded`, `partial_refunded`; extract). OMM covers the order's totals (`Order.totalRefundedSet`, `Order.refunds`). EXT covers `RefundSession` and `refunds/create`. WooCommerce's two refund controllers (`money.tsv:58–59`) have no part.
  - **Payment state.** Shopify `OrderTransaction.status` (PAY), `Order.displayFinancialStatus` and Zid's order `payment_status` (OMM), and `PaymentSession` states (EXT).
  - **Payout destination and verification.** Q4 goes to both PAY and OMM. PAY: "payouts … with their destination". OMM: "The owner's business entity, which payouts go to, and the verification that gates payouts". Salla's `store_validation` sits inside the wallet summary that PAY reads.
  - **Payment methods and gateways.** Salla `/payment/methods`, Zid 040 and 029, WooCommerce gateways, and BigCommerce gateways and providers could go to PAY ("a third-party provider"), EXT ("how a payment provider plugs in") or MKS (assignment).
  - **Currency.** PAY's "every amount's currency", while OMM's money fields carry it too.
  - **Unassigned.** Disputes (`ShopifyPaymentsDispute` is in the extract) and the payment customization function have no part.
- **The selection has no part column** (`money.tsv:6`). "Take the ones your part covers" (brief:17) leaves each identifier's part to each agent's reading.

**Why it matters** (*reading*). Two agents will write the same item under two ids, as `DRE-EXT-n` and `DRE-PAY-n` for `order_transactions/create`, possibly with different bases and meanings, and so different statuses. Others will fall between parts. Q1 and Q4 get two independent answers each, with nobody named to reconcile them.

**Fix.**
- Add a `part` column to [`select/money.tsv`](domain/select/money.tsv), set by the coordinator.
- State one owner per shared kind of item:
  - every event and topic in EXT, with `transition` naming the state's id (`DRS-PAY-n`), and the owner part writing no [`events.tsv`](domain/events.tsv);
  - the order's refund totals in OMM, refund transactions in PAY, and refund sessions in EXT;
  - payout destination and its conditions in PAY, and the entity's own fields in OMM.
- Say that the coordinator reconciles the two answers to Q1 and Q4.

### DRB-8. `notes.md`, as the brief places and uses it, fails the check.

**Found** (facts).
- **The other records' ids fail.** The brief puts one `notes.md` "in the folder of its first record" (brief:31). It asks for "each record's root types" (brief:75), which means naming the part's other records. The check reads a part's notes against that part's rows only (`check_domain.py:316–319`, with `only=[part]`).
  - Tried (`t2`): notes in `DR-PAY-1` naming `DR-PAY-2`, which has its own valid folder, failed: "names DR-PAY-2, which no row holds".
- **The "open" convention fails.** The brief: "Where your rows can't answer, the answer is 'open', with the row that says why" (brief:58). The check requires every id in a sentence with "open" to be a row whose computed status is `open`, and any such sentence to name an id (`check_domain.py:146–151`). Tried (`t3`):
  - "Who holds the funds: open; DRF-PAY-1 shows only the currency." failed: "says DRF-PAY-1 is open … but its row is established";
  - "Questions left open: none." failed: "an open item only in prose".
- **Other uses of the word fail too** (*reading*): a platform's enum value or state written as "open" in prose.

**Fix.** Either have the check read a part's `notes.md` against all the parts of the run, or tell the agents to keep one `notes.md` per record. Tell them that "open" in `notes.md` names only rows whose status is open, and to write "not answered by these rows" otherwise.

### DRB-9. "You may create several" records, with no rule for what a record is, and ids that collide only at the merge.

**Found** (facts).
- **No criterion for a record.** "Each record you create gets its own folder …, and you may create several" (brief:5). The design reads "six hub records and three mechanisms" (design:10; [PLAN.md](../../PLAN.md):234–235). Nothing says when money is one record (`DR-PAY-1`) or several (transaction, balance, payout).
- **Ids collide only at the merge.** "Number each hub's records from 1" (brief:13). Nothing says whether a record's item ids (`DRF-PAY-<n>`) are numbered per record or per hub, and they must be unique across parts (`domain_merge.py:212–215`).
  - Tried (`t7`): `DR-PAY-1` and `DR-PAY-2`, each with a `DRF-PAY-1`, passed `check_domain.py --part` alone (0 problems each). The merge then refused both: "id DRF-PAY-1 is also in parts/DR-PAY-1".
- **Later stages are not said.** OMM writes `DR-ORD-1`, `DR-STO-1` and `DR-MKS-1` now. The order, the owner and the market run later (design:158–161). Nothing says whether they extend these folders or add `DR-ORD-2`, which would give the order two records, one of them a money slice.

**Why it matters** (*reading*). Three agents would carve money differently, and their records would be compared across platforms at different grains. The collision shows only after the run, at the coordinator.

**Fix.**
- State the record grain: one record per hub in this run, with sub-entities as fields of kind relation; or a closed list of records per part, set by the coordinator.
- Say that item numbers run per hub across all its records.
- Say that `DR-ORD-1`, `DR-STO-1` and `DR-MKS-1` are the order, the owner and the market records themselves, begun with their money fields and extended in place later.

---

## Should fix

### DRB-10. "The market's payment assignment" is presupposed, and no market source on any platform carries it.

**Found** (facts).
- **No field on Shopify's `Market`.** At [`admin-graphql-schema/2026-10`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10), `Market` has 28 fields in the extract (`assignedCustomization` to `webPresences`; `awk … $4 ~ /^Market\./`). None names a payment method, a payment provider or a business entity.
- **The only statement is elsewhere.** It is in `BusinessEntity`'s description: "`Market` objects can be assigned to a business entity to determine payment processing and `Order` attribution" (extract row `BusinessEntity`). That record is `DR-STO`, not `DR-MKS`.
- **No other market source is selected.** `money.tsv` selects none: Salla's `settings-center` (Markets, design:38) is not in it (`grep … | wc -l` → 0). `Market` is taken at 0 hops (`money.tsv:16`).

**Fix.** Word OMM's market item as "any relation the platforms state between a market and payment processing or payment methods". Select the market sources the design names (Salla `settings-center`, `dashboard-countries`). Allow the row to say not held.

### DRB-11. Selection gaps for the parts' own questions.

**Found** (facts, compared with design section 5 at design:151–156, and section 2).
- **Q5, app charges (PAY).** `AppSubscription`, `AppUsageRecord` and `AppPurchaseOneTime` are in the Shopify skeleton (7, 4 and 4 rows), and 0 rows of each are in the extract. They are not relation targets of any selected root, so brief:19's "one hop away" bound keeps them out. CM-APP-003 is out of reach too (DRB-2).
- **Types not extracted.** `Refund` (`Order.refunds`) and `TenderTransaction` (its delivery is selected) have 0 extract rows each (skeleton: 16 and 5).
- **EXT's authority.** Nothing on scopes or permissions is selected (`money.tsv`). Shopify's 174 scopes are skeleton rows only (`permission list`, `dev-dashboard-scopes`). Salla's `staff-permission-groups`, Zid's `store-permissions` and WooCommerce's capabilities (design:37–40) are not selected. Salla's operation scopes are extracted only for the selected operations.
- **The owner's entity (OMM).** Shopify's `business-entity-types` (237) and BigCommerce's `contracting-entities` (design:37, 41) are not selected.
- **No identifier for the selector.** The payments-apps and functions schemas, and every `topics all` row, give the selector nothing. The run prints "selection rows naming no identifier: 8 (shopify gql …payments-apps-graphql-schema/2026-10:*; …functions-graphql-schema/payment_customization/2026-10:*; shopify topics all; salla structure-answer …kyc-schema…; …)". So `PaymentSession`, `CaptureSession`, `RefundSession` and `PaymentCustomization` select no statement for EXT.
- **Against design section 5.** Shopify's payments, payouts, balance, Order, `BusinessEntity` and payments apps are covered. So are Salla's Transaction, Settlement, store wallet and kyc; Zid's ZidPay transactions, deposits and kyc; and WooCommerce's refunds, gateways and WooPayments answers. The Market's payment assignment is not (DRB-10).

**Fix.** Add these identifiers, each with its part:
- the app-billing types, `Refund` and `TenderTransaction`;
- the scope and permission lists;
- `business-entity-types` and `contracting-entities`;
- the payments-apps types by name.

Then re-extract, and rerun the selector.

### DRB-12. Step 2's filter matches none of the extract's forms exactly.

**Found** (facts). Brief:18: "the rows whose `source` or `item` is one of your identifiers". The extract's forms are these:
- **Shopify.** The identifier `structures/shopify/admin-graphql-schema/2026-10:Order` is held as source [`admin-graphql-schema/2026-10`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10) and items `Order.additionalFees` and so on. Hop types such as `ShopifyPaymentsBankAccount` and `BusinessEntityAddress` match neither.
- **Zid.** `040-docs.zid.sa` is held as source [`20261012T045101Z-q1-zid-sources/items/040-docs.zid.sa`](../../evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/040-docs.zid.sa).
- **Answers.** Salla's are held as source `<run id>` and item `GET api.salla.dev/… $.data…` (a prefix).
- **Topic lists.** `topics all` means every row of each topic list: 329 Shopify topic rows and 276 Salla rows.

**Fix.** Add an `identifier` column to `extract/<platform>.tsv`, holding the selection's identifier each row came from, hops included. Or state the matching rule: prefix on `item`, suffix on `source`, and hop types through the root's relations.

### DRB-13. "payouts or settlements" puts back the pairing inspection DR-5 removed.

**Found** (facts).
- **The phrase.** Brief:9: "Balances, and payouts or settlements with their destination and timing".
- **What Salla's settlement is.** Its `/settlements/instant` is "allowed only for dropshipping applications". It "temporarily withhold[s] a specific amount of money … from the Merchant's wallet", and its status `settled` is "when money is successfully transfered to the Partner" ([`extract/salla.tsv`](domain/extract/salla.tsv), `GET`/`POST /settlements/instant`).
- **Already decided.** The design records that "section 8 no longer pairs settlements with payouts" (design:282, DR-5).

**Fix.** Write "balances; payouts; and any other movement of the merchant's funds to another party, each as its platform describes it".

### DRB-14. "absent from a complete list" has no criterion, and the check doesn't test it.

**Found** (facts).
- **No list is named complete.** The brief quotes the six values of how held (brief:35–41), but names none of the lists as complete. [`matrix.tsv`](domain/matrix.tsv) has no column for completeness (its header: `platform … item entries default`).
- **The check accepts any one row as evidence of absence.** Tried (`t5`): a Zid cell `docs.zid.sa webhooks (070) | absent from a complete list at its commit`, cited by the list's row for `order.create`, passed with 0 problems. Per [`check_domain.py:276`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0befb056c27e666bb7a7b2e0ec8d2bd6cb2dae76/method/check_domain.py#L276), an absent cell's item "is the list", and nothing checks completeness or absence.
- **Absence decides status.** A Salla or Zid absence makes a row `varies`; with no holder, `absent` (design:91, 94).

**Fix.** Have the coordinator name the complete lists for money, such as Shopify's topic enum, Salla's three event lists, Zid's webhooks page and the WooCommerce topic map, or else mark absence as a reading listed in `notes.md`. Have the check require that an absent cell's key cites a whole list, and that the list doesn't name the item.

### DRB-15. Fidelity: rules left out, one added unmarked, and step 4 misdescribed.

**Found** (facts).
- **Left out:** "On a `declared meaning` row, each holder's evidence item must carry its description, checked by script" (design:93).
  - The brief's quote of the basis says the descriptions are "quoted in the row" (brief:47, design:102), but no column holds them. The check takes them from the evidence item's extract row or source (`check_domain.py:167–176`).
  - Salla's `GET /transactions Transaction.status` has an empty description in the extract (`grep -c` → 1). A `declared meaning` row on it fails.
- **Left out:** "Only the first three can make a row established" (design:105).
- **Left out:** "The record names which of T6a's questions this step answers, and which wait for a later record" (design:157). The brief has "open" instead (brief:58).
- **Added unmarked:** "Never join two platforms' items because their names look alike" (brief:50) is the brief's own wording, not marked as such ([PLAN.md](../../PLAN.md):83). It is consistent with design:33 and 250.
- **Misdescribed:** "the ones that name your identifiers in code form" (brief:22). The tool matches every identifier of `money.tsv`, not the part's own, and requires code form only for words on its stop list (`domain_statements.py:103–106, 120–124`).

**Fix.** Quote design:93 and 105. Say where a description is read from. Correct brief:22. Mark brief:50 as the brief's wording.

### DRB-16. The merge doesn't run as documented under `python3 -I`.

**Found** (fact). [`python3 -I method/domain_merge.py --dir <scratch>`](../../method/domain_merge.py) failed with `ModuleNotFoundError: No module named 'check_domain'` ([`domain_merge.py:248`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0befb056c27e666bb7a7b2e0ec8d2bd6cb2dae76/method/domain_merge.py#L248)). `-I` leaves the script's folder off `sys.path`, and unlike [`check_domain.py:39`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0befb056c27e666bb7a7b2e0ec8d2bd6cb2dae76/method/check_domain.py#L39) the merge doesn't add it. Run through `sys.path.insert(0,'method')`, it merged and wrote. This is the coordinator's step, not the agents', but [CLAUDE.md](../../CLAUDE.md) requires `-I`.

**Fix.** Add `sys.path.insert(0, HERE)` to [`domain_merge.py`](../../method/domain_merge.py), and a test that runs it as a script under `-I`.

---

## Notes

### DRB-17. The part names at brief:66.
"`DR-PAY`: 1, 4 and 5. `DR-OMM`: 2 and 4. `DR-EXT`: 3" (fact) reads as record ids. `OMM` is not a hub (`domain_merge.HUBS`), so an agent that writes `DR-OMM-1` fails the merge: "hub OMM is not one of …". **Fix:** write `PAY`, `OMM` and `EXT` there, as in the table.

### DRB-18. `money.tsv`'s line references are stale.
Its `named_in` cites "design:143" to "design:147" for section 5 (fact). Those are the line numbers at [`d217c034`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/d217c034ee7b6ea73242f484970e6e1d42cc8683) (`git show d217c034:…DR-domain-design.md | sed -n 140,150p`). At HEAD, section 5's list is design:151–156, and design:143–144 are step 7's key rules. **Fix:** cite by section, or update the numbers.

### DRB-19. Volume, and the selection's flagged readings.
- **Volume** (facts). Rule (b) selects every Salla and Zid row of the reached capabilities, money or not: CM-ORD-001 brings 125 rows, CM-API-010 37 Salla rows on Conditional Webhooks, mostly product and category events. In the extract:
  - Shopify's payment customization functions schema gives 1,034 rows, of which `CountryCode` is 246, `CurrencyCode` 163 and `LanguageCode` 142, beside introspection types;
  - Salla's `kyc-schema` gives 1,779 rows.

  No instruction invites an unbounded read: steps 3, 5 and 6 are bounded by relation, by need and by key. These rows cost tokens, though (*reading*). **Fix:** extract only the functions schema's `Input` and its payment types, and let the coordinator filter rule (b) by part.
- **The selection's readings.** The entries marked as the selector's readings, not cited to the design or its inspection, are sound (*readings*, checked against the extract):
  - `MoneyBag`, "the type of Order's money fields": a fact, since `Order.totalPriceSet` is `MoneyBag!`;
  - Zid 029, Get Payment Options "beside 040": it states ZidPay's payment options;
  - Zid 028, credit notes: "issued for orders that have been cancelled or modified", money on the order;
  - BigCommerce `/admin/payments/providers` beside `payment-gateways`;
  - WooCommerce's orders controller and order item tables, which carry the order's totals.

  `woocommerce_payment_tokens` and `…tokenmeta` (saved payment methods, CM-PAY-022) bear on none of the five questions (*reading*). They are harmless, but could be dropped.

## What could not be checked

- **`--cite`.** It runs observed-sh's own `capture/check.py --cite` and needs its environment (`check_domain.py:9–10`). It wasn't run, and the brief doesn't ask for it.
- **Whether a correct answer to each question exists in the held evidence.** That is the run's work. The coverage above is measured by what is selected and extracted, not by reading every source.
- **Concurrency beyond the selector.** Two `check_domain.py --part` runs at once write nothing, so they can't collide (fact, from the code). The selector's race (DRB-1) was shown by running in sequence, not in parallel.

---

## Verification at 0befb056

**What this is:** a check of whether each finding above is fixed at [`0befb056`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/0befb056c27e666bb7a7b2e0ec8d2bd6cb2dae76). It is not a new inspection. Line numbers are at [`0befb056`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/0befb056c27e666bb7a7b2e0ec8d2bd6cb2dae76).
- **What was read:** the revised brief, the design's diff, [`select/money.tsv`](domain/select/money.tsv), [`money-parts.tsv`](domain/select/money-parts.tsv), [`complete-lists.tsv`](domain/select/complete-lists.tsv), the per-part statement files, [`parts/_template/`](domain/parts/_template) with [`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md), and the diffs of the four tools.
- **Where commands ran:** every command that would write ran on scratch folders under `/tmp/claude-0/s/175695490003/scratchpad/inspect-drb/`: `v/` for the tiny record, `ex/` for [`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md)'s rows, and `a1`–`a3`, `n1` and `c1` for the cases that must fail.
- **Marks:** each claim is a *fact* (with its command or line) unless marked *a reading*.

**In one line:** 13 fixed, 5 partly fixed, 1 not fixed (a note). No must-fix finding remains. The revision brings four new problems that should be fixed, and three notes.

### End to end

- **The tiny record passes.** It was rewritten against the current template: one record, `DR-PAY-1`, and one field, `DRF-PAY-1`, the transaction amount's currency, held by Shopify and Salla on `declared meaning`, with `- | not held` cells as in [`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md). `check_domain.py --part v/parts/DR-PAY-1` gave "0 problem(s)".
- **[`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md)'s rows pass as written.** Loaded into `ex/parts/DR-PAY-1`, `DR-PAY-3` and `DR-EXT-1`, each `--part` check gave "0 problem(s)". [`python3 -I method/domain_merge.py --dir ex`](../../method/domain_merge.py) gave "merged 3 parts: records 3, fields 1, … qualities 1, references 1, depends 1; status: established 2, inferred 3, open 4, varies 1".
- **One statement, cited by its `cite_key`, passes.** The statement is Salla's `SA-C-111/boundary/SA-S-0050`, on CM-PAY-005 in [`money-PAY-statements.tsv`](domain/select/money-PAY-statements.tsv). Its `cite_key` is `sharrwah-knowledge-map@d357efa7…:evidence/product-class/runs/20261010T235130Z-q1-salla-sources/items/023-help.salla.sa/text.txt L726 sha256:94f8d38b…`. Cited in a [`rules.tsv`](domain/rules.tsv) row, it gave:
  - with the statement's own words as the item ("تذهب الأموال أولاً إلى رصيد المدفوعات الإلكترونية."): 0 problems;
  - with the statement's model key as the item (`SA-C-111/boundary/SA-S-0050`): failed, "the value does not name SA-C-111/boundary/SA-S-0050";
  - with an unrelated word as the item (`payout`): failed, as it should.

  The route works. What the item should be is not written down (DRB-5, N-1).

### Each finding

| Id | Now | Evidence |
| --- | --- | --- |
| DRB-1 | fixed | [`domain_statements.py`](../../method/domain_statements.py) requires `--part-name` and writes `select/money-<PART>-statements.tsv` and `-misses.tsv` (its `main`). The three files are committed, and the brief has agents read them, not run the tool (brief:36) |
| DRB-2 | fixed | Each part's capabilities come from [`select/money-parts.tsv`](domain/select/money-parts.tsv), the coordinator's reading. [`money-PAY-statements.tsv`](domain/select/money-PAY-statements.tsv) holds 29 capabilities, CM-PAY-002, 004, 005, 006, 007, 011, 029, CM-APP-003 and CM-PLN-003 among them. CM-PAY-003 is OMM's. See N-3 for [`records.tsv`](domain/records.tsv)'s `cap_ids` |
| DRB-3 | fixed | The questions are reworded neutrally and marked "the coordinator's questions, listed for the founder's veto" (brief:74–79), with "'Not stated' is an answer" (brief:3). The part table no longer presupposes (brief:14–16). See N-6 |
| DRB-4 | fixed | [`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md) gives every closed column's literal values (lines 15–30), the evidence form and the verbatim rule (lines 7–8), and one row per file. Every row passes, as tested above. The brief points to it (brief:45) and empties `vp_id`, `binding_time` and `settled_when` (brief:46) |
| DRB-5 | partly | `cite_key` exists and works (above). Still open: nothing says what the evidence item is for a statement, and the model key fails (tested). 56 of 1,920 statement rows have no `cite_key` (PAY 34, OMM 16, EXT 6; their `cite_note` says why), and the brief doesn't say what to do with them. See N-1 |
| DRB-6 | partly | `qualities.tsv` is in the template (`id record cap_id platform quality value kind evidence`) and is checked (`check_quality`), with `DRQ-` ids and the kinds closed. But the brief puts qualities in the record folder (brief:68), while the design still says "They go into the qualities pass's files with the record's id" (design:134). The difference is neither carried into the design nor marked as a ruling ([PLAN.md](../../PLAN.md):83). Fees now have a home, `DR-PAY-4`, the charge |
| DRB-7 | fixed | Ownership rules (brief:18–24), and a `part` column in `money.tsv` (PAY 45, OMM 14, EXT 28 rows). An overlap remains in what the parts are shown (N-4) |
| DRB-8 | fixed | One `notes.md` per record, read against every part. `n1`: notes in `DR-PAY-1` naming `DRR-PAY-1` (in `DR-PAY-3`) and `DRE-EXT-1`, with "Question 1: open, see DRX-EXT-1" (an open row), gave 0 problems. The rule on "open" is at brief:74 |
| DRB-9 | fixed | The records are fixed per part (brief:14–16), item ids run per hub (brief:27–28), and later runs extend the same folders (brief:15). `c1`: `DRF-PAY-1` in both `DR-PAY-1` and `DR-PAY-3` now fails at `--part`: "id DRF-PAY-1 is also in parts/DR-PAY-1". See N-2 |
| DRB-10 | partly | The brief ("what markets state about payments, if anything", brief:15) and design:152 are reworded. Still open: no other platform's market source is selected (`grep -E "settings-center\|dashboard-countries" money.tsv` gives nothing), and `money.tsv:18` still names `Market` "(the Market's payment assignment)" |
| DRB-11 | partly | Added and extracted: `AppSubscription` (10 rows), `AppUsageRecord` (7), `AppPurchaseOneTime` (7), `Refund` (17) and `TenderTransaction` (10). Also the scope and permission lists of all four platforms (Shopify 174 + 143, Salla 201 + 48, Zid 215, WooCommerce's core capabilities), `business-entity-types` and `contracting-entities`. Still open: the payments-apps types are not named (`grep -c "PaymentSession\|CaptureSession\|RefundSession\|VoidSession" money.tsv` → 0, and `money.tsv:20` is still `:*`), so the statements selector has no identifier for them |
| DRB-12 | fixed | `domain_extract.py --show money --part-name <P>` prints a part's own rows (brief:34): PAY 2,970, OMM 3,613, EXT 5,471. It writes nothing (`git status` clean after running it) |
| DRB-13 | fixed | brief:69 keeps records that different parties receive apart, naming Salla's dropshipping settlement |
| DRB-14 | fixed | [`select/complete-lists.tsv`](domain/select/complete-lists.tsv), with 15 lists, is marked as the coordinator's ruling. `check_absent` was tested three ways. `a1`: Zid absent for `order.create` failed, "the complete list OpenAPI set names 'order.create'". `a3`: Salla absent citing a wallet answer failed, "cites no list of [select/complete-lists.tsv](domain/select/complete-lists.tsv)". [`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md)'s Zid absence passes |
| DRB-15 | partly | Now quoted: the description rule for `declared meaning` and "only the first three can make a row established" (brief:64). Still open: brief:36 still says statements "name your identifiers in code form" (only stop-list words need code form; [`domain_statements.py`](../../method/domain_statements.py)'s `STOPLIST` and `matches`), and "Never join two platforms' items because their names look alike" (brief:64) is still unmarked as the brief's own wording |
| DRB-16 | fixed | [`python3 -I method/domain_merge.py --dir ex`](../../method/domain_merge.py) ran and merged (above) |
| DRB-17 | fixed | brief:82–84 names the parts `PAY`, `OMM` and `EXT` |
| DRB-18 | fixed | `named_in` now cites design:151–152, which at HEAD is section 5's list. The one stale wording is under DRB-10 |
| DRB-19 | not fixed (a note) | EXT is still shown the payment customization schema's 1,034 rows, mostly `CountryCode`, `CurrencyCode` and `LanguageCode` values, and OMM Salla's 1,779 `kyc-schema` rows (`--show` counts). The 17 identifiers added are marked "reading (the coordinator's ruling of 13 December …)", and they are sound |

### New problems the revision brings

None is a must-fix.

- **N-1 (should fix): a statement's cell is checked only by its item's last word.**
  - **What happens.** For a statement cited by `cite_key`, `check_key` falls to `check_list`: "the value names the item's last part". Tried: the item `payouts are monthly الإلكترونية` against Salla's L726 gave `(True, 'ok')`, though the statement says nothing of a month.
  - **What the files say.** Neither the brief nor [`EXAMPLE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c141290b1ef498db0bebab30e522877c9a9de03c/studies/class-model/domain/parts/_template/EXAMPLE.md?plain=1#L7) (line 7: "as … the statements' `cite_key` gives it") says what the item is for a statement. A `cite_key` is a key, not an item.
  - **Why it matters** (*a reading*). Rules and actors come mostly from statements, so a paraphrase can pass as the platform's own words.
  - **Fix.** Say the item is a verbatim phrase of the statement, and have the check require the whole item in the cited value.
- **N-2 (should fix): the brief's definition of a record contradicts three of its fixed records.**
  - **The definition.** "A record is a thing at least one platform stores with its own identity: an object or resource with an id in its API, or a table or schema of its own. Everything else is a field, state, rule or actor of a record" (brief:10).
  - **The three records.** `DR-PAY-5`, "the money amount and its currency", where `MoneyV2` and `MoneyBag` have no id; `DR-EXT-1`, "the money events"; and `DR-EXT-3`, "an app's authority over money" (brief:14, 16).
  - **Why it matters** (*a reading*). An agent applying brief:10 may decline these records, or fold them into others.
  - **Fix.** Exempt the fixed records, or define a record so that the mechanisms' records fit.
- **N-3 (should fix): nothing says how to fill [`records.tsv`](domain/records.tsv)'s `cap_ids`.** The brief names neither the column's source nor [`select/money-parts.tsv`](domain/select/money-parts.tsv). The check fails a `cap_id` that is not in [`merged/capabilities.tsv`](merged/capabilities.tsv) ([`check_domain.py`](../../method/check_domain.py), `check_row`). **Fix:** "`cap_ids`: your part's capabilities in [`select/money-parts.tsv`](domain/select/money-parts.tsv) that bear on the record".
- **N-4 (note): PAY and OMM are shown 180 of the same extract rows.** They are all 155 of `Order`'s fields, 16 of `ShopifyPaymentsAccount`'s and 9 of `BusinessEntity`'s, reached through hops: compare `--show` for the two parts. OMM is also shown WooCommerce's 164 rows of [`i18n/currencies.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/i18n/currencies.php), though currency is PAY's `DR-PAY-5`. brief:24 ("Never write the same platform item in two parts") governs the writing; the reading costs tokens twice.
- **N-5 (note): [`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md)'s event row names its transition "OrderTransaction created".** brief:20 asks for the state by the platform's own value (`OrderTransaction.status: SUCCESS`). The example's `DR-EXT-1` record also takes Zid's `webhooks order.create` as its root. [`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md) says "copy the form, not the content" (line 3), so these show the form only.
- **N-6 (note): `DR-PAY-1`'s gloss echoes Shopify's own enum.** "authorization, capture, sale, void, refund" (brief:14) is five of `OrderTransactionKind`'s eight values (SALE, CAPTURE, AUTHORIZATION, VOID, REFUND, CHANGE, EMV_AUTHORIZATION, SUGGESTED_REFUND, from the extract). "As the platforms record them" softens it (*a reading*).

### Not verified

- **The full test files.** I started [`test_domain_check.py`](../../method/test_domain_check.py) in the background: see the line after this section.
- **`--cite`.** It needs observed-sh's environment.
- **Concurrent `--part` runs**, now that each run merges every part folder. Reading the code, other parts' problems are filtered out of a run's report (`check`, `only`), so a part another agent has half-written shouldn't fail this one. That is not tested.

**The test file, run at 0befb056:** [`python3 -I method/test_domain_check.py`](../../method/test_domain_check.py) gave "all domain_merge and check_domain tests pass".
