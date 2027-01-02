# The pilot: what it showed (29 December 2026, and 2 January 2027 for the pages)

**Outcome: Go, at the second try for the pages a reader uses.** The way of recording needs holds on real rows. The generated pages failed the newcomer's first test (three of six answers right, five asked: Recycle), were corrected, and passed the second with another reader: five of the same six, by the same criteria, and three of three new questions that nobody who corrected the pages had seen. The pilot is a test and changed nothing in the model.

**What it carried:** DR-INV-1, the stock of an item at a place (36 rows), and 25 rows drawn from other records: 46 needs in all.

## Against what was fixed before it ran

| Asked | Result | |
| --- | --- | --- |
| Every check of the design passes | All 15, the scripts' part and the reader's. Two of them (the capability pages, the decision) were still refused after the first corrections and passed after the next | passes, after a second round of corrections |
| Two readers agree on where Shopify meets a need: kappa at least 0.61 | 0.83 on 46 needs, 95% interval 0.68 to 0.97; 41 of 46 the same | passes |
| At most one need in four still refused for its wording after corrections | None. At the first review, 4 of 46 | passes |
| A newcomer answers five of six questions from the documents alone | Three at the first test. Five at the second, on corrected pages | passes, at the second try |
| The cost stays within its limit | It passed 115 and then 155 million tokens, and the founder raised the limit, to 155 and to 175; it ended at about 171. The pages' second round was given 8 million, paused at 7.7, was raised to 11 and then to 15, and ended at about 13 | within the limits only as raised, four times |

## The newcomer's first test

Judged by [studies/class-model/pilot-cold-read.md](../studies/class-model/pilot-cold-read.md#2-how-each-is-judged), section 2, written before the run. Right: 1 (what a merchant can do), 3 (what points at what), 5 (low stock). Wrong, each with its cause:

- **2, an item runs out and comes back:** the answer has Salla sending an event when an item runs out. Its list has none. The page shows the list as a source and doesn't say that the event is absent from it. *The documents mislead.*
- **4, which needs Shopify doesn't meet:** the one need it named is right, and is the only one. The criterion wanted a word on at least five of six named things, and the answer has three. No page lists the needs by how well they are met, and none shows the searches that were run. *The documents lack it.* The criterion was also written before anyone knew that Shopify meets most of these needs. Judged by the question alone the answer would pass; the count was not changed for that.
- **6, what to check again if a source is wrong:** the path is right, but no page gives an order or says where to stop. The script computes it, and no page shows it. *The documents lack it.*

It also stumbled on words and signs that nothing explains: the layers' names, the ids' prefixes, "not yet reviewed" without saying which.

## The second test (2 January 2027)

**What was corrected:** a source that shows an absence says so; three pages were added, what Shopify meets, what to check again where a source is wrong, and a key. An inspector wrote three more questions of the kinds that had failed, on other facts, and kept them from everyone who worked on the pages.

- **The six:** 1, 2, 3, 5 and 6 right. 4 is wrong again by its criterion, which wants a word on at least five of six named things. The answer names the one need met in part, who meets it, and how Shopify was searched, which is all that the question asks; the criterion was not changed for that.
- **The three unseen:** all right.
- **What the second reader still had to work out alone:** the page of what to check again speaks only of the fit at Shopify, though a wrong source can be another platform's; it counts what lies beyond two steps without naming it; and it misses a need whose reason, or whose fit on another platform, names the row (F-23). The needs' page is still mostly empty headings, and words such as "R2" and "the lookup" have no explanation.

## What Shopify meets

41 of the 46 needs in full: 23 as it comes, 16 once the merchant sets something, 7 by an app or extension it names, partial ones included. Five in part: DN-INV-17, DN-ORD-1, DN-ORD-4, DN-ORD-5 and DN-PAY-4. **No product gap can be read from this:** the sample is small, and only the needs of these rows were looked at. Four needs are called common to every store without a source that shows it.

## The first decision

"What crosses the boundary now, the shape later": how units are kept for an order that isn't paid. After two corrections the reviewer finds nothing in it that contradicts itself, and that it can be put to someone who has to decide. Weakest: what happens after the goods have left, which it leaves out though a merchant on cash on delivery meets it often; and no source compares the ways. It is a test decision on the pilot's branch, and nobody is asked to take it now.

## What the migration has to change first

Each is in [studies/class-model/findings.tsv](../studies/class-model/findings.tsv) or [studies/class-model/pilot-reports.tsv](../studies/class-model/pilot-reports.tsv).

1. **The pages,** what the second reader still stumbled on (F-23). What the first one did (F-19 to F-21) is corrected.
2. **One reader isn't enough where something looks missing** (F-17): two of seven partial fits were full.
3. **A verdict falls when any word changes** (F-18): most of them fell without cause.
4. **The ranking of decisions measures partly how a row was typed** (F-15).
5. **The design was inspected and still contradicted itself in four places.** Test authors, readers and the reviewer found them. A design is tried on rows before it is called ready.
6. **Errors in the model's own tables,** found on the way, wait for their correction there (F-13, and the notes in [studies/class-model/pilot-reports.tsv](../studies/class-model/pilot-reports.tsv)).

## What it cost

| | Million tokens |
| --- | --- |
| The coordinating session | about 70 |
| Reading: the first reader 18.6, the second 9.1 | 27.7 |
| The model and the decision | 3.5 |
| Review, three readers | 18.0 |
| Corrections | 11.0 |
| Tests and scripts | 21.7 |
| The newcomer | 0.5 |
| Four readers outside the pilot (what a compaction loses, a restart from the records, the links) | 18.6 |

The first reader's later 52 rows took 206 thousand tokens a row, the first ten 610. At 206, the 1,960 rows of the migration take about 0.4 billion for one reader, and 0.7 with a second on every row, before review and corrections. *Assumption:* the rate holds on other records. Review and corrections here cost more than the reading, partly because they were also finding the design's own faults, so no rate is taken from them. The pages' second round is not in the table: about 13 million, of which the long session's own steps took more than half, at about 0.28 each.

## What it doesn't show

- A capability whose records are all restated, or a record several times this size (DR-ORD-1 has 161 rows).
- That the list of what depends on a row is complete: 25 of its 31 items were listed after seeing the computed set.
- How reliable the agreement is elsewhere: 0.83 belongs to this mix of needs, and to words settled during the run.
- Fits by region: used by two needs only.
