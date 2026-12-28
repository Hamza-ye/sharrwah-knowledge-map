# Review of ADR-0001, at `502b8715`

**What was reviewed.**
- [`architecture/adr/0001-document-with-published-standards.md`][adr], a MADR 4.0 record whose status is proposed.
- `PLAN.md` section 3's new lines, from "As the engineering lead" [P94] to "Independent readers" [P101], and the last two entries of section 11 ([P897], [P899]).
- [`standards-catalog.md`][cat], the only authority on what a standard says.
- Rows C-13, C-14, C-15 and F-1 of `findings.tsv` ([FT140] to [FT143]).

The reviewer wrote none of these. It did write the review of the draft this record replaces ([`review-framework.md`][rf]), and that review is cited below as RF.

To check the claims the record rests on, the reviewer also read:
- the lines it cites in `STATE.md` and `PLAN.md`;
- PLAN's rules for agents, inspections and reviews ([P104] to [P108]), since question 3 turns on them;
- the founder's saved message that names the capability page ([FM16]).

**Marks.**
- **Blocking** means it must change before the record stands as the proposal the first capability tests. **Minor** means it should change, but the test can run without the change.
- A*n* is a line of the record, P*n* of `PLAN.md`, C*n* of the catalog, S*n* of `STATE.md`, FT*n* of `findings.tsv`, FM*n* of the founder's messages.
- *A reading* is the reviewer's own.
- Every link is pinned to `502b8715` with `?plain=1`. That commit was 1 ahead of `origin/capability-map` when this was written, so the links open once it is pushed. The record's own links are pinned to `c0fbc345`, which is pushed.

## Verdict

**Not ready to stand as proposed yet.** Five changes come first, D1 to D5. Two are in the record and its confirmation (D1, D2), two in `PLAN.md` section 3 (D3, D4), and one in both (D5).

The direction is right. Compared with the draft, this is adoption. Each part names a published form, most tailorings quote the standard's own words, and the work's own conventions are marked as choices. The record also says plainly what stays the work's own: "Bad: the trace, suspect links and ranking remain conventions of the work's own" [A77].

**What holds** (checked by script, commands in the appendix):
- The record's 27 quotes of the catalog each match the line they cite.
- Its 59 link definitions each resolve to a file at the pinned commit, and every line anchor lies inside its file.
- Its four counts reproduce: 1,960 rows; no column for a need, a fit, a definition or a context; 0 diagrams and 0 MADR records at `c0fbc345`; a draft of 9,184 words.
- It follows MADR 4.0.0's order [C118]:
  - the metadata `status`, `date`, `decision-makers`, `consulted` and `informed`;
  - Context and Problem Statement, Decision Drivers and Considered Options;
  - Decision Outcome, opening "Chosen option: 2, because" [A37], with Consequences and Confirmation beneath it;
  - Pros and Cons of the Options, and More Information.

**What must change first:**
- D1: the record names no form for the documents the first capability must produce: its page, its needs and Shopify's fit, and the links between documents.
- D2: the confirmation can fail, but not on what the record decides.
- D3: section 3's new rules are sourced to the founder's chat, while C-14 is open.
- D4: under section 3's rule as written, no review can refuse a brief.
- D5: the ranking rule is a method rule in a documentation record. It cannot run until F-1 is fixed, yet the gate's re-ranking assumes it can.

## Blocking findings

### D1. The record names no form for the documents the first capability must produce (questions 4 and 5)
- **The record's own context states the gap.** The model holds "no column for a need, a fit, a definition or a context" [A15].
- **The decision does not fill it.** Its five parts are architecture, diagrams, decisions, domain and requirements [A41] to [A45]. None names a form for:
  - **the capability page.** The founder named it ("each capability gets its own page" [FM16]), and the catalog holds BIZBOK's and TOGAF's forms for it [C273], [C266]. The record uses capabilities as a unit of rank ("by capabilities, not rows" [A53]) without adopting any form for them.
  - **the need, and Shopify's fit.** These are the frame in force ([P19] to [P30]). The confirmation tests both: "a need can't be stated without a platform's term; the second reader's kappa on Shopify's layer stays below 0.61" [A67]. But the record never says whether a need is a FODA feature ("features are syntheses of the needs of stakeholders" [C289]), a 29148 stakeholder requirement [C242], or a convention of the plan's own.
  - **the links between documents.** The suspect-link convention says "each link stores its ends' versions; a changed source marks every link below it suspect" [A52], and the confirmation fails if "a changed source doesn't mark exactly its dependents suspect" [A67]. But no link is named: need to requirement, requirement to decision, decision to building block. The standards have their own links:
    - 29148's trace "upward" and "downward" [C250];
    - arc42's black box, "the requirements fulfilled or satisfied by this particular building block" [C68];
    - FODA's "Source" field [C197];
    - MADR's "Links to other decisions" [C121].
