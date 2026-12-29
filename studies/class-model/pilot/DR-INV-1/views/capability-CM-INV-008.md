# Keep units for an order that is not paid, and free them when its payment is no longer awaited

This document is generated from the model's tables. A change is made in the tables, never here: the next build writes it again.

Of the 39 links it shows, 30 are not yet reviewed.

## Its place in the map

- CM-INV-008, Stock held for unpaid orders (WooCommerce Hold stock)
- Its parent: CM-INV-001, Inventory tracking: stock quantities (Shopify Inventory; Salla Inventory, Product Quantity / إدارة المخزون)

## People

- DRA-INV-3, platform: Salla: stock is returned when an unpaid order is cancelled, logged with user type system

## Processes

Known issue: the rows under its needs hold no state and no event. The other records that serve it: DR-ORD-1, the order.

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

### DN-INV-15

- The merchant can sell again the units kept for an order that isn't paid once its payment is no longer awaited, without staff putting them back.
- Shopify: configuration, full; its sources: [`An order's financial status for display in the Shopify admin.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-step-environment/capture-plus@order-created/items.jsonl); [`cancels it if nobody has confirmed it with the customer, freeing the stock instead of holding it indefinitely.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/flow-templates/capture-plus@all/items.jsonl); [`restocking items`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/fulfillment/managing-orders/payments/pending-payments.md?plain=1#L9-L15); [`When checked, items from the order are returned to the store's inventory.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/actions/cancel-order.md?plain=1#L37-L38); [`Order created`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/actions/cancel-order.md?plain=1#L50-L54); [`After a wait period is over, data related to the workflow is refreshed.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/shopify-flow/reference/actions/wait.md?plain=1#L22)
- Status: fitted
- Salla: core, full, by DRA-INV-3 (its rows were joined by role alone)
- Zid: not read
- WooCommerce: core, partial, by DRF-INV-9, DRT-ORD-11
- BigCommerce: not read

## The needs of the same record under other capabilities

- DN-INV-1: The units a buyer has ordered are kept from being sold to anyone else from the moment of the order, paid or not. (CM-INV-001; fitted)
- DN-INV-2: The merchant can know how many units of each thing it sells are at each of the places where it holds stock. (CM-INV-001; fitted)
- DN-INV-3: The merchant can know at any moment how many units of an item it has left to sell. (CM-INV-001; fitted)
- DN-INV-4: The merchant can tell the units it can sell from those it holds or expects but can't sell. (CM-INV-001; fitted)
- DN-INV-5: Each of the merchant's places stocks the items the merchant has chosen for it, and no others. (CM-INV-001; fitted)
- DN-INV-6: Buyers can buy an item while the merchant has it, and not once it has run out. (CM-INV-001; fitted)
- DN-INV-7: The merchant can go on taking orders for an item after it has run out. (CM-INV-001; fitted)
- DN-INV-8: A buyer is told, before ordering, when an item has run out and will come later. (CM-INV-001; fitted)
- DN-INV-9: The merchant learns when an order takes more units of an item than it has. (CM-NTF-001; fitted)
- DN-INV-10: The merchant can sell things without counting how many units of them there are. (CM-INV-001; fitted)
- DN-INV-11: The merchant learns that an item is running low while there is still time to get more. (CM-INV-004; fitted)
- DN-INV-12: The merchant learns when an item has run out. (CM-NTF-001; fitted)
- DN-INV-13: The merchant can stop selling an item while a few units are still left. (CM-INV-001; fitted)
- DN-INV-14: An item counts as running low, or as having run out, at each of the merchant's places by the limit the merchant has set for that place. (CM-INV-001; fitted)
- DN-INV-16: An outside party that stores the merchant's goods or keeps its books can keep the store's quantities right. (CM-INV-001; fitted)
- DN-INV-17: The merchant can keep chosen items out of the automatic exchange of quantities with its other systems. (CM-INV-001; fitted in part)
- DN-INV-18: What is offered online counts the stock of the places the merchant wants counted there, and of no others. (CM-INV-001; fitted)
- DN-INV-19: Buyers see an item that has run out, or don't, as the merchant chooses. (CM-INV-001; fitted)
- DN-INV-20: Buyers see how many units of an item are left, or don't, as the merchant chooses. (CM-INV-001; fitted)
- DN-INV-21: Buyers who showed interest in an item are told when it comes back or has nearly run out. (CM-NTF-001; fitted)
- DN-INV-22: The total the merchant sees for an item always agrees with the quantities at its places. (CM-INV-001; fitted)

## The other records that serve it, not restated yet

- DR-ORD-1, the order

## Known issues, as questions

- Processes: the rows under its needs hold no state and no event. Does the model hold any for it, or is this a hole in it?
- DN-INV-15: how, and at which layer, does each of Zid and BigCommerce meet it? Not read.
- DRA-INV-3, platform: Salla: stock is returned when an unpaid order is cancelled, logged with user type system: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
