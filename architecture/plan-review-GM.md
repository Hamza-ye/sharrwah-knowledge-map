# The architecture plan's independent review before GM

**Under change (27 December).** Built on the agreement rule and the earlier frame, both being replaced (`STATE.md`, "Resume here", item 0). Item 1b re-derives it; no new step builds on it as it stands.


**Who:** an agent that made none of the architecture plan, the variability reading, the decision links or the country reading, working from `studies/class-model/briefs/AR-plan-review.md`. It changes no file but this one and `architecture/plan-review-GM.tsv`. It stops at the findings: the coordinator decides each one.

**Marks.** A sentence with a locator is a fact at the commit named. *A reading* is my interpretation. *An assumption* stands in until something better exists. Judgements on what the established works say (check 4) are readings, from what is widely known of them.

## What I read, at which commits

- **This repository:** branch `capability-map`, HEAD `61b64ae9` (14 December 2026). The commit `c62a8c6` named in my instructions is not an object in this clone (`git rev-parse c62a8c6` fails); `STATE.md`'s uncommitted edit names it for `architecture/depends.tsv`. I read `depends.tsv` as committed at `61b64ae9` (no working-tree change). `architecture/plan.md` is blob `51fb65d1` at `61b64ae9`.
- **The domain's merged rows:** the working tree's uncommitted `studies/class-model/domain/*.tsv`. By script, the status counts are established 150, varies 296, inferred 191, disputed 25, open 1294, absent 1 (1,957 rows with a status), matching the counts the merge recorded.
- **Inputs, as the brief names them:** `PLAN.md` (sections 1, 3, 6, 8, Stage 4A, section 11's lines of 14 December), `founder-decisions.tsv` (rows dated 25 October onward, file lines 12 to 50), `architecture/variability.md`, `architecture/fitness-test.md` (its note) and `architecture/fitness-recomputed.md`, `studies/class-model/country/reading.md` and `evidence.tsv`, `studies/class-model/product-gaps.tsv`, `studies/class-model/inspection-country.md` and `inspection-country-taken.md`, `studies/subjects/subjects.tsv`, S-02's `decisions.md`. I also read `method/veto_list.py`, `method/domain_impact.py` and `check_domain.py`'s `decision_keys` and `check_depends`, and ran them read-only.
- **Evidence, to check quotes the country reading cites:** observed-sh `b22c71ed10`, observed-sa `ef100c5dc6`, other-product-class `0d79b794ff` (each the repository's HEAD and the pin the rows cite), and this repository's `evidence/` at the pins the rows cite. Checked: `evidence.tsv` L10 and L13 (Shopify's business-entities page, lines 13 and 248 to 254), L26 (41 country entries, page lines 14 to 54), L32 (the UAE changelog post), L60 (five contracting-entity rows), L73 (`merchants_saudi_kyc`), L96 (Zid Pay's two countries), L111 (WooPayments' 39 countries). Each says what the row says.
- **Tools run:** `python3 -I method/veto_list.py` (exit 0; one entry); `check_domain.check_depends(..., complete=True)` (0 problems, nothing missing).

## Findings

### APG-1. "As all five references do": the currency carried with each amount is held by three (must fix)

- **Where:** `architecture/plan.md` L12, L151, L210, L258, L259 ("it is the class's shape on all five"). The GM veto list repeats it (`method/veto_list.py`'s output, "Decides").
- **What it says:** "every amount of money carries its currency as an ISO 4217 code, as all five references do" (L12); "every amount carries its currency as an ISO 4217 code, on all five (DRF-PAY-50, DRF-PAY-51, established; V-PAY-5)" (L210).
- **What the source says:** `fields.tsv`, DRF-PAY-50, "the amount's currency, carried with the amount": shopify `MoneyV2.currencyCode`, salla a string beside the amount, zid seen in an instance; **woocommerce "- | not held", bigcommerce "- | not held"**; status established. DRF-PAY-51, "the currency's code, from ISO 4217", is held by all five (BigCommerce "seen in an instance"). WooCommerce states "only allows for one base currency per store" (`rules.tsv`, DRR-PAY-88, open). `architecture/variability.md` L116 repeats the overstatement: "Every platform: a currency carried with each amount (DRF-PAY-50, established)".
- **Why it matters:** this is the one ruling on the GM veto list, and its reason ("the class's shape on all five") is what the founder will weigh. All five name currencies by ISO 4217 code; only three are held carrying the currency on each amount, and WooCommerce's held shape is one currency per store. The ruling may still be right, Shopify first, but its stated basis is wrong.
- **Fix:** say that Shopify, Salla and Zid carry the currency with the amount (DRF-PAY-50, established among the three that hold it; WooCommerce and BigCommerce not held, WooCommerce one base currency per store, DRR-PAY-88), and that all five name a currency by its ISO 4217 code (DRF-PAY-51). State the choice as Shopify's shape over a store-level currency, with why. Correct V-PAY-5 L116 to match.

### APG-2. The veto list leaves out the plan's other binding rulings (must fix)

- **Where:** `architecture/plan.md` L174 to L177 ("What it means for the design (engineering's, for your veto)"); L205 ("So a holder's ledger is a separate part"); L7 and L11 ("It decides two things"). `architecture/depends.tsv` L4, L19, L21, L29. `method/veto_list.py`'s `build`.
- **What it says:** section 3 rules, for the founder's veto: "The store's country is a field of the business entity … Changing it adds a new entity rather than editing one"; providers plug in per store through the provider's contract (DR-EXT-2) behind a port; "Verification is the platform's own record … (DRR-STO-1; DR-STO-1)". Section 4 rules that a holder's ledger is a separate part. The links give these items only `reads` (DR-STO-1 under first-2 and first-4; DR-EXT-2 under first-5) and `leaves open` (DR-PAY-2 under first-3).
- **What the source says:** the founder's row of 12 December (file line 38): "At GM, the veto list holds only the rulings a script finds binding something in the domain records". The brief: "`binds` fixes the item for Sharrwah". These statements fix DR-STO-1's shape (country on the entity, a change adding an entity), DR-EXT-2's role, and whether a module exists for DR-PAY-2, which is the filter's own test (`PLAN.md` section 1, "The filter stays"). `veto_list.py` reads only `arch:ruling:` keys and register rows; a `binds` on an `arch:first-n` key is reported as a problem ("only section 7's rulings and the registers' rows are read for the list"). So no first-decision ruling can reach the list. S-02's rulings that the first decisions rest on (D1, D2, D7, E1, E2) have no rows at all.
- **Why it matters:** the founder sees one ruling at GM. Four more bind domain records, and page one tells the founder the plan decides two things.
- **Fix:** either move each binding statement of sections 3 and 4 into section 7 as a ruling of its own (Decides, Why, Risks, Instead), linked `binds` to its items, or extend the tool to read rulings stated elsewhere. Then add `binds` rows for DR-STO-1 (with DRF-STO-2, DRR-STO-8, DRR-STO-12), DR-EXT-2 and DR-PAY-2, rows for S-02's D1, D2, D7, E1 and E2 where they bind, and regenerate the list. Correct page one's count.

### APG-3. Page one and section 1 still carry the "counted alike" reading, listed in a section 7 that doesn't hold it (must fix)

- **Where:** `architecture/plan.md` L7, L13, L87.
- **What it says:** L7: "It decides two things of the architecture, and one reading of how sources are graded, each listed for your veto in section 7." L87: "Here they are three of the five references, which the model counts alike (`PLAN.md`, Stage 4A) … This reading of the file is engineering's, listed for your veto (section 7)." L13 ends the list with a semicolon, where a third bullet was.
- **What the source says:** section 7 (L253 to L267) holds two rulings and no reading of source grading. The founder's row of 12 December (file line 36): "It replaces the architecture plan's ruling that counts the five alike." The plan's own L245 to L247 say the same. `PLAN.md` Stage 4A: "The count decides nothing by vote: … each witnesses by role".
- **Why it matters:** the founder is told of a ruling for veto that isn't listed, resting on a premise they replaced.
- **Fix:** drop "which the model counts alike" from L87 and ground the REF reading in the role-witness decision; either add the REF reading to section 7 or say on page one that it stays in the files open to veto (row 38); remove the dangling semicolon.

### APG-4. A team per country among the stakeholders (must fix)

- **Where:** `architecture/plan.md` L125.
- **What it says:** "the teams who make Sharrwah's agreements and partners in each country (your list)".
- **What the source says:** `PLAN.md` section 11, 14 December, what the re-base removes: "the per-country ports, teams and binding time 'when a country is entered' in the architecture plan". `studies/class-model/inspection-country.md` L330 names "a team per country" as a departure from the class. `inspection-country-taken.md` (IC-3) records section 2's stakeholders as changed; the line was reworded from "the teams who set up each market" and kept the per-country team.
- **Why it matters:** a 42010 stakeholder carries concerns that views must answer; a per-country stakeholder brings back a per-country concern and view, which the founder's row of 14 December removed.
- **Fix:** name the founder's agreements and partners as the founder's concern (already "you"), or the people who make Sharrwah's agreements and partners, with no per-country unit.

### APG-5. Section 1 predates the domain's records, and promises re-measurement before GM by passes that now run after it (must fix)

- **Where:** `architecture/plan.md` L3, L72 to L73, L97 to L105.
- **What it says:** L3: "Section 1's counts are measured again before GM, once the held pass's second stage, the qualities pass, the omission review and the final review have run." L105: those passes "may close some of these before GM". L97: "As merged at `d9524f74`, what is missing is a gap". The table's first two rows name the model and `interfaces.tsv` as the source of the class's data and events.
- **What the source says:** `PLAN.md` Stage 4A: the held pass's second stage "runs after GM"; the omission review is "after GM"; the independent review is of the domain's records before GM and "after GM, of the rest of the extent"; the qualities pass reads the hub records' qualities before GM and "the rest after GM" (founder, 12 December, file line 35). Section 1 nowhere names the domain's records (51 records, `studies/class-model/domain/`) as the source of records, states, rules, actors and the hub records' qualities, though Stage 4A made them that source.
- **Why it matters:** at GM the founder reads gap counts from 31 October as pending a re-measure that won't happen before GM, and a source list that misses the main input since 12 December.
- **Fix:** add a row for the domain's records (records, fields, states, events, extension points, settings, rules, actors, qualities, by item status) with what they can't tell (open rows; WooCommerce and BigCommerce often not held). Say the `d9524f74` counts stand for the extent's cells until the passes after GM, and drop "before GM" from L3 and L105.

### APG-6. The cost rule is the one replaced on 12 December (must fix)

- **Where:** `architecture/plan.md` L21; L232 (section 5A, "The cost grows unseen").
- **What it says:** L21: "Each step has a budget … Past a quarter over it, the cost comes to you with a projection, and the work goes on, re-planned to cost less (`PLAN.md`, section 8)." L232: "past a quarter over, it comes to you".
- **What the source says:** founder, 12 December (file line 37): "a step whose first measured part passes its estimate comes to the founder before the rest runs, with a re-planned route. Nothing is added or widened without the founder's go." `PLAN.md` section 8: "A step's first measured part passes its estimate's top … It comes to the founder … before the rest runs."
- **Why it matters:** it tells the founder the wrong rule for when cost reaches them, on the page they approve at GM.
- **Fix:** restate L21 and L232 as section 8 now reads, citing the row of 12 December.

### APG-7. "Not an outside slot": the class shows outside verifiers (must fix)

- **Where:** `architecture/plan.md` L177; also L161 (first decision 2's row).
- **What it says:** "Verification is the platform's own record, with the requirements for each country inside it (DRR-STO-1; DR-STO-1), not an outside slot each country fills."
- **What the source says:** `actors.tsv`, DRA-STO-4, established: "a payment processor or its partner verifies the merchant's identity and business information before the platform's payments are activated" (Shopify in China: WorldFirst; WooCommerce: "you verify … with Stripe"). DRA-STO-2, inferred: "a government identity service verifies the store owner" (Salla's Absher message, Zid's Nafath). DRA-STO-3, open (Zid): the request is "in the service provider's name". `evidence.tsv` L29: China only.
- **Why it matters:** the narrowing test (`PLAN.md` section 6): leaving out what the class establishes needs a decision or a reason with evidence. The design statement rules out an outside verifier, which DRA-STO-4 establishes and DRA-STO-2 infers, and some of those parties are tied to one country.
- **Fix:** keep verification as the platform's record (DRR-STO-1, established), and add that outside parties act in it (a processor or its partner, a government identity service), reached through a point the platform defines. Drop "not an outside slot", or give its evidence.

### APG-8. The business entity is Shopify's shape, adopted without the weighing the plan requires (should fix)

- **Where:** `architecture/plan.md` L152, L163, L168, L175.
- **What it says:** L168 heads what the class holds with "The store's country, on its business entity"; L175: "Changing it adds a new entity rather than editing one, as S-02's D2 already rules and as Shopify does"; L163: "the business entity on the store and the order is read in the domain's records".
- **What the source says:** DR-STO-1 "the business entity and its verification": varies, meanings differ; WooCommerce and BigCommerce not held. DRF-STO-2 "the business entity's country": inferred (Shopify, Salla). DRF-ORD-23 "the business entity responsible for the order": Shopify only; Salla, Zid and WooCommerce "absent from a complete list at its commit"; varies. `country/reading.md` L275 to L279 ("Where they differ"): changing the country is "A record on Shopify … A precondition on Zid … A silent save on BigCommerce and WooCommerce". The plan's L240: "where the references' shapes differ, each design weighs which is better, and states why".
- **Why it matters:** first decision 4 takes Shopify's shape on the store and the order. That is allowed, Shopify first, but the plan presents it as what the class holds and doesn't weigh it. The body of L168 is accurate ("All five hold one country … Shopify holds it on a business entity"); its heading is not.
- **Fix:** head L168 "The store's own country" and say the entity is Shopify's (L5, L6, L13). In L175, state the differing shapes and why Shopify's is taken, or leave the weighing to the first decision's record with that requirement named.

### APG-9. "A short list of countries refused" and "the class holds screening" rest on a disputed and an open row (should fix)

- **Where:** `architecture/plan.md` L161, L172, L186.
- **What it says:** L172, among what the class holds: "A short list of countries refused: Shopify's … BigCommerce's sanctions clause". L186: "the class holds screening as a condition of the platform's terms and a list of countries refused (DRR-STO-10; the reading, section 3)".
- **What the source says:** `rules.tsv` DRR-CFG-11, "the platform serves stores only in the countries it names, or refuses the countries and regions it names": disputed, meanings conflict. Salla: "We're currently available in Saudi Arabia and the UAE"; Zid: Saudi Arabia and the Gulf, then Egypt. DRR-STO-10: open, Shopify only. `country/reading.md` L260: "Each states countries it serves, or refuses, as a list or a clause."
- **Why it matters:** two of the five hold served lists, not refused ones. A design that holds only a refused list departs from Salla and Zid. *A reading:* the founder's row of 14 December uses the same words, so the plan follows it; the row's own test still applies ("A country is held as the class holds it").
- **Fix:** say "a list of the countries served or refused (DRR-CFG-11, disputed: Shopify and BigCommerce refuse, Salla and Zid name the countries served)", and "Shopify's terms hold screening (DRR-STO-10, open)". Where the founder's wording and the rows differ, bring it back to the founder with the evidence, as `CLAUDE.md` asks.

### APG-10. "Nothing" left for five subjects rests on records whose fitness is recomputed for one decision only (should fix)

- **Where:** `architecture/plan.md` L161, L163 to L165, L186.
- **What it says:** for first decisions 2, 4, 5 and 6, the subject decides "nothing", since "the provider's and the courier's ports, and what happens when one fails, are read in the domain's records (DR-EXT-2; the order's ORD-B)"; "The shapes of payments (PAY), shipping and delivery (SHP) and the platform's plans and billing (PLN) are read in the domain's records … so those parts wait for no subject."
- **What the source says:** `architecture/fitness-recomputed.md` holds Decision 3 only, at `622bbd2f`, and still says "DR-ORD-8 is not yet read". Its E4 "fails for cash on delivery". `variability.md` L240 (V-ORD-5): "Every platform: no state of the collection or the remittance is stated", and "The states the platforms don't state are Sharrwah's to design". The rows on a provider's failure are mostly open: DRR-EXT-1, DRR-EXT-2, DRR-EXT-7, DRR-EXT-13 (open); DRS-EXT-2 (inferred). DR-CFG-2 is open. "ORD-B" is a run part's name (`inspection-DRC.md` L26), not a domain id. The design brief's "done when" includes E3 and E4 "recomputed for every decision whose list meets it" (`DR-domain-design.md`, section 1).
- **Why it matters:** taking S-03, S-04, S-07, S-10 and S-11 off the model's path rests on these claims. *A reading:* where no platform states a flow, a subject can't find it either, so the conclusion may hold; but the reason then is "not stated by any platform, Sharrwah's design", not "read".
- **Fix:** recompute E3 and E4 for decisions 1, 2, 4, 5 and 6 (and refresh Decision 3's), or say the claim is pending them. Replace "the order's ORD-B" with the records (DR-ORD-4, DR-ORD-5, DR-ORD-9, DR-ORD-10). For cash on delivery's flow, cite V-ORD-5 and say it is Sharrwah's to design.

### APG-11. Decision 1 "as worded" after the founder withdrew the guard it names (should fix)

- **Where:** `architecture/plan.md` L115.
- **What it says:** "Decision 1 (25 October), with its three defaults, and default 2's scope (26 October), as worded: they are business choices about launch, read with your decision of 14 December, and they change no record's shape".
- **What the source says:** row of 25 October (file line 16): "C, with the three defaults, in every market at launch … A and B stay off: building or switching on either is the founder's decision (the guard)". Row of 26 October (file line 20): "At launch: while a market runs only C". T6a (file line 43) deferred "C in every market at launch"; the row of 14 December (file line 50) says the guard and T6a "give way to this one", and names no change to row 16. So it is unclear whether row 16's launch default stands again, and its "(the guard)" names a rule that no longer exists. Default 3, "No balance that sellers pay into", bears on DR-PAY-2, which `depends.tsv` L47 to L49 give only `reads`.
- **Why it matters:** the plan settles the standing of a founder decision by a reading. Which parts of rows 16 and 20 stand is the founder's, and first decision 3 needs it.
- **Fix:** state the reading plainly (which words of rows 16 and 20 stand, and that "building … A or B" is now the founder's "whether Sharrwah's own company operates" under section 3), and bring the open point to the founder as one decision with a recommendation. Then set Decision 1's links to match (default 3 on DR-PAY-2; default 2 on DR-PAY-4).

### APG-12. Links the first decisions rest on are missing, and some links have no basis in the plan (should fix)

- **Where:** `architecture/depends.tsv`; `architecture/plan.md` L151 to L165, L205.
- **Missing:**
  - first-4 rests on "the business entity on the store and the order" (L163), but has no link to DR-ORD-1 (DRF-ORD-23);
  - first-3 rests on V-PAY-1's coupling to "the order's payment status (DRS-ORD-1, DRS-ORD-4, DRS-ORD-6)" and on the order's two currencies and rate (S-02's D7, L212), but has no link to DR-ORD-1;
  - first-5 rests on "the courier's ports" (L164), linked only to DR-ORD-10, not to DR-ORD-5 or DR-ORD-9;
  - no rows for S-02's register rows the first decisions cite (D1, D2, D7, E1, E2), for the founder's row of 14 December, which fixes "the store's country on its business entity", or for default 2 (26 October) on DR-PAY-4.
- **No basis in the plan:** first-5 to DR-CNT-1 and DR-CNT-2 (L33, L34): the plan never names custom data; first-4 to DR-MKS-3 (L27) and DRR-MKS-1 (L24), a Shopify-only open rule the plan doesn't use; first-1 to DR-STO-5 (L3), not in the plan's first decision 1.
- **Why it matters:** `method/domain_impact.py` lists only what is linked, so a change to DRF-ORD-23 or DR-ORD-5 reaches no decision.
- **Fix:** add the missing rows with their `rests_as`; for each unbased link, either add the dependency to the plan's text (custom data is "the data half, beside the behaviour half of V-EXT-3", `variability.md` L724) or drop the link.

### APG-13. Section 2 doesn't record the decision links or the impact check (should fix)

- **Where:** `architecture/plan.md` L118 to L124, L137 to L140.
- **What it says:** a record states "what it builds on: the records, rulings and capabilities it rests on, the capabilities at the model's commit"; a change in the model reaches a record "when a capability a record cites changes".
- **What the source says:** `PLAN.md` Stage 4A, "Traceability. A file links each decision to the domain items it rests on, and a check over it lists what a change affects"; `architecture/depends.tsv`; `method/domain_impact.py`; `method/veto_list.py`. The plan names none of them.
- **Why it matters:** the plan governs how decisions are recorded and reversed, and the mechanism GM's veto list is built from isn't in it.
- **Fix:** in "How it is recorded", add the domain ids each record rests on, as rows of `depends.tsv` with `rests_as`; in "How a decision is reversed", add that a changed domain item reaches its decisions through `domain_impact.py`; say the GM veto list is generated by `veto_list.py` (row 38).

### APG-14. V-PAY-1's reading is cited as "the class's shape" for a separate ledger part (should fix)

- **Where:** `architecture/plan.md` L115, L205.
- **What it says:** "That an order's payment record is the same whoever holds the money, with a holder's ledger a separate part, is the class's shape (`architecture/variability.md`, V-PAY-1, its reading)"; L205: "routes that bypass it on every platform that runs its own payments".
- **What the source says:** `variability.md` L64: "*A reading:* every platform that runs its own payments also keeps routes that bypass its balance. So the order and the transaction never assume a balance; the balance is a layer on top of them." The bank-transfer route it rests on, DRR-PAY-12, is Salla's and Zid's (Shopify, WooCommerce, BigCommerce not held).
- **Why it matters:** "a layer" is the reading; "a separate part" is a design step from it, engineering's (APG-2), since the founder's E2 gave way on 14 December. Calling it the class's shape takes it out of the founder's view.
- **Fix:** say "the class's money records, read by V-PAY-1 (a reading), keep the balance a layer above the order and the transaction; engineering takes a separate part from that", and list the step for veto.

### APG-15. V-PAY-5 cites order rows at an older status (should fix)

- **Where:** `architecture/variability.md` L117, relied on by `architecture/plan.md` L210 to L212 and L258.
- **What it says:** "The order: keeps the buyer's and the store's currency, and the rate (DRF-ORD-12 to DRF-ORD-14, established)."
- **What the source says:** in the merged rows, DRF-ORD-12 is established; DRF-ORD-13 "the store's own currency, kept on the order" is varies (WooCommerce absent from a complete list); DRF-ORD-14 "the exchange rate applied to the order" is varies (Shopify's `Order.exchangeRate` and WooCommerce absent from a complete list). `fitness-recomputed.md` L18 has the same older statuses.
- **Why it matters:** section 4's "what stays reachable" (D7's option (b), "each order keeping its market and rate") leans on V-PAY-5. Shopify, first among the references, is not held keeping a rate on the order.
- **Fix:** update V-PAY-5 and `fitness-recomputed.md` to the merged statuses; in section 4, say the order's rate is S-02's D7 ruling, held by Salla and Zid.

### APG-16. "Market" is used in the class's sense against the plan's own definition (should fix)

- **Where:** `architecture/plan.md` L35 against L152, L158 and L163 (first decision 4, "The store's country and its markets"), L208, L212, L260 ("by market").
- **What it says:** L35: "'Market' in this plan is Sharrwah's word for a country it serves". First decision 4's "its markets" and section 4's "told apart … by market" mean a store's selling regions (S-02's D7, V-MKS-1).
- **What the source says:** `PLAN.md` section 1: the class's market "is a store's selling region"; `variability.md` L28 to L33 avoids the word because "the word means three things here".
- **Why it matters:** the founder's row of 14 December on the word asks that the two senses not blur. A reader taking L35 at its word reads first decision 4 as per-country.
- **Fix:** write "selling regions" where the class's sense is meant, and keep "market" for Sharrwah's country only.

### APG-17. The binding-time list is short of what the plan uses, and S-08's binding time is stated before S-08 runs (should fix)

- **Where:** `architecture/plan.md` L35, L154, L160.
- **What it says:** L35 lists binding at build, by per-country data, or by a store's setting. L154: settings "limited per plan". L160: S-08 still decides "where each store's data is placed and processed, bound when the store is created"; "Shopify's default by the merchant's location (`SH-C-181/where/SH-S-0638`)".
- **What the source says:** `variability.md` L9: "for all stores, per plan, per country, per selling region a store sets up, by a store's setting, or per order"; V-EXT-3: "per installation". `PLAN.md` section 6 step 4 B: "per store, per selling region of a store or per plan". The statement `SH-S-0638` reads "new merchants in Europe have their data stored at rest in Europe by default" (`studies/class-model/merged/evidence.tsv` L471).
- **Why it matters:** binding time is one of the filter's three tests; per plan, per installation and at creation are each used by the plan but undefined. Stating S-08's binding time in the column of what S-08 still decides pre-empts it, from one region's statement.
- **Fix:** list every binding time the plan uses. In L160, write "where each store's data is placed and processed, and when that is bound" as S-08's, citing BigCommerce's sign-up question and Shopify's European default as evidence, the latter by its words.

### APG-18. "Only through the part that owns them" goes beyond Evans without saying so (should fix)

- **Where:** `architecture/plan.md` L145, L264 to L265, L127.
- **What it says:** "Another part reads or changes them only through the part that owns them … each word keeps one meaning inside its part (Evans 2003)".
- **What the practice says** (*a reading*, from what is widely known of Evans 2003): a bounded context holds one model and its ubiquitous language. The context map names several relations between contexts, among them a shared kernel, a conformist and an anticorruption layer; Evans doesn't require that other contexts reach a context's data only through it. Exclusive ownership of data with access only through the owner is a later practice (database per service).
- **Why it matters:** the ruling is listed for the founder's veto with Evans as its reason; the alternative it rejects (a shared set of records) is close to Evans' shared kernel.
- **Fix:** keep Parnas and Evans for what they say, and mark "only through the owner" as the plan's own step beyond Evans, with its reason.

### APG-19. The qualities pass is presented whole, though most of it runs after GM (note)

- **Where:** `architecture/plan.md` L77, L101.
- **What it says:** "Architecture reads its row on qualities, above, from that pass."
- **What the source says:** `PLAN.md` Stage 4A: hub records' qualities before GM, "the rest after GM … before the omission review". The plan names uptime, where data lives and card-data certification as needs of the first decisions; none is a hub record's bound.
- **Why it matters:** the first decisions start on the founder's go at GM, before the rest of the pass. L101's "The first decisions read the evidence for what it still doesn't hold" covers it, but not visibly.
- **Fix:** say which half of the pass the first decisions can draw on, and that they read the evidence for the rest.

### APG-20. The record form goes beyond Nygard without saying so (note)

- **Where:** `architecture/plan.md` L118 to L124.
- **What it says:** "in the form of an architecture decision record (Nygard 2011), with … the options and the evidence for each … its status: proposed, accepted on its review, vetoed, or superseded … An accepted record is never edited".
- **What the practice says** (*a reading*): Nygard's record has a title, context, decision, status and consequences; its statuses are proposed, accepted, deprecated and superseded; a reversed decision is kept and marked superseded. Options and evidence are a later extension (as in MADR); "vetoed" is the plan's own; marking a record vetoed edits its status.
- **Fix:** say the options, evidence and the veto status are added to Nygard's form, and that only the status of an accepted record changes.

### APG-21. 42010, 42020 and ATAM: what the plan leaves out is unstated (note)

- **Where:** `architecture/plan.md` L125 to L132, L218, L220, L276.
- **What the practice says** (*a reading*): 42010:2022 has each view governed by a viewpoint that frames its concerns; the plan names views and concerns but no viewpoints. 42020:2019's processes include enablement, which the plan's mapping (L276) leaves out. ATAM builds the utility tree with the stakeholders and adds a stakeholder scenario brainstorm and vote; the plan rates leaves by the founder's order and engineering's estimate, and has no stakeholders' step.
- **Fix:** say each departure in one line where it is made: viewpoints left to the description, enablement not planned, the founder's order standing in for the stakeholders' vote.

### APG-22. "Providers take the code" has no source (note)

- **Where:** `architecture/plan.md` L259.
- **What it says:** "Providers take the code, so no mapping back to it is needed."
- **What the source says:** S-02's D9 reads Stripe's payments, Unicode and Java as identifying "a currency by its code alone" (`studies/subjects/S-02/decisions.md`, D9). That is one provider.
- **Fix:** cite D9's reading and mark the generalisation as a reading.

### APG-23. Who fills a service's country list is left unsaid for Sharrwah's own services (note)

- **Where:** `architecture/plan.md` L176.
- **What it says:** "A capability offered only in some countries, a payments service for example, is opened by adding the country to its list".
- **What the source says:** `PLAN.md` section 3, item 1: whether Sharrwah's own company operates a service, "where and when", is the founder's. L188 already says this for the contracting company's table ("the design keeps the table and decides nothing of who is in it").
- **Fix:** add the same line for the country lists of Sharrwah's own services.

### APG-24. DRF-STO-9 and the country reading disagree on Shopify's contracting table (note)

- **Where:** `architecture/plan.md` L163 cites both.
- **What the source says:** `fields.tsv` DRF-STO-9, "the platform's contracting entity, by the merchant's country": BigCommerce only; Shopify "- | not held"; open. `country/evidence.tsv` L9 holds Shopify's three-row table at observed-sh `b22c71ed` (the terms, section 13).
- **Why it matters:** the row's status understates the class; a later change to it reaches the decision through the link (`depends.tsv` L22), at the wrong status.
- **Fix:** route to the domain's corrections: add Shopify's cell to DRF-STO-9 from L9.

### APG-25. Held licence fields that no row reads (note)

- **Where:** `architecture/plan.md` L180, L186 ("no class row holds a licence").
- **What the source says:** true of the merged rows (a search of every domain file finds "licen" only in `matrix.tsv`). But `country/evidence.tsv` L72 quotes Salla's `GET /store/info` as holding "… verified, currency, domain, description, licenses, social", and `studies/class-model/domain/matrix.tsv` L5319 lists Zid's held answer `GET hermod.zid.sa/v1/managers/store/license`. *A reading:* these are the merchant's own licences on the store record, not Sharrwah's (S-06's question).
- **Why it matters:** the plan's conclusion on S-06 is unaffected; the store record (DR-STO-2) may lack a field two references hold.
- **Fix:** route to `studies/class-model/discovery.tsv`, by the filter.

### APG-26. "Regional fit" and "Shopify first" are both weighing rules, and the plan doesn't say how they combine (note)

- **Where:** `architecture/plan.md` L240 against L251.
- **What it says:** L240 weighs differing shapes "against the founder's quality order and regional fit"; L251 reads each decision "against what the reference class establishes, Shopify first".
- **What the source says:** the founder's row of 28 October (file line 25) names regional fit; the row of 14 December (file line 50): "i prefer questions to be raised against shopify first". `PLAN.md` section 6 step 3 weighs a pattern cause "Shopify first".
- **Fix:** say in one line how the two combine: Shopify's shape first, with regional fit a reason to weigh another reference's.

## The decision links and the veto list (check 6, in sum)

- **`rests_as`:** the two `binds` rows of section 7's first ruling (`depends.tsv` L43, L44) fix DRF-PAY-50 and DRF-PAY-51, as section 7 does: right. The `reads` rows of the six first decisions are right where the plan only takes the item as evidence. They are wrong for DR-STO-1 (first-2, first-4), DR-EXT-2 (first-5) and DR-PAY-2 (first-3, `leaves open`), which sections 3 and 4 fix (APG-2). "Each part owns its records" with `none` is defensible: *a reading*, it fixes relations between parts, not any item's shape. Decision 1's three `reads` rows depend on which of its words stand (APG-11). No row uses `assumes`, though the plan takes open or inferred rows as holding in places, such as DRF-STO-2 and DR-CFG-2.
- **Missing and unbased links:** APG-12.
- **The veto list:** `method/veto_list.py` lists one ruling, "Every amount carries its ISO 4217 code". That is what section 7 and the links imply mechanically: section 7's second ruling binds `none`. It is not what the plan as a whole implies: the binding statements of sections 3 and 4, and S-02's rulings the first decisions rest on, are missing, and the tool can't list a first decision's ruling (APG-2). The one entry it lists carries APG-1's unsupported "all five".

## What I couldn't check

- **The commit `c62a8c6`:** not an object in this clone. I reviewed HEAD `61b64ae9` and the working tree's merged rows.
- **Section 1's gap counts (L98):** my recomputation over `merged/interfaces.tsv` and `merged/cells.tsv` gives 574 held cells with no data or events of their own platform (the plan: 572), 278 with nothing that decides them (the plan: 260), and 74 capabilities with none from any platform (the plan: 74). My mapping of keys to platforms (by prefix, leaving out the 90 `S01`/`S02` keys) may differ from the merge's, so I don't report this as a finding.
- **The quality counts (L101):** 3,881 rows and 3,297 Shopify's match `merged/qualities.tsv`; "2,609 from one structure" and "about 2,490 are prices" I did not recompute.
- **Every key in `country/evidence.tsv`:** I checked eight quotes, listed above, not all 120 keys or their sha256 values.
- **The established works:** judged from what is widely known of them, not from the texts, which this machine doesn't hold.
- **`reports/intent-review.md`, section 14, `architecture/plan-review.md` and `studies/class-model/seed/km-source-types.tsv`:** outside the brief's list. I didn't check the plan's uses of them (L54 to L66, L101's APR-7, L240).

## Counts

| Class | Findings |
| --- | --- |
| must fix | 7: APG-1 to APG-7 |
| should fix | 11: APG-8 to APG-18 |
| note | 8: APG-19 to APG-26 |
| **all** | **26** |
