# What the evidence repositories hold, against what the class's model read (30 October 2026)

**What this is:** the measure of the gap between the evidence held and the evidence the model read, made after the founder's decision of 30 October on reading what is held ([`founder-decisions.tsv`](../../founder-decisions.tsv), "Method (standing)"). It comes from [`python3 -I method/held_vs_read.py`](../../method/held_vs_read.py), which writes [`held-vs-read.tsv`](held-vs-read.tsv) (one row per platform, kind and group).

**Why there is a gap:**
- The model's cells cite the concern map, and the landed subjects' statements that the points amended in.
- The concern map was finished on 12 October 2026 (commit [`8df2a239`](https://github.com/Hamza-ye/sharrwah-knowledge-map/commit/8df2a239678b58e04bf6516e701e533296f1a014)). It read observed-sh at [`b46731d0`](https://github.com/Hamza-ye/observed-sh/commit/b46731d0e0e59495c2a29e431baa2f36d5846fe5) and [`e49840729`](https://github.com/Hamza-ye/observed-sh/commit/e4984072995bf730a98292a1903de1a49390229a) (9 and 11 October), observed-sa at [`145f137`](https://github.com/Hamza-ye/observed-sa/commit/145f13781334d4f9d6e1c1fb4c9cc1806dcce700) (9 October), and the public pages of Zid, BigCommerce and WooCommerce, captured in this repository.
- Captures after 12 October never reached the model. That includes observed-sh to [`f02a9da9f`](https://github.com/Hamza-ye/observed-sh/commit/f02a9da9fdc2848518024a5b3398c2eb86f795da) and observed-sa to [`b0bd0b16`](https://github.com/Hamza-ye/observed-sa/commit/b0bd0b16355f5a7de0358db4895f3e77c2e1fc96) (both 28 October), and all of other-product-class: Zid's dashboard from 28 October, BigCommerce's and WooCommerce's from 29 October.
- The extent's plan built the model from the concern map without checking it against what the repositories hold today. That was the coordinator's miss.

## The measure, at observed-sh [`f02a9da9f`](https://github.com/Hamza-ye/observed-sh/commit/f02a9da9fdc2848518024a5b3398c2eb86f795da), observed-sa [`b0bd0b16`](https://github.com/Hamza-ye/observed-sa/commit/b0bd0b16355f5a7de0358db4895f3e77c2e1fc96) and other-product-class [`0d79b79`](https://github.com/Hamza-ye/other-product-class/commit/0d79b794ff33b310ba34ca6c14acc8a2b9f0a3e4)

| | Shopify | Salla | Zid | BigCommerce | WooCommerce |
|---|---|---|---|---|---|
| Structures in the register, held | 125 | 137 | 8 | 8 | 7 |
| … that what the model read cites | 47 | 31 | 1 | 0 | 0 |
| … their items, and the items cited | 38,538; 3,384 | 10,161; 1,855 | 33,722; 0 | — | — |
| Structures never cited, and their items | 78; 48,640 | 106; 23,598 | 7; 1,404 | 8; 637 | 7; 364 |
| Addresses held readable (pages, admin pages, saved answers) | 31,269 | 8,641 | 1,039 | 381 | 175 |
| … that what the model read cites | 176 | 102 | 203 | 156 | 120 |
| Cells of the merged model with nothing held | 74 of 347 | 95 | 154 | 175 | 160 |

**How to read the measure:**
- An item is a line of a structure's `items.jsonl`, in every label (store or language) it is held under, so one item held for three stores counts three times.
- An address counts each held page, admin page, browser step and saved answer once. Those include the admin's own API answers, such as Shopify's 8,277 under [`admin.shopify.com/api`](https://admin.shopify.com/api). Not every address bears on the extent. Since [`held_index.py`](../../method/held_index.py) reads archives held in parts (30 October, after [`inspection-Q3M.md`](inspection-Q3M.md), Q3M-2), Shopify's count includes the help pages in them.
- [`held-vs-read.tsv`](held-vs-read.tsv) gives the groups behind each count.

## What is closed, and how

1. **Every self-description is read entry by entry.** These are the structures that list each platform's own places (routes, sections, menus, settings, page indexes), its plans (plan lines, features, policies), its permissions and roles, its catalogs (app categories, channels, carriers, gateways, tax services, report catalogs, webhook events) and its change records. Each is selected from the register, its entries are listed by script, and each entry is placed: on a capability, as a new capability, or out of scope with a reason.
2. **Each cell still with nothing held** is read against the held pages: the admin as captured, then help and docs, through each repository's guides and indexes first.
3. **The coordinator amends the model** from both and merges again. Q3's candidate misses are checked against the result, and the independent review reads all of it.
