# Know how much of each item there is, where it is, and how much of it can be sold

This document is generated from the model's tables. A change is made in the tables, never here: the next build writes it again.

Of the 145 links it shows, 145 are not yet reviewed.

## Its place in the map

- CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- The map holds it as a top one
- Beneath it: CM-INV-002, Inventory history: the log of stock changes (Shopify inventory history; Salla Inventory log / سجل كميات المنتجات)
- Beneath it: CM-INV-003, Inventory counts and stocktakes (Shopify inventory counts; Salla جرد المنتجات والمخزون, Inventory audit)
- Beneath it: CM-INV-004, Low stock: alerts and lists (Salla product.quantity.low, product-quantity-notify; WooCommerce ProductsLowInStock)
- Beneath it: CM-INV-006, Inventory transfers and shipments (Shopify Transfers and inventory shipments; Salla Inventory transfer)
- Beneath it: CM-INV-007, Purchase orders and suppliers (Shopify Purchase orders, suppliers)
- Beneath it: CM-INV-008, Stock held for unpaid orders (WooCommerce Hold stock)
- Beneath it: CM-INV-009, Inventory withdrawal priority (Zid Inventory Withdrawal Priority / أولوية السحب من المخزون)
- Beneath it: CM-INV-010, Products shown by the customer's city (Zid Display Products by Customer City / عرض المنتجات حسب مدينة العميل)

## People

- DRA-INV-1, partner: manages or holds the store's stock quantities: Shopify's fulfillment services; BigCommerce's partner solutions, as the source of truth
- DRA-INV-2, buyer: Salla: an unpaid order reserves stock, and an order created through the store decreases it, logged with user type customer
- DRA-INV-3, platform: Salla: stock is returned when an unpaid order is cancelled, logged with user type system

## Processes

- DRS-INV-1, in stock (Shopify holds no such value: a variant becoming in stock is a topic, DRE-INV-5; its availability is DRF-INV-6)
- DRS-INV-2, out of stock (Salla holds it as a product status the merchant sets: DRS-CAT-6; Shopify holds no such value, and its help derives it from tracking and the inventory level: DRF-INV-6, DRE-INV-4)
- DRS-INV-3, on backorder
- DRE-INV-1, a stock level is updated
- DRE-INV-2, an item is connected to a place, or disconnected from it
- DRE-INV-3, an item's stock falls low
- DRE-INV-4, an item runs out of stock
- DRE-INV-5, an item comes back in stock
- DRE-INV-25, an item's inventory settings at a place change: its safety stock, in-stock flag or warning level

| Event | Platform | From | To | Basis |
| --- | --- | --- | --- | --- |
| DRE-INV-4, an item runs out of stock | Shopify | DRS-INV-1, in stock (Shopify holds no such value: a variant becoming in stock is a topic, DRE-INV-5; its availability is DRF-INV-6) | DRS-INV-2, out of stock (Salla holds it as a product status the merchant sets: DRS-CAT-6; Shopify holds no such value, and its help derives it from tracking and the inventory level: DRF-INV-6, DRE-INV-4) | by rule |
| DRE-INV-4, an item runs out of stock | BigCommerce | DRS-INV-1, in stock (Shopify holds no such value: a variant becoming in stock is a topic, DRE-INV-5; its availability is DRF-INV-6) | DRS-INV-2, out of stock (Salla holds it as a product status the merchant sets: DRS-CAT-6; Shopify holds no such value, and its help derives it from tracking and the inventory level: DRF-INV-6, DRE-INV-4) | by rule |
| DRE-INV-5, an item comes back in stock | Shopify | DRS-INV-2, out of stock (Salla holds it as a product status the merchant sets: DRS-CAT-6; Shopify holds no such value, and its help derives it from tracking and the inventory level: DRF-INV-6, DRE-INV-4) | DRS-INV-1, in stock (Shopify holds no such value: a variant becoming in stock is a topic, DRE-INV-5; its availability is DRF-INV-6) | by rule |
| DRE-INV-5, an item comes back in stock | Salla | DRS-INV-2, out of stock (Salla holds it as a product status the merchant sets: DRS-CAT-6; Shopify holds no such value, and its help derives it from tracking and the inventory level: DRF-INV-6, DRE-INV-4) | DRS-INV-1, in stock (Shopify holds no such value: a variant becoming in stock is a topic, DRE-INV-5; its availability is DRF-INV-6) | by rule |

