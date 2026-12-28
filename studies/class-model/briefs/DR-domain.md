# Brief: the domain's records (Stage 4A)

**What this is.** A brief for one agent, working one part of a run sheet (or two, where a run sheet says one agent reads two selections: then each part's folders are written under its own sheet, and the final message reports each part). Read only this brief and the files it names: nothing in the plan, the reports or the founder's files steers your reading. You state how the commerce platform class handles the records your run sheet names, from what the five reference platforms hold: Shopify, Salla, Zid, WooCommerce and BigCommerce. You state the class's *how*: its records, fields, states, events, extension points, settings, rules, qualities and actors. You don't design anything, and you don't say what any platform, or anyone, should do. **An answer says what the records state, and stops there. "Not stated" is an answer.**

## Your run sheet

The message that starts you names your **run sheet**, `studies/class-model/briefs/DR-run-<selection>.md`, and your **part**. The run sheet fixes, set by the coordinator so that parts don't overlap:
- your part's records;
- who owns an item that touches two parts;
- the questions your rows should let a reader answer.

Each record has its own folder, `studies/class-model/domain/parts/<record id>/`.
- Write only into your part's record folders. Where a record already holds rows from an earlier run, add to it: never rewrite or renumber another run's rows.
- If you find a thing that needs a record of its own, propose it in `notes.md` instead of creating it.
- **What a record is.** A thing at least one platform stores with its own identity: an object or resource with an id in its API, or a table or schema of its own. The run sheet names any record that is a grouping instead: under a grouping, each platform's records stay apart, joined only on a basis. Everything else is a field, state, rule or actor of a record.
- **Record names are the coordinator's labels,** some of them one platform's type names. Name the class's items from what the platforms declare in common, and give each platform's own name in its cell.
- **`cap_ids`.** A record's `cap_ids` in its [`records.tsv`](../domain/records.tsv) are the capabilities of your part, from `select/<selection>-parts.tsv`, that the record serves. This is your reading: list it in `notes.md`.

**Ids.**
- Item ids run per hub across all its records: `DRF-ORD-1`, `DRF-ORD-2` and so on for all the ORD records' fields.
- The same goes for `DRS-` (states), `DRE-` (events), `DRX-` (extension points), `DRT-` (settings), `DRR-` (rules), `DRA-` (actors) and `DRQ-` (qualities).
- Continue after the highest id the hub already has, unless your run sheet gives your part its own range: then use that range.
- Each row's `record` column names its record.

**Across records.**
- A field that points to a record of another hub is a field of kind relation, naming the target by the platform's own type.
- A record's own events go in its own [`events.tsv`](../domain/events.tsv).
- Settings that only one record has go in its own [`settings.tsv`](../domain/settings.tsv). Settings of the store at large are `CFG`'s.
- **A permission or a scope.** Staff permissions are STO's, and app scopes are EXT-B's: theirs are the only extracts that hold the platforms' permission and scope lists. STO writes, in DR-STO-4, how permissions are grouped, granted and limited, and an actor row for each staff permission that gates an action on a record of this round, its `action` naming that record by id (`DR-ORD-1`) or, where no record holds the thing, by the platform's own name. EXT-B does the same for app scopes, in DR-EXT-5. The other permissions stay at their keys, counted. Other parts write no permission rows: where a "who may" question needs one, answer from your own evidence (an operation's scope, a statement), name the permission by its platform's key, and say its row is STO's or EXT-B's. Where nothing you hold states who may, the answer is "not stated".
- A thing that no record of your run holds (a tax, a gift card; a channel or a discount, outside the CHN and MKT runs) is named by its platform's own type in a relation field. If it seems to need a record, propose it in `notes.md`.
- **One item, one part.** Never write the same platform item in two parts or two records. Where your extract holds an item that your run sheet gives to another record, or that an earlier run already wrote, leave it, and name it in `notes.md` if it matters. An earlier run's rows are in `studies/class-model/domain/*.tsv` and in your records' folders: before writing an item, search them for its key and its name. The merge refuses the same platform key written twice in fields, states, events, extension points, settings or actors; the same item under another key (a `POST` against a `GET`) passes, so avoiding it is yours.

## What you read, in this order

1. **Your identifiers:** `studies/class-model/domain/select/<selection>.tsv`, the rows whose `part` is yours.
2. **Your extract rows:** run [`python3 -I method/domain_extract.py --show <selection> --part-name <your part>`](../../../method/domain_extract.py). Each row holds an item's type, its description, its surface and its key.
   - An answer's extract row shows the first value seen, as an example. Where its path runs through an array (`[]`), read the answer at its key, every element, before naming what it holds: one array's elements may be different things (wallets by type, statuses by slug).
3. **Relation targets:** `studies/class-model/domain/extract/skeleton/<platform>.tsv`, for the targets of your records' relations, one hop away.
4. **Your statements:** `studies/class-model/domain/select/<selection>-<your part>-statements.tsv`. These are the model's own statements on your part's capabilities. Its `selected_by` column says which rule selected each: `identifier` rows name one of your identifiers; `regional witness` rows are every Salla and Zid statement on your capabilities; `all platforms (b')` rows are the other platforms' statements on your capabilities (the founder's go of 13 December). Where a platform's statements were not selected, its cells say what its extract rows hold, not what its statements might. They carry the rules, actors and states the schemas don't. Cite a statement by its `cite_key` column. Where the column holds several keys joined by ` ;; `, cite only the one whose value holds your phrase. The evidence item is a phrase of the statement, quoted word for word. Read every statement that states a rule, a condition, a state or an actor whole, not by its opening; only a list entry with no text beyond its name (a navigation entry, a feature flag's name) may be read by its label. A statement with no `cite_key` (its `cite_note` says why) isn't cited: if it matters, name it in `notes.md`. `<selection>-<your part>-misses.tsv` counts what wasn't selected.
5. **Where something is held:** [`studies/class-model/domain/matrix.tsv`](../domain/matrix.tsv), only when an extract row isn't enough.
   - **Before writing `not held`,** search your part's extract and the platform's skeleton (`extract/skeleton/<platform>.tsv`) for the item under any name: a type your selection didn't name can still hold it. Say in `notes.md` where you looked.
6. **A source itself:** only through a row's key, when you need its full text. [`python3 -I method/domain_keys.py`](../../../method/domain_keys.py) explains how a key is read, in its docstring.

Evidence repositories are read-only. Run Python with `python3 -I`.

## What you write

In each of your record folders, the files of [`studies/class-model/domain/parts/_template/`](../domain/parts/_template), and a `notes.md`. Write the rows as you go, so a stopped run keeps what it did.
- **Columns and values.** [`parts/_template/EXAMPLE.md`](../domain/parts/_template/EXAMPLE.md) gives one correct row per file, every closed column's literal values, the evidence form, and the rule that a cited item appears word for word in its platform's cell.
- **Left empty in this run:** `vp_id`, `binding_time` and `settled_when`.

**The design's rules you apply** ([`studies/class-model/briefs/DR-domain-design.md`](DR-domain-design.md#3-what-a-row-holds), sections 3, 4 and 15, quoted):
- **Cells.** "one cell per platform: `<the platform's own value> | <how held>`, or `<the platform's own value> | <how held> | <how realized>` where the platform realizes the item another way than as the item itself". How held is one of:
  - stated in a complete list;
  - stated on a page;
  - seen in an instance;
  - observed in a delivery or a run;
  - absent from a complete list at its commit;
  - not held"
- **Absence.** A cell may say "absent from a complete list at its commit" only by citing one of the lists in [`studies/class-model/domain/select/complete-lists.tsv`](../domain/select/complete-lists.tsv) that doesn't name the item. "Absence from an answer is not absence from the platform."
  - A list is complete only within its `bound`: `platform`; `surface: <what>`, that surface only; `per file`, the one file your key cites; `one store` or `one persona`, which never supports absence. Cite for absence only a list whose `ruling` is the coordinator's.
  - Search the list for the item under any name the platform uses. An item held under another name is held.
- **How realized** (section 15). Where a platform holds the item another way than as the item itself, its cell's third part is one of:
  - "`elsewhere in its model`: another record, or another kind of item (a field for a state, a record for a setting), of the platform's own model holds it, whoever writes it, apps included. A document, or an app that only renders or reads a stored record, is held where the record is";
  - "`computed`: no stored item holds it: the platform calculates it from other items when needed";
  - "`an extension it names`: an app or extension does what the platform's own model doesn't hold, and the platform's own pages name that app or extension for this item, its own (such as Flow) or a partner's. That an app could do it is not enough";
  - "`outside the platform`: a service outside the platform, named on its pages, that it hands the item to".

  "Held as itself: an item of the same kind (a field for a field, a state for a state) on the record that corresponds, whatever its name: names are labels, and Shopify's differed from the row's in 23 of the 27 rows found in the migration's first part (R-14). A narrower or different scope of the same item is a difference of meaning, not a realization."

  The value names where, from what, or which. "A page that states the item with no field is how it is held ("stated on a page"), and a different limit, value or trigger of the same item is a difference of meaning." If no kind fits, write the cell held with no third part, put that holder in a `role` group of its own so it can't count toward established, and say so in `notes.md`: the coordinator adds the case to the list.
- **Before a cell reads "not held"** (step 6a). Read the evidence repository's own guides and organization for the topic first, then search for the item in the platform's own words as well as the domain's. "A miss of a search in the domain's words is not an absence." The routes (section 15, quoted):
  - "Shopify: [`studies/class-model/access/reading-guide.md`](../access/reading-guide.md), the help center's manual tree (`method/sh_access.py tree`), the schema type the topic names ([`method/schema_type.py`](../../../method/schema_type.py)), and `method/sh_access.py lookup`";
  - "Salla: observed-sa's [`README.md`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/README.md) and [`docs/READING.md`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/docs/READING.md), then its Merchant API reference (`docs-operations`)";
  - "Zid and BigCommerce: other-product-class's guides, and this repository's held runs";
  - "WooCommerce: the release's REST controllers and source, through [`method/held_index.py`](../../../method/held_index.py) and [`method/corpus_search.py`](../../../method/corpus_search.py)".

  For each cell you leave "not held", write a line in [`studies/class-model/domain/review/not-held-reads.tsv`](../domain/review/not-held-reads.tsv), with the columns `id`, `platform` and `read`: the places you read, each a path or a key, separated by " ; ". [`method/check_domain.py`](../../../method/check_domain.py) checks that each line's cell is "not held" and names a place.
- **Where fields come from.** "A record's fields come from its platform's admin or merchant API reference." The theme engine, App Functions, the storefront, an instance or a delivery are evidence "for an event, or for a view of the record".
- **The bases,** a closed list:
  - "`standard`: both platforms name the same external list, such as ISO 4217";
  - "`link`: one platform's item points to the other's";
  - "`declared meaning`: both platforms' own descriptions are quoted in the row, at their commits";
  - "`role`: the same place in a flow, with no declared meaning. A reading."

  Only the first three can make a row established.
  - **The basis names its platforms, one group per basis:** `declared meaning: shopify, salla; role: zid`. Each holder is named in exactly one group.
  - **Under change (27 December):** a need's place in the model is not to wait on platforms agreeing ([`STATE.md`](../../../STATE.md), "Resume here", item 0). No new step builds on this rule; it stands only until the change lands.
  - **Established** needs one group of standard, link or declared meaning that names two or more holders. "A holder realized through `an extension it names` or `outside the platform` keeps its cell but isn't counted toward established".
  - **Under `declared meaning`,** each platform in the group needs its own description: its extract row's or its source's, or, for a statement, the cited item itself, a phrase of the statement quoted word for word by its `cite_key`, or a sentence of the platform's own page, cited by its lines, that holds the item word for word (the design, section 3: "both platforms' own descriptions are quoted in the row").
  - **A holder seen only in an instance or a delivery** has no description. It goes in a group of its own (`standard`, `link` or `role`).
  - **Never join two platforms' items because their names look alike** (this brief's own rule).
- **Meanings.** Wherever two or more platforms hold an item, write `meanings` (`same`, `differ` or `conflict`) and a basis. Both are your reading, reviewed. With fewer than two holders, leave `meanings` empty, with one exception below.
- **A platform that contradicts itself.** Where one platform's own sources state different values for one item, cite every one of them in its cell and in the evidence, and say so in the row's text and in `notes.md`. Write `meanings` `conflict`, even if it is the row's only holder. Never cite one value and leave the other.
- **Naming the class's items.** "They are named from what the platforms declare in common. A platform is matched to an item on declared meaning, never on a name alone." An existing item's name stays, unless you find it misleads: then say so in `notes.md`, and the coordinator renames it, keeping its id.
- **The grain.** "the fields of kind relation, money or state, and any value field a rule, state, event or actor row names. The rest stay in [`extract/`](../domain/extract) with their keys, counted." Give that count in `notes.md`.
- **What the records rarely state.** Write a state only where an enum, a field or a statement names it. Write a move (`from → to`) only where a record or a statement states that move: an enum's order is not a sequence. Write `fired_by`, an actor or an authority only as a source states it; otherwise leave `fired_by` empty and write the authority as `not stated`. A relation's cardinality, an owner, a reason, or how a match is made is written only as a source states it. An answer that needs any of these, where none is stated, says "not stated" for that platform.
- **Qualities.** Commitments, bounds, attestations, and how data is kept, as stated on your records, go in `qualities.tsv`. [`rules.tsv`](../domain/rules.tsv) keeps only the class's own rules and bounds.
- **Don't pair records by name.** A platform's record that a different party receives isn't the same record as one the merchant receives. Salla's settlement to a dropshipping partner is one example; Shopify's payout to the merchant is another. Keep each in its own place, and say in `notes.md` where they differ.
  - Join only items of the same kind (a record with a record, a field with a field, a permission with a permission) whose own descriptions state the same purpose and the same party. A balance that a platform states is for its own services is not a balance of the merchant's sales. A permission that gates an action is not the field that records who took it.
- **Nothing from outside the platforms.** No row's text and no `notes.md` names Sharrwah's choices or anything decided for it: Yemen, the founder, a decision by number, the plan's gates, or the subject ids. You state what the platforms hold, and nothing else. The check enforces it.
- **Status.** You don't write it. The merge computes it from your cells, basis and meanings. Where something isn't held enough to say, write `closes_by` as `capture` or `law`. Leave `closes_by` empty on a row that is established.
- **Counts of "class items Shopify alone holds"** in existing `notes.md` files come from a naming rule removed on 27 December (section 15). Don't extend them or rely on them.

## What your rows should let a reader answer

Your run sheet lists the questions. They are the coordinator's. Answer each in the `notes.md` of the record it concerns, in a few lines, pointing only to row ids. Name the platforms behind each claim, and don't state of the class what only some platforms hold. Where a platform's cells are `not held` because none of its statements was selected, say that, not that the platform holds nothing. "Open" names only rows whose status is open. Otherwise, write "not answered by these rows".

## Before you finish

- Run [`python3 -I method/check_domain.py --part studies/class-model/domain/parts/<record id>`](../../../method/check_domain.py) for each of your records, and fix every failure.
- In each record's `notes.md`, list:
  - the identifiers you used;
  - the count of extract rows left at their keys;
  - every reading you made (each `role` basis, each `meanings`, each record's root types), so the review can check them;
  - any record you propose.
- Commit nothing. The coordinator merges and commits.

**Your final message:** your rows per record and file; the questions answered and those left open; and anything the selection, the extracts, the statements or the check got wrong.
