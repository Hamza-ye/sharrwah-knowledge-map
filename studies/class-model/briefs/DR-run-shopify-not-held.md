# Run sheet: Shopify's "not held" cells, the migration's first part (`STATE.md`'s queue, item 1, step 6)

Read with `DR-domain.md`, which this sheet completes. The design is `DR-domain-design.md`, section 15; `DR-domain.md` quotes what you apply from it. You read Shopify again for rows where its cell says "not held" while another platform holds the item. A sample of such rows found a Shopify counterpart for 41 of 50, most of them held another way (section 15, "Why").

## Your rows

`studies/class-model/domain/review/shopify-not-held-part1.tsv`: 50 rows, each with its file and part. They are a seeded sample (seed 20261227) of the 572 rows where Shopify's cell is "not held", another platform holds the item, and an architecture decision rests on the row, leaving out the 50 rows of the earlier sample. Read them in the file's order, and stop when all 50 are done.

## For each row

1. Read the row: its item (`what` and its record), its other platforms' cells and evidence, and its basis and meanings.
2. Read Shopify by step 6a's route (`DR-domain.md`, "Before a cell reads "not held"").
3. Write Shopify's cell, in the row's part file (`studies/class-model/domain/parts/<part>/<file>.tsv`), as exactly one of:
   - **held as the item itself:** `<Shopify's own value> | <how held>`;
   - **held another way:** `<Shopify's own value> | <how held> | <how realized>`, one of the four kinds;
   - **absent from a complete list:** `<the item looked for> | absent from a complete list at its commit`, citing a list of `select/complete-lists.tsv` that doesn't name it;
   - **still not held:** leave `- | not held`, and write the row's line in `studies/class-model/domain/review/not-held-reads.tsv`.
4. Where Shopify now holds the item:
   - add its evidence entry, `shopify <item> <- <key>`, with the key exactly as `method/sh_access.py` or `method/schema_type.py` prints it;
   - put Shopify in the basis: in the `declared meaning` group only where Shopify's own description is quoted and states the same purpose and party, otherwise in `role`;
   - set `meanings` again from all the holders (`same`, `differ` or `conflict`).
5. Change no other platform's cell. Don't write a status: the merge computes it.
6. Write the row's line in `studies/class-model/domain/review/shopify-not-held-run1.tsv` (below).

## The run log: the measure of this part

`studies/class-model/domain/review/shopify-not-held-run1.tsv`, with the columns:
- `id`;
- `outcome`: `held as itself`, `held another way`, `absent` or `not held`;
- `kind`: the how realized, for `held another way`; otherwise empty;
- `route`: the step of the route that found the counterpart, one of `guide`, `tree`, `schema`, `lookup` or `other` (say which in `note`), or `none` where nothing was found;
- `shopify_words`: the words Shopify uses for the item where they differ from the row's, otherwise empty;
- `note`: one sentence.

The coordinator measures from it: how often each route found the counterpart, and, by a second reader classifying the `held another way` rows blind, whether the four kinds are applied alike (`DR-domain-design.md`, section 15).

## Before you finish

- Run `python3 -I method/check_domain.py --part studies/class-model/domain/parts/<part>` for each part you changed, and fix every failure. A `notes.md` sentence that now contradicts a row is a failure: correct the sentence.
- Don't run the merge, and don't commit. The coordinator merges and commits.

## Cost (`PLAN.md`, section 8)

At most 60 tool calls; batch reads, so a help page or a schema type that answers several rows is read once. Estimate 3 to 8 million tokens. If you reach 60, stop, and report the rows done and the rows left.

## What you report

The count of each outcome, kind and route; the rows still "not held"; the parts you changed; any row where no kind fits; and anything in this sheet that didn't work.