- **Why it blocks:** the first capability's documents are the record's confirmation. A test of documents whose forms the decision does not name checks the brief's own choices, not this record.
- **What must change:**
  - add a capability row (BIZBOK's definition and map [C273], [C274], under TOGAF's headings as far as they were reached [C266]);
  - say what form a need and a fit take. If it is the plan's frame, list it under the conventions, marked as such ([P19]);
  - name the links the suspect-link convention covers, each by the standard that defines it.

### D2. The confirmation can fail, but not on what the record decides (question 5)
- **The confirmation:** "Any of these fails it: a form's check can't run on them; a need can't be stated without a platform's term; the second reader's kappa on Shopify's layer stays below 0.61 after one sharpening ...; the impact set comes only from its author's list; a changed source doesn't mark exactly its dependents suspect; a citation doesn't resolve; the cost passes its estimate's top" [A67].
- **It can fail.** Four of its conditions can be run by script: an unresolved citation, the suspect marking, the impact set, and the cost against its top.
- **But three of its seven conditions test something other than the forms:**
  - whether a need can be stated without a platform's term tests the plan's goal restatement;
  - kappa tests the reliability of the reading;
  - cost tests the step's estimate.

  *A reading:* any of the three can fail while every adopted form is right, and pass while one is wrong.
- **None exercises the architecture row or a founder decision.** *A reading:* a capability's slice does not produce arc42's system-level sections, such as §3's context, §5's building blocks or §7's deployment [C55], [C57], [C59]. Nor does it produce C4's container or deployment diagrams [C84], [C90]. And none of the conditions exercises the new use of MADR for "every decision, the founder's included" [A43].
- **"A form's check" is defined nowhere in the record.** The draft had a "Conforms when" for each form, and the record dropped it. MADR asks the Confirmation to "Describe how the implementation of/compliance with the ADR can/will be confirmed" [C120].
- **No failure says which part of the record it amends.** "If they show it wrong, it is amended while proposed, or superseded later" [A67].
- **Why it blocks:** the record "stays proposed until that passes" [A67]. As written, a pass would accept the architecture and decision rows, though no document has exercised them.
- **What must change:**
  - for each part, the document that exercises it, its check, and the part a failure amends;
  - the conditions on the frame and the cost moved to the pilot's brief;
  - each part that the first capability cannot exercise stays proposed until a document does exercise it.

### D3. Section 3's new rules are sourced to the founder's chat, while C-14 is open (question 3)
- **The header of the new lines:** "**As the engineering lead, it also** (the founder, 28 December):" [P94]. Section 11's entry gives the same source: "the engineering lead's roles (section 3; the founder, 28 December)" [P899].
- **C-15's rule rests on the founder's words alone.** It is "applies, in every step it runs, the judgment it shows in discussion" [P96], and C-15's source is "i do not want this smartness turned off" [FT142].
- **So does the rule against asking the founder too early.** "No question about what Sharrwah is, its scope, markets or business model comes before the domain's views lay out its options (`studies/class-model/findings.tsv`, C-13)" [P67] cites a register row whose source is the founder's chat [FT140]. The record repeats it as a driver: "The founder's corrections hold" [A27].
- **C-14 forbids this pattern.** It is open and blocking: "the founder's messages are one stakeholder's input, never the origin of an engineering rule" [FT141].
- **The catalog holds a clause for most of these rules:**
  - **tailoring by a standard's own guidance:** 29148's "Annex C (normative): tailoring policies" [C245]; and 42010, where "Tailoring" is "neither required nor permitted" when conformance is claimed [C15];
  - **a brief whose deliverables are fixed before it runs:** "Because deliverables are clearly specified ahead of time, expectations are transparent" [C412];
  - **design choices written down:** "The final artifact, although embodying the designer's decisions, does not preserve any of the thinking and reasoning which went into its creation" [C392]; and "Without reference to information recorded at the time, to regain context, it would become increasingly difficult" [C330];
  - **effort matching risk:** the spiral's invariants, where risk determines "the degree of detail of each artifact" [C370];
  - **independent readers:** "auditors should not have any direct responsibility for the software products they audit" [C424].
