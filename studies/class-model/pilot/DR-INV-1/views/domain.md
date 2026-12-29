# The domain: entities, states, moves and variability

This document is generated from the model's tables. A change is made in the tables, never here: the next build writes it again.

Of the 13 links it shows, 3 are not yet reviewed.

## Entities

Each line is a relation field. The diagram has no sign for a number that isn't stated, so the ends of a line say none: how many there are is in the field's shape, beside each relation below.

```mermaid
erDiagram
  DR_INV_1["the stock of an item at a place"]
  DR_CAT_1["the product"]
  DR_CAT_2["the variant"]
  DR_INV_4["the inventory item"]
  DR_INV_2["the location (branch, warehouse)"]
  DR_ORD_1["the order"]
  DR_INV_1 }o--o{ DR_CAT_1 : "DRF-INV-1: the item whose stock it is"
  DR_INV_1 }o--o{ DR_CAT_2 : "DRF-INV-1: the item whose stock it is"
  DR_INV_1 }o--o{ DR_INV_4 : "DRF-INV-1: the item whose stock it is"
  DR_INV_1 }o--o{ DR_INV_2 : "DRF-INV-2: the place where the stock is held"
  DR_INV_1 }o--o{ DR_CAT_1 : "DRF-INV-9: the stock held for an unpaid order, and when the hold expires"
  DR_INV_1 }o--o{ DR_CAT_2 : "DRF-INV-9: the stock held for an unpaid order, and when the hold expires"
  DR_INV_1 }o--o{ DR_ORD_1 : "DRF-INV-9: the stock held for an unpaid order, and when the hold expires"
  DR_INV_2 }o--o{ DR_INV_1 : "DRF-INV-22: the stock held at the place"
  DR_INV_4 }o--o{ DR_INV_1 : "DRF-INV-41: the places the item is stocked at"
```

- DRF-INV-1, the item whose stock it is: DR-INV-1 points to DR-CAT-1, the product. Its shape: Shopify: one InventoryItem per level; Zid: the variant (or product) whose stocks array holds the record; Salla: a product and its variant, seen in one store's answer
- DRF-INV-1, the item whose stock it is: DR-INV-1 points to DR-CAT-2, the variant. Its shape: Shopify: one InventoryItem per level; Zid: the variant (or product) whose stocks array holds the record; Salla: a product and its variant, seen in one store's answer
- DRF-INV-1, the item whose stock it is: DR-INV-1 points to DR-INV-4, the inventory item. Its shape: Shopify: one InventoryItem per level; Zid: the variant (or product) whose stocks array holds the record; Salla: a product and its variant, seen in one store's answer
- DRF-INV-2, the place where the stock is held: DR-INV-1 points to DR-INV-2, the location (branch, warehouse). Its shape: Shopify: one Location per level; Zid: a location object (id, name, type, address); Salla: a branch id given with a quantity change
- DRF-INV-9, the stock held for an unpaid order, and when the hold expires: DR-INV-1 points to DR-CAT-1, the product. Its shape: WooCommerce: a table of its own, one row per order and product (its primary key), with the quantity held and an expiry time
- DRF-INV-9, the stock held for an unpaid order, and when the hold expires: DR-INV-1 points to DR-CAT-2, the variant. Its shape: WooCommerce: a table of its own, one row per order and product (its primary key), with the quantity held and an expiry time
- DRF-INV-9, the stock held for an unpaid order, and when the hold expires: DR-INV-1 points to DR-ORD-1, the order. Its shape: WooCommerce: a table of its own, one row per order and product (its primary key), with the quantity held and an expiry time
- DRF-INV-22, the stock held at the place: DR-INV-2 points to DR-INV-1, the stock of an item at a place. Its shape: Shopify: a connection of InventoryLevel (DR-INV-1); Zid: a boolean, whether it has stocks; Salla: a boolean, true for the default branch, else whether the store manages products by branch
- DRF-INV-41, the places the item is stocked at: DR-INV-4 points to DR-INV-1, the stock of an item at a place. Its shape: Shopify: a connection of InventoryLevel (DR-INV-1), one per place, and their count

## States

### DR-INV-1, the stock of an item at a place

```mermaid
stateDiagram-v2
  state "in stock (Shopify holds no such value: a variant becoming in stock is a topic, DRE-INV-5, its availability is DRF-INV-6)" as DRS_INV_1
  state "out of stock (Salla holds it as a product status the merchant sets: DRS-CAT-6, Shopify holds no such value, and its help derives it from tracking and the inventory level: DRF-INV-6, DRE-INV-4)" as DRS_INV_2
  state "on backorder" as DRS_INV_3
  DRS_INV_1 --> DRS_INV_2 : DRE-INV-4 (shopify, bigcommerce)
  DRS_INV_2 --> DRS_INV_1 : DRE-INV-5 (shopify, salla)
```

