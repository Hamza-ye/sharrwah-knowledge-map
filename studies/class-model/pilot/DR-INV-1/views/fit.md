# What Shopify meets

This document is generated from the model's tables. A change is made in the tables, never here: the next build writes it again.

New to these pages? [How to read these pages](key.md) explains each id, word and mark.

Of the 117 links it shows, 18 are not yet reviewed.

A need is what must hold for a merchant or a buyer, whatever the platform. This page says, for each, whether Shopify, the platform every need is compared with first, meets it, and how.

- A **row** under a need is one thing that some platform has for it. Shopify can meet a need without holding a row: by another row, or by something its own sources show.
- A **search** of Shopify is asked for only where it doesn't meet a need in full, so most entries record none.

## How many needs, at each layer and degree

| Degree: how much is met | Layer: what meets it | Needs | In plain words |
| --- | --- | --- | --- |
| none | none | 0 | nothing meets it, and no place to connect an app for it was found |
| none | buildable | 0 | nothing meets it, but the platform has a place where someone could connect an app written for it |
| partial | extension it names | 0 | an app meets it, the platform's own or a partner's, that the platform's pages name for this |
| partial | configuration | 0 | it is met once the merchant or staff set, switch on or build something in the platform's own admin |
| partial | core | 1 | the platform does it for every store as it comes |
| full | extension it names | 2 | an app meets it, the platform's own or a partner's, that the platform's pages name for this |
| full | configuration | 11 | it is met once the merchant or staff set, switch on or build something in the platform's own admin |
| full | core | 8 | the platform does it for every store as it comes |

22 needs in all. They follow in the order of the table, those met least first.

## Met in part, by `core`

### DN-INV-17: The merchant can keep chosen items out of the automatic exchange of quantities with its other systems.

- Shopify meets it in part (layer `core`, degree `partial`): for the part that is met, the platform does it for every store as it comes
- The row that shows it:
  - DRF-INV-10, whether the item is stocked at the place
- What is unmet (a part of the need): The same for an accounting or resource-planning system that writes to the merchant's own places: no page shows a way to leave a chosen item out of its exchange.
  - Salla meets it, by DRT-INV-8, items excluded from stock synchronisation
