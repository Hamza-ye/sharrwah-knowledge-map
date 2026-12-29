# Inspection of the pilot's brief ([`briefs/PL-pilot.md`](briefs/PL-pilot.md)), step (d2)

**What this is.** The inspection [`briefs/IN-pilot.md`](briefs/IN-pilot.md) asks for, made on 28 December 2026 on the staged brief, over [`6d9f54b0`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/6d9f54b0a8454c37646fae295e755dc52ead20d8). The inspector wrote none of the brief and ran nothing in it but [`method/pilot_select.py`](../../method/pilot_select.py). "The brief" is [`briefs/PL-pilot.md`](briefs/PL-pilot.md); "adopted" means [`briefs/PL-acceptance.md`](briefs/PL-acceptance.md#1-the-forms-checks-part-by-part), section 1. An unmarked sentence is a fact with its source; *a reading* is marked.

**The latest verdict is section 8's,** the second re-check; section 7 is the first, of the rewritten brief. Sections 1 to 6 are the first inspection, of the brief at [`9167a598`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/9167a5986fd15a12770851275438676966f0d070).

**Verdict: stopped.** 12 blocking findings (PL-1 to PL-12) and 14 minor (PL-13 to PL-26). None refutes the direction: needs in their own table, status from the fit, links as rows. Most of the blocking ones are gaps in section 4 that a page of text closes.

## 1. Every product, its clause and its check

| Product | Clause: does its line say what the brief uses it for? | Check | Result |
| --- | --- | --- | --- |
| C1 capability page | L273: yes | yes | parent check narrowed (PL-1); the page has no layout (PL-5); the new name has no column in 4.2 |
| C2 place on the map | L274: yes | yes | holds; trivial (section 4 below) |
| C3 headings | L266: yes, headings only | yes | People can only be filled from other records (PL-12) |
| N1 StRS entries | **no**: L241 is the BRS; the StRS is L242 | yes | PL-13; adopted "per row" became "per need" (PL-1) |
| N2 the need's wording | L253 gives only a definition of verification; no criteria for "well-formed" | yes | PL-1, PL-16 |
| N3 the fit | PLAN L21: yes | yes, Shopify only | the other platforms' cells have no writer and no check (PL-6); a new Shopify key has no home (PL-7) |
| N4 searches | PLAN L26: yes | yes | holds |
| **Variability** (4.4) | L191 | **none in section 6** | PL-6 |
| `unmet`, `unmet_kind`, `unmet_met_by`, `parent_reason` | none | **none** | PL-6 |
| D1 entity, state, event models | L188: yes, but it also names the features model | yes | PL-2, PL-10; the features model is dropped without saying so (PL-6) |
| D2 dictionary | L197: yes | yes | PL-15 |
| D3 context map | L162: yes | yes | narrowed (PL-1); no basis for a boundary (PL-17) |
| L1, L2, L3 links | L28, L42, L346, L321: yes | yes | PL-1 (a rule's standing), PL-2, PL-4 |
| I1 the impact set | L352: yes | yes | cannot pass an honest list (PL-2) |
| A1 one decision | L118, L40: yes | yes | its ranking is empty (PL-3) |
| V1 conventions | ADR-0001: yes | yes | PL-5 |
| `domain/incoming.tsv` | none | only through D1 | in section 5, which neither section 16 nor T receives (PL-5) |
| The scripts and their tests | none | "a case that must fail" | no command, file or output is fixed (PL-5) |
| B's fits and kappa | PLAN L30: yes | section 7 | PL-11 |
| Q's answers; the growth test | VM-12.D3 | reported "beside the checks" | bound to no outcome (PL-20) |

## 2. The rows carried through section 4 by hand

The needs below are the inspector's own trial statements, *readings*. They are not to be shown to A or B.

| Row | What section 4 gives | Where it breaks |
| --- | --- | --- |
| **DRS-INV-6**, "active → deactivated" | Joins DRS-INV-5, DRF-INV-12 and DRE-INV-10 under one need (a place taken out of use without losing it). Its row becomes the event's two ends, DRS-INV-4 to DRS-INV-5 | "Its row is kept as that event's mechanism": no column or link rule holds that. Nothing marks the row as a move, so the generator draws it as a fourth state. Its only key, `Location.deactivatable`, is "Whether this location can be deactivated": a precondition, neither a state nor a move (PL-10) |
| **DRE-INV-9**, "→ active", meanings `conflict` | From DRS-INV-5 to DRS-INV-4 | The row says Salla's list names activation and deactivation together, so Salla's event has two directions and the row one pair. The conflict must "produce a question (4.5)"; 4.5 makes questions for terms only (PL-10, PL-15). One reader states the need as reactivating a place, another as telling a connected system |
| **DRF-INV-17**, sells in person | Extension, full; Salla full; `fitted`; parent CM-POS-001 | It works. But the page is CM-INV-005's, and nothing says where a need whose parent is CM-POS-001 appears (PL-19) |
| **DRF-INV-19**, the fulfilment service | Target DR-ORD-10 | The layer is open: core (`Location.fulfillmentService`), an extension (the provider's app) or buildable (a service an app registers). The brief defines none of them (PL-11) |
| **DRR-INV-4**, the Saudi short address, `market:SA` | Shopify `- \| not held`; Salla and Zid meet it: `misfit` after a search | If the need names the country, Shopify's layer is none. If it says "what the place's country requires", Shopify is perhaps partial by region, and "Shopify's own list" must be found. Its variability falls to `common` (PL-9). `needs.tsv` has no scope column |
| **DRE-INV-8**, a place is deleted | `to_state` outside | `from_state`: active, deactivated or either? No key held on the row says, and the column cannot hold "any". `moves` yes or no is as open (PL-10) |
| **DRE-INV-7**, a place is updated | - | Shopify and BigCommerce also send activation and deactivation under it (`delivery_terms`), so it moves both ways. One reader writes yes, another no (PL-10) |
| **DRR-INV-5**, only Salla's support can turn it off | "Exactly one need" is compulsory | No need the class serves is evident behind it. Nobody could write it honestly (PL-8) |
| **DRS-INV-4**, active | Its Shopify cell is `- \| not held` | `Location.isActive` is on DRF-INV-12, so the join settles it: the design is better here than today's rows |

## 3. Findings

### Blocking

**PL-1. Adopted checks are changed and the brief says they are taken whole.** Section 2 quotes that changing one "amends ADR-0001 first". Set side by side:

| Adopted | The brief | Change |
| --- | --- | --- |
| Capability page: "its parent is in the map" | C1: "its parent, **if it has one**, is in the map" | Narrowed. CM-INV-005's parent is empty in [`merged/capabilities.tsv`](merged/capabilities.tsv) (132 of 367 capabilities have none), so the adopted check would fail on the chosen capability |
| "one StRS entry **per row**, with its parent capability" | N1: "each **need** has one StRS entry" | Changed by R1. Section 4.1 says it re-reads STATE, not that it changes an adopted check |
| R: "each is 'well-formed' ([L253])" | N2: R checks coverage and "one step less" | Replaced by the stop rule. The catalog did not reach 29148's characteristics (L520, "headings only"), and the brief doesn't say so |
| "each relation is typed by a pattern" | D3: every relation **that crosses contexts** | Narrowed. Sensible, but not declared |
| "each rule's standing is recorded ([L42])" | 4.6: standing is a **link's** | L42 asks whether the rule "holds (is satisfied) or otherwise record all known violations". No table or output holds a rule's standing |

*Fix:* amend [`PL-acceptance.md`](briefs/PL-acceptance.md) and ADR-0001 for the first, second and fourth, before the run, and list each in section 10 for the veto. State N2's criteria and that 29148's were not reached. Have `check_needs.py` print, for each rule of 4.6, holds or its violations.

**PL-2. No link says a row belongs to its record, so I1 cannot pass and the entity model cannot be drawn.** 4.6's list is closed, and "the generator reads relations from nowhere else". None of its eleven rules ties a field, state, event, setting or rule to the record in its `record` column.
- Changing DR-INV-2 reaches the fields that target it, the need its own row serves, and the decision on that need. It does not reach its 28 rows or the needs they serve.
- R lists dependents "from the domain's tables", where all 28 rows name it, so an honest list always beats the computed set, twice, and the outcome is Hold.
- I1's "15 relations" counts DR-INV-2's three own relations. They point away from it, so parent-to-child links do not reach the records at their far ends.
- I1 tests only misses, so a set holding every row would pass.

*Fix:* add the rule `of` (row to its record). Say which direction counts for the record's own relations. Have R also refuse what the set holds without a path R accepts.

**PL-3. The decision's ranking is empty: every need has the same impact set, none.** An impact set follows links "from parent to child". In 4.6 a need is the child in `serves`, `fit`, `parent` and `uses`. It is a parent only in `affects`, from a decision not yet written. So every candidate need has an empty set, and A1's "largest computed impact set; a tie goes to the lower id" always picks the lowest id. The rule is a constant, and R can't see it from a valid record. The filter ("whose answer changes a record's shape …") is also a judgement, and nobody is named to make it.
*Fix:* define a candidate's set from what the decision would change: the mechanism rows beneath the need and their records, then their children. Test it on a fixture with two candidates of different sizes. Name M as the filter's reader and R as its check, each refusal with its reason.

**PL-4. L2's expected set cannot be written when the brief has it written.** L2 passes on an exact match with "the set T wrote by hand first". T works at step 1; the needs come at step 3, and the terms, targets and [`links.tsv`](pilot/DR-INV-1/tables/links.tsv) at step 5. L3 needs the decision too. T can only write expected sets for a fixture, which would show that the script works, not the pilot's links. L3's "each step marks the next" also holds only if each re-check changes the item: a link marked `valid` with no edit leaves the next version as it was, by 4.6's own rule.
*Fix:* T tests on a fixture; after step 5, R writes the four expected sets from the tables before running M's check. L3 says what edit is made at each step.

**PL-5. The views and scripts are not designed, so T and K cannot meet.** T writes tests "from sections 4 and 6 alone, before any code exists". Those sections give no command line, no file name for any view, no form of a refusal, and no layout for the capability page, the StRS entry, the dictionary, the models, the map or the decision. `incoming.tsv`, on which D1, L1 and I1 rest, is only in section 5. The adopted choice for the headings (People from actors, Processes from states and events, Information from records) is named, never stated. "Every document" in V1 is never listed. "A step whose design choices are not written down" stops a brief ([`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0db68e00a0a76152a1ba1f74b4c90241e623bfef/PLAN.md?plain=1#L104) L104).
*Fix:* add 4.8, half a page: the three commands with their inputs and exit codes; each view's file, headings and source columns; the list V1 runs on. Move `incoming.tsv` into 4.2.

**PL-6. Variability and the other platforms' cells have no check, and mostly no maker.**
- Variability is a column set with its own rules (4.4) and no line in section 6. FODA's features model, where it lives (L188, L191), is in ADR-0001's Domain part, and D1 leaves it out unsaid.
- Section 1 gives A "the needs, Shopify's fit and the searches", and M "relation targets, states, terms, the context, the decision record". Nobody is given the Salla, Zid, WooCommerce and BigCommerce cells, `unmet_met_by`, `variability` or `moves`.
- `misfit` rests on those cells, and no check tests one: N3 checks Shopify's key only. Dropping `basis` also removes today's mark that a cell was joined by role alone (DRF-INV-17 and DRF-INV-22 are `role` throughout).

*Fix:* assign each column to A or M. Add N5 (variability: M, the reason cites a row and counts no platform; R, its source shows the kind) and extend N3's R check to each other-platform cell that decides a status. State what of the features model the pilot omits.

**PL-7. New evidence for a Shopify fit has no home.** The cell is `<layer> | <degree> | <mechanism ids>`, and mechanisms are existing rows. Where A finds Shopify meeting a need whose rows say `- | not held` (DRF-INV-18, DRT-INV-12, DRR-INV-4 and DRR-INV-5 are such rows), the key can go in no column: `needs.tsv` has no evidence column, 4.2 doesn't say a row's cell may be corrected or a row added, and `searches.tsv` holds `found` but no key form. The `fit` link and N3's "Shopify key at a commit" both need it. `region`'s list "with its key" has the same gap.
*Fix:* give `needs.tsv` an `evidence` column in today's key form, which the `fit` link reads.

**PL-8. The status rules depart from the plan, and one outcome has no place.**
- *Rule 3 is too wide.* "Another platform meets the need, or the unmet part, in full **or in part**." Where Shopify and Salla both meet the same half, Salla "meets the need in part", so the need is a misfit, though Salla meets nothing of the unmet part. The plan says: "Where another platform meets a partial fit's **unmet part**, that part is a misfit" (L23).
- *Fitted in part is gone.* The plan's `fitted` is "in full or in part". Under the brief a partial is never fitted: its status is `misfit` or `candidate gap`, on the whole need.
- *A gap can come from cells nobody read.* Rule 4 holds where "no platform is shown to meet it", which includes `not read`.
- *Outside the class.* [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0db68e00a0a76152a1ba1f74b4c90241e623bfef/PLAN.md?plain=1#L27) L27 records a need of another operating model, where none remains behind it, "as outside the class, neither a gap nor a misfit". The brief quotes "the outcomes" without it, has no status for it, and N1 demands 29 of 29 under a need. DRR-INV-5 shows the case: a vendor's own support policy forces an invented need. *A reading:* the migration will meet many more, self-hosting among them.
- *Rule 1 reads two ways:* does "without its line in `searches.tsv`" qualify all three clauses, or only the last?

*Fix:* for a partial degree, read only `unmet_met_by`, and show the met part as fitted with its unmet part's outcome beside it. `not read` in a deciding cell gives `unread`. Add `outside the class` and `no need behind it`, each with its reason and R's agreement, counted in N1. Write rule 1 as three lines.

**PL-9. The variability test classes a market's rule as common.** 4.4's `optional` needs a source showing the need "switched, bought or left unset"; everything else is `common`, "a store of the class cannot do without it". DRR-INV-4 (`market:SA`, Salla and Zid) is none of the three, so it becomes common to the class. That is false, and it is what the plan guards against: "a variant only with a market cause, a named rule or a market's practice that a source shows" (L28). The brief drops that sentence, and `needs.tsv` has no scope, so the row's market is lost at the need. R4's stated risk ("may be too wide") does not name this. VM-12.D1's point enters through R2 alone, and no check says whether any `region` case was met.
*Fix:* test the market cause first, from the row's scope and its source. Carry `scope` onto the need, computed from its rows. Report "`region`: not tested" where no need used it.

**PL-10. The state and event form cannot hold this record's events.**
- One row has one `from_state` and one `to_state`. DRE-INV-7 and Salla's side of DRE-INV-9 move both ways; DRE-INV-8 may start from either state; for DRE-INV-6 no key on the row says which state a new place starts in.
- A state row that is a move (DRS-INV-6, DRS-INV-7) has no column marking it, and no column for "that event's mechanism".
- Nothing says what an event row's need is: the change itself, or a connected system being told of it. The second is no capability of DR-INV-2's (`cap_ids`: CM-INV-005, CM-POS-001), and 4.1 allows no other parent. Six of the 29 rows are events.

D1 reads as passed on its minimum, "2 moving events", with the other four marked `no`.
*Fix:* a small table [`moves.tsv`](pilot/DR-INV-1/tables/moves.tsv) (event, platform, from, to, or `not stated`), or lists with that word allowed. A `move_of` column on states. One ruling, with its reason, on what an event row's need is, and a parent outside `cap_ids` where that needs it.

**PL-11. Kappa would measure a shared label, on layers nobody defined.**
- *Not blind.* "Neither reader is told the kinds." But 15 of the 25 sampled rows were drawn by a label in their own Shopify cell or its absence (`an extension it names`, `elsewhere in its model`, `not held`: [`pilot_select.py`](../../method/pilot_select.py), `stratum`), and A and B both open the cells. Both get the brief too, which says there are five kinds, prints the command that lists them, and says "most will be core". Step 6 gave its second reader a blind file ([`shopify-not-held-part1-kinds-blind.tsv`](domain/review/shopify-not-held-part1-kinds-blind.tsv), [`STATE.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0db68e00a0a76152a1ba1f74b4c90241e623bfef/STATE.md?plain=1#L167) L167); this brief gives none.
- *No definitions.* "These 25 test the layer's definitions", and below 0.61 they are "sharpened". The brief holds only the plan's list of names. It does not say whether a webhook topic or an API field shows the core or a boundary resource, or what a native screen gated by a setting is. Under R3 the first choice decides `fitted` against `misfit`.
- *Pooled.* The 25 are spread over kinds to raise variety, so kappa on all 54 describes that mix, not the model's.

*Fix:* before the run write one line and one example a layer, with a rule for API and webhook evidence and an order where two apply. The coordinator gives B a file with the needs and the item names, the realization labels, `basis` and `status` removed. Take the command and "most will be core" out of what A and B read. Name kappa's sample as enriched in the report and to the founder.

**PL-12. The choice of the record is not what the brief says it is.** "A record qualifies when **each** adopted check has something to run on."
- The headings check needs People, and DR-INV-2 has no actor row. With "an actor row" as a condition DR-INV-2 drops out, and the choice is **DR-INV-1** (rerun by the inspector, 10 records left).
- The parent check has nothing to run on at CM-INV-005 (PL-1).
- Two listed conditions come from no adopted check: "two capabilities or more" and "no suspect row". Dropping either one leaves DR-INV-2 first.

The brief owns up to the missing actors and to setting the conditions after a look at the ranking. It doesn't say that the missing condition is the one that would change the result, and R10 asks for the founder's veto without it. *A reading:* nothing shows it was chosen to reach the result, but the reader isn't given what would let them judge.
*Fix:* add the actor and parent conditions, or keep DR-INV-2 and say in section 3 and R10 that it fails the first and that DR-INV-1 passes it. DR-INV-1 (36 rows, 3 actor rows, capabilities with a parent) also shares CM-INV-001 with DR-INV-3 and DR-INV-4, so it would test the several-records case that section 8 lists as untested. It costs 8 more rows a reader, about 1.8 to 3.2 million.

### Minor

- **PL-13. The StRS clause is on the wrong line.** N1 cites catalog L241, which is the BRS; the StRS is L242. The entry's relation to 29148's headings is not stated either ("the headings stay", m7). *Fix:* cite L242, and list the headings held as known issues or name the clause that lets an extract stand.
- **PL-14. An all-suspect pilot passes.** Every new link is `suspect`, and L1 asks only that standings be recorded. DR-INV-2's rows and record carry 82 evidence entries before any other link is counted, and nothing says how many R must clear within 25 to 40 requests. *Fix:* name the links R must clear (all `fit`, `target` and `affects`; a seeded sample of the rest), with their count.
- **PL-15. Differing rows have no question.** 4.3 sends rows that `differ` or `conflict` to 4.5, which speaks of terms only. This record has ten. D2 checks terms, and nothing says how a row's meaning makes a term's (m6 is answered in part). *Fix:* one question a row, checked by count.
- **PL-16. N2's script check can be met by punctuation.** It refuses names "outside a dictionary entry", so a mechanism's name in braces passes. Unbraced, common words fail: `address`, `city`, `location`, `type`, `status`, `users` and `channels` are all field names in this record's evidence. *Fix:* match whole platform-specific names only, and have R read each braced term as a possible mechanism.
- **PL-17. A context has no basis.** Nothing says which contexts exist or what draws a boundary, and L162's patterns also describe teams, which the domain has none of. The minimum of one crossing pushes M to find one. *Fix:* the test for a boundary, a term changing meaning say, and "none crosses" as a reported result, not a failure.
- **PL-18. The brief tells its agents some answers.** "Most will be core"; DRF-INV-17 "is there for" point of sale (so its parent); "2 moving events"; "15 relations"; "1 crossing"; and People from DRA-EXT-33 and DRA-STO-63. *Fix:* move the expected values to the coordinator's part, and give each agent only its sections.
- **PL-19. Needs under the second capability have no page.** *Fix:* the page lists them under "served by this record for another capability", or N1 says they are counted and not shown.
- **PL-20. The growth test can hardly fail, and the cold read binds nothing.** Adding data rows touches data tables by definition, so "expected: only [`domain/`](domain) tables" says little about VM-12.D3. Fewer than five right answers is "a finding", in no outcome of section 8. *Fix:* put the cold read in Recycle, and drop the growth test or have it add a second record.
- **PL-21. The incoming list misses known relations and has a doubtful one.** DRF-MKS-2 (`locationsCondition`, "a connection of … Location"), DRF-MKS-7 (Salla's branches) and DRF-ORD-509 ("the Location designated for pick-up") are relation fields that name the place and are not in the 12. DRF-INV-41's shape points to `InventoryLevel (DR-INV-1)`. The brief calls the 12 "a floor". *Fix:* add the three, and have R settle DRF-INV-41.
- **PL-22. A suspect row is in the layer sample.** *(Wrong, corrected in section 7.1: its record is listed, not the row.)* DRF-ORD-539 is in [`upward-pull-suspects.tsv`](upward-pull-suspects.tsv). It is also one of the 12 incoming fields, so a row that "enters no document" enters the links. *Fix:* exclude suspects and incoming fields from the sample.
- **PL-23. The retirement list is incomplete, and one reason given is wrong.**
  - `role_of`, `read_roles`, `role_lines`, `EXCEPTIONS`, `woopayments` and its helpers, and [`test_domain_roles.py`](../../method/test_domain_roles.py), [`test_domain_mutations.py`](../../method/test_domain_mutations.py) and parts of [`test_domain_check.py`](../../method/test_domain_check.py), rest on the rule and aren't named, so the cutover script could pass with them left.
  - [`pilot_select.py`](../../method/pilot_select.py) itself keeps only rows with a `status`.
  - `basis` was not only for agreement: it records on what ground cells were joined in one row ([`DR-domain.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0db68e00a0a76152a1ba1f74b4c90241e623bfef/studies/class-model/briefs/DR-domain.md?plain=1#L87) L87, L93), a reading a reviewer checks.

  *Fix:* complete the list by a search for callers, and keep `basis` or say what replaces it.
- **PL-24. Section 16 would lose what it rests on.** Copied word for word, section 4 leaves behind its link definitions (at the file's end), the stop rule and layer list (section 2), `incoming.tsv` (section 5) and the counts' commit. *Fix:* make it stand alone.
- **PL-25. A row's version includes its `need`.** Moving a row to another need changes the row's own version, so every link resting on the row turns suspect although nothing in the evidence changed. *Fix:* leave `need` out of a row's version, since the `serves` link carries it.
- **PL-26. Correction has no budget.** The arithmetic is right (section 5), but N2's correction round, re-reading A's misfits, Recycle's re-run and this inspection's re-check are not in it, while passing the top means Hold. Also, "in Stage-Gate's words" doesn't fit "Stop the frame's use": L414's word is Kill. *Fix:* one line for corrections, estimated or marked as an assumption.

## 4. The findings it answers, and what could go

| Finding | Result |
| --- | --- |
| B1, B3, F-1 | The rule is right in words; PL-3 empties it. `--f1` keeps F-1's command: 225 of 243, reproduced |
| B2 (depth of reading changes the rank) | Neither claimed nor answered. Name it as a risk, since sets grow with rows read |
| B4 | Answered: one cardinality, a join rule, a parent's source. PL-1's amendment remains |
| B5 | Answered in design; its test is PL-4 |
| B6 | Routed to item 1b, rightly |
| B7 | Mostly answered: pass, fail, minimums and outcomes. Checks that can't pass or can't fail remain (PL-2, PL-3, PL-14, PL-20) |
| B8 | Answered |
| B9, C-11 | Answered by V1 |
| m4, m5, m8 | Answered (4.6; section 8's upkeep measure) |
| m6, m7 | m6 in part (PL-15); m7 not (PL-13) |
| VM-12.D1 | A form is given (R2), and may never be exercised (PL-9) |
| VM-12.D3 | In part (PL-20) |
| VM-12.R1, C-4, RM-10, RM-11 | Answered as far as a pilot can |
| C-1, C-15 | Not yet: PL-5, PL-6 |

**What could go with no loss to what the pilot decides** (*a reading*):
- the growth test;
- C2 as a check of its own: a line copied from a table, which V1's rebuild covers;
- L3, once L2 follows its marks to the decision;
- the second list of narrower measures in section 3: five orders say what fifteen do;
- section 4.7's retirement list, which belongs to the cutover's brief: the pilot retires nothing.

## 5. What held

- **The choice, rerun:** 51 records, 12 qualifying, DR-INV-2 7th of 51 and first of the 12, first in 14 of 15 orders, DR-ORD-10 8th to 38th; the medians table matches `--measures`. A floor of 30 rows does pick DR-INV-1.
- **CM-INV-005** is served by DR-INV-2 alone.
- **The quotes** of the plan in section 2 match its text at the lines linked. The omissions that matter are PL-8's and PL-9's. Apart from L241, the catalog lines say what they are used for.
- **The cost:** the units are those of the design's section 15 (110 to 200 thousand a row; 130 to 296 thousand a request) and of the method report ("about half a million a request"). The sums come to 41.8 and 100.3 million, as stated.
- **The interval:** about 0.19 either side at 45 needs and kappa 0.61 (*an assumption:* even marginals over five layers), so "about 0.2" is fair.
- **New scripts beside the old (R5):** [`.githooks/pre-commit`](../../.githooks/pre-commit) runs [`check_domain.py`](../../method/check_domain.py) on every commit, as the brief says, and every retired name it lists exists.
- **The evidence commits:** the four tried exist in their clones (observed-sh [`b22c71ed`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6), observed-sa [`ef100c5d`](https://github.com/Hamza-ye/observed-sa/commit/ef100c5dc6274cbbdd3628d140e7c83de50257e6) and [`b0bd0b16`](https://github.com/Hamza-ye/observed-sa/commit/b0bd0b16355f5a7de0358db4895f3e77c2e1fc96), other-product-class [`0d79b794`](https://github.com/Hamza-ye/other-product-class/commit/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4)). The Shopify extract and index are not built in this container, as the brief warns.
- **R1, R3, R5 and R7** are marked as rulings, with a reason, a risk and an alternative.

**Not completed:** whether each document's diagrams can be parsed (no parser is named, and none was looked for); `MOVES` was not re-read for the other 12 records it lists; the evidence commits of all 28 rows were not tried, only the four above.

## 6. Verdict

**Stopped.** PL-1 to PL-12 are open. The re-check needs only the changed text of sections 1 to 4, 6, 7 and 10, and the amended [`PL-acceptance.md`](briefs/PL-acceptance.md) and ADR-0001.

## 7. The re-check (28 December)

Made by the same inspector on the working tree over [`9167a598`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/9167a5986fd15a12770851275438676966f0d070): [`DR-needs-design.md`](briefs/DR-needs-design.md) (**D**), [`PL-pilot.md`](briefs/PL-pilot.md), [`PL-pilot-tasks.md`](briefs/PL-pilot-tasks.md), the amended [`PL-acceptance.md`](briefs/PL-acceptance.md) and ADR-0001, and [`method/pilot_select.py`](../../method/pilot_select.py), run with each option (`--sheet` into the scratch folder). Nothing of the pilot was run.

**Verdict: stopped,** on six new blocking findings, PL-27 to PL-32. Each needs one to three lines of D, and PL-32 a line of [`PL-acceptance.md`](briefs/PL-acceptance.md) too. The rewrite answers the first inspection well: 22 of its 26 findings are closed, one is moot, and three are closed but for a part that a new finding carries.

### 7.1 The first findings

| Finding | Result |
| --- | --- |
| PL-1 | Closed for the four amended checks. A fifth adopted check is loosened without saying so: PL-32 |
| PL-2 | Closed: `of` and `names`, and I1 refuses an unjustified item |
| PL-3 | In part: a decision's reach now starts from rows, but "records reached" has two meanings: PL-30 |
| PL-4 | In part: the order of work is right, but the check on the pilot's own links can't run as written: PL-31 |
| PL-5 | Closed: commands, exit codes, output, views. Small gaps in PL-33 and PL-34 |
| PL-6, PL-7 | Closed: task sheet A gives every written column of `needs.tsv` to A; N3 and N5 check them; `evidence` exists |
| PL-8 | Closed as raised. What remains is new: PL-27, PL-28 |
| PL-9 | Closed: the market's rule is tried first, and scope is carried. The new order has a defect of its own: PL-29 |
| PL-10 | Closed: [`moves.tsv`](pilot/DR-INV-1/tables/moves.tsv), `move_of`, R2 |
| PL-11 | Closed: definitions, order, examples, a rule for API and webhook evidence, and a blind file. The sheet written by `--sheet` has 62 rows and no realization label in any |
| PL-12 | Closed: the conditions are the checks', and section 2 says which decide the choice. All its numbers reproduce: 10 records; 14th of 51; 7, 5 and 3 of 15 orders; DR-ORD-7 9th; DR-INV-2 without the actor condition |
| PL-13 to PL-20 | Closed |
| PL-21 | Moot, as said |
| **PL-22** | **Closed, and the inspector was wrong.** No line of [`upward-pull-suspects.tsv`](upward-pull-suspects.tsv) holds DRF-ORD-539. L33 holds its record, DR-ORD-6, on the evidence of the record's own row; the inspector's script marked every row of a listed record. The coordinator's reading stands |
| PL-23 to PL-26 | Closed |

### 7.2 Rows of DR-INV-1 carried through D by hand

The statements are the inspector's trial readings, not to be shown to A or B.

| Row | What D gives | Where it holds or breaks |
| --- | --- | --- |
| **DRF-INV-6**, stock status, `differ` | A need to know whether an item can be bought now; Shopify core, full, by `availableForSale`; one question for the differing meanings | Holds. For Zid (`- \| not held`) D doesn't say `none` or `not read` (PL-28) |
| **DRF-INV-9**, stock held for an unpaid order, "and when the hold expires" | Joins DRA-INV-2, whose Shopify cell names units reserved in a draft order; target DR-ORD-1 | Holds, by a search and perhaps `partial`. The row states two facts; whether the expiry is a second need turns on R1's widening test, and R1 owns up to that risk |
| **DRS-INV-3**, on backorder | Joins DRF-INV-7. Shopify's cell is `not held`, but the record's notes name a Storefront API field "used for backorders" | Holds: that key now has a home in `evidence`. No event moves the state, so it is drawn alone |
| **DRE-INV-3**, stock falls low, `differ` | The need its change serves is to restock in time, with DRF-INV-8 and DRT-INV-2 | Holds, but only by reading R2 loosely (PL-37). "Low" is no state row, so the event is `none: <reason>` |
| **DRT-INV-3**, out-of-stock notices | Shopify by a Flow trigger: configuration, by D's own rule; `fitted`; optional, by the merchant | Holds. The old label would have said extension; D settles it |
| **DRR-INV-3**, a Salla flag; "what it governs is not stated" | No need can be stated. `no need behind it` would claim to know there is none. Putting it with DRF-INV-7 because both say "allow negative" is a join by name | **Breaks:** PL-27 |
| **DRE-INV-4 and DRE-INV-5**, runs out; back in stock | Shopify, Salla and BigCommerce report them; only WooCommerce holds the state rows, and it has no event | The two moving events this record was chosen for: PL-32 |

### 7.3 New findings, blocking

**PL-27. A row whose purpose no source states has no kind.** N1 wants every row under a need, `outside the class` or `no need behind it`. DRR-INV-3's own text says "what it governs is not stated", and the record's notes repeat it (L38, L85). Any of the three would assert what nobody knows, so R must refuse it, and N1 can't pass honestly on this record.
*Fix:* a fourth kind, `not known`, with its question. It has no fit and no status, and is counted apart.

**PL-28. Nothing says when another platform's cell is `none` and when it is `not read`.** D reads these cells "from the rows under the need, with no new search". On this record's 36 rows, `- | not held` fills 26 of Zid's cells, 25 of BigCommerce's, 18 of WooCommerce's and 15 of Salla's; the search for such cells is a step the work hasn't taken ([`DR-domain-design.md`](briefs/DR-domain-design.md#15-the-change-of-27-december-realization-and-three-rules-removed), section 15, step 7). Two careful readers will write `none` or `not read` for the same cell, and that decides `unread` against `candidate gap`. Also, a platform that meets the need in part has a cell that says `partial`, so a gap can be declared though nobody read whether it meets the *unmet* part.
*Fix:* three lines. `not held` on every row gives `not read`; `none` only where a row is `absent from a complete list`. The unmet part is `unread` where any platform is neither shown to meet it nor `none`. State the form of a cell with no layer (`- | not read | -`).

**PL-29. `alternative` can never be reached.** D tries `optional, by the merchant` second ("a source shows stores of the class running without it, because it is switched, bought or left unset") and `alternative` third ("one store can't have it together with another need"). A source that shows two needs exclude each other shows stores running without one of them, so the second test always takes the row first. DRT-INV-9 is the case: stock summed across places "instead of held per place", by request. The first brief had the safer order. N5 can't catch it, because the source does show the optional kind.
*Fix:* try `alternative` before `optional, by the merchant`.

**PL-30. "The records reached" has two meanings, and the walk no stated end.** D ranks decisions "by the records reached, then the capabilities, then the needs". A row's record is its parent (`of`), so it isn't among the row's children. For a need with no relation field, the records in the set are then zero. If instead a reached row counts for its record, there is always at least one. For a relation field D "takes both ends", and doesn't say whether the walk goes on: if it does, a relation to a large record brings in all its rows and always wins. T has to write "two candidates that reach different numbers of records", and its sheet says to stop where D doesn't fix something.
*Fix:* say that a record is reached when it or a row of it is in the set, the need's own included; the walk goes on through children to its end, except that a record met only as a relation's far end is counted and not entered; capabilities are those of the needs reached.

**PL-31. L2 can't pass on the pilot's own links as written.** "In a shadow copy, the links marked are exactly the expected set." But "a new link is `suspect`", and R clears only the fits, targets, `affects`, some keys and 20 others. In any copy of the pilot most links are suspect before anything is changed, so the marked set always exceeds the expected one. The check also has no way in: `needs_model.py check` takes no item to change, and [`review/suspects.tsv`](pilot/DR-INV-1/review/suspects.tsv), which R writes, has no columns in D.
*Fix:* the shadow copy first sets every link `valid`, then changes one item. Give the command (`needs_model.py suspects <expected file>`) and the file's columns (the item changed, the child, the parent, the rule).

**PL-32. `not stated` loosens a fifth adopted check, and the moves this record was chosen for need a ruling.** Adopted: "each event that moves a state names both states". D1: "every end is a state, an outside end **or a question**". That is the kind of change PL-1 stopped the brief for, and neither the amendment list nor R14 has it. It isn't idle here. "In stock", "out of stock" and "on backorder" are WooCommerce's values alone: DRS-INV-1 says "Shopify holds no such value: a variant becoming in stock is a topic". Whether Shopify's topic moves to DRS-INV-2 is left to M. One modeller will name it and another write `not stated`, and in the second case the state model of the pilot has no complete move at all, while D1 passes.
*Fix:* list it as amendment 5. Add to D, section 5: an end names the model's state where the event's own words say that state is reached, even where the platform stores no such value; `not stated` is for an end the words leave open. Have D1 print how many moves have both ends, and call it "not tested" at none.

### 7.4 New findings, minor

- **PL-33. The 25 sampled needs have no table for their rows.** Task sheet A puts them in [`sample/needs.tsv`](pilot/DR-INV-1/sample/needs.tsv) and [`sample/searches.tsv`](pilot/DR-INV-1/sample/searches.tsv). `blind` prints "its rows' names, and Shopify's items with their keys", which come through [`rows.tsv`](q3/rows.tsv), and there is no [`sample/rows.tsv`](pilot/DR-INV-1/sample/rows.tsv). *Fix:* add it, and say `blind` takes both folders in one mixed file. No script computes kappa either: name one.
- **PL-34. The capability page's name has no home, and the count of views is unclear.** M writes "the capability pages' names", but no table holds them. One need can sit under CM-INV-001, 004 or 008, so there may be three pages, while V1 says "the five views". *Fix:* a line in [`design/`](pilot/DR-INV-1/design) for the names; say which pages are written; V1 lists the files.
- **PL-35. Most of every view will be marked suspect.** Every new link is `suspect` and each view "marks what rests on a suspect link", so the marks tell Q nothing. *Fix:* show "not yet reviewed" apart from "changed since its verdict". Also, step 6's corrections change versions, so R's verdicts lapse and L1 fails, and no step gives R a second pass. *Fix:* add R to step 6.
- **PL-36. Two rules for an empty result.** "No boundary found" is "a result" (D, section 6), but D3 with no crossing is "not tested" (R9), which is Recycle. So M still has a reason to find one. *Fix:* D3 passes on the records placed, and crossings are only reported. Also, more than one need in four refused meets both Recycle and Kill: say the heavier holds.
- **PL-37. R2 fits a change someone makes, not one that happens.** Stock falling low serves nothing; what a merchant needs is to notice. *Fix:* "the need its change serves, **or the need it lets someone meet**".
- **PL-38. The blind file may lead B by A's own finds.** D doesn't say whether "Shopify's items" include the keys A added in `evidence`. *Fix:* leave them out, or name them as found by another reader, and say which in the report.
- **PL-39. Columns of the other kinds of need aren't fixed.** What `capability`, the cells and `variability` hold for `outside the class` is unsaid, as is the `scope` of rows naming two markets. *Fix:* one line.
- **PL-40. The boundary test needs terms nobody has.** It compares "every term they share", but only DR-INV-1's needs yield terms, and the records at the far ends are placed by name. *Fix:* say it is applied to the words of those records' own rows, as a reading.
- **PL-41. The coordinator's floor misses one.** DRF-INV-21 (the location's safety stock) names DRR-INV-2 by id, so the `names` rule puts it in the record's reach. *Fix:* add it to section 2's floor.

### 7.5 The four amendments

| Amendment | Does it keep what the check was for? |
| --- | --- |
| 1. A parent, or a top one | Yes: a parent that isn't in the map still fails. On CM-INV-001 it tests little; CM-INV-004 and CM-INV-008 have parents, and exercise it if they get pages (PL-34) |
| 2. One entry a need | Yes, and stronger: every row is accounted for. PL-27 is its one hole |
| 3. "Well-formed" by four points | Yes. The points are the work's own, said to be so, and each can fail |
| 4. Patterns only where contexts are crossed | Yes: L162 speaks of "the contact between bounded contexts" |

All four are in ADR-0001's Confirmation and in R14. The fifth is PL-32.

### 7.6 What held

- The units and sums: 62 rows (36, the record and 25); 46.2 to 112.4 million. All three records of CM-INV-001 are 49 more rows, as said.
- The clauses: L242, L520, L158 and [`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0db68e00a0a76152a1ba1f74b4c90241e623bfef/PLAN.md?plain=1#L25) L25, L27 and L99 say what D uses them for. The lookup's recall (2 of 20; 16 of 18) is as [`DR-domain-design.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0db68e00a0a76152a1ba1f74b4c90241e623bfef/studies/class-model/briefs/DR-domain-design.md?plain=1#L308) L308 has it.
- D's four layer examples match their rows, two of them against today's label, as D says for Flow.
- `mermaid` 13.0.0 is the registry's latest. It was not installed here.
- The two fields and two rows of the coordinator's floor are right, and no other row names DR-INV-1 by id.
- Nothing in D or the task sheets states an expected result.

**Not completed:** the evidence commits of the 62 rows were not tried; `MOVES` was read again for DR-INV-1 only; the extract and index were not built.

**What clears it:** PL-27 to PL-32 changed in D and [`PL-acceptance.md`](briefs/PL-acceptance.md) (with ADR-0001 for the fifth amendment). The re-check then needs those lines alone, not another reading of the whole.

## 8. The second re-check (28 December)

Made by the same inspector, on the lines that answer PL-27 to PL-41 in the working tree over [`9167a598`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/9167a5986fd15a12770851275438676966f0d070). Nothing of the pilot was run.

**Verdict: stopped, on one line:** the "becomes" rule in D, section 5 (PL-42). **It is cleared, without another reading, if the three changes under PL-42 are made word for word.** The inspector has read that text against the rest of D, and the coordinator notes the change in [`inspection-PL-taken.tsv`](inspection-PL-taken.tsv). Any other wording comes back here. The three other new findings are minor.

### 8.1 PL-27 to PL-41

| Finding | Result |
| --- | --- |
| PL-27, PL-29, PL-30, PL-31, PL-33 to PL-41 | Closed. PL-36's rule for two outcomes is [`PL-pilot.md`](briefs/PL-pilot.md#6-ready-and-finished), section 6: "the lower one in the table holds" |
| PL-28 | Closed for the unmet part and the form of a cell. The rule for `none` is still too loose, partly by the inspector's own wording: PL-44 |
| PL-32 | The amendment is declared in all three places, and complete moves are counted. The rule added beyond the fix is PL-42 |

PL-1, PL-3 and PL-4, open in part at section 7, close with PL-32, PL-30 and PL-31. The cost with R's second look sums as stated: 46.8 to 115.4 million.

### 8.2 The two lines that go beyond the fix

**PL-42 (blocking). "Becomes" gives a platform moves its own words contradict.** D says such an event "starts from every other state of the same set".
- **It is false on this record.** The set is WooCommerce's: in stock, out of stock, on backorder. Shopify's topic says a variant "becomes out of stock", so by the rule it starts from in stock *and from on backorder*. At Shopify a backordered item **is** out of stock: its Storefront API says "Whether a product is **out of stock** but still available for purchase (used for backorders)" (the record's notes, L112). [`moves.tsv`](pilot/DR-INV-1/tables/moves.tsv) is by platform, so the row would state a Shopify move that Shopify's words rule out.
- **"The same set" is nowhere held.** [`states.tsv`](domain/states.tsv) has no such column. DR-ORD-1's 42 state rows mix payment, processing, fulfilment, return and edit states, so two modellers would list different starts.
- **It contradicts the amendment made with it.** [`PL-acceptance.md`](briefs/PL-acceptance.md), amendment 5: "a source can say which state is reached and leave open which was left, and **a guess would be worse than the question**." That is a "becomes" event.
- **It lets D1 pass by rule.** [`inspection-PL-taken.tsv`](inspection-PL-taken.tsv) gives the reason: "otherwise most moves have no start and none is complete". A check that wants one complete move is then met by the rule's inference, and nothing marks it as one. The rule is also not listed for the founder's veto ([`PLAN.md`](../../PLAN.md#3-who-does-what), section 3: a rule a brief adds "is marked as a ruling").

"Becomes" does say something true: the thing was not in that state. It supports a start only among the states *that platform* tells apart. Shopify's words name two that exclude each other, in stock and out of stock, so its two moves are still complete, and honestly.

*Fix, three changes:*
1. In D, section 5, the bullet becomes: "**An event that says something *becomes* a state,** and not from which, starts from the other states that the same platform's own words name and that exclude it, their ids joined by commas. Where its words name none, the start is `not stated`. A start found this way is a reading: its `basis` is `by rule`, any other move's is `stated`, and the reviewer checks it (**R15**). *Made up:* on a platform whose words name only open, pending and closed tickets, 'a ticket becomes closed' starts from open and from pending."
2. In D, section 2, the columns of [`moves.tsv`](pilot/DR-INV-1/tables/moves.tsv) become `event`, `platform`, `from_state`, `to_state`, `basis`, `question`. In section 9, D1's reader's part ends: "and each end the event's words, or the rule for *becomes*, are said to give".
3. In [`PL-pilot.md`](briefs/PL-pilot.md#8-the-rulings-for-the-founders-veto), section 8, a row R15: "An event that says 'becomes' starts from the other states its own platform names" | "the words say it was not in that state before" | "a start is inferred, not stated" | "leave every such start open, as a question".

**PL-43 (minor). A half-met unmet part is called a misfit whole.** Where Salla meets one of two unmet things, `unmet_met_by` names Salla "and which", and the computed `unmet_status` is `misfit` for both. The plan says "**that part** is a misfit", and a gap is "a partial fit's unmet part" that no platform meets (L23, L25). It doesn't say what a half is, so this is a ruling, and a fair one. What is lost is the remainder: it gets no status and no question, so a possible product gap leaves no trace a script can count. It doesn't stop the pilot, since what each platform meets is still written and R reads it.
*Fix:* one line in section 3: "Where they leave some of it unmet, `unmet_status` is `misfit in part`, and what is left is one of the document's questions." Add it to R5's row for the veto.

### 8.3 Two more, minor

- **PL-44. `none` can rest on one missing mechanism.** D allows `none | none` where *a* row says `absent from a complete list` and no other row holds an item. For the need behind low stock, Zid's row DRE-INV-3 is absent from a list of webhook topics while DRF-INV-8 and DRT-INV-2 are only `not held`: that gives Zid `none`, though nobody searched. "An absence is a mechanism's, never a need's" ([`PLAN.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0db68e00a0a76152a1ba1f74b4c90241e623bfef/PLAN.md?plain=1#L28) L28). The inspector's own fix for PL-28 invited this. It changes no status here, since a gap needs all four others at `none`. *Fix:* "only where **every** row under the need says `absent from a complete list`". Know what follows: BigCommerce has no such cell in the whole model, so no `candidate gap` can be computed until its cells are searched. That is right for the pilot, but the migration will need a value for "searched, not found".
- **PL-45. N3's script check, read literally, fails a fitted need.** "Every one whose cell is `full` is there" has no condition, and a need Shopify meets in full has an empty `unmet_met_by`. *Fix:* add "where there is an unmet part".

### 8.4 The cold read

One line of [`pilot-cold-read.md`](pilot-cold-read.md) no longer fitted: question 4 now accepts a row listed as `not known`. Nothing else changed.

**Completed whole:** all fifteen findings were checked at their lines. **Not done, as before:** the evidence commits of the 62 rows, and the build of the extract and index, which [`PL-pilot.md`](briefs/PL-pilot.md#6-ready-and-finished), section 6, asks for before step 1.
