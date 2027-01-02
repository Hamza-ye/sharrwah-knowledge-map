# The terms

This document is generated from the model's tables. A change is made in the tables, never here: the next build writes it again.

New to these pages? [How to read these pages](key.md) explains each id, word and mark.

Of the 103 links it shows, 81 are not yet reviewed.

## buyer (DT-15)

- Context: CTX-1, Stock
- Definition: Whoever buys from the store, or comes to it to buy: ours. The nearest record holds "Information about a customer of the shop"; one who has not bought or signed in may have none, a reading (DRF-ORD-34: at Shopify, a guest's order may have no customer).
- Shopify calls it: customer
- Salla calls it: customer
- Zid calls it: customer
- WooCommerce calls it: customer
- BigCommerce calls it: shopper, or customer
- Source: [`shopify Customer`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl)
- Used by: DN-INV-1 **(rests on a link that changed since its verdict)**, DN-INV-6 **(rests on a link that changed since its verdict)**, DN-INV-8, DN-INV-19, DN-INV-20, DN-INV-21

## item (DT-1)

- Context: CTX-1, Stock
- Definition: What the store sells and can keep stock of by itself: a product, or one of its variants. "All product variants whose inventories are tracked by variant are inventory items." The same source has a product without variants stand for itself. That the word also covers what is sold and not counted is ours.
- Shopify calls it: inventory item
- Salla calls it: product, or product variant
- Zid calls it: product, or product variant
- WooCommerce calls it: product, or variation
- BigCommerce calls it: inventory item
- Source: [`bigcommerce 029-docs.bigcommerce.com Inventory > Items`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/029-docs.bigcommerce.com/raw.txt#L17-L19)
- Used by: DN-INV-3, DN-INV-5, DN-INV-6 **(rests on a link that changed since its verdict)**, DN-INV-7, DN-INV-8, DN-INV-9, DN-INV-11, DN-INV-12, DN-INV-13, DN-INV-14, DN-INV-17, DN-INV-19, DN-INV-20, DN-INV-21, DN-INV-22

## limit (DT-11)

- Context: CTX-1, Stock
- Definition: The number of units at which an item starts to count as low, or as run out. "The inventory threshold or buffer limit set for the product at this branch." This source names it safety stock, a name others give to units kept back and not to a limit (DRF-INV-21).
- Salla calls it: safety stock
- WooCommerce calls it: threshold
- BigCommerce calls it: low-stock value, or warning level
- Source: [`salla GET /branches Branch.safety_stock`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/docs-operations/md-openapi/items.jsonl#L133)
- Used by: DN-INV-14

## low (DT-10)

- Context: CTX-1, Stock
- Definition: An item is low when no more units of it are left than a limit someone has set. "Fires when a product or variant stock level is lower or equal to the low-stock value at a location." That the limit marks the time to get more is ours.
- Shopify calls it: low stock
- Salla calls it: low quantity
- WooCommerce calls it: low stock
- BigCommerce calls it: low stock
- Source: [`bigcommerce Fires when a product or variant stock level is lower or equal to the low-stock value at a location.`](https://github.com/Hamza-ye/sharrwah-knowledge-map/blob/7b7cc6cf86694e37ea917bc175c2eaf123456eb4/evidence/product-class/runs/20261012T0419Z-q1-bigcommerce-sources/items/089-docs.bigcommerce.com/text.txt#L68)
- Used by: DN-INV-11, DN-INV-14

## merchant (DT-16)

- Context: CTX-1, Stock
- Definition: Whoever sells through the store: ours, read from the source, which defines the product and not the merchant. "Products are the goods and services that merchants offer to customers."
- Shopify calls it: merchant
- Salla calls it: merchant
- Zid calls it: merchant
- BigCommerce calls it: merchant
- Source: [`shopify Product`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl)
- Used by: DN-INV-2, DN-INV-3, DN-INV-4, DN-INV-5, DN-INV-6 **(rests on a link that changed since its verdict)**, DN-INV-7, DN-INV-9, DN-INV-10, DN-INV-11, DN-INV-12, DN-INV-13, DN-INV-14, DN-INV-15, DN-INV-16, DN-INV-17, DN-INV-18, DN-INV-19, DN-INV-20, DN-INV-22

## online (DT-21)

- Context: CTX-1, Stock
- Definition: Through the store's web shop and the online channels that sell for it. "Preventing a location from fulfilling online orders removes any inventory assigned to the location from a product's online quantity." The same page names the Online Store and Facebook Shop as such channels, and sets them against in-person sales. The first sentence is ours.
- Shopify calls it: online
- Source: [`shopify Preventing a location from fulfilling online orders removes any inventory assigned to the location from a product's online quantity.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/locations/fulfillment.md?plain=1#L103)
- Used by: DN-INV-18

## order (DT-12)

- Context: CTX-1, Stock
- Definition: What a buyer asks to buy from the store, kept as one record. The record "represents a customer's request to purchase one or more products from a store".
- Shopify calls it: order
- Salla calls it: order
- Zid calls it: order
- WooCommerce calls it: order
- BigCommerce calls it: order
- Source: [`shopify Order`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl)
- Used by: DN-INV-1 **(rests on a link that changed since its verdict)**, DN-INV-7, DN-INV-9, DN-INV-15

## other systems (DT-20)

- Context: CTX-1, Stock
- Definition: Software outside the platform that keeps figures of the merchant's stock: a shipping company's, or an accounting system. "مزامنة المخزون مع شركات الشحن أو الأنظمة المحاسبية" (the syncing of stock with shipping companies or accounting systems, our translation).
- Salla calls it: الخدمات الخارجية (external services)
- Source: [`salla مزامنة المخزون مع الخدمات الخارجية عُدلت كمية المنتج عبر مزامنة المخزون مع شركات الشحن أو الأنظمة المحاسبية.`](https://github.com/Hamza-ye/observed-sa/blob/ef100c5dc6274cbbdd3628d140e7c83de50257e6/structures/salla/help-articles/ar/texts.jsonl#L119)
- Used by: DN-INV-17

## outside party (DT-19)

- Context: CTX-1, Stock
- Definition: A business that is not the merchant's and does part of its work, such as keeping its goods: "a third party warehouse that prepares and ships orders". One that keeps the merchant's books is meant too, a reading.
- Shopify calls it: fulfillment service
- BigCommerce calls it: partner solution
- Source: [`shopify FulfillmentService`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
- Used by: DN-INV-16

## paid (DT-13)

- Context: CTX-1, Stock
- Definition: Said of an order whose payment was taken, or that was marked so. "Payment was automatically or manually captured, or the order was marked as paid." It doesn't say that the merchant has the money, which comes with a payout (DR-PAY-3).
- Shopify calls it: paid
- Salla calls it: paid
- Zid calls it: paid
- WooCommerce calls it: paid
- Source: [`shopify OrderDisplayFinancialStatus.PAID`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
- Used by: DN-INV-1 **(rests on a link that changed since its verdict)**, DN-INV-15

## payment (DT-14)

- Context: CTX-1, Stock
- Definition: What a buyer pays for an order. That sentence is ours: the source is of the record, "a payment transaction that's associated with an order", and names among its kinds "a customer paying for a purchase". A payment is awaited until it is taken or marked so (DT-13): a reading.
- Shopify calls it: payment
- Salla calls it: payment
- Zid calls it: payment
- WooCommerce calls it: payment
- Source: [`shopify OrderTransaction`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
- Used by: DN-INV-15

## place (DT-3)

- Context: CTX-1, Stock
- Definition: Somewhere the merchant keeps stock: a shop, a warehouse, or another party's. "A physical location where merchants store and fulfill inventory."
- Shopify calls it: location
- Salla calls it: branch, or warehouse
- Zid calls it: location, or inventory location
- BigCommerce calls it: location
- Source: [`shopify Location`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl)
- Used by: DN-INV-2, DN-INV-5, DN-INV-14, DN-INV-18, DN-INV-22

## quantities (DT-6)

- Context: CTX-1, Stock
- Definition: The numbers of units recorded for an item, each of a stated kind. "Inventory quantities represent different states of items such as available for purchase, committed to orders"
- Shopify calls it: quantities, or inventory states
- Salla calls it: quantities
- Zid calls it: available quantity
- BigCommerce calls it: inventory levels
- Source: [`shopify InventoryQuantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl)
- Used by: DN-INV-16, DN-INV-17, DN-INV-22

## run out (DT-8)

- Context: CTX-1, Stock
- Definition: An item has run out when no unit of it is left to sell. "An item is out of stock when inventory is tracked and the inventory level is at zero or below." So an item whose units aren't counted never does. It is said also of the item at one place, when none is left there (DRE-INV-4); and, by a limit set above zero, while a few are still left (DRR-INV-2).
- Shopify calls it: out of stock
- Salla calls it: out of stock
- WooCommerce calls it: out of stock
- BigCommerce calls it: out of stock
- Source: [`shopify An item is out of stock when inventory is tracked and the inventory level is at zero or below.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/selling-when-out-of-stock.md?plain=1#L3)
- Used by: DN-INV-6 **(rests on a link that changed since its verdict)**, DN-INV-7, DN-INV-8, DN-INV-12, DN-INV-14, DN-INV-19, DN-INV-21

## staff (DT-17)

- Context: CTX-1, Stock
- Definition: The people who run the store for the merchant. Each has "A user account that can access the Shopify admin to manage store operations."
- Shopify calls it: staff member
- Salla calls it: employee
- Zid calls it: user, with a manager role
- Source: [`shopify StaffMember`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
- Used by: DN-INV-15

## stock (DT-4)

- Context: CTX-1, Stock
- Definition: The units of an item that a place holds. "The quantities of an inventory item at a specific location." Where a platform names no place, the units of the item that the store holds: ours (DRF-INV-4).
- Shopify calls it: inventory, or inventory level
- Salla calls it: inventory
- Zid calls it: stock
- WooCommerce calls it: stock
- BigCommerce calls it: inventory, or stock level
- Source: [`shopify InventoryLevel`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
- Used by: DN-INV-2, DN-INV-18

## stocks (DT-5)

- Context: CTX-1, Stock
- Definition: A place stocks an item when the item can be sold and sent from there. "A product is only sellable and fulfillable from locations where it's active." It says nothing of the units there: "Inventory quantities can be tracked and adjusted at any location, regardless of whether the product is active for fulfillment at that location."
- Shopify calls it: is active at the location
- Source: [`shopify A product is only sellable and fulfillable from locations where it's active.`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/setup/multi-managed-inventory.md?plain=1#L22)
- Used by: DN-INV-5

## store (DT-18)

- Context: CTX-1, Stock
- Definition: The merchant's business on the platform. Its record "Includes core business details like the shop name, contact emails, billing address, and currency settings." That its items, places and orders belong to it is ours.
- Shopify calls it: shop, or store
- Salla calls it: store
- Zid calls it: store
- BigCommerce calls it: store
- Source: [`shopify Shop`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10/items.jsonl)
- Used by: DN-INV-16

## total (DT-7)

- Context: CTX-1, Stock
- Definition: The one quantity a platform gives for a whole item. "The total sellable quantity of the variant." The source doesn't say which places it covers. That it is the sum over them is stated on another screen of the same platform (the evidence of DN-INV-22), and is a reading for any other. It is not the quantity Salla names total, which stands beside its available one (DRF-INV-3).
- Shopify calls it: inventory quantity
- Salla calls it: quantity, or stock quantity
- Zid calls it: quantity
- WooCommerce calls it: stock quantity
- BigCommerce calls it: inventory level
- Source: [`shopify ProductVariant.inventoryQuantity`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/admin-graphql-schema/2026-10@2026-11-10/items.jsonl)
- Used by: DN-INV-22

## unit (DT-2)

- Context: CTX-1, Stock
- Definition: One piece of an item. The source counts by it and doesn't define it, so this sentence is ours: "inventory refers to the total number of units that you have at a location"
- Source: [`shopify inventory refers to the total number of units that you have at a location`](https://github.com/Hamza-ye/observed-sh/blob/b22c71ed1065dea228b12ab9a43aa02d9eabaae6/structures/shopify/help-center/help.shopify.com@en-ar/md/en/manual/inventory-and-locations/fundamentals/inventory-states.md?plain=1#L49)
- Used by: DN-INV-1 **(rests on a link that changed since its verdict)**, DN-INV-2, DN-INV-3, DN-INV-4, DN-INV-9, DN-INV-10, DN-INV-13, DN-INV-15, DN-INV-20

## Known issues, as questions

- DRF-INV-3, the quantities held at the place, by name: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRF-INV-6, the item's stock status, stored, set, or derived from its quantities: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRF-INV-8, the item's low-stock threshold: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRE-INV-3, an item's stock falls low: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRE-INV-4, an item runs out of stock: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRE-INV-5, an item comes back in stock: the platforms' meanings conflict. What does each mean by it, and which meaning does the class take?
- DRT-INV-2, low-stock notifications and the store's low-stock threshold: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRT-INV-3, out-of-stock notifications: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRT-INV-5, what buyers see of an out-of-stock item: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRR-INV-2, when stock reaches a threshold the item shows out of stock; Salla: at a branch, and new orders are disabled; WooCommerce: store-wide, with an email, leaving existing in-stock items as they are: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRR-INV-9, BigCommerce: by default, the storefront and its location queries take stock levels from the default location only; an item out of stock there is out of stock on the storefront even with stock at other locations: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRA-INV-1, partner: manages or holds the store's stock quantities: Shopify's fulfillment services; BigCommerce's partner solutions, as the source of truth: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRA-INV-2, buyer: Salla: an unpaid order reserves stock, and an order created through the store decreases it, logged with user type customer: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
- DRA-INV-3, platform: Salla: stock is returned when an unpaid order is cancelled, logged with user type system: the platforms' meanings differ. What does each mean by it, and which meaning does the class take?
