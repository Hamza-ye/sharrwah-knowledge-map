# Brief: the documentation framework, revised from the standards themselves

**Why.** [`studies/class-model/framework.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/framework.md) is a draft, marked not in force. Its independent review found 9 blocking and 28 minor findings ([`studies/class-model/review-framework.md`](../review-framework.md)). Two corrections stand in the findings register ([`studies/class-model/findings.tsv`](../findings.tsv)):
- **C-13:** the domain's analysis lays out the understanding, and the options left to choose, before anyone asks the founder what Sharrwah is, its scope, markets or business model. The founder chooses among laid-out options, or defers them, at a gate. Their decisions on record already settle much of it: scope is the class's capabilities, and nothing the class shows is ruled out ([`founder-decisions.tsv`](../../../founder-decisions.tsv), with [`decisions-in-force.tsv`](../../../decisions-in-force.tsv)).
- **C-14:** the framework is derived from what each standard requires, applied whole. The system's stakeholders are taken from the domain. The founder's messages are one stakeholder's input, never the origin of an engineering rule. The draft named the founder's messages as the first origin of 7 of its 13 concerns.

You revise the framework on that basis. The draft carries no weight for being there: keep what the standards and the review support, and rewrite the rest.

**Read** (all paths under `/home/user/capability-map/`):
- [`studies/class-model/standards-catalog.md`](../standards-catalog.md), whole: the only authority on what a standard says.
- [`studies/class-model/framework.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/framework.md), the draft, with its embedded script.
- [`studies/class-model/review-framework.md`](../review-framework.md), whole.
- [`studies/class-model/findings.tsv`](../findings.tsv), rows C-1 to C-14.
- [`PLAN.md`](../../../PLAN.md#1-the-aim-and-the-safe-shore), section 1, "The needs the class serves, each fitted against Shopify first": the frame in force.
- [`studies/class-model/domain/actors.tsv`](../domain/actors.tsv): the system's stakeholders.
- For measured unit costs (finding B8): [`studies/class-model/method-report.md`](../method-report.md) around line 624, and [`STATE.md`](../../../STATE.md)'s step 6 records.
- For the fit check: the draft's script and the files it reads.

**Write** [`studies/class-model/framework.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/framework.md) in place. Keep it short enough for an agent to read before working.
1. **Derive it from the standards, whole.**
   - Start from what each standard in the catalog requires: 42010's required contents of an architecture description and the concerns it must consider, as far as the catalog quotes them; arc42's full template; FODA's domain-analysis products; 29148's information items; ATAM's steps and outputs; the product-line scoping clause.
   - Add a **completeness table**: each standard's required element, and where the framework applies it. Where an element is left out, say so and why, as *a choice*.
2. **Stakeholders from the domain:** merchants, their staff, buyers, partners and app developers, and the platform's operators, with their concerns. The founder is one stakeholder, who chooses at gates among the options the domain lays out (C-13).
3. **Origins:** every engineering rule cites its standard. A founder message appears only where it adds a concern that no standard and no domain stakeholder carries, and only as that stakeholder's input (C-14).
4. **Take every blocking finding, B1 to B9, and every minor one you can verify:**
   - **B1:** a candidate's rank comes from an impact set computed from the model's links, not from a list its author writes.
   - **B2:** a rank must not inherit how deeply each area happened to be read.
   - **B3:** a hypothesis has no rank and no place in the queue until it is measured.
   - **B4:** how the rows that state one need are joined.
   - **B5:** suspect links cover the whole chain, from evidence to need, fit and requirement.
   - **B6:** the founder's own decisions get a form. MADR is "Markdown Any Decision Records": check the catalog.
   - **B7:** the pilot's acceptance criteria can fail, it has an exit rule, and the capability is chosen so its result says something about the others.
   - **B8:** its cost is estimated from the measured unit costs, with the stop rule in view.
   - **B9:** the link forms: `?plain=1` for line anchors into Markdown, a form for citations by the WooCommerce release's checksum, and a check that covers the framework itself.
   - **m17:** the established terms, such as Arnold and Bohner's "impact set" and 42010's "affected elements", in place of words taken from the founder's messages.
5. **Open with** "Not in force until its re-review passes". **End with** "Review taken": each finding, and what changed or why not.

**Rules:** every claim is a catalog quote with its line, a count with its command (in the embedded script), or a reading marked *a reading*. Every citation is a link in the forms the framework sets. Never cd into [`/home/user/observed-sh`](https://github.com/Hamza-ye/observed-sh), [`/home/user/observed-sa`](https://github.com/Hamza-ye/observed-sa) or [`/home/user/other-product-class`](https://github.com/Hamza-ye/other-product-class). Run Python with `python3 -I`. Keep scratch in `/tmp/claude-0/s/175695490003/scratchpad/framework-revise/`. Write only [`framework.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/framework.md), and don't commit. If you are stopped, what you have written must stand on its own: write section by section.

**Report back:** one line per blocking finding (what changed), the completeness table's result (what is applied, and what is left out and why), and anything not taken, with the reason.
