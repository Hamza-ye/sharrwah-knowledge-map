# Brief: the architecture plan's independent review before GM

**Who:** an agent that made none of the architecture plan, the variability reading, the decision links or the country reading. You change no file except the two you write.

**Why:** [`PLAN.md`](../../../PLAN.md), Stage 4A, asks that the architecture plan be reviewed by an agent that made none of it before it reaches the founder at GM. It was reviewed once, on 31 October ([`architecture/plan-review.md`](../../../architecture/plan-review.md)). Since then:
- the domain's records were read (51 records, [`studies/class-model/domain/`](../domain));
- the plan's sections 3 to 7 were rewritten on 14 December, when the founder re-based the baseline on the class ([`founder-decisions.tsv`](../../../founder-decisions.tsv), the last row);
- the decision links ([`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv)) and the veto list ([`method/veto_list.py`](../../../method/veto_list.py)) were added.

## What you read

- **[`architecture/plan.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan.md)**, whole. It is what you review.
- **Its inputs, where the plan relies on them:**
  - [`PLAN.md`](../../../PLAN.md#1-the-aim-and-the-safe-shore): sections 1, 3 and 6, Stage 4A, and section 11's line of 14 December;
  - [`founder-decisions.tsv`](../../../founder-decisions.tsv): every row dated 25 October or later. The last row holds over earlier ones where they differ;
  - [`architecture/variability.md`](../../../architecture/variability.md);
  - [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-test.md) (its note at the top) and [`architecture/fitness-recomputed.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/fitness-recomputed.md);
  - [`studies/class-model/country/reading.md`](../country/reading.md) and `evidence.tsv`;
  - [`studies/class-model/product-gaps.tsv`](../product-gaps.tsv);
  - [`studies/class-model/inspection-country.md`](../inspection-country.md) and [`inspection-country-taken.md`](../inspection-country-taken.md);
  - [`studies/subjects/subjects.tsv`](../../subjects/subjects.tsv);
  - S-02's [`decisions.md`](../../subjects/S-02/decisions.md) and `register.tsv`, where the plan cites them.
- **The domain's merged rows,** by script: `studies/class-model/domain/{records,fields,states,events,extensions,settings,rules,actors,qualities,references}.tsv`. A row's `status` is the merge's. Use `python3 -I`.
- **The decision links:** [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv), with [`method/domain_impact.py`](../../../method/domain_impact.py), [`method/veto_list.py`](../../../method/veto_list.py) and [`method/check_domain.py`](../../../method/check_domain.py)'s `check_depends`, each run read-only.
- **The evidence repositories,** only to check a quote a row or the country reading cites: [`/home/user/observed-sh`](https://github.com/Hamza-ye/observed-sh), [`/home/user/observed-sa`](https://github.com/Hamza-ye/observed-sa), [`/home/user/other-product-class`](https://github.com/Hamza-ye/other-product-class). They are read-only.

## What you check

1. **Every claim about the class.** Each sentence of the plan that says what the platforms hold, or cites a domain id, a `V-` reading or a line of [`country/evidence.tsv`](../country/evidence.tsv), is traced to that row or line. Check that it says what the plan says, and that its status supports the plan's wording ("all five", "established", "the class's shape"). A claim with no source, or one its source doesn't support, is a finding.
2. **The class first** (the founder's last row; [`PLAN.md`](../../../PLAN.md#1-the-aim-and-the-safe-shore), section 1). Find any decision, rule, scenario or word in the plan that:
   - rests on a need no reference supports, but isn't in [`product-gaps.tsv`](../product-gaps.tsv); or
   - frames a country, a market or a provider in a way the country reading doesn't show: a per-country part, port, team, gate or binding time, or "when a country is entered".

   Look for it implicitly too: in the order of work, the stakeholders, the scenarios, the scale bands and the risks.
3. **The founder's list.** Find any place where the plan decides what [`PLAN.md`](../../../PLAN.md#3-who-does-what) section 3 gives the founder, or gives the founder what is engineering's.
4. **Established practice.** For each decision the plan makes (section 7) and each rule it sets (sections 3 to 6), check that the practice it cites says what the plan says it does:
   - Parnas;
   - Evans;
   - Cockburn;
   - Pohl and colleagues;
   - Baldwin and Clark;
   - Ford and colleagues;
   - Kazman and colleagues;
   - Nygard;
   - ISO/IEC/IEEE 42010 and 42020;
   - ISO/IEC 25010.

   Find any rule that goes beyond its source without saying so. You check against what is widely known of these works; mark each such judgement as a reading.
5. **Coherence.** Find:
   - contradictions between sections, and between the plan and its inputs;
   - stale text from before 14 December;
   - a decision the first report or GM needs that the plan leaves to nobody;
   - a step that can't be done as written.
6. **The decision links.** For each row of [`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv), check that `rests_as` is right:
   - `binds` fixes the item for Sharrwah;
   - `reads` takes it as evidence;
   - `leaves open` keeps it open;
   - `assumes` takes its status as holding.

   Name each domain record or item a first decision visibly rests on that has no link, and each link with no basis in the plan. Run [`method/veto_list.py`](../../../method/veto_list.py), and say whether its list is what section 7 and the links together imply.
7. **The variability reading,** where the plan relies on it: whether each `V-` reading the plan cites says what the plan uses it for.

## What you write

- **[`architecture/plan-review-GM.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/architecture/plan-review-GM.md):**
  - what you read, at which commits;
  - your findings, APG-1 onward, each with:
    - its file and line;
    - what it says;
    - what the source or the other text says, quoted with its locator;
    - why it matters for a decision;
    - a proposed fix;
    - its class, one of **must fix** (wrong, or would mislead the founder at GM), **should fix**, or **note**;
  - a closing section: the counts by class, and what you couldn't check.
- **[`architecture/plan-review-GM.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/plan-review-GM.tsv):** the same findings, one per row. The columns are `id`, `class`, `file`, `line`, `check` (1 to 7), `finding` and `fix`.

**Rules:**
- Every claim of yours is a fact with its locator, a reading marked as one, or an assumption marked as one.
- Don't propose a requirement no reference supports.
- Don't raise legal questions. They are the founder's.
- Don't edit the plan.
- Stop at the findings. The coordinator decides each one.

**Your final message:** the counts by class, the must-fix findings in one line each, and what you couldn't check.
