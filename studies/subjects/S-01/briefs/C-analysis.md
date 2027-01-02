# Brief: S-01, cause, coexistence and what follows (pilot, step 1, phase C)

This is [`PLAN.md`](../../../../PLAN.md) Stage 2, the pilot. You are one agent with one task.

**Read only this brief and, in [`studies/subjects/S-01/`](..):**
- [`variation-points.tsv`](../variation-points.tsv) and [`variants.tsv`](../variants.tsv);
- each platform's `statements.tsv`, `terms.tsv` and `absences.tsv`, for the platforms' own words.

Don't read `notes*.md` files or any `note` column.

## The subject

> Who holds the merchant's funds between the buyer's payment and the merchant's payout?

**Step 0, once, in [`notes-c.md`](../notes-c.md).** Is the subject about the product, the market context, or the company? Say why. Company questions go to the founder.

**Then, for each variation point,** apply the test form's steps 3 to 5 below. They were agreed with the founder on 12 October 2026. Where this brief adds to them, the addition is marked *(the coordinator's own)*: it is recorded in [`PLAN.md`](../../../../PLAN.md#11-changes) section 11, and the founder sees it at G1.

## The references, in three groups

- **Saudi:** Salla and Zid, which serve the Saudi market first.
- **Global:** Shopify and BigCommerce, independent of each other.
- **Self-hosted:** WooCommerce, software the merchant runs.

## Step 3: cause

Go down this list and take the first tag that applies *(the order is the coordinator's own)*. Compare by Mill's methods of agreement and difference.

1. `no difference` *(the coordinator's own)*: no variant is `gap`, `not covered` or `absent`; at least two platforms answer; and every `variant` excerpt names the same who or what.
   - *(The coordinator's own, 17 October 2026:)* a variant that names a party only to say it has no part names no one filling X, whatever bullet phase A gave its statement. Test 1 compares who or what fills X.
2. `market, named rule`: a cited statement names a law or a regulator's rule as the reason for, or the condition of, a variant that differs from the others. *(The coordinator's own:)* it names a particular law, or a particular regulator with its rule. Generic wording such as "applicable law" or "a regulatory authority" doesn't count.
3. `maturity`: a variant that differs from the others has a statement carrying a release marker, recorded in `marker`.
4. `business model` *(this test is the coordinator's own)*: WooCommerce differs from the four hosted platforms, which agree among themselves, and a cited WooCommerce statement says what it does or doesn't provide.
5. `market, pattern`: Salla and Zid agree with each other, and differ from Shopify and from BigCommerce.
6. `vendor choice`: Salla and Zid differ from each other, or Shopify and BigCommerce do.
7. `unknown`: none of the above can be shown, including when a needed variant is `gap` or `not covered`.

**Rules for comparing:**
- **Same, agree, differ.** Two things are the same when they use the same words, or a platform's own translation of them in `terms.tsv`, or name the same party or identifier. Two platforms agree on a variation point when their sets of answers are the same; otherwise they differ.
  - *(The coordinator's own:)* the parties to the subject are one party on every platform: the merchant, the buyer, and the platform itself. The platform itself includes its own name, its own payment product, and its own company. So Salla naming Salla and Zid naming Zid name the same party. Any other party, such as Stripe or PayPal, is the same only by name. This rule compares platforms in step 3. It doesn't merge one platform's own variants in step 4.
- **A party said to have no part** *(the coordinator's own, 17 October 2026)*. A variant that says a party has no part in X shows that this party isn't in its platform's set. So that platform's gap can't hold it. Where another platform names the same party as filling X, the two platforms differ.
- **Like with like.** Compare declarations (`stated`, `official page`, `shipped`) with declarations, and `observed` with `observed`, as Q1's 12 October rule does. A cause resting on a declaration set against an observation is `unknown`, with why.
  - *(The coordinator's own, 25 October 2026, on the review's finding 29:)* a platform's documentation about its own policies is `stated`; only the terms, pricing and legal pages themselves, and agreements they incorporate, are `official page`. So WooCommerce's "Our policies" documentation pages stay `stated`.
  - *(The coordinator's own, 25 October 2026:)* kinds follow [`method/source_kinds.py`](../../../../method/source_kinds.py) as it stands: a help centre's article is `stated` even where its address names pricing or policies, and an address naming an agreement is an `official page`. In the pilot, five statements change kind (S01-WC-078 to 080, S01-BC-123 and 124), and no decision still open rests on them: S01-BC-124 is cited only for VP-19, which Decision 1's answer settled.
  - *(The coordinator's own, 26 October 2026, on the inspection of S-02's phase A brief:)* an API's schema as its own introspection answers it is `shipped`, a schema the platform ships ([`PLAN.md`](../../../../PLAN.md#6-the-rules-this-plan-adopts), section 6), as Salla's published API definition already was. So Shopify's Admin API schema is `shipped`. In the pilot, four statements change kind (S01-SH-120 to 123) and one variant (S01-V-286, under VP-14). Both kinds are declarations, so no comparison changes, and nothing in the register cites them.
- **Scopes** *(the coordinator's own)*. Compare variants whose scopes overlap: the same country, or general. Record the scopes compared in `scopes_compared`.
- **Absence** counts only from an `absent` variant, which rests on a complete list. A `gap` is not absence. Absence ids (`S01-XX-N…`) may be cited wherever statements are.
- **A cause is a reading.** Write it as one sentence beginning "Reading:". It never becomes a platform statement.

## Step 4: coexistence

*(The coordinator's own, 25 October 2026, on [`notes-c.md`](../notes-c.md)'s problem 18:)* with joined letters, `follows` no longer tells the facets of a subject apart. From Stage 4 it is read per root decision ([`PLAN.md`](../../../../PLAN.md), Stage 4): the decision's item says which binding its recommendation takes, and the platforms' letters are its evidence.

Give each platform the letter for how it binds its variants. *(The coordinator's own, 17 October 2026:)* where its statements show more than one way, give each letter, joined by `+`, as `shopify=A+B`, and cite each letter's statements in `coexistence_basis`. A platform can run some variants together in one store and bind others per market. `D` and `unknown` stand alone. The letters:
- `A`: they coexist in one store;
- `B`: one per store, market or plan, set by configuration;
- `C`: one per product, so one store can hold several;
- `D`: the platform offers only one. Cite either a statement saying so or an `absent` variant.
- `unknown` *(the coordinator's own)*: the statements don't show which.

**Generality.** When one variant is a restricted form of another, and the general one can reach it by configuration, name the general one's `variant_id`.

## Step 5: what follows by rule

List every rule below that applies, each in exactly the words of the right-hand column, separated by `;`. If none applies, write `none applies`. A letter's row applies when at least one platform has that letter *(the coordinator's own)*.

| Result | What follows |
| --- | --- |
| no difference *(the coordinator's own)* | a commonality, carried as the references carry it |
| A | the platform carries all the variants at once |
| B | a variation point behind one interface, bound per market, store or plan |
| C | bound per product |
| D with a market cause | a variation point bound per market |
| vendor choice or business model, expensive to change | a decision for the founder, on a recommendation |
| vendor choice or business model, cheap to change | left to the build |
| maturity or unknown, expensive to change | kept open as a variation point until evidence settles it |
| maturity or unknown, cheap to change *(the coordinator's own)* | left to the build |

**Expensive to change** means that getting it wrong would mean changing money flows, the legal structure, the data model or partner contracts after launch. Say which applies in `expensive_because`, or `cheap` with why.

**Founder items.** When "a decision for the founder" applies, write the founder's question in `founder_item`. The coordinator writes the recommendation, not you.

## Rules

- **Every reading and letter cites** the `stmt_ids` or `variant_id`s it rests on.
- **No inference beyond the reading,** anywhere, including notes. No ranking of platforms, and nothing about what Sharrwah should do beyond the rule table.
- **Stop and report** if a variation point can't be analysed from these files. Name what is missing.

## Output, in [`studies/subjects/S-01/`](..)

The `.tsv` file is tab-separated, with a header row and no quoting. Tabs and newlines never appear inside a field.

| File | Columns |
| --- | --- |
| [`analysis.tsv`](../analysis.tsv) | `vp_id` · `cause` · `cause_basis` (stmt_ids) · `scopes_compared` · `cause_reading` · `coexistence` (`shopify=B; salla=D; …`, one letter per platform) · `coexistence_basis` (stmt_ids) · `general_variant` (a variant_id, or empty) · `follows` · `expensive_because` · `founder_item` · `note` |
| [`notes-c.md`](../notes-c.md) | Step 0; every cause recorded as `unknown`, with why; problems with the method. |
