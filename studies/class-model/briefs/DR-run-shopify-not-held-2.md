# Run sheet: Shopify's "not held" cells, parts 2 to 9 ([`STATE.md`](../../../STATE.md)'s queue, item 1, step 6)

Read with [`DR-domain.md`](DR-domain.md), which this sheet completes. [`DR-domain.md`](DR-domain.md) quotes what you apply from the design; you don't need the design itself, its inspections, the earlier sample's files, or another part's run log. This sheet is the first part's ([`DR-run-shopify-not-held.md`](DR-run-shopify-not-held.md), inspected), with these changes, each from the first part's measure or its inspection ([`inspection-RS2.md`](../inspection-RS2.md)):
- the route stops at the first find, and the schema is not a search step: in the first part it found no item the tree or the lookup missed;
- before "not held", the lookup is run in three phrasings: a second reader found a counterpart for 3 of 9 "not held" rows it read again, each by a lookup in other words;
- a sentence of Shopify's help center counts as its own description ([`DR-domain.md`](DR-domain.md), "The bases");
- the kinds are sharpened ([`DR-domain.md`](DR-domain.md), "How realized"), after the first part's two readers agreed at kappa 0.52;
- each part writes its own reading lines, and its rows are the whole remainder, not a sample;
- the cap is 70 tool calls, for parts of 65 to 107 rows;
- a row whose Shopify item another row already holds has an outcome of its own, `held in another row`: part 2 found six, and logged them `not held` for want of one. From part 7, its `kind` says whether it is the same item or a broader one: parts 3 to 6 logged 94, most of them a coarser Shopify item, such as one permission, covering several finer rows;
- an item a complete schema list is to show absent is named as `Type.member` (`MarketStatus.ARCHIVED`): the check matches a bare name against every type, member and enum value in the schema;
- each agent keeps its working files in a scratch folder of its own, which the message that starts it names: parts 3 to 6 shared one, and one agent's files overwrote another's;
- the Dev Dashboard's app scopes are no complete list: shopify.dev's API reference names scopes the dialog doesn't offer, `write_webhooks` among them (part 3 found it; retraction R-12). An app scope can be held or not held, never absent.

Each of your rows says Shopify does not hold its item, while another platform does. You read Shopify again, by a fixed route, and write what Shopify's own sources show. Each of the six outcomes below is an answer, "not held" as much as any other.

## Your rows

`studies/class-model/domain/review/shopify-not-held-part<N>.tsv`, where `<N>` is the part named in the message that starts you. Its rows are the remaining rows where Shopify's cell is `not held` and another platform holds the item, split by the parts they live in, so no two agents write one part file. They are the whole remainder: rows no decision rests on, and an earlier sample's rows, among them. Its shares are reported per part, not pooled with the first part's. Read them in the file's order, and stop when all are done. Where a row's `pointer` column holds a key, a second reader found a Shopify counterpart there: read it, and write the row from it if it holds.

## For each row

1. **Read the row:** its item (`what` and its record), the other platforms' cells and evidence, and its basis and meanings.
2. **Read Shopify by the route, in this order, and stop at the first step that finds the item.** Record each step's result (`found`, `missed` or `not read`) in the run log:
   1. `tree`: the repository's guide, [`studies/class-model/access/reading-guide.md`](../access/reading-guide.md), then the help center's manual under the topic (`method/sh_access.py tree en <URL prefix> --titles`, the prefix as narrow as the topic allows: a whole area runs to hundreds of pages);
   2. `lookup`: `method/sh_access.py lookup`, in the row's words and then in the words Shopify uses on the pages you read.

   The schema is not a search step here. Use [`method/schema_type.py`](../../../method/schema_type.py) to cite a schema item a step found, or a complete list's entry that shows an item absent; either way, log `schema` as `not read`. Before you write "not held", run the lookup in at least three phrasings, in the words Shopify uses on the pages the tree led you to, and give them in the run log's note (the reading line names only the places read). Batch the lookups: one call can run many rows, and `lookup --brief` prints one line a group, its first pointer's key and first quoted line. Read the file at a key before quoting it.
