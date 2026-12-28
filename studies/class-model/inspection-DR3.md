# Inspection DR3: the migration's steps 1 and 2 (the tools, the agents' brief, the recompute)

Brief: [`studies/class-model/briefs/IN-domain-tools.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/IN-domain-tools.md). Commit inspected: [`800e855e`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/800e855e4d6c4a9a9591bb367686cfd24a22e604) (branch `capability-map`), against [`8bcb8ed3`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/8bcb8ed3e02b83c2d69a3743ccd619894de5966c). I made none of the change. Every fact below is at [`800e855e`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/800e855e4d6c4a9a9591bb367686cfd24a22e604) unless another commit is named. Scratch copies and scripts are in `/tmp/claude-0/s/175695490003/scratchpad/inspection-tools/`.

**Cost.** 21 tool calls before this report, one over the brief's 20. This report and the hand-back make 23. Check 2's test run is the reason (below). Tokens: well under 5 million *(an assumption: not measured)*.

## The checks

### 1. The tools do what section 15 says: they hold

- **The third part parses only as one of the four kinds.** `domain_merge.realized()` ([`method/domain_merge.py`](../../method/domain_merge.py):156-159) returns the last ` | ` part only when it is in `REALIZED`. `cell()` (162-173) strips it only then. Anything else parses as before: a cell `x | stated on a page | foo` is malformed, because `foo` is not a how held. *Measured:* all 9,800 cells of the merged files parse as they did. 0 of them carry a realization. 36 values, in 36 rows, hold ` | `. No cell's last part falls outside `HOW_HELD` (`recompute.py`).
- **A holder realized through an extension or outside the platform isn't counted.** The rule sits in one place, `counted_holders()` (317-330). It applies with or without roles. Every path that computes or checks status calls it:
  - `compute_status()` (365);
  - `role_change()` (375-379);
  - `check_domain.established_ok()` ([`method/check_domain.py`](../../method/check_domain.py):119).

  *A reading:* `presence()` still counts such a holder as a holder for `meanings`, the basis and `varies`. That matches section 15's "keeps its cell", and it treats the holder as the role rule treats one outside its role.
- **The Salla-or-Zid clause is gone from the code.** It no longer appears in:
  - `establishing_group()` or the docstrings in [`domain_merge.py`](../../method/domain_merge.py);
  - `established_ok()`, the module docstring or the message in [`check_domain.py`](../../method/check_domain.py);
  - `write_example()`, so not in the regenerated [`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md) either.

  What remains in [`method/`](../../method) is history: the note at [`domain_merge.py`](../../method/domain_merge.py):334 and the inverted test's comment ([`test_domain_check.py`](../../method/test_domain_check.py):263-265). *A reading:* [`domain_statements.py`](../../method/domain_statements.py)'s "regional witness" selection (rule b, line 145) adds Salla's and Zid's statements to what agents read. It narrows nothing, and it is not one of the three rules.
- **`km_page.dcell()`** ([`method/km_page.py`](../../method/km_page.py):140-150) reads the third part through `DM.realized` and appends it to the how held. Two smaller points, in DR3-9.

### 2. The tests catch what they claim: not established; the run failed

- **What I ran.** I built twelve scratch copies, each with [`method/`](../../method) copied and everything else linked:
  - an unchanged baseline;
  - the clause put back in `establishing_group` (M1), in `established_ok` (M2), and in both;
  - the third part's parse removed from `cell()` (M4);
  - `realized()` accepting any last part that is not a how held (M5);
  - the count rule removed (M6);
  - `computed` added to the uncounted kinds (M6b);
  - `outside the platform` dropped from them (M6c);
  - the held check removed (M7);
  - the held check narrowed to `not held` (M7b);
  - `dcell` reverted (K1).
- **What happened.** Every run of [`method/test_domain_check.py`](../../method/test_domain_check.py) stopped at line 644 (`first_run_fixes`), the unchanged baseline's too. It failed at `K.head("sharrwah-knowledge-map")` ([`domain_keys.py`](../../method/domain_keys.py):112), a `git rev-parse` in the repository root.
  - *A reading of the cause:* my copies held no `.git`, so the root is not a repository.
  - The test prints its failures only at its end (line 689), so no result of the earlier checks was shown.
  - A first run of all twelve at once also timed out at 580 seconds, at `check_domain.quote_sources` ([`check_domain.py`](../../method/check_domain.py):444).
- **Not measured.** Which undoing the test catches is not measured. Rerun with the copy's `.git` linked, one or four at a time; each run takes over 200 seconds.
- **From reading the tests** (*readings, not runs*), lines 263-295:
  - **Caught:** M1, by the inverted test; M4 ("a realized cell parses…"); M6 and M6c (the two MUST NOT establish tests); M7 ("MUST FAIL the check: a realized cell that is not held").
  - **Not caught:** M5, M6b, M7b and M2 alone. See DR3-8.