- **C-13 has a standard, and an order to respect.** "A decision for the initial boundaries of domain is made to define a product line scope before initiating domain requirements engineering processes" [C305]. And scoping "leads and controls all work on a product line ... through ongoing interactions" [C308]. *A reading:* C-13 holds because the initial boundary is already decided, as the scope of 29 October and 16 December [P28]. The rows that follow are scoped through the domain's options, which matches [C308]. Said that way, the rule rests on 26551 rather than on the chat.
- **What must change:** each line of section 3, and P67's C-13 sentence, cites the catalog line it applies. The founder's date stays only as the date the need was raised.

### D4. Under section 3's rule as written, no review can refuse a brief (question 3)
- **The rule:** "Before a step runs, its brief names, for each thing the step produces, the standard's clause it applies and the check that shows it conforms, and the step's design choices are written down with their reasons. Its review checks both. A brief that names a standard by its title alone, or a step whose design choices are not written down, is refused at review" [P96].
- **The review runs too late to refuse.** The plan's own sequence puts the review after the step: "Before a brief runs, a separate agent reads it for anything that presupposes the answer (inspection: Fagan 1976). ... After it runs, a separate agent reviews the result against its sources" [P104]. A brief refused at review has already run, and its cost is spent.
- **The inspection that runs before it looks for something else.** It looks for presupposition [P104], and it compares the brief's rules with their sources [P108]. It does not look for a clause and a check for each product.
- **A refusal cannot bind.** "A review tries to refute ... The coordinator checks each finding against its evidence before applying it" [P105]. A reviewer writes findings, and the engineering lead who wrote the brief decides whether to take them. C-15 itself places the check after the fact: "checked by each review from step (d2), and by the gate's audit (f)" [FT142].
- **What must change:**
  - the pre-run inspection holds the check: for each product, a catalog line and a check, and the design choices with their reasons;
  - its refusal stops the brief, unless the coordinator records an override in `findings.tsv` with its reason, so that the override is visible at the gate's audit;
  - a script lists, in every brief, each product line that names no catalog line and no check, as the commit gate already does for other rules ([P110]).

### D5. The ranking rule is a method rule in a documentation record. It cannot run until F-1 is fixed, yet the gate's re-ranking assumes it can (questions 2 and 4)
- **The rule:** "**Decision candidates** are raised only with their evidence, and ranked by an impact set computed from the model's links ... never by a list their author writes ...; by capabilities, not rows ... A hypothesis has no rank and no place in the queue until measured" [A53].
- **F-1 says it cannot be computed now.** "225 of 243 relation fields ... so an impact set cannot be computed by following links, and a decision candidate's rank would fall back on its author's list" [FT143]. Part 3 designs the fix [S27], but the values are filled only in the migration, after the gate (*a reading* of [S27] and [S44]).
- **The gate still expects a measured order.** The queue is "re-ranked by measured risk at the gate" [S44]. The record says nothing about what orders candidates in the meantime. F-1 does not appear in the record.
- **It is in the wrong place.** How candidates are ranked and how the queue is ordered are rules of how the work runs, the plan's ("the queue ordered by measured risk" [P97]). They are not a form a document takes.
- **Why it blocks:** without an interim rule, the gate's re-ranking falls back on belief, which is RF's B1 in another form.
- **What must change:**
  - move the rule to `PLAN.md`, beside the queue;
  - state the interim: until relations name their targets, candidates are listed unranked, each with its evidence and its starting set, and nothing re-orders the queue by risk at the gate;
  - cite F-1 in the record's Consequences.

