# Run sheet: the rest of the event and extension contract (`ext`)

Read with `DR-domain.md`, which this sheet completes. Selection: `select/ext.tsv`, `select/ext-parts.tsv`. The records are the coordinator's, listed for the founder's veto.

## Parts and records

| Part | Records |
| --- | --- |
| `EXT-B` | DR-EXT-4 the webhook subscription and its delivery; DR-EXT-5 the app installation and its authorization. DR-EXT-3, an app's authority over money, is money's slice of DR-EXT-5 and keeps its rows: point to them, rewrite none |

## Who owns an item that touches two parts or hubs

- Each record's own events are in that record's `events.tsv`. EXT-B states how subscription and delivery work, not every topic.

## What your rows should let a reader answer

1. How does an app or another party subscribe to events, and how are deliveries made: format, signing, retries, ordering, how deliveries are identified?
2. How is an app installed and authorized? What authority does it get, who grants it, and which events tell it of changes?
3. What authorization do the records show apart from an installed app, such as API keys or private apps?

By part:
- `EXT-B`: questions all.