- **Measured: [`test_km_page.py`](../../method/test_km_page.py).** It passes with `dcell` reverted (K1: 3 tests, OK, 1 skipped), the same as unchanged. Nothing tests the page's realized cell.

### 3. The recompute: holds, with two notes wrong and one note missed

- **Exactly 9 rows moved, open to established.** They are DRF-CAT-24, DRF-CAT-30, DRF-ORD-33, DRF-ORD-73, DRF-ORD-74, DRF-ORD-76, DRF-ORD-551, DRF-ORD-554 and DRA-STO-104.
  - This compares the merged files at [`8bcb8ed3`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/8bcb8ed3e02b83c2d69a3743ccd619894de5966c) with those at [`800e855e`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/800e855e4d6c4a9a9591bb367686cfd24a22e604), over 1,960 rows.
  - No other column changed in any row.
  - Totals: established 149 to 158, open 1,293 to 1,284.
- **The committed statuses are the code's.** `compute_status` with [`roles.tsv`](domain/roles.tsv) matches every committed status (0 differ). The merge from the parts, run in-process, matches the committed files (0 differ).
- **The 9 are the guard's.** With the clause put back in `establishing_group`, exactly those 9 rows change.
- **The notes lines changed:**
  - **Accurate:** DR-ORD-2 (DRF-ORD-73 and DRF-ORD-74: `role: salla`), DR-ORD-3 (DRF-ORD-76: `role: salla`) and DR-STO-4 (DRA-STO-104: `role: zid, woocommerce`; Salla not held).
  - **DR-STO-4's** "No permission row was established before 27 December" holds. At [`8bcb8ed3`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/8bcb8ed3e02b83c2d69a3743ccd619894de5966c) the only established DRA-STO row was DRA-STO-4, which DR-STO-1's notes (line 47) describe as identity verification *(a reading: it is not a permission row)*.
  - **No listed id is wrong.** The changed lines list rows as open, and none of them is anything else now. My script read DRT and DRX rows in a file set that missed them. Only the 9 moved, so their statuses are as they were.
  - **DR-ORD-1 is wrong** (DR3-5).
  - **DR-CAT-2 still states the removed guard** (DR3-4).

### 4. The agents' brief ([`DR-domain.md`](briefs/DR-domain.md)): its quotes hold; the template doesn't match it

- **The quotes are faithful,** in substance and wording. I checked each against the design:
  - the cell form: section 3, line 72;
  - the four kinds and "Not kinds": section 15's table;
  - "A holder realized through…": section 15, cut before ", as a holder outside its role isn't (section 3)";
  - the naming lines: section 3, line 109;
  - "A miss of a search…": section 4's 6a, line 140.
- **No removed rule is stated.** The naming rule and its count of the items Shopify alone holds are gone from "Naming" and from the report list.
- **Not resolved:**
  - nothing checks [`not-held-reads.tsv`](domain/review/not-held-reads.tsv), and its form isn't fixed (DR3-1);
  - the run sheets don't name the route the brief says they name (DR3-2);
  - the template gives the old cell form (DR3-3);
  - the "no kind fits" fallback counts the holder (DR3-6);
  - nothing says what to do with `closes_by` when a row is established (DR3-10), or with the old "Shopify alone holds" counts (DR3-11).