## Minor findings

### Question 1: adoption, or a framework of our own
- **n1. §1's stakeholders are a content choice, unmarked.**
  - The record makes them "the classes the domain's 7 actor kinds name (`actor_kinds`), with the founder" [A41], and places that in the column "What is tailored, by the standard's own clause" (arc42 asks for "relevant stakeholders and their expectations" [C53]).
  - *A reading:* two of the kinds are systems, not stakeholders: `platform` (13 rows) and `app` (76).
  - Those who build and run what the architecture describes are missing.
  - Mark it a choice, and list stakeholders, not actor kinds.
- **n2. MADR for every decision rests on a name the catalog does not quote.**
  - The record reads that "no field limits the template to architecture", resting on MADR's name "Markdown Any Decision Records", which it says is "not quoted in the catalog" [A43].
  - The catalog's MADR definition says "An Architectural Decision (AD) is a justified software design choice that addresses a functional or non-functional requirement of architectural significance" [C117].
  - Add MADR's own statement to the catalog, or mark founder decisions in MADR as a choice.
- **n3. Stage-Gate's outcomes applied to every founder decision.**
  - The record gives every founder decision a gate's outcome, "Go, Kill, Hold, or Recycle" [A43], [C414].
  - A decision on a market or on the business model chooses an option, as MADR's "Chosen option: … because" does [C118].
  - Mark the blend a choice, and keep the four outcomes for gates.
- **n4. 29148: the StRS alone.**
  - "29148's StRS outline, 9.4.1 to 9.4.19" [A45] picks one of four information items [C241] to [C244] with no clause. That is a tailoring, and the record's own rule is that a tailoring needs a clause.
  - The BRS holds the "business model" heading [C241], which is the founder's §3 question.
  - "until it is, every heading stays" [A45] keeps 19 headings, which sits against arc42's "Document only what your stakeholders need" [C70]. These are two adopted standards in tension.
- **n5. The conflicts between the adopted standards go unresolved.** The catalog lists them [C450] to [C454], for example FODA against DDD: "They conflict on scope" [C443]. The record adopts FODA's dictionary and DDD's context map [A44] without saying which vocabulary governs where. It adopts only the map, not DDD's per-context model and language [C177]. Its "Prefer small context maps" [A44] is the DDD Crew's practice note [C173], not Evans's, and not a tailoring clause.
- **n6. A departure decided inside the record, against its own rule.** "Its architecture models give way to arc42's, *a choice* between standards" [A44] departs from FODA with no clause. Yet the record's own rule is that "one with no clause is a decision record of its own" [A55]. Tell conventions, where the standards are silent, apart from departures, where a standard is overridden.
- **n7. Amending an accepted record.**
  - "A tailoring under a standard's clause amends this record" [A55].
  - Once the record is accepted, the practice the plan cites is to supersede it: "If a decision is reversed, we will keep the old one around, but mark it as superseded" [C111]; and "A wrong one is superseded by a new record, never edited silently" [P95].
  - Say that the record is amended only while it is proposed.
- **n8. Suspect links follow Polarion, but cite IBM.**
  - "a changed source marks every link below it suspect ([L338], [L321])" [A52]. IBM marks a link suspect if "you change the contents of either artifact" [C338].
  - Marking only the links below is Polarion's scope: "The Suspect attribute is only applied to links to Child Work Items" [C346].
  - Cite the rule that is followed.
- **n9. The generation convention's reason.** Its reason, "can be partially checked, for example, through the consistency of the AD elements established" [A48], is about checking consistency, not about generating documents. The catalog's nearest support is C4's advice to treat the model "as being a data structure that you can visualise in different ways" [C100], *a reading* there.
- **n10. The established combinations are not among the options.**
  - Three options are considered [A31] to [A33], and the third, "No common form", is one no one holds.
  - The catalog lists established combinations [C505] to [C513]. Among them: SEI Views and Beyond, with its "Mapping between views" [C508]; and arc42 with C4 and ADRs as docs-as-code, of which the catalog says "No traceability or viewpoint layer comes with it" [C509].
  - *A reading:* option 2 is itself an assembly of the work's own, six standards and six conventions. Comparing it with those combinations is what would show the assembly is needed.

