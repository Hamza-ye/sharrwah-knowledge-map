# D-amend: concerns moved into domain D after its parts ran

Written by the coordinator, 30 October 2026.

## WC-C-047, WooCommerce's address autocomplete

- **Why it moved.** `C-woocommerce` batch 1 found that address autocomplete, predictive address search through a provider the merchant chooses, is D's CM-CUS-009, map and location services for addresses, whose WooCommerce cell (`D-woocommerce`) already cites both its statements. [scope.tsv](../../scope.tsv) now gives it domain D, with C under `also`.
- **The landing.** CM-CUS-009, joined on role with Salla's map services for addresses, clean. No cell or evidence is written here.
- **The ruling.** U-079's pair WC-C-047 against SA-C-065 is `joined:CM-CUS-009`, by the cells. Its pair against SH-C-111 is ruled `apart` in C-woocommerce, and against SA-C-065 E-woocommerce rules WC-C-046 `apart`.

### ZD-C-112, Zid Voice (the coordinator, after C-zid batch 1)

- **Moved from C to D** by "One thing, one domain": Zid Voice recovers abandoned carts with a voice agent (ZD-S-0452; a limited pilot, ZD-S-1069), which is CM-MKT-022's thing. C-zid's batch 1 wrote it `moved:D`, and [scope.tsv](../../scope.tsv) now gives it domain D, naming C and F under `also`.
- **Landed in CM-MKT-022 by terms**, against Shopify's Abandoned checkout recovery (SH-S-7041). D-zid's Zid cell already cites both of its statements, so no cell changes. No statement names Zid's company as Zid Voice's maker.

## CM-LOY-008, Customer referral programme (made from the held pass)

Made by the coordinator, 30 October 2026, from the held pass's ZD-1 and its review ([`held/zid/placements-ZD-1.tsv`](../../held/zid/placements-ZD-1.tsv), [`held/review-H.md`](../../held/review-H.md), R5a; [`held/new.tsv`](../../held/new.tsv)).

- **Why it is a capability.** Zid gives it an admin route of its own, `marketing/referrals`, with `marketing/referrals/program` in its route manifest: B-extent's test, "where at least one platform gives it a place of its own". Its marketing page files it under loyalty and rewards, so its parent is CM-LOY-004.
- **What it is not.** Not CM-MKT-013 or CM-MKT-014, affiliates who promote the store for a commission, nor CM-PTN-008, the referral of the platform's own plans.
- **Its cells** start as holding nothing. Zid's gets its evidence when the held pass's Zid batches are all checked and `held_amend.py apply --platform zid` runs. The other platforms' cells are the coordinator's searches, each a reading; the second stage reads the cells that hold nothing against everything held.

- **The checker's flag** ([`check_class_part.py`](../../../../method/check_class_part.py), 30 October): Salla's SA-S-5076 and SA-S-5077 are the referral programme for Salla's own plans, CM-PTN-008's, as the cell's reading says.

No concern lands here.
