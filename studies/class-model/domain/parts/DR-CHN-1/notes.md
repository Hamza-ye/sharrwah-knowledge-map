# DR-CHN-1, the sales channel (part CHN, run sheet [`DR-run-chn.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-chn.md))

Rows: DR-CHN-1 (record), DRF-CHN-1 to DRF-CHN-9, DRS-CHN-1 to DRS-CHN-4, DRE-CHN-1, DRX-CHN-1, DRR-CHN-1 to DRR-CHN-7, DRA-CHN-1, DRA-CHN-2; after review, DRF-CHN-17 to DRF-CHN-19, DRX-CHN-2 and DRR-CHN-11.

## Identifiers used

- Shopify `Channel` and `ChannelDefinition` (admin schema 2026-10); the topic `channels/delete`, cited at its `WebhookSubscriptionTopic.CHANNELS_DELETE` value (the same topic as the CLI list's row, one key only). `ChannelInformation` is read and left (below).
- Salla: the settings center's channels answer (`GET api.salla.dev/admin/v2/settings-center/settings/channels`), with its entries' own descriptions from the dashboard translations (`/channels#<id>.description`), cited through statements SA-E-d3476f1d, SA-E-111ee2b0, SA-E-cecec8f7 and SA-E-4d98d899.
- Zid: `GET hermod.zid.sa/v1/managers/sales-channels` (three channels answered: `pos`, `catalog`, `external.871`).
- BigCommerce: `rest/admin/management/channels/create-channel.md` (page 001), and the channels page 022 for the type and platform pair only (its extract row `Channels > Channels > Platform`, which no part had cited).
- WooCommerce (after review): the release's `wc-admin` marketing channels controller ([`src/Admin/API/MarketingChannels.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/src/Admin/API/MarketingChannels.php), its item schema) and the repository it reads ([`src/Admin/Marketing/MarketingChannels.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/src/Admin/Marketing/MarketingChannels.php)).

## BigCommerce's channel and market are one record

At BigCommerce the market is a storefront channel (DR-MKS-1, by role). Its items written there are pointed to, not written again: the status DRF-MKS-3; the storefront statuses DRS-MKS-1, DRS-MKS-2, DRS-MKS-6 to DRS-MKS-10 (archived and deleted, read at line 70 for storefronts; for marketing, marketplace and pos channels, line 71 of page 022, they are DRS-CHN-7 and DRS-CHN-8 since the whole review); created and updated DRE-MKS-1, DRE-MKS-2; the per-channel settings events DRE-CFG-2, DRE-CFG-3 and the locale events DRE-MKS-11 to DRE-MKS-13; storefronts by plan DRT-MKS-14; DRT-MKS-22, DRR-MKS-2, DRR-CFG-2; its sites and listings DR-MKS-3, DRF-MKS-12, DRF-MKS-16. Here BigCommerce's cells hold only items no part holds: the type, platform, external id, name, the two control-panel flags, the deprecated `is_enabled`, the `connected`, `disconnected` and `requires_action` statuses, and the rules of page 001 and page 022's platform table.

## cap_ids (a reading)

`CM-CHN-001` (sales channels) and `CM-CHN-007` (several storefronts in one store: DRR-CHN-6, DRR-CHN-7).

## Counts

- Class items Shopify alone holds: 8 (DRF-CHN-4, DRF-CHN-6, DRF-CHN-7, DRE-CHN-1, DRX-CHN-1, DRR-CHN-3, DRR-CHN-6, DRA-CHN-1).
- Extract rows: the part's extract has 185 rows; 52 are cited (35 by this record, 17 by DR-CHN-2) and 133 stay at their keys. Left here: `Channel.handle`, `id`, `activeRegions`, `hasCollection`, `marketsCount`, `productsCount`, `resourceFeedback`, the deprecated `navigationItems`, `overviewPath`, `productPublications`; `ChannelDefinition`'s other deprecated members; all of `ChannelInformation` (an order's channel attribution, all members deprecated: the order's channel is DRF-ORD-38); the Salla answer's interface members (`_`, `$`, `href`, the search object); the Zid answer's envelope; BigCommerce page 001's request copies of the response fields, its path, header, error and example rows; the Shopify CLI topic row `channels/delete` (its enum twin is cited).

## Readings, for the review

- **Root types.** Shopify `Channel`; Salla the settings center's sales channels entries (no Merchant API resource; the entries are the dashboard's: store app, Mahally, Salla Point, Souq Eljomla, landing pages); Zid the sales-channels answer; BigCommerce the channel of the create operation; WooCommerce the marketing channel an extension registers, held in the release's `wc-admin` API, outside the REST controllers' list (after review).
- **DR-CHN-1**, `declared meaning: shopify, bigcommerce; role: salla, zid, woocommerce`, `differ`: Shopify's `Channel` is "a connection between a Shopify shop and an external selling platform", BigCommerce's channel "is anywhere a merchant sells their products", storefronts included. Salla and Zid by role (an instance). WooCommerce by role (after review): the check reads its schema's items by the function's docblock, which describes no channel.
- **DRF-CHN-1**, `role` all, `differ`: Shopify's deprecated `ChannelDefinition.isMarketplace`; Salla's entries' own descriptions, which name a marketplace, in-person payments, wholesale and the store app; Zid `internal` and `external`; BigCommerce `pos`, `marketplace`, `storefront`, `marketing`.
- **DRF-CHN-3**, `role: shopify, zid, bigcommerce`, `differ`: Shopify's account id on the outside platform, Zid's reference type and id (null for internal channels), BigCommerce's external id. BigCommerce's `external_id` has its own description on page 001 ("Associated ID within a system / platform outside of BC."), but [`check_domain.py`](../../../../../method/check_domain.py) reads a page item's description only from [`domain/extract/`](../../extract), which does not yet hold this selection's rows, so it stays in `role`.
- **DRF-CHN-5**, `role: zid, bigcommerce, shopify`, `differ`: Zid's `is_active` (an instance) and BigCommerce's deprecated `is_enabled`, which follows the status (true for prelaunch, active or connected).
- **DRF-CHN-8**, `role` all, `same`: the channel's name.
- **DRR-CHN-5**, `role` all, `differ`: what gates channels by plan or flag. Salla's two flags (`brand-sales-channels` on plus, pro and special; `instagram-api`, unreleased, no plans) and Zid's two point-of-sale policies (`zidpos.channels_allocation`, `zidpos.product_channels`, Growth) are cited by name; nothing held states what each gates. BigCommerce's plan cells for its sales channels row are images.
- **DRA-CHN-2**, `role: zid, bigcommerce`, `same`: BigCommerce states that a merchant creates a channel; Zid's help gives the dashboard path to activate and link a sales platform (لوحة التحكم > منصات البيع > تفعيل منصة البيع > ربط منصات البيع).
- **Absences.** DRE-CHN-1: Salla's partners-portal event list holds no `channel.deleted` (it names channels only in product events, DRE-CAT-6 to DRE-CAT-8), and Zid's webhooks page names no channel at all.

