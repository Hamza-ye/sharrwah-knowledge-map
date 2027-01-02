# What to check again where a row proves wrong

This document is generated from the model's tables. A change is made in the tables, never here: the next build writes it again.

New to these pages? [How to read these pages](key.md) explains each id, word and mark.

Of the 215 links it shows, 171 are not yet reviewed.

## The rule

A row is one thing the model says a platform has: a field, a state, a setting. When you find that one may be wrong, work outwards from it:

1. Start at its sources: does each one still say what the row says?
2. Then the row itself: correct it if it is wrong.
3. Then what rests on the row, nearest first: step 1, then step 2.

Where you find something still right, stop there: nothing beyond it on that path needs a look.

Each entry below follows that order:

- In brackets after an id is why that item rests on the row.
- A path, `A > B`, reads: B rests on A.
- The steps end at 2. Where more lies further, the entry counts it, and this command lists it: [`python3 -I method/needs_model.py impact <id> --dir <the folder that holds views/>`](../../../../../method/needs_model.py).
- It says whether [decision-1](../design/decision-1.md) is reached: “How units kept for an order that isn't paid are recorded, and what frees them”.

## The record DR-INV-1

### DR-INV-1, the stock of an item at a place

- First, its sources:
  - Shopify, stated (in a complete list): [`InventoryLevel`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
  - Salla, stated (seen in an instance): [`GET api.salla.dev/admin/v2/inventory $.data[]`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261008T133523Z-sweep-demo-store-en/responses/0601.json)
  - Zid, stated (in a complete list): [`GET /v1/products/ ProductItemObject.stocks`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/8df2a239678b58e04bf6516e701e533296f1a014/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt#L6-L3910)
  - BigCommerce, stated (on a page): [`029-docs.bigcommerce.com Inventory`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/029-docs.bigcommerce.com/raw.txt#L7-L9)
  - WooCommerce: not held
- Step 1, what rests on it directly:
  - Its own 36 rows. Each that serves a need has an entry of its own below:
    - 10 fields:
      - DRF-INV-1, the item whose stock it is
      - DRF-INV-2, the place where the stock is held
      - DRF-INV-3, the quantities held at the place, by name
      - DRF-INV-4, the item's stock quantity
      - DRF-INV-5, whether the item's stock is unlimited
      - DRF-INV-6, the item's stock status, stored, set, or derived from its quantities
      - DRF-INV-7, whether the item can still be ordered once out of stock **(rests on a link judged invalid)**
      - DRF-INV-8, the item's low-stock threshold
      - DRF-INV-9, the stock held for an unpaid order, and when the hold expires
      - DRF-INV-10, whether the item is stocked at the place
    - 3 states:
      - DRS-INV-1, in stock
      - DRS-INV-2, out of stock
      - DRS-INV-3, on backorder
    - 6 events:
      - DRE-INV-1, a stock level is updated
      - DRE-INV-2, an item is connected to a place, or disconnected from it
      - DRE-INV-3, an item's stock falls low
      - DRE-INV-4, an item runs out of stock
      - DRE-INV-5, an item comes back in stock
      - DRE-INV-25, an item's inventory settings at a place change: its safety stock, in-stock flag or warning level
    - 10 settings:
      - DRT-INV-1, whether the store manages stock
      - DRT-INV-2, low-stock notifications and the store's low-stock threshold
      - DRT-INV-3, out-of-stock notifications
      - DRT-INV-4, the store's out-of-stock threshold
      - DRT-INV-5, what buyers see of an out-of-stock item
      - DRT-INV-6, how stock quantities are shown to buyers
      - DRT-INV-7, backorder notifications
      - DRT-INV-8, items excluded from stock synchronisation
      - DRT-INV-9, stock summed across all places, instead of held per place
      - DRT-INV-13, notifying buyers who wait for an item when it is back in stock or runs low
    - 4 rules:
      - DRR-INV-1, Salla: a variant's own stock quantity is updated only where the store does not manage products by branch
      - DRR-INV-2, when stock reaches a threshold the item shows out of stock; Salla: at a branch, and new orders are disabled; WooCommerce: store-wide, with an email, leaving existing in-stock items as they are
      - DRR-INV-3, Salla: the inventory-management feature's config holds allow_negative_quantities: false in two captures; what it governs is not stated
      - DRR-INV-9, BigCommerce: by default, the storefront and its location queries take stock levels from the default location only; an item out of stock there is out of stock on the storefront even with stock at other locations
    - 3 actors:
      - DRA-INV-1, partner: manages or holds the store's stock quantities: Shopify's fulfillment services; BigCommerce's partner solutions, as the source of truth
      - DRA-INV-2, buyer: Salla: an unpaid order reserves stock, and an order created through the store decreases it, logged with user type customer
      - DRA-INV-3, platform: Salla: stock is returned when an unpaid order is cancelled, logged with user type system
  - DN-INV-2 (served by this record): The merchant can know how many units of each thing it sells are at each of the places where it holds stock. Its fit at Shopify names this record: check the fit with it.
  - DRA-EXT-31 (its text names this record): app: reads or writes inventory quantities
  - DRA-STO-58 (its text names this record): staff: manages stock quantities
  - DRF-INV-22 (it points to this record; its text names this record): the stock held at the place
  - DRF-INV-41 (it points to this record; its text names this record): the places the item is stocked at
- Step 2, what rests on those:
  - DN-INV-1 **(rests on a link that changed since its verdict)** (served by DRA-INV-2): The units a buyer has ordered are kept from being sold to anyone else from the moment of the order, paid or not. Its fit at Shopify names DRA-INV-2: check the fit with it.
  - DN-INV-3 (served by DRE-INV-1 and DRF-INV-4): The merchant can know at any moment how many units of an item it has left to sell. Its fit at Shopify names DRE-INV-1 and DRF-INV-4: check the fit with it.
  - DN-INV-4 (served by DRF-INV-3): The merchant can tell the units it can sell from those it holds or expects but can't sell. Its fit at Shopify names DRF-INV-3: check the fit with it.
  - DN-INV-5 (served by DRE-INV-2 and DRF-INV-10): Each of the merchant's places stocks the items the merchant has chosen for it, and no others. Its fit at Shopify names DRE-INV-2 and DRF-INV-10: check the fit with it.
  - DN-INV-6 **(rests on a link that changed since its verdict)** (served by DRE-INV-4, DRE-INV-5, DRF-INV-6, DRS-INV-1 and DRS-INV-2): Buyers can buy an item while the merchant has it, and not once it has run out. Its fit at Shopify names DRE-INV-4, DRE-INV-5 and DRF-INV-6: check the fit with it.
  - DN-INV-7 (served by DRF-INV-7): The merchant can go on taking orders for an item after it has run out. Its fit at Shopify names DRF-INV-7: check the fit with it.
  - DN-INV-8 (served by DRS-INV-3): A buyer is told, before ordering, when an item has run out and will come later. Its fit at Shopify doesn't name DRS-INV-3.
  - DN-INV-9 (served by DRT-INV-7): The merchant learns when an order takes more units of an item than it has. Its fit at Shopify doesn't name DRT-INV-7.
  - DN-INV-10 (served by DRF-INV-5 and DRT-INV-1): The merchant can sell things without counting how many units of them there are. Its fit at Shopify doesn't name DRF-INV-5 and DRT-INV-1.
  - DN-INV-11 (served by DRE-INV-3, DRF-INV-8 and DRT-INV-2): The merchant learns that an item is running low while there is still time to get more. Its fit at Shopify doesn't name DRE-INV-3, DRF-INV-8 and DRT-INV-2.
  - DN-INV-12 (served by DRT-INV-3): The merchant learns when an item has run out. Its fit at Shopify names DRT-INV-3: check the fit with it.
  - DN-INV-13 (served by DRR-INV-2 and DRT-INV-4): The merchant can stop selling an item while a few units are still left. Its fit at Shopify names DRR-INV-2: check the fit with it.
  - DN-INV-14 (served by DRE-INV-25): An item counts as running low, or as having run out, at each of the merchant's places by the limit the merchant has set for that place. Its fit at Shopify doesn't name DRE-INV-25.
  - DN-INV-15 (served by DRA-INV-3 and DRF-INV-9): The merchant can sell again the units kept for an order that isn't paid once its payment is no longer awaited, without staff putting them back. Its fit at Shopify doesn't name DRA-INV-3 and DRF-INV-9.
  - DN-INV-16 (served by DRA-INV-1): An outside party that stores the merchant's goods or keeps its books can keep the store's quantities right. Its fit at Shopify names DRA-INV-1: check the fit with it.
  - DN-INV-17 (served by DRT-INV-8): The merchant can keep chosen items out of the automatic exchange of quantities with its other systems. Its fit at Shopify doesn't name DRT-INV-8.
  - DN-INV-18 (served by DRR-INV-9 and DRT-INV-9): What is offered online counts the stock of the places the merchant wants counted there, and of no others. Its fit at Shopify names DRR-INV-9: check the fit with it.
  - DN-INV-19 (served by DRT-INV-5): Buyers see an item that has run out, or don't, as the merchant chooses. Its fit at Shopify names DRT-INV-5: check the fit with it.
  - DN-INV-20 (served by DRT-INV-6): Buyers see how many units of an item are left, or don't, as the merchant chooses. Its fit at Shopify doesn't name DRT-INV-6.
  - DN-INV-21 (served by DRT-INV-13): Buyers who showed interest in an item are told when it comes back or has nearly run out. Its fit at Shopify names DRT-INV-13: check the fit with it.
  - DN-INV-22 (served by DRR-INV-1): The total the merchant sees for an item always agrees with the quantities at its places. Its fit at Shopify doesn't name DRR-INV-1.
  - DRA-INV-4 (its text names DRA-EXT-31 and DRA-STO-58): staff: Zid: stock is adjusted from the merchant dashboard, its log naming the dashboard as the channel
  - DRF-INV-21 (its text names DRR-INV-2): the safety stock at the place
- The line CX-1 of the [context map](context-map.md) rests on it too: DR-INV-1 > DRF-INV-1 > CX-1
- The line CX-2 of the [context map](context-map.md) rests on it too: DR-INV-1 > DRF-INV-9 > CX-2
- [decision-1](../design/decision-1.md) is reached: DR-INV-1 > decision-1

## The fields of DR-INV-1

### DRF-INV-1, the item whose stock it is

- First, its sources:
  - Shopify, stated (in a complete list): [`InventoryLevel.item`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
  - Salla, stated (seen in an instance): [`GET api.salla.dev/admin/v2/inventory $.data[].variant_id`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261008T133523Z-sweep-demo-store-en/responses/0601.json)
  - Zid, stated (in a complete list): [`GET /v1/products/ ProductVariantObject.stocks`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/8df2a239678b58e04bf6516e701e533296f1a014/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt#L6-L3910)
  - WooCommerce and BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-2 (served by this row): The merchant can know how many units of each thing it sells are at each of the places where it holds stock. Its fit at Shopify names this row: check the fit with it.
- The line CX-1 of the [context map](context-map.md) rests on it too: DRF-INV-1 > CX-1
- [decision-1](../design/decision-1.md) is not reached

### DRF-INV-2, the place where the stock is held

- First, its sources:
  - Shopify, stated (in a complete list): [`InventoryLevel.location`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
  - Salla, stated (in a complete list): [`POST /products/quantities/bulk updateBulkQuantity_request_body.products[].branch`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L71)
  - Zid, stated (in a complete list): [`GET /v1/products/ ProductStockObject.location`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/8df2a239678b58e04bf6516e701e533296f1a014/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt#L6-L3910)
  - WooCommerce and BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-2 (served by this row): The merchant can know how many units of each thing it sells are at each of the places where it holds stock. Its fit at Shopify names this row: check the fit with it.
- [decision-1](../design/decision-1.md) is not reached

### DRF-INV-3, the quantities held at the place, by name

- First, its sources:
  - Shopify, stated (in a complete list): [`InventoryLevel.quantities`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryQuantity.name`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
  - Salla, stated (seen in an instance): [`GET api.salla.dev/admin/v2/inventory $.data[].inventory`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261008T133523Z-sweep-demo-store-en/responses/0601.json)
  - Zid, stated (in a complete list): [`GET /v1/products/ ProductStockObject.available_quantity`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/8df2a239678b58e04bf6516e701e533296f1a014/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt#L6-L3910)
  - WooCommerce and BigCommerce: not held
  - The platforms' meanings `differ`
- Step 1, what rests on it directly:
  - DN-INV-4 (served by this row): The merchant can tell the units it can sell from those it holds or expects but can't sell. Its fit at Shopify names this row: check the fit with it.
  - DRF-INV-6 (its text names this row): the item's stock status, stored, set, or derived from its quantities
- Step 2, what rests on those:
  - DN-INV-6 **(rests on a link that changed since its verdict)** (served by DRF-INV-6): Buyers can buy an item while the merchant has it, and not once it has run out. Its fit at Shopify names DRF-INV-6: check the fit with it.
  - DRS-INV-1 (its text names DRF-INV-6): in stock
  - DRS-INV-2 (its text names DRF-INV-6): out of stock
- Further than step 2: 2 more items, listed by `needs_model.py impact DRF-INV-3`
- [decision-1](../design/decision-1.md) is reached: DRF-INV-3 > decision-1

### DRF-INV-4, the item's stock quantity

- First, its sources:
  - Shopify, stated (in a complete list): [`ProductVariant.inventoryQuantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
  - Salla, stated (in a complete list): [`GET /products/{product} ProductDetails.quantity`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L35); [`GET /products/{product} ProductVariant.stock_quantity`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L35)
  - Zid, stated (in a complete list): [`GET /v1/products/ ProductItemObject.quantity`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/8df2a239678b58e04bf6516e701e533296f1a014/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt#L6-L3910)
  - WooCommerce, stated (in a complete list): [`WC_REST_Product_Variations_Controller::get_item_schema stock_quantity`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-product-variations-controller.php#L736); [`WC_REST_Products_Controller::get_item_schema stock_quantity`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-products-controller.php#L1412)
  - BigCommerce, stated (on a page): [`Inventory Level`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/088-docs.bigcommerce.com/text.txt#L1005)
- Step 1, what rests on it directly:
  - DN-INV-3 (served by this row): The merchant can know at any moment how many units of an item it has left to sell. Its fit at Shopify names this row: check the fit with it.
- [decision-1](../design/decision-1.md) is not reached

### DRF-INV-5, whether the item's stock is unlimited

- First, its sources:
  - Shopify, absent from its complete list: no `unlimited_quantity` in [`InventoryItem`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
  - Salla, stated (in a complete list): [`GET /products/{product} ProductDetails.unlimited_quantity`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L35)
  - Zid, stated (in a complete list): [`GET /v1/products/ ProductItemObject.is_infinite`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/8df2a239678b58e04bf6516e701e533296f1a014/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt#L6-L3910)
  - WooCommerce, absent from its complete list: no `unlimited_quantity` in [`WC_REST_Products_Controller::get_item_schema`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-products-controller.php#L1179)
  - BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-10 (served by this row): The merchant can sell things without counting how many units of them there are. Its fit at Shopify doesn't name this row.
- [decision-1](../design/decision-1.md) is reached: DRF-INV-5 > DN-INV-10 > decision-1

### DRF-INV-6, the item's stock status, stored, set, or derived from its quantities

- First, its sources:
  - Shopify, stated (in a complete list): [`Product.hasOutOfStockVariants`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`ProductVariant.availableForSale`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
  - WooCommerce, stated (in a complete list): [`WC_REST_Product_Variations_Controller::get_item_schema stock_status`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-product-variations-controller.php#L741); [`WC_REST_Products_Controller::get_item_schema stock_status`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-products-controller.php#L1417)
  - BigCommerce, stated (on a page): [`is_in_stock`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L70)
  - Salla and Zid: not held
  - The platforms' meanings `differ`
- Step 1, what rests on it directly:
  - DN-INV-6 **(rests on a link that changed since its verdict)** (served by this row): Buyers can buy an item while the merchant has it, and not once it has run out. Its fit at Shopify names this row: check the fit with it.
  - DRS-INV-1 (its text names this row): in stock
  - DRS-INV-2 (its text names this row): out of stock
- Step 2, what rests on those:
  - DRE-INV-4 (it reports a move into or out of DRS-INV-1 and DRS-INV-2): an item runs out of stock
  - DRE-INV-5 (it reports a move into or out of DRS-INV-1 and DRS-INV-2): an item comes back in stock
- [decision-1](../design/decision-1.md) is not reached

### DRF-INV-7, whether the item can still be ordered once out of stock **(rests on a link judged invalid)**

- First, its sources:
  - Shopify, stated (in a complete list): [`ProductVariant.inventoryPolicy`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`ProductVariantInventoryPolicy.DENY`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`ProductVariantInventoryPolicy.CONTINUE`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
  - Salla, stated (seen in an instance): [`GET api.salla.dev/admin/v2/products/{id} $.data.branches_quantities[].allow_negative`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261203T073814Z-journey-menus-demo-en/responses/0175.json); [`GET api.salla.dev/admin/v2/products/{id}/variants $.data[].branches_quantities[].allow_negative`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261203T082959Z-journey-menus-custom-demo-en/responses/0623.json)
  - Zid, absent from its complete list: no `allow_negative` in [`GET /v1/products/ ProductItemObject.stocks`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/8df2a239678b58e04bf6516e701e533296f1a014/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt#L6-L3910) **(this link was judged invalid)**
  - WooCommerce, stated (in a complete list): [`WC_REST_Product_Variations_Controller::get_item_schema backorders`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-product-variations-controller.php#L748-L752); [`WC_REST_Products_Controller::get_item_schema backorders`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-products-controller.php#L1424-L1428); [`wc_get_product_backorder_options no`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-product-functions.php#L1420); [`wc_get_product_backorder_options notify`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-product-functions.php#L1421); [`wc_get_product_backorder_options yes`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-product-functions.php#L1422)
  - BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-7 (served by this row): The merchant can go on taking orders for an item after it has run out. Its fit at Shopify names this row: check the fit with it.
  - DRF-INV-6 (its text names this row): the item's stock status, stored, set, or derived from its quantities
- Step 2, what rests on those:
  - DN-INV-6 **(rests on a link that changed since its verdict)** (served by DRF-INV-6): Buyers can buy an item while the merchant has it, and not once it has run out. Its fit at Shopify names DRF-INV-6: check the fit with it.
  - DRS-INV-1 (its text names DRF-INV-6): in stock
  - DRS-INV-2 (its text names DRF-INV-6): out of stock
- Further than step 2: 2 more items, listed by `needs_model.py impact DRF-INV-7`
- [decision-1](../design/decision-1.md) is reached: DRF-INV-7 > DN-INV-7 > decision-1

### DRF-INV-8, the item's low-stock threshold

- First, its sources:
  - Shopify, stated (on a page); an extension it names: [`contains the automatically calculated reorder point (ROP) for each product variant`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/sell-in-person/shopify-pos/inventory-management/stocky/inventory-management/low-stock.md?plain=1#L17)
  - Salla, stated (in a complete list): [`GET /products/{product} ProductVariant.notify_low`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L35)
  - WooCommerce, stated (in a complete list): [`WC_REST_Product_Variations_Controller::get_item_schema low_stock_amount`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-product-variations-controller.php#L767); [`WC_REST_Products_Controller::get_item_schema low_stock_amount`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/rest-api/Controllers/Version3/class-wc-rest-products-controller.php#L1443)
  - BigCommerce, stated (on a page): [`warning level`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L70)
  - Zid: not held
  - The platforms' meanings `differ`
- Step 1, what rests on it directly:
  - DN-INV-11 (served by this row): The merchant learns that an item is running low while there is still time to get more. Its fit at Shopify doesn't name this row.
- [decision-1](../design/decision-1.md) is not reached

### DRF-INV-9, the stock held for an unpaid order, and when the hold expires

- First, its sources:
  - WooCommerce, stated (in a complete list): [`WC_Install::get_schema wc_reserved_stock.order_id`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/class-wc-install.php#L2065); [`WC_Install::get_schema wc_reserved_stock.stock_quantity`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/class-wc-install.php#L2067); [`WC_Install::get_schema wc_reserved_stock.expires`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/class-wc-install.php#L2069)
  - Shopify, Salla, Zid and BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-15 (served by this row): The merchant can sell again the units kept for an order that isn't paid once its payment is no longer awaited, without staff putting them back. Its fit at Shopify doesn't name this row.
- The line CX-1 of the [context map](context-map.md) rests on it too: DRF-INV-9 > CX-1
- The line CX-2 of the [context map](context-map.md) rests on it too: DRF-INV-9 > CX-2
- [decision-1](../design/decision-1.md) is reached: DRF-INV-9 > decision-1

### DRF-INV-10, whether the item is stocked at the place

- First, its sources:
  - Shopify, stated (in a complete list): [`InventoryLevel.canDeactivate`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.deactivationAlert`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`InventoryLevel.isActive`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
  - Salla, Zid, WooCommerce and BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-5 (served by this row): Each of the merchant's places stocks the items the merchant has chosen for it, and no others. Its fit at Shopify names this row: check the fit with it.
- [decision-1](../design/decision-1.md) is not reached

## The states of DR-INV-1

### DRS-INV-1, in stock

- In full: in stock (Shopify holds no such value: a variant becoming in stock is a topic, DRE-INV-5; its availability is DRF-INV-6)
- First, its sources:
  - WooCommerce, stated (in a complete list): [`wc_get_product_stock_status_options ProductStockStatus::IN_STOCK`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-product-functions.php#L1405)
  - Shopify, Salla, Zid and BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-6 **(rests on a link that changed since its verdict)** (served by this row): Buyers can buy an item while the merchant has it, and not once it has run out. Its fit at Shopify doesn't name this row.
  - DRE-INV-4 (it reports a move into or out of this row): an item runs out of stock
  - DRE-INV-5 (it reports a move into or out of this row): an item comes back in stock
  - DRF-INV-6 (its text names this row): the item's stock status, stored, set, or derived from its quantities
- Step 2, what rests on those:
  - DRS-INV-2 (its text names DRE-INV-4 and DRF-INV-6): out of stock
- [decision-1](../design/decision-1.md) is not reached

### DRS-INV-2, out of stock

- In full: out of stock (Salla holds it as a product status the merchant sets: DRS-CAT-6; Shopify holds no such value, and its help derives it from tracking and the inventory level: DRF-INV-6, DRE-INV-4)
- First, its sources:
  - WooCommerce, stated (in a complete list): [`wc_get_product_stock_status_options ProductStockStatus::OUT_OF_STOCK`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-product-functions.php#L1406)
  - Shopify, Salla, Zid and BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-6 **(rests on a link that changed since its verdict)** (served by this row): Buyers can buy an item while the merchant has it, and not once it has run out. Its fit at Shopify doesn't name this row.
  - DRE-INV-4 (it reports a move into or out of this row): an item runs out of stock
  - DRE-INV-5 (it reports a move into or out of this row): an item comes back in stock
  - DRF-INV-6 (its text names this row): the item's stock status, stored, set, or derived from its quantities
- Step 2, what rests on those:
  - DRS-INV-1 (its text names DRE-INV-5 and DRF-INV-6): in stock
- [decision-1](../design/decision-1.md) is not reached

### DRS-INV-3, on backorder

- First, its sources:
  - WooCommerce, stated (in a complete list): [`wc_get_product_stock_status_options ProductStockStatus::ON_BACKORDER`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/wc-product-functions.php#L1407)
  - Shopify, Salla, Zid and BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-8 (served by this row): A buyer is told, before ordering, when an item has run out and will come later. Its fit at Shopify doesn't name this row.
  - DRF-INV-6 (its text names this row): the item's stock status, stored, set, or derived from its quantities
- Step 2, what rests on those:
  - DN-INV-6 **(rests on a link that changed since its verdict)** (served by DRF-INV-6): Buyers can buy an item while the merchant has it, and not once it has run out. Its fit at Shopify names DRF-INV-6: check the fit with it.
  - DRS-INV-1 (its text names DRF-INV-6): in stock
  - DRS-INV-2 (its text names DRF-INV-6): out of stock
- Further than step 2: 2 more items, listed by `needs_model.py impact DRS-INV-3`
- [decision-1](../design/decision-1.md) is not reached

## The events of DR-INV-1

### DRE-INV-1, a stock level is updated

- First, its sources:
  - Shopify, stated (in a complete list): [`WebhookSubscriptionTopic.INVENTORY_LEVELS_UPDATE`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
  - Salla, stated (in a complete list): [`demo@en product.quantity.updated`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-webhook-events/demo@en/items.jsonl#L31)
  - Zid, absent from its complete list: no `stock` in [`Merchant Events`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/070-docs.zid.sa/raw.txt#L18-L62)
  - BigCommerce, stated (on a page): [`store/channel/*/inventory/product/stock_changed`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L67); [`Fires when a product or variant stock level changes at a location.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L67)
  - WooCommerce: not held
  - Delivery terms: Shopify: requires the read_inventory scope (the topic's description); BigCommerce: fired at a location, a merchant's manual adjustment in the control panel or API among its causes
- Step 1, what rests on it directly:
  - DN-INV-3 (served by this row): The merchant can know at any moment how many units of an item it has left to sell. Its fit at Shopify names this row: check the fit with it.
- [decision-1](../design/decision-1.md) is not reached

### DRE-INV-2, an item is connected to a place, or disconnected from it

- First, its sources:
  - Shopify, stated (in a complete list): [`WebhookSubscriptionTopic.INVENTORY_LEVELS_CONNECT`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl); [`WebhookSubscriptionTopic.INVENTORY_LEVELS_DISCONNECT`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
  - Salla, Zid, WooCommerce and BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-5 (served by this row): Each of the merchant's places stocks the items the merchant has chosen for it, and no others. Its fit at Shopify names this row: check the fit with it.
- [decision-1](../design/decision-1.md) is not reached

### DRE-INV-3, an item's stock falls low

- First, its sources:
  - Shopify, absent from its complete list: no `LOW_STOCK` in [`WebhookSubscriptionTopic`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl)
  - Salla, stated (in a complete list): [`partner@en product.quantity.low`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/portal-webhook-events/partner@en/items.jsonl#L27)
  - Zid, absent from its complete list: no `stock` in [`Merchant Events`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/070-docs.zid.sa/raw.txt#L18-L62)
  - BigCommerce, stated (on a page): [`store/channel/*/inventory/product/low_stock_reached`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L68); [`Fires when a product or variant stock level is lower or equal to the low-stock value at a location.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L68); [`Stock levels must change through an order.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L68)
  - WooCommerce: not held
  - The platforms' meanings `differ`
  - Delivery terms: BigCommerce: at a location, and only where stock levels change through an order (the topic's description)
- Step 1, what rests on it directly:
  - DN-INV-11 (served by this row): The merchant learns that an item is running low while there is still time to get more. Its fit at Shopify doesn't name this row.
- [decision-1](../design/decision-1.md) is not reached

### DRE-INV-4, an item runs out of stock

- First, its sources:
  - Shopify, stated (in a complete list): [`WebhookSubscriptionTopic.VARIANTS_OUT_OF_STOCK`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
  - Salla, absent from its complete list: no `out_of_stock` in [`demo@en product.quantity.low`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-webhook-events/demo@en/items.jsonl#L35); [`webhooks product.quantity.low`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-event-lists/webhooks/items.jsonl#L22); [`partner@en product.quantity.low`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/portal-webhook-events/partner@en/items.jsonl#L27)
  - Zid, absent from its complete list: no `stock` in [`Merchant Events`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/070-docs.zid.sa/raw.txt#L18-L62)
  - BigCommerce, stated (on a page): [`store/channel/*/inventory/product/out_of_stock_reached`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L69); [`Fires when a product or variant stock level is zero at a location.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L69); [`Stock levels must change through an order.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L69)
  - WooCommerce: not held
  - The platforms' meanings `differ`
  - Delivery terms: Shopify: online channels receive it only when the variant becomes out of stock online (the topic's description); BigCommerce: at a location, and only where stock levels change through an order (the topic's description)
- Step 1, what rests on it directly:
  - DN-INV-6 **(rests on a link that changed since its verdict)** (served by this row): Buyers can buy an item while the merchant has it, and not once it has run out. Its fit at Shopify names this row: check the fit with it.
  - DRS-INV-2 (its text names this row): out of stock
- Step 2, what rests on those:
  - DRE-INV-5 (it reports a move into or out of DRS-INV-2): an item comes back in stock
  - DRF-INV-6 (its text names DRS-INV-2): the item's stock status, stored, set, or derived from its quantities
- Further than step 2: 1 more item, listed by `needs_model.py impact DRE-INV-4`
- [decision-1](../design/decision-1.md) is not reached

### DRE-INV-5, an item comes back in stock

- First, its sources:
  - Shopify, stated (in a complete list): [`WebhookSubscriptionTopic.VARIANTS_IN_STOCK`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
  - Salla, stated (in a complete list): [`webhooks product.available`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-event-lists/webhooks/items.jsonl#L21); [`partner@en product.available`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/portal-webhook-events/partner@en/items.jsonl#L26)
  - Zid, WooCommerce and BigCommerce: not held
  - The platforms' meanings `conflict`
  - Delivery terms: Shopify: online channels receive it only when the variant becomes in stock online (the topic's description)
- Step 1, what rests on it directly:
  - DN-INV-6 **(rests on a link that changed since its verdict)** (served by this row): Buyers can buy an item while the merchant has it, and not once it has run out. Its fit at Shopify names this row: check the fit with it.
  - DRS-INV-1 (its text names this row): in stock
- Step 2, what rests on those:
  - DRE-INV-4 (it reports a move into or out of DRS-INV-1): an item runs out of stock
  - DRF-INV-6 (its text names DRS-INV-1): the item's stock status, stored, set, or derived from its quantities
- Further than step 2: 1 more item, listed by `needs_model.py impact DRE-INV-5`
- [decision-1](../design/decision-1.md) is not reached

### DRE-INV-25, an item's inventory settings at a place change: its safety stock, in-stock flag or warning level

- First, its sources:
  - Zid, absent from its complete list: no `stock` in [`Merchant Events`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/d357efa720980729e3b5a08b75df82227e4fb80d/evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/070-docs.zid.sa/raw.txt#L18-L62)
  - BigCommerce, stated (on a page): [`store/channel/*/inventory/product/settings_changed`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L70); [`Fires when a product's safety stock, 'is_in_stock' flag, or warning level changes at a location.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L70)
  - Shopify, Salla and WooCommerce: not held
  - Delivery terms: BigCommerce: a product's or variant's inventory settings apply to all storefront channels, and a change triggers one event (the topic's description)
- Step 1, what rests on it directly:
  - DN-INV-14 (served by this row): An item counts as running low, or as having run out, at each of the merchant's places by the limit the merchant has set for that place. Its fit at Shopify doesn't name this row.
  - DRF-INV-6 (its text names this row): the item's stock status, stored, set, or derived from its quantities
  - DRF-INV-8 (its text names this row): the item's low-stock threshold
- Step 2, what rests on those:
  - DN-INV-6 **(rests on a link that changed since its verdict)** (served by DRF-INV-6): Buyers can buy an item while the merchant has it, and not once it has run out. Its fit at Shopify names DRF-INV-6: check the fit with it.
  - DN-INV-11 (served by DRF-INV-8): The merchant learns that an item is running low while there is still time to get more. Its fit at Shopify doesn't name DRF-INV-8.
  - DRS-INV-1 (its text names DRF-INV-6): in stock
  - DRS-INV-2 (its text names DRF-INV-6): out of stock
- Further than step 2: 2 more items, listed by `needs_model.py impact DRE-INV-25`
- [decision-1](../design/decision-1.md) is not reached

## The settings of DR-INV-1

### DRT-INV-1, whether the store manages stock

- First, its sources:
  - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_manage_stock`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L253-L259)
  - Shopify, Salla, Zid and BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-10 (served by this row): The merchant can sell things without counting how many units of them there are. Its fit at Shopify doesn't name this row.
- [decision-1](../design/decision-1.md) is reached: DRT-INV-1 > DN-INV-10 > decision-1

### DRT-INV-2, low-stock notifications and the store's low-stock threshold

- First, its sources:
  - Shopify, stated (on a page); an extension it names: [`You can opt to receive a daily email notification containing a list of product variants that have low stock.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/sell-in-person/shopify-pos/inventory-management/stocky/inventory-management/low-stock.md?plain=1#L24)
  - Salla, stated (on a page): [`Low stock notification`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-translations/en/settings.json); [`Set up notifications for low stock levels`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-translations/en/settings.json)
  - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_notify_low_stock`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L276-L285); [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_notify_low_stock_amount`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L319-L333)
  - Zid and BigCommerce: not held
  - The platforms' meanings `differ`
- Step 1, what rests on it directly:
  - DN-INV-11 (served by this row): The merchant learns that an item is running low while there is still time to get more. Its fit at Shopify doesn't name this row.
- [decision-1](../design/decision-1.md) is not reached

### DRT-INV-3, out-of-stock notifications

- First, its sources:
  - Shopify, stated (on a page); an extension it names: [`trigger starts a workflow when the inventory for a product variant decreases from 1 or more to 0 or less`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/triggers/variant-out-of-stock.md?plain=1#L3)
  - Salla, stated (on a page): [`Get notified when a product runs out of stock.`](https://github.com/Hamza-ye/observed-sa/blob/b0bd0b16355f5a7de0358db4895f3e77c2e1fc96/structures/salla/dashboard-translations/en/settings.json)
  - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_notify_no_stock`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L287-L295)
  - Zid and BigCommerce: not held
  - The platforms' meanings `differ`
- Step 1, what rests on it directly:
  - DN-INV-12 (served by this row): The merchant learns when an item has run out. Its fit at Shopify names this row: check the fit with it.
- [decision-1](../design/decision-1.md) is not reached

### DRT-INV-4, the store's out-of-stock threshold

- First, its sources:
  - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_notify_no_stock_amount`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L335-L348)
  - Shopify, Salla, Zid and BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-13 (served by this row): The merchant can stop selling an item while a few units are still left. Its fit at Shopify doesn't name this row.
- [decision-1](../design/decision-1.md) is not reached

### DRT-INV-5, what buyers see of an out-of-stock item

- First, its sources:
  - Shopify, stated (on a page); elsewhere in its model: [`When you hide out of stock products, they're removed from your collections and won't be displayed to your customers.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/hide-out-of-stock.md?plain=1#L11)
  - Salla, stated (in a complete list): [`GET /settings/fields/{slug} slugSettings_response_body{anyOf:6}.show_out_products`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L190)
  - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_hide_out_of_stock_items`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L350-L356)
  - BigCommerce, stated (in a complete list): [`What shoppers will see when a product is out of stock`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/bigcommerce/structures/settings-list/items.jsonl#L19)
  - Zid: not held
  - The platforms' meanings `differ`
- Step 1, what rests on it directly:
  - DN-INV-19 (served by this row): Buyers see an item that has run out, or don't, as the merchant chooses. Its fit at Shopify names this row: check the fit with it.
- [decision-1](../design/decision-1.md) is not reached

### DRT-INV-6, how stock quantities are shown to buyers

- First, its sources:
  - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_stock_format`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L358-L372)
  - Shopify, Salla, Zid and BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-20 (served by this row): Buyers see how many units of an item are left, or don't, as the merchant chooses. Its fit at Shopify doesn't name this row.
- [decision-1](../design/decision-1.md) is not reached

### DRT-INV-7, backorder notifications

- First, its sources:
  - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_notify_backorder`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L297-L305)
  - Shopify, Salla, Zid and BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-9 (served by this row): The merchant learns when an order takes more units of an item than it has. Its fit at Shopify doesn't name this row.
- [decision-1](../design/decision-1.md) is not reached

### DRT-INV-8, items excluded from stock synchronisation

- First, its sources:
  - Salla, stated (on a page): [`Exclude products from inventory sync`](https://github.com/Hamza-ye/observed-sa/blob/b0bd0b16355f5a7de0358db4895f3e77c2e1fc96/structures/salla/dashboard-translations/en/settings.json)
  - Shopify, Zid, WooCommerce and BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-17 (served by this row): The merchant can keep chosen items out of the automatic exchange of quantities with its other systems. Its fit at Shopify doesn't name this row.
- [decision-1](../design/decision-1.md) is not reached

### DRT-INV-9, stock summed across all places, instead of held per place

- First, its sources:
  - BigCommerce, stated (on a page): [`your store can instead use Aggregated stock`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/066-docs.bigcommerce.com/text.txt#L14)
  - Shopify, Salla, Zid and WooCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-18 (served by this row): What is offered online counts the stock of the places the merchant wants counted there, and of no others. Its fit at Shopify doesn't name this row.
  - DRR-INV-9 (its text names this row): BigCommerce: by default, the storefront and its location queries take stock levels from the default location only; an item out of stock there is out of stock on the storefront even with stock at other locations
- [decision-1](../design/decision-1.md) is not reached

### DRT-INV-13, notifying buyers who wait for an item when it is back in stock or runs low

- First, its sources:
  - Shopify, stated (seen in an instance); an extension it names: [`Send a transactional email to customers who requested a restock alert.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl)
  - Salla, stated (on a page): [`Notify customers who added products to their wishlist when they become available again.`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-translations/en/settings.json); [`Notify customers who added products to their wishlist when stock drops below your configured threshold.`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/dashboard-translations/en/settings.json)
  - WooCommerce, stated (seen in an instance): [`20261029T023745Z-db-after-country-change woocommerce_customer_stock_notifications_allow_signups`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/woocommerce/raw/runs/20261029T023745Z-db-after-country-change/options.tsv?plain=1#L395); [`20261029T023745Z-db-after-country-change woocommerce_feature_customer_stock_notifications_enabled`](https://github.com/Hamza-ye/other-product-class/blob/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4/woocommerce/raw/runs/20261029T023745Z-db-after-country-change/options.tsv?plain=1#L447)
  - Zid and BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-21 (served by this row): Buyers who showed interest in an item are told when it comes back or has nearly run out. Its fit at Shopify names this row: check the fit with it.
- [decision-1](../design/decision-1.md) is not reached

## The rules of DR-INV-1

### DRR-INV-1, Salla: a variant's own stock quantity is updated only where the store does not manage products by …

- In full: Salla: a variant's own stock quantity is updated only where the store does not manage products by branch
- First, its sources:
  - Salla, stated (in a complete list): [`PUT /products/quantities/variant/{variant} ProductVariant.stock_quantity`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L78)
  - Shopify, Zid, WooCommerce and BigCommerce: not held
- Step 1, what rests on it directly:
  - DN-INV-22 (served by this row): The total the merchant sees for an item always agrees with the quantities at its places. Its fit at Shopify doesn't name this row.
  - DRF-INV-4 (its text names this row): the item's stock quantity
- Step 2, what rests on those:
  - DN-INV-3 (served by DRF-INV-4): The merchant can know at any moment how many units of an item it has left to sell. Its fit at Shopify names DRF-INV-4: check the fit with it.
- [decision-1](../design/decision-1.md) is reached: DRR-INV-1 > DN-INV-22 > decision-1

### DRR-INV-2, when stock reaches a threshold the item shows out of stock; Salla: at a branch, and new orders are …

- In full: when stock reaches a threshold the item shows out of stock; Salla: at a branch, and new orders are disabled; WooCommerce: store-wide, with an email, leaving existing in-stock items as they are
- First, its sources:
  - Shopify, stated (on a page): [`An item is out of stock when inventory is tracked and the inventory level is at zero or below.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/selling-when-out-of-stock.md?plain=1#L3)
  - Salla, stated (in a complete list): [`GET /branches Branch.safety_stock`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L133)
  - WooCommerce, stated (on a page): [`WC_Settings_Products::get_settings_for_inventory_section woocommerce_notify_no_stock_amount`](https://github.com/woocommerce/woocommerce/blob/11.2.1/plugins/woocommerce/includes/admin/settings/class-wc-settings-products.php#L337-L338)
  - Zid and BigCommerce: not held
  - The platforms' meanings `differ`
- Step 1, what rests on it directly:
  - DN-INV-13 (served by this row): The merchant can stop selling an item while a few units are still left. Its fit at Shopify names this row: check the fit with it.
  - DRF-INV-21 (its text names this row): the safety stock at the place
- [decision-1](../design/decision-1.md) is not reached

### DRR-INV-9, BigCommerce: by default, the storefront and its location queries take stock levels from the default …

- In full: BigCommerce: by default, the storefront and its location queries take stock levels from the default location only; an item out of stock there is out of stock on the storefront even with stock at other locations (stock summed across locations is DRT-INV-9, by request)
- First, its sources:
  - Shopify, stated (on a page): [`their inventory is still counted in your total inventory, but not in your online quantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/multi-managed-inventory.md?plain=1#L35)
  - BigCommerce, stated (on a page): [`By default, Stencil's native storefront and locations queries support stock levels from only the *default* location.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/066-docs.bigcommerce.com/text.txt#L12)
  - Salla, Zid and WooCommerce: not held
  - The platforms' meanings `differ`
- Step 1, what rests on it directly:
  - DN-INV-18 (served by this row): What is offered online counts the stock of the places the merchant wants counted there, and of no others. Its fit at Shopify names this row: check the fit with it.
- [decision-1](../design/decision-1.md) is not reached

## The actors of DR-INV-1

### DRA-INV-1, partner: manages or holds the store's stock quantities: Shopify's fulfillment services; …

- In full: partner: manages or holds the store's stock quantities: Shopify's fulfillment services; BigCommerce's partner solutions, as the source of truth
- First, its sources:
  - Shopify, stated (in a complete list): [`InventoryQuantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl); [`FulfillmentService.inventoryManagement`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
  - BigCommerce, stated (on a page): [`These partner solutions then serve as the source of truth for your data.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0426Z-q1-bigcommerce-sources-2/items/014-docs.bigcommerce.com/text.txt#L18)
  - Salla, Zid and WooCommerce: not held
  - The platforms' meanings `differ`
- Step 1, what rests on it directly:
  - DN-INV-16 (served by this row): An outside party that stores the merchant's goods or keeps its books can keep the store's quantities right. Its fit at Shopify names this row: check the fit with it.
- [decision-1](../design/decision-1.md) is not reached

### DRA-INV-2, buyer: Salla: an unpaid order reserves stock, and an order created through the store decreases it, …

- In full: buyer: Salla: an unpaid order reserves stock, and an order created through the store decreases it, logged with user type customer
- First, its sources:
  - Shopify, stated (on a page): [`inventory refers to the number of units that are set aside and can't be sold, such as units in an unfulfilled order, reserved in a draft order, or in a transfe…`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/fundamentals/inventory-states.md?plain=1#L76)
  - Salla, stated (seen in an instance): [`GET api.salla.dev/admin/v2/products/quantities/audit $.data[].reason`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json); [`GET api.salla.dev/admin/v2/products/quantities/audit $.data[].user.type`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json); [`GET api.salla.dev/admin/v2/products/quantities/audit $.data[].reason`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json)
  - Zid, WooCommerce and BigCommerce: not held
  - The platforms' meanings `differ`
- Step 1, what rests on it directly:
  - DN-INV-1 **(rests on a link that changed since its verdict)** (served by this row): The units a buyer has ordered are kept from being sold to anyone else from the moment of the order, paid or not. Its fit at Shopify names this row: check the fit with it.
- [decision-1](../design/decision-1.md) is reached: DRA-INV-2 > decision-1

### DRA-INV-3, platform: Salla: stock is returned when an unpaid order is cancelled, logged with user type system

- First, its sources:
  - Shopify, stated (on a page): [`When a third-party app deletes a reservation or a draft order expires, the inventory returns to <b>Available</b>.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/adjusting-inventory/adjustment-history.md?plain=1#L198)
  - Salla, stated (seen in an instance): [`GET api.salla.dev/admin/v2/products/quantities/audit $.data[].reason`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json); [`GET api.salla.dev/admin/v2/products/quantities/audit $.data[].user.type`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/raw/runs/20261012T010906Z-sweep-real-merchant-full-en/responses/7938.json)
  - Zid, WooCommerce and BigCommerce: not held
  - The platforms' meanings `differ`
- Step 1, what rests on it directly:
  - DN-INV-15 (served by this row): The merchant can sell again the units kept for an order that isn't paid once its payment is no longer awaited, without staff putting them back. Its fit at Shopify doesn't name this row.
- [decision-1](../design/decision-1.md) is reached: DRA-INV-3 > decision-1

## The rows of DR-INV-1 with no entry here

They serve no need: [requirements.md](requirements.md) says why.

- DRR-INV-3, Salla: the inventory-management feature's config holds allow_negative_quantities: false in two captures; what it governs is not stated

## Known issues, as questions

- DRF-INV-7: R judged its link to sharrwah-knowledge-map:evidence/product-class/runs/20261012T045101Z-q1-zid-sources/items/056-docs.zid.sa/raw.txt L6-L3910 --in /components/schemas/ProductItemObject/properties/stocks (evidence) invalid. What should it rest on?