3. **Write Shopify's cell** in the row's part file (`studies/class-model/domain/parts/<part>/<file>.tsv`), as exactly one of:
   - **held as itself:** `<Shopify's own value> | <how held>`;
   - **held another way:** `<Shopify's own value> | <how held> | <how realized>`, one of the four kinds;
   - **held, no kind fits:** `<Shopify's own value> | <how held>`, with no third part. Put Shopify in a `role` group of its own ([`DR-domain.md`](DR-domain.md)), and say in the run log's note what holds it;
   - **absent:** `<the item looked for> | absent from a complete list at its commit`. Cite a Shopify list of [`select/complete-lists.tsv`](../domain/select/complete-lists.tsv), and make the evidence entry's item the list's own entry at the key you cite. Shopify's lists there are the schemas' types (Admin, Storefront, Customer Account, Functions), the webhook topics (the Admin API's enum, the admin's and the CLI's lists), the admin's permission tree and assignable permissions, the plan's feature set and the inventory adjustment reasons. An item none of them could name, such as most rules and settings, can't be shown absent: write it held or not held;
   - **held in another row:** the item Shopify holds for this row is already written in another row ([`DR-domain.md`](DR-domain.md), "One item, one part"). Leave `- | not held`, name that row's id in the run log's note, and give its `kind`: `the same item`, where the two rows may be one, or `a broader item`, where Shopify's one item covers this row and the other, as one permission gates several actions another platform gates one by one. Which of the two rows stand, and how Shopify's cell counts, is decided in review, not here;
   - **not held:** leave `- | not held`, and write the row's line in `studies/class-model/domain/review/not-held-reads-part<N>.tsv`, your part's own. Its `read` column names each file you read, separated by " ; ": a key, or a file's path in observed-sh, written plainly, without the labels a tool prints before it (`source:`, `locator:`). The check fails a place that is a folder, a file of this repository, or not held at all.
4. **Where Shopify now holds the item:**
   - add its evidence entry, `shopify <item> <- <key>`, with the key exactly as [`method/sh_access.py`](../../../method/sh_access.py) or [`method/schema_type.py`](../../../method/schema_type.py) prints it;
   - write the basis again for every holder, each in exactly one group ([`DR-domain.md`](DR-domain.md), "The bases"):
     - `standard` where both name the same external list;
     - `link` where one's item points to the other's;
     - `declared meaning` where each one's own description is quoted and states the same purpose and party. A sentence of Shopify's help center, cited by its lines, is Shopify's own description;
     - otherwise `role`.

     A row with one holder and an empty basis needs one now: Shopify and the other holder;
   - set `meanings` again from all the holders: `same`, `differ` or `conflict`.
5. **Change no other platform's cell,** and don't write a status: the merge computes it. Leave `closes_by` as it is: the coordinator empties it on each row the merge establishes.
6. **Write the row's line in the run log** (below).

## The run log

`studies/class-model/domain/review/shopify-not-held-run<N>.tsv`, for your part `<N>`, with the columns:
- `id`;
- `outcome`: `held as itself`, `held another way`, `held, no kind fits`, `absent`, `not held` or `held in another row`;
- `kind`: the how realized, for `held another way`; `the same item` or `a broader item`, for `held in another row`; else empty;
- `tree`, `schema`, `lookup`: each step's result, `found`, `missed` or `not read` (`schema` always `not read`, and a step after the one that found it `not read`);
- `found_by`: the step that found the counterpart, `tree` or `lookup`, or `other` (say which in `note`), or `none`;
- `shopify_words`: the words Shopify uses for the item, where they differ from the row's;
- `note`: one sentence.

[`method/check_domain.py`](../../../method/check_domain.py) checks each line against its row's cell. It also checks that every row logged `not held` has its reading line, in any part's `not-held-reads*.tsv`, and that a row logged `held in another row` names in its note a row whose Shopify cell is held.

**What the coordinator measures from it:** each step's share of the counterparts found, the share of each outcome, and its cost a row, per part. A second reader, blind to your calls, classifies the kind of every row logged `held another way` or `held, no kind fits`, and of a seeded 10 logged `held as itself` (seed 20261228 plus the part's number), reads a seeded 10 of the rows logged `not held` again, and judges a seeded 10 logged `held in another row` against the row each names. Where it finds a counterpart for 2 or more of those 10, every `not held` row of the part is read again.

## Before you finish

- Run [`python3 -I method/check_domain.py --part studies/class-model/domain/parts/<part>`](../../../method/check_domain.py) for each part you changed, and fix every failure. A `notes.md` sentence that now contradicts a row is a failure: correct the sentence.
- Check that the run log has a line for each of your rows.
- Don't run the merge, and don't commit. The coordinator merges and commits.

## Cost ([`PLAN.md`](../../../PLAN.md#8-when-work-stops-and-comes-to-the-founder), section 8)

At most 70 tool calls. Batch the reads: one call can run the lookups for many rows, and a help page that answers several rows is read once. The message that starts you gives your part's estimate. If you reach 70, stop, and report the rows done and the rows left.

## What you report

The count of each outcome and kind; each step's results; the rows still "not held"; the parts you changed; and anything in this sheet that didn't work.