- DRS-INV-1, in stock (Shopify holds no such value: a variant becoming in stock is a topic, DRE-INV-5; its availability is DRF-INV-6)
- DRS-INV-2, out of stock (Salla holds it as a product status the merchant sets: DRS-CAT-6; Shopify holds no such value, and its help derives it from tracking and the inventory level: DRF-INV-6, DRE-INV-4)
- DRS-INV-3, on backorder

## Moves

4 of 6 moves are complete: both of their ends are named.

| Event | Platform | From | To | Basis |
| --- | --- | --- | --- | --- |
| DRE-INV-2, an item is connected to a place, or disconnected from it | Shopify | before creation | not stated | stated |
| DRE-INV-2, an item is connected to a place, or disconnected from it | Shopify | not stated | not stated | stated |
| DRE-INV-4, an item runs out of stock | Shopify | DRS-INV-1, in stock (Shopify holds no such value: a variant becoming in stock is a topic, DRE-INV-5; its availability is DRF-INV-6) | DRS-INV-2, out of stock (Salla holds it as a product status the merchant sets: DRS-CAT-6; Shopify holds no such value, and its help derives it from tracking and the inventory level: DRF-INV-6, DRE-INV-4) | by rule |
| DRE-INV-4, an item runs out of stock | BigCommerce | DRS-INV-1, in stock (Shopify holds no such value: a variant becoming in stock is a topic, DRE-INV-5; its availability is DRF-INV-6) | DRS-INV-2, out of stock (Salla holds it as a product status the merchant sets: DRS-CAT-6; Shopify holds no such value, and its help derives it from tracking and the inventory level: DRF-INV-6, DRE-INV-4) | by rule |
| DRE-INV-5, an item comes back in stock | Shopify | DRS-INV-2, out of stock (Salla holds it as a product status the merchant sets: DRS-CAT-6; Shopify holds no such value, and its help derives it from tracking and the inventory level: DRF-INV-6, DRE-INV-4) | DRS-INV-1, in stock (Shopify holds no such value: a variant becoming in stock is a topic, DRE-INV-5; its availability is DRF-INV-6) | by rule |
| DRE-INV-5, an item comes back in stock | Salla | DRS-INV-2, out of stock (Salla holds it as a product status the merchant sets: DRS-CAT-6; Shopify holds no such value, and its help derives it from tracking and the inventory level: DRF-INV-6, DRE-INV-4) | DRS-INV-1, in stock (Shopify holds no such value: a variant becoming in stock is a topic, DRE-INV-5; its availability is DRF-INV-6) | by rule |

- DRE-INV-1, a stock level is updated: moves no state. A quantity changes. The event's words name no state that is reached or left; where the change empties or refills the stock, other events say so (DRE-INV-4, DRE-INV-5).
- DRE-INV-3, an item's stock falls low: moves no state. The stock falls to the low limit or below it (DRF-INV-8). The words name no state that is left or reached, and don't say whether any unit is left; the model holds no state called low.
- DRE-INV-25, an item's inventory settings at a place change: its safety stock, in-stock flag or warning level: moves no state. It says that one of three settings changed at a place, not which, nor to what. A change of the in-stock flag alone would move the item in or out of stock, and the event's words don't say that one happened.

## The needs by variability

