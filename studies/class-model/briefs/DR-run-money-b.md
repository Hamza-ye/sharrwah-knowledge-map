# Run sheet: money, the added pass (`money`, statements by rule (b′))

**Not a current instruction (27 December).** This brief was written before the frame now under change (`STATE.md`, "Resume here", item 0). Read it as a record; a step that runs it again first reviews it under the new frame.


Read with `DR-domain.md`, which this sheet completes, and with `DR-run-money.md`, whose records, parts, ownership and questions stand. Money's rows were read, reviewed independently and corrected (`review/money.tsv`, `review/money-corrections.tsv`). That run read Salla's and Zid's statements only, plus the few of the other three platforms' that named an identifier. This pass reads the rest: BigCommerce's and WooCommerce's statements, and Shopify's concern-map statements, on money's capabilities.

## Parts and records

| Part | Records | Statements to read |
| --- | --- | --- |
| `PAY-b` | DR-PAY-1 to DR-PAY-5, as in `DR-run-money.md` | `select/money-PAY-statements.tsv`, the rows whose `selected_by` is `all platforms (b')` |
| `OMX-b` | DR-ORD-1, DR-STO-1 and DR-MKS-1 (money-bearing parts only, as in `DR-run-money.md`, part `OMM`); DR-EXT-1 to DR-EXT-3 | `select/money-OMM-statements.tsv` and `select/money-EXT-statements.tsv`, the rows whose `selected_by` is `all platforms (b')` |

## What this pass does

- **For each statement you read, decide whether it states something a money row holds, or something no row holds.**
  - If a row holds it, fill that platform's cell from the statement, cited by its `cite_key`. Then revise the row's `basis` and `meanings` to include the new holder, under the brief's rules.
  - If no row holds it and it belongs to your records, add a row. Ids continue after the highest id the hub already has.
  - If it belongs to another record, or to no record of this run, leave it. Name it in `notes.md` only if an answer needs it.
- **Another run's cells stand.** Change a cell another run wrote only where your evidence shows it wrong: the same platform's own statement says otherwise. Say so in `notes.md` with both keys. Where a platform's statements and its schema or answers disagree, write `meanings` `conflict` (the brief's "A platform that contradicts itself").
- **The note on the selection.** Each record's `notes.md` says its BigCommerce and WooCommerce cells reflect the selection, not the platform. Rewrite it to say what this pass read and found, per platform, with counts.
- **The answers.** Revise each answer in `notes.md` where your rows change it, naming the platforms behind each claim.
- **Statements you can't cite.** A statement with no `cite_key` has a `cite_note` saying why. It isn't cited. If it matters to an answer, name it in `notes.md` by its key.

Read your part's extract only where a statement needs it to place an item: `python3 -I method/domain_extract.py --show money --part-name <PAY|OMM|EXT>`. The extracts were read in the first run.

## Measures

| Part | (b′) statements | Estimate |
| --- | --- | --- |
| `PAY-b` | 1,343: BigCommerce 204, WooCommerce 512, Shopify 627 | about 15 to 25 million tokens |
| `OMX-b` | 614: OMM 269 (BigCommerce 30, WooCommerce 101, Shopify 138) and EXT 345 (BigCommerce 105, WooCommerce 150, Shopify 90) | about 10 to 18 million tokens |

The coordinator counts each run with `method/count_tokens.py`.
