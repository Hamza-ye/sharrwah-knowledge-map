# Run sheet: products and variants (`cat`)

Read with `DR-domain.md`, which this sheet completes. Selection: `select/cat.tsv`, `select/cat-parts.tsv`. The records are the coordinator's.

## Parts and records

| Part | Records |
| --- | --- |
| `CAT` | DR-CAT-1 the product; DR-CAT-2 the variant; DR-CAT-3 the option or attribute, at both levels (a product's own option, and a store-level attribute or template; a grouping); DR-CAT-4 the collection or category, with a platform's standard taxonomy held as a list (a grouping); DR-CAT-5 the selling plan; DR-CAT-6 the subscription contract; DR-CAT-7 the brand |

"A grouping": each platform's records under it stay apart, joined only on a basis (`DR-domain.md`, "What a record is").

## Who owns an item that touches two parts or hubs

- A subscription charge creates the buyer's order: the order is DR-ORD's, and the money DR-PAY's. Point to them. DRE-EXT-11 (subscription billing attempts) is money's, in DR-EXT-1: point to it.
- A product's or variant's stock fields (stock quantity, stock status, managing stock, backorders, inventory policy) and its cost are DR-INV's. Its identity, options, prices and media are CAT's.
- A product's publishing to a channel is CAT's, as the product's fields and states. The channel itself is named by its platform's own type in a relation field.

## What your rows should let a reader answer

1. What do the records state a product and a variant hold, and how are variants formed from options or attributes?
2. How are products grouped (collections, categories, tags, brands), and what do the records state decides a product's membership?
3. What selling models do the records show (selling plans, subscriptions, pre-orders, digital goods), and what does each change on the product and the order?
4. What states and bounds do the platforms state: whether a product is published or active, and limits on variants, options and media?

By part:
- `CAT`: questions all.
