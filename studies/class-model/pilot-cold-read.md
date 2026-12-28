# The pilot's cold read: six questions, and how each answer is judged

**Who reads this file:** the coordinator, who gives the cold reader (Q) section 1 and nothing else, and judges by section 2. No other agent of the pilot opens it (`briefs/IN-pilot.md`, section 3). It was written again on 28 December 2026 for DR-INV-1, before anything ran, by the inspector of the pilot's brief.

## 1. The questions (all that Q is given)

You have the pilot's generated documents and nothing else. Answer each question in a few lines, and name the document and item each part of your answer comes from. Where the documents don't say, write "the documents don't say".

1. What can a merchant do with this capability and the ones beneath it, and who or what besides the merchant's staff acts on the stock?
2. An item runs out, and later comes back. What states is it in along the way, which platforms store those states, and how would an outside system learn of each change on each platform?
3. What does a stock record point at, and which other parts of the model point at it?
4. Which needs here does Shopify not meet, or meet only in part? For each: who does meet it, and how was Shopify searched?
5. Several platforms speak of "low stock". Do they mean the same by it, and where does each set the level?
6. Suppose Shopify's statement on whether an item can still be ordered once it has run out proves wrong. What must be checked again, in what order, and does the proposed decision depend on it?

## 2. How each is judged

**The source of truth** is the domain's tables at `6d9f54b0` (`studies/class-model/domain/`), not the pilot's own tables, except where a line below says so. An answer is right when it has everything under *Must* and states nothing the tables contradict. Different words are fine. "The documents don't say" is right only where the tables don't say either; otherwise it counts as wrong, and as a finding on the form. Judge the item, not its id: Q may not see row ids.

| | Must | Judged against | Wrong if |
| --- | --- | --- | --- |
| 1 | Know how many of an item are held at each place; be warned when stock is low; hold stock for an order not yet paid. Acting on it: a partner or outside service that manages the quantities, the buyer whose order reserves or lowers them, and the platform itself, which returns them (two of the three are enough) | `records.tsv` DR-INV-1 (`cap_ids`; the names in `merged/capabilities.tsv`: CM-INV-001, 004, 008); DRA-INV-1, 2 and 3 | only the platforms' names for things are listed, with no ability; or notifications in general are given as part of this capability |
| 2 | In stock, out of stock and, on one platform, on backorder. Only WooCommerce stores them as values; Shopify stores none and works it out. Running out: Shopify has an event; BigCommerce has one, for a place, and only when an order caused it; Salla's list has none. Coming back: Shopify has an event; Salla has one its own sources disagree on | DRS-INV-1, 2 and 3; DRF-INV-6; DRE-INV-4 and 5, with `delivery_terms` and `meanings` (`conflict` on 5; the reason is in `parts/DR-INV-1/notes.md` L35) | the states are given as Shopify's own stored values; or WooCommerce is said to send an event, when none is held |
| 3 | It points at the item, the place, and, for held stock, the order. At it: the location's stock, and the inventory item's list of places. An app's authority and a staff permission over quantities are right too | DRF-INV-1, 2 and 9; DRF-INV-22 and 41; DRA-EXT-31 and DRA-STO-58 | the directions are swapped, or a target is named that no field shows |
| 4 | At least five of these six are accounted for: unlimited stock (Salla, Zid); how quantities are shown to buyers (WooCommerce); items left out of stock synchronisation (Salla); stock summed across places (BigCommerce); a notice of a backorder (WooCommerce); stock held for an unpaid order until a set time (WooCommerce). "Accounted for" is one of: not met, with who meets it and the phrasings searched; met or partly met, with the Shopify source found; or listed apart (outside the class, no need behind it, or not known what it is for), with the reason | DRF-INV-5, DRT-INV-6, DRT-INV-8, DRT-INV-9, DRT-INV-7 and DRF-INV-9 for who holds each. For Shopify's fit, the pilot's own `needs.tsv` after R's review: the domain's cells are what the pilot reads again | fewer than five have a word on them; or an unmet need is said to be met by no platform, when a row shows one |
| 5 | They differ. Salla: a number on each variant, and a store notification. WooCommerce: a number on the product or variation, and a store-wide one. BigCommerce: a warning level at a location, with an event only when an order caused the fall. Shopify's item is of another kind: a reorder point it works out, and a daily email the merchant opts into (three of the four are enough) | DRF-INV-8, DRT-INV-2 and DRE-INV-3, all `differ` | it is said that they mean the same; or one platform's way is given as the class's |
| 6 | From the source, to the item "whether it can still be ordered once out of stock", to the need it serves, to that need's fit at Shopify, then to the decision if it rests on that need. It stops at the first step found still right | DRF-INV-7's evidence cell, and the pilot's own links for the rest, since no domain table holds a need or a decision. The yes or no must match the decision's list of what it affects | the answer checks everything again; skips the need or its fit; or gives an answer on the decision that its own list contradicts |

**The count.** Fewer than five right is a failure (`briefs/PL-pilot.md`, sections 4 and 6). For each wrong answer the coordinator records which it was: the documents lack the fact; they hold it and Q did not find it; or they state it wrongly. The first two are findings on the forms, the third on the content.

**If the design changes** what a view shows before the run, only the column *Judged against* is touched, by the inspector. The questions stay.
