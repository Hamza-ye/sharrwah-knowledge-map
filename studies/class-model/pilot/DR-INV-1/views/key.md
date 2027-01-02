# How to read these pages

This document is generated from the model's tables. A change is made in the tables, never here: the next build writes it again.

This page is [the key](key.md) to the others.

Of the 0 links it shows, 0 are not yet reviewed.

## In short

- The model lists **needs**: what must hold for a merchant or a buyer, whatever the platform.
- Under each need stand its **rows**: what the platforms have for it, one thing a row, each with its sources.
- The **fit** says how far a platform meets the need, and by what. Shopify is always compared first.
- A **link** says that one item rests on another: a row on its source, a need on its row, a decision on a need. A reviewer judges a link `valid` or `invalid`; that is its verdict.
- If you have only a few minutes, read [What Shopify meets](fit.md).

## Which page answers which question

| Page | The question it answers |
| --- | --- |
| [What Shopify meets](fit.md) | What does Shopify meet, by what, and what is missing? |
| [What to check again where a row proves wrong](check-again.md) | One row turned out wrong: what else must I check, and in what order? |
| [The needs, as requirements](requirements.md) | What is each need, why is it there, and which sources show it? |
| [The domain: entities, states, moves and variability](domain.md) | Which things does the model describe, how do they relate, and which states do they pass through? |
| [The terms](dictionary.md) | What does a word mean here, and what does each platform call it? |
| [The context map](context-map.md) | Where does one word start to mean something else? |
| [Know how much of each item there is, where it is, and how much of it can be sold](capability-CM-INV-001.md) | For this one ability: who takes part, what happens, what is recorded, and which needs belong to it? |
| [Learn that an item is running low while there is still time to get more](capability-CM-INV-004.md) | For this one ability: who takes part, what happens, what is recorded, and which needs belong to it? |
| [Keep units for an order that is not paid, and free them when its payment is no longer awaited](capability-CM-INV-008.md) | For this one ability: who takes part, what happens, what is recorded, and which needs belong to it? |

## What an id stands for

| It begins with | It is | Which means |
| --- | --- | --- |
| `DN-` | a need | what must hold for a merchant or a buyer, whatever the platform |
| `DR-` | a record | a thing the model keeps facts of, such as an order |
| `DRF-` | a field | one fact a record holds |
| `DRS-` | a state | a condition the record can be in |
| `DRE-` | an event | a change that a platform reports to other systems |
| `DRX-` | an extension point | a place where an app can connect to the platform |
| `DRT-` | a setting | a choice the merchant makes once, and the platform then acts by |
| `DRR-` | a rule | what a platform always does, or never allows |
| `DRA-` | an actor | who does something to the record: a buyer, staff, an app, the platform |
| `CM-` | a capability | something a business must be able to do, from the capability map |
| `DT-` | a term | a word with one agreed meaning, in the dictionary |
| `CTX-` | a context | a group of records within which each word has one meaning |
| `CX-` | a crossing | a line of the context map: two contexts, and the fields that lead from one to the other |
| `decision-` | a decision | a choice about the model's shape, with its options and reasons |

The three letters in the middle name the area. In the ids of records and their rows: `PAY` money, `ORD` the order, `CAT` products and variants, `INV` inventory and locations, `CUS` customers, `STO` the store, its owner and staff, `EXT` the event and extension contract, `MKS` the store's markets: its selling regions and their values, `CFG` configuration and plan limits, `CNT` custom data, `MKT` discounts, `CHN` the sales channel.

## How far a need is met: the degrees

- `full`: the need is met
- `partial`: some of it is met; the page says what is not
- `none`: it is not met; `buildable` and `none` always have this degree
- `not read`: nobody has looked for it at that platform: it says nothing of what the platform does

## What meets it: the layers

In the order in which they are tried:

- `core`: the platform does it for every store as it comes
- `configuration`: it is met once the merchant or staff set, switch on or build something in the platform's own admin
- `extension it names`: an app meets it, the platform's own or a partner's, that the platform's pages name for this
- `buildable`: nothing meets it, but the platform has a place where someone could connect an app written for it
- `none`: nothing meets it, and no place to connect an app for it was found

## Where a need stands: the statuses