## Information

- DR-INV-1, the stock of an item at a place
  - DRF-INV-1, the item whose stock it is: points to DR-CAT-1, the product
  - DRF-INV-1, the item whose stock it is: points to DR-CAT-2, the variant
  - DRF-INV-1, the item whose stock it is: points to DR-INV-4, the inventory item
  - DRF-INV-2, the place where the stock is held: points to DR-INV-2, the location (branch, warehouse)
  - DRF-INV-9, the stock held for an unpaid order, and when the hold expires: points to DR-CAT-1, the product
  - DRF-INV-9, the stock held for an unpaid order, and when the hold expires: points to DR-CAT-2, the variant
  - DRF-INV-9, the stock held for an unpaid order, and when the hold expires: points to DR-ORD-1, the order
  - DRF-INV-22, the stock held at the place: a field of DR-INV-2, the location (branch, warehouse) that points here
  - DRF-INV-41, the places the item is stocked at: a field of DR-INV-4, the inventory item that points here

## Its needs, with their fit

### DN-INV-1

- The units a buyer has ordered are kept from being sold to anyone else from the moment of the order, paid or not.
- Shopify: core, full, by DRA-INV-2; its sources: [`Inventory tracked`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261006T225457Z-sweep-trial-my-store-8/steps/453.text.txt#L59-L67); [`The order is created, customers can complete the checkout, and inventory is reserved for the order, but payment isn’t guaranteed.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/fulfillment/managing-orders/order-status.md?plain=1#L51); [`inventory refers to the number of units that are set aside and can't be sold, such as units in an unfulfilled order, reserved in a draft order, or in a transfe…`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/fundamentals/inventory-states.md?plain=1#L76)
- Status: fitted
- Salla: core, full, by DRA-INV-2 (its rows were joined by role alone)
- Zid: not read
- WooCommerce: not read
- BigCommerce: not read

### DN-INV-2

- The merchant can know how many units of each thing it sells are at each of the places where it holds stock.
- Shopify: core, full, by DR-INV-1, DRF-INV-1, DRF-INV-2; its sources: [`InventoryLevel`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.item`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.location`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`When you assign a product to multiple locations, inventory is tracked separately for each location.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/multi-managed-inventory.md?plain=1#L3)
- Status: fitted
- Salla: configuration, full, by DR-INV-1, DRF-INV-1, DRF-INV-2 (its rows were joined by role alone)
- Zid: core, full, by DR-INV-1, DRF-INV-1, DRF-INV-2
- WooCommerce: not read
- BigCommerce: core, full, by DR-INV-1 (its rows were joined by role alone)

### DN-INV-3

- The merchant can know at any moment how many units of an item it has left to sell.
- Shopify: core, full, by DRF-INV-4, DRE-INV-1; its sources: [`Inventory tracked`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261006T225457Z-sweep-trial-my-store-8/steps/453.text.txt#L59-L67); [`ProductVariant.inventoryQuantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`WebhookSubscriptionTopic.INVENTORY_LEVELS_UPDATE`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`When customers place orders, your inventory is sold to customers and your inventory levels are automatically updated in your Shopify admin.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/fundamentals/understanding-inventory-management.md?plain=1#L21)
- Status: fitted
- Salla: core, full, by DRF-INV-4, DRE-INV-1
- Zid: core, full, by DRF-INV-4
- WooCommerce: configuration, full, by DRF-INV-4, DRF-INV-39
- BigCommerce: configuration, full, by DRF-INV-4, DRE-INV-1

### DN-INV-4

- The merchant can tell the units it can sell from those it holds or expects but can't sell.
- Shopify: core, full, by DRF-INV-3; its sources: [`InventoryLevel.quantities`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryQuantity.name`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`The state of your quantities is displayed on your [**Inventory**](https://admin.shopify.com/products/inventory) page next to each product or variant.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/fundamentals/inventory-states.md?plain=1#L5)
- Status: fitted
- Salla: core, full, by DRF-INV-3 (its rows were joined by role alone)
- Zid: core, partial, by DRF-INV-3 (its rows were joined by role alone)
- WooCommerce: not read
- BigCommerce: not read

### DN-INV-5

- Each of the merchant's places stocks the items the merchant has chosen for it, and no others.
- Shopify: core, full, by DRF-INV-10, DRE-INV-2; its sources: [`InventoryLevel.canDeactivate`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.deactivationAlert`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.isActive`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`WebhookSubscriptionTopic.INVENTORY_LEVELS_CONNECT`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`WebhookSubscriptionTopic.INVENTORY_LEVELS_DISCONNECT`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`**One location**: If you have a single warehouse or store, then your default location is sufficient.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/initial-inventory-setup.md?plain=1#L47); [`You can activate or deactivate a product at a location at any time without affecting its inventory quantities.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/multi-managed-inventory.md?plain=1#L22)
- Status: fitted
- Salla: not read
- Zid: not read
- WooCommerce: not read
- BigCommerce: not read

### DN-INV-6

- Buyers can buy an item while the merchant has it, and not once it has run out.
- Shopify: core, full, by DRF-INV-6, DRE-INV-4, DRE-INV-5; its sources: [`Inventory tracked`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261006T225457Z-sweep-trial-my-store-8/steps/453.text.txt#L59-L67); [`Product.hasOutOfStockVariants`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`ProductVariant.availableForSale`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`WebhookSubscriptionTopic.VARIANTS_IN_STOCK`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`WebhookSubscriptionTopic.VARIANTS_OUT_OF_STOCK`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`**Stop selling when out of stock**: This is the default setting. When a product reaches zero inventory, customers can't add it to their cart.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/initial-inventory-setup.md?plain=1#L111)
- Status: fitted
- Salla: core, full, by DRE-INV-5, DRR-INV-2
- Zid: not read
- WooCommerce: core, full, by DRF-INV-6, DRS-INV-1, DRS-INV-2
- BigCommerce: core, full, by DRE-INV-4, DRF-INV-6, DRR-INV-9

### DN-INV-7

- The merchant can go on taking orders for an item after it has run out.
- Shopify: configuration, full, by DRF-INV-7; its sources: [`Sell when out of stock`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261006T225457Z-sweep-trial-my-store-8/steps/453.text.txt#L70-L71); [`ProductVariant.inventoryPolicy`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`ProductVariantInventoryPolicy.DENY`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`ProductVariantInventoryPolicy.CONTINUE`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`Select **Continue selling when out of stock** from the **Inventory** section of a product or variant in your Shopify admin.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/selling-when-out-of-stock.md?plain=1#L12)
- Status: fitted
- Salla: configuration, full, by DRF-INV-7 (its rows were joined by role alone)
- Zid: none, none, by DRF-INV-7
- WooCommerce: configuration, full, by DRF-INV-7
- BigCommerce: not read

### DN-INV-8

- A buyer is told, before ordering, when an item has run out and will come later.
- Shopify: extension it names, partial; its sources: [`if inventory_policy == 'continue'`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261007T111658Z-cli-theme-pull-live/files/theme/blocks/product-inventory.liquid#L26-L28); [`Sell preorder & backorders with partial payments.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/app-store-listing/apps.shopify.com_first-listings/listings.jsonl); [`You can sell products that are out of stock or not available yet by setting them up as pre-orders.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/products/purchase-options/pre-orders.md?plain=1#L3); [`Pre-orders are currently only available to merchants using Shopify Payments or Paypal Express.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/products/purchase-options/pre-orders.md?plain=1#L7-L8); [`Pre-orders aren't supported on stores with customized checkouts.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/products/purchase-options/pre-orders/setup.md?plain=1#L12-L20); [`the pre-order app displays pre-order details on the product page's product description.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/products/purchase-options/pre-orders/setup.md?plain=1#L31)
- Status: fitted in part
- Unmet (part): The same in a store that takes payment through neither Shopify Payments nor PayPal Express, or whose checkout is customized.. Its status: misfit
  - WooCommerce meets it, by DRS-INV-3
- What the lookup is known to miss: asked in the model's words, it found the item in the first 10 results for 2 of 20 held-out rows; in Shopify's words, 16 of the 18 misses came in the first 20, an upper bound ([the design, section 15](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/briefs/DR-domain-design.md?plain=1#L308)).
- Salla: not read
- Zid: not read
- WooCommerce: configuration, full, by DRS-INV-3, DRF-INV-7
- BigCommerce: not read

### DN-INV-10

- The merchant can sell things without counting how many units of them there are.
- Shopify: configuration, full, by DRF-INV-39; its sources: [`Inventory tracked`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261006T225457Z-sweep-trial-my-store-8/steps/453.text.txt#L59-L67); [`InventoryItem.tracked`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryItem.trackedEditable`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`Product.tracksInventory`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`Consider not activating inventory tracking for the following products:`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/initial-inventory-setup.md?plain=1#L31-L36)
- Status: fitted
- Salla: configuration, full, by DRF-INV-5
- Zid: configuration, full, by DRF-INV-5
- WooCommerce: core, full, by DRT-INV-1, DRF-INV-39
- BigCommerce: not read

### DN-INV-13

- The merchant can stop selling an item while a few units are still left.
- Shopify: core, full, by DRR-INV-2; its sources: [`Unavailable inventory is on hand, but can't be sold.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/adjusting-inventory/adjusting-inventory-quantities.md?plain=1#L344); [`**Safety stock**: Inventory that's being held in reserve.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/adjusting-inventory/adjusting-inventory-quantities.md?plain=1#L348); [`An item is out of stock when inventory is tracked and the inventory level is at zero or below.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/selling-when-out-of-stock.md?plain=1#L3); [`set some inventory aside as Safety Stock to guard your store from overselling`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/merchant-changelog/changelog.shopify.com@posts/items.jsonl)
- Status: fitted
- Salla: configuration, full, by DRR-INV-2
- Zid: not read
- WooCommerce: configuration, full, by DRR-INV-2, DRT-INV-4
- BigCommerce: not read

### DN-INV-14

- An item counts as low, or as gone, at each of the merchant's places by the limit the merchant has set for that place.
- Shopify: configuration, full; its sources: [`check the inventory for the variant at a specified location.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl); [`**One location**: If you have a single warehouse or store, then your default location is sufficient.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/initial-inventory-setup.md?plain=1#L47); [`You can now set inventory aside as Unavailable at a specific location, preventing it from being sold.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/merchant-changelog/changelog.shopify.com@posts/items.jsonl); [`If you need to do inventory based on locations, or if you want to track low stock, then you should continue to use the Inventory quantity changed trigger.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/merchant-changelog/changelog.shopify.com@posts/items.jsonl)
- Status: fitted
- Salla: not read
- Zid: not read
- WooCommerce: not read
- BigCommerce: configuration, full, by DRE-INV-25

### DN-INV-16

- An outside party that stores the merchant's goods or keeps its books can keep the store's quantities right.
- Shopify: extension it names, full, by DRA-INV-1; its sources: [`InventoryQuantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl); [`FulfillmentService.inventoryManagement`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`This fulfillment service automatically adjusts inventory quantities.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-translations/en-ar@2026-10-31/english.jsonl); [`Synchronize the following data from Acumatica to Shopify, and from Shopify to Acumatica:`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/b2b/reports-and-automations/external-integrations.md?plain=1#L34-L44); [`Third-party apps can also automatically adjust your inventory.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/adjusting-inventory/adjustment-history.md?plain=1#L83); [`If you use apps that physically stock inventory for you, then they're treated as locations.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/locations/setup.md?plain=1#L19)
- Status: fitted
- Salla: not read
- Zid: not read
- WooCommerce: not read
- BigCommerce: extension it names, full, by DRA-INV-1

### DN-INV-17

- The merchant can keep chosen items out of the automatic exchange of quantities with its other systems.
- Shopify: core, partial, by DRF-INV-10; its sources: [`InventoryLevel.canDeactivate`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.deactivationAlert`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.isActive`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`Each location maintains its own inventory count`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/multi-managed-inventory.md?plain=1#L72); [`Your products are stocked at your own locations instead of the fulfillment service.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/multi-managed-inventory.md?plain=1#L130); [`If you unlink a product, then you deactivate the sync for a product between Shopify and Faire.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/online-sales-channels/marketplaces/faire/brands/product-catalog.md?plain=1#L48)
- Status: fitted in part
- Unmet (part): The same for an accounting or resource-planning system that writes to the merchant's own places: no page shows a way to leave a chosen item out of its exchange.. Its status: misfit
  - Salla meets it, by DRT-INV-8
- What the lookup is known to miss: asked in the model's words, it found the item in the first 10 results for 2 of 20 held-out rows; in Shopify's words, 16 of the 18 misses came in the first 20, an upper bound ([the design, section 15](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/briefs/DR-domain-design.md?plain=1#L308)).
- Salla: configuration, full, by DRT-INV-8
- Zid: not read
- WooCommerce: not read
- BigCommerce: not read

### DN-INV-18

- What is offered online counts the stock of the places the merchant wants counted there, and of no others.
- Shopify: configuration, full, by DRR-INV-9; its sources: [`Preventing a location from fulfilling online orders removes any inventory assigned to the location from a product's online quantity.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/locations/fulfillment.md?plain=1#L103); [`The location's inventory can still be used to fulfill draft orders and orders from other sales channels.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/locations/fulfillment.md?plain=1#L107); [`This option is activated by default for each new location.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/locations/setup.md?plain=1#L48); [`**One location**: If you have a single warehouse or store, then your default location is sufficient.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/initial-inventory-setup.md?plain=1#L47); [`their inventory is still counted in your total inventory, but not in your online quantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/multi-managed-inventory.md?plain=1#L35)
- Status: fitted
- Salla: not read
- Zid: not read
- WooCommerce: not read
- BigCommerce: configuration, partial, by DRR-INV-9, DRT-INV-9

### DN-INV-19

- Buyers see an item that has run out, or don't, as the merchant chooses.
- Shopify: configuration, full, by DRT-INV-5; its sources: [`Hide out of stock products from your online store and republish when they have at least one variant with inventory`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl); [`When you hide out of stock products, they're removed from your collections and won't be displayed to your customers.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/hide-out-of-stock.md?plain=1#L11); [`For **Inventory stock**, select **is greater than** and enter <kbd>0</kbd>.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/hide-out-of-stock.md?plain=1#L17); [`Out of stock products can be displayed, hidden or placed last in the returned results.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/online-store/storefront-search/search-and-discovery-modify-search.md?plain=1#L42)
- Status: fitted
- Salla: configuration, full, by DRT-INV-5
- Zid: not read
- WooCommerce: configuration, full, by DRT-INV-5
- BigCommerce: configuration, full, by DRT-INV-5 (its rows were joined by role alone)

### DN-INV-20

- Buyers see how many units of an item are left, or don't, as the merchant chooses.
- Shopify: configuration, full; its sources: [`show_inventory_quantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261007T111658Z-cli-theme-pull-live/files/theme/blocks/product-inventory.liquid#L126-L140); [`Inventory levels aren't displayed on product pages.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/online-store/themes/theme-support/theme-support-customization.md?plain=1#L23); [`block is built into your theme.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/online-store/themes/theme-support/theme-support-customization.md?plain=1#L33)
- Status: fitted
- Salla: not read
- Zid: not read
- WooCommerce: configuration, full, by DRT-INV-6
- BigCommerce: not read

### DN-INV-22

- An item's total and the quantities at its places always agree.
- Shopify: core, full; its sources: [`Total inventory across all locations: {availableInventoryCount} available`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-translations/en-ar@2026-10-31/english.jsonl); [`By default, the available quantity for all locations displays in the **Variants** section.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/products/variants/searching-filtering.md?plain=1#L35)
- Status: fitted
- Salla: core, full, by DRR-INV-1
- Zid: not read
- WooCommerce: not read
- BigCommerce: not read

## The needs of the same record under other capabilities

- DN-INV-9: The merchant learns when an order takes more units of an item than it has. (CM-NTF-001; fitted)
- DN-INV-11: The merchant learns that an item is running low while there is still time to get more. (CM-INV-004; fitted)
- DN-INV-12: The merchant learns when an item has run out. (CM-NTF-001; fitted)
- DN-INV-15: Units kept for an order that isn't paid can be sold again once its payment is no longer awaited, without staff putting them back. (CM-INV-008; fitted)
- DN-INV-21: Buyers who showed interest in an item don't miss their chance when it comes back or is nearly gone. (CM-NTF-001; fitted)

## The other records that serve it, not restated yet

- DR-INV-3, the stock movement (transfer, adjustment, count; a grouping: each platform's records stay apart)
- DR-INV-4, the inventory item

## Known issues, as questions

- DN-INV-1: how, and at which layer, does each of Zid, WooCommerce and BigCommerce meet it? Not read.
- DN-INV-2: how, and at which layer, does WooCommerce meet it? Not read.
- DN-INV-4: how, and at which layer, does each of WooCommerce and BigCommerce meet it? Not read.
- DN-INV-5: how, and at which layer, does each of Salla, Zid, WooCommerce and BigCommerce meet it? Not read.
- DN-INV-6: how, and at which layer, does Zid meet it? Not read.
- DN-INV-7: how, and at which layer, does BigCommerce meet it? Not read.
- DN-INV-8: how, and at which layer, does each of Salla, Zid and BigCommerce meet it? Not read.
- DN-INV-10: how, and at which layer, does BigCommerce meet it? Not read.
- DN-INV-13: how, and at which layer, does each of Zid and BigCommerce meet it? Not read.
- DN-INV-14: how, and at which layer, does each of Salla, Zid and WooCommerce meet it? Not read.
- DN-INV-16: how, and at which layer, does each of Salla, Zid and WooCommerce meet it? Not read.
- DN-INV-17: how, and at which layer, does each of Zid, WooCommerce and BigCommerce meet it? Not read.
- DN-INV-18: how, and at which layer, does each of Salla, Zid and WooCommerce meet it? Not read.
- DN-INV-19: how, and at which layer, does Zid meet it? Not read.
- DN-INV-20: how, and at which layer, does each of Salla, Zid and BigCommerce meet it? Not read.
- DN-INV-22: how, and at which layer, does each of Zid, WooCommerce and BigCommerce meet it? Not read.
- DRF-INV-3, the quantities held at the place, by name: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRF-INV-6, the item's stock status, stored, set, or derived from its quantities: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRE-INV-4, an item runs out of stock: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRE-INV-5, an item comes back in stock: the platforms' meanings conflict. What does each mean by it, and which meaning does the class take?
- DRT-INV-5, what buyers see of an out-of-stock item: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRR-INV-2, when stock reaches a threshold the item shows out of stock; Salla: at a branch, and new orders are disabled; WooCommerce: store-wide, with an email, leaving existing in-stock items as they are: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRR-INV-9, BigCommerce: by default, the storefront and its location queries take stock levels from the default location only; an item out of stock there is out of stock on the storefront even with stock at other locations (stock summed across locations is DRT-INV-9, by request): the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRA-INV-1, partner: manages or holds the store's stock quantities: Shopify's fulfillment services; BigCommerce's partner solutions, as the source of truth: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRA-INV-2, buyer: Salla: an unpaid order reserves stock, and an order created through the store decreases it, logged with user type customer: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
