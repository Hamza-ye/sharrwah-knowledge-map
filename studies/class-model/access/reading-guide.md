# Reading observed-sh: a guide in parts

**What this is:** how to read the Shopify evidence repository observed-sh, at commit [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6) ([`b22c71ed1065dea228b12ab9a43aa02d9eabaae6`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6)), in short parts by question, so a brief carries only the part it needs. Each part restates observed-sh's own guides ([`README.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/README.md); [`docs/READING.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/docs/READING.md), the sections each part names; [`AGENTS.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/AGENTS.md) rule 12) and says where to read them whole. Where this guide and those files differ, the files hold. A statement those files do not make is marked as a reading. Written for [`studies/class-model/briefs/DR-access.md`](../briefs/DR-access.md), section 2.5, and corrected after the layer's inspection ([`studies/class-model/inspection-access.md`](../inspection-access.md), IA-9; [`studies/class-model/briefs/DR-access-fix.md`](../briefs/DR-access-fix.md)).

| Part | Question | Words |
| --- | --- | --- |
| 1 | Finding an item | 599 |
| 2 | Citing it | 336 |
| 3 | Reading a status word | 316 |
| 4 | Telling a newer capture | 488 |
| 5 | Whose words a field holds | 287 |

The counts are of each part's own text, from its heading to the next, by `wc -w`.

## 1. Finding an item

