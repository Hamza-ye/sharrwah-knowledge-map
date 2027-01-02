# The model's design under the frame: needs, their fit, and the links

**What this is.** Part 3's design ([`STATE.md`](../../../STATE.md), "Resume here"). It becomes section 16 of [`DR-domain-design.md`](DR-domain-design.md), which will point here. **Not in force:** the pilot tests it ([`PL-pilot.md`](PL-pilot.md)), and the domain's tables stay as they are until the one cutover. It stands alone, so an agent needs nothing else to apply it. Rules marked (**R1**) and so on are this work's own, listed for the founder's veto in [`PL-pilot.md`](PL-pilot.md#8-the-rulings-for-the-founders-veto), section 8.

## 1. One cardinality

- **A need is one row of `needs.tsv`.** Each row of the model today (a record, field, state, event, extension point, setting, rule or actor) is a **mechanism**, and is under exactly one need. A need has one or more mechanisms (**R1**).
- **How a need is stated:** "A row naming one platform's mechanism is restated by asking why the mechanism exists … stop at the first statement that names no platform's mechanism and covers every platform's item for it" ([PLAN][P-need]).
- **Two rows state one need** when one statement, unchanged, passes that rule for both. If the statement has to widen to cover the second, they are two needs.
- **A need says what holds once it is met,** for whoever it serves, and not that someone "can decide" or "can set" it: "buyers see an item that has run out, or don't, as the merchant chooses". An ability that is itself the goal is stated as one ("the merchant can know how many units it has"), and a promise no platform can be judged by ("don't miss their chance") is not a need.
- **A need is well stated** when it holds one goal; says who needs it; names no mechanism; and lets a reader say whether a given platform meets it. ISO/IEC/IEEE 29148's own characteristics were not reached ([catalog][C-520]), so these four are ours.
- **An event row** is under the need its change serves, or the need it lets someone meet, and not under a need to be told of it: the change is what the row states, and the message is how an outside system learns of it (**R2**).
- **A row that states no need of the class** gets a row of `needs.tsv` of another `kind`, with its reason: `outside the class`, an operating model the class doesn't have, "neither a gap nor a misfit" ([PLAN][P-outside]); `no need behind it`, such as a vendor's own support arrangement; or `not known`, where the row's sources don't say what it is for, with the question that would settle it. Such a row is never placed under a need because its name resembles another's.
  - It fills `id`, `kind`, `record`, `need` (what its rows are, in a phrase) and `reason`, and nothing else: it has no fit and no status. Each kind is counted apart.

## 2. The tables

All are tab-separated, in one folder. The model's own tables are read where they stand and never copied or edited. *c* marks a column the script computes, and refuses if anyone else wrote it.

| Table | Columns |
| --- | --- |
| `needs.tsv` | `id` (`DN-<hub>-<n>`), `kind` (`need`, `outside the class`, `no need behind it`, `not known`), `record`, `capability`, `need`, `why`, `reason`, `shopify`, `salla`, `zid`, `woocommerce`, `bigcommerce`, `unmet`, `unmet_kind`, `unmet_met_by`, `variability`, `variability_reason`, `alternative_to`, `evidence`, `scope` *c*, `status` *c*, `unmet_status` *c* |
| `rows.tsv` | one line for each row of the model in reach: `id`, `need`, `target`, `move_of` |
| [`moves.tsv`](../pilot/DR-INV-1/tables/moves.tsv) | `event`, `platform`, `from_state`, `to_state`, `basis`, `question` |
| `terms.tsv` | `id`, `context`, `term`, `definition`, `synonyms` (each with its platform), `source` |
| `searches.tsv` | `need`, `route`, `phrasings` (three or more), `read`, `found` |
| [`links.tsv`](../pilot/DR-INV-1/tables/links.tsv) | `child`, `child_version`, `parent`, `parent_version`, `rule`, `standing`, `by`, `date`; the script writes all but the verdicts |
| [`design/capabilities.tsv`](../pilot/DR-INV-1/design/capabilities.tsv) | `capability`, `name` (as an ability), one line for each page to write: the capability being modelled, and each one beneath it in the map that a need names |
| [`design/contexts.tsv`](../pilot/DR-INV-1/design/contexts.tsv), [`design/context_map.tsv`](../pilot/DR-INV-1/design/context_map.tsv), `design/decision-<n>.md` | a context and its records; two contexts, the pattern, the fields that cross; the decision record. What is in [`design/`](../pilot/DR-INV-1/design) is design, so it stays out of the model's folder |

- **`capability`** is one of the record's own `cap_ids`, chosen need by need. `reason` says why.
- **`evidence`** holds only keys no row holds yet, in today's form: `<platform> <item> <- <key>`. Each shows a mechanism that serves this need. A page that only shows the need's kind, or a way that was not taken, is named in words in `variability_reason` or `reason`, and makes no link.
- **`target`** is required on a field of kind relation: the ids of the records it points to, or `none: <the platform's own type>` where no record holds it. A field of another record that points at this one also gets a line, with `need` empty. A row of another record that only names one of these by its id gets none; its link is made all the same (section 7).
- **`basis` and `meanings`** stay on the model's rows: they say on what ground platforms' items were joined.

## 3. The fit

**A platform's cell:** `<layer> | <degree> | <row ids>`. The degree is `full`, `partial`, `none` or `not read`. Buildable and none are always degree `none`. The layer is one of the table's five words as they stand (`extension it names | full | DRF-ORD-532`); the app's own name goes in `reason`. A cell with no layer is `- | not read | -`. That is refused for Shopify; for another platform it is allowed, always shown, and never taken as an absence.

**The layers, tried in this order.** Take the first that meets the need in full. Where none does, take the one that meets most of it, and the degree is partial (**R3**).

| Layer | It holds when | Example |
| --- | --- | --- |
| core | the platform does it for every store as it comes: a record, field, state, screen or automatic behaviour | an order's total (DRF-ORD-1) |
| configuration | it is met once the merchant or staff sets, switches on or builds something in the platform's own admin: a setting, a Flow workflow, custom data, a theme | new orders fulfilled automatically (DRT-ORD-1); old customers deleted by a Flow workflow (DRT-CUS-19) |
| extension it names | an app, the platform's own or a partner's, that the platform's pages name for this need | delivery drivers, by the Local Delivery app (DRF-ORD-532) |
| buildable | none of these, and a named boundary resource (an API, a Function, an app extension) on which someone could write it | *made up:* a loyalty scheme no page names, written against an API |
| none | none of these, and no such resource is found | |

- **An API field or a webhook topic is a window, not a layer.** It shows that the platform holds something, so the layer is that of what holds it. "Buildable" is only for what someone would still have to write.
- **Flow is configuration,** as the plan lists it ([PLAN][P-fit]), though today's rows call it an extension.
- **A plan is not a layer.** A need met only on some paid plans is met, with the plan named in `reason`.
- **Core or configuration, the test:** in a new store where nobody has changed a setting, is the need met when people do the work the need itself is about? If so it is core, though staff fill in a record to do it (a product's photos, a customer's address). If someone must first set, switch on or build something that then holds for what follows, it is configuration. What tells them apart is what the value says, never how the need is worded. A value that states a fact about the thing at hand (a product's weight, a customer's address) is part of the work, and core. A value that tells the platform how to behave from then on (remind buyers of a cart they left, ask them to sign in before they pay) is a setting, and configuration, be it set for one item or for the whole store. A setting's state in a new store decides: on, core; off, configuration. Where the need is to have it either way, the switch itself is what meets it, and that is configuration whatever its first state. Where no page or capture shows that state, `reason` says so and marks the layer as a reading.
- **A value on one thing that could be read as both:** ask what makes it true. What can be checked by looking at the thing itself (units set aside in the store room), and what a record made for the purpose holds (an item's price, the items a discount covers), is core. What is true only because the platform goes on acting by it (a group hidden from buyers, an item no longer counted) is configuration. What staff do to one order or another single transaction (a hold put on it and lifted) is the work itself, and always core. Where a value answers both ways, what a record made for the purpose holds wins, and it is core (which items a place stocks, where a record joins the two).
- **What names an app:** its name on one of the platform's pages, a listing in its app store or a template of its own library, shown doing this; `reason` says which of the three. A category page or a link to a search names a kind of app, and no app.
- **A Flow workflow is configuration** where each of its steps is shown on the platform's pages and none needs code or a partner's app; the condition of a template may be changed for it, by any field and comparison the platform's pages list. Where no one page shows the whole, `reason` marks the fit as a reading. A step that needs a partner's app makes it an extension, and one that only a request to an API could do makes it buildable.
- **A theme the platform itself makes** is the platform's own: its code, read in a capture, shows what a merchant gets by choosing that theme. `reason` names the theme, and says so where the platform's other themes lack it. Where the capture gives only a test theme's name, `reason` says that, and the step from it to the platform's theme is a reading.
- **Where two layers meet a need only together,** it is still one need if it holds one goal. The cell names the first layer at which the whole is met; where the whole is met at none, the layer that meets most of it, and `unmet` is what all of them together leave.
- **Where the need is that something doesn't happen,** the evidence is the complete list that would hold it, with its key; an absence without its list is no evidence.
- **A point where an app could step in is "buildable" at the platform that has it too,** since someone would still have to write the app. So that platform is not among those that meet the unmet part. Where one has such a point and Shopify has none, `reason` says so.
- **The rows a cell names** are those that show it: a row outside the need where that row already holds the key, and `-` where only the need's own `evidence` shows it, which is for Shopify's cell alone: another platform's cell with no row named is `not read`.
- **Evidence:** core, configuration and extension each need a key where the platform's own page, or a capture, shows that mechanism serving *this* need.
- **Another platform's cell** is read from the rows under the need, with no new search. A row elsewhere in the model that holds the platform's item and answers the need may be named, also where every row under the need says `not held`; but nobody has to look for one, so `not read` says only that the rows under the need don't answer it:
  - `not held` in every one of them gives `not read`, since nobody has searched for it;
  - `none | none` only where every row under the need says `absent from a complete list`; where some say that and the rest `not held`, it is `not read`. An absent event or extension point shows only that the platform sends no such message or has no such hook, so rows of those two kinds alone never give `none`: the cell is `not read`;
  - where its rows were joined by role alone (`basis`), the cell ends ` | by role`.

**What is unmet.** A partial, buildable or none fit states it in `unmet`, with `unmet_kind`: `part`, or `region` where the platform meets the need only in some countries, with the platform's own list of them and its key (**R4**). Where both are missing, `unmet` states both, and `unmet_kind` is the one that leaves out more merchants. `unmet_met_by` names each other platform that meets the unmet part, or some of it and which, with the rows that show it. A platform whose cell is `full` is always among them. Where the unmet part is a region and a full platform's rows name no country, its entry ends ` | part: countries not stated`, and a last entry `left:` names the countries: nothing shows that it meets them.

**Before a fit is partial, buildable or none,** its line in `searches.tsv` shows the route: "the repository's guides, then the help center's tree under the topic, then the lookup in Shopify's words as well as the need's, in three phrasings or more" ([PLAN][P-route]). What the lookup is known to miss is printed beside every such fit: asked in the model's words, it found the item in the first 10 results for 2 of 20 held-out rows; in Shopify's words, 16 of the 18 misses came in the first 20, an upper bound ([design, section 15][dd-why]).

**The status, computed.** The first that applies:
1. `unread`: Shopify's fit is partial, buildable or none, and has no line in `searches.tsv`.
2. `fitted`: Shopify's degree is full, in core, configuration or an extension it names.
3. `fitted in part`: Shopify's degree is partial, in one of those three. The unmet part has its own `unmet_status`.
4. Otherwise (buildable or none), Shopify does not meet the need, and the status is the unmet part's (**R5**).

The unmet part is a `misfit` where `unmet_met_by` names a platform; else `unread` where any other platform's cell is anything but `none`, since nobody has shown that it lacks this part; else a `candidate gap`, which becomes a product gap only "after a second reader's search in Shopify's words as well as the need's" ([PLAN][P-out]). Where the platforms named leave some of it unmet, `unmet_status` is `misfit in part`, and what is left is one of the document's questions. No rule counts platforms.

## 4. Scope and variability

- **`scope`** is `general` if any row under the need is, else every market the rows name, in alphabetical order, joined by commas.
- **Variability** says who needs it, never how platforms meet it. Two platforms meeting one need in two ways is a question for architecture (section 6), "a variant only with a market cause, a named rule or a market's practice that a source shows" ([PLAN][P-vote]). Tried in this order (**R6**):
  1. **optional, by market:** the scope is a market, or a source shows a market's rule or practice behind the need;
  2. **alternative:** a source shows that one store can't have it together with another need, which `alternative_to` names;
  3. **optional, by the merchant:** a source shows stores of the class running without it, because it is switched, bought or left unset;
  4. **common:** every store of the class needs it, and the reason says what it could not do without it. Where no source shows that, or any of the three above, it is still `common`, the reason begins `Not shown:`, and the report counts such needs apart.
- The reason cites a row. A reason that counts or lists platforms is refused.

## 5. States and moves

- **[`moves.tsv`](../pilot/DR-INV-1/tables/moves.tsv) has one line for each move an event reports, by platform.** An event that reports two directions has two lines. An end is a state's id, `before creation`, `after deletion`, or `not stated`, which carries its `question`.
  - **An end names the model's state** where the event's own words say that state is reached or left, even where that platform stores no such value.
  - **An event that says something *becomes* a state,** and not from which, starts from the other states that the same platform's own words name and that exclude it, their ids joined by commas. Where its words name none, the start is `not stated`. A start found this way is a reading: its `basis` is `by rule`, any other move's is `stated`, and the reviewer checks it (**R15**). *Made up:* on a platform whose words name only open, pending and closed tickets, 'a ticket becomes closed' starts from open and from pending.
  - `not stated` is only for an end the words leave open; where they leave both open, the line stands with its question, since something moves and the words don't say what. **A move is complete when both ends are named,** and the complete ones are counted.
- **An event that creates or removes the record** is a move of it, from `before creation` or to `after deletion`, whatever value it also changes.
- **An event that moves no state has no line,** and its line in `rows.tsv` says `none: <reason>` in `move_of`.
- **A state row that is itself a move** ("open → closed") names in `move_of` the event that reports it, or `no event`. It is not drawn as a state.

## 6. Terms, contexts, questions

- **A need marks each domain term in braces,** `{order}`. Each term has one entry, whose definition quotes a source. The readers word the needs without braces; the modeller adds them with the terms, and changes no word. A mechanism's name is not made a term by its braces.
- **Two records share a context while every term they share has one definition.** A boundary falls where one word needs two ([catalog][C-158]). A record placed only because a relation reaches it has no terms yet, so the test is applied to the words of its own rows, and the result is marked as a reading. "No boundary found" is a result, and is reported. The test is the same for every pair: a word parts two records where both say it of the same thing and mean two things by it. Said of two different things (an active product, an active place) it is two terms, and parts nothing. Two records that share no term are placed by a reading, with its reason.
- **A relation that crosses contexts** is typed by one of the catalog's patterns ([catalog][C-162]).
- **Every row whose meanings differ or conflict raises one question,** and so does each `not stated`, each `none:` target and each unread cell. The questions close the document they concern.

## 7. Links

- **Every link a view shows is a row of [`links.tsv`](../pilot/DR-INV-1/tables/links.tsv),** and the views read links from nowhere else. The rules, a closed list, child first:

| Rule | Child rests on parent | Rule | Child rests on parent |
| --- | --- | --- | --- |
| `of` | row, on its record | `moves` | event, on a state it names |
| `evidence` | row, on a key | `uses` | need, on a term |
| `serves` | need, on a row under it | `defined by` | term, on its source's key |
| `fit` | need, on a key of Shopify's | `placed in` | record, on its context |
| `capability` | need, on its capability | `crosses` | map line, on a field |
| `target` | field, on the record it points to | `affects` | decision, on a need or row |
| `names` | any row of the model, whatever its record, on a record or row its text names by id, where either of the two is in reach | | |

- **`names` goes further than `rows.tsv`:** a row in reach rests on every row and record its text names, in reach or not. A row elsewhere that names one in reach rests on it, is in reach for this rule alone, and so on from that row; it has no other link. Ids in an `evidence` cell name nothing.
- **A version** is the sha256 of the item's written columns, without the computed ones and without the keys it rests on (its `evidence` cell; the key in a term's `source`): an item's version is what it states, and each key it rests on has a link of its own. A row's version covers its `target` and `move_of` in `rows.tsv` too, and an event's its lines in [`moves.tsv`](../pilot/DR-INV-1/tables/moves.tsv): they are part of what it states. A decision's version is the sha256 of its file. A key's version is the sha256 it carries, or that of the value it resolves to; the key itself is named in a link by its repository, path and locator, `--in` included, without the commit and the sha256. So a source read again at a new commit of the same path is the same parent, changed. **A source captured again at another path is another parent:** its link is new, and not yet reviewed, where a changed one keeps the reader who last judged it.
- **Standing.** A new link is `suspect`, and so is one whose parent has changed since its verdict; no other link is ([catalog][C-346]). A link with no verdict yet has an empty `by`, and is shown as not yet reviewed, apart from one that changed. Only a reader who wrote neither end sets `valid` or `invalid` ([PLAN][P-suspect]).
- **When the child changed,** whether or not its parent did, the link is new again: its verdict was given on other words, so it is dropped and `by` emptied, and the link is shown as not yet reviewed. It is not one of the links the change marks: those are the links whose parent alone changed, which keep their `by`.
- **A link that is gone,** since its child or its parent went, or the child no longer names the parent, marks nothing by itself. `compute` lists each one with the reader who last judged it, and its child is read again.
- **A mark travels only as far as contents change.** A changed key makes its row's link suspect. If the reader finds the row still right, it stops there. If the row is corrected, the row's own children become suspect, and so on to the decision.
- **Each rule's standing** is printed: it holds, or its violations are listed ([catalog][C-42]).
- **What a change reaches** (the impact set) is every item reached from parent to child, printed with its paths.
- **What a decision reaches** starts from its need and the rows under it, and follows children to the end. A relation field also reaches the record it points to, since changing a relation changes both ends; a record met only that way is counted and not entered, so none of its rows follow.
  - **A record is reached** when it, or a row of it, is in the set. The need's own record always is.
  - **A capability is reached** when a need in the set names it.
- **Decisions are ranked by the records reached, then the capabilities, then the needs, never by rows,** since rows show how deeply an area was read (**R7**). A tie is reported, with the lower id first.
  - **The ranking says what to look at first, not what costs most to change:** a record is reached through a relation field, so a need under which such a field stands rises for the way its row was typed. The decision written first is the one, among the highest, whose delay loses something that can't be got back later, and its file says what that is.

## 8. The scripts and the views

Two scripts, beside today's and importing their cell, key and quote functions (**R8**). Both take `--dir <folder>` and `--model <the model's folder>`, exit 0 when all is well, 1 on a problem and 2 on wrong usage (`check` has a fourth, section 10), and print one line a problem: `<file> <id>: <check>: <what is wrong>`.

| Command | What it does |
| --- | --- |
| `needs_model.py compute` | writes the computed columns and refreshes [`links.tsv`](../pilot/DR-INV-1/tables/links.tsv), keeping each verdict whose two versions are unchanged; where the parent alone changed, the link is `suspect` and keeps its `by`; where the child changed, it is new again (section 7) |
| `needs_model.py check`, with `--only <checks>` for some of them | the M checks of section 9, each with a last line `<check> tested <n>: pass`, `fail` or `not tested` |
| `needs_model.py suspects <file>` | L2: for each item the file says is changed, takes a shadow copy, sets every link in it `valid`, changes that one item, and compares the links marked with those the file expects. The file's columns are `changed`, `child`, `parent`, `rule` |
| `needs_model.py verdict <child> <parent> <rule> <valid or invalid> --by <who>` | records a reader's verdict; refused, with nothing written, where either end has changed since `compute` |
| `needs_model.py impact <id>`, `rank` | what a change reaches; the candidate decisions, ranked, with their paths |
| `needs_model.py blind <file>`, with `--also <folder>` for a second folder of needs | the second reader's file, both folders in one order drawn by a seed: each need, its `why`, its rows' names, and Shopify's items with their keys as the model's rows hold them; never a key the first reader added, a layer, a degree, a status, a search, or how a cell says it is realized |
| `needs_model.py kappa <the second reader's file>`, with `--also <folder>` | the two readers' layers as a table; Cohen's kappa with its 95% interval and the number of needs; and the agreement in each folder apart |
| `needs_views.py write`, `verify` | writes the views; fails if any differs from what the tables give |

| View | What it shows, and from what |
| --- | --- |
| `views/capability-<id>.md`, one for each line of [`design/capabilities.tsv`](../pilot/DR-INV-1/design/capabilities.tsv) | the name, as an ability; its place in the map; **People** (actor rows), **Processes** (states and moves), **Information** (the record and its relations); its needs with their fit; the record's needs under other capabilities, listed apart; the other records that serve it and aren't restated yet: those whose `cap_ids` hold it, and those whose rows a fit of its needs names. A heading the rows under its needs leave empty says so, and names those records; its closing question then asks which of those records' rows are this capability's, and asks whether the model has a hole only where no other record serves it |
| [`views/requirements.md`](../pilot/DR-INV-1/views/requirements.md) | one entry a need: statement, parent capability, origin, fit, variability; under StRS's content headings ([catalog][C-242]), each of the rest kept as "not in this extract" |
| [`views/domain.md`](../pilot/DR-INV-1/views/domain.md) | the entity diagram, each relation with what its `shape` says beside it, since the diagram has no sign for a number that isn't stated; the state diagram, the moves, and the needs by variability, which is FODA's features model kept as a table |
| [`views/dictionary.md`](../pilot/DR-INV-1/views/dictionary.md) | the terms, their synonyms by platform, their sources |
| [`views/context-map.md`](../pilot/DR-INV-1/views/context-map.md) | the contexts, the crossings and their patterns |
| [`views/fit.md`](../pilot/DR-INV-1/views/fit.md) | **What Shopify meets.** First the number of needs at each layer and degree. Then every need, those met least first: by degree (none, partial, full), then by layer (`none`, `buildable`, `extension it names`, `configuration`, `core`), then by id. For each: its id and statement; the layer and degree, and the rows that meet it, by name; what is unmet and which platform meets that; **the rows under it that Shopify doesn't hold, by name, each with the platforms that hold it**; how Shopify was searched, from `searches.tsv`: the route, the phrasings, what was read, what was found, or that no search is recorded; and whether a reviewer has judged the fit: all its `fit` links valid, some not judged, or one invalid |
| [`views/check-again.md`](../pilot/DR-INV-1/views/check-again.md) | **What to check again where a row proves wrong.** It begins with the rule: start at the source, then the row, then what rests on the row, nearest first; where something is found still right, nothing beyond it on that path needs a look. Then one entry for each row of the record that serves a need, and for the record: its sources; then, numbered by their distance from it, the needs, rows and terms that rest on it by [`links.tsv`](../pilot/DR-INV-1/tables/links.tsv), each with the link that leads there in words; for a need, that its fit at Shopify is checked with it, or that the fit doesn't name the row; then, for each decision, either the shortest path by which it is reached or that it isn't reached. It lists two steps, and counts what lies further with the command that lists it (`impact <id>`) |
| [`views/key.md`](../pilot/DR-INV-1/views/key.md) | **How to read these pages:** each page with the question it answers; each id's prefix and what it stands for, as the model's tables name it; the layers, the degrees, the statuses and the kinds of variability, one line each in plain words, from sections 2 to 4; each mark the views use and what a reader should do on meeting it; that `R` and the other letters are the pilot's readers |

**A source says what it shows.** Wherever a view gives a row's platforms, each platform stands once, with its items, and how the model holds them: stated; `absent from its complete list`, with the list as the source of the absence; or `not held`. The key of an absence never stands as a source of the thing. Where the row's `meanings` is `differ` or `conflict`, or it has `delivery_terms`, the view says so beside it, in the model's words.

**A row's name** is given in full, with its bracketed note, where the row itself is described; in a table, a diagram or a list it stands without the note. **A mark stands wherever the thing it marks is shown,** on every page.

Each view links [`key.md`](../pilot/DR-INV-1/views/key.md) in its first lines. Each view begins by saying it is generated, gives each source as a permalink at its commit, marks what rests on a link that changed since its verdict, says once how many of its links are not yet reviewed, and ends with its known issues as questions. Diagrams are Mermaid text, each parsed by the `mermaid` package, version 13.0.0.

## 9. The checks

**M** is a script's check, **R** a reader's who wrote none of it. **A check with nothing to test is "not tested", never a pass** (**R9**).

| Check | Product | Clause applied | M | R |
| --- | --- | --- | --- | --- |
| C1 | the capability page | BIZBOK's capability and map ([catalog][C-273], [L274][C-274]) | generated from ids; its parent is in the map, or the map holds it as a top one | its name states an ability |
| C2 | its three headings | TOGAF chapter 10, headings only ([catalog][C-266]) | each filled from ids, or a known issue | for a known issue: nothing in the model fills it |
| N1 | the requirements | 29148's StRS ([catalog][C-242]) | every row of the record is under exactly one row of `needs.tsv`, and those of each kind are counted; each need has one entry, with its capability, its origin at a commit and its fit | each row of the three other kinds is right; for `not known`, the row's sources do leave it open |
| N2 | the needs' wording | "well-formed" ([catalog][C-253]), by section 1's four points | no platform's name, and no name from the need's evidence written as code (joined words, underscores, dots) | the four points; one step less would name a mechanism; no braced term is one |
| N3 | the fit | section 3 | layers and degrees from the lists; a Shopify key at a commit for any layer but buildable or none; status recomputed; where there is an unmet part, every platform in `unmet_met_by` has a cell that meets something, and every one whose cell is `full` is there | each Shopify key shows the mechanism serving this need; each other platform's cell that decides a status is right |
| N4 | the searches | section 3 | each partial, buildable or none has its line, with three phrasings | none |
| N5 | variability | FODA ([catalog][C-191]) | a kind from the list; its reason cites a row and counts no platform; a market's need is never common | the source shows that kind |
| D1 | entities, states, moves | FODA's domain models ([catalog][C-188]) | every relation names its target or is a known issue; every event has a move or a reason; every end is a state, an outside end, or `not stated` with its question; at least one move is complete, else "not tested" | each `none:`, each "moves nothing", each `not stated`, and each end the event's words, or the rule for *becomes*, are said to give |
| D2 | the dictionary | FODA, with sources ([catalog][C-197]) | each braced term resolves to one entry; its quote is at its source; every row whose meanings differ has its question | each definition says no more than its source, or says which part is ours |
| D3 | the context map | DDD ([catalog][C-162]) | each record is in one context; each relation that crosses is typed, and how many do is reported: none is a result | the boundary passes section 6's test; the pattern's words fit |
| L1 | the links | 42010's correspondences ([catalog][C-28]) | both versions stored; each rule's standing printed; no view shows an unrecorded link | verdicts on every `fit`, `target` and `affects` link, every key behind another platform's deciding cell, and a seeded 20 of the rest |
| L2 | suspect links, and the chain | child links only ([catalog][C-346]); "re-propagated through this chain" ([catalog][C-321]) | the command `suspects`: in a copy whose links all start `valid`, the links marked are exactly the expected ones | writes the file of expected links, before running it |
| I1 | what a change reaches | impact sets ([catalog][C-352]) | the set is computed, with paths, and equals the reader's list (section 10) | lists the record's dependents in the model's tables before seeing the set: none missing, and none in the set without a path the reader accepts. The needs, map lines and decisions in the set are in no table of the model, so they are accepted after |
| A1 | one decision, proposed | MADR 4.0.0 ([catalog][C-118]); what it affects ([catalog][C-40]) | sections in order; a listed status; evidence for each option; every affected id resolves | the options are real alternatives; each source says what it is cited for; no option breaks a need the decision serves without saying so; what would be lost by waiting is shown; each candidate left out was left out rightly |
| V1 | all documents | ADR-0001's conventions | every view of section 8 rebuilds byte for byte; every diagram parses; every citation resolves at its commit; each document ends in its questions | none |

## 10. The forms

Settled on 28 December 2026, after the test author found where the sections above are silent, and on 29 December in sections 3 and 4, after the first reader's ten rows (the core test, extension points, a cell's rows, countries not stated, `Not shown:`); and later that day after the review, in sections 1 to 3 and 5 to 9 (values that could be read as both, what names an app, workflows, two layers together, absences, other platforms' cells; `names`, versions, links that are gone, and what the ranking is for). **The folder** (`--dir`) holds [`tables/`](../pilot/DR-INV-1/tables), [`design/`](../pilot/DR-INV-1/design), [`views/`](../pilot/DR-INV-1/views) and `review/`. **The model** (`--model`) is the folder of the domain's tables; the capability map is [`merged/capabilities.tsv`](../merged/capabilities.tsv) beside it.

**Everywhere:** ids in one cell are joined by `, `; any other values by ` ;; `. `--only` takes check names joined by `,`. `check` exits 0 where every check asked for passes, 1 where one fails, and 3 where none fails and at least one is `not tested`; its last line names those. So a caller can accept a check that has nothing to test on this record, by name, and never by default.

| Where | Form |
| --- | --- |
| `needs.tsv` `unmet_met_by` | `<platform>: <row ids>`, with ` \| part: <which>` where it meets only some of the unmet part; platforms joined by ` ;; `. Where something is left that none of them meets, a last entry `left: <what>`. One platform alone with a `part` must have a `left`. `unmet_status` is `misfit in part` where there is a `left` beside a platform, `misfit` where there is a platform and no `left` |
| `needs.tsv` `scope` | as the model writes it: `general`, or `market:AE,SA` |
| `searches.tsv` `phrasings` | joined by ` ;; ` |
| `terms.tsv` | `id` `DT-<n>`. `definition` holds at least one quote between double quotation marks, found at its source; the words around it are ours. `source` is `<platform> <item> <- <key>`, or `<source> <- <key>` where it is no platform's. `synonyms` are `<platform>: <word>`. A term has one entry in each context: a braced term resolves to the entry of its need's record's context |
| [`design/capabilities.tsv`](../pilot/DR-INV-1/design/capabilities.tsv) | `capability`, `name` |
| [`design/contexts.tsv`](../pilot/DR-INV-1/design/contexts.tsv) | `context` (its id, `CTX-<n>`), `name`, `records` (ids), `basis` (`tested`, or `reading` for a record placed by section 6's reading), `reason` |
| [`design/context_map.tsv`](../pilot/DR-INV-1/design/context_map.tsv) | `id` (`CX-<n>`), `context_a`, `context_b`, `pattern`, `fields` (ids of the fields that cross), `reason`. Where the pattern has a direction, `context_a` is the upstream one. `pattern` is one of the nine: Open-host Service, Conformist, Anticorruption Layer, Shared Kernel, Partnership, Customer/Supplier Development, Published Language, Separate Ways, Big Ball of Mud |
| [`design/left_out.tsv`](../pilot/DR-INV-1/design/left_out.tsv) | `need`, `reason`: the candidates the modeller leaves out |
| `design/decision-<n>.md` | its id is `decision-<n>`. Front matter: `status` (`proposed`, `rejected`, `accepted`, `deprecated`, or `superseded by decision-<n>`), `date`, `decision-makers`, and `affects`, a list of ids. The sections stand in MADR's order; Context and Problem Statement, Considered Options, Decision Outcome, and Pros and Cons of the Options must be there, the last because each option's evidence stands in it: at least one id of the model, or a key, for each option |
| [`fit-reader2.tsv`](../pilot/DR-INV-1/review/fit-reader2.tsv) | `need`, `layer`, `degree`, `unmet`, `evidence` |
| [`review/dependents.tsv`](../pilot/DR-INV-1/review/dependents.tsv) | `record`, `item`, `path`, `listed`: `before`, by a reader who had not seen the set, or `after`, an item the reader found in the set and accepts, with its path. `path` is ids joined by ` > `, from the record to the item; it is for a reader, and no script checks it |
| [`review/suspects.tsv`](../pilot/DR-INV-1/review/suspects.tsv) | the columns of section 8; a change that should mark nothing has one line, with `child`, `parent` and `rule` empty |

**The links.**
- `fit` links go to the Shopify keys of the rows Shopify's cell names, and to Shopify's keys in the need's own `evidence`.
- `move_of` makes a `names` link.
- A line of `needs.tsv` of another kind than `need` has no link, and its rows no `serves` link.

**The commands.**
- **`compute`** ends with one line for each link that is gone, `gone: <child> <rule> <parent>`, followed by `, last judged by <who>` where a reader had, and a count; it still exits 0.
- **`kappa`** compares the two readers' layers. The 95% interval is kappa ± 1.96 × √(p(1 − p) / (n(1 − e)²)), p the agreement observed and e the agreement expected by chance (Cohen 1960). Every number has two decimals. Where every call of both readers is one layer, it prints `not tested`. Where the second reader's file lacks a need or has one more, it names them and exits 1.
- **`rank`:** a candidate is a need under which a row's `meanings` is `differ` or `conflict`, or that Shopify doesn't meet in full, unless [`design/left_out.tsv`](../pilot/DR-INV-1/design/left_out.tsv) names it. A need whose fit is not `full` and has no line in `searches.tsv` is no candidate on that ground, since its search isn't done: such needs are named on a last line, `not searched: <ids>`, also where they are ranked on the other ground or left out. One line a candidate, best first: the need, then the records, capabilities and needs reached, tab-separated, then its paths, indented. Candidates equal on all three are followed by a line `tie: <ids>`.
- **`check`:** L2 runs `suspects` on [`review/suspects.tsv`](../pilot/DR-INV-1/review/suspects.tsv), and is `not tested` where that file is absent. I1 compares what the record reaches with [`review/dependents.tsv`](../pilot/DR-INV-1/review/dependents.tsv), the record's own rows left out of both and counted: it fails where a listed item is not reached, and where a reached item is not listed. It prints how many items were `listed` `after`, and is `not tested` where the file is absent or empty. V1 is `not tested` where [`views/`](../pilot/DR-INV-1/views) is absent, and fails where a view of section 8 is missing from it.

**The sample.** [`sample/`](../pilot/DR-INV-1/sample), beside [`tables/`](../pilot/DR-INV-1/tables), holds `needs.tsv`, `rows.tsv` and `searches.tsv` for rows of other records, restated only to test how the layers are read. `compute`, `check`, `blind` and `kappa` take it with `--also <folder>`. Its needs have an empty `capability`; their computed columns are written; N2 to N5 apply to them, and nothing else does: they make no link and no view.

**What else the script refuses,** as D already states it: under **N1**, a `capability` that is not one of the record's `cap_ids` (an empty one is allowed only in the sample), and a line of another kind with more than its five columns filled; under **N3**, another platform's cell that breaks section 3's three rules for it, a key in `evidence` that a row of the model already holds, one platform alone with a `part` and no `left`, and a `left` with no platform beside it. A quality row (`qualities.tsv`) is not a mechanism here: N1 prints how many the record has and leaves them out.

**A source's address,** in a view: a file of a repository, at its key's commit and line; a key of the WooCommerce release, the same file and line in WooCommerce's public repository at its tag, `https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/<path>`, also where a copy is held here: the tag never moves, so a view rebuilds the same. Every release key the model holds has one.

**Mermaid.** The scripts look for the package in the folder the environment variable `MERMAID_DIR` names, `/home/user/tools/mermaid-13.0.0` where it is unset (`npm install mermaid@13.0.0 jsdom` makes it), and parse with [`method/mermaid_parse.mjs`](../../../method/mermaid_parse.mjs). Without the package V1 fails.

[P-need]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/PLAN.md?plain=1#L20
[P-fit]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/PLAN.md?plain=1#L21
[P-out]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/PLAN.md?plain=1#L25
[P-route]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/PLAN.md?plain=1#L26
[P-vote]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/PLAN.md?plain=1#L28
[P-outside]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/PLAN.md?plain=1#L27
[P-suspect]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/PLAN.md?plain=1#L99
[C-28]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L28
[C-40]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L40
[C-42]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L42
[C-118]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L118
[C-158]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L158
[C-162]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L162
[C-188]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L188
[C-191]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L191
[C-197]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L197
[C-242]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L242
[C-253]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L253
[C-266]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L266
[C-273]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L273
[C-274]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L274
[C-321]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L321
[C-346]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L346
[C-352]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L352
[C-520]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/standards-catalog.md?plain=1#L520
[dd-why]: https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/briefs/DR-domain-design.md?plain=1#L308