- **The template and its generator agree.** [`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md) is byte for byte what `write_example()` writes.

### 5. What else still states the removed rules: one place unmarked

- **[`PLAN.md`](../../PLAN.md):** Stage 4A (line 265) states the change. Lines 832 and 862 are dated log entries.
- **[`STATE.md`](../../STATE.md):** lines 128-133 describe the removal.
- **[`architecture/`](../../architecture):**
  - E3 is marked under revision in [`fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0c680820ea4c6f6708a9960e24fb793d1188793f/architecture/fitness-test.md?plain=1#L622) (line 622) and [`fitness-recomputed.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0c680820ea4c6f6708a9960e24fb793d1188793f/architecture/fitness-recomputed.md?plain=1#L13) (line 13). *A reading:* the results computed under the old E3, such as [`fitness-recomputed.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0c680820ea4c6f6708a9960e24fb793d1188793f/architecture/fitness-recomputed.md?plain=1#L177) line 177, fall under that mark.
  - [`fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0c680820ea4c6f6708a9960e24fb793d1188793f/architecture/fitness-test.md?plain=1#L602) line 602 is not marked (DR3-7).
- **The run sheets `DR-run-*.md`:** none states a removed rule (grep: 0).
- **Records at their date (history):** the review notes [`review/inv-cus-notes.md`](domain/review/inv-cus-notes.md):82, [`review/cnt-mkt-chn-notes.md`](domain/review/cnt-mkt-chn-notes.md):93 and [`review/cat-notes.md`](domain/review/cat-notes.md):91.
- **Not history:** the parts' `notes.md` still hold the removed rule's counts (DR3-11), and DR-CAT-2's note (DR3-4).

## Findings

**DR3-1. Blocking.** Step 1's checker line for [`not-held-reads.tsv`](domain/review/not-held-reads.tsv) is missing, and the file's form is not fixed.
- **Evidence.** Section 15 puts "the checker's [`not-held-reads.tsv`](domain/review/not-held-reads.tsv) line" in step 1, under "How a counterpart is reached": "The checker requires a line for every 'not held' cell the migration writes". But:
  - no file in [`method/`](../../method) names `not-held-reads` (grep over `method/*.py`: 0);
  - [`studies/class-model/domain/review/not-held-reads.tsv`](domain/review/not-held-reads.tsv) does not exist;
  - the commit message's list of step 1's changes does not include it.
- **What agents can't tell.** [`DR-domain.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0c680820ea4c6f6708a9960e24fb793d1188793f/studies/class-model/briefs/DR-domain.md?plain=1#L70) line 70 gives only "(id, platform, the places you read)". It gives no header, no separator for several places, and no way to tell which cells count. "Each cell you leave 'not held'" could mean every platform's not-held cells in the agent's rows, or only those it reads in step 6. Nothing says how the checker tells a cell the migration writes from an older one.
- **Fix.**
  - Create the file with a header.
  - Fix its columns and the cells it covers (for example, every not-held cell in a row whose part changed after a named base commit).
  - Add the check with a test that must fail without it.
  - State all of this in [`DR-domain.md`](briefs/DR-domain.md).

**DR3-2. Blocking.** The brief points agents to routes no run sheet holds.
- **Evidence.** [`DR-domain.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0c680820ea4c6f6708a9960e24fb793d1188793f/studies/class-model/briefs/DR-domain.md?plain=1#L70) line 70: "Your run sheet names the route for each platform." Across the 13 `briefs/DR-run-*.md`, `sh_access`, `reading-guide`, `docs-operations`, `not-held-reads`, `realiz`, `step 6a` and `route` match once, in [`DR-run-money.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0c680820ea4c6f6708a9960e24fb793d1188793f/studies/class-model/briefs/DR-run-money.md?plain=1#L35) line 35. That match is "payment route", a question about money, not a reading route.
- **Why it blocks.** The routes per platform exist only in section 15's "How a counterpart is reached", which the brief doesn't quote. Step 6a targets the measured under-reading of Shopify (82% of the sample).
- **Fix.** Quote section 15's routes per platform in [`DR-domain.md`](briefs/DR-domain.md), or write them into each step 6 run sheet. Either way, the run sheets' inspection checks them before step 6 runs.

**DR3-3. Blocking.** The template gives a two-part cell and doesn't list the four kinds.
- **Evidence.** The brief says "[`parts/_template/EXAMPLE.md`](domain/parts/_template/EXAMPLE.md) gives… every closed column's literal values", and allows a third part. [`EXAMPLE.md`](domain/parts/_template/EXAMPLE.md):
  - line 7: "A platform cell is `<the platform's own value> | <how held>`";
  - line 21: "how held (a platform cell's second half)";
  - no other mention of the third part or its four values. Its one mention of "realized" is in the basis line.
- **Why it blocks.** An agent reads two cell forms in the files it is told to follow.
- **Fix.** In `write_example()`, give the optional third part and its four literal values, then regenerate. A row with a realized cell in the example would show the form.

**DR3-4. Minor.** DR-CAT-2's notes still state the removed guard, for a row now established.
- **Evidence.** [`parts/DR-CAT-2/notes.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0c680820ea4c6f6708a9960e24fb793d1188793f/studies/class-model/domain/parts/DR-CAT-2/notes.md?plain=1#L58) line 58: "DRF-CAT-24's declared group no longer names Salla or Zid, so it is no longer established; its `closes_by` is `capture`." DRF-CAT-24 is established at [`800e855e`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/800e855e4d6c4a9a9591bb367686cfd24a22e604). The commit updated only the notes of DR-ORD-1, DR-ORD-2, DR-ORD-3 and DR-STO-4. No other part's notes state the old status of DRF-CAT-30, DRF-ORD-551 or DRF-ORD-554 (grep).
- **Fix.** Restate the line as the other four parts' lines were restated.

**DR3-5. Minor.** DR-ORD-1's note names only Zid's cell for the re-read.
- **Evidence.** [`parts/DR-ORD-1/notes.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0c680820ea4c6f6708a9960e24fb793d1188793f/studies/class-model/domain/parts/DR-ORD-1/notes.md?plain=1#L200) line 200: "its Zid cell, in role, is read again in the migration." DRF-ORD-33's basis is `declared meaning: shopify, woocommerce; role: salla, zid`, and Salla's cell is `stated in a complete list`. Section 15's step 6 reads "the 9 rows' Salla and Zid cells".
- **Fix.** "its Salla and Zid cells, in role".

**DR3-6. Minor.** The brief's "no kind fits" fallback counts the holder toward established.
- **Evidence.** [`DR-domain.md`](briefs/DR-domain.md): "If no kind fits, say so in `notes.md` and leave the cell held without a third part." Section 15 doesn't state this. The tools read a held cell with no third part as "held as the item itself" (`realized()`'s docstring) and count it.
- **Why it matters.** A realization that fits no kind, possibly one an app performs, can then establish a row. Section 15 says the count rule prevents exactly that: "anything an app could do read as held, which the count rule above prevents".
- **Fix.** Keep such a holder from counting until the coordinator rules. For example, put it in a `role` group, which never establishes, or have the coordinator settle the case before the cell is written.

**DR3-7. Minor.** [`architecture/fitness-test.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/0c680820ea4c6f6708a9960e24fb793d1188793f/architecture/fitness-test.md?plain=1#L602) line 602 still states the clause, unmarked.
- **Evidence.** "Replace it before GM… from at least two platforms, one of them Salla or Zid where held." It is not marked under revision, as E3 is on line 622.
- **Fix.** Mark it as E3 is marked, for queue item 1b.

**DR3-8. Minor.** Four undoings would pass [`test_domain_check.py`](../../method/test_domain_check.py), by reading its tests.
- **These are readings.** Check 2's run failed, so none of this is measured. The current code is right in each case; only the tests miss them.
- **M5.** `realized()` accepting any third part that is not a how held. The test "MUST NOT read as realized" uses `a | b | stated on a page`, whose last part is a how held under either code. No merged cell has a last part outside `HOW_HELD` (measured: none). A test with `a | stated on a page | foo`, which must not parse, would catch it.
- **M6b.** `computed` not counted. No test establishes a row on a `computed` holder.
- **M7b.** The held check narrowed to `not held`. No test gives a realized cell that is absent from a complete list.
- **M2.** The clause put back in `established_ok` alone. *An assumption:* no fixture row is established with a group that lacks Salla or Zid while either holds it. I didn't verify this.
- **Measured: [`test_km_page.py`](../../method/test_km_page.py)** passes with the old `dcell` (K1).
- **Fix.** Add a must-fail test for each case, then rerun check 2 against copies that have `.git`.

**DR3-9. Minor.** The NOTE and two messages don't tell a realized exclusion apart from a role exclusion or from a malformed cell.
- **The NOTE.** `role_change()` returns `counted_holders(...)[1]`, which now includes holders excluded for their realization. `check_row` ([`check_domain.py`](../../method/check_domain.py):784-788) prints them as "not counted: …, [roles.tsv](domain/roles.tsv)" under "open by the role rule". Today no cell is realized, so nothing shows it yet.
- **The malformed-cell message** (line 747) gives only `<value> | <how held>`. An agent who writes `x | computed` isn't told that the third part follows the how held.
- **`dcell`** drops a realization from a cell with no how held (`x | computed` becomes `["x", ""]`). The checker refuses that cell anyway.
- **Not checked:** whether anything on the page keys on the how-held text. [`test_km_page.py`](../../method/test_km_page.py) reads `data-how`, and that attribute now holds "…; <kind>".
- **Fix.** Report the two exclusions apart; name the optional third part in the message.

**DR3-10. Minor.** The 9 established rows keep `closes_by` `capture`, and nothing says what to do with it.
- **Evidence.** All 9 carry `closes_by: capture`. So do at least 23 established rows in the files my script read. Non-open rows carrying it are common: 50 varies, 44 inferred and 11 disputed rows. The checker requires `closes_by` only on open rows ([`check_domain.py`](../../method/check_domain.py):784). *A reading:* on an established row it names what would close a row that isn't open.
- **Why it matters.** Neither the brief nor the template says whether to clear or keep `closes_by` when a row moves. Step 6 will move many rows.
- **Fix.** Decide, and state the decision in [`DR-domain.md`](briefs/DR-domain.md).

**DR3-11. Minor.** The parts' notes keep the removed rule's counts, and the brief doesn't say how to treat them.
- **Evidence.** About 45 parts' `notes.md` hold "Class items Shopify alone holds" counts. Examples: `DR-ORD-1` line 25, `DR-STO-4` line 37, `DR-CNT-2` line 16. [`DR-domain.md`](briefs/DR-domain.md) no longer asks for them. Step 6's agents edit the rows those counts describe.
- **Fix.** One line in [`DR-domain.md`](briefs/DR-domain.md) saying whether to leave them as records at their date or drop them.