## Statements read (80 for the part; this record's)

- Shopify, 25: 4 added a row (SH-S-6100 through its enum twin, DRE-CHN-1; SH-S-0701, DRR-CHN-3; SH-S-7006, DRR-CHN-5; SH-S-7056, DRR-CHN-6), 1 changed a cell (SH-S-2254, DRX-CHN-1), 20 left: SH-S-6101, SH-S-6104 and SH-S-1168 are DRE-CAT-21 and DRE-CAT-6's; the four Flow actions (publish, unpublish product and variant) and SH-S-6283, SH-S-6284, SH-S-6281 (the `write_publications` scope and a user permission) answer who publishes (DR-CHN-2's notes); SH-S-0956 (`read_channels`) and SH-S-6105 are scopes, EXT-B's; the Markets Pro changelog (SH-E-61b4af23, twice), the tax column changelog (SH-E-86f45892), two navigation labels, the router entry SH-S-5020 and SH-S-0699, SH-S-0700 (what a sales channel app connects to; the record row cites the schema's own description instead).
- Salla, 28: 1 added a row (SA-S-5046, DRR-CHN-4), 6 changed a cell (SA-S-2962, SA-S-3513 in DRR-CHN-5; the four settings-center entries in DRF-CHN-1), 21 left: navigation and route entries, the product and category channel events (DRE-CAT-5 to DRE-CAT-8, DRE-CAT-21), the dashboard filter by selling channel (DRR-STO-26's), the `/channel` permission gate (STO's), the app category.
- Zid, 6: 3 changed a cell (ZD-S-0985 in DRA-CHN-2; ZD-E-f79b3fc9, ZD-E-01e10a1f in DRR-CHN-5), 3 left (the app-market category, the page index and route entries).
- WooCommerce, 1: left. WC-S-0759 "Sales channels" is a category of the extensions marketplace (085-woocommerce.com, between "Reporting and analytics" and "SEO and SEM"), not a channel record; the record's cell rests on the `wc-admin` marketing channels controller (after review).
- BigCommerce, 20: 2 added a row (BC-S-0226 through its extract twin on page 022, DRR-CHN-1; BC-S-0227, DRR-CHN-7), 3 changed a cell (BC-S-0220 in DR-CHN-1; BC-S-0222 in DRA-CHN-2; BC-E-647a67f0 in DRR-CHN-5), 15 left: BC-S-0225 (DRE-MKS-1's), BC-I-0259, BC-I-0260 (DRE-CAT-6, DRE-CAT-7), the scope BC-S-0223 (EXT-B's), BC-S-0228 (no cite key: its words are not held on the page), BC-S-0229, BC-S-0230, the storefronts' plan rows BC-E-ca497769 and BC-E-d13e7e94 (DRT-MKS-14's), the channel catalog's entries, the overview BC-S-0219 and the marketplace and product-line labels.