- **What is held:** [`index/structures.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structures.tsv), one row per structure folder, its columns listed in README's Layout table: structure, label, extractor, runs, capture time, target, title, shape, counts, contract version, and whether it is the default. What is not held, and why: [`docs/GAPS.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/docs/GAPS.md). README's "By question" table names, for each kind of question, the files that answer it, and READING's "One fact, several forms" gives each kind's command that lists every instance. A reading: neither file names a search of observed-sh's own.
- **The access layer** ([`method/sh_access.py`](../../../method/sh_access.py), run from this repository with `python3 -I`):
  - `lookup "<question>"` returns, ranked, at most ten groups (`--top`, up to 50) of at most three pointers, each a key, its origin and up to three quoted lines; a page's forms are one group. It prints the question's words it dropped, each with its reason. It searches the question's own words only. What its bounds leave out stays reachable: each group names the files holding matching items its pointers leave out, the last line counts the matching items, and `--all FILE` writes every match, ranked.
  - Places of a structure holding the same value byte for byte (a row's `at` aside) are one pointer: a default folder's, else the latest capture's. Each other place is a line of `same-value-places.tsv`, at the lines the pointer names.
  - An older capture's item is its own pointer, marked with its registry default (part 4).
  - `tree en [/en/manual/<area>]` walks the Help Center's manual trees ([`help-manual-tree-en.tsv`](help-manual-tree-en.tsv)), each node with its key and its Markdown file. Each of the three menus the pages state (the manual, partners, affiliates) is held apart, in its own order; the order of the three menus is the capture's, not Shopify's.
  - The extract, `extract/<structure>.jsonl`, holds every item verbatim with its key and origin; [`extract-files.tsv`](extract-files.tsv) says how each file was read; [`shopify-excluded.tsv`](shopify-excluded.tsv), what was left out and why.
- **One fact, several forms** (READING). Most facts are held as Shopify's bytes as a run received them, as a view of them, and as tables of ours. Read the most complete form for the question:
  - a published page: both its forms where both are held, the Markdown (`help-center/.../md/<path>.md`) and the HTML (the page's loader data in `routes-en.jsonl`; Arabic only as HTML);
  - an API's types and fields: the schema version's latest capture, its default;
  - a GraphQL call: `raw/runs/<run>/answers.jsonl` with `answers/`;
  - a step of a run: `actions.jsonl`, then `steps/NNN.text.txt` for what the page showed;
  - a route and its conditions: the router build the page loaded ([`index/router-builds.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/router-builds.tsv)).
- **Names that look alike** (READING). Read these apart:
  - staff permissions have four names (the Admin API's `StaffMemberPermission`, the permission tree's ids, the organization roles' handles, the router's `organizationPermissions`); Shopify pairs two only where one artifact states both;
  - the permission tree has two `SETTINGS` entries, shown by the organization's billing option;
  - a store's plan has a name and a display name: a development store reads `basic` with `Basic App Development`, not the paid Basic plan;
  - a role-permission row names the permission, not its role;
  - the Payments Apps, customer account, partner and Functions schemas come from the @shopify/dev-mcp package, not from shopify.dev's introspection.
- **Before writing "not held":** search the question's words and Shopify's likely words (`lookup`, then `method/corpus_search.py shopify <terms>`), walk the manual tree under the topic, and read the schema type the topic names ([`method/schema_type.py`](../../../method/schema_type.py)). The lookup ranks by words: a miss there is not an absence. For step 6 of the domain's migration, from its part 2, its run sheet's measured route holds instead ([`studies/class-model/briefs/DR-run-shopify-not-held-2.md`](../briefs/DR-run-shopify-not-held-2.md)).

## 2. Citing it

- **A citation names** (READING, "How to cite"):
  - a path;
  - a locator, by the kind of file:
    - a view row: its `at`, and a place inside the row with `--in` and a JSON pointer (one field of a GraphQL type without the whole type);
    - a JSON file that is no view's: a JSON pointer; a JSON Lines file that is no view's: a pointer whose first segment is the line, from 0;
    - a text file (a Markdown page, a step's `text.txt`, a TSV table): `L<n>` or `L<n>-L<m>`, lines counted as `sed` counts them;
  - the sha256 of the cited value: a JSON value written compactly, or the cited lines joined by newlines.
- **A line number is not enough for JSON.** A GraphQL type is one line (up to 726 KB), a router route one line: cite the row's `at` and `--in`.
- **This repository's form** ([`method/domain_keys.py`](../../../method/domain_keys.py)): `observed-sh@<commit>:<path> <locator> [--in <pointer>] sha256:<hex>`, a space in a locator written `%20`. Every key the extract and the lookup give is in it, pinned at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6). `domain_keys.check_key()` reads a key back by structure (a type and its member, a page's lines); `sh_access.py fidelity` reads every extracted key back.
- **observed-sh's own check:** `capture/check.py --cite <commit> <path> <locator> [<sha256>] [--in <pointer>]` exits 0 when the citation holds, 1 when it does not, 2 when a measurement was skipped (the value is held but not verified against its source). It needs observed-sh's setup (README, "Getting it"). A `later` line says where HEAD holds the value now: information, not a failure, since a citation stays true of its commit.
- **Quote the source, never a snippet:** the lookup's quoted lines are verbatim, but a line over 300 characters is cut (marked `…`); quote from the file at the key. [`corpus_search.py`](../../../method/corpus_search.py)'s snippets are folded and never quoted.
- **A row's `at`** is the capture's (where the row was read), not Shopify's words; whose words the row's other fields are, its contract says (part 5).

## 3. Reading a status word

A status is a rule's output (READING, "Status words"): its rule is in its builder's docstring, and its column's origin in the table's sidecar is `rule`.

- **A run's status:** running, complete, stopped, failed (with the step and reason), or ended without status (killed outright). Runs before step 3.4 have theirs in [`index/run-statuses.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/run-statuses.tsv); [`index/runs.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/runs.tsv)'s `complete` covers every run.
- **A fetched address** ([`index/attempts.jsonl`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/attempts.jsonl)): the class of Shopify's latest answer: ok, redirect, not-found, soft-404, type-mismatch, client-error, challenge, server-error; no-response only when none came; removed where observed-sh's own policy took the answer out. An address never fetched has no row.
- **The ledger** ([`index/ledger/`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/ledger)), its statuses per denominator, each defined in [`capture/ledger.py`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/capture/ledger.py):
  - sitemap: captured (Shopify's latest answer holds the page), attempted-<class>, removed, not-attempted;
  - nav:<structure>: captured, attempted-<class>, removed, listed (no fetch run asked for the destination);
  - admin-route and admin-visit-other: visited (the admin rendered the route's own page for that store and user, not a refusal), refused, no-page, gated, visited-not-rendered, visit-failed, requested-other-route, unjudged, needs-instance, computed-path, splat, no-path, not-attempted;
  - admin-mutation: observed, stopped-at-confirm, visited-not-fired, unjudged, not-attempted;
  - admin-control: stopped-at-confirm, exercised, listed;
  - webhook-topic: delivered, triggered (only by the CLI's trigger, to its simulated store), subscribed, refused, not-attempted;
  - webhook-topic-cli: delivered, triggered, not-attempted;
  - webhook-received-other: no-topic, topic-not-stated, topic-stated-twice.
- **unjudged** means the capture the judgement must be made against is not known, not held or not complete; its cause is in `build_miss` (part 4).
- **The inventory** ([`index/inventory/`](https://github.com/Hamza-ye/observed-sh/tree/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/inventory)): view (a structure reads the item), gaps (GAPS names it), table, or not looked at. A status says what reads the item, not what it is worth.
- **Verified:** an output that rebuilds byte for byte from tracked files and passes the acceptance tests written by another session.
- **A reading: none of these words is Shopify's.** A platform's own state (an order's `displayFulfillmentStatus`) is read in its schema or answers, not in the ledger.

## 4. Telling a newer capture

- **Defaults** (READING, "Where files live"). Among the folders of one structure that capture the same thing (the same target, the same label once a trailing date is set aside, the same request, fetched without a session), the default is the latest capture whose runs all completed, or the latest capture where none did. The older folders stay, pinned to their capture. Any other folder is its own default. The admin's router is one structure whatever its build: its default is the build first loaded latest ([`index/router-builds.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/router-builds.tsv)).
- **The registry says it:** [`index/structures.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structures.tsv)'s `default` is `yes`, or `no: <newer folder>`. At [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6), 17 of 649 folders name a newer one: the Admin API's `2026-10` and `unstable` schemas, the Storefront API's `unstable`, the changelog feed, and 13 router folders.
- **The check** (`sh_access.py newer`, [`DR-domain-design.md`](../briefs/DR-domain-design.md#6-traceability), section 6): for each folder a domain row cites, it reads `default`; for every key citing a superseded folder, it reads the cited item at the key's own commit and finds it in the newer folder at [`b22c71ed10`](https://github.com/Hamza-ye/observed-sh/commit/b22c71ed1065dea228b12ab9a43aa02d9eabaae6) by what Shopify states about it: a schema type's name, then its member's name; a route's id (else its path); a view row's own name or id. Never by position. Each key gets one outcome: same, moved (the same value at another place), changed (with what differs), not there, or unjudged (with its cause), and the newer folder's key. It feeds the keys to [`method/domain_impact.py`](../../../method/domain_impact.py). Its last run is [`newer-captures.tsv`](newer-captures.tsv); `newer --key KEY` judges one key.
- **The lookup** gives an older capture's item as its own pointer, marked "an older capture" with its registry default; nothing pairs it with another item. Where a default folder and an older capture hold the same value, the default folder's place is the pointer and the older one is listed in `same-value-places.tsv` with its default.
- **A judgement stays with the capture it was made against** ([`AGENTS.md`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/AGENTS.md), rule 12). A judgement is a value a table reads from a run's evidence together with a capture of something Shopify states (a page's routes and status, a call's kind, a delivery's topic). Each is made only against the capture the evidence names: a page's router build by its import map, a delivery's API version's schema captured nearest before it. Where that capture is unknown or not held, the judgement is `unjudged`, with its cause. So a later capture changes no earlier judgement. Each table states its kind in its sidecar (`judged_by`): evidence (its rows change only with the capture they name) or current (it joins evidence to the current state and may change with it).
- **A reading, for this work:** a citation stays true of its commit and folder. A newer capture changes what Shopify states now, not what was cited: re-read the newer folder's key where the check says changed, not there or unjudged, and route the dependent decisions through the impact check.

## 5. Whose words a field holds

- **Views and tables** (README; READING, "Structures", "Contracts"). A view row is what its `at` points to in the source, as the source states it: whitespace, markup and escapes as written. `source.*` files are Shopify's bytes. A file `view.renderings` names is the extractor's reading (a PDF's text as a tool lays it out), not Shopify's bytes. A file `view.rows` does not name holds the capture's own records. Structure ids, labels and the catalog's shapes are observed-sh's finding aids, not Shopify's terms.
- **Contracts:** each view states, in its `meta.json` `contract`, what it must hold (`units`), from which source, in what order, its keys, and each field's `origin`: platform (as Shopify states it, at a place in the source), capture (the capture's own record), rule (computed by a stated rule), agent (observed-sh's wording). A table states the same in its sidecar, `<table>.meta.json`. [`index/structures.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structures.tsv) shows each folder's contract version, or `deferred`, which never passes as verified.
- **Notes are the capture's words:** [`index/run-notes.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/run-notes.tsv) and [`index/structure-notes.tsv`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/index/structure-notes.tsv) are observed-sh's notes, not Shopify's.
- **In the extract:** each item's `origin` says whose words its value holds, in those four words, as observed-sh states it for the file: a view's contract, a table's sidecar, READING's rule for a capture's records and renderings, [capture/fidelity.py](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/capture/fidelity.py) for the verbatim copies and meta.json's title and caption. A mixed row reads "platform; capture: run". [`extract.meta.json`](extract.meta.json) gives the rule for each form, and the lookup prints the origin with every pointer. `trail` holds the names and headings that lead to an item: the file's words, placed by the tool, for finding.
- **Credentials:** the evidence holds the capture's tokens, cookies and keys as captured. Read and cite them like any other value.