- `fitted`: Shopify meets the need in full
- `fitted in part`: Shopify meets some of it, and what is unmet has a status of its own
- `misfit`: Shopify doesn't meet it, or the unmet part of it, and another platform does
- `misfit in part`: as a misfit, but the other platforms leave some of it unmet too
- `candidate gap`: no platform was found to meet it; it may be a gap in every product, once a second reader has searched again
- `unread`: not known yet: Shopify wasn't searched for it, or some other platform wasn't read for the unmet part

## Who needs it: the kinds of variability

- `common`: every store of this class needs it
- `optional, by market`: stores need it in some countries, because of a rule or a custom there
- `alternative`: a store has either this need or another one, never both
- `optional, by the merchant`: some stores run without it, because they leave it off or don't buy it

## Rows that state no need

- `outside the class`: the rows belong to a way of doing business this class of stores doesn't have
- `no need behind it`: the rows exist for the platform's own sake, such as its support arrangements
- `not known`: the sources don't say what the rows are for; the page gives the question that would settle it

## Words beside a row, a source or a move

- `stated`: a source shows that the platform has it; the brackets say what kind of source
- `absent from its complete list`: the platform lists everything of this kind, and it isn't in the list; the link opens the list
- `not held`: no source held so far shows it. It may exist: this is not an absence
- `elsewhere in its model`: the platform has it, in another place than the row's
- `computed`: the platform works it out and doesn't store it
- `an extension it names`: an app does it, and not the platform
- `outside the platform`: someone else does it, and not the platform
- the platforms' meanings `differ`: the platforms have something of this name, and don't mean quite the same by it
- the platforms' meanings `conflict`: they mean things that can't both hold
- `Delivery terms`: when, and to whom, a platform sends the message about the event
- `joined by role alone`: the platforms' items were put in one row because they seem to do the same job; no source says they are the same
- `its shape`: what one value of the field looks like at each platform, and how many there can be
- scope `general`: the need isn't tied to a country; `market:` and a country's letters mean that it is
- a move's basis `stated`: the platform's own words give the state before and the state after
- a move's basis `by rule`: the words say only what it became; the states before it are worked out from the platform's other states
- `not stated`: the source leaves it open
- `a reading`: how someone understood a source or the model, and not a source's own words
- a word in brackets after a link, such as `(evidence)`: the kind of link: why the one rests on the other

## How two contexts work together: the patterns on the context map

- `Anticorruption Layer`: one side translates what it takes from the other into its own words
- `Customer/Supplier Development`: one side needs something of the other, which takes that need into its plans

## The marks, and what to do on meeting one

| Mark | What it means | What to do |
| --- | --- | --- |
| **(rests on a link that changed since its verdict)** | Something the item rests on changed after a reviewer judged the link, and nobody has looked again | Don't rely on the item yet. Find its entry, read again what the marked link leads to, and say whether the item still holds |
| **(rests on a link judged invalid)** | A reviewer found that one of the item's links doesn't bear it out | Don't rely on that link. The questions at the end of the page name it, and ask what the item should rest on |
| **(this link changed since its verdict)** | The same as the first mark, at the very link that changed | This is what to read again |
| **(this link was judged invalid)** | The same as the second mark, at the very link judged | Don't use this source or row as support |
| not yet reviewed | Counted at the top of each page: no reviewer has judged these links. Nothing is known to be wrong with them | Take them as one reader's work, and open the source before you build on one |
| `Known issue:` | A heading has nothing under it, and the page says what is missing | Look for its question at the end of the page |
| `Not shown:` | The need is called `common`, and no source shows that every store needs it | Take it as an assumption |
| `[*]` in a state diagram | Before the thing exists, or after it is deleted | Read it as the start or the end |
| “Known issues, as questions” | What nobody has settled yet, at the end of every page | Read it before you rely on the page |

## Who the letters are

A letter such as `R` is one of the readers of the pilot, the first trial of this model. Each worked apart from the others:

- `A`, the first reader, wrote the needs and how each platform meets them.
- `B`, the second reader, judged what Shopify meets a second time, without seeing A's answers.
- `M`, the modeller, wrote the relations, the moves, the terms and the decisions.
- `R`, the reader who reviews, checked the work and judged the links. A verdict on these pages is R's.

## Known issues, as questions

No question is open in this document.
