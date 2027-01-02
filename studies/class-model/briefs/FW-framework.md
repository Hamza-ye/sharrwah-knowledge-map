# Brief: the documentation framework, specified from the standards, and its fit measured

**Why.** The work's outputs are to be established documents a reader already knows, generated from one model, traced to evidence and to where each requirement came from, never to an agent's framing (the founder, 27 and 28 December: [`founder-messages/2026-12-28-established-documents-and-decisions.md`](../../../founder-messages/2026-12-28-established-documents-and-decisions.md)). The standards' own texts are in [`studies/class-model/standards-catalog.md`](../standards-catalog.md). This brief specifies the framework from that catalog, and measures whether it fits what the work holds now, before anything is built on it ([`STATE.md`](../../../STATE.md), "Resume here", the baseline gate's path, step (d1)).

**Read:**
- [`studies/class-model/standards-catalog.md`](../standards-catalog.md), whole. It is the only source for what a standard says.
- [`PLAN.md`](../../../PLAN.md#1-the-aim-and-the-safe-shore), section 1, "The needs the class serves, each fitted against Shopify first": the frame the domain's views carry.
- [`founder-messages/2026-12-28-established-documents-and-decisions.md`](../../../founder-messages/2026-12-28-established-documents-and-decisions.md): the stakeholder's concerns, as input to examine, not as specifications.
- For the fit check only, what the work holds:
  - the domain's tables (`studies/class-model/domain/*.tsv`);
  - the capabilities ([`studies/class-model/merged/capabilities.tsv`](../merged/capabilities.tsv));
  - step 6's run logs (`studies/class-model/domain/review/shopify-not-held-run*.tsv`);
  - [`studies/class-model/upward-pull.md`](../upward-pull.md);
  - [`python3 -I method/method_measures.py`](../../../method/method_measures.py).

**Write** [`studies/class-model/framework.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c0fbc345ebdb7c40996f0baaf34292d4fccf75a3/studies/class-model/framework.md). Keep it short enough for an agent to read before working. Cite the catalog's quote for every element. No form is invented where the catalog shows an established one; where you must choose, mark it *a choice*, with its reason.
1. **Stakeholders and their concerns**, as ISO/IEC/IEEE 42010 asks a framework to identify them.
2. **The viewpoints.** For each: the standard and the clause it applies (quoted); the concerns it frames; its model kinds; the inputs it needs from the model; and the check that shows a view conforms, mechanical where it can be.
   - Cover the domain: capabilities, needs and Shopify's fit, variability, information and behaviour, and the language.
   - Cover the requirements.
   - Cover the architecture: arc42's sections, C4, decision records, quality scenarios and risks.
3. **The correspondence rules** between views. Include:
   - capability to need to fit;
   - FODA's class-wide vocabulary against DDD's language per bounded context;
   - a decision record to the concerns and elements it touches;
   - the suspect-link rule: what is built on a source that changes is marked until it is checked again.

   Where the catalog shows standards in conflict (how much to trace; in what order to work), state your resolution and why.
4. **Decision records.** The template, from the catalog's fields: MADR's, ISO/IEC/IEEE 42010's decision items, Tyree & Akerman's implications and related artifacts, and IBIS's issue status.
   - **The test for a candidate:** it pertains to a named concern; it affects structure, a quality, an interface or a dependency (Nygard's "architecturally significant"); and it is costly to reverse.
   - **The evidence rule:** a candidate is raised only with the evidence that shows it, and its rank comes from measures on the domain (the needs, capabilities and contexts it touches, read from the model), never from its author's belief. A candidate raised as a question without evidence is a hypothesis: it is recorded with what evidence would settle it, and it orders nothing until measured. When the evidence under a candidate changes, its rank is computed again. *The failure this prevents:* money and country were ranked riskiest from the order early subjects ran, while the domain's own measure put them at about Shopify's weight ([`upward-pull.md`](../upward-pull.md)).
5. **The fit check.** For each viewpoint, the inputs it needs against what the work holds now, each counted by a command you show. List each missing input as an open issue, with its place in the order and what produces it, for example the needs restated in the frame change's part 5. Say which viewpoints can be produced now, which only in part, and which not yet.
6. **The pilot.** One capability to carry through every viewpoint as a vertical slice. Choose it by the measured completeness of its inputs, not by its topic. Give its acceptance criteria, fixed now, and an estimate of its cost.

**Claims:** a quote from the catalog with its line, a count with its command, or a reading marked *a reading*. Never cd into [`/home/user/observed-sh`](https://github.com/Hamza-ye/observed-sh), [`/home/user/observed-sa`](https://github.com/Hamza-ye/observed-sa) or [`/home/user/other-product-class`](https://github.com/Hamza-ye/other-product-class). Run Python with `python3 -I`. Keep scratch in `/tmp/claude-0/s/175695490003/scratchpad/framework/`. Change no other file, and don't commit.

**Report back:** the viewpoints in one line each, the fit check's result (produced now, in part, not yet), the pilot capability and why, and the conflicts you resolved.
