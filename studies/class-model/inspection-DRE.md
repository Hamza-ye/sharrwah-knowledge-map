# Inspection of the run sheets for custom data, discounts and the sales channel (14 December 2026)

**What was read**, at [`d82312ab`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/d82312abf6ab593f1ba21bfe285797a59e95d485) (HEAD of `capability-map`):
- the three sheets, [`briefs/DR-run-cnt.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cnt.md), [`DR-run-mkt.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-mkt.md), [`DR-run-chn.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-chn.md);
- the rules they complete: [`briefs/DR-domain.md`](briefs/DR-domain.md), and [`briefs/DR-domain-design.md`](briefs/DR-domain-design.md#3-what-a-row-holds) sections 3 and 4;
- their selections: `domain/select/{cnt,mkt,chn}.tsv`, `-parts.tsv` and `{cnt-CNT,mkt-MKT,chn-CHN}-statements.tsv`;
- for comparison, [`briefs/DR-run-cus.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cus.md) and [`inspection-DRD.md`](inspection-DRD.md);
- the rows already written, through `domain/*.tsv` and `domain/parts/*/` (the merged files hold every part row: fields 503, states 209, events 205, extension points 37, settings 145, rules 331, actors 251, qualities 64, in both), and the part folders' `notes.md` where a sheet's ownership line rests on them;
- [`discovery.tsv`](discovery.tsv), rows SC-1 to SC-4 and SC-24.
- **Beyond the list**, to settle three points: `domain/extract/skeleton/{zid,woocommerce,salla}.tsv` (where an item a sheet assigns sits outside the part's extract), [`domain/roles.tsv`](domain/roles.tsv) and the docstring of [`method/domain_merge.py`](../../method/domain_merge.py) (DRE-20).

**What was run.** With `python3 -I`, nothing written in the repository:
- `method/domain_extract.py --show <sel> --part-name <part>` for `cnt`/CNT, `mkt`/MKT and `chn`/CHN, into `/tmp/claude-0/s/175695490003/scratchpad/inspect-dre/`. Each exited 0.
- Counts of the statements files by `selected_by`, `cap_id`, `identifier`, platform and empty `cite_key`.
- Searches of the merged rows, the part notes and the extracts by key and by name (metafield, metaobject, `meta_data`, custom field, discount, coupon, offer, free shipping, channel, publication, listing).

**Marks.** Counts, ids and quotes are facts from those files and runs. Each judgement is marked *a reading*.

## Findings

| Id | Check | Severity | Sheet:line | In one line |
| --- | --- | --- | --- | --- |
| DRE-1 | 3 | blocking | `chn:19` | The SC-24 exclusion (marketplaces, the buyer app, the store's mobile app) takes out what the platforms list as their channels: every Salla channel entry selected, Shopify's `Channel` as Shopify describes it, BigCommerce's `marketplace` and `pos` types |
| DRE-2 | 3 | blocking | `chn:16` | BigCommerce's channel is DR-MKS-1's root by role, not DR-MKS-3's. The line leaves out the rows that already hold the channel's status, create and update events, plan limit and settings events (DRF-MKS-3, DRS-MKS-1, DRS-MKS-2, DRE-MKS-1, DRE-MKS-2, DRT-MKS-14, DRE-CFG-2, DRE-CFG-3, DRR-CFG-2 and others) |
| DRE-3 | 3 | should | `mkt:15` | DRF-ORD-6 is the order's discount total, and no row holds coupon lines. ORD left the order's coupon lines and coupon objects to the discount (DR-ORD-1 notes:146), and this line gives them back to the order. `wc_order_coupon_lookup` and Salla's `coupon.applied` are selected here but are the order's or cart's by this line |
| DRE-4 | 3 | should | `cnt:17`, `mkt:21`, `chn:20` | "Point to them" points to nothing for custom data: STO and EXT-B left metaobject and metafield permissions and scopes at their keys. Part of discounts and channels is also left at keys |
| DRE-5 | 2 | should | `cnt:9` | DR-CNT-1 and DR-CNT-2 each put two things a platform holds with ids of their own in one record (definition and value; type and entry). Neither is flagged, and "the definition is a relation of the value" contradicts the brief's meaning of a relation |
| DRE-6 | 2 | should | `mkt:9`; [`mkt.tsv`](domain/select/mkt.tsv) | The selection's `named_in` puts every coupon (Salla, Zid, WooCommerce, BigCommerce) in DR-MKT-2, but the sheet reads a coupon that carries its own terms in DR-MKT-1 |
| DRE-7 | 2 | should | `chn:9` | DR-CHN-2's definition ("the set of products and collections a channel offers") presumes one set per channel. Shopify's own `Publication` is "published to an app", with a connection of channels. The selection's header defines DR-CHN-2 differently |
| DRE-8 | 3 | should | `chn:15` | The resource publication's own fields (`publishDate`, `isPublished`) and four publication topics are given to "products", but CAT wrote none of them, and the selection gives them to DR-CHN-2 |
| DRE-9 | 3 | should | `chn:18` | DRF-INV-18 is a location's channels, not stock's. Rows that hold a channel are not named: DRF-CAT-61, DRR-STO-26 (the same Salla statement CHN's file holds), DRF-MKS-11, DRR-MKS-17, DRE-MKS-10 and DRA-INV-4. DRT-ORD-8's "channels" are notification channels |
| DRE-10 | 3 | should | `mkt:17` | "Free shipping is here", but Salla's free-shipping setting (SA-E-5935bc04) and WooCommerce's free shipping method are outside MKT's selection. ORD left them, so no one reads them |
| DRE-11 | 3 | should | `cnt:15`, `cnt:36` | The sheet assigns Zid's metafield and WooCommerce's `meta_data` to CNT, but neither is in CNT's extract, and the sheet doesn't say where they are read. The gaps leave out both, and Shopify's metafield type list |
| DRE-12 | 1 | should | `cnt:21-24`, `mkt:25-28`, `chn:24-27` | Nine of twelve questions have no "not stated" fallback. Four steer toward one platform's shape or offer a closed list |
| DRE-13 | 4 | should | `cnt:3`, `mkt:3,19`, `chn:3,19` | "Why it is read before GM" and the [`discovery.tsv`](discovery.tsv) pointers send the agent to a planning file that names plan gates and a decision's tests (SC-4: "the money decision's core passes E3 and E4"). The brief keeps the agent out of the plan |
| DRE-14 | 4 | should | all three (no line) | All three selections hold plan policies and feature flags (Zid `metafields`, `auto_discounts.free_shipping_and_delivery`, `zidpos.channels_allocation`; Salla `brand-sales-channels`, `coupon-affiliate`). CFG's sheet makes them CFG's, CAT wrote its own, and these sheets say nothing |
| DRE-15 | 5 | should | `mkt:34`; [`mkt.tsv`](domain/select/mkt.tsv) | Salla's identifier `/coupons` is its dashboard's whole Marketing section, and Shopify's `Discount` matched an editions heading. Of the 142 `identifier` statements, 94 are on 42 capabilities outside MKT, 76 of them through these two: cashback eligibility, affiliates, smart recommendations, donation reminders |
| DRE-16 | 1 | note | `chn:39` | "WooCommerce holds no core channel" states as a fact what the selection did not find. CHN's own file holds a WooCommerce "Sales channels" statement (WC-S-0759) |
| DRE-17 | 5 | note | `cnt:16` | Salla's `metadata` has three meanings across keys (custom-field groups at `/admin/v2/metadata/`, SEO on products, the `metadata.*` scope on countries, currencies and languages). Zid's `meta` holds more than "location and hierarchy" (DRR-CAT-12 cites download limits under it) |
| DRE-18 | 5 | note | [`mkt.tsv`](domain/select/mkt.tsv), [`cnt.tsv`](domain/select/cnt.tsv) | Salla's `specialoffers/{id}/states` is statistics (use counts and sales), not states. BigCommerce's selected page is store metafields only, so Q2 reads the store alone for BigCommerce |
| DRE-19 | 5 | note | `chn:39`; three selection headers | The CHN gap names a "channel listings reference page" the header doesn't. DRF-MKS-12 cites a "Channel listings" section on a held page. The three headers still say "A run sheet … is not written yet" and carry the old record definitions |
| DRE-20 | 4 | note | `DR-domain.md:7,30`; [`roles.tsv`](domain/roles.tsv) | The brief still gives "a channel, a discount" as things no record holds, and assumes one part per agent. [`roles.tsv`](domain/roles.tsv) covers no CNT, MKT or CHN hub |

---

## Check 3. Ownership

### DRE-1. Blocking: the SC-24 exclusion takes out the channels themselves

**File:** [`DR-run-chn.md:19`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-run-chn.md?plain=1#L19): "The platform's own buyer app, marketplaces, product feeds, selling between stores and the store's own mobile app (CM-CHN-002 to CM-CHN-006) are not this part's: [`discovery.tsv`](discovery.tsv) SC-24."

**Evidence** (facts):
- **Salla.** DR-CHN-1's only Salla identifier is `GET …/settings-center/settings/channels` ([`chn.tsv`](domain/select/chn.tsv)). Its entries, named in the identifier's own `named_in`, are `mobile, mahally, sallapoint, vendors, landing-pages`. CHN's statements label them:
  - SA-E-d3476f1d, "Store app (تطبيق المتجر)";
  - SA-E-111ee2b0, "Mahally (محلي) … in one marketplace";
  - SA-E-cecec8f7, "Salla Point (سلة بوينت) … in-person payments";
  - SA-E-4d98d899, "Souq Eljomla (سوق الجملة) … one marketplace".

  These are SC-24's own items: the store's mobile app, marketplaces, and selling between stores.
- **Shopify.** The extract's description of `Channel`: "A connection between a Shopify shop and an external selling platform … such as Amazon, eBay, Google, or a point-of-sale system". `ChannelDefinition` names "Instagram Shops … TikTok Live".
- **BigCommerce.** `create-channel.md`'s `type` enum is `pos`, `marketplace`, `storefront`, `marketing`. BC-S-0220: "A channel is anywhere a merchant sells their products. This encompasses headless storefronts, marketplaces, POS systems, and marketing platforms."
- **Zid.** `GET …/sales-channels` answers `{"id":"pos","name":"ZidPOS",…,"type":"internal"}` among others.

**Consequence** (*a reading*):
- An agent that obeys the line writes Salla's DR-CHN-1 cells `not held` and leaves out most of what Shopify and BigCommerce call a channel.
- An agent that writes them breaks the line.
- Either way, Q1's "its kind (… marketplace …)" can't be answered within it.

**Correction.** Replace line 19 with:
> "A channel's own entry in a platform's channels (its id, name, type, status, and what creates it) is DR-CHN-1's, whatever service it connects: a marketplace, a point of sale, the store's app. What a service itself holds (Mahally's or Souq Eljomla's own listings, orders and fees; the app builder; Salla Point's or ZidPOS's sales; product feeds' contents; Shopify's `ProductListing`) is not this part's (CM-CHN-002 to CM-CHN-006): name it in `notes.md` if it matters. Salla's channel entries are settings-center items, read as channels (the selecting agent's reading): say so in the record's root types. They are a different list from a product's `channels` (app, web; DRF-CAT-2). Don't join the two by their names."

### DRE-2. Blocking: BigCommerce's channel is already the market, and its rows aren't named

**File:** [`DR-run-chn.md:16`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-run-chn.md?plain=1#L16): "BigCommerce's channels as a market's web presence, its sites, its channel listings and its channel statuses are the markets' (DR-MKS-3, DRF-MKS-12, DRF-MKS-16, DRS-MKS-6 to DRS-MKS-10)."

**Evidence** (facts, `domain/*.tsv`):
- **The record.** DR-MKS-1's BigCommerce root is "a storefront channel: separate storefronts per region" ([`records.tsv`](domain/records.tsv)). DR-MKS-3's is "Sites" (042-docs). MKS's notes ([`parts/DR-MKS-1/notes.md:31`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/domain/parts/DR-MKS-1/notes.md?plain=1#L31)) say: "BigCommerce's channel has an id … but no channel schema is in the selection".
- **Rows that hold the BigCommerce channel and are not named:**

  | Row | Record | What it holds of the channel |
  | --- | --- | --- |
  | DRF-MKS-3 | DR-MKS-1 | the channel's `status` (`$.data[].status = "prelaunch"`) |
  | DRS-MKS-1, DRS-MKS-2 | DR-MKS-1 | `active` and `prelaunch` |
  | DRE-MKS-1 | DR-MKS-1 | `` `store/channel/created` `` "Fires when a channel is created using the control panel or the API." CHN's own statement BC-S-0225 is this sentence |
  | DRE-MKS-2 | DR-MKS-1 | `store/channel/updated`, with the fields that trigger it |
  | DRT-MKS-14 | DR-MKS-1 | "Storefronts that can be added", by plan. CHN's statement BC-E-ca497769 is this item |
  | DRR-MKS-2 | DR-MKS-1 | each country as its own storefront channel |
  | DRE-MKS-11 to DRE-MKS-13, DRT-MKS-22 | DR-MKS-3 | a channel's locales |
  | DRE-CFG-2, DRE-CFG-3, DRR-CFG-2 | DR-CFG-1 | a channel's settings, its events, and the global defaults a channel overrides |
- **What CHN's extract would add.** `create-channel.md`'s status enum adds `connected`, `disconnected` and `requires_action` to the six MKS wrote. Its `type` and `platform` are unwritten.

**Consequence** (*a reading*):
- Q1 ("its status") and CHN's statements lead to a second row for the channel's creation event and its `active`/`prelaunch` states. They would sit under other keys (a statement against a page), which the merge's same-key test passes.
- One BigCommerce object is the root of two records, and the sheet doesn't say how they divide.

**Correction.** Replace line 16 with:
> "BigCommerce's `Channel` is DR-MKS-1's root by role (its storefront channel as the market). It is also DR-CHN-1's root: say so in the record's root types. The rows MKS and CFG wrote on it stay: its status and its states (DRF-MKS-3; DRS-MKS-1, DRS-MKS-2, DRS-MKS-6 to DRS-MKS-10); its created and updated events (DRE-MKS-1, DRE-MKS-2); the storefronts a plan allows (DRT-MKS-14); a channel per country (DRR-MKS-2); its sites, listings and locales (DR-MKS-3, DRF-MKS-12, DRF-MKS-16, DRE-MKS-11 to DRE-MKS-13, DRT-MKS-22); and its settings (DRE-CFG-2, DRE-CFG-3, DRR-CFG-2). Point to them. Write here only the channel's items those rows don't hold: its `type`, `platform`, `external_id`, its other statuses (`connected`, `disconnected`, `requires_action`) and any other event."

### DRE-3. Should: the order's coupon lines are owned by no one, and two selected items are the order's

**File:** [`DR-run-mkt.md:15`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-run-mkt.md?plain=1#L15): "How a discount lands on the order is the order's: its allocations and coupon lines (DRF-ORD-6, DRF-ORD-64) and Salla's `order.coupon.updated` (DRE-ORD-10). Point to them; write here only what the discount's own records state."

**Evidence** (facts):
- **DRF-ORD-6** is "the order's discounts", a money total: `Order.totalDiscountsSet`, Salla `amounts.discounts`, WooCommerce `discount_total`. It holds no allocation and no coupon line.
- **DRF-ORD-64** is "the discount on the line": `LineItem.totalDiscountSet; LineItem.discountAllocations`. It holds the allocations, so it is correct.
- **No row** holds WooCommerce's `coupon_lines`, Shopify's `Order.discountApplications` or `discountCodes`, or Salla's or Zid's coupon object on the order. A search of all merged files for these keys finds 0.
- [`parts/DR-ORD-1/notes.md:146`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/domain/parts/DR-ORD-1/notes.md?plain=1#L146): "The discount, tax and gift-card records (the run sheet's): … WooCommerce's coupon and tax lines; Salla's and Zid's coupon objects." ORD left them to the discount. DRF-ORD-72 holds only the kind of a WooCommerce line.
- **Selected here, but the order's or the cart's by this line:**
  - `woocommerce table wc_order_coupon_lookup` ([`mkt.tsv`](domain/select/mkt.tsv): "the coupons each order used, and the discount each gave"), for DR-MKT-2;
  - `salla topic coupon.applied`, for DR-MKT-2. Its statements: SA-E-f9821a19, under "Cart Events": "Triggered when a coupon is applied to an order"; SA-E-7c5a9bdc, in the "Cart" table. The same header leaves Salla's "cart coupon operations … (the cart's, DR-ORD-3)".

**Consequence** (*a reading*):
- ORD points the order's coupons to the discount, and MKT points them back to the order, so they are written nowhere.
- The agent must break either the line or the selection on two identifiers.

**Correction.** Replace line 15 with:
> "What ORD wrote stays: the order's discount total (DRF-ORD-6), the line's discount and Shopify's `DiscountAllocation` (DRF-ORD-64), and Salla's `order.coupon.updated` (DRE-ORD-10). Point to them. ORD left the order's own coupon items (WooCommerce's `coupon_lines`, Shopify's `Order.discountApplications` and `discountCodes`, Salla's and Zid's coupon on the order; DR-ORD-1's notes) to this part. Don't write them in ORD's folders. From the discount's side, write the relation a discount's own records state to the orders it was used on (WooCommerce's `wc_order_coupon_lookup`, Zid's coupon `orders`), and name the order-side items in `notes.md` for ORD. Salla's `coupon.applied` reports a coupon applied to a cart or order: write it as DR-MKT-2's event only if its source names the coupon as what changed. Otherwise name it in `notes.md` as the cart's (DR-ORD-3)."

### DRE-4. Should: the permission and scope pointers point to rows that don't exist

**Files:**
- [`DR-run-cnt.md:17`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-run-cnt.md?plain=1#L17): "The staff permissions on custom data are the store's (DR-STO-4), and the app scopes the app installation's (DR-EXT-5): point to them."
- `mkt:21` and `chn:20` say the same.

**Evidence** (facts):
- **Custom data.**
  - [`parts/DR-STO-4/notes.md:24`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/domain/parts/DR-STO-4/notes.md?plain=1#L24), "Left at their keys, by rule": "files and metaobjects".
  - [`parts/DR-EXT-5/notes.md:86`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/domain/parts/DR-EXT-5/notes.md?plain=1#L86), Shopify left at the list's key: "metaobjects". `:87`, Salla left at keys: "`metadata.*` … (no record of this round)". `:88`, BigCommerce left: "metafields".
  - No actor row names a metafield or metaobject permission. DRA-EXT-55 and DRA-EXT-56 mention metaobjects only inside Storefront and customer scopes.
  - CNT's own statements hold the lists' entries: Shopify `METAOBJECT_DEFINITIONS_VIEW`, `_EDIT`, `_DELETE`; Zid `metafields.manage`, `metafields.view`; BigCommerce `store_metafield_write`, `store_metafield_write_all`.
- **Discounts.**
  - Staff permissions: written (DRA-STO-24, DRA-STO-44, DRA-STO-120, DRA-STO-121; the rule DRR-STO-25). Their `action` cells still say "no record of this round holds them".
  - Scopes: DRA-EXT-44 holds Shopify's alone. Salla's `specialoffers.*` and Zid's coupon and bundle-offer scopes stay at keys (`DR-EXT-5/notes.md:87,89`).
- **Channels.** DRA-STO-110 ("installs and manages apps and channels") and DRA-EXT-30 are written. BigCommerce's "read-only channel scopes" and the point-of-sale and Mahally permissions stay at keys ([`DR-STO-4/notes.md:24`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/domain/parts/DR-STO-4/notes.md?plain=1#L24), [`DR-EXT-5/notes.md:88`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/domain/parts/DR-EXT-5/notes.md?plain=1#L88)).

**Consequence** (*a reading*): the brief tells the agent to "name the permission by its platform's key, and say its row is STO's or EXT-B's". For custom data no such row exists, so a reader following the pointer finds nothing.

**Correction.** Name what exists, and what is left:
- CNT: "STO and EXT-B left the permissions and scopes on metafields and metaobjects at their keys (DR-STO-4's and DR-EXT-5's notes). Answer 'who may' from your own evidence by key, write no permission row, and list the keys in `notes.md` for STO and EXT-B to add."
- MKT: "Staff: DRA-STO-24, DRA-STO-44, DRA-STO-120, DRA-STO-121 and DRR-STO-25. Scopes: DRA-EXT-44 (Shopify). Salla's `specialoffers.*` and Zid's coupon and bundle-offer scopes were left at their keys: name them in `notes.md`."
- CHN: "DRA-STO-110 and DRA-EXT-30. BigCommerce's read-only channel scopes and the point-of-sale permissions were left at their keys."

Separately (the coordinator's, not the agent's): after these runs, have STO and EXT-B add the custom-data rows, and correct the stale `action` text of DRA-STO-120 and DRA-STO-121.

### DRE-8. Should: the resource publication and four topics fall between CAT and CHN

**File:** [`DR-run-chn.md:15`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-run-chn.md?plain=1#L15): "A product's or a collection's own availability on a channel, and the publish events, are products' (DRF-CAT-2, DRF-CAT-42, DRE-CAT-5 to DRE-CAT-8, DRE-CAT-21). Point to them."

**Evidence** (facts):
- **The relations are written.** DRF-CAT-2 is `Product.resourcePublicationsV2` and DRF-CAT-42 is `Collection.resourcePublicationsV2`.
- **The resource publication's own fields are not.** `ResourcePublicationV2.publishDate` ("The date that the resource publication was or is going to be published") and `.isPublished` are in no row: 0 hits in fields and states. CAT's notes list `ResourcePublicationV2` only as one hop away.
- **The selection gives it to CHN.** [`chn.tsv`](domain/select/chn.tsv) gives `ResourcePublicationV2`, `ResourcePublication` and `Publishable` to DR-CHN-2.
- **Four topics are unwritten.** Of the seven publication topics in CHN's extract, CAT wrote three: `product_publications/create` (DRE-CAT-6), `/delete` (DRE-CAT-7) and `collection_publications/create` (DRE-CAT-21). `product_publications/update`, `collection_publications/update`, `collection_publications/delete` and `channels/delete` are in no row.

**Consequence** (*a reading*): Q3's "any schedule" rests on `publishDate`. Read literally, line 15 makes it "the product's own availability", which CAT didn't write and CHN may not write.

**Correction.**
> "The product's and collection's relations to their publications (DRF-CAT-2, DRF-CAT-42) and the publish events CAT wrote (DRE-CAT-5 to DRE-CAT-8, DRE-CAT-21) stay CAT's: point to them. The resource publication's own fields (Shopify's `ResourcePublicationV2.publishDate` and `.isPublished`, `ResourcePublication`, `Publishable`), and the publication and channel topics no row holds (`product_publications/update`, `collection_publications/update` and `/delete`, `channels/delete`), are this part's: DR-CHN-2's, or DR-CHN-1's for `channels/delete`."

### DRE-9. Should: the "channel on other records" line misnames one row and leaves out six

**File:** [`DR-run-chn.md:18`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-run-chn.md?plain=1#L18): "The channel on other records is theirs: the order's (DRF-ORD-38), stock's (DRF-INV-18), the customer's (DRF-CUS-41), the payment's (DRF-EXT-9) and the market's (DRF-MKS-2)."

**Evidence** (facts):
- **Misnamed.** DRF-INV-18 is on DR-INV-2, the location: "the sales channels the place serves" (Zid `InventoryLocation.channels`). It is not stock.
- **Not named:**
  - DRF-CAT-61, "the brand's channels" (Salla `Brand.channels`);
  - DRR-STO-26, a role's view of orders limited by sales channel. Its Salla cell cites "العرض حسب قناة البيع". CHN's statement SA-E-32a569b0 (`selling_channel`, "العرض حسب قناة البيع") is the same item;
  - DRF-MKS-11, DRR-MKS-17 and DRE-MKS-10, the price list assigned to a channel. Q4 asks about "prices" per channel;
  - DRA-INV-4, Zid's stock log naming the dashboard as the channel.
- **A different sense of the word.** DRT-ORD-8, "the channels through which a customer is told of a status change", uses "channel" for notification channels, not sales channels.

**Correction.**
> "The channel on other records is theirs: the order's (DRF-ORD-38), a location's (DRF-INV-18), the customer's (DRF-CUS-41), a payment profile's (DRF-EXT-9), the market's conditions (DRF-MKS-2), a brand's (DRF-CAT-61), a price list's assignment (DRF-MKS-11, DRR-MKS-17, DRE-MKS-10), a stock movement's (DRA-INV-4), and a role's order view (DRR-STO-26). Point to them. DRT-ORD-8's channels are notification channels: don't join them."

### DRE-10. Should: free shipping is "here", but two of its items are outside the selection

**File:** [`DR-run-mkt.md:17`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-run-mkt.md?plain=1#L17): "Free shipping as a kind of discount is here (DR-ORD-9's notes left it to the discount)."

**Evidence** (facts):
- [`parts/DR-ORD-9/notes.md:53`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/domain/parts/DR-ORD-9/notes.md?plain=1#L53) names what was left: "Salla's free-shipping pages and flags, Zid's `auto_discounts.free_shipping_and_delivery`, WooCommerce's free shipping method". `:70`: "Salla's free-shipping setting (`SA-E-5935bc04`) is left as the discount's".
- **SA-E-5935bc04** ("Free shipping (الشحن المجاني) … Enable free shipping based on the rules you set") is in [`ord-ORD-B-statements.tsv`](domain/select/ord-ORD-B-statements.tsv) (CM-SHP-001), and in 0 rows of [`mkt-MKT-statements.tsv`](domain/select/mkt-MKT-statements.tsv).
- **WooCommerce's free shipping method** is in no MKT extract row. The extract's 18 free-shipping rows are coupons' `free_shipping` flags (Salla, Zid, WooCommerce) and Shopify's free-shipping discount types.
- **Zid's policy** is in MKT's statements (ZD-E-30ea2e9b).

**Consequence** (*a reading*): the brief lets a cell say only what the part's extract and statements hold. So the two items ORD handed over are read by neither part.

**Correction.** Either:
- add SA-E-5935bc04 (and the WooCommerce free shipping method's key, if a reader holds it) to the selection before the run; or
- write: "Free shipping as a discount's kind or flag is here (Shopify's free-shipping discounts; the coupons' `free_shipping`). Salla's free-shipping rules (SA-E-5935bc04, in ORD-B's statements) and WooCommerce's free shipping method are outside this selection: name them in `notes.md`."

### DRE-11. Should: two items the sheet assigns are outside CNT's extract, and the gaps don't say so

**Files:**
- [`DR-run-cnt.md:15`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-run-cnt.md?plain=1#L15): "WooCommerce's `meta_data` on its records: write the mechanism here (DR-CNT-1)…"
- `:36`, the gaps.

**Evidence** (facts):
- **The extract has neither.** CNT's extract has 0 WooCommerce rows and no Zid metafield type.
- **Zid.** [`cnt.tsv`](domain/select/cnt.tsv)'s header: Zid's `ProductMetaFieldObject` "is held only inside the product pages 013 and 056 … the reading agent cites it at CAT's extract rows". It is in [`extract/skeleton/zid.tsv`](domain/extract/skeleton/zid.tsv) (`POST /v1/products/ ProductMetaFieldObject`, `ProductItemObject.metafields`, "List of custom metafields associated with the product."). The sheet never names it, and no row holds it.
- **WooCommerce.** `meta_data` is in [`extract/skeleton/woocommerce.tsv`](domain/extract/skeleton/woocommerce.tsv) (26 rows: customers, orders, line items, refunds). DRF-CUS-30 already holds the customers' rows.
- **Shopify.** The header also names Shopify's `admin-metafield-types` list as unread. The extract holds `MetafieldDefinitionType` but not the list of types.
- **The gaps** (`:36`) name only the BigCommerce page and the WooCommerce controller.

**Consequence** (*a reading*): the brief's step 5 lets the agent search the skeleton before writing `not held`, but nothing tells it these two items are there. Q1 ("its type") will read Shopify's type list as not held without saying why.

**Correction.** Add to line 15:
> "WooCommerce's `meta_data` is read in [`extract/skeleton/woocommerce.tsv`](domain/extract/skeleton/woocommerce.tsv) (DRF-CUS-30 holds the customer's). Zid's product metafield (`ProductMetaFieldObject`) is read in [`extract/skeleton/zid.tsv`](domain/extract/skeleton/zid.tsv) or in CAT's extract (`--show cat --part-name CAT`), pages 013 and 056."

And add to the gaps:
> "Zid's metafield is held only in the product pages (above); Shopify's list of metafield types (`admin-metafield-types`) is read by no reader."

## Check 2. The records

### DRE-5. Should: two identities in one record, unflagged

**File:** [`DR-run-cnt.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-run-cnt.md?plain=1#L9).
- "DR-CNT-1 the custom field: its definition and its value, on the records it is attached to (the definition is a relation of the value where a platform keeps them apart)".
- "DR-CNT-2 the custom record type and its entries".

**Evidence** (facts, the extract):
- **Shopify** keeps each pair apart, each with an id: `MetafieldDefinition` (18 rows) and `Metafield` (20); `MetaobjectDefinition` (17) and `Metaobject` (18). Separate topics exist for definitions (`metafield_definitions/*`) and entries (`metaobjects/*`).
- **Salla** holds a group (`$.data.id`), its fields (`$.data.fields[].id`, `type`), and values per record (`metadata/values/order/{id}`).
- **The brief** ([`DR-domain.md:15`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-domain.md?plain=1#L15)): a record is "a thing at least one platform stores with its own identity … The run sheet names any record that is a grouping". `:28`: "A field that points to a record of another hub is a field of kind relation".
- **The discount sheet** splits the same shape: DR-MKT-2 is "the code … where a platform holds it apart from its discount".

**Consequence** (*a reading*):
- "A relation of the value" asks for a relation inside one record, which the brief doesn't define.
- The definition's own fields (type, validations, access: Q1) have no stated home.
- Rows may join a definition's key with a value's key under one item.

**Correction.** One of:
- **(a)** Split, as MKT does: "DR-CNT-1 the custom field's definition; DR-CNT-3 the custom field's value, on the records it is attached to, with a relation to its definition where a platform keeps one (WooCommerce's `meta_data` has none); DR-CNT-2 the custom record type; DR-CNT-4 its entries."
- **(b)** Keep the records, and say so: "each holds both of a platform's types as its root types. A value's link to its definition is a field of kind relation naming the platform's type (`MetafieldDefinition`). A row joins a definition's item only with a definition's item, and a value's only with a value's."

### DRE-6. Should: the selection puts every coupon in DR-MKT-2

**Files:** [`DR-run-mkt.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-run-mkt.md?plain=1#L9) against [`mkt.tsv`](domain/select/mkt.tsv).

**Evidence** (facts):
- **The sheet.** DR-MKT-1: "a coupon that carries its own terms is read here". DR-MKT-2: "the code a buyer enters, where a platform holds it apart from its discount".
- **The selection.** [`mkt.tsv`](domain/select/mkt.tsv)'s `named_in` gives DR-MKT-2 to Salla `GET /coupons/{coupon_id}`, `POST /coupons`, Zid pages 017 and 036 and its coupons answer, `WC_REST_Coupons_Controller`, WooCommerce's four coupon topics, and BigCommerce's `marketing.md`.
  - The extract shows these coupons carry terms: Salla's and Zid's `free_shipping`, WooCommerce's `discount_type`, and Zid's `applying_method` AUTOMATIC.
- **The header** still defines DR-MKT-2 as "the discount code or coupon", and says "which of DR-MKT-1 and DR-MKT-2 each serves is for the reading agent".

**Consequence** (*a reading*): the agent reads its identifiers first (brief step 1), and each begins with a record. Coupons with terms would land in DR-MKT-2 against the sheet.

**Correction.** Add to the sheet after the table:
> "The selection's `named_in` record prefixes for coupons are superseded: a coupon that carries its own terms is DR-MKT-1's; DR-MKT-2 holds a code with its own identity apart from its discount (Shopify's `DiscountRedeemCode`; Salla's group coupon's child codes, `GET /coupons/codes`, if their records hold no terms of their own)."

Or correct the prefixes in [`mkt.tsv`](domain/select/mkt.tsv).

### DRE-7. Should: DR-CHN-2's definition presumes one set per channel

**File:** [`DR-run-chn.md:9`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-run-chn.md?plain=1#L9): "DR-CHN-2 the publication: the set of products and collections a channel offers, where a platform holds it with its own identity".

**Evidence** (facts, the extract):
- `Publication`: "A group of products and collections that are published to an app. Each publication manages which products and collections display on its associated `Channel`."
- `Publication.channels` is "ChannelConnection", "The channels associated with the publication". `Publication.catalog` is "The catalog associated with the publication".
- [`chn.tsv`](domain/select/chn.tsv)'s header defines DR-CHN-2 as "a product's or collection's availability on a channel": a different thing.

**Consequence** (*a reading*): "a channel offers" fixes a one-to-one cardinality that Shopify's own schema doesn't state. The brief writes cardinality "only as a source states it".

**Correction.**
> "DR-CHN-2 the publication: a group of products and collections published together, held with its own identity (Shopify's `Publication`; any other platform's where its records hold one). Its relations to channels, apps and catalogs are written as its records state them."

Correct the selection's header to match (see DRE-19).

## Check 1. Presupposition and steering

### DRE-12. Should: questions without a fallback, and four that steer

The brief's general sentence ("What the records rarely state", [`DR-domain.md:80`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-domain.md?plain=1#L80)) covers states, moves, actors and cardinality. It doesn't cover the questions' own lists.

| Sheet:line | Quoted | What is wrong | Correction (exact words) |
| --- | --- | --- | --- |
| `cnt:21` Q1 | "its definition (its name or key, its type, its validations, the records it may be attached to, who may read it)" | The list is Shopify's `MetafieldDefinition` (`validations`, `access`). Salla's group shows `entity`, `visible`, `scopes`, `fields[].type`; Zid's `name`, `slug`, `data_type`. "Who may read it" invites a permission row, which the brief gives to STO and EXT-B. No fallback | "What does a custom field hold: what each platform's definition holds, as its own fields name them, and its value? Where a platform's definition states who may read it, that is a field of the definition, not a permission. How does each platform hold the definition and the value, together or apart? Where the records state an item for no platform, 'not stated'." |
| `cnt:22` Q2 | "Which records can carry custom data, on each platform?" | No fallback. For BigCommerce the selection reaches only store metafields (DRE-18) | Append: "as each platform's records state it (an owner type list, an entity field, a schema's `meta_data`); where none is selected, 'not held', not 'none'." |
| `cnt:24` Q4 | "does another platform hold one?" | No fallback; invites "no" from silence | "…does another platform's selection reach one? Where none does, 'not held'; 'absent' only by a complete list." |
| `mkt:25` Q1 | "its conditions (minimums, the items and buyers it applies to, dates, usage limits)" | No fallback | Append: "Where a platform's records state none of these, 'not stated' for that platform." |
| `mkt:26` Q2 | "and how many codes one discount has" | A cardinality, which the brief writes only as stated | "…and how many codes one discount may have, where a record or a statement states it; otherwise 'not stated'." |
| `mkt:28` Q4 | "A discount's states, and what moves it between them; who creates and changes discounts; the events that report them." | No fallback | Append: "Write a state, a move, an actor or an event only where a record or a statement holds it; otherwise 'not stated'." |
| `chn:24` Q1 | "its kind (online store, point of sale, marketplace, app), its status, and what it relates to (the store, its catalog, its markets, its orders)" | The kinds are close to BigCommerce's `type` enum and Shopify's examples, offered as the class's list. The relations are offered before any is read. No fallback | "What does a sales channel hold: its kind, as each platform names its kinds; its status; and the relations its records state? Where none is stated, 'not stated'." |
| `chn:25` Q2 | "Who creates a channel: the platform, an app, the merchant?" | A closed list, no fallback | "Who do the records state creates a channel? Where none states it, 'not stated'." |
| `chn:26` Q3 | "a publication with its own identity, or a field on the product; and any schedule" | Offers two shapes only. No fallback for the schedule | "How do the records state products and collections are made available on a channel, and with what schedule? Where none states a schedule, 'not stated'." |
| `chn:27` Q4 | "What other records the rows already read hold per channel: orders, stock, prices, customers." | Presumes each holds one. "Stock" points at DRF-INV-18, a location's (DRE-9) | "Which rows already written hold a channel on another record (DRE-9's list)? Where none does for a record, say so." |

CNT Q3 and MKT Q3 have their fallbacks.

### DRE-16. Note: "WooCommerce holds no core channel"

**File:** [`DR-run-chn.md:39`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-run-chn.md?plain=1#L39).

**Evidence.**
- The selection's header gives this as the selecting agent's reading ("its cell for CM-CHN-001: a Marketplace category only").
- CHN's statements hold WC-S-0759, "Sales channels" (WC-C-110, `all platforms (b')`).
- The brief: "Where a platform's cells are `not held` because none of its statements was selected, say that, not that the platform holds nothing."

**Correction.** "The selection found no WooCommerce channel resource (the selecting agent's reading; one statement, WC-S-0759, names 'Sales channels'). Its cells say what its extract and statements hold."

## Check 4. Coherence with the brief

### DRE-13. Should: "Why it is read before GM" and the [`discovery.tsv`](discovery.tsv) pointers

**Files:**
- `cnt:3`, `mkt:3`, `chn:3`: "Why it is read before GM: [`studies/class-model/discovery.tsv`](discovery.tsv), SC-n (the founder's go of 14 December)";
- `mkt:19`: "… [`discovery.tsv`](discovery.tsv) SC-4";
- `chn:19`: "… SC-24".

**Evidence.**
- [`DR-domain.md:3`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-domain.md?plain=1#L3): "Read only this brief and the files it names: nothing in the plan, the reports or the founder's files steers your reading."
- `:84`: no row or note names "the founder, a decision by number, the plan's gates".
- The rows the sheets point to carry:
  - `could_change`, the decisions each row could change. SC-1: "every core record's shape …; a module (the definitions)";
  - the gate (`when`: "before GM");
  - SC-4's note: "the money decision's core passes E3 and E4 without it".
- [`DR-run-cus.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-cus.md), which has run, has no such line.

**Consequence** (*a reading*): the line sends the agent to a planning file that tells it which decisions its rows feed, which is the steering the brief excludes. It also brings plan words into what the agent may echo in `notes.md`.

**Correction.**
- Delete the "Why it is read before GM" sentence from all three sheets.
- `mkt:19`: "Cashback (CM-LOY-003) is not this part's: leave it, and name it in `notes.md` if it matters."
- `chn:19`: as DRE-1, without the [`discovery.tsv`](discovery.tsv) reference.

### DRE-14. Should: plan policies and feature flags have no owner in these sheets

**Evidence** (facts):
- **CNT's statements:** Zid `metafields` and `products.metafields` (Growth); Salla's `/products/options/custom-fields` gate (`team, special`); Shopify `metaobjects.enabled`.
- **MKT's:** Zid `auto_discounts.free_shipping_and_delivery` (ZD-E-30ea2e9b) and `affiliate_marketing.discount` (ZD-E-cc3a7f0a); Salla `coupon-affiliate` (SA-E-bc3eeeb0).
- **CHN's:** Zid `zidpos.channels_allocation` (ZD-E-f79b3fc9) and `zidpos.product_channels` (ZD-E-01e10a1f); Salla `brand-sales-channels` (SA-S-3513) and `instagram-api` (SA-S-2962).
- **The rule.** [`DR-run-cfg.md:14`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-run-cfg.md?plain=1#L14) gives "`user.store.subscription` with its plan policies" to DR-CFG-2, and `:16` "Zid's other flags are CFG's". [`DR-run-ord.md:23`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-run-ord.md?plain=1#L23): "A plan policy or feature flag that names cash on delivery is DR-CFG's: name it in `notes.md`."
- **What CFG did.** It left them: [`parts/DR-CFG-2/notes.md:21`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/domain/parts/DR-CFG-2/notes.md?plain=1#L21) ("Most are Zid's plan policies (633)") and [`DR-CFG-3/notes.md:21`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/domain/parts/DR-CFG-3/notes.md?plain=1#L21) ("Zid's 80 flags").
- **What CAT did.** It wrote its own as rules: DRR-CAT-35 cites Zid's `products.brands`; DRR-CAT-2, -3, -6, -23, -27 and -30 are the same kind.

**Consequence** (*a reading*): the agents have two precedents and no line, so the same kind of item lands in two places.

**Correction.** One line in each sheet, the coordinator's choice:
- **(a)** "A plan policy or feature flag that gates this record's items is written here as a rule of kind `bound` (as DRR-CAT-35), its key cited; CFG left them at its keys."
- **(b)** "…is DR-CFG's: name it in `notes.md`."

### DRE-20. Note: three lines this round outgrows

- **The brief's examples.** [`DR-domain.md:30`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-domain.md?plain=1#L30): "A thing that no record of your run holds (a channel, a discount, a tax, a gift card)". Channels and discounts now have records. *A reading:* harmless for these agents, but misleading for any later run. Write "(a tax, a gift card)".
- **One agent, two parts.** `mkt:11` and `chn:11` give one agent two parts and two hubs. [`DR-domain.md:7`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-domain.md?plain=1#L7) says the starting message names "your part". Write "your part or parts" there, or have the starting message name both.
- **Roles** (beyond the list). [`domain/roles.tsv`](domain/roles.tsv)'s `applies_to` names no CNT, MKT or CHN hub. The merge's docstring: "a row no role covers counts every holder, as before". So these hubs' statuses count every holder, including WooCommerce, which the other hubs' role "how a platform-operated service runs stores" excludes. A ruling on the three hubs' role belongs before the merge, not before the run.

## Check 5. The selections

### DRE-15. Should: two identifiers select 94 statements on other capabilities

**Evidence** (facts, [`mkt-MKT-statements.tsv`](domain/select/mkt-MKT-statements.tsv)):
- **The count.** 142 rows are selected by `identifier`. 48 are on MKT's five capabilities. 94 are on 42 others, and 76 of those come from two identifiers.
- **Salla's `/coupons`** (from `GET /coupons/{coupon_id}` and the others) selected 84 rows, 67 of them outside MKT's capabilities. Salla's dashboard path `/coupons` is its whole Marketing section (SA-E-3ce1e9ff: "section: Marketing (التسويق) [coupons] … path: /coupons"). The rows include:
  - cashback eligibility, CM-LOY-003 (SA-E-4ebd1706, SA-E-4e92a64e), which `mkt:19` excludes;
  - affiliate marketing, CM-MKT-014 (11 rows, among them SA-E-348b0584, the commission period);
  - smart recommendations and cross-sell, CM-MKT-023 and CM-AIA-001;
  - donation reminders, CM-SEL-007;
  - the partners portal's route pattern (SA-E-63fbb433, 27 rows on 22 capabilities).
- **Shopify's `Discount`** (from the functions schema's `Discount`) selected 9 rows outside MKT's capabilities. They are the Winter 2024 edition's heading "Discount/Fulfillment/Marketing APIs" over unrelated items: Web Pixels, Visitor API, cancelling orders.
- **The Measures line** (`mkt:34`) counts 142 with no word on this. The estimate's 10 thousand a statement counts them too.

**Consequence** (*a reading*): the brief tells the agent to read whole every statement that states a rule, condition, state or actor. Affiliate commissions and cashback eligibility would be read as the discount's, against `mkt:19`.

**Correction.** Either:
- re-run the selection with Salla's `/coupons` matched only in its operations and webhook lists, not as a dashboard path, and `Discount` in code form only; or
- add to `mkt:40`: "94 of the 142 `identifier` statements are on capabilities outside this part, most from Salla's dashboard path `/coupons`, which is its Marketing section (affiliates, cashback eligibility, recommendations). Cite one only where it states a discount's or a coupon's own item."

### DRE-17. Note: Salla's `metadata` and Zid's `meta`

**File:** [`DR-run-cnt.md:16`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/briefs/DR-run-cnt.md?plain=1#L16).

**Evidence** (facts):
- **Salla uses the word three ways:**
  - the custom-field groups at `GET api.salla.dev/admin/v2/metadata/{id}`, DR-CNT-1's own identifier: `"entity":"order"`, `fields[].type`;
  - `ProductDetails.metadata.title`/`.description`, the SEO, which the line excludes;
  - the scope `metadata.read`, stated on `GET /countries`, `/currencies`, `/languages` and `/seo` (skeleton).
- **Zid's `ProductItemObject.meta`** is described as "Additional product metadata, including location and product hierarchy information". DRR-CAT-12 cites `$.results[].meta.download_limit` and `meta.expiration_period` under it.

**Consequence** (*a reading*):
- An agent that excludes Salla's `metadata` by name may drop its own identifier.
- An agent looking for a custom-data scope may take Salla's `metadata.*` by its name.

**Correction.**
> "Salla's custom-field groups (`/admin/v2/metadata/…`) are DR-CNT-1's. Salla's product, brand and category `metadata` (the SEO title, description and URL) is not custom data: write no row. Salla's `metadata.*` scope is stated on countries, currencies, languages and SEO, not on the custom-field groups: don't take it for theirs by its name. Zid's `ProductItemObject.meta` ('including location and product hierarchy information'; CAT cites download limits under it, DRR-CAT-12) is not custom data."

### DRE-18. Note: two identifiers whose words mislead

- **Salla's `specialoffers/{id}/states`.** [`mkt.tsv`](domain/select/mkt.tsv): `GET api.salla.dev/admin/v2/specialoffers/{id}/states`, "an offer's use counts and sales". The path word is not a state. Add to `mkt:18`: "Salla's `specialoffers/{id}/states` answers use counts and sales, not states."
- **BigCommerce's page.** [`cnt.tsv`](domain/select/cnt.tsv): `store-information/v3.md` is "store metafields" (BC-S: "Store metafields allow you to attach a metafield to the store itself"). BigCommerce's statement "store/metafield/created* | Fires when a new metafield on any object is created" has no cite key. Q2 for BigCommerce reaches only the store. Add to the gaps: "BigCommerce's metafields on other records (products, orders, customers) are on pages this selection doesn't hold."

### DRE-19. Note: the CHN gap line, and the stale headers

- **The CHN gap.** `chn:39`: "BigCommerce's channel listings reference page is not held". [`chn.tsv`](domain/select/chn.tsv)'s header names two other gaps: the `channel-catalog` structure ("19 entries; no list reader") and the guide `channel-events.md`. [`matrix.tsv`](domain/matrix.tsv) holds the channels page 022-docs, and DRF-MKS-12 cites its "Channels > Channel listings" section. Write: "BigCommerce's `channel-catalog` structure has no list reader, its channel events guide can't be selected, and its channels page (022-docs, with a 'Channel listings' section, DRF-MKS-12) is MKS's."
- **The headers.** [`cnt.tsv:3`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/domain/select/cnt.tsv?plain=1#L3), [`mkt.tsv:3`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/domain/select/mkt.tsv?plain=1#L3) and [`chn.tsv:3`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/c23cf68cc13c0bf5c5fa534e3323cdda464ce1b1/studies/class-model/domain/select/chn.tsv?plain=1#L3) still read "A run sheet for … is not written yet". [`mkt.tsv`](domain/select/mkt.tsv) defines DR-MKT-2 as "the discount code or coupon" (DRE-6), and [`chn.tsv`](domain/select/chn.tsv) defines DR-CHN-2 as "a product's or collection's availability on a channel" (DRE-7). Bring them to the sheets' definitions, as DRC-20 did for the earlier selections.

## Counts

| Check | Findings | Blocking | Should | Note |
| --- | --- | --- | --- | --- |
| 1. Presupposition and steering | 2 (DRE-12, DRE-16) | 0 | 1 | 1 |
| 2. The records | 3 (DRE-5, DRE-6, DRE-7) | 0 | 3 | 0 |
| 3. Ownership | 8 (DRE-1, DRE-2, DRE-3, DRE-4, DRE-8, DRE-9, DRE-10, DRE-11) | 2 | 6 | 0 |
| 4. Coherence with the brief | 3 (DRE-13, DRE-14, DRE-20) | 0 | 2 | 1 |
| 5. The selections | 4 (DRE-15, DRE-17, DRE-18, DRE-19) | 0 | 1 | 3 |
| **All** | **20** | **2** | **13** | **5** |

By sheet: CHN 9 (DRE-1, 2, 7, 8, 9, 16, 19, and parts of 12 and 13); MKT 6 (DRE-3, 6, 10, 15, 18, and parts of 12 and 13); CNT 5 (DRE-5, 11, 17, and parts of 12 and 13). DRE-4, DRE-14 and DRE-20 concern all three.

## What held

- **Measures.** All counts match the files at [`d82312ab`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/d82312abf6ab593f1ba21bfe285797a59e95d485):

  | Part | Extract rows | Statements | id / rw / b′ | No key |
  | --- | --- | --- | --- | --- |
  | CNT | 258 | 85 | 53 / 15 / 17 | 2 |
  | MKT | 1,700 | 424 | 142 / 216 / 66 | 5 |
  | CHN | 185 | 80 | 11 / 34 / 35 | 1 |

  The formula gives 11, 17 and 11 million, as stated.
- **Ids the sheets name.** Every id named exists. These hold what their line says: DRF-CUS-30, DRF-CAT-34, DRF-ORD-64, DRE-ORD-10, DRF-MKS-10, DRF-CAT-2, DRF-CAT-42, DRE-CAT-5 to DRE-CAT-8, DRE-CAT-21, DRF-MKS-12, DRF-MKS-16, DRS-MKS-6 to DRS-MKS-10, DRF-ORD-38, DRF-CUS-41, DRF-EXT-9, DRF-MKS-2. Wrong as described: DRF-ORD-6 (DRE-3), DRF-INV-18 (DRE-9), and DR-MKS-3 as BigCommerce's channel (DRE-2).
- **Groupings.** DR-MKT-1 is flagged a grouping, with its basis rule.
- **SEO exclusions.** Salla's SEO `metadata` and Zid's `meta` are rightly excluded, apart from their wording (DRE-17).
- **Cashback.** It is excluded from MKT's records, and no MKT identifier names a cashback address. The cashback statements come in only through `/coupons` (DRE-15).
- **The brief's rules.** The permission rule, the "not stated" meaning, the absence rule and the join rule are not contradicted by any sheet line. The sheets add to them only through DRE-4's empty pointers and DRE-13's planning pointer.
- **DRD's lessons.** These are carried in the brief and apply here: rule (b′) is named, `closes_by` has three values, and "where an earlier run's rows are" is stated.

## Fitness to run (*a reading*)

Once corrected, all three sheets are fit to run. The two blocking findings are in CHN, and both are text:
- **DRE-1:** what "not this part's" means for a channel's own entry;
- **DRE-2:** BigCommerce's channel and the MKS and CFG rows on it.

Without them, a CHN agent either leaves out most platforms' channels or writes BigCommerce's channel a second time.

MKT's should-findings are next in weight:
- DRE-3 (the order's coupons, owned by no one);
- DRE-15 (94 off-part statements read whole);
- DRE-10 (free shipping outside the selection).

CNT's sheet is the smallest risk. DRE-5 is a choice the coordinator makes once, and DRE-11 and DRE-4 add lines.

DRE-14 (plan policies) and DRE-13 (the planning pointer) affect all three, and are one line each. None of the corrections needs a new selection except DRE-15's first option and DRE-10's first option. Both have a text-only alternative.

## The coordinator's disposition (14 December)

All 20 findings taken, each by a text change to the sheets, the brief or the selections' headers. No selection was cut:
- **DRE-1, DRE-7, DRE-8, DRE-9, DRE-16, DRE-19:** [`DR-run-chn.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-chn.md) rewritten. A channel of any kind is DR-CHN-1's, and only what such a service does beyond being a channel is not this part's. DR-CHN-2 is a set made available to one or more channels or apps. The publication items products' run didn't write are this part's. The other records' channel rows are named, with DRF-INV-18 as a location's and DRT-ORD-8's channels as notification channels. WC-S-0759 is to be read. Each selection's header now names its governing run sheet.
- **DRE-2:** BigCommerce's channel is DR-MKS-1's root. Its rows in the markets and configuration are named, and BigCommerce's cells here take only items no part holds.
- **DRE-3, DRE-10, DRE-15, DRE-18:** [`DR-run-mkt.md`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/1dad73be7f1442eb061bcce401185df6757d5d99/studies/class-model/briefs/DR-run-mkt.md) rewritten. DRF-ORD-6 is the order's discount total. Which discount an order used is this part's, as the order's run left it. The free-shipping rules the order's run left are read here at their keys. The off-capability statements are read only for this part's records, and Salla's `states` answer is described as what it holds.
- **DRE-4, DRE-11, DRE-14, DRE-17:** in all three sheets, the permissions and scopes are named by key as STO's or EXT-B's. Zid's and WooCommerce's custom data are cited where they sit. Plan gates are rules of the part's record, as DRR-CAT-35 is. Salla's three `metadata` senses and Zid's `meta` are stated. Sweep A is asked to write the staff-permission and app-scope rows that gate the three new records (the permission rule: rows for actions on a record of this round).
- **DRE-5, DRE-6:** DR-CNT-1, DR-CNT-2 and DR-MKT-1 are flagged as groupings, and the value's link to a definition held apart is a relation field. The run sheets govern the selections' `named_in`.
- **DRE-12, DRE-13:** every question carries its "not stated" fallback and asks "as each platform holds it", with no closed lists. The sheets no longer point to [`discovery.tsv`](discovery.tsv) or name a decision's tests.
- **DRE-20:** [`DR-domain.md`](briefs/DR-domain.md) lets one agent read two parts under their own sheets, and names a channel and a discount as records of the CHN and MKT runs. [`roles.tsv`](domain/roles.tsv) puts CNT, MKT and CHN under the commerce concepts ([`2284b541`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/2284b541b75aba54f82d19f82ce6d99b222bcaf2)).
