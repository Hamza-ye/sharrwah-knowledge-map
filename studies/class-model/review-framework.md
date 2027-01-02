# Review of the documentation framework, at [`4c27173c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/4c27173c2512aa9e0b008f7210dd4266b4e3cd85)

**What was reviewed.** [`studies/class-model/framework.md`][fw] at commit [`4c27173c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/4c27173c2512aa9e0b008f7210dd4266b4e3cd85), against [`standards-catalog.md`][cat], the only authority on what a standard says; the framework's brief, [`briefs/FW-framework.md`][brief]; and the founder's messages of 27 and 28 December, [sections 1 to 4][fm], read as a stakeholder's input and never as specifications. The reviewer wrote none of them. To check the fit check's inputs and the pilot's cost, the reviewer also read the lines the framework cites in [`PLAN.md`](../../PLAN.md), [`STATE.md`](../../STATE.md) and [`upward-pull.md`](upward-pull.md), the measured cost that [`method-report.md`](method-report.md) records, finding C-11 in [`findings.tsv`](findings.tsv), and one rule of [`CLAUDE.md`](../../CLAUDE.md).

**How it was checked.** The framework's script was re-run, with and without `pilot`. Each quote in its prose was compared by script with the catalog line it cites. The concern-to-viewpoint coverage, the attributable capabilities, the links and the release-pinned locators were counted. Every command is in the appendix.

**Marks.**
- **Blocking** means it must change before part 3, the pilot or the baseline gate builds on the framework. **Minor** means it should change, but nothing that is built next goes wrong without the change.
- F*n* is a line of the framework, C*n* a line of the catalog, S*n* of [`STATE.md`](../../STATE.md), P*n* of [`PLAN.md`](../../PLAN.md), U*n* of [`upward-pull.md`](upward-pull.md), MR*n* of [`method-report.md`](method-report.md), FT*n* of [`findings.tsv`](findings.tsv), CL*n* of [`CLAUDE.md`](../../CLAUDE.md), and FM*n* of the founder's messages.
- *A reading* is the reviewer's own.

**Links.** Every citation is a permalink pinned to [`4c27173c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/4c27173c2512aa9e0b008f7210dd4266b4e3cd85), with `?plain=1` so that the line anchor lands in a Markdown file (and, *an assumption*, in a TSV file). When this was written, [`4c27173c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/4c27173c2512aa9e0b008f7210dd4266b4e3cd85) was 4 commits ahead of `origin/capability-map`, so the links open once it is pushed.

## Verdict

**Not ready to build on yet.** Nine findings must change first. All nine are changes to the framework's text, its script or the pilot's criteria. None needs new evidence or a standard text that was not reached, so a re-review can be done by diff.

**What holds** (checked, not asserted):
- All 121 quotes that the script pairs with a cited catalog line match that line (command A1).
- Each concern K1 to K13 is framed by at least one viewpoint. The concern table's "Framed by" column matches the viewpoints' "Frames" lines exactly (A1).
- Every count the framework gives reproduces at [`4c27173c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/4c27173c2512aa9e0b008f7210dd4266b4e3cd85). Between [`2fa10761`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/2fa10761935923e6023c5018db60285c12987776) and [`4c27173c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/4c27173c2512aa9e0b008f7210dd4266b4e3cd85), the only files that changed besides the framework are [`method/check_surface.py`](../../method/check_surface.py) and [`findings.tsv`](findings.tsv), and the script reads neither.
- Where a form is not a standard's, the framework says so: V2's layers and degrees [F84], V7's requirement attributes [F148], and the texts that were not reached (OI-19).
- The documents a reader would see are established ones: arc42 assembled from the views [F222], C4, MADR, a glossary, an entity-relationship model, state machines, a feature model, the BRS and StRS, and a utility tree.

**What must change first:** the nine blocking findings below.
- B1 to B3: the decision-record rules still let belief rank candidates and order work.
- B4: V2's need contradicts the need that part 3 will build.
- B5: the suspect-link rule leaves out the chain from evidence to need to requirement.
- B6: the founder's own decisions have no form.
- B7 and B8: the pilot's acceptance criteria cannot fail, and its cost is assumed even though measured unit costs exist.
- B9: the link convention has the wrong form for Markdown line anchors and does not check the documents that are not generated, this one included.

## Blocking findings

### B1. A candidate's rank still rests on what its author lists as affected (question 5)
- **The rank comes from a list the author writes.** "each candidate's touch set is computed from the model, by following its `affects` ids to the needs, records, capabilities and contexts they reach" [F336]. Nothing says what evidence an `affects` id needs, or who checks the list:
  - the template's `affects` row cites 42010, Tyree and MADR [F302], and none of them asks for evidence for each element;
  - V11's reader check, "a reader who wrote none of it applies the candidate test" [F200], covers T1 to T3, not the affected set.
- **The script follows no path.** `touch = lambda ids: "rows %d, capabilities %d" % (sum(1 + len(byrec[i]) for i in ids), ...)` [F484] counts the listed records' own rows and capabilities.
  - That is Arnold and Bohner's "starting impact set (SIS#) … the set of objects that are thought to be initially affected by a change" [C352].
  - It is not the estimated set, which is reached through "the search paths tying objects in the SIS# to objects in the EIS#" [C352].
- **The framework's own example shows how much the list moves the rank.** "If it touches DR-ORD-7 and DR-ORD-1, its touch set is 187 rows and 19 capabilities" [F425]. DR-ORD-7 alone is 25 rows and 1 capability (the pilot's output). That one "if" multiplies the rank by 7.5 on rows and by 19 on capabilities.
- **Why it blocks:** the gate re-ranks the queue "by measured risk" [S44]. With the `affects` list unchecked, that measure is the author's belief at one remove, which is the failure the rule says it prevents [F343].
- **What must change:**
  - each `affects` id cites the row that ties it to the decision (here, Shopify's `DraftOrder.order` [F421]);
  - a reader who wrote none of it checks the set before the rank orders anything;
  - until relation targets are held by id (18 of 243, OI-10), the rank is reported as the starting set with its paths listed, and the set actually affected is recorded afterwards [C353].

### B2. The rank's units carry how deeply each hub was read, and that depth has been measured as uneven (question 5)
- **The rank counts rows until needs exist.** "*The rank:* *a choice*, the touch set's counts compared in this order: contexts, then capabilities, then needs" [F337]. "*Until needs and contexts exist,* the rank counts rows and capabilities only" [F341].
- **The upward-pull note measures the domain's rows against Shopify's own pages.** "thin against Shopify's own weight are CHN (0.21) and PAY (0.51). Deep are MKT (4.08), CUS (2.65), INV (2.53) and MKS (2.30)" [U128]. The note marks this a reading, made by its proxy.
- **So a count of rows measures reading depth as well as reach.** A decision on a hub read deeply outranks an equal decision on a hub read thinly.
- **The uncertainty the rule reports beside the rank is about something else.** It is "the share of touched needs whose realizations differ, or whose Shopify fit is partial or a misfit" [F338], not depth.
- **Why it blocks:** every rank uses these units until part 5 produces needs, and so does the re-ranking at the gate [S44]. *A reading:* money and country were over-ranked by a measure built from the order and depth of earlier work [F343]. This rule removes the bias the trace carried, but keeps the bias the reading depth carries.
- **What must change:** until needs exist, choose one of these:
  - rows never order decisions across hubs, and capabilities do, each rank shown with its hubs' depth ratio from the upward-pull measure;
  - or the rank is normalized by that ratio, and the normalization is marked a choice.

### B3. A hypothesis can still order work (question 5)
- **The rule says a hypothesis orders nothing.** "a candidate raised as a question without evidence is a hypothesis. It is recorded with the evidence that would settle it, and it orders nothing until measured" [F339].
- **But its work still enters the queue.** "The work an issue implies goes to [`STATE.md`](../../STATE.md)'s queue, the only list of open work" [F327]. Nothing says where the work that would measure a hypothesis sits in that queue.
- **That is how the failure arose.** Money and country "were ranked riskiest from the order in which the early subjects ran" [F343]: an order of work, which then made the model deeper where it pointed (B2).
- **The template has no state for a hypothesis.**
  - `issue_status` is "raised, argued, settled, dodged, substituted" [F297], and `status` holds MADR's five values [F298].
  - "*Hypothesis:*" [F319] and "*Candidate:*" [F320] are in neither vocabulary.
  - V11's mechanical checks [F199] include none that a hypothesis carries no rank and no place in the order.
- **What must change:**
  - a stored state for a hypothesis, or the rule that an issue with an empty `evidence` field is one;
  - a mechanical check that a hypothesis has no rank;
  - a rule its author does not set for where a hypothesis's measuring work is queued (for example, at the open issue it would fill, in the order section 5 already gives);
  - each hypothesis's outcome recorded once it is measured, confirmed or not, so that the founder can see how often belief was right.

### B4. V2's need contradicts the need that part 3 will build (question 4)
- **V2 puts rows beneath a need.** "the need list: a statement naming no platform's mechanism, its parent, its capability, and the rows beneath it as how each platform meets it ([`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7346c4cb0f56883d493d317ed7b7e29cc84981fc/PLAN.md?plain=1#L20) L20)" [F87].
- **Everywhere else, a row becomes a need.**
  - OI-1: "Part 3 makes the row a need" [F375].
  - The pilot: "All 25 rows are restated as needs" [F429], and "25 needs restated, twice" [F443].
  - Part 3's design: "a row is a need; each platform's cell says how it meets it" [S37].
  - The plan line that V2 cites: "The mechanisms stay linked beneath the need, as how it is met" [P20]. The mechanisms are the cells, not the rows.
- **Two rows can state one need.** The "186 needs held in another row" [F377] make this a real case, and nothing says how the two rows are joined.
- **The need's parent has no source.** V2's "its parent" [F87] is in no list of inputs [F90], and no step produces it.
- **Why it blocks:** part 3 designs the need's columns from V2 in the same step as the pilot [S27]. The pilot cannot write a single need until those columns exist: need, layer, degree, definition, the cell's search state, and from-state and to-state (OI-1, OI-2, OI-8, OI-9 and OI-10).
- **What must change:**
  - V2 states one cardinality. By the plan [P20] and part 3's design [S37], that is a row restated as a need, with the platforms' cells beneath it.
  - V2 says how two rows that state one need are joined.
  - V2 says where a need's parent comes from, or drops it.
  - The framework says that the pilot's columns are part 3's draft, inspected before the slice runs.

### B5. The suspect-link rule leaves out the chain the founder is concerned about (questions 3 and 4)
- **What K5 asks.** "When a source changes or is found wrong, what does that affect, and is the affected work marked until it is checked again?" [F32].
- **What CR-4 covers, as written.** "*What it covers:* decision ranks, non-risks (L222), and the 50 rows that rest on the early subjects' captures" [F256].
- **What that leaves out:**
  - a fit's Shopify locator (V2);
  - a need's cells;
  - a requirement's need (CR-5);
  - a capability page's lists (CR-1);
  - a variation point's building block (CR-6).
- **Why those links matter.** The founder's concern turns on them: "i do not see a document built from basis that are disapproved from the domain and references" [FM31]. If a row under a need is corrected, the need, its fit and its requirement stay unmarked. The standards ask for the change to travel: "Changes to the baseline need to be re-propagated through this chain" [C321], and "If you change the contents of either artifact, the status of the link becomes suspect" [C338].
- **Why it blocks:** part 3 designs the columns. If each link is to store "the version of each end at which it was checked" [F253], the columns have to carry those versions from the start.
- **What must change:**
  - CR-4 covers every link that a view is generated from;
  - criterion 10 [F437] tests one such chain end to end: an evidence row, then its need's fit, then the decision's rank.

### B6. The founder's own decisions have no form (question 3)
- **The test admits architecture decisions only.** T2: "It affects structure, a quality, an interface or a dependency" [F331].
- **But the founder takes other kinds of decision.** SH1 "Decides what Sharrwah is, its scope, markets and business model, and passes each gate" [F15], and K7 asks "Who decides the business model" [F34].
- **The gate is planned to bring the founder decisions as records.** "restating those is the founder's, brought to the gate as proposed decision records" [S15]. And: "each decision waiting as a proposed record, showing what it touches and whether it can wait" [S22].
- **Those decisions fail T2.** *A reading:* restating founder row 34, which sets an order of work [F379], affects no structure, quality, interface or dependency. So the framework gives such a decision no record.
- **The founder asked for this for every decision and question:** "when you ask me about a decision, or a question, i need to see what the answer will touch" [FM19].
- **The catalog already holds the forms:**
  - a gate's outputs, "Go, Kill, Hold, or Recycle" [C414];
  - product line scoping, which "analyzes the products from an economic point of view" [C288];
  - 26551's "go/no-go decision" [C309].
- **Why it blocks:** the founder's decisions at the gate are the next use of these forms.
- **What must change:**
  - a record kind for a decision the founder takes: scope, markets, business model, a gate, or a founder row restated;
  - the same fields for evidence, what it affects and deferral, under the same evidence rule;
  - for its test, *the decision is SH1's*, in place of T2;
  - where the record lives before and after the founder decides, since [`founder-decisions.tsv`](../../founder-decisions.tsv) holds only decided rows.

### B7. The pilot's acceptance criteria cannot fail on the question the pilot exists to answer (question 6)
- **What the pilot is for.** The founder asked that the framework be "built on only once it is shown to fit, and not to stall on inputs still incomplete; a feasibility rationale before commitment" [S26].
- **Criteria that any result passes:**
  - "Each of V1 to V13 has one view for CM-ORD-005, or a known issue saying why not" [F428]. Seven of the views are "*Not yet*" [F403], so seven known issues pass it.
  - "with their agreement reported" [F429];
  - "The second reader's kappa on the layer is reported with its n, and below 0.61 the disagreements are listed" [F430];
  - "placed in one context, *as a reading*" [F434];
  - "The actual cost is recorded against the estimate below" [F439].

  No criterion says which result shows that the framework does not fit, or what happens then.
- **The catalog asks for criteria set ahead.** A gate's "deliverables are clearly specified ahead of time" [C412], and its "Readiness criteria address whether the project is sufficiently mature for the next Stage" [C413].
- **The pilot is drawn from the cases where the main misfit cannot arise.**
  - "every row of the capability must sit on records linked to it alone" [F410].
  - Of the 180 capabilities that reach a record, 4 meet that rule, and 9 of the 51 records link one capability (command A2).
  - *A reading:* a pass shows the framework fits where OI-5 does not arise. It cannot show fit for the other 176, which is where V1's pages and CR-1 will be built.
  - OI-5 reaches the slice anyway: the decision it raises touches DR-ORD-1, which links 18 capabilities (A2).
- **What must change:**
  - each criterion gets a pass and a fail;
  - an exit rule, fixed now, names the results that send the framework back before part 5. For example: a viewpoint's mechanical check cannot be run on the slice; a need cannot be stated without a platform's term; kappa stays below 0.61 after one sharpening; the cost runs past its top;
  - the framework says what a pass does not show, which is fit where records link several capabilities. It either tests OI-5 on DR-ORD-1's capabilities, or carries it to the gate as a named open risk.

### B8. The estimate is assumed, though measured unit costs exist for the same work (question 6)
- **The estimate.** "*The cost:* *an assumption*, 3 to 6 million agent tokens a brief, so 18 to 36 million in all. No measured unit cost is among the inputs this framework read" [F454].
- **The working files measure units for the same kinds of work:**
  - S2-ZD-1, which searched Zid for cells that held nothing: "59.3 million tokens over 201 requests, for 90 rows covering 72 cells … about 660,000 tokens a row" [MR624]. That was "about two and a half times the top" of what it assumed [MR625].
  - Step 6's Shopify reads: "137 thousand a row" [S188], "110 thousand a row" [S199] and "182 thousand a row" [S177].
- **At those rates, criterion 4 alone is about 10 to 57 million tokens.** Its 87 cells [F431] times 110,000 to 660,000 tokens give that range. Even the low end is above the 3 to 6 million assumed for that brief. The high end is above the whole pilot's 18 to 36 million. *A reading:* the cells belong to the other platforms, so S2-ZD-1's unit is the closer one.
- **Why it blocks:**
  - the founder's go at the gate commits this cost;
  - "a batch past its top comes back before the rest runs" [S183];
  - an estimate below every measured unit therefore makes the pilot stop and come back by design, which is the stall the founder asked to avoid [S26].
- **What must change:** the estimate for each brief is derived from these measured units, each named. The assumption stays only where no unit exists: the generators and the architecture slice.

### B9. G6's link form and check fall short of the founder's requirement, and the framework does not meet it itself (question 3)
- **The requirement.** All links and citations open on GitHub's web interface: finding C-11 [FT138], from the founder on 28 December.
- **This file does not meet it.** The framework holds 0 Markdown links and 232 bare line references, and each of its paths is backticked text (A3). C-11 counts "36 citations in the Markdown files are still plain backticked keys" [FT138]. This file alone holds 232 bare line references, so that count does not measure what remains.
- **G6's permalink form lacks `?plain=1`.**
  - Its form is `https://github.com/<owner>/<repo>/blob/<sha>/<path>#L<n>-L<m>` [F61].
  - GitHub shows a Markdown file rendered, and a line anchor lands only in the source view, which `?plain=1` opens.
  - This repository already uses that form: [P31] links the 24 October message as `…method-accepted.md?plain=1#L48`.
  - The catalog, PLAN, STATE and the briefs, where most citations point, are Markdown. GitHub also renders TSV files as tables, and the anchor's behaviour there is worth checking once.
- **A relative link drifts.** G6's in-repository form is "a relative link" [F60], which opens the file at whatever ref is being read. A line citation into a file that keeps changing (the catalog, PLAN) then lands on another line. A fact cited at a commit needs a permalink.
- **The check skips what is not generated.** It covers "every link in a generated view" [F64]. The decision records' prose (one MADR file per record [F327]), reports, briefs and this framework are not generated, so they go unchecked.
- **Release-pinned evidence has no form.**
  - 295 rows cite the WooCommerce release by checksum, and for 25 of them that is their only locator (A4).
  - G6 has no form for such a citation.
  - V4's check asks that each record and field cite "a locator at a commit" [F113]. The 6 fields among the 25 fail it as worded.
- **Why it blocks:** part 3 builds the rendering and the check from G6 (C-11's routing [FT138]).
- **What must change:**
  - `?plain=1` on every line anchor into a rendered file;
  - permalinks for any citation bound to a line or a commit, and relative links only for moving between whole files;
  - the check run over every Markdown file the work writes;
  - a form for evidence pinned by a release;
  - this file's citations made into links before the gate.

## Minor findings

### Question 1: faithful to the standards
- **m1. Which edition of 42010 is claimed.**
  - The framework describes itself as a framework that "(in its 2011 form) conforms when…" [F3], and it leaves out perspectives and aspects [F9].
  - The 2022 edition's required content lists "6.3 stakeholder perspectives; … 6.5 aspects" [C31], and "Tailoring" is "neither required nor permitted" when conformance is claimed [C15].
  - Say that conformance is claimed against the 2011 requirements for a framework [C38], and not against 2022.
- **m2. What arc42 lacks.**
  - The framework says it "supplies the parts of 42010 that arc42 lacks: the stakeholders, concerns, viewpoints and correspondences" [F45].
  - But arc42's section 1 holds "relevant stakeholders and their expectations" [C53].
  - The catalog's claim is that arc42 lacks "the viewpoint specifications, stakeholder-to-concern mapping or correspondence rules", and it marks that claim *a reading* [C72]. Correct the list, and carry the mark.
- **m3. V1's page has no source.**
  - The page holds "its name, description and parent, the needs it serves (V2), the records it requires (V4), its fit and variability (V2, V3), and the decisions that affect it (V11)" [F73]. No quote gives this layout.
  - TOGAF's headings, which were reached, give a capability definition's content: 10.1.1 "Naming Convention", 10.1.2 "Description", and under 10.2, People, Processes, Information and Resources [C266].
  - Value streams are quoted in V1 [F69] but framed by no viewpoint.
  - Mark the layout a choice and map it to those headings. Say whether value streams are in, or out as a known issue.
- **m4. V2 borrows 26551's application engineering.** It applies 26551's "identify gaps between domain features and application specific features" [F83] to Shopify's fit. But application engineering means "to develop applications by exploiting the domain assets" [C286], and Shopify is a reference, not an application built from Sharrwah's domain assets. Mark it *a reading*, or rest V2 on the plan's fit-gap frame [P19].
- **m5. V3's feature model.**
  - V3 has "the feature model over the needs" [F101]. FODA's features are "the attributes of a system that directly affect end-users" [C191], which 26550 calls "syntheses of the needs of stakeholders" [C289], one level above the needs.
  - FODA's documentation also holds "a structure diagram showing a hierarchical decomposition of features" [C191], which V3 drops.
  - 26550's basis for variability, "the careful analysis of target markets, available technologies, offerings of competitors" [C295], is wider than V3's market cause.
  - Mark features-as-needs a choice, and say that the plan narrows the basis.
- **m6. V4 quotes a rule meant for a bounded context.** "Within its context", V4 says, a model "needs to be unified - that is to be internally consistent" [F109]. V4 is the class-wide model, which keeps homonyms as separate meanings [F246], and no context exists yet. The quote belongs to V9.
- **m7. V5 drops half of FODA's functional model.** FODA's model is a "functional model (data-flow and finite state machine)" [C188]. V5 drops the data flow and adds "an actor-and-action table, each action with its authority" [F120], unmarked. The table follows the columns held in [`actors.tsv`](domain/actors.tsv) (`action`, `authority`), so it is a sound choice. Mark it one, and say whether data flow is out.
- **m8. V7's mappings.**
  - "Its content is the founder's: mission, goals, business model and policies" [F144]. The BRS headings also hold "business environment, … information environment, business processes" [C241], which the evidence can feed. This is an unmarked choice.
  - "the StRS, as the domain requirements" [F145] maps 29148's StRS [C242] onto 26551's domain requirements [C306]. This is also a choice.
  - "a second reader validates the StRS" [F151] uses the wrong term. Validation is "confirmation that requirements … define the right system as intended by the stakeholders", while confirming that they "are well-formed" is verification [C253]. A second reader verifies; the stakeholders validate.
- **m9. V8's check and verdict (also question 4).**
  - Its check asks that "each actor kind appears on it" [F158]. One of the seven kinds is `platform` (13 rows), which is, *a reading*, the system itself. C4's context diagram draws people and systems "directly connected" to "A single software system" [C83].
  - Its verdict is "**in part**" [F364], yet it names no failing check and no open issue, against the framework's own definition that "in part means the view can be produced, but a check fails and stands as a known issue" [F353].
  - Its input "the slots stated in [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7346c4cb0f56883d493d317ed7b7e29cc84981fc/PLAN.md?plain=1#L10) L10, not by element" [F364] has no producer.
- **m10. V9's rule and OI-19's routing.**
  - The rule "each record lies in exactly one context, or in a named Shared Kernel or Published Language" [F173] misreads Published Language. That pattern is a "well-documented shared language … as a common medium of communication" [C169], the form of a relation, not a place where a record lies.
  - The DDD quotes come from secondary sources, and "each quote must be checked against the Reference before anything rests on it" [C156].
  - OI-19 says "buying the paywalled texts is spending money" [F393]. But Evans's Reference is "CC BY 4.0", blocked only by "a Cloudflare challenge" [C156], and TOGAF "requires an Open Group sign-in" [C262].
  - Route the Reference as a fetch that costs nothing, for instance by the founder's local agent [F19], and TOGAF to the founder as an account. Keep "spending money" for the ISO texts and FORM.
- **m11. V10 puts state machines in dynamic diagrams.** It has "dynamic diagrams for the state machines of V5" [F182]. A C4 dynamic diagram shows how elements "collaborate at runtime to implement a user story, use case, feature" [C90]. For "state machines", C4 says to "supplement the C4 diagrams" [C92].
- **m12. V13's order and the place of evaluation results.**
  - "the list is ordered by the measured rank (section 4)" [F220] replaces ATAM's priority without being marked a choice. ATAM prioritizes scenarios "via a voting process involving the entire stakeholder group" [C213], and ties each risk to "one or more utility tree sub-factors" [C230]. Show both the scenario's priority and the decision's reach.
  - V13 drops arc42's "suggested measures to minimize, mitigate or avoid risks" [C63]. Keep them.
  - "An AD includes the results of any architecture evaluations conducted" [C35], but the arc42 assembly has no place for them, and the founder's lightweight ATAM is left as "a matter of process" [F46].
- **m13. CR-4's independent reader.** "A reader who wrote neither end sets it to valid or invalid (L339)" [F254]. IBM says only "A person must verify" [C339]. The independence comes from NASA's audits [C424]; cite that.
- **m14. adr-tools.** "the convention of adr-tools" [F327] has no source in the catalog.
- **m15. Criterion 12 borrows terms.** "The estimate is the estimated impact set and the actual cost the actual set (L352, L353)" [F439]. Those are sets of objects that a change affects [C352], not costs. Keep the comparison, and drop the borrowed terms.
- **m16. T3 and the script count different things.** T3 says the cost is "shown by the stored fields of the records the decision shapes" [F332]. The script counts every row of a record, its rules, actors, events, settings and extensions included [F484].

### Question 2: invented where an established form exists
- **m17. The founder's wording used as vocabulary.**
  - "touch set" [F336] renames Arnold and Bohner's "estimated impact set" [C352].
  - The Deferral field, "what it touches; whether keeping it open is safe …; what changes when it is taken later" [F313], restates the founder's words, "what the answer will touch, … keeping something open, or deferred is ok, … what it will change if later triggered" [FM19], through the catalog's section heading [C482].
  - This repository's rule: "Never adopt the founder's wording as the method's vocabulary" [CL38].
  - The same template already has an established field for each part:
    - what it touches: `affects`, and the impact set;
    - whether keeping it open is safe: Tyree's Assumptions [C128] and van Heesch's "Depends on" [C150];
    - what changes later: Tyree's Implications [C130] and MADR's "if/when it should be re-visited" [C121].
  - Keep only FODA's binding time [C191] as a new field, and mark it a choice.
- **m18. Choices that are not marked as choices:**
  - V1's page (m3);
  - V3's features as needs (m5);
  - V5's actor table (m7);
  - V7's BRS and StRS mappings (m8);
  - V10's dynamic diagrams (m11);
  - V13's order (m12);
  - the path's "Hypothesis" [F319] and "Candidate" [F320];
  - CR-4's scope (B5).
- **m19. The system's users are not stakeholders.**
  - "*A choice:* this way, what a merchant needs comes from the evidence and never from this document's wording" [F22]. The reason is sound.
  - But 42010's stakeholder includes "classes thereof, having an interest … in an entity of interest" [C20].
  - Without the users, V12's "the stakeholders set the priorities" [F211] means SH1 to SH6, and among them engineering and the agents that work from briefs.
  - So agents would vote on quality priorities, a priority traced to agents' framing, which the founder asked to avoid [FM31].
  - List the classes the system serves as stakeholders, whose concerns are V2's needs and V12's evidence. Keep the priority vote to SH1, on the evidence. Fix this before item 1b.

### Question 3: serving what the messages are about
- **m20. Nothing produces the business-model options.**
  - V7 says: "The references' options appear beside it as evidence (K7)" and gives "for example the 29 plan-gated settings" [F144]. OI-12 says the founder's are "brought as questions, with the references' options" [F386].
  - No step produces the options, and plan gates are only one part of a business model.
  - The founder asked exactly this [FM27]. Add an open issue with its producer: which records show the platforms' revenue and pricing mechanisms.
- For the rest of question 3, see the summary below: B6, B9, m17 and m19 are the gaps.

### Question 4: the fit check
- **m21. Four inputs have no producer.**
  - "Today all 367 names carry platforms' terms" [F77], so every name fails V1's reader check, and no open issue restates them.
  - With V8's slots (m9), the need's parent (B4) and K7's options (m20), that makes four inputs with no producer.
  - Yet the framework says "nothing in the framework asks for an input that no step produces" [F405].
- **m22. "Needs" used for rows.** "Step 6 found Shopify meeting 585 of 811 needs" [F358] sits in the section that says "The rows are items, each a platform's mechanism, not needs" [F351]. Call them rows.
- **m23. A reading quoted as a measure.** "The domain's own measure puts them at about Shopify's weight: 20.8% of rows against 22.6%" [F343]. The source says "*A reading:* by this proxy", and its 20.8% counts "EXT's three money records too" [U129]. Keep both qualifications.
- **m24. Whether each rule holds now.** The template asks to "record whether the rule holds (is satisfied) or otherwise record all known violations" [C42]. Only CR-1 records a violation [F244]. Give each rule its standing now: it holds, it is violated, or it cannot be checked yet, with its open issue.
- **m25. The commit the counts were made at.** "run from the repository root at [`2fa10761`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/2fa10761935923e6023c5018db60285c12987776)" [F5]: the framework did not exist at that commit. The data the script reads is unchanged up to [`4c27173c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/4c27173c2512aa9e0b008f7210dd4266b4e3cd85), so say that the data is at [`2fa10761`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/2fa10761935923e6023c5018db60285c12987776).

### Question 7: heavier than it needs to be
- **m26. Seven views that would be stubs.** The slice asks for a view of each of V1 to V13 [F428], while seven are "*Not yet*" [F403]. *A reading:* seven documents that hold only known issues serve no reader. One known-issues list for the views whose inputs are not yet produced meets "a record of any known issues within a view" [C34] just as well.
- **m27. The template's fields.** Its 22 rows carry:
  - two status vocabularies (`issue_status` [F297] and `status` [F298]), with van Heesch's states aligned to them as a reading [F325];
  - `group` [F300], and `consulted` and `informed` [F299], tied to no concern K1 to K13;
  - `History` [F316], which duplicates van Heesch's chronology [C150] and git;
  - and the Deferral field, which duplicates four other fields (m17).

  Meanwhile the one state that the evidence rule needs has no field (B3). Use one lifecycle field, plus the fields that some concern needs.
- **m28. What generation removes.** "arc42's objection is the cost of upkeep, which generation removes" [F278]. Generation removes the rendering. Each link's judgment, and CR-4's re-check by a reader [F254], remain, and neither is estimated. Mark it a reading, and estimate the re-check for each change.

## Answers to the seven questions

1. **Faithful to the standards?** Mostly. The quotes are exact (A1). Where the framework says more than its quote, it does so in m1 to m16. Every standard it applies is cited to a catalog line, except adr-tools (m14). The plan's own references (Parnas, the last responsible moment, kappa at 0.61) are cited to [`PLAN.md`](../../PLAN.md), their authority here. The DDD clauses rest on secondary quotes that the catalog says to check first (m10).
2. **Invented where an established form exists?** The framework's own vocabulary takes the founder's words where established names exist (m17). The choices left unmarked are listed in m18. The marked choices are reasoned, but the stakeholder choice has a cost (m19).
3. **Does it serve what the messages are about?**
   - Documents a reader already knows: yes.
   - Decisions that show what they touch and whether they can wait: for architecture decisions only (B6), and what they touch is the author's list (B1).
   - Gaps surfaced first: yes, in 19 open issues, with four unrouted (m21).
   - Traced to evidence, never to framing: G2 and K2 serve it, with the exceptions in B1 to B3, m17 and m19.
   - Links that open on GitHub: no (B9).
4. **The fit check:**
   - Its counts reproduce.
   - The verdicts are right, except V8's (m9).
   - Four inputs have no producer (m21).
   - V2's need must be fixed before part 3 (B4), and CR-4 must cover the chain (B5).
5. **The decision-record rules:** a candidate can still be ranked by belief, through its `affects` list (B1) and through the units that carry reading depth (B2). A hypothesis can still order work through the queue (B3).
6. **The pilot:**
   - Its choice is made on measured inputs, reproducibly, and with its sensitivity reported. But the attribution rule leaves 4 candidates, and the margin under the alternative weighting is 0.02 [F417].
   - Its criteria are fixed now, but several cannot fail, and a pass cannot show fit where OI-5 arises (B7).
   - Its estimate is assumed, against measured units (B8).
7. **Will it stall, or is it heavier than it needs?** It will stall on its own estimate (B8). It is heavier than it needs in the views that would be stubs (m26) and the template's fields (m27).

## What this review could not check
- Whether GitHub's table view of a TSV file honours `#L` anchors (B9): it was not tested.
- Whether the cost of capturing other platforms' cells per row (S2-ZD-1) carries over to the pilot's 87 cells (B8): *a reading*, not measured.
- Whether the capability links on records carry a depth bias, as the rows do (B2): not measured. The ratios measured are for rows by hub.

## Appendix: the commands
From the repository root, at [`4c27173c`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/4c27173c2512aa9e0b008f7210dd4266b4e3cd85).

```sh
sed -n '/^```python$/,/^```$/{//!p}' studies/class-model/framework.md | python3 -I -          # every label: all reproduce
sed -n '/^```python$/,/^```$/{//!p}' studies/class-model/framework.md | python3 -I - pilot    # CM-ORD-005 0.74; 87 not-held cells
```

**A1. The quotes, the coverage and the links.** The script prints `quotes 121 mismatches []`; then each K-id followed by `True`, where the concern table and the "Frames" lines agree; then `links 0 bare-L 232`.

```sh
python3 -I - <<'EOF'
import re
fw = open("studies/class-model/framework.md").read().splitlines(); cat = open("studies/class-model/standards-catalog.md").read().splitlines()
n = lambda s: re.sub(r"\s+", " ", s).strip(); bad = []; k = 0
for i, l in enumerate(fw[:455], 1):
    for m in re.finditer(r'"([^"]+)"[^"]{0,80}?\(L(\d+)(?:\s*(?:to|–|-)\s*L?(\d+))?', l):
        k += 1; a, b = int(m.group(2)), int(m.group(3) or m.group(2)); t = n(" ".join(cat[a-1:b]))
        if any(n(p) not in t for p in [p.strip(" .,;") for p in m.group(1).split("…")] if p): bad.append((i, a))
print("quotes", k, "mismatches", bad)
fr, cur = {}, None
for l in fw:
    if re.match(r"\*\*V\d+\.", l): cur = re.match(r"\*\*(V\d+)", l).group(1)
    if l.startswith("- *Frames:*"): [fr.setdefault(x, set()).add(cur) for x in re.findall(r"K\d+", l)]
for l in fw:
    m = re.match(r"\| (K\d+) \|.*\| ([^|]*) \|$", l)
    if m: print(m.group(1), set(re.findall(r"V\d+", m.group(2))) == fr.get(m.group(1)))
t = "\n".join(fw); print("links", t.count("]("), "bare-L", len(re.findall(r"\bL\d+\b", t)))
EOF
```

**A2. The attributable capabilities.** The script prints `4 9 18`.

```sh
python3 -I - <<'EOF'
import csv, re, collections as C
csv.field_size_limit(10**9)
recs = {r["id"]: r for r in csv.DictReader(open("studies/class-model/domain/records.tsv", newline=""), delimiter="\t")}
r2c = {i: [c for c in re.split(r"[;,\s]+", r["cap_ids"]) if c] for i, r in recs.items()}; c2r = C.defaultdict(list)
for i, cs in r2c.items(): [c2r[c].append(i) for c in cs]
print(sum(all(len(r2c[i]) == 1 for i in rs) for rs in c2r.values()), sum(len(v) == 1 for v in r2c.values()), len(r2c["DR-ORD-1"]))
EOF
```

**A3.** The link and line-reference counts are the last line of A1's output.

**A4. The release-pinned locators.** The script prints `295 25`: the rows that cite the WooCommerce release by checksum, and those with no locator at a commit.

```sh
python3 -I - <<'EOF'
import csv, re
csv.field_size_limit(10**9); D = "studies/class-model/domain"
rows = [r for t in ["records","actors","events","extensions","fields","rules","settings","states"] for r in csv.DictReader(open(f"{D}/{t}.tsv", newline=""), delimiter="\t") if r.get("status")]
print(sum("woocommerce-11.2.1:" in r["evidence"] for r in rows), sum(not re.search(r"@[0-9a-f]{7,40}", r["evidence"]) for r in rows))
EOF
```

[fw]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1
[cat]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1
[brief]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/briefs/FW-framework.md?plain=1
[fm]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/founder-messages/2026-12-28-established-documents-and-decisions.md?plain=1
[C15]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L15
[C20]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L20
[C31]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L31
[C34]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L34
[C35]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L35
[C38]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L38
[C42]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L42
[C53]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L53
[C63]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L63
[C72]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L72
[C83]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L83
[C90]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L90
[C92]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L92
[C121]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L121
[C128]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L128
[C130]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L130
[C150]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L150
[C156]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L156
[C169]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L169
[C188]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L188
[C191]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L191
[C213]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L213
[C230]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L230
[C241]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L241
[C242]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L242
[C253]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L253
[C262]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L262
[C266]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L266
[C286]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L286
[C288]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L288
[C289]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L289
[C295]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L295
[C306]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L306
[C309]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L309
[C321]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L321
[C338]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L338
[C339]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L339
[C352]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L352
[C353]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L353
[C412]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L412
[C413]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L413
[C414]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L414
[C424]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L424
[C482]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/standards-catalog.md?plain=1#L482
[CL38]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/CLAUDE.md?plain=1#L38
[F3]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L3
[F5]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L5
[F9]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L9
[F15]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L15
[F19]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L19
[F22]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L22
[F32]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L32
[F34]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L34
[F45]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L45
[F46]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L46
[F60]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L60
[F61]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L61
[F64]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L64
[F69]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L69
[F73]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L73
[F77]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L77
[F83]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L83
[F84]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L84
[F87]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L87
[F90]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L90
[F101]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L101
[F109]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L109
[F113]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L113
[F120]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L120
[F144]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L144
[F145]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L145
[F148]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L148
[F151]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L151
[F158]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L158
[F173]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L173
[F182]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L182
[F199]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L199
[F200]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L200
[F211]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L211
[F220]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L220
[F222]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L222
[F244]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L244
[F246]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L246
[F253]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L253
[F254]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L254
[F256]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L256
[F278]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L278
[F297]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L297
[F298]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L298
[F299]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L299
[F300]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L300
[F302]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L302
[F313]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L313
[F316]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L316
[F319]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L319
[F320]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L320
[F325]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L325
[F327]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L327
[F331]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L331
[F332]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L332
[F336]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L336
[F337]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L337
[F338]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L338
[F339]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L339
[F341]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L341
[F343]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L343
[F351]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L351
[F353]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L353
[F358]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L358
[F364]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L364
[F375]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L375
[F377]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L377
[F379]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L379
[F386]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L386
[F393]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L393
[F403]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L403
[F405]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L405
[F410]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L410
[F417]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L417
[F421]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L421
[F425]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L425
[F428]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L428
[F429]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L429
[F430]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L430
[F431]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L431
[F434]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L434
[F437]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L437
[F439]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L439
[F443]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L443
[F454]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L454
[F484]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/framework.md?plain=1#L484
[FM19]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/founder-messages/2026-12-28-established-documents-and-decisions.md?plain=1#L19
[FM27]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/founder-messages/2026-12-28-established-documents-and-decisions.md?plain=1#L27
[FM31]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/founder-messages/2026-12-28-established-documents-and-decisions.md?plain=1#L31
[FT138]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/findings.tsv?plain=1#L138
[MR624]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/method-report.md?plain=1#L624
[MR625]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/method-report.md?plain=1#L625
[P19]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/PLAN.md?plain=1#L19
[P20]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/PLAN.md?plain=1#L20
[P31]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/PLAN.md?plain=1#L31
[S15]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/STATE.md?plain=1#L15
[S22]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/STATE.md?plain=1#L22
[S26]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/STATE.md?plain=1#L26
[S27]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/STATE.md?plain=1#L27
[S37]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/STATE.md?plain=1#L37
[S44]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/STATE.md?plain=1#L44
[S177]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/STATE.md?plain=1#L177
[S183]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/STATE.md?plain=1#L183
[S188]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/STATE.md?plain=1#L188
[S199]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/STATE.md?plain=1#L199
[U128]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/upward-pull.md?plain=1#L128
[U129]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/4c27173c2512aa9e0b008f7210dd4266b4e3cd85/studies/class-model/upward-pull.md?plain=1#L129
