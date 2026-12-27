# Run sheet: the rest of the event and extension contract (`ext`)

**Not a current instruction (27 December).** This brief was written before the frame now under change (`STATE.md`, "Resume here", item 0). Read it as a record; a step that runs it again first reviews it under the new frame.


Read with `DR-domain.md`, which this sheet completes. Selection: `select/ext.tsv`, `select/ext-parts.tsv`. The records are the coordinator's.

## Parts and records

| Part | Records |
| --- | --- |
| `EXT-B` | DR-EXT-4 the webhook subscription and its delivery (a grouping: each platform's records under it stay apart, joined only on a basis); DR-EXT-5 the app installation and its authorization. DR-EXT-3 holds money's app scopes and the staff permissions on money (DRA-EXT-11 to DRA-EXT-18), already corrected after review: point to them, rewrite none |

## Who owns an item that touches two parts or hubs

- Each record's own events are in that record's `events.tsv`. EXT-B states how subscription and delivery work, not every topic.
- The scopes reader returns app scopes and staff permissions together. App scopes and an app's authority are DR-EXT-5's: this part writes them. Staff permissions are STO's.
- This part writes, in DR-EXT-5, how scopes are requested, granted, changed and revoked, and an actor row for each app scope that gates an action on a record of this round, its `action` naming that record by id (`DR-domain.md`, "A permission or a scope"). Money's app-scope rows in DR-EXT-3 stay where they are.

- **The references' place on one axis** (`references.tsv`; design, section 3): in DR-EXT-5's folder, each platform's extension locus (where third parties extend it: apps through the platform's API and events, plugins inside the merchant's own installation, or other). The axes are a lens, never a ranking: write each platform's place as its evidence states it, cited like any row, or "not stated".

## What your rows should let a reader answer

1. How does an app or another party subscribe to events, and how are deliveries made: format, signing, retries, ordering, how deliveries are identified, as the records state them? Otherwise "not stated".
2. How is an app installed and authorized? What authority does it get, who grants it, and which events tell it of changes, as the records state them? Otherwise "not stated".
3. What authorization do the records show apart from an installed app, such as API keys or private apps?

By part:
- `EXT-B`: questions all.

## Measures

| Part | Records | Extract rows | Statements (by identifier / regional witness / all platforms (b'); without a cite key) | Estimate |
| --- | --- | --- | --- | --- |
| `EXT-B` | 2 | 2,329 | 833 (49 / 578 / 206; 18) | about 22 million tokens (15 to 28) |

- The counts are from `method/domain_extract.py --show` and `select/<selection>-<part>-statements.tsv` at the commit that carries this table.
- The estimate is *an assumption*, from money's measured parts (`STATE.md`): about 10 million tokens a part, plus about 10 thousand a statement and 1.5 thousand an extract row.
- The coordinator counts each run with `method/count_tokens.py`. A first measured part past its range's top comes to the founder before the rest runs (`PLAN.md`, section 8).
- A statement without a cite key is not cited: if it matters, its key is named in `notes.md`.