## Where "not stated" was written, after a search

Searched: this part's extract, the skeletons of Salla, Zid, BigCommerce and WooCommerce for `channel`, and the 80 statements.
- Shopify: the channel's status. `Channel` has no status field; `resourceFeedback` is feedback, not a state. Not stated.
- Salla: who creates a channel; a channel's status as a field. The settings center lists the platform's own channel services; only the help's disabled display (DRR-CHN-4) is stated.
- Zid: a channel's kinds beyond internal and external; the states beyond `is_active` true.
- Who may create a channel: not stated for Salla and Zid; Shopify's sales channel app (DRA-CHN-1), BigCommerce's merchant (DRA-CHN-2) and WooCommerce's registering extension (DRX-CHN-2) are stated. The scopes are EXT-B's (DRA-EXT-30; Shopify `read_channels`, `write_publications`; BigCommerce `store_channel_settings`, `store_channel_listings`), the staff permissions STO's (DRA-STO-110).

## The coordinator's questions

**1. What a sales channel holds.** Shopify: a connection to an outside platform, bound to the merchant's account there (DRF-CHN-3), run by an app (DRF-CHN-4), with markets (DRF-CHN-6), its published products and collections (DRF-CHN-7) and a channel specification its app deploys (DRX-CHN-1); its kind only as a deprecated marketplace flag (DRF-CHN-1); no status field. Salla: five entries of the settings center, each its own channel (store app, Mahally, Salla Point, Souq Eljomla, landing pages), with a name and a description that says what it is (DRF-CHN-1, DRF-CHN-8); a channel not available to the store shows disabled (DRR-CHN-4). Zid: an id, a name, an active flag, a type (internal or external) and, for an external one, a reference (DRF-CHN-1, DRF-CHN-3, DRF-CHN-5, DRF-CHN-8). BigCommerce: a type (pos, marketplace, storefront, marketing) and a platform that must be a valid pair (DRF-CHN-1, DRF-CHN-2, DRR-CHN-1), an external id, a name bounded to Latin letters, numerals, dashes and underscores (DRR-CHN-2), two control-panel flags (DRF-CHN-9) and a status: the storefront's are DR-MKS-1's, `connected`, `disconnected` and `requires_action` are DRS-CHN-2 to DRS-CHN-4. WooCommerce: a marketing channel an extension registers (DR-CHN-1, DRX-CHN-2), answered by the `wc-admin` API with its extension's plugin slug, unique among the registered channels (DRF-CHN-17, DRR-CHN-11), a name (DRF-CHN-8), whether it is set up (DRF-CHN-18) and the status of its product listings (DRF-CHN-19).