- Shopify does not hold the one row under it:
  - DRT-INV-8, items excluded from stock synchronisation
    - Shopify: not held
    - Salla, stated (on a page): [`Exclude products from inventory sync`](https://github.com/Hamza-ye/observed-sa/blob/b0bd0b16355f5a7de0358db4895f3e77c2e1fc96/structures/salla/dashboard-translations/en/settings.json)
- How Shopify was searched for it:
  - The route: the guides ([reading-guide.md](../../../access/reading-guide.md), which restates observed-sh's own), then the help center's tree under the topic (inventory-and-locations, online-sales-channels/marketplaces, b2b/reports-and-automations, sell-in-person/quickbooks, fulfillment), then the lookup, top 10 of each phrasing (8 in the last round); besides, the App Store's feature lists and listings held searched for words of exclusion and selection
  - The 19 phrasings: “exclude products from inventory sync”; “stop syncing inventory for some products with app or marketplace”; “Marketplace Connect inventory sync turn off for a listing”; “choose which products inventory is synced with external system”; “inventory managed by app or Shopify per variant change who tracks inventory”; “select which products to sync inventory exclude SKU from sync app”; “app setting sync only selected products inventory between stores”; “exclude specific SKUs or tags from inventory update rules”; “apps can't update inventory of this variant lock inventory quantity”; “unlink product listing stop syncing inventory marketplace”; “QuickBooks choose items not to sync inventory quantity”; “exclude products from inventory sync ERP connector”; “choose which products an app syncs inventory for”; “stop syncing inventory for a product with accounting software”; “QuickBooks inventory sync exclude SKU”; “product sync filter by tag or collection integration app inventory”; “NetSuite connector item inventory sync settings”; “change who manages inventory for a variant fulfillment service or merchant”; “inventory not tracked product skipped by app inventory updates”
  - What was read: Help Center: Multi-managed inventory, Setting up locations, External integrations for B2B, QuickBooks with its integration and troubleshooting pages, Collective's product policies, the Faire, StockX, Newegg and Marketplace Connect pages, Flow's connector list (Stock Sync among them). The App Store's features for inventory sync, resource-planning and accounting apps, and the listings held of apps that sync inventory. The Partners blog's article on NetSuite. The Flow template that fetches inventory from a resource-planning system
  - What was found: Items are kept out of a fulfillment service's exchange by the choice of locations, and out of a marketplace's by unlinking or excluding them. For accounting and resource-planning systems, pages say that inventory is exchanged and none says that an item can be left out
- What the lookup is known to miss: asked in the model's words, it found the item in the first 10 results for 2 of 20 held-out rows; in Shopify's words, 16 of the 18 misses came in the first 20, an upper bound ([the design, section 15](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/briefs/DR-domain-design.md?plain=1#L308)).
- Judged by reviewer R: all its 6 links to Shopify's sources are valid

## Met in full, by `extension it names`

### DN-INV-16: An outside party that stores the merchant's goods or keeps its books can keep the store's quantities right.

- Shopify meets it in full (layer `extension it names`, degree `full`): an app meets it, the platform's own or a partner's, that the platform's pages name for this
- The row that shows it:
  - DRA-INV-1, partner: manages or holds the store's stock quantities: Shopify's fulfillment services; BigCommerce's partner solutions, as the source of truth
- Shopify holds the one row under it
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 5 links to Shopify's sources are valid

### DN-INV-21: Buyers who showed interest in an item are told when it comes back or has nearly run out.

- Shopify meets it in full (layer `extension it names`, degree `full`): an app meets it, the platform's own or a partner's, that the platform's pages name for this
- The row that shows it:
  - DRT-INV-13, notifying buyers who wait for an item when it is back in stock or runs low
- Shopify holds the one row under it
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 5 links to Shopify's sources are valid

## Met in full, by `configuration`

### DN-INV-7: The merchant can go on taking orders for an item after it has run out.

- Shopify meets it in full (layer `configuration`, degree `full`): it is met once the merchant or staff set, switch on or build something in the platform's own admin
- The row that shows it:
  - DRF-INV-7, whether the item can still be ordered once out of stock **(rests on a link judged invalid)**
- Shopify holds the one row under it
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 5 links to Shopify's sources are valid

### DN-INV-8: A buyer is told, before ordering, when an item has run out and will come later.

- Shopify meets it in full (layer `configuration`, degree `full`): it is met once the merchant or staff set, switch on or build something in the platform's own admin
- No row of the model shows it. These sources of Shopify's do:
  - [`inventory_out_of_stock_continue_selling`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20260930T103225Z-sweep-dev/answers/admin.shopify.com/MarketingConsentLabels/3207737068552bbfa93c8da7dbdd1c3cdbd1edfbaf8e7fe58b800caea3eacfd8.json)
  - [`inventory_out_of_stock_continue_selling`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261004T092454Z-sweep-instances/answers/admin.shopify.com/FetchThemeFiles/303a088b5ee03358b10b20b042b7ed55dc3b9e5cd789ca5526a4262716921677.json)
  - [`Select **Edit default theme content** from the dropdown menu.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/online-store/themes/customizing-themes/language/change-wording.md?plain=1#L19-L25)
  - [`block is built into your theme.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/online-store/themes/theme-support/theme-support-customization.md?plain=1#L33)
- Shopify does not hold the one row under it:
  - DRS-INV-3, on backorder
    - Shopify: not held
    - WooCommerce, stated (in a complete list): [`wc_get_product_stock_status_options ProductStockStatus::ON_BACKORDER`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-product-functions.php#L1407)
- How Shopify was searched for it:
  - The route: the guides ([reading-guide.md](../../../access/reading-guide.md), which restates observed-sh's own), then the help center's tree under the topic (inventory-and-locations, products/purchase-options, shopify-flow/reference, online-store/themes), then the lookup, top 10 of each phrasing; besides, the texts of the 946 Flow templates held, the App Store pages held and the two theme captures searched for stock, inventory, pre-order, backorder, oversold
  - The 12 phrasings: “pre-order badge message tells customer item ships later product page”; “backorder message on product page out of stock but available to order”; “theme setting inventory status show stock message continue selling out of stock”; “display estimated restock date incoming inventory to customers storefront”; “customize sold out or add to cart button text pre-order”; “backordered item notice in cart checkout expected ship date”; “inventory notice block low stock message online store theme”; “pre-order app displays message ships by date on product page and cart”; “backorder app App Store accept orders for out of stock products with estimated date”; “Pre-orders apps category take orders before in stock notify customers of shipping date”; “partial ship backorder message to buyer checkout item will ship later”; “next incoming date liquid variant incoming show customers when restocked”
  - What was read: Help Center: Selling out of stock products; Pre-orders, with its setup and managing pages; Purchase options; Hide the Add to cart button; Setting up automated delivery dates; the product page guide for Germany. The Horizon theme's stock and buy-button blocks. The App Store's pre-order category pages by feature, and one listing. The checkout's texts ("Ships later"). Liquid's variant.incoming and next_incoming_date. Storefront API: ProductVariant.currentlyNotInStock. The run that sold a pre-order plan (20261103T022749Z). Flow's templates. On review: the product section and the wordings of a test store's theme, and the help on changing a theme's wording
  - What was found: A theme's Inventory block with a wording of its own for an item sold on at zero, which the merchant can rewrite: met by configuration. The first search missed it, having read Horizon's block only, which says In stock for such an item. Besides: pre-order apps, sent to by the help center and the App Store, with the help center's limits on payments and checkout. The next arrival date and a flag for an item out of stock but still sold are readable by code, so a theme's code could show them: someone would have to write it
- Judged by reviewer R: all its 4 links to Shopify's sources are valid

### DN-INV-9: The merchant learns when an order takes more units of an item than it has.

- Shopify meets it in full (layer `configuration`, degree `full`): it is met once the merchant or staff set, switch on or build something in the platform's own admin
- No row of the model shows it. These sources of Shopify's do:
  - [`The total sellable quantity of the variant.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-step-environment/capture-plus@order-created/items.jsonl)
  - [`you can get notified by email when any of your variant's inventory becomes low.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl)
  - [`The source of the inventory change can be an order, a manual change to inventory, or an app that changes inventory quantities.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/triggers/product-variant-inventory-quantity-changed.md?plain=1#L3)
  - [`If the quantity is less or equal to 0`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/triggers/product-variant-inventory-quantity-changed.md?plain=1#L115)
- Shopify does not hold the one row under it:
  - DRT-INV-7, backorder notifications
    - Shopify: not held
    - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_notify_backorder`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L297-L305)
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 4 links to Shopify's sources are valid

### DN-INV-10: The merchant can sell things without counting how many units of them there are.

- Shopify meets it in full (layer `configuration`, degree `full`): it is met once the merchant or staff set, switch on or build something in the platform's own admin
- The row that shows it:
  - DRF-INV-39, whether stock is tracked
- Shopify holds none of the 2 rows under it:
  - DRF-INV-5, whether the item's stock is unlimited
    - Shopify, absent from its complete list: no `unlimited_quantity` in [`InventoryItem`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
    - Salla, stated (in a complete list): [`GET /products/{product} ProductDetails.unlimited_quantity`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L35)
    - Zid, stated (in a complete list): [`GET /v1/products/ ProductItemObject.is_infinite`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/8df2a239678b58e04bf6516e701e533296f1a014/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt#L6-L3910)
  - DRT-INV-1, whether the store manages stock
    - Shopify: not held
    - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_manage_stock`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L253-L259)
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 5 links to Shopify's sources are valid

### DN-INV-11: The merchant learns that an item is running low while there is still time to get more.

- Shopify meets it in full (layer `configuration`, degree `full`): it is met once the merchant or staff set, switch on or build something in the platform's own admin
- No row of the model shows it. These sources of Shopify's do:
  - [`In this low stock notification, you can get notified by email when any of your variant's inventory becomes low.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl)
  - [`so you can react before items run out.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/transitioning-from-stocky.md?plain=1#L37)
- Of the 3 rows under it, Shopify does not hold 1:
  - DRE-INV-3, an item's stock falls low
    - Shopify, absent from its complete list: no `LOW_STOCK` in [`WebhookSubscriptionTopic`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl)
    - Salla, stated (in a complete list): [`partner@en product.quantity.low`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/portal-webhook-events/partner@en/items.jsonl#L27)
    - BigCommerce, stated (on a page): [`store/channel/*/inventory/product/low_stock_reached`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L68); [`Fires when a product or variant stock level is lower or equal to the low-stock value at a location.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L68); [`Stock levels must change through an order.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L68)
    - The platforms' meanings `differ`
    - Delivery terms: BigCommerce: at a location, and only where stock levels change through an order (the topic's description)
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 2 links to Shopify's sources are valid

### DN-INV-12: The merchant learns when an item has run out.

- Shopify meets it in full (layer `configuration`, degree `full`): it is met once the merchant or staff set, switch on or build something in the platform's own admin
- The row that shows it:
  - DRT-INV-3, out-of-stock notifications
- Shopify holds the one row under it
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 3 links to Shopify's sources are valid

### DN-INV-14: An item counts as running low, or as having run out, at each of the merchant's places by the limit the merchant has set for that place.

- Shopify meets it in full (layer `configuration`, degree `full`): it is met once the merchant or staff set, switch on or build something in the platform's own admin
- No row of the model shows it. These sources of Shopify's do:
  - [`To check the inventory quantity at a single location`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/triggers/product-variant-inventory-quantity-changed.md?plain=1#L45)
  - [`check the inventory for the variant at a specified location.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/triggers/product-variant-inventory-quantity-changed.md?plain=1#L113-L115)
  - [`You can now set inventory aside as Unavailable at a specific location, preventing it from being sold.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/merchant-changelog/changelog.shopify.com@posts/items.jsonl)
  - [`If you need to do inventory based on locations, or if you want to track low stock, then you should continue to use the Inventory quantity changed trigger.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/merchant-changelog/changelog.shopify.com@posts/items.jsonl)
- Shopify does not hold the one row under it:
  - DRE-INV-25, an item's inventory settings at a place change: its safety stock, in-stock flag or warning level
    - Shopify: not held
    - BigCommerce, stated (on a page): [`store/channel/*/inventory/product/settings_changed`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L70); [`Fires when a product's safety stock, 'is_in_stock' flag, or warning level changes at a location.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L70)
    - Delivery terms: BigCommerce: a product's or variant's inventory settings apply to all storefront channels, and a change triggers one event (the topic's description)
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 4 links to Shopify's sources are valid

### DN-INV-15: The merchant can sell again the units kept for an order that isn't paid once its payment is no longer awaited, without staff putting them back.

- Shopify meets it in full (layer `configuration`, degree `full`): it is met once the merchant or staff set, switch on or build something in the platform's own admin
- No row of the model shows it. These sources of Shopify's do:
  - [`An order's financial status for display in the Shopify admin.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-step-environment/capture-plus@order-created/items.jsonl)
  - [`cancels it if nobody has confirmed it with the customer, freeing the stock instead of holding it indefinitely.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl)
  - [`When checked, items from the order are returned to the store's inventory.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/actions/cancel-order.md?plain=1#L37-L38)
  - [`Order created`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/actions/cancel-order.md?plain=1#L50-L54)
  - [`After a wait period is over, data related to the workflow is refreshed.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/actions/wait.md?plain=1#L22)
- Of the 2 rows under it, Shopify does not hold 1:
  - DRF-INV-9, the stock held for an unpaid order, and when the hold expires
    - Shopify: not held
    - WooCommerce, stated (in a complete list): [`WC_Install::get_schema wc_reserved_stock.order_id`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/class-wc-install.php#L2065); [`WC_Install::get_schema wc_reserved_stock.stock_quantity`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/class-wc-install.php#L2067); [`WC_Install::get_schema wc_reserved_stock.expires`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/class-wc-install.php#L2069)
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 5 links to Shopify's sources are valid

### DN-INV-18: What is offered online counts the stock of the places the merchant wants counted there, and of no others.

- Shopify meets it in full (layer `configuration`, degree `full`): it is met once the merchant or staff set, switch on or build something in the platform's own admin
- The row that shows it:
  - DRR-INV-9, BigCommerce: by default, the storefront and its location queries take stock levels from the default location only; an item out of stock there is out of stock on the storefront even with stock at other locations
- Of the 2 rows under it, Shopify does not hold 1:
  - DRT-INV-9, stock summed across all places, instead of held per place
    - Shopify: not held
    - BigCommerce, stated (on a page): [`your store can instead use Aggregated stock`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/066-docs.bigcommerce.com/text.txt#L14)
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 3 links to Shopify's sources are valid

### DN-INV-19: Buyers see an item that has run out, or don't, as the merchant chooses.

- Shopify meets it in full (layer `configuration`, degree `full`): it is met once the merchant or staff set, switch on or build something in the platform's own admin
- The row that shows it:
  - DRT-INV-5, what buyers see of an out-of-stock item
- Shopify holds the one row under it
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 4 links to Shopify's sources are valid

### DN-INV-20: Buyers see how many units of an item are left, or don't, as the merchant chooses.

- Shopify meets it in full (layer `configuration`, degree `full`): it is met once the merchant or staff set, switch on or build something in the platform's own admin
- No row of the model shows it. These sources of Shopify's do:
  - [`inventory_in_stock_show_count`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261004T092454Z-sweep-instances/answers/admin.shopify.com/FetchThemeFiles/303a088b5ee03358b10b20b042b7ed55dc3b9e5cd789ca5526a4262716921677.json)
  - [`show_inventory_quantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261007T111658Z-cli-theme-pull-live/files/theme/blocks/product-inventory.liquid#L126-L140)
  - [`Inventory levels aren't displayed on product pages.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/online-store/themes/theme-support/theme-support-customization.md?plain=1#L23)
  - [`block is built into your theme.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/online-store/themes/theme-support/theme-support-customization.md?plain=1#L33)
- Shopify does not hold the one row under it:
  - DRT-INV-6, how stock quantities are shown to buyers
    - Shopify: not held
    - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_stock_format`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L358-L372)
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 4 links to Shopify's sources are valid

## Met in full, by `core`

### DN-INV-1: The units a buyer has ordered are kept from being sold to anyone else from the moment of the order, paid or not. **(rests on a link that changed since its verdict)**

- Shopify meets it in full (layer `core`, degree `full`): the platform does it for every store as it comes
- The row that shows it:
  - DRA-INV-2, buyer: Salla: an unpaid order reserves stock, and an order created through the store decreases it, logged with user type customer
- Shopify holds the one row under it
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 3 links to Shopify's sources are valid

### DN-INV-2: The merchant can know how many units of each thing it sells are at each of the places where it holds stock.

- Shopify meets it in full (layer `core`, degree `full`): the platform does it for every store as it comes
- The rows that show it:
  - DR-INV-1, the stock of an item at a place
  - DRF-INV-1, the item whose stock it is
  - DRF-INV-2, the place where the stock is held
- Shopify holds all 3 rows under it
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 4 links to Shopify's sources are valid

### DN-INV-3: The merchant can know at any moment how many units of an item it has left to sell.

- Shopify meets it in full (layer `core`, degree `full`): the platform does it for every store as it comes
- The rows that show it:
  - DRF-INV-4, the item's stock quantity
  - DRE-INV-1, a stock level is updated
- Shopify holds all 2 rows under it
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 4 links to Shopify's sources are valid

### DN-INV-4: The merchant can tell the units it can sell from those it holds or expects but can't sell.

- Shopify meets it in full (layer `core`, degree `full`): the platform does it for every store as it comes
- The row that shows it:
  - DRF-INV-3, the quantities held at the place, by name
- Shopify holds the one row under it
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 3 links to Shopify's sources are valid

### DN-INV-5: Each of the merchant's places stocks the items the merchant has chosen for it, and no others.

- Shopify meets it in full (layer `core`, degree `full`): the platform does it for every store as it comes
- The rows that show it:
  - DRF-INV-10, whether the item is stocked at the place
  - DRE-INV-2, an item is connected to a place, or disconnected from it
- Shopify holds all 2 rows under it
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 6 links to Shopify's sources are valid

### DN-INV-6: Buyers can buy an item while the merchant has it, and not once it has run out. **(rests on a link that changed since its verdict)**

- Shopify meets it in full (layer `core`, degree `full`): the platform does it for every store as it comes
- The rows that show it:
  - DRF-INV-6, the item's stock status, stored, set, or derived from its quantities
  - DRE-INV-4, an item runs out of stock
  - DRE-INV-5, an item comes back in stock
- Of the 5 rows under it, Shopify does not hold 2:
  - DRS-INV-1, in stock
    - Shopify: not held
    - WooCommerce, stated (in a complete list): [`wc_get_product_stock_status_options ProductStockStatus::IN_STOCK`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-product-functions.php#L1405)
  - DRS-INV-2, out of stock
    - Shopify: not held
    - WooCommerce, stated (in a complete list): [`wc_get_product_stock_status_options ProductStockStatus::OUT_OF_STOCK`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-product-functions.php#L1406)
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 6 links to Shopify's sources are valid

### DN-INV-13: The merchant can stop selling an item while a few units are still left.

- Shopify meets it in full (layer `core`, degree `full`): the platform does it for every store as it comes
- The row that shows it:
  - DRR-INV-2, when stock reaches a threshold the item shows out of stock; Salla: at a branch, and new orders are disabled; WooCommerce: store-wide, with an email, leaving existing in-stock items as they are
- Of the 2 rows under it, Shopify does not hold 1:
  - DRT-INV-4, the store's out-of-stock threshold
    - Shopify: not held
    - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_notify_no_stock_amount`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L335-L348)
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 4 links to Shopify's sources are valid

### DN-INV-22: The total the merchant sees for an item always agrees with the quantities at its places.

- Shopify meets it in full (layer `core`, degree `full`): the platform does it for every store as it comes
- No row of the model shows it. These sources of Shopify's do:
  - [`Total inventory across all locations: {availableInventoryCount} available`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-translations/en-ar@2026-10-31/english.jsonl)
  - [`By default, the available quantity for all locations displays in the **Variants** section.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/products/variants/searching-filtering.md?plain=1#L35)
- Shopify does not hold the one row under it:
  - DRR-INV-1, Salla: a variant's own stock quantity is updated only where the store does not manage products by branch
    - Shopify: not held
    - Salla, stated (in a complete list): [`PUT /products/quantities/variant/{variant} ProductVariant.stock_quantity`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L78)
- No search of Shopify is recorded for it
- Judged by reviewer R: all its 2 links to Shopify's sources are valid

## Known issues, as questions

- DRF-INV-7: R judged its link to sharrwah-knowledge-map:evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt L6-L3910 --in /components/schemas/ProductItemObject/properties/stocks (evidence) invalid. What should it rest on?
