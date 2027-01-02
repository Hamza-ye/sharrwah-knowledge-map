# Run sheet: Shopify's "not held" cells, the migration's first part ([`STATE.md`](../../../STATE.md)'s queue, item 1, step 6)

Read with [`DR-domain.md`](DR-domain.md), which this sheet completes. [`DR-domain.md`](DR-domain.md) quotes what you apply from the design; you don't need the design itself, its inspections, or the earlier sample's files.

Each of your rows says Shopify does not hold its item, while another platform does. You read Shopify again, by a fixed route, and write what Shopify's own sources show. Each of the five outcomes below is an answer, "not held" as much as any other.

## Your rows

[`studies/class-model/domain/review/shopify-not-held-part1.tsv`](../domain/review/shopify-not-held-part1.tsv): 50 rows, each with its file and part.
- **How they were drawn:** from the rows where Shopify's cell is `not held`, another platform holds the item, and an architecture decision rests on the row or on its record ([`architecture/depends.tsv`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/3c157cb664e51c053ad9c4a31f30f0e22cc93cc2/architecture/depends.tsv), as [`method/domain_impact.py`](../../../method/domain_impact.py) reads it), leaving out the 50 rows of an earlier sample, which you don't read: 572 rows. The 50 are `random.Random(20261227).sample(sorted(ids), 50)`.
- Read them in the file's order, and stop when all 50 are done.

## For each row

1. **Read the row:** its item (`what` and its record), the other platforms' cells and evidence, and its basis and meanings.
2. **Read Shopify by the route, in this order, and record each step's result** (`found`, `missed` or `not read`) in the run log:
   1. `tree`: the repository's guide, [`studies/class-model/access/reading-guide.md`](../access/reading-guide.md), then the help center's manual under the topic (`method/sh_access.py tree`);
   2. `schema`: the schema type the topic names ([`method/schema_type.py`](../../../method/schema_type.py));
   3. `lookup`: `method/sh_access.py lookup`, in the row's words and then in the words Shopify uses on the pages you read.

   Read every step for every row, even after one finds the item, so that each step's share can be measured. Batch the lookups: one call can run many rows.
3. **Write Shopify's cell** in the row's part file (`studies/class-model/domain/parts/<part>/<file>.tsv`), as exactly one of:
   - **held as itself:** `<Shopify's own value> | <how held>`;
   - **held another way:** `<Shopify's own value> | <how held> | <how realized>`, one of the four kinds;
   - **held, no kind fits:** `<Shopify's own value> | <how held>`, with no third part. Put Shopify in a `role` group of its own ([`DR-domain.md`](DR-domain.md)), and say in the run log's note what holds it;
   - **absent:** `<the item looked for> | absent from a complete list at its commit`. Cite a Shopify list of [`select/complete-lists.tsv`](../domain/select/complete-lists.tsv), and make the evidence entry's item the list's own entry at the key you cite. Shopify's lists there are the schemas' types (Admin, Storefront, Customer Account, Functions), the webhook topics (the Admin API's enum, the admin's and the CLI's lists), the Dev Dashboard's app scopes, the admin's permission tree and assignable permissions, the plan's feature set and the inventory adjustment reasons. An item none of them could name, such as most rules and settings, can't be shown absent: write it held or not held;
   - **not held:** leave `- | not held`, and write the row's line in [`studies/class-model/domain/review/not-held-reads.tsv`](../domain/review/not-held-reads.tsv). Its `read` column names each file you read, separated by " ; ": a key, or a file's path in observed-sh, written plainly, without the labels a tool prints before it (`source:`, `locator:`). The check fails a place that is a folder, a file of this repository, or not held at all.
4. **Where Shopify now holds the item:**
   - add its evidence entry, `shopify <item> <- <key>`, with the key exactly as [`method/sh_access.py`](../../../method/sh_access.py) or [`method/schema_type.py`](../../../method/schema_type.py) prints it;
   - write the basis again for every holder, each in exactly one group ([`DR-domain.md`](DR-domain.md), "The bases"):
     - `standard` where both name the same external list;
     - `link` where one's item points to the other's;
     - `declared meaning` where each one's own description is quoted and states the same purpose and party;
     - otherwise `role`.

     A row with one holder and an empty basis needs one now: Shopify and the other holder;
   - set `meanings` again from all the holders: `same`, `differ` or `conflict`.
5. **Change no other platform's cell,** and don't write a status: the merge computes it. Leave `closes_by` as it is: the coordinator empties it on each row the merge establishes.
6. **Write the row's line in the run log** (below).

## The run log

[`studies/class-model/domain/review/shopify-not-held-run1.tsv`](../domain/review/shopify-not-held-run1.tsv), with the columns:
- `id`;
- `outcome`: `held as itself`, `held another way`, `held, no kind fits`, `absent` or `not held`;
- `kind`: the how realized, for `held another way` only;
- `tree`, `schema`, `lookup`: each step's result, `found`, `missed` or `not read`;
- `found_by`: the first step that found the counterpart, in the order above, or `other` (say which in `note`), or `none`;
- `shopify_words`: the words Shopify uses for the item, where they differ from the row's;
- `note`: one sentence.

[`method/check_domain.py`](../../../method/check_domain.py) checks each line against its row's cell. It also checks that every row logged `not held` has its line in [`not-held-reads.tsv`](../domain/review/not-held-reads.tsv).

**What the coordinator measures from it:**
- each step's share of the counterparts found;
- the share of each outcome;
- by a second reader, blind to your calls:
  - the kinds, for every row logged `held another way` or `held, no kind fits`, and a seeded 10 of those logged `held as itself`;
  - a seeded sample of the rows logged `not held`, read again.

## Before you finish

- Run [`python3 -I method/check_domain.py --part studies/class-model/domain/parts/<part>`](../../../method/check_domain.py) for each part you changed, and fix every failure. A `notes.md` sentence that now contradicts a row is a failure: correct the sentence.
- Check that the run log has a line for each of the 50 rows.
- Don't run the merge, and don't commit. The coordinator merges and commits.

## Cost ([`PLAN.md`](../../../PLAN.md#8-when-work-stops-and-comes-to-the-founder), section 8)

At most 60 tool calls. Batch the reads: one call can run the lookups or the schema types for many rows, and a help page that answers several rows is read once. Estimate 3 to 8 million tokens. If you reach 60, stop, and report the rows done and the rows left.

## What you report

The count of each outcome and kind; each step's results; the rows still "not held"; the parts you changed; and anything in this sheet that didn't work.