### Question 2: RF's B1 to B9, against what the record decides

| RF finding | Status here | Where it belongs |
| --- | --- | --- |
| B1, a rank from the author's list | Answered in principle: "never by a list their author writes" [A53]. Not runnable until F-1 (D5) | The interim rule, in the plan (D5); the test, in the pilot's brief |
| B2, rows measure reading depth | Answered: "by capabilities, not rows" [A53]. Whether capabilities carry a depth bias too is not measured | The pilot's brief, as a measure |
| B3, a hypothesis orders work | Answered: "no rank and no place in the queue until measured" [A53]. Nothing then says where its measuring work goes | The plan, beside the queue (D5) |
| B4, one need or several rows | Moved: "one need per row" [A63]. The record still names no form for a need (D1) | Part 3's design and the pilot's brief; the form, here (D1) |
| B5, suspect links over the chain | Moot for the record: "a changed source marks every link below it suspect" [A52]. Which links exist is unnamed (D1) | Tested by the confirmation |
| B6, the founder's decisions | Moot: MADR "for every decision, the founder's included" [A43], with n2 and n3 | Here |
| B7, criteria that cannot fail | Replaced by the confirmation's conditions [A67], which have their own defects (D2) | The pilot's brief, for the content criteria |
| B8, cost from measured units | Moot for the record. Section 3: "each step carries an estimate from measured unit costs" [P98] | The pilot's brief |
| B9, links | Moot for the form: "a permalink pinned to the full commit with `?plain=1`" [A49] | The rest, in part 3 under C-11: a check over every Markdown file, and a form for the 295 rows cited by the WooCommerce release's checksum |

- **n11. Conventions sourced to RF.** The record sources its conventions to RF: "since a relative link drifts with the file ([B9])" [A49], and "([B1]) ... ([B2]) ... ([B3])" [A53]. A review is where a need was found, not a standard. Cite GitHub's own documentation for `?plain=1`, and keep RF as the place the need was found.

### Question 3: C-13, C-14 and C-15
- **Is the founder asked anything before the domain lays out the options?**
  - Not in the record. The founder is only `informed` [A6], and a founder decision's options "come from the domain's evidence" [A43].
  - The gate brings the restatements of rows 34 and 52 "as proposed decision records" [S15]. *A reading:* they order the work, not what Sharrwah is, and their options come from the upward-pull measures. So C-13 does not bar them.
  - See D3 for C-13's own source.
- **Is any rule sourced to the founder's chat rather than a standard?** Yes, D3.
- **Can a review refuse a brief under section 3's new rule?** No, not as written: D4.
- **n12. 12207's tailoring sits outside any record.** PLAN section 4 tailors ISO/IEC/IEEE 12207, "12207:2017, tailored; the founder's agreement of 26 December", with "the tailoring and its reasons" in `reports/lifecycle-framing.md` [P119]. Section 3 now says that each choice is recorded "in the decision record that adopts the standard" [P95], so that tailoring is outside any record. Bring it under the rule, or scope the rule to the documentation standards.

### Question 4: the right size and the right instrument
- **What belongs elsewhere:**
  - **the ranking and queue rule** (D5);
  - **who tailors.** "Which forms should the documents take, and who tailors them?" [A18] and "**Who tailors:** the decision-makers" [A55] restate section 3 [P95]. Keep the roles in one home, the plan, and let the record cite it.
- **What is missing:**
  - forms for the capability, the need and the fit, and the links (D1);
  - F-1 (D5);
  - the conflicts between the adopted standards (n5).
- **Size.** At about 1,560 words it is the right size for one record. *A reading:* its six conventions are each small, and they can stay here once the ranking rule leaves. The suspect-link and generation conventions shape part 3's columns, so their own records would also be defensible, as the record's rule for a departure suggests (n6).

### Question 5: whether the confirmation can fail
Yes, on four conditions that can be run by script. But it does not fail on the architecture row or the founder-decision use, and three of its conditions test the frame or the cost rather than the forms (D2). It also fails predictably on "the impact set comes only from its author's list" [A67] unless the first capability's relations name their targets, which F-1 says 225 of 243 fields don't [FT143]. The brief that chooses the record by measure has to account for that (*a reading*; the record chosen was DR-ORD-10, by representativeness [S27]).