**2. Who creates a channel.** Shopify: a sales channel app, after the merchant authenticates (DRA-CHN-1), and only for a surface it owns, operates or represents (DRR-CHN-3). BigCommerce: the merchant (DRA-CHN-2), in the control panel or through the API (DRE-MKS-1). Zid: the dashboard path to activate a sales platform (DRA-CHN-2). WooCommerce: an extension registers itself as a marketing channel (DRX-CHN-2). Salla: not stated.

**3. How products and collections are made available.** Answered in DR-CHN-2's notes.

**4. Other records that hold something per channel.** The product's channels or publications (DRF-CAT-2) and their events (DRE-CAT-5 to DRE-CAT-8); the collection's or category's (DRF-CAT-42, DRE-CAT-21); the brand's (DRF-CAT-61); the order's channel (DRF-ORD-38); a location's channels (DRF-INV-18); the customer's channels (DRF-CUS-41); a payment profile's channels (DRF-EXT-9); the market's channel conditions (DRF-MKS-2); a role limited by channel (DRR-STO-26); stock adjusted with the dashboard as the channel (DRA-INV-4); BigCommerce's per-channel settings (DRE-CFG-2, DRE-CFG-3, DRR-CFG-2), locales (DRE-MKS-11 to DRE-MKS-13), sites (DR-MKS-3) and listings (DRF-MKS-12); a discount limited to a channel (DRF-MKT-13); a coupon applied to a channel's cart (DRE-MKT-5). BigCommerce's channel webhook page also scopes cart, category, email and notification events to one channel (087-docs.bigcommerce.com lines 84 to 288); those are their records' items and are not written here.

## Gaps the selection named

- BigCommerce's channel listings reference page is not held; its listings stay DRF-MKS-12's.
- WooCommerce: the statement WC-S-0759 was read (above); the release's `wc-admin` API holds the marketing channels extensions register (after review).
- Left for a later part by the selection: Shopify's `collection_listings/*`, `scheduled_product_listings/*` and Listings; Salla's Mahally, Salla Point and mobile app answers; Zid's Mazeed answers.

## Records proposed

None.

## Corrections after review

From the independent review ([`review/cnt-mkt-chn.tsv`](../../review/cnt-mkt-chn.tsv)); each finding's outcome is a row of [`review/cnt-mkt-chn-corrections.tsv`](../../review/cnt-mkt-chn-corrections.tsv).

- **DR-CHN-1, WooCommerce: held, not absent.** The cited list is complete only for the WC REST API (wc/v3 and the `src/` controllers it names). The release also registers `wc-admin`'s `marketing/channels` ([`src/Admin/API/MarketingChannels.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/src/Admin/API/MarketingChannels.php#L33) L33, L40), whose item schema is titled `marketing_channel` (L136), and a repository of marketing channels that extensions register ([`src/Admin/Marketing/MarketingChannels.php`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/src/Admin/Marketing/MarketingChannels.php); its interface, `MarketingChannelInterface.php`, is "implemented by third-party extensions to register themselves as marketing channels"). The cell now cites the schema at L136, `stated on a page` (code outside a complete list), in a `role` group.
- **What that controller and its repository state, each at its key:** the channel's name (DRF-CHN-8), its identifier, the plugin slug of its extension (DRF-CHN-17), whether it is set up (DRF-CHN-18), the status of its product listings (DRF-CHN-19), an extension's registration and the filter on the registered list (DRX-CHN-2), and the rule that a slug registers once (DRR-CHN-11). Its description, icon, settings URL and error count stay at their keys (L151-L162, L169-L174, L181-L186). The interface's listing-status constants (not-applicable, sync-in-progress, sync-failed, synced) and its campaigns are named, not cited: the constants sit outside any function, which the key form for code requires.
- **The answers** to questions 1 and 2, the readings and the gaps say what WooCommerce holds. The record stays `varies`: its meanings are `differ`. A WooCommerce absence no longer counts toward that.
- **The channel scopes** are named with their row, DRA-EXT-30.

