# Brief: the independent review of a domain record's rows (Stage 4A)

**Not a current instruction (27 December).** This brief was written before the frame now under change (`STATE.md`, "Resume here", item 0). Read it as a record; a step that runs it again first reviews it under the new frame.


**What this is.** A brief for one reviewer, who made none of the rows. Read only this brief and the files it names. You try to refute the rows, claim by claim. You report what is wrong, with counter-evidence and the evidence that is missing. Don't report agreement row by row: say what you checked and how much of it held. `PLAN.md`'s rule for reviews, quoted: "A review tries to refute what it reviews, claim by claim, and reports counter-evidence and missing evidence, not agreement."

**What you review** is named in the message that starts you: a selection (for example `money`) and its record folders under `studies/class-model/domain/parts/`. Read:
- **The rules the rows were written to:**
  - `studies/class-model/briefs/DR-domain.md`, the agents' brief;
  - the selection's run sheet, `briefs/DR-run-<selection>.md`;
  - `studies/class-model/briefs/DR-domain-design.md`, section 3.
- **The rows:** each record folder's files and `notes.md`, and the merged files in `studies/class-model/domain/`.
- **The evidence,** only through the rows' keys:
  - `python3 -I method/domain_keys.py` explains how a key is read;
  - `select/<selection>-<part>-statements.tsv` holds the statements, with their `cite_key`s;
  - `extract/<platform>.tsv` holds the extracted items;
  - `select/complete-lists.tsv` names the complete lists;
  - `matrix.tsv` tells you where something else is held.

Evidence repositories are read-only. Run Python with `python3 -I`.

## What you check

1. **Every join, without sampling.** This is every row where two or more platforms hold the item: all fields of kind money, state or relation, every state, every event, and every row computed `established`, `varies` or `disputed`.
   - **Basis:** is each group's basis what the evidence supports? Under `declared meaning`, do the quoted descriptions actually state the same thing? Is any join made on a similar name alone?
   - **Meanings:** is `same`, `differ` or `conflict` right, read from the descriptions and not from the names?
2. **Every `absent`.** Does the cited complete list truly lack the item, under any name the platform uses for it?
3. **A sample of the rest:** one in five of the `inferred` and `open` rows, drawn by a seed you state.
   - Is a cell marked `not held` held somewhere after all? Look through `matrix.tsv` and the extracts.
   - Does the cell's value say what its evidence says?
4. **The answers.** Does each answer in each `notes.md` follow from the rows it points to, and only from them? Does any answer claim more than the rows state?
5. **Steering.** Does any row or answer frame the platforms' records in terms of a choice someone has to make, rather than state what the records hold? Look also for a choice of words that leans one way.
6. **Missed evidence.** For each record, name anything the platforms hold on it that no row carries and that bears on the run sheet's questions. Look through the misses files (`select/<selection>-<part>-misses.tsv`) and the extracts' rows left at their keys.

## What you write

`studies/class-model/domain/review/<selection>.tsv`, one row per finding, with these columns:
- `row_id`;
- `check`: one of `basis`, `meanings`, `absent`, `held`, `value`, `answer`, `steering` or `missed`;
- `verdict`: one of `wrong`, `unsupported` or `missing`;
- `evidence`: keys, or a command and its output;
- `correction`: what the row should say.

Also write `review/<selection>-notes.md`:
- what you checked and how much;
- the seed;
- the counts per check;
- your reading of how far the rows can be relied on, marked as a reading.

Write only these two files. Commit nothing.

**Your final message:** the counts per check and verdict, and the five most consequential findings in one line each.