## Appendix: the commands
From the repository root, at `502b8715`.

**The record's quotes against the catalog** (prints `checked 27`, each `ok`):

```sh
python3 -I - <<'EOF'
import re, subprocess
adr = open("architecture/adr/0001-document-with-published-standards.md").read().split("\n[catalog]:")[0]
cat = subprocess.run(["git", "show", "c0fbc345:studies/class-model/standards-catalog.md"], capture_output=True, text=True).stdout.splitlines()
n = lambda s: re.sub(r"\s+", " ", s.replace("**", "")).strip(); k = 0
for i, l in enumerate(adr.splitlines(), 1):
    for m in re.finditer(r'"([^"]+)"[^"\[]{0,40}?\(?\[L(\d+)\]', l):
        k += 1; t = n(cat[int(m.group(2)) - 1])
        print("ok" if all(n(p.strip(" .,;")) in t for p in m.group(1).split("…") if p.strip(" .,;")) else "MISS", i, m.group(2))
print("checked", k)
EOF
```

**The record's links at their pinned commit** (prints `defs 59 bad []`):

```sh
python3 -I - <<'EOF'
import re, subprocess
adr = open("architecture/adr/0001-document-with-published-standards.md").read(); bad = []
defs = re.findall(r"^\[([^\]]+)\]: (\S+)$", adr, re.M)
for lab, url in defs:
    m = re.match(r"https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/([0-9a-f]{40})/([^?#]+)(\?plain=1)?(#L(\d+)(?:-L(\d+))?)?$", url)
    r = subprocess.run(["git", "show", f"{m.group(1)}:{m.group(2)}"], capture_output=True, text=True) if m else None
    if not m or r.returncode or (m.group(5) and int(m.group(6) or m.group(5)) > r.stdout.count("\n")): bad.append(lab)
print("defs", len(defs), "bad", bad)
EOF
```

**The record's counts:** its own four commands [A90] to [A93] print `rows: 1960`, `columns_for_need_layer_degree_definition_context: []`, the seven actor kinds, `0`, `0` and `9184`.

## Taken in the record

The record took the findings in its amendment ([the record at `b3d00b8c`][adr-amended]). On the same day it was cut to its form ([FT145]): it keeps only which published forms the documents take, and why ([the record now](../../architecture/adr/0001-document-with-published-standards.md)). The middle column is what the amendment did. The last column is where that stands after the cut.

