# DR-ORD-7, the draft order (part ORD-A, run `ord`)

## Identifiers used

- Shopify: `DraftOrder`, `DraftOrderStatus`, `DraftOrderLineItem` (named as a relation), admin-graphql-schema 2026-10; the deliveries draft_orders/create, update and delete.
- Salla: `POST /orders/draft` (an order created in the Draft status), and the order's `draft` flag.
- Zid: 019 (`POST /v1/managers/store/drafts`, Create Order), 066 (`POST /v1/managers/store/drafts/validate`), the answer `GET hermod.zid.sa/v1/managers/store/drafts/`.
- WooCommerce: none here; its checkout draft is a status of the order (DRS-ORD-30).
- No statement is cited.

## cap_ids (a reading)

CM-ORD-005 (orders the merchant creates).

## Counts

- Rows: 1 record, 10 fields (DRF-ORD-85 to DRF-ORD-94), 3 states (DRS-ORD-45 to DRS-ORD-47), 3 events (DRE-ORD-25 to DRE-ORD-27), 5 rules (DRR-ORD-26 to DRR-ORD-30), 3 actors (DRA-ORD-11, DRA-ORD-12, DRA-ORD-15, the last added after review), 1 quality (DRQ-ORD-5).
- Class items Shopify alone holds: 14 (DRF-ORD-85, DRF-ORD-90, DRF-ORD-91, DRF-ORD-92, DRS-ORD-46, DRS-ORD-47, DRE-ORD-25 to DRE-ORD-27, DRR-ORD-26 to DRR-ORD-29, DRA-ORD-11, DRA-ORD-15).
- Extract rows: by source (a reading) about 1,024; 32 are cited; about 992 stay at their keys (Zid's Create Order and Validate operations answer with the whole order serializer; Shopify's 300 draft delivery rows; the draft's tax, weight, market and discount flags).

## Readings, for the review

- Root types: Shopify's `DraftOrder` is a record of its own that becomes an order; Salla's draft is the order record itself, created in the Draft status and flagged; Zid's Create Order (`/drafts`) creates an order for a partner, and the store's drafts answer lists drafts with their own ids (a session id). Basis `role`, meanings `differ`.
- DRF-ORD-86 and DRS-ORD-45 join Shopify's status with Salla's flag by their declared descriptions, meanings `differ`: Shopify's unpaid draft has no invoice sent yet; Salla's flag says only that the order is a draft.
- DRF-ORD-87, DRF-ORD-88: `declared meaning`, `same`.
- The draft's invoice (DRF-ORD-92) is an email carrying a checkout link, not a document record; it is kept here, not in DR-ORD-8.

## Records proposed

- Shopify's `DraftOrderLineItem` (DRF-ORD-88's target).

## The run sheet's questions, as the draft holds them

- **Question 2:** Shopify's draft status values are: not yet paid (DRS-ORD-45), invoice sent (DRS-ORD-46) and completed (DRS-ORD-47), an enum whose order is not read as a sequence. The one stated move is to completed: when payment is accepted, an order is created (DRR-ORD-26). The invoice is sent by the merchant (DRS-ORD-46's value) or by the automation app (DRA-ORD-15); the move to invoice sent is not stated as a move. Salla's and Zid's drafts state no states beyond Salla's flag.
- **Question 3:** a draft is changed before it becomes an order; the events are DRE-ORD-25 to DRE-ORD-27. After it is an order, the order's rows apply.
- **Question 4 (ORD-B's, the relation):** Shopify's draft names the order made from it (DRF-ORD-85); Salla's draft is the order itself; Zid's: not stated.
- **Question 6:** DRR-ORD-27 to DRR-ORD-30; DRQ-ORD-5.
- **Question 7:** Zid's manual orders take cash on delivery among their payment methods by plan policy (DR-CFG's); the draft's payment method DRF-ORD-93 (Zid); otherwise not stated.

- Rows of these answers, rows whose status is open: DRF-ORD-85, DRF-ORD-89, DRF-ORD-90, DRF-ORD-91, DRF-ORD-92, DRF-ORD-94, DRS-ORD-46, DRS-ORD-47, DRE-ORD-25, DRE-ORD-26, DRE-ORD-27, DRR-ORD-26, DRR-ORD-27, DRR-ORD-28, DRR-ORD-29, DRA-ORD-11, DRA-ORD-12, DRA-ORD-15.

## Corrections after review ([`review/ord.tsv`](../../review/ord.tsv), [`review/ord-corrections.tsv`](../../review/ord-corrections.tsv))

- Question 2 no longer reads the draft status enum as a sequence; it names the one stated move (DRR-ORD-26).
- DRA-ORD-15 added: Shopify's automation app sends a draft order's invoice (`SH-E-8e058f0b`), the review's missed item.

## Sweep, 14 December

A sweep of three kinds of gap ([`review/sweep-a.tsv`](../../review/sweep-a.tsv) lists each input, its outcome and why): cells `not held` where a complete list could decide, statements newly cited after a tool fix, and leftovers. It also applies [`check_domain.py`](../../../../../method/check_domain.py)'s new rule that a description which only restates its item's name is no description: such a holder moves from `declared meaning` to `role`.

- DRF-ORD-87 and DRF-ORD-88: WooCommerce `draft_order`, absent, established to varies. Salla stays `not held`: its draft is the order in the Draft status, whose customer and lines are DRF-ORD-34's and DRF-ORD-33's keys.
- Label rule: DRF-ORD-86 Shopify moves to `role`.