| Variability | Need | Statement | Scope | Why |
| --- | --- | --- | --- | --- |
| optional, by the merchant | DN-INV-1 | The units a buyer has ordered are kept from being sold to anyone else from the moment of the order, paid or not. | general | Whether a store manages stock is a setting (DRT-INV-1), and without managed stock there are no units to keep. |
| optional, by the merchant | DN-INV-2 | The merchant can know how many units of each thing it sells are at each of the places where it holds stock. | general | Whether a store manages stock at all is a setting (DRT-INV-1); one that doesn't has no quantity at any place. |
| optional, by the merchant | DN-INV-3 | The merchant can know at any moment how many units of an item it has left to sell. | general | Counting can be switched off for the store (DRT-INV-1) or left out for an item (DRF-INV-5). |
| optional, by the merchant | DN-INV-4 | The merchant can tell the units it can sell from those it holds or expects but can't sell. | general | Whether a store manages stock is a setting (DRT-INV-1); one that counts nothing has no units to tell apart. |
| optional, by the merchant | DN-INV-5 | Each of the merchant's places stocks the items the merchant has chosen for it, and no others. | general | A store with a single place has nothing to choose: Shopify's help on initial inventory setup says the default location is then sufficient. The choice is a flag for each item and place (DRF-INV-10). |
| optional, by the merchant | DN-INV-6 | Buyers can buy an item while the merchant has it, and not once it has run out. | general | An item can be held as unlimited (DRF-INV-5) and a store can manage no stock (DRT-INV-1): what isn't counted never runs out. |
| optional, by the merchant | DN-INV-7 | The merchant can go on taking orders for an item after it has run out. | general | It is chosen item by item, and an item left alone stops selling when it runs out (DRF-INV-7). |
| optional, by the merchant | DN-INV-8 | A buyer is told, before ordering, when an item has run out and will come later. | general | It arises only where the merchant lets an item sell after it has run out, which is a choice for each item, as telling the buyer is (DRF-INV-7). |
| optional, by the merchant | DN-INV-9 | The merchant learns when an order takes more units of an item than it has. | general | The message can be switched off (DRT-INV-7), and there is nothing to tell of unless items sell after they have run out (DRF-INV-7). |
| optional, by the merchant | DN-INV-10 | The merchant can sell things without counting how many units of them there are. | general | It is a flag of each item, so a store whose items are all counted never uses it (DRF-INV-5). |
| optional, by the merchant | DN-INV-11 | The merchant learns that an item is running low while there is still time to get more. | general | The notice and its limit are store settings that can be switched off (DRT-INV-2). |
| optional, by the merchant | DN-INV-12 | The merchant learns when an item has run out. | general | It is a store setting that can be switched off (DRT-INV-3). |
| optional, by the merchant | DN-INV-13 | The merchant can stop selling an item while a few units are still left. | general | The margin is a number the merchant sets, and at nought there is none (DRT-INV-4). |
| optional, by the merchant | DN-INV-14 | An item counts as running low, or as having run out, at each of the merchant's places by the limit the merchant has set for that place. | general | It arises only where an item is stocked at more places than one, which the merchant chooses item by item (DRF-INV-10); a store with one place, which Shopify's help on initial inventory setup describes, needs one limit. |
| optional, by the merchant | DN-INV-15 | The merchant can sell again the units kept for an order that isn't paid once its payment is no longer awaited, without staff putting them back. | general | The time units are held for an unpaid order is a store setting (DRT-ORD-11), whose own text says to leave it blank to disable it; a store that takes no order unpaid never holds any. |
| optional, by the merchant | DN-INV-16 | An outside party that stores the merchant's goods or keeps its books can keep the store's quantities right. | general | It arises only where the merchant has taken on such a party (DRA-INV-1); one that stores its own goods counts them itself. |
| optional, by the merchant | DN-INV-17 | The merchant can keep chosen items out of the automatic exchange of quantities with its other systems. | general | It is a list the merchant fills in, and a list left empty keeps nothing out (DRT-INV-8). |
| optional, by the merchant | DN-INV-18 | What is offered online counts the stock of the places the merchant wants counted there, and of no others. | general | It arises only where an item is stocked at more places than one, which the merchant chooses (DRF-INV-10); Shopify's help on initial inventory setup describes stores with a single place. |
| optional, by the merchant | DN-INV-19 | Buyers see an item that has run out, or don't, as the merchant chooses. | general | It is a setting a store can leave as it comes, with items that have run out still shown (DRT-INV-5). |
| optional, by the merchant | DN-INV-20 | Buyers see how many units of an item are left, or don't, as the merchant chooses. | general | Showing no number at all is one of the setting's choices (DRT-INV-6). |
| optional, by the merchant | DN-INV-21 | Buyers who showed interest in an item are told when it comes back or has nearly run out. | general | It is a message the merchant switches on or leaves off (DRT-INV-13). |
| optional, by the merchant | DN-INV-22 | The total the merchant sees for an item always agrees with the quantities at its places. | general | A store that doesn't manage products by branch keeps one figure, and has nothing that could disagree (DRR-INV-1). |

Needs called common that no source shows to be: 0.

## Known issues, as questions

- DRE-INV-2, an item is connected to a place, or disconnected from it (Shopify): Is the item in or out of stock when it is connected? Its first quantities can be given with it, and are zero where none is. And where the item was disconnected before and its level was kept, is it only switched on again?
- DRE-INV-2, an item is connected to a place, or disconnected from it (Shopify): What becomes of the level when the item is disconnected? The platform's changelog of April 2026 says that a deactivated level keeps its quantities and can still be read and adjusted; the description of the call that deactivates it says that the quantities are removed. Neither names this event.
- DRE-INV-4, an item runs out of stock (BigCommerce): The event is of one location, while the state is said of the item. Is an item out of stock at one place while another still has it?
- DRE-INV-5, an item comes back in stock (Salla): One of the platform's two event lists strikes this event through. Is it still sent?
