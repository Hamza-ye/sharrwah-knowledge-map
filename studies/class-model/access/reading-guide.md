# Reading observed-sh: a guide in parts

**What this is:** how to read the Shopify evidence repository observed-sh, at commit `b22c71ed10` (`b22c71ed1065dea228b12ab9a43aa02d9eabaae6`), in short parts by question, so a brief carries only the part it needs. Each part restates observed-sh's own guides (`README.md`; `docs/READING.md`, the sections each part names; `AGENTS.md` rule 12) and says where to read them whole. Where this guide and those files differ, the files hold. Written for `studies/class-model/briefs/DR-access.md`, section 2.5.

| Part | Question | Words |
| --- | --- | --- |
| 1 | Finding an item | 456 |
| 2 | Citing it | 337 |
| 3 | Reading a status word | 290 |
| 4 | Telling a newer capture | 395 |
| 5 | Whose words a field holds | 235 |

The counts are of each part's own text, from its heading to the next, by `wc -w`.

## 1. Finding an item

- **What is held:** `index/structures.tsv`, one row per structure folder: its structure, label, extractor, runs, capture time, target, shape, counts, contract and `default` (README, "Starting points"). What is not held, and why: `docs/GAPS.md`. observed-sh offers no search of its own: README's "By question" table names, for each kind of question, the files that answer it, and READING's "One fact, several forms" gives each kind's command that lists every instance.
- **The access layer** (`method/sh_access.py`, run from this repository with `python3 -I`):
  - `lookup "<question>"` returns, ranked, at most ten groups of pointers (a key and up to three quoted lines each), a page's forms together. It finds and fences nothing: every pointer names a file you can open whole. It widens a question's words only from the domain's records' own pairings with Shopify's cells, and prints which.
  - `tree en [/en/manual/<area>]` walks the Help Center's manual in Shopify's own order (each page's menu, `help-manual-tree-en.tsv`), each node with its key and its Markdown file.
  - The extract, `extract/<structure>.jsonl`, holds every item verbatim with its key; `extract-files.tsv` says how each file was read; `shopify-excluded.tsv`, what was left out and why.
- **One fact, several forms** (READING). Most facts are held as Shopify's bytes as a run received them, as a view of them, and as tables of ours. Read the most complete form for the question:
  - a published page: both its forms where both are held, the Markdown (`help-center/.../md/<path>.md`) and the HTML (the page's loader data in `routes-en.jsonl`; Arabic only as HTML);
  - an API's types and fields: the schema version's latest capture, its default;
  - a GraphQL call: `raw/runs/<run>/answers.jsonl` with `answers/`;
  - a step of a run: `actions.jsonl`, then `steps/NNN.text.txt` for what the page showed;
  - a route and its conditions: the router build the page loaded (`index/router-builds.tsv`).
- **Names that look alike** (READING). Read these apart:
  - staff permissions have four names (the Admin API's `StaffMemberPermission`, the permission tree's ids, the organization roles' handles, the router's `organizationPermissions`); Shopify pairs two only where one artifact states both;
  - the permission tree has two `SETTINGS` entries, shown by the organization's billing option;
  - a store's plan has a name and a display name: a development store reads `basic` with `Basic App Development`, not the paid Basic plan;
  - a role-permission row names the permission, not its role;
  - the Payments Apps, customer account, partner and Functions schemas come from the @shopify/dev-mcp package, not from shopify.dev's introspection.
- **Before writing "not held":** search the question's words and Shopify's likely words (`lookup`, then `method/corpus_search.py shopify <terms>`), walk the manual tree under the topic, and read the schema type the topic names (`method/schema_type.py`). The lookup ranks by words: a miss there is not an absence.

## 2. Citing it

- **A citation names** (READING, "How to cite"):
  - a path;
  - a locator, by the kind of file:
    - a view row: its `at`, and a place inside the row with `--in` and a JSON pointer (one field of a GraphQL type without the whole type);
    - a JSON file that is no view's: a JSON pointer; a JSON Lines file that is no view's: a pointer whose first segment is the line, from 0;
    - a text file (a Markdown page, a step's `text.txt`, a TSV table): `L<n>` or `L<n>-L<m>`, lines counted as `sed` counts them;
  - the sha256 of the cited value: a JSON value written compactly, or the cited lines joined by newlines.
- **A line number is not enough for JSON.** A GraphQL type is one line (up to 726 KB), a router route one line: cite the row's `at` and `--in`.
- **This repository's form** (`method/domain_keys.py`): `observed-sh@<commit>:<path> <locator> [--in <pointer>] sha256:<hex>`, a space in a locator written `%20`. Every key the extract and the lookup give is in it, pinned at `b22c71ed10`. `domain_keys.check_key()` reads a key back by structure (a type and its member, a page's lines); `sh_access.py fidelity` reads every extracted key back.
- **observed-sh's own check:** `capture/check.py --cite <commit> <path> <locator> [<sha256>] [--in <pointer>]` exits 0 when the citation holds, 1 when it does not, 2 when a measurement was skipped (the value is held but not verified against its source). It needs observed-sh's setup (README, "Getting it"). A `later` line says where HEAD holds the value now: information, not a failure, since a citation stays true of its commit.
- **Quote the source, never a snippet:** the lookup's quoted lines are verbatim, but a line over 300 characters is cut (marked `…`); quote from the file at the key. `corpus_search.py`'s snippets are folded and never quoted.
- **A row's `at`** is the capture's (where the row was read), not Shopify's words; the row's other fields are Shopify's unless its contract says otherwise (part 5).

## 3. Reading a status word

A status is a rule's output (READING, "Status words"): its rule is in its builder's docstring, and its column's origin in the table's sidecar is `rule`.

- **A run's status:** running, complete, stopped, failed (with the step and reason), or ended without status (killed outright). Runs before step 3.4 have theirs in `index/run-statuses.tsv`; `index/runs.tsv`'s `complete` covers every run.
- **A fetched address** (`index/attempts.jsonl`): the class of Shopify's latest answer: ok, redirect, not-found, soft-404, type-mismatch, client-error, challenge, server-error; no-response only when none came; removed where observed-sh's own policy took the answer out. An address never fetched has no row.
- **The ledger** (`index/ledger/`), each status defined in `capture/ledger.py`:
  - sitemap and navigation: captured (Shopify's latest answer holds the page), attempted-<class>, removed, not-attempted or listed;
  - admin-route: visited (the admin rendered the route's own page for that store and user, not a refusal), refused, no-page, gated, visited-not-rendered, visit-failed, requested-other-route, unjudged, needs-instance, computed-path, splat, no-path, not-attempted;
  - admin-mutation: observed, stopped-at-confirm, visited-not-fired, unjudged, not-attempted;
  - webhook-topic: delivered, triggered (only by the CLI's trigger, to its simulated store), subscribed, refused, not-attempted.
- **unjudged** means the capture the judgement must be made against is not known, not held or not complete; its cause is in `build_miss` (part 4).
- **The inventory** (`index/inventory/`): view (a structure reads the item), gaps (GAPS names it), table, or not looked at. A status says what reads the item, not what it is worth.
- **Verified:** an output that rebuilds byte for byte from tracked files and passes the acceptance tests written by another session.
- **Not a status of Shopify's:** none of these words is Shopify's. A platform's own state (an order's `displayFulfillmentStatus`) is read in its schema or answers, never from the ledger.

## 4. Telling a newer capture

- **Defaults** (READING, "Where files live"). Among the folders of one structure that capture the same thing (the same target, the same label once a trailing date is set aside, the same request, fetched without a session), the default is the latest capture whose runs all completed. The older folders stay, pinned to their capture. Any other folder is its own default. The admin's router is one structure whatever its build: its default is the build first loaded latest (`index/router-builds.tsv`).
- **The registry says it:** `index/structures.tsv`'s `default` is `yes`, or `no: <newer folder>`. At `b22c71ed10`, 17 of 649 folders name a newer one: the Admin API's `2026-10` and `unstable` schemas, the Storefront API's `unstable`, the changelog feed, and 13 router folders.
- **The check** (`sh_access.py newer`, `DR-domain-design.md`, section 6): for each folder a domain row cites, it reads `default`, lists every row citing a superseded folder with its key and what the newer folder holds at the same place (the same value, changed, not there), and feeds the keys to `method/domain_impact.py`. Its last run is `newer-captures.tsv`.
- **The lookup** shows a default folder's item first, and beside it the older capture's key at the same place, marked the same or changed; where several folders hold the same words, the latest capture's is shown and the others are listed.
- **A judgement stays with the capture it was made against** (`AGENTS.md`, rule 12). A judgement is a value a table reads from a run's evidence together with a capture of something Shopify states (a page's routes and status, a call's kind, a delivery's topic). Each is made only against the capture the evidence names: a page's router build by its import map, a delivery's API version's schema captured nearest before it. Where that capture is unknown or not held, the judgement is `unjudged`, with its cause. So a later capture changes no earlier judgement. Each table states its kind in its sidecar (`judged_by`): evidence (its rows change only with the capture they name) or current (it joins evidence to the current state and may change with it).
- **For this work:** a citation stays true of its commit and folder. A newer capture changes what Shopify states now, not what was cited: re-read the newer folder where the check says changed, and route the dependent decisions through the impact check.

## 5. Whose words a field holds

- **Views and tables** (README; READING, "Structures", "Contracts"). A view row is what its `at` points to in the source, as the source states it: whitespace, markup and escapes as written. `source.*` files are Shopify's bytes. A file `view.renderings` names is the extractor's reading (a PDF's text as a tool lays it out), not Shopify's bytes. Structure ids, labels and the catalog's shapes are observed-sh's finding aids, not Shopify's terms.
- **Contracts:** each view states, in its `meta.json` `contract`, what it must hold (`units`), from which source, in what order, its keys, and each field's `origin`: platform (as Shopify states it, at a place in the source), capture (the capture's own record), rule (computed by a stated rule), agent (observed-sh's wording). A table states the same in its sidecar, `<table>.meta.json`. `index/structures.tsv` shows each folder's contract version, or `deferred`, which never passes as verified.
- **Notes are the capture's words:** `index/run-notes.tsv` and `index/structure-notes.tsv` are observed-sh's notes, not Shopify's.
- **In the extract:** `value` is Shopify's bytes as the file holds them (a view row keeps its `at`, the capture's); every other field is the tool's, each stated in `extract.meta.json`. `trail` holds the names and headings that lead to an item: Shopify's words, placed by the tool, for finding.
- **Credentials:** the evidence holds the capture's tokens, cookies and keys as captured. Read and cite them like any other value.
