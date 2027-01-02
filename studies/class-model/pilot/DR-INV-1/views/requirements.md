# The needs, as requirements

This document is generated from the model's tables. A change is made in the tables, never here: the next build writes it again.

New to these pages? [How to read these pages](key.md) explains each id, word and mark.

Of the 348 links it shows, 204 are not yet reviewed.

The headings are the content headings of a stakeholder requirements specification (ISO/IEC/IEEE 29148).

## Stakeholder purpose

Not in this extract.

## Scope

Not in this extract.

## Overview

Not in this extract.

## Stakeholders

Not in this extract.

## Business environment

Not in this extract.

## Mission

Not in this extract.

## Goals and objectives

Not in this extract.

## Business model

Not in this extract.

## Information environment

Not in this extract.

## System processes

Not in this extract.

## Operational policies and rules

Not in this extract.

## Constraints

Not in this extract.

## Modes and states

Not in this extract.

## Operational quality

Not in this extract.

## User requirements

### DN-INV-1

- Statement: The units a buyer has ordered are kept from being sold to anyone else from the moment of the order, paid or not. **(rests on a link that changed since its verdict)**
- Why: Without it two buyers can order the last unit, and the merchant has to cancel an order it accepted.
- Its terms: unit (DT-2), order (DT-12), paid (DT-13), buyer (DT-15) **(this link changed since its verdict)**
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: Capability: the row states that an order changes the quantity (CM-INV-001), whether or not it is paid, so not CM-INV-008 alone. At Shopify the units of an order not yet fulfilled are committed and can't be sold, and are reserved while payment is pending. It holds for items whose stock is tracked, which a new product is unless switched off. Salla's log also names the buyer as who changed the stock: a detail of this row, not in the need.
- Origin:
  - DRA-INV-2, buyer: Salla: an unpaid order reserves stock, and an order created through the store decreases it, logged with user type customer
    - Shopify, stated (on a page): [`inventory refers to the number of units that are set aside and can't be sold, such as units in an unfulfilled order, reserved in a draft order, or in a transfe…`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/fundamentals/inventory-states.md?plain=1#L76)
    - Salla, stated (seen in an instance): [`GET api.salla.dev/admin/v2/products/quantities/audit $.data[].reason`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json); [`GET api.salla.dev/admin/v2/products/quantities/audit $.data[].user.type`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json); [`GET api.salla.dev/admin/v2/products/quantities/audit $.data[].reason`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json)
    - Zid, WooCommerce and BigCommerce: not held
    - The platforms' meanings `differ`
- Shopify: core, full, by DRA-INV-2; its sources: [`Inventory tracked`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261006T225457Z-sweep-trial-my-store-8/steps/453.text.txt#L59-L67); [`The order is created, customers can complete the checkout, and inventory is reserved for the order, but payment isn’t guaranteed.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/fulfillment/managing-orders/order-status.md?plain=1#L51); [`inventory refers to the number of units that are set aside and can't be sold, such as units in an unfulfilled order, reserved in a draft order, or in a transfe…`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/fundamentals/inventory-states.md?plain=1#L76)
- Status: fitted
- Salla: core, full, by DRA-INV-2 (its rows were joined by role alone)
- Zid: not read
- WooCommerce: not read
- BigCommerce: not read
- Variability: optional, by the merchant, scope general. Whether a store manages stock is a setting (DRT-INV-1), and without managed stock there are no units to keep.

### DN-INV-2

- Statement: The merchant can know how many units of each thing it sells are at each of the places where it holds stock.
- Why: Goods in several shops or stores are sold, moved and reordered place by place; one figure for all of them doesn't say where a unit can be sent from, or which place needs more.
- Its terms: unit (DT-2), place (DT-3), stock (DT-4), merchant (DT-16)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: The record and its two relations are one need: a quantity says nothing until it says of what and where. Capability: the quantities themselves, so CM-INV-001. At Shopify every product is kept per location from the start, with one location in a new store; the merchant adds others as it opens them, 10 active ones on the Basic, Grow and Advanced plans, 2 on Starter, 200 on Plus. Reading: adding a place is the work the need is about, so core. At Salla it holds once the store manages products by branch, a feature it activates (DRR-INV-1).
- Origin:
  - DR-INV-1, the stock of an item at a place
    - Shopify, stated (in a complete list): [`InventoryLevel`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
    - Salla, stated (seen in an instance): [`GET api.salla.dev/admin/v2/inventory $.data[]`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261008T133523Z-sweep-demo-store-en/responses/0601.json)
    - Zid, stated (in a complete list): [`GET /v1/products/ ProductItemObject.stocks`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/8df2a239678b58e04bf6516e701e533296f1a014/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt#L6-L3910)
    - BigCommerce, stated (on a page): [`029-docs.bigcommerce.com Inventory`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/029-docs.bigcommerce.com/raw.txt#L7-L9)
    - WooCommerce: not held
  - DRF-INV-1, the item whose stock it is
    - Shopify, stated (in a complete list): [`InventoryLevel.item`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
    - Salla, stated (seen in an instance): [`GET api.salla.dev/admin/v2/inventory $.data[].variant_id`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261008T133523Z-sweep-demo-store-en/responses/0601.json)
    - Zid, stated (in a complete list): [`GET /v1/products/ ProductVariantObject.stocks`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/8df2a239678b58e04bf6516e701e533296f1a014/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt#L6-L3910)
    - WooCommerce and BigCommerce: not held
  - DRF-INV-2, the place where the stock is held
    - Shopify, stated (in a complete list): [`InventoryLevel.location`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
    - Salla, stated (in a complete list): [`POST /products/quantities/bulk updateBulkQuantity_request_body.products[].branch`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L71)
    - Zid, stated (in a complete list): [`GET /v1/products/ ProductStockObject.location`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/8df2a239678b58e04bf6516e701e533296f1a014/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt#L6-L3910)
    - WooCommerce and BigCommerce: not held
- Shopify: core, full, by DR-INV-1, DRF-INV-1, DRF-INV-2; its sources: [`InventoryLevel`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.item`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.location`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`When you assign a product to multiple locations, inventory is tracked separately for each location.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/multi-managed-inventory.md?plain=1#L3)
- Status: fitted
- Salla: configuration, full, by DR-INV-1, DRF-INV-1, DRF-INV-2 (its rows were joined by role alone)
- Zid: core, full, by DR-INV-1, DRF-INV-1, DRF-INV-2
- WooCommerce: not read
- BigCommerce: core, full, by DR-INV-1 (its rows were joined by role alone)
- Variability: optional, by the merchant, scope general. Whether a store manages stock at all is a setting (DRT-INV-1); one that doesn't has no quantity at any place.

### DN-INV-3

- Statement: The merchant can know at any moment how many units of an item it has left to sell.
- Why: The quantity moves with each sale, delivery and correction; a figure that lags makes the merchant sell what it doesn't have, or stop selling what it does.
- Its terms: item (DT-1), unit (DT-2), merchant (DT-16)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: The event is under this need by R2: the change of the quantity is what keeps the figure true. At Shopify the variant holds its total sellable quantity and orders change it by themselves; tracking is on in a new product. Units staff haven't recorded are not in it anywhere. At WooCommerce a product's stock is counted once that is switched on for it (default false, in the schema behind DRF-INV-39), so configuration. BigCommerce's quantity is there only if tracking is enabled; whether it is in a new product is not shown, so its layer is a reading. Salla's and Zid's layers are readings too: their rows state a quantity on each product, and no switch.
- Origin:
  - DRE-INV-1, a stock level is updated
    - Shopify, stated (in a complete list): [`WebhookSubscriptionTopic.INVENTORY_LEVELS_UPDATE`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
    - Salla, stated (in a complete list): [`demo@en product.quantity.updated`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-webhook-events/demo@en/items.jsonl#L31)
    - Zid, absent from its complete list: no `stock` in [`Merchant Events`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/070-docs.zid.sa/raw.txt#L18-L62)
    - BigCommerce, stated (on a page): [`store/channel/*/inventory/product/stock_changed`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L67); [`Fires when a product or variant stock level changes at a location.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L67)
    - WooCommerce: not held
    - Delivery terms: Shopify: requires the read_inventory scope (the topic's description); BigCommerce: fired at a location, a merchant's manual adjustment in the control panel or API among its causes
  - DRF-INV-4, the item's stock quantity
    - Shopify, stated (in a complete list): [`ProductVariant.inventoryQuantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
    - Salla, stated (in a complete list): [`GET /products/{product} ProductDetails.quantity`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L35); [`GET /products/{product} ProductVariant.stock_quantity`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L35)
    - Zid, stated (in a complete list): [`GET /v1/products/ ProductItemObject.quantity`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/8df2a239678b58e04bf6516e701e533296f1a014/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt#L6-L3910)
    - WooCommerce, stated (in a complete list): [`WC_REST_Product_Variations_Controller::get_item_schema stock_quantity`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-product-variations-controller.php#L736); [`WC_REST_Products_Controller::get_item_schema stock_quantity`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-products-controller.php#L1412)
    - BigCommerce, stated (on a page): [`Inventory Level`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/088-docs.bigcommerce.com/text.txt#L1005)
- Shopify: core, full, by DRF-INV-4, DRE-INV-1; its sources: [`Inventory tracked`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261006T225457Z-sweep-trial-my-store-8/steps/453.text.txt#L59-L67); [`ProductVariant.inventoryQuantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`WebhookSubscriptionTopic.INVENTORY_LEVELS_UPDATE`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`When customers place orders, your inventory is sold to customers and your inventory levels are automatically updated in your Shopify admin.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/fundamentals/understanding-inventory-management.md?plain=1#L21)
- Status: fitted
- Salla: core, full, by DRF-INV-4, DRE-INV-1
- Zid: core, full, by DRF-INV-4
- WooCommerce: configuration, full, by DRF-INV-4, DRF-INV-39
- BigCommerce: configuration, full, by DRF-INV-4, DRE-INV-1
- Variability: optional, by the merchant, scope general. Counting can be switched off for the store (DRT-INV-1) or left out for an item (DRF-INV-5).

### DN-INV-4

- Statement: The merchant can tell the units it can sell from those it holds or expects but can't sell.
- Why: Some units on the shelf are promised to orders, damaged or kept back, and some are still on their way; one figure for all of them promises buyers what they can't have, and hides what will soon arrive.
- Its terms: unit (DT-2), merchant (DT-16)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: Not joined to the quantity at a place: that need is met by one figure, this one only by several. Shopify shows on hand, available, committed, unavailable and incoming for each item and location, and unavailable apart as damaged, quality control, safety stock and other (the help adds "if your store uses unavailable inventory states", without saying which stores don't). Salla's names (total, available, committed, inbound, outbound, reserved, unavailable, standby) are seen in one store's answer, their meanings not stated. Zid's record holds only the available quantity of a place, so it states what can be sold and nothing of the rest: partial.
- Origin:
  - DRF-INV-3, the quantities held at the place, by name
    - Shopify, stated (in a complete list): [`InventoryLevel.quantities`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryQuantity.name`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
    - Salla, stated (seen in an instance): [`GET api.salla.dev/admin/v2/inventory $.data[].inventory`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261008T133523Z-sweep-demo-store-en/responses/0601.json)
    - Zid, stated (in a complete list): [`GET /v1/products/ ProductStockObject.available_quantity`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/8df2a239678b58e04bf6516e701e533296f1a014/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt#L6-L3910)
    - WooCommerce and BigCommerce: not held
    - The platforms' meanings `differ`
- Shopify: core, full, by DRF-INV-3; its sources: [`InventoryLevel.quantities`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryQuantity.name`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`The state of your quantities is displayed on your [**Inventory**](https://admin.shopify.com/products/inventory) page next to each product or variant.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/fundamentals/inventory-states.md?plain=1#L5)
- Status: fitted
- Salla: core, full, by DRF-INV-3 (its rows were joined by role alone)
- Zid: core, partial, by DRF-INV-3 (its rows were joined by role alone)
- WooCommerce: not read
- BigCommerce: not read
- Variability: optional, by the merchant, scope general. Whether a store manages stock is a setting (DRT-INV-1); one that counts nothing has no units to tell apart.

### DN-INV-5

- Statement: Each of the merchant's places stocks the items the merchant has chosen for it, and no others.
- Why: Not every place carries every item: a shop has no room for some, an outside warehouse takes only part of the range, and an order must not be sent to a place that never has the item.
- Its terms: item (DT-1), place (DT-3), stocks (DT-5), merchant (DT-16)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: At Shopify a new product is assigned to every location, and staff choose for each product which locations carry it; the item can't be taken off a place that still owes it to an order or a transfer. Core: a record made for the purpose joins the item and the place, and that wins over the other reading, a setting that later orders follow.
- Origin:
  - DRE-INV-2, an item is connected to a place, or disconnected from it
    - Shopify, stated (in a complete list): [`WebhookSubscriptionTopic.INVENTORY_LEVELS_CONNECT`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`WebhookSubscriptionTopic.INVENTORY_LEVELS_DISCONNECT`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
    - Salla, Zid, WooCommerce and BigCommerce: not held
  - DRF-INV-10, whether the item is stocked at the place
    - Shopify, stated (in a complete list): [`InventoryLevel.canDeactivate`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.deactivationAlert`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.isActive`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
    - Salla, Zid, WooCommerce and BigCommerce: not held
- Shopify: core, full, by DRF-INV-10, DRE-INV-2; its sources: [`InventoryLevel.canDeactivate`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.deactivationAlert`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.isActive`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`WebhookSubscriptionTopic.INVENTORY_LEVELS_CONNECT`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`WebhookSubscriptionTopic.INVENTORY_LEVELS_DISCONNECT`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`You can activate or deactivate a product at a location at any time without affecting its inventory quantities.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/multi-managed-inventory.md?plain=1#L22)
- Status: fitted
- Salla: not read
- Zid: not read
- WooCommerce: not read
- BigCommerce: not read
- Variability: optional, by the merchant, scope general. A store with a single place has nothing to choose: Shopify's help on initial inventory setup says the default location is then sufficient. The choice is a flag for each item and place (DRF-INV-10).

### DN-INV-6

- Statement: Buyers can buy an item while the merchant has it, and not once it has run out. **(rests on a link that changed since its verdict)**
- Why: An order for an item that has run out has to be cancelled and paid back, and an item that is back but still shown as having run out earns nothing.
- Its terms: item (DT-1), run out (DT-8), buyer (DT-15) **(this link changed since its verdict)**, merchant (DT-16)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: The two states, the field that holds them and the two events that pass between them are one need: each says whether the item is on offer now. The states are under it and not under a need to be told of them (R2). At Shopify a tracked item stops selling at zero unless the merchant chose otherwise, and tracking is on and selling when out of stock is off in a new product. In person it differs: the point of sale warns staff and lets them sell on. Salla: its rows show an item coming back, and orders stopped when a branch's stock falls to a limit (DRR-INV-2); that the same holds at zero with no limit set is a reading. BigCommerce's flag is known by name only.
- Origin:
  - DRE-INV-4, an item runs out of stock
    - Shopify, stated (in a complete list): [`WebhookSubscriptionTopic.VARIANTS_OUT_OF_STOCK`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
    - Salla, absent from its complete list: no `out_of_stock` in [`demo@en product.quantity.low`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-webhook-events/demo@en/items.jsonl#L35); [`webhooks product.quantity.low`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-event-lists/webhooks/items.jsonl#L22); [`partner@en product.quantity.low`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/portal-webhook-events/partner@en/items.jsonl#L27)
    - Zid, absent from its complete list: no `stock` in [`Merchant Events`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/070-docs.zid.sa/raw.txt#L18-L62)
    - BigCommerce, stated (on a page): [`store/channel/*/inventory/product/out_of_stock_reached`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L69); [`Fires when a product or variant stock level is zero at a location.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L69); [`Stock levels must change through an order.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L69)
    - WooCommerce: not held
    - The platforms' meanings `differ`
    - Delivery terms: Shopify: online channels receive it only when the variant becomes out of stock online (the topic's description); BigCommerce: at a location, and only where stock levels change through an order (the topic's description)
  - DRE-INV-5, an item comes back in stock
    - Shopify, stated (in a complete list): [`WebhookSubscriptionTopic.VARIANTS_IN_STOCK`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
    - Salla, stated (in a complete list): [`webhooks product.available`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-event-lists/webhooks/items.jsonl#L21); [`partner@en product.available`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/portal-webhook-events/partner@en/items.jsonl#L26)
    - Zid, WooCommerce and BigCommerce: not held
    - The platforms' meanings `conflict`
    - Delivery terms: Shopify: online channels receive it only when the variant becomes in stock online (the topic's description)
  - DRF-INV-6, the item's stock status, stored, set, or derived from its quantities
    - Shopify, stated (in a complete list): [`Product.hasOutOfStockVariants`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`ProductVariant.availableForSale`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
    - WooCommerce, stated (in a complete list): [`WC_REST_Product_Variations_Controller::get_item_schema stock_status`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-product-variations-controller.php#L741); [`WC_REST_Products_Controller::get_item_schema stock_status`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-products-controller.php#L1417)
    - BigCommerce, stated (on a page): [`is_in_stock`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L70)
    - Salla and Zid: not held
    - The platforms' meanings `differ`
  - DRS-INV-1, in stock (Shopify holds no such value: a variant becoming in stock is a topic, DRE-INV-5; its availability is DRF-INV-6)
    - WooCommerce, stated (in a complete list): [`wc_get_product_stock_status_options ProductStockStatus::IN_STOCK`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-product-functions.php#L1405)
    - Shopify, Salla, Zid and BigCommerce: not held
  - DRS-INV-2, out of stock (Salla holds it as a product status the merchant sets: DRS-CAT-6; Shopify holds no such value, and its help derives it from tracking and the inventory level: DRF-INV-6, DRE-INV-4)
    - WooCommerce, stated (in a complete list): [`wc_get_product_stock_status_options ProductStockStatus::OUT_OF_STOCK`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-product-functions.php#L1406)
    - Shopify, Salla, Zid and BigCommerce: not held
- Shopify: core, full, by DRF-INV-6, DRE-INV-4, DRE-INV-5; its sources: [`Inventory tracked`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261006T225457Z-sweep-trial-my-store-8/steps/453.text.txt#L59-L67); [`Product.hasOutOfStockVariants`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`ProductVariant.availableForSale`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`WebhookSubscriptionTopic.VARIANTS_IN_STOCK`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`WebhookSubscriptionTopic.VARIANTS_OUT_OF_STOCK`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`**Stop selling when out of stock**: This is the default setting. When a product reaches zero inventory, customers can't add it to their cart.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/initial-inventory-setup.md?plain=1#L111)
- Status: fitted
- Salla: core, full, by DRE-INV-5, DRR-INV-2
- Zid: not read
- WooCommerce: core, full, by DRF-INV-6, DRS-INV-1, DRS-INV-2
- BigCommerce: core, full, by DRE-INV-4, DRF-INV-6, DRR-INV-9
- Variability: optional, by the merchant, scope general. An item can be held as unlimited (DRF-INV-5) and a store can manage no stock (DRT-INV-1): what isn't counted never runs out.

### DN-INV-7

- Statement: The merchant can go on taking orders for an item after it has run out.
- Why: More is on its way, or the item is bought or made only once it is ordered; refusing the orders loses sales the merchant could serve.
- Its terms: item (DT-1), run out (DT-8), order (DT-12), merchant (DT-16)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: At Shopify it is an option of each product or variant, off in a new product, which then holds for the orders that follow: configuration. WooCommerce's is off by default too. Salla's flag is on each branch's quantity, false in the answers seen and with no description: that it means the same is a reading.
- Origin:
  - DRF-INV-7, whether the item can still be ordered once out of stock **(rests on a link judged invalid)**
    - Shopify, stated (in a complete list): [`ProductVariant.inventoryPolicy`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`ProductVariantInventoryPolicy.DENY`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`ProductVariantInventoryPolicy.CONTINUE`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
    - Salla, stated (seen in an instance): [`GET api.salla.dev/admin/v2/products/{id} $.data.branches_quantities[].allow_negative`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261203T073814Z-journey-menus-demo-en/responses/0175.json); [`GET api.salla.dev/admin/v2/products/{id}/variants $.data[].branches_quantities[].allow_negative`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261203T082959Z-journey-menus-custom-demo-en/responses/0623.json)
    - Zid, absent from its complete list: no `allow_negative` in [`GET /v1/products/ ProductItemObject.stocks`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/8df2a239678b58e04bf6516e701e533296f1a014/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt#L6-L3910) **(this link was judged invalid)**
    - WooCommerce, stated (in a complete list): [`WC_REST_Product_Variations_Controller::get_item_schema backorders`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-product-variations-controller.php#L748-L752); [`WC_REST_Products_Controller::get_item_schema backorders`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-products-controller.php#L1424-L1428); [`wc_get_product_backorder_options no`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-product-functions.php#L1420); [`wc_get_product_backorder_options notify`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-product-functions.php#L1421); [`wc_get_product_backorder_options yes`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-product-functions.php#L1422)
    - BigCommerce: not held
- Shopify: configuration, full, by DRF-INV-7 **(rests on a link judged invalid)**; its sources: [`Sell when out of stock`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261006T225457Z-sweep-trial-my-store-8/steps/453.text.txt#L70-L71); [`ProductVariant.inventoryPolicy`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`ProductVariantInventoryPolicy.DENY`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`ProductVariantInventoryPolicy.CONTINUE`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`Select **Continue selling when out of stock** from the **Inventory** section of a product or variant in your Shopify admin.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/selling-when-out-of-stock.md?plain=1#L12)
- Status: fitted
- Salla: configuration, full, by DRF-INV-7 **(rests on a link judged invalid)** (its rows were joined by role alone)
- Zid: none, none, by DRF-INV-7 **(rests on a link judged invalid)**
- WooCommerce: configuration, full, by DRF-INV-7 **(rests on a link judged invalid)**
- BigCommerce: not read
- Variability: optional, by the merchant, scope general. It is chosen item by item, and an item left alone stops selling when it runs out (DRF-INV-7).

### DN-INV-8

- Statement: A buyer is told, before ordering, when an item has run out and will come later.
- Why: A buyer who expects the item at once cancels, complains or claims the money back; one who knew of the wait and ordered anyway has accepted it.
- Its terms: item (DT-1), run out (DT-8), buyer (DT-15)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: Not joined to taking such orders (DN-INV-7): a platform can take them and tell the buyer nothing, as Shopify does until the merchant acts. Shopify's free Online Store 2.0 themes have an Inventory block built in from version 8.0.0. In a theme of that kind the block prints a wording of its own, for the variant looked at, when the item is at zero and still sold; it reads "In stock" as it comes, and the merchant rewrites it in the theme content editor: configuration, with no app. Reading: no one page shows the whole, and none shows a merchant doing it; the block's code is read in a capture that gives only a test theme's name (Generated Data Theme 1.0.0), and the step from it to Shopify's free themes is a reading. Limits: the merchant has to add the block; one wording serves every such item; Horizon's block has no wording for this case and reads "In stock"; and the help on theme customizations advises against showing the count in stores that sell on at zero, where the block prints no count. Other ways, not counted: pre-order apps, which Shopify's help sends the merchant to (one, back-in-stock-restock-alerts, by its App Store listing), and which the help limits to stores using Shopify Payments or PayPal Express, to the online store and custom storefronts, and to checkouts that aren't customized; and a Flow template that switches the whole product's page as it runs out. At WooCommerce the buyer sees "Available on backorder" where the merchant chose to notify (DRF-INV-7).
- Origin:
  - DRS-INV-3, on backorder
    - WooCommerce, stated (in a complete list): [`wc_get_product_stock_status_options ProductStockStatus::ON_BACKORDER`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-product-functions.php#L1407)
    - Shopify, Salla, Zid and BigCommerce: not held
- Shopify: configuration, full; its sources: [`inventory_out_of_stock_continue_selling`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20260930T103225Z-sweep-dev/answers/admin.shopify.com/MarketingConsentLabels/3207737068552bbfa93c8da7dbdd1c3cdbd1edfbaf8e7fe58b800caea3eacfd8.json); [`inventory_out_of_stock_continue_selling`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261004T092454Z-sweep-instances/answers/admin.shopify.com/FetchThemeFiles/303a088b5ee03358b10b20b042b7ed55dc3b9e5cd789ca5526a4262716921677.json); [`Select **Edit default theme content** from the dropdown menu.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/online-store/themes/customizing-themes/language/change-wording.md?plain=1#L19-L25); [`block is built into your theme.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/online-store/themes/theme-support/theme-support-customization.md?plain=1#L33)
- Status: fitted
- Salla: not read
- Zid: not read
- WooCommerce: configuration, full, by DRS-INV-3, DRF-INV-7 **(rests on a link judged invalid)**
- BigCommerce: not read
- Variability: optional, by the merchant, scope general. It arises only where the merchant lets an item sell after it has run out, which is a choice for each item, as telling the buyer is (DRF-INV-7).

### DN-INV-9

- Statement: The merchant learns when an order takes more units of an item than it has.
- Why: Such an order can't be sent until more are bought or made, and nobody starts on that while the order looks like any other.
- Its terms: item (DT-1), unit (DT-2), order (DT-12), merchant (DT-16)
- Parent capability: CM-NTF-001, Notifications: the messages the store sends to customers and staff, automatically or by its staff from a record's page, with their settings and templates (Shopify Notifications, Customer notifications, Staff notifications, Contact customer; Salla Notifications / الإشعارات, اعدادات التنبيهات)
- Why there, and why this fit: Capability: the row is a message to the store's staff, CM-NTF-001; CM-INV-004 is of stock running low, before it has run out. At Shopify a Flow workflow does it: it starts when an order, or anything else, changes a variant's quantity, its condition asks whether the quantity is now below zero, and Flow's own action mails the staff. One started by the new order itself can ask the same of each item in it, and so name the order. Reading: no one page shows the whole; one template mails staff when stock is low, another tells them at zero or below, and the merchant changes the number in the condition. A template that checks the items of each new order needs a partner's app, Charlie OMS, and isn't counted. Flow comes with the Basic, Grow, Advanced and Plus plans, not with Starter. Shopify's point of sale also warns staff before they sell what isn't there. At WooCommerce the mail is on by default.
- Origin:
  - DRT-INV-7, backorder notifications
    - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_notify_backorder`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L297-L305)
    - Shopify, Salla, Zid and BigCommerce: not held
- Shopify: configuration, full; its sources: [`The total sellable quantity of the variant.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-step-environment/capture-plus@order-created/items.jsonl); [`you can get notified by email when any of your variant's inventory becomes low.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl); [`The source of the inventory change can be an order, a manual change to inventory, or an app that changes inventory quantities.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/triggers/product-variant-inventory-quantity-changed.md?plain=1#L3); [`If the quantity is less or equal to 0`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/triggers/product-variant-inventory-quantity-changed.md?plain=1#L115)
- Status: fitted
- Salla: not read
- Zid: not read
- WooCommerce: core, full, by DRT-INV-7
- BigCommerce: not read
- Variability: optional, by the merchant, scope general. The message can be switched off (DRT-INV-7), and there is nothing to tell of unless items sell after they have run out (DRF-INV-7).

### DN-INV-10

- Statement: The merchant can sell things without counting how many units of them there are.
- Why: Services, files and goods made to order don't run out; a count for them would be invented, and at zero it would stop their sale for no reason.
- Its terms: unit (DT-2), merchant (DT-16)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: The switch for the whole store and the flag on one item state one need: either way what is sold isn't counted. At Shopify staff switch tracking off for a product; it is on in a new one, so configuration. An item not tracked is never out of stock. WooCommerce has no unlimited flag, but a product isn't counted until that is switched on for it (default false, in the schema behind DRF-INV-39), and its store switch stops counting altogether: core. Salla's and Zid's flag says that an item's quantity is unlimited; that holds only because the platform then counts nothing, so it is configuration. What they give a new product is not shown: their layer is a reading.
- Origin:
  - DRF-INV-5, whether the item's stock is unlimited
    - Shopify, absent from its complete list: no `unlimited_quantity` in [`InventoryItem`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
    - Salla, stated (in a complete list): [`GET /products/{product} ProductDetails.unlimited_quantity`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L35)
    - Zid, stated (in a complete list): [`GET /v1/products/ ProductItemObject.is_infinite`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/8df2a239678b58e04bf6516e701e533296f1a014/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt#L6-L3910)
    - WooCommerce, absent from its complete list: no `unlimited_quantity` in [`WC_REST_Products_Controller::get_item_schema`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-products-controller.php#L1179)
    - BigCommerce: not held
  - DRT-INV-1, whether the store manages stock
    - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_manage_stock`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L253-L259)
    - Shopify, Salla, Zid and BigCommerce: not held
- Shopify: configuration, full, by DRF-INV-39; its sources: [`Inventory tracked`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261006T225457Z-sweep-trial-my-store-8/steps/453.text.txt#L59-L67); [`InventoryItem.tracked`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryItem.trackedEditable`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`Product.tracksInventory`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`Consider not activating inventory tracking for the following products:`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/initial-inventory-setup.md?plain=1#L31-L36)
- Status: fitted
- Salla: configuration, full, by DRF-INV-5
- Zid: configuration, full, by DRF-INV-5
- WooCommerce: core, full, by DRT-INV-1, DRF-INV-39
- BigCommerce: not read
- Variability: optional, by the merchant, scope general. It is a flag of each item, so a store whose items are all counted never uses it (DRF-INV-5).

### DN-INV-11

- Statement: The merchant learns that an item is running low while there is still time to get more.
- Why: Getting more takes days or weeks; learning of it when the item has run out costs the sales in between.
- Its terms: item (DT-1), low (DT-10), merchant (DT-16)
- Parent capability: CM-INV-004, Low stock: alerts and lists (Salla product.quantity.low, product-quantity-notify; WooCommerce ProductsLowInStock)
- Why there, and why this fit: Event, threshold and notice are one need: what counts as low, that it is reached, and that someone is told. The event is under the need it lets the merchant meet, more goods in time (R2). Reworded from 'can see in time': all three rows are about being told, and a list sorted by stock would meet 'can see' for whoever thinks of looking. At Shopify the merchant is told by a Flow workflow it switches on, with a limit it chooses, on the plans that include Flow (Basic, Grow, Advanced, Plus; not Starter). Weighed for core: the product list sorted by inventory, the report of days of stock left, and Sidekick's suggestions on the home page: the first two tell only someone who looks, the third is in early access, for certain merchants, and promises no notice of stock. The rows' Shopify keys are pages of Stocky, an app that ended on 31 August 2026 (the help on moving from Stocky says so), so the cell names no row. Salla's notice is a setting whose state in a new store is not shown: its layer is a reading. WooCommerce's is on by default, at 2 units. BigCommerce's event is at a location and only where an order moved the stock, and nothing says that the merchant's staff are told: partial, a reading.
- Origin:
  - DRE-INV-3, an item's stock falls low
    - Shopify, absent from its complete list: no `LOW_STOCK` in [`WebhookSubscriptionTopic`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl)
    - Salla, stated (in a complete list): [`partner@en product.quantity.low`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/portal-webhook-events/partner@en/items.jsonl#L27)
    - Zid, absent from its complete list: no `stock` in [`Merchant Events`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/070-docs.zid.sa/raw.txt#L18-L62)
    - BigCommerce, stated (on a page): [`store/channel/*/inventory/product/low_stock_reached`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L68); [`Fires when a product or variant stock level is lower or equal to the low-stock value at a location.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L68); [`Stock levels must change through an order.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L68)
    - WooCommerce: not held
    - The platforms' meanings `differ`
    - Delivery terms: BigCommerce: at a location, and only where stock levels change through an order (the topic's description)
  - DRF-INV-8, the item's low-stock threshold
    - Shopify, stated (on a page); an extension it names: [`contains the automatically calculated reorder point (ROP) for each product variant`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/sell-in-person/shopify-pos/inventory-management/stocky/inventory-management/low-stock.md?plain=1#L17)
    - Salla, stated (in a complete list): [`GET /products/{product} ProductVariant.notify_low`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L35)
    - WooCommerce, stated (in a complete list): [`WC_REST_Product_Variations_Controller::get_item_schema low_stock_amount`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-product-variations-controller.php#L767); [`WC_REST_Products_Controller::get_item_schema low_stock_amount`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-products-controller.php#L1443)
    - BigCommerce, stated (on a page): [`warning level`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L70)
    - Zid: not held
    - The platforms' meanings `differ`
  - DRT-INV-2, low-stock notifications and the store's low-stock threshold
    - Shopify, stated (on a page); an extension it names: [`You can opt to receive a daily email notification containing a list of product variants that have low stock.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/sell-in-person/shopify-pos/inventory-management/stocky/inventory-management/low-stock.md?plain=1#L24)
    - Salla, stated (on a page): [`Low stock notification`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-translations/en/settings.json); [`Set up notifications for low stock levels`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-translations/en/settings.json)
    - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_notify_low_stock`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L276-L285); [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_notify_low_stock_amount`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L319-L333)
    - Zid and BigCommerce: not held
    - The platforms' meanings `differ`
- Shopify: configuration, full; its sources: [`In this low stock notification, you can get notified by email when any of your variant's inventory becomes low.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl); [`so you can react before items run out.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/transitioning-from-stocky.md?plain=1#L37)
- Status: fitted
- Salla: configuration, full, by DRE-INV-3, DRF-INV-8, DRT-INV-2
- Zid: not read
- WooCommerce: core, full, by DRF-INV-8, DRT-INV-2
- BigCommerce: configuration, partial, by DRE-INV-3, DRF-INV-8
- Variability: optional, by the merchant, scope general. The notice and its limit are store settings that can be switched off (DRT-INV-2).

### DN-INV-12

- Statement: The merchant learns when an item has run out.
- Why: An item that has run out earns nothing until someone gets more, takes it off a campaign or lets it sell on.
- Its terms: item (DT-1), run out (DT-8), merchant (DT-16)
- Parent capability: CM-NTF-001, Notifications: the messages the store sends to customers and staff, automatically or by its staff from a record's page, with their settings and templates (Shopify Notifications, Customer notifications, Staff notifications, Contact customer; Salla Notifications / الإشعارات, اعدادات التنبيهات)
- Why there, and why this fit: Not joined to DN-INV-11: 'while there is still time to get more' is untrue of it, and a platform can have one notice without the other. The event of running out (DRE-INV-4) is not here (R2). At Shopify it takes a Flow workflow: a trigger for a variant that runs out, or a template that sends a daily summary by email; on the plans that include Flow, not Starter. Weighed for core: the list filtered or sorted by stock, which tells only someone who looks. Salla's notice is a setting whose state in a new store is not shown: its layer is a reading. WooCommerce's is on by default.
- Origin:
  - DRT-INV-3, out-of-stock notifications
    - Shopify, stated (on a page); an extension it names: [`trigger starts a workflow when the inventory for a product variant decreases from 1 or more to 0 or less`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/triggers/variant-out-of-stock.md?plain=1#L3)
    - Salla, stated (on a page): [`Get notified when a product runs out of stock.`](https://github.com/Hamza-ye/observed-sa/blob/b0bd0b16355f5a7de0358db4895f3e77c2e1fc96/structures/salla/dashboard-translations/en/settings.json)
    - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_notify_no_stock`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L287-L295)
    - Zid and BigCommerce: not held
    - The platforms' meanings `differ`
- Shopify: configuration, full, by DRT-INV-3; its sources: [`Every day, gets all the products that have 0 inventory and sends an email summary.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl); [`trigger starts a workflow when the inventory for a product variant decreases from 1 or more to 0 or less`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/triggers/variant-out-of-stock.md?plain=1#L3); [`you might want to send an email or Slack message when a variant is out of stock.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/merchant-changelog/changelog.shopify.com@posts/items.jsonl)
- Status: fitted
- Salla: configuration, full, by DRT-INV-3
- Zid: not read
- WooCommerce: core, full, by DRT-INV-3
- BigCommerce: not read
- Variability: optional, by the merchant, scope general. It is a store setting that can be switched off (DRT-INV-3).

### DN-INV-13

- Statement: The merchant can stop selling an item while a few units are still left.
- Why: A count is never exact, and the last units may be damaged, missing or wanted for exchanges.
- Its terms: item (DT-1), unit (DT-2), merchant (DT-16)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: One key serves both rows at WooCommerce. At Shopify an item stops at zero units available, and staff keep the last ones back by moving them to safety stock, which is on hand but can't be sold; so the item stops while they are still there. Core: the units set aside can be checked in the store room, no switch comes first, and the states stand in the inventory screen of a store captured without any set-up. Limits: it is done item by item and place by place, with no one number for the store, and the help adds "if your store uses unavailable inventory states" without saying which stores don't. Salla's limit is a field of each branch and WooCommerce's a number for the store (0 by default), both a limit at which the platform is to stop the sale from then on: configuration.
- Origin:
  - DRR-INV-2, when stock reaches a threshold the item shows out of stock; Salla: at a branch, and new orders are disabled; WooCommerce: store-wide, with an email, leaving existing in-stock items as they are
    - Shopify, stated (on a page): [`An item is out of stock when inventory is tracked and the inventory level is at zero or below.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/selling-when-out-of-stock.md?plain=1#L3)
    - Salla, stated (in a complete list): [`GET /branches Branch.safety_stock`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L133)
    - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_notify_no_stock_amount`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L337-L338)
    - Zid and BigCommerce: not held
    - The platforms' meanings `differ`
  - DRT-INV-4, the store's out-of-stock threshold
    - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_notify_no_stock_amount`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L335-L348)
    - Shopify, Salla, Zid and BigCommerce: not held
- Shopify: core, full, by DRR-INV-2; its sources: [`Unavailable inventory is on hand, but can't be sold.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/adjusting-inventory/adjusting-inventory-quantities.md?plain=1#L344); [`**Safety stock**: Inventory that's being held in reserve.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/adjusting-inventory/adjusting-inventory-quantities.md?plain=1#L348); [`An item is out of stock when inventory is tracked and the inventory level is at zero or below.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/selling-when-out-of-stock.md?plain=1#L3); [`set some inventory aside as Safety Stock to guard your store from overselling`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/merchant-changelog/changelog.shopify.com@posts/items.jsonl)
- Status: fitted
- Salla: configuration, full, by DRR-INV-2
- Zid: not read
- WooCommerce: configuration, full, by DRR-INV-2, DRT-INV-4
- BigCommerce: not read
- Variability: optional, by the merchant, scope general. The margin is a number the merchant sets, and at nought there is none (DRT-INV-4).

### DN-INV-14

- Statement: An item counts as running low, or as having run out, at each of the merchant's places by the limit the merchant has set for that place.
- Why: A busy shop runs through in a day what a quiet one sells in a month; one limit for all is wrong for most of them.
- Its terms: item (DT-1), place (DT-3), run out (DT-8), low (DT-10), limit (DT-11), merchant (DT-16)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: The event reports a change of three settings at a place: safety stock, the in-stock flag, the warning level. What they share is a limit of its own for each place. At Shopify two layers meet it together: when an item has run out at a place is set by moving units there to safety stock (core), and when it runs low there only as the condition of a Flow workflow that checks one location. The first layer at which the whole is met is configuration; core covers running out alone. No field holds a warning level, so the limit lives in the workflow. Reading: no one page shows a workflow for low stock at one place; a template checks a variant at one place the merchant names and tests whether the quantity is 0 or less, and the merchant changes that number; the trigger's page says where the quantity at a single location is read, and Shopify's changelog says to use that trigger for low stock and for stock by location. Zid's list of events lacks this event, which shows only that no such message is sent, not that the limits are missing, so its cell is not read. Salla's row here is not held, so its cell is not read, though its limit is held at each branch (DRR-INV-2).
- Origin:
  - DRE-INV-25, an item's inventory settings at a place change: its safety stock, in-stock flag or warning level
    - Zid, absent from its complete list: no `stock` in [`Merchant Events`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/070-docs.zid.sa/raw.txt#L18-L62)
    - BigCommerce, stated (on a page): [`store/channel/*/inventory/product/settings_changed`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L70); [`Fires when a product's safety stock, 'is_in_stock' flag, or warning level changes at a location.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L70)
    - Shopify, Salla and WooCommerce: not held
    - Delivery terms: BigCommerce: a product's or variant's inventory settings apply to all storefront channels, and a change triggers one event (the topic's description)
- Shopify: configuration, full; its sources: [`To check the inventory quantity at a single location`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/triggers/product-variant-inventory-quantity-changed.md?plain=1#L45); [`check the inventory for the variant at a specified location.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/triggers/product-variant-inventory-quantity-changed.md?plain=1#L113-L115); [`You can now set inventory aside as Unavailable at a specific location, preventing it from being sold.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/merchant-changelog/changelog.shopify.com@posts/items.jsonl); [`If you need to do inventory based on locations, or if you want to track low stock, then you should continue to use the Inventory quantity changed trigger.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/merchant-changelog/changelog.shopify.com@posts/items.jsonl)
- Status: fitted
- Salla: not read
- Zid: not read
- WooCommerce: not read
- BigCommerce: configuration, full, by DRE-INV-25
- Variability: optional, by the merchant, scope general. It arises only where an item is stocked at more places than one, which the merchant chooses item by item (DRF-INV-10); a store with one place, which Shopify's help on initial inventory setup describes, needs one limit.

### DN-INV-15

- Statement: The merchant can sell again the units kept for an order that isn't paid once its payment is no longer awaited, without staff putting them back.
- Why: A buyer who never pays would otherwise block the units for good, and staff would have to find each such order.
- Its terms: unit (DT-2), order (DT-12), paid (DT-13), payment (DT-14), merchant (DT-16), staff (DT-17)
- Parent capability: CM-INV-008, Stock held for unpaid orders (WooCommerce Hold stock)
- Why there, and why this fit: Joined: the expiry of the hold and the return at cancellation are two ways out of one state. Not joined to DN-INV-1, whose statement ends with keeping the units; DRF-INV-9 holds a hold and its end, and the end is what nothing else states. At Shopify a Flow workflow does it: an order is placed, a wait, the payment looked at again, and Flow's own cancel action with 'Restock items'; on the plans that include Flow. Reading: no one page shows that whole; each step is on Shopify's pages and none needs an app. The template held is for cash on delivery: it waits, and cancels an order staff haven't tagged as confirmed; its last step makes a rule in a partner's app, Blockify, and is left out here. Weighed for core, which does it only in places: a draft order's hold ends at a time staff set (DRA-INV-3), a checkout's after minutes, and in Mexico an unpaid OXXO order is cancelled and its units released. Tried against full: while a provider still processes a payment, cancelling and restocking may be blocked, typically for up to a week (Shopify's help on pending payments); that payment is still awaited, so the need is not broken. At WooCommerce the hold lasts 60 minutes by default and the order is then cancelled: core, but only for an order left pending that a buyer made at the checkout. One on hold for a bank transfer or a cheque has its units taken off the stock and is cancelled by nobody but staff, and neither is one that staff or an app made: partial. Salla's return is logged as done by the system in one store; that it is so in every store is a reading.
- Origin:
  - DRA-INV-3, platform: Salla: stock is returned when an unpaid order is cancelled, logged with user type system
    - Shopify, stated (on a page): [`When a third-party app deletes a reservation or a draft order expires, the inventory returns to <b>Available</b>.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/adjusting-inventory/adjustment-history.md?plain=1#L198)
    - Salla, stated (seen in an instance): [`GET api.salla.dev/admin/v2/products/quantities/audit $.data[].reason`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json); [`GET api.salla.dev/admin/v2/products/quantities/audit $.data[].user.type`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json)
    - Zid, WooCommerce and BigCommerce: not held
    - The platforms' meanings `differ`
  - DRF-INV-9, the stock held for an unpaid order, and when the hold expires
    - WooCommerce, stated (in a complete list): [`WC_Install::get_schema wc_reserved_stock.order_id`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/class-wc-install.php#L2065); [`WC_Install::get_schema wc_reserved_stock.stock_quantity`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/class-wc-install.php#L2067); [`WC_Install::get_schema wc_reserved_stock.expires`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/class-wc-install.php#L2069)
    - Shopify, Salla, Zid and BigCommerce: not held
- Shopify: configuration, full; its sources: [`An order's financial status for display in the Shopify admin.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-step-environment/capture-plus@order-created/items.jsonl); [`cancels it if nobody has confirmed it with the customer, freeing the stock instead of holding it indefinitely.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl); [`When checked, items from the order are returned to the store's inventory.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/actions/cancel-order.md?plain=1#L37-L38); [`Order created`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/actions/cancel-order.md?plain=1#L50-L54); [`After a wait period is over, data related to the workflow is refreshed.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/actions/wait.md?plain=1#L22)
- Status: fitted
- Salla: core, full, by DRA-INV-3 (its rows were joined by role alone)
- Zid: not read
- WooCommerce: core, partial, by DRF-INV-9, DRT-ORD-11
- BigCommerce: not read
- Variability: optional, by the merchant, scope general. The time units are held for an unpaid order is a store setting (DRT-ORD-11), whose own text says to leave it blank to disable it; a store that takes no order unpaid never holds any.

### DN-INV-16

- Statement: An outside party that stores the merchant's goods or keeps its books can keep the store's quantities right.
- Why: Whoever holds the goods sees each unit come and go; the merchant copying its figures by hand would always be late.
- Its terms: quantities (DT-6), merchant (DT-16), store (DT-18), outside party (DT-19)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: The one actor row on who holds the figures. BigCommerce's words are 'the source of truth', Shopify's that the service tracks the stock and sends updates. At Shopify both parties work through apps that its help pages name. For the goods, the Fulfillment Network app: a logistics firm such as Flexport stands as a location of its own, and the app updates the quantities there. For the books, the resource-planning apps of its B2B pages (Acumatica Cloud ERP among them), which exchange inventory both ways. Weighed for core: the store holds such a location and marks its quantities as adjusted by the service, but the updating is done by the party's app, so without one nothing is kept right. BigCommerce's page, for developers, speaks of partner solutions and of the APIs they build on, and names none: a kind of app, so buildable.
- Origin:
  - DRA-INV-1, partner: manages or holds the store's stock quantities: Shopify's fulfillment services; BigCommerce's partner solutions, as the source of truth
    - Shopify, stated (in a complete list): [`InventoryQuantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl); [`FulfillmentService.inventoryManagement`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
    - BigCommerce, stated (on a page): [`These partner solutions then serve as the source of truth for your data.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0426Z-q1-bigcommerce-sources-2/items/014-docs.bigcommerce.com/text.txt#L18)
    - Salla, Zid and WooCommerce: not held
    - The platforms' meanings `differ`
- Shopify: extension it names, full, by DRA-INV-1; its sources: [`InventoryQuantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl); [`FulfillmentService.inventoryManagement`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`This fulfillment service automatically adjusts inventory quantities.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-translations/en-ar@2026-10-31/english.jsonl); [`Synchronize the following data from Acumatica to Shopify, and from Shopify to Acumatica:`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/b2b/reports-and-automations/external-integrations.md?plain=1#L34-L44); [`the Fulfillment Network app updates your inventory in your Shopify store.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/fulfillment/shopify-fulfillment-network/logistics-partners/flexport-inventory.md?plain=1#L25)
- Status: fitted
- Salla: not read
- Zid: not read
- WooCommerce: not read
- BigCommerce: buildable, none, by DRA-INV-1
- Variability: optional, by the merchant, scope general. It arises only where the merchant has taken on such a party (DRA-INV-1); one that stores its own goods counts them itself.

### DN-INV-17

- Statement: The merchant can keep chosen items out of the automatic exchange of quantities with its other systems.
- Why: Some items are sold only in the store, or counted there and not in the other system, whose figure would overwrite the right one.
- Its terms: item (DT-1), quantities (DT-6), merchant (DT-16), other systems (DT-20)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: The row is a label and a list of SKUs; Salla's own help says which systems are meant, shipping companies or accounting systems (the evidence), so only the reason why is still a reading. At Shopify a fulfillment service counts only at its own location, and staff choose for each item which locations stock it: an item left off the service's location is out of its exchange and still sold from the merchant's own places. That is the greater part shown, and core, since the record that joins an item and a place holds it (as in DN-INV-5). Some channel apps that the help pages name do it too for a marketplace, item by item (Faire: 'Unlink'; StockX: 'Exclude from sales channels'), a smaller part, by extension; what both layers together leave is the unmet part. Weighed for full: the apps for resource planning and accounting, for which the help lists what they exchange and no way to leave an item out; the App Store's feature lists for inventory sync, resource planning and accounting apps, which name none; a Flow workflow that fetches a partner's quantities, whose conditions the merchant could change, but no page shows it used to leave items out. An API on which someone could write such an app is no more than buildable.
- Origin:
  - DRT-INV-8, items excluded from stock synchronisation
    - Salla, stated (on a page): [`Exclude products from inventory sync`](https://github.com/Hamza-ye/observed-sa/blob/b0bd0b16355f5a7de0358db4895f3e77c2e1fc96/structures/salla/dashboard-translations/en/settings.json)
    - Shopify, Zid, WooCommerce and BigCommerce: not held
  - The need's own evidence
    - Salla: [`مزامنة المخزون مع الخدمات الخارجية عُدلت كمية المنتج عبر مزامنة المخزون مع شركات الشحن أو الأنظمة المحاسبية.`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/help-articles/ar/texts.jsonl#L119)
- Shopify: core, partial, by DRF-INV-10; its sources: [`InventoryLevel.canDeactivate`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.deactivationAlert`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.isActive`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`Each location maintains its own inventory count`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/multi-managed-inventory.md?plain=1#L72); [`Your products are stocked at your own locations instead of the fulfillment service.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/multi-managed-inventory.md?plain=1#L130); [`If you unlink a product, then you deactivate the sync for a product between Shopify and Faire.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/online-sales-channels/marketplaces/faire/brands/product-catalog.md?plain=1#L48)
- Status: fitted in part
- Unmet (part): The same for an accounting or resource-planning system that writes to the merchant's own places: no page shows a way to leave a chosen item out of its exchange.. Its status: misfit
  - Salla meets it, by DRT-INV-8
- What the lookup is known to miss: asked in the model's words, it found the item in the first 10 results for 2 of 20 held-out rows; in Shopify's words, 16 of the 18 misses came in the first 20, an upper bound ([the design, section 15](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/6d9f54b0a8454c37646fae295e755dc52ead20d8/studies/class-model/briefs/DR-domain-design.md?plain=1#L308)).
- Salla: configuration, full, by DRT-INV-8
- Zid: not read
- WooCommerce: not read
- BigCommerce: not read
- Variability: optional, by the merchant, scope general. It is a list the merchant fills in, and a list left empty keeps nothing out (DRT-INV-8).

### DN-INV-18

- Statement: What is offered online counts the stock of the places the merchant wants counted there, and of no others.
- Why: A shop's shelf may be meant for its walk-in buyers, or may be just what an online buyer could be sent; only the merchant knows which.
- Its terms: place (DT-3), stock (DT-4), merchant (DT-16), online (DT-21)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: The default and its alternative are the two sides of one choice, and Shopify's item states the same choice by location. The two rows apart would be two opposite needs. At Shopify each location has a switch for online orders, on in a new location, and its stock leaves the online quantity when it is off. The switch tells the platform how to count that place's stock from then on, and the need is to have it counted or not, as wanted: configuration, though the switch is on at first. Limits: it can't be switched off for a fulfillment service's location, where the merchant chooses instead which items it stocks; and draft orders and some other channels can still use the stock (Shopify's help on a location's fulfillment). Since January 2026 the checkout also counts only places that can send to the buyer's market. BigCommerce counts the default place alone, or all of them at the merchant's request, and no other choice is stated: partial, and configuration as a reading, since the change is asked for and not made in the admin.
- Origin:
  - DRR-INV-9, BigCommerce: by default, the storefront and its location queries take stock levels from the default location only; an item out of stock there is out of stock on the storefront even with stock at other locations (stock summed across locations is DRT-INV-9, by request)
    - Shopify, stated (on a page): [`their inventory is still counted in your total inventory, but not in your online quantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/multi-managed-inventory.md?plain=1#L35)
    - BigCommerce, stated (on a page): [`By default, Stencil's native storefront and locations queries support stock levels from only the *default* location.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/066-docs.bigcommerce.com/text.txt#L12)
    - Salla, Zid and WooCommerce: not held
    - The platforms' meanings `differ`
  - DRT-INV-9, stock summed across all places, instead of held per place
    - BigCommerce, stated (on a page): [`your store can instead use Aggregated stock`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/066-docs.bigcommerce.com/text.txt#L14)
    - Shopify, Salla, Zid and WooCommerce: not held
- Shopify: configuration, full, by DRR-INV-9; its sources: [`Preventing a location from fulfilling online orders removes any inventory assigned to the location from a product's online quantity.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/locations/fulfillment.md?plain=1#L103); [`This option is activated by default for each new location.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/locations/setup.md?plain=1#L48); [`their inventory is still counted in your total inventory, but not in your online quantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/multi-managed-inventory.md?plain=1#L35)
- Status: fitted
- Salla: not read
- Zid: not read
- WooCommerce: not read
- BigCommerce: configuration, partial, by DRR-INV-9, DRT-INV-9
- Variability: optional, by the merchant, scope general. It arises only where an item is stocked at more places than one, which the merchant chooses (DRF-INV-10); Shopify's help on initial inventory setup describes stores with a single place.

### DN-INV-19

- Statement: Buyers see an item that has run out, or don't, as the merchant chooses.
- Why: Seen, it tells buyers that it exists and may return; hidden, it doesn't disappoint them. Which is better depends on the item.
- Its terms: item (DT-1), run out (DT-8), buyer (DT-15), merchant (DT-16)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: Reworded from 'can decide whether buyers see': the need is what buyers then see. It is to have it either way, so the switch itself is what meets it: configuration on every platform, whatever its first state. At Shopify an item that has run out stays in view, marked sold out by the theme; to hide it the merchant switches on a Flow workflow that takes it off the store and puts it back, or gives a collection the condition of stock above zero; what the store's search does with it is a setting of the Search & Discovery app. The collection's condition needs no Flow. WooCommerce's hiding is off by default. BigCommerce's setting is known by its line in a list, its choices not stated: a reading.
- Origin:
  - DRT-INV-5, what buyers see of an out-of-stock item
    - Shopify, stated (on a page); elsewhere in its model: [`When you hide out of stock products, they're removed from your collections and won't be displayed to your customers.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/hide-out-of-stock.md?plain=1#L11)
    - Salla, stated (in a complete list): [`GET /settings/fields/{slug} slugSettings_response_body{anyOf:6}.show_out_products`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L190)
    - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_hide_out_of_stock_items`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L350-L356)
    - BigCommerce, stated (in a complete list): [`What shoppers will see when a product is out of stock`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/bigcommerce/structures/settings-list/items.jsonl#L19)
    - Zid: not held
    - The platforms' meanings `differ`
- Shopify: configuration, full, by DRT-INV-5; its sources: [`Hide out of stock products from your online store and republish when they have at least one variant with inventory`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl); [`When you hide out of stock products, they're removed from your collections and won't be displayed to your customers.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/hide-out-of-stock.md?plain=1#L11); [`For **Inventory stock**, select **is greater than** and enter <kbd>0</kbd>.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/hide-out-of-stock.md?plain=1#L17); [`Out of stock products can be displayed, hidden or placed last in the returned results.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/online-store/storefront-search/search-and-discovery-modify-search.md?plain=1#L42)
- Status: fitted
- Salla: configuration, full, by DRT-INV-5
- Zid: not read
- WooCommerce: configuration, full, by DRT-INV-5
- BigCommerce: configuration, full, by DRT-INV-5 (its rows were joined by role alone)
- Variability: optional, by the merchant, scope general. It is a setting a store can leave as it comes, with items that have run out still shown (DRT-INV-5).

### DN-INV-20

- Statement: Buyers see how many units of an item are left, or don't, as the merchant chooses.
- Why: 'Two left' hurries a buyer; 'five hundred left' doesn't, and tells competitors what the store holds.
- Its terms: item (DT-1), unit (DT-2), buyer (DT-15), merchant (DT-16)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: Reworded as DN-INV-19 is, for the same cause, and configuration on the same ground: the need is to have it either way. Names no format: the three choices behind the row are always, only when low, never. At Shopify the count is not shown until the merchant adds the theme's Inventory block, built into its free themes from version 8.0.0 and the Horizon family; the block has a switch for showing the number. In Horizon the number shows only at or below a limit the merchant sets, no higher than 100, so 'always' needs a change of that theme's code for a larger stock; in a test store's theme of the older kind it shows above the limit too. The need, to show or not as chosen, is met by both. The block stands in no template of the captured Horizon theme. WooCommerce always shows the count by default, and one setting holds all three choices.
- Origin:
  - DRT-INV-6, how stock quantities are shown to buyers
    - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_stock_format`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L358-L372)
    - Shopify, Salla, Zid and BigCommerce: not held
- Shopify: configuration, full; its sources: [`inventory_in_stock_show_count`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261004T092454Z-sweep-instances/answers/admin.shopify.com/FetchThemeFiles/303a088b5ee03358b10b20b042b7ed55dc3b9e5cd789ca5526a4262716921677.json); [`show_inventory_quantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/raw/runs/20261007T111658Z-cli-theme-pull-live/files/theme/blocks/product-inventory.liquid#L126-L140); [`Inventory levels aren't displayed on product pages.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/online-store/themes/theme-support/theme-support-customization.md?plain=1#L23); [`block is built into your theme.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/online-store/themes/theme-support/theme-support-customization.md?plain=1#L33)
- Status: fitted
- Salla: not read
- Zid: not read
- WooCommerce: configuration, full, by DRT-INV-6
- BigCommerce: not read
- Variability: optional, by the merchant, scope general. Showing no number at all is one of the setting's choices (DRT-INV-6).

### DN-INV-21

- Statement: Buyers who showed interest in an item are told when it comes back or has nearly run out.
- Why: They came when it couldn't be bought, or put it off; without word from the store they buy elsewhere.
- Its terms: item (DT-1), run out (DT-8), buyer (DT-15)
- Parent capability: CM-NTF-001, Notifications: the messages the store sends to customers and staff, automatically or by its staff from a record's page, with their settings and templates (Shopify Notifications, Customer notifications, Staff notifications, Contact customer; Salla Notifications / الإشعارات, اعدادات التنبيهات)
- Why there, and why this fit: The row's item holds both messages at one platform, so 'is told when it is back' alone wouldn't cover it. At Shopify the buyer's interest is kept by a partner's app: Wishlist Plus, named on the help page of Flow's connectors, which starts a workflow when a wished-for product is back or is low, and Wishlist Growth, named by two templates of Flow's own library, which email the buyer in each of the two cases; waitlist apps cover the return alone. Flow and Shopify Messaging, the platform's own email app, send the message, so it holds on the plans that include Flow. Weighed for core: the Shop app tells buyers that a saved product is back, but only those who use that app, not when it has nearly run out, and not as the merchant's own message: partial. Weighed for configuration: Shopify Messaging has a back-in-stock template for a campaign sent by hand, and nothing found keeps who was waiting. Salla's two messages are settings. WooCommerce's sign-ups for an item's return stand behind a feature switched off in the captured store, and nothing shown covers an item that has nearly run out: partial, a reading.
- Origin:
  - DRT-INV-13, notifying buyers who wait for an item when it is back in stock or runs low
    - Shopify, stated (seen in an instance); an extension it names: [`Send a transactional email to customers who requested a restock alert.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl)
    - Salla, stated (on a page): [`Notify customers who added products to their wishlist when they become available again.`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-translations/en/settings.json); [`Notify customers who added products to their wishlist when stock drops below your configured threshold.`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-translations/en/settings.json)
    - WooCommerce, stated (seen in an instance): [`20261029T023745Z-db-after-country-change woocommerce_customer_stock_notifications_allow_signups`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/woocommerce/raw/runs/20261029T023745Z-db-after-country-change/options.tsv?plain=1#L395); [`20261029T023745Z-db-after-country-change woocommerce_feature_customer_stock_notifications_enabled`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/woocommerce/raw/runs/20261029T023745Z-db-after-country-change/options.tsv?plain=1#L447)
    - Zid and BigCommerce: not held
- Shopify: extension it names, full, by DRT-INV-13; its sources: [`Send a transactional email to customers who requested a restock alert.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl); [`Send an email when a wishlisted item comes back in stock.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl); [`Send an email when a wishlisted item is low in stock.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl); [`Email waitlisted customers when a product is back in stock`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/getting-started/workflow-examples.md?plain=1#L189); [`Starts when a product in a customer's wishlist is low on stock.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/connectors/apps.md?plain=1#L2584-L2585)
- Status: fitted
- Salla: configuration, full, by DRT-INV-13 (its rows were joined by role alone)
- Zid: not read
- WooCommerce: configuration, partial, by DRT-INV-13 (its rows were joined by role alone)
- BigCommerce: not read
- Variability: optional, by the merchant, scope general. It is a message the merchant switches on or leaves off (DRT-INV-13).

### DN-INV-22

- Statement: The total the merchant sees for an item always agrees with the quantities at its places.
- Why: Two figures kept apart soon differ, and then nobody knows which to sell by.
- Its terms: item (DT-1), place (DT-3), quantities (DT-6), total (DT-7), merchant (DT-16)
- Parent capability: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)
- Why there, and why this fit: Reading: the source states the rule and not its reason. Weighed 'not known': the rule itself shows what it prevents, a total written beside counts kept by branch. At Shopify the total is shown as the sum over all locations. The online quantity is another figure and may be lower, since a place can be left out of it (DN-INV-18). At Salla the total can't be written on its own once products are managed by branch; that it is then the sum of the branches is a reading.
- Origin:
  - DRR-INV-1, Salla: a variant's own stock quantity is updated only where the store does not manage products by branch
    - Salla, stated (in a complete list): [`PUT /products/quantities/variant/{variant} ProductVariant.stock_quantity`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L78)
    - Shopify, Zid, WooCommerce and BigCommerce: not held
- Shopify: core, full; its sources: [`Total inventory across all locations: {availableInventoryCount} available`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-translations/en-ar@2026-10-31/english.jsonl); [`By default, the available quantity for all locations displays in the **Variants** section.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/products/variants/searching-filtering.md?plain=1#L35)
- Status: fitted
- Salla: core, full, by DRR-INV-1
- Zid: not read
- WooCommerce: not read
- BigCommerce: not read
- Variability: optional, by the merchant, scope general. A store that doesn't manage products by branch keeps one figure, and has nothing that could disagree (DRR-INV-1).

## Operational concept

Not in this extract.

## Operational scenarios

Not in this extract.

## Other detailed concepts

Not in this extract.

## Project constraints

Not in this extract.

## What the records' rows hold beside needs

- Outside the class: 0
- No need behind it: 0
- Not known: 1
  - DN-INV-23: A flag of the platform's stock feature, named as allowing negative quantities, false in every capture held.. The source is a feature list with no description, held in five captures (a demo store in two, two merchants' stores, and signed out), and no other held page of the platform describes the flag. The question: does it let an item sell past zero, as the flag of the same name on a branch's quantity may (DRF-INV-7), or let staff enter a count below zero, and who sets it? Its likeness to DRF-INV-7 is in the name only.

## Known issues, as questions

- DN-INV-1 **(rests on a link that changed since its verdict)**: how, and at which layer, does each of Zid, WooCommerce and BigCommerce meet it? Not read.
- DN-INV-2: how, and at which layer, does WooCommerce meet it? Not read.
- DN-INV-4: how, and at which layer, does each of WooCommerce and BigCommerce meet it? Not read.
- DN-INV-5: how, and at which layer, does each of Salla, Zid, WooCommerce and BigCommerce meet it? Not read.
- DN-INV-6 **(rests on a link that changed since its verdict)**: how, and at which layer, does Zid meet it? Not read.
- DRF-INV-7: R judged its link to sharrwah-knowledge-map:evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt L6-L3910 --in /components/schemas/ProductItemObject/properties/stocks (evidence) invalid. What should it rest on?
- DN-INV-7: how, and at which layer, does BigCommerce meet it? Not read.
- DN-INV-8: how, and at which layer, does each of Salla, Zid and BigCommerce meet it? Not read.
- DN-INV-9: how, and at which layer, does each of Salla, Zid and BigCommerce meet it? Not read.
- DN-INV-10: how, and at which layer, does BigCommerce meet it? Not read.
- DN-INV-11: how, and at which layer, does Zid meet it? Not read.
- DN-INV-12: how, and at which layer, does each of Zid and BigCommerce meet it? Not read.
- DN-INV-13: how, and at which layer, does each of Zid and BigCommerce meet it? Not read.
- DN-INV-14: how, and at which layer, does each of Salla, Zid and WooCommerce meet it? Not read.
- DN-INV-15: how, and at which layer, does each of Zid and BigCommerce meet it? Not read.
- DN-INV-16: how, and at which layer, does each of Salla, Zid and WooCommerce meet it? Not read.
- DN-INV-17: how, and at which layer, does each of Zid, WooCommerce and BigCommerce meet it? Not read.
- DN-INV-18: how, and at which layer, does each of Salla, Zid and WooCommerce meet it? Not read.
- DN-INV-19: how, and at which layer, does Zid meet it? Not read.
- DN-INV-20: how, and at which layer, does each of Salla, Zid and BigCommerce meet it? Not read.
- DN-INV-21: how, and at which layer, does each of Zid and BigCommerce meet it? Not read.
- DN-INV-22: how, and at which layer, does each of Zid, WooCommerce and BigCommerce meet it? Not read.
- DN-INV-23, A flag of the platform's stock feature, named as allowing negative quantities, false in every capture held.: The source is a feature list with no description, held in five captures (a demo store in two, two merchants' stores, and signed out), and no other held page of the platform describes the flag. The question: does it let an item sell past zero, as the flag of the same name on a branch's quantity may (DRF-INV-7), or let staff enter a count below zero, and who sets it? Its likeness to DRF-INV-7 is in the name only.