## Corrections after the whole review ([`review/whole.tsv`](../../review/whole.tsv), [`review/whole-corrections.tsv`](../../review/whole-corrections.tsv))

- **DRS-CHN-7 (archived) and DRS-CHN-8 (deleted)** added: BigCommerce's page 022 L71 lists them among the writable statuses of marketing, marketplace and pos channels, beside `connected` and `disconnected` (DRS-CHN-2, DRS-CHN-3). DR-MKS-1's DRS-MKS-7 and DRS-MKS-8 hold the storefront channel's (L70), the market's BigCommerce root. The 90-day restore of a deleted channel and the read-only `terminated` (L75-L76) are stated for any channel; DRS-MKS-9 and DRS-MKS-10 hold them, on the storefront.

## Shopify's not-held cells read again (part 5 of the not-held reading)

Each row's outcome, steps and note are in [`studies/class-model/domain/review/shopify-not-held-run5.tsv`](../../review/shopify-not-held-run5.tsv); where each row left `not held` was looked for, in [`studies/class-model/domain/review/not-held-reads-part5.tsv`](../../review/not-held-reads-part5.tsv). Every basis and `meanings` below is a reading, for the review.

- **Held as itself:** DRA-CHN-2 (the merchant adds a sales channel, `same`), DRF-CHN-2 (ChannelDefinition.channelName, the platform a sub-channel belongs to, `same`), DRF-CHN-17 (Channel.handle, unique within the shop, `differ`), DRF-CHN-9 (a pinned channel always shows in the admin's list, `differ`), DRR-CHN-4 (a channel the store isn't eligible for shows as Unavailable, `differ`). All `role`.
- **Held another way, `elsewhere in its model`:** DRF-CHN-19 and DRS-CHN-4, a product's resource feedback for a channel (ProductResourceFeedback.state; ResourceFeedbackState.REQUIRES_ACTION), not a status of the channel (`differ`).
- **Absent:** DRS-CHN-2, DRS-CHN-3, DRS-CHN-7, DRS-CHN-8: the Channel type has no status.
- **Held in another row:** DRR-CHN-7 (DRR-CHN-6, headless storefronts by plan), DRX-CHN-2 (DRX-CHN-1, the channel specification).
- **Not held:** DRR-CHN-1, DRR-CHN-2.

Read again in part 10 ([`studies/class-model/domain/review/shopify-not-held-run10.tsv`](../../review/shopify-not-held-run10.tsv); reading lines in [`not-held-reads-part10.tsv`](../../review/not-held-reads-part10.tsv)), each basis and `meanings` a reading: DRF-CHN-18 held as itself (Channel.resourceFeedback, the feedback AppFeedback uses to notify merchants of steps to set up an app; `role: woocommerce, shopify`, `differ`); DRF-CHN-5 held another way, `computed` (Channel.activeRegions, the regions where the channel is active, derived from its active product feeds; `differ` from a boolean); DRR-CHN-11 held as itself (Channel.handle, unique within the shop; `role: woocommerce, shopify`, `same`); DRS-CHN-1 held in another row, DRF-CHN-5. DRR-CHN-1 and DRR-CHN-2 stay not held.