| Finding | Taken in the amendment | After the cut |
| --- | --- | --- |
| D1 | Added the capability page (BIZBOK, under TOGAF's headings, its unreached text said so), the need as a 29148 stakeholder requirement carrying the frame's fit as attributes (marked a convention), and the links as 42010's correspondences, each named by its standard | In the record's outcome table: the capability pages, requirements and links rows |
| D2 | Gave one check per part, the part a failure amends, and the parts only item 1b can confirm; moved the frame's conditions and the cost to the pilot's brief | The table and the conditions are in [PL-acceptance.md](briefs/PL-acceptance.md). The record's Confirmation is one sentence citing it |
| D3 | Taken in `PLAN.md`. In the record, the C-13 driver rested on [C305] and [C371], and the C-14 driver was dropped | The C-13 driver is gone: how the founder is engaged is the plan's ([P67]) |
| D4 | Taken in `PLAN.md` ([P104b]) | No change |
| D5 | The ranking rule was removed; [P97] and [FT143] were cited instead | The ranking stays at [P97]. F-1 stays in the record as a consequence for the entity-relationship model |
| n1 | §1's stakeholders became people and organizations, not the `app` and `platform` kinds, marked a choice | Moved to [PL-acceptance.md](briefs/PL-acceptance.md), for item 1b's arc42 §1 |
| n2 | MADR for the founder's decisions was marked a departure, resting on [C117] | In the record's decisions row |
| n3 | The four outcomes were kept for gates; a founder's decision chooses an option or defers it | Removed from the record. Deferral is the plan's ([P353]); the four gate outcomes are held nowhere in the plan |
| n4 | The BRS was adopted beside the StRS, the SyRS and SRS deferred by the decision on record, and arc42 §1 linked to 29148's documents ([C53]) | The record adopts 29148's four items, none dropped. When the SyRS and SRS come is the plan's ([P124]) |
| n5 | The FODA-against-DDD conflict was resolved as a choice, DDD's per-context language adopted, and "Prefer small" credited to the DDD Crew | In the domain row. "Prefer small" is gone: it is a practice note, not a clause |
| n6 | The departure from FODA's architecture models was stated apart from the conventions | In the domain row |
| n7 | The record was to be amended only while proposed, and superseded once accepted ([C111]) | Removed from the record: it is the plan's rule ([P95]) |
| n8 | The suspect rule was made to cite Polarion's scope ([C346]) | In the links row |
| n9 | The generation convention's reason became C4's FAQ ([C100]) | In the conventions |
| n10 | The established combinations were considered, and "No common form" was dropped | In the options |
| n11 | In part: the review of the draft was cited only as where the need was found; the link form rests on [C330] | The citation of that review is gone. The form rests on [C330] |
| n12 | The record was scoped to the documents' forms, with 12207's tailoring left in the plan ([P119]) | The scope sentence is gone. The tailoring stays at [P119] |


[adr]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1
[cat]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1
[rf]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/review-framework.md?plain=1
[A6]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L6
[A15]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L15
[A18]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L18
[A27]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L27
[A31]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L31
[A33]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L33
[A37]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L37
[A41]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L41
[A43]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L43
[A44]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L44
[A45]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L45
[A48]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L48
[A49]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L49
[A52]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L52
[A53]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L53
[A55]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L55
[A63]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L63
[A67]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L67
[A77]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L77
[A90]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L90
[A93]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/architecture/adr/0001-document-with-published-standards.md?plain=1#L93
[C15]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L15
[C53]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L53
[C55]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L55
[C57]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L57
[C59]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L59
[C68]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L68
[C70]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L70
[C84]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L84
[C90]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L90
[C100]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L100
[C111]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L111
[C117]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L117
[C118]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L118
[C120]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L120
[C121]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L121
[C173]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L173
[C177]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L177
[C197]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L197
[C241]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L241
[C242]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L242
[C244]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L244
[C245]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L245
[C250]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L250
[C266]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L266
[C273]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L273
[C274]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L274
[C289]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L289
[C305]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L305
[C308]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L308
[C330]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L330
[C338]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L338
[C346]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L346
[C370]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L370
[C392]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L392
[C412]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L412
[C414]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L414
[C424]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L424
[C443]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L443
[C450]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L450
[C454]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L454
[C505]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L505
[C508]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L508
[C509]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L509
[C513]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L513
[FM16]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/founder-messages/2026-12-28-established-documents-and-decisions.md?plain=1#L16
[FT140]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/findings.tsv?plain=1#L140
[FT141]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/findings.tsv?plain=1#L141
[FT142]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/findings.tsv?plain=1#L142
[FT143]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/findings.tsv?plain=1#L143
[P19]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L19
[P28]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L28
[P30]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L30
[P67]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L67
[P94]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L94
[P95]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L95
[P96]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L96
[P97]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L97
[P98]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L98
[P101]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L101
[P104]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L104
[P105]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L105
[P108]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L108
[P110]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L110
[P119]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L119
[P897]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L897
[P899]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/PLAN.md?plain=1#L899
[S15]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/STATE.md?plain=1#L15
[S27]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/STATE.md?plain=1#L27
[S44]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/STATE.md?plain=1#L44
[adr-amended]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/b3d00b8cbfd9bd168fa4fe8a2f06f22a021af877/architecture/adr/0001-document-with-published-standards.md?plain=1
[FT145]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/studies/class-model/findings.tsv?plain=1#L145
[C371]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/502b8715668a2962dda5133130e5894bb78d0012/studies/class-model/standards-catalog.md?plain=1#L371
[P104b]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/PLAN.md?plain=1#L104
[P124]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/PLAN.md?plain=1#L124
[P353]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/fe6c64d9f82cb6ecddec207906243ac582648fa7/PLAN.md?plain=1#L353
