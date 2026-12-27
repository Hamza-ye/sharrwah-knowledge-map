# Run sheet: the sales channel (`chn`)

**Not a current instruction (27 December).** This brief was written before the frame now under change (`STATE.md`, "Resume here", item 0). Read it as a record; a step that runs it again first reviews it under the new frame.


Read with `DR-domain.md`, which this sheet completes. Selection: `select/chn.tsv`, `select/chn-parts.tsv`. The records are the coordinator's, and they govern the selection's `named_in`. Corrected after inspection DRE (`studies/class-model/inspection-DRE.md`).

## Parts and records

| Part | Records |
| --- | --- |
| `CHN` | DR-CHN-1 the sales channel, of every kind a platform holds; DR-CHN-2 the publication: a set of products and collections made available to one or more channels or apps, where a platform holds it with its own identity |

The same agent reads `mkt` (`DR-run-mkt.md`) in the same run, writing each part's folders under its own sheet.

## Who owns an item that touches two parts or hubs

- A product's, a collection's or a brand's own availability on a channel, and the publish events products' run wrote, are products' (DRF-CAT-2, DRF-CAT-42, DRF-CAT-61, DRE-CAT-5 to DRE-CAT-8, DRE-CAT-21). Point to them. Publication items products' run did not write are this part's: `ResourcePublicationV2`'s fields, and the publication and channel topics no DRE-CAT row cites. Search first.
- BigCommerce's channel is the root of DR-MKS-1: at BigCommerce, the market is a storefront channel. Its items are already written:
  - the markets': DRF-MKS-3, DRS-MKS-1, DRS-MKS-2, DRS-MKS-6 to DRS-MKS-10, DRE-MKS-1, DRE-MKS-2, DRE-MKS-11 to DRE-MKS-13, DRT-MKS-14, DRT-MKS-22 and DRR-MKS-2;
  - configuration's: DRE-CFG-2, DRE-CFG-3 and DRR-CFG-2;
  - its sites and listings: DR-MKS-3, DRF-MKS-12 and DRF-MKS-16.

  Point to them. Write BigCommerce's cells here only with items no part holds, and say in `notes.md` that BigCommerce's channel and market are one record.
- A catalog or price list is the markets' (DR-MKS-2; DRF-MKS-11, DRR-MKS-17, DRE-MKS-10). Where a platform's publication names a catalog, write the relation here, naming the target by the platform's own type.
- The channel on other records is theirs: the order's (DRF-ORD-38), a location's (DRF-INV-18), the customer's (DRF-CUS-41), the payment's (DRF-EXT-9), the market's (DRF-MKS-2), a role limited by channel (DRR-STO-26), DRA-INV-4. Point to them. DRT-ORD-8's "channels" are notification channels, not sales channels.
- A channel of any kind is DR-CHN-1's: a marketplace, a point of sale, the platform's buyer app, the store's own app. What such a service does beyond being a channel (a marketplace's order sync, a product feed, the app's own features) is not this part's.
- Staff permissions are the store's (DR-STO-4) and app scopes the app installation's (DR-EXT-5). Those runs left some channel permissions and scopes at their keys (BigCommerce's read-only channel scopes among them): name each by its key, and say its row is STO's or EXT-B's.
- A plan policy or a feature flag that gates channels is a rule of this part's record, as DRR-CAT-35 is of products'. The plan and the feature themselves are configuration's (DR-CFG-2, DR-CFG-3).

## What your rows should let a reader answer

For each question, where nothing you hold states it, write "not stated".
1. What does a sales channel hold, as each platform holds it: its kind, its status, and what it relates to?
2. Who creates a channel, as the records or statements state it?
3. How are products and collections made available on a channel: by a publication with its own identity, or by a field on the product? With any schedule?
4. Which other records hold something per channel? Answer by pointing to their rows.

## Measures

| Part | Records | Extract rows | Statements (by identifier / regional witness / all platforms (b'); without a cite key) | Estimate |
| --- | --- | --- | --- | --- |
| `CHN` | 2 | 185 | 80 (11 / 34 / 35; 1) | 10 to 20 million tokens, in the same run as `MKT` |

- The counts are from `method/domain_extract.py --show` and `select/<selection>-<part>-statements.tsv` at the commit that carries this table.
- The estimate is *an assumption*: the formula from money's parts (about 10 million a part, 10 thousand a statement, 1.5 thousand an extract row) gives 11 million; the last parts measured ran 25 to 36 million.
- The coordinator counts each run with `method/count_tokens.py`.
- A statement without a cite key is not cited: if it matters, its key is named in `notes.md`.
- Gaps the selection found:
  - BigCommerce's channel listings reference page is not held, though DRF-MKS-12 cites a "Channel listings" section of a held page, and its guide pages can't be selected;
  - the selection found no WooCommerce channel record, but its statement WC-S-0759 names "Sales channels": read it.
  Where a gap leaves a cell empty, write `not held` and name the gap in `notes.md`.
