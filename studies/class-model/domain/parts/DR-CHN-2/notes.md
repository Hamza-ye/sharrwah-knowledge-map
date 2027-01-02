# DR-CHN-2, the publication (part CHN, run sheet [`DR-run-chn.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-chn.md))

Rows: DR-CHN-2 (record), DRF-CHN-10 to DRF-CHN-16, DRS-CHN-5, DRS-CHN-6, DRE-CHN-2 to DRE-CHN-5, DRT-CHN-1, DRR-CHN-8 to DRR-CHN-10.

## Identifiers used

- Shopify `Publication`, `ResourcePublicationV2`, `ResourcePublication`, `Publishable` (admin schema 2026-10); the topics `product_publications/update`, `collection_publications/update`, `collection_publications/delete` and, after review, `publications/delete`, each cited at its `WebhookSubscriptionTopic` value. `product_publications/create` and `/delete` are DRE-CAT-6 and DRE-CAT-7, `collection_publications/create` DRE-CAT-21: pointed to.
- No other platform's selection names a publication with its own identity.

## cap_ids (a reading)

`CM-CHN-001`.

## Counts

- Class items Shopify alone holds: 18, every row of this record (DRE-CHN-5 added after review).
- Extract rows: 17 cited here (see DR-CHN-1's notes for the part's total). Left at their keys: `Publication.id`, the deprecated `app` and `name`, `operation`, `hasCollection`, `includedProductsCount`; all of `ResourcePublication` (the earlier form: its `isPublished` is also true when scheduled, and it can be neither published nor scheduled), which differs from `ResourcePublicationV2` and is not joined to it; `Publishable`'s members other than `resourcePublicationsV2` (counts, `publishedOnPublication`, `unpublishedPublications` and deprecated ones): a product's and a collection's own publications are DRF-CAT-2 and DRF-CAT-42.

## Readings, for the review

- **Root type.** Shopify `Publication`: "A group of products and collections that are published to an app", which manages which of them display on its channel. Each resource's publication to it is a `ResourcePublicationV2`, with no id of its own; it is written as fields of this record (DRF-CHN-14 to DRF-CHN-16), as the run sheet gives them.
- **Absences.** WooCommerce: no REST controller names a publication. Salla: `not held` after review: its Merchant API list holds none of its channels, so it can't show a publication absent. DRE-CHN-5: Salla's partners-portal events and Zid's webhooks page name no publication event.
- **DRS-CHN-5 and DRS-CHN-6** rest on `isPublished` (true: published; false: staged) and on `ResourcePublicationV2`'s own words "It must either be published or scheduled to be published." No move is written: no source states staged → published as a move, though `publishDate` (DRF-CHN-15) is "the date that the resource publication was or is going to be published".
- **DRT-CHN-1** is a setting of each publication; the closed list has no per-record scope, so `store` is written, and the setting's text names the publication.

## Statements read

The part's statements are counted in DR-CHN-1's notes. Here: the Flow actions SH-E-eaf2f61b, SH-E-eb374ddc, SH-E-8d64abd8 and SH-E-ae693700 (publish or unpublish a product or a variant to the selected publications) and SH-S-6283, SH-S-6284, SH-S-6281 were read and left: they answer who publishes (below), and a permission or a scope is STO's or EXT-B's.

## Where "not stated" was written, after a search

- Salla, Zid, BigCommerce: a publication with its own identity. Salla's Merchant API holds none (absent, above); Zid's and BigCommerce's selections hold none, and their skeletons name no publication of products to a channel (Zid's names a publication status only for blog posts): not held.
- A scheduled publication's move to published: not stated (above).
- How many publications a channel has: `Publication.channels` and `Channel` hold no cardinality statement beyond the connection type; not stated.

## The coordinator's questions

**3. How products and collections are made available on a channel.**
- Shopify: by a publication with its own identity (DR-CHN-2), tied to channels (DRF-CHN-10) and to a catalog (DRF-CHN-11, DR-MKS-2), holding the products and collections published to it (DRF-CHN-12) and the products included in it (DRF-CHN-13). Each resource's publication names the publication and the resource (DRF-CHN-14), its date (DRF-CHN-15) and whether it is published or staged (DRF-CHN-16, DRS-CHN-5, DRS-CHN-6). Scheduling: a future publish date, for online store channels, where the publication and channel support it (DRR-CHN-8). New products can be published automatically (DRT-CHN-1). A collection is published only to app catalogs' publications (DRR-CHN-9); a resource publication of the current form can't be unpublished (DRR-CHN-10). The product's side is DRF-CAT-2, the collection's DRF-CAT-42; events DRE-CAT-6, DRE-CAT-7, DRE-CAT-21, DRE-CHN-2 to DRE-CHN-4.
- Salla: by a field on the product (DRF-CAT-2: `app`, `web`), on the category (DRF-CAT-42) and on the brand (DRF-CAT-61); with events DRE-CAT-6 to DRE-CAT-8 and DRE-CAT-21. A schedule: not stated.
- Zid: how a product is made available on a channel is not stated by these rows. A location's channels (DRF-INV-18) are the sales channels a place serves, and its `product.publish` event (DRE-CAT-5) names no channel; the plan policy `zidpos.product_channels` (DRR-CHN-5) is held by name only. A schedule: not stated.
- BigCommerce: a channel's listings (DRF-MKS-12) and a product assigned to or removed from a channel (DRE-CAT-6, DRE-CAT-7). A schedule: not stated.
- WooCommerce: absent from the REST controllers; a product's own `published` event is DRE-CAT-5.

**Who publishes.** Shopify's publish and unpublish mutations need the `write_publications` scope and a user permission to publish or unpublish a product or a collection (SH-S-6283, SH-S-6284, SH-S-6281: the scope is EXT-B's, the permission STO's); Shopify Flow offers publish and unpublish actions for products and variants (SH-E-eaf2f61b and three more), with no actor stated. The other platforms: not stated in what this part holds.

## Records proposed

None.

## Corrections after review

From the independent review ([`review/cnt-mkt-chn.tsv`](../../review/cnt-mkt-chn.tsv)); each finding's outcome is a row of [`review/cnt-mkt-chn-corrections.tsv`](../../review/cnt-mkt-chn-corrections.tsv).

- **DR-CHN-2, Salla: `not held`, not absent.** Salla's `docs-operations` holds no channel operation: its channels are held only as the settings center's answer (DR-CHN-1), and the list holds only a product's channel names (`ProductDetails.channels`, DRF-CAT-2). A list that does not reach where a platform keeps its channels can't show its publication absent.
- **DRE-CHN-5, `publications/delete`.** Shopify's `WebhookSubscriptionTopic.PUBLICATIONS_DELETE` ("Occurs whenever a publication is deleted. Requires the `read_publications` scope.") was held by no row. Salla and Zid are absent from their event lists, as for DRE-CHN-1.
- **DRT-CHN-1.** The setting's text names the publication it is set on (`Publication.autoPublish`: "Whether new products are automatically published to this publication.").
- **The answer** to question 3: Zid's rows don't state how a product is made available on a channel; Salla's events are DRE-CAT-6 to DRE-CAT-8 and DRE-CAT-21 (DRE-CAT-5 has no Salla cell).
