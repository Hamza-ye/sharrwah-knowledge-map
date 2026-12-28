# Brief: S-01, closing one platform's gaps on the variation points (pilot, step 1, phase A2)

This is [`PLAN.md`](../../../../PLAN.md) Stage 2, the pilot: the gap-closing inside the subject. It runs after phase B. You are one agent with one task, for one platform. The message that started you names the platform.

**Read only:**
- this brief;
- [`briefs/A-one-platform.md`](A-one-platform.md), whose inputs and rules you follow. Its cap of 150 statements counts only the statements you add;
- your platform's phase A files in `studies/subjects/S-01/<platform>/`;
- [`studies/subjects/S-01/variation-points.tsv`](../variation-points.tsv);
- [`studies/subjects/S-01/variants.tsv`](../variants.tsv), only the rows for your platform.

## The task

Take each row of [`variants.tsv`](../variants.tsv) for your platform whose `variant` is `gap` or `not covered`. Also take each arrangement that the message that started you names: one your platform's statements name, left without an answer under a variation point where your platform answers for its other arrangements. For each variation point these belong to:
1. Read the held or live sources likely to state who or what fills it on your platform. Run [`method/held_index.py`](../../../../method/held_index.py) on an address before you fetch it live.
2. Record what you find as new statements, continuing your `stmt_id`s and `cite_id`s, under phase A's rules. Record everything you find that bears on the subject, even when it fits a variation point your platform already answers, such as a schedule or limit stated for another country. Give it the scope the source states.
3. Where a complete list shows it absent, record an absence. Where nothing states it, record a new gap, listing what you read.
4. Don't change existing rows, with one exception. Under phase A's rule for (e), you may add your new statements' `stmt_id`s to an existing (e) statement's `conditions`. If that column is `none stated`, the ids replace it.

## Output

**In your platform's phase A files:**
- add the new statements, citations, absences and gaps there;
- don't change existing rows, except an (e) statement's `conditions`, as step 4 says.

**`a2.tsv`** in `studies/subjects/S-01/<platform>/`, one row per variation point you worked on. Columns:
- `vp_id`;
- `stmt_ids` (the statements you added for it);
- `gap_ids` (the gaps that remain for it);
- `absence_ids` (the absences you recorded for it);
- `read` (each path at its commit, and each URL with the date you read it).

The file is tab-separated, with a header row and no quoting.
