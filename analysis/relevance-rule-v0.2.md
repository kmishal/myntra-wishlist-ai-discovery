# Relevance rule — v0.2 (PROPOSED, awaiting sign-off)

**Status: proposal. Not in use.** `analysis/relevance-rule.md` (v0.1) is still the rule every batch so far was judged against, and it stays untouched — the bake-off and 679 filtered items cite it. This file is what v0.1 becomes *if* the Phase 2 gate approves it.

**Why a new version at all.** Fourteen filter runs, each with no memory of the others, flagged items they had to reject that look like the phenomenon this project measures. Those are logged with evidence in [`rule-gaps.md`](rule-gaps.md). Four of the gaps produced *contradictory verdicts between batches* — the rule was silent, so each run decided for itself.

**The honest framing, which matters more than the changes.** The yield is low *and* the rule is rejecting real material. Those two facts must not be allowed to justify each other. The case for v0.2 rests only on the second: on rejected items a reader can inspect. If the counts happen to rise, that is a consequence, not the argument. Every change below is traceable to a specific flagged item, not to a target.

---

## 1. What changes, in one idea

v0.1 asked one question: *does this count, yes or no?* Every ambiguous case forced a binary that threw away information.

v0.2 asks the same question and then **records why it counted**, in a new `basis` column. Nothing is silently admitted or silently lost. The narrow count and the broad count can both be produced from the same run, and both get published — the same trick already used for strict versus inclusive, applied to the cases that were splitting batches.

**Concretely:** if a reader objects that second-hand advice shouldn't count, we don't re-run anything. We report the table with `advice` excluded, alongside the table with it included, and the gap between them tells the reader how much the answer depended on that call.

---

## 2. Sections 1 and 2 of v0.1 are unchanged

The core test still stands: **a person wanted a specific item, and something got in the way of buying it.** Rule A (strict, pre-purchase) and Rule B (inclusive, post-purchase text revealing pre-purchase doubt) are unchanged, examples and all.

The rule still **names no blockers**. Not size, not price, not quality, not authenticity. Listing them would mean the drivers reported at the end are the ones we searched for. This is why *"is it genuine?"* needs no new clause — it was never excluded, and a filter run rejecting a counterfeit worry was applying a different clause, not this one.

---

## 3. The `basis` column — new

Every item marked `yes` under either rule records one value. An item that qualifies more than one way takes the **first** matching row in this table.

| `basis` | Means | Flagged case behind it |
|---|---|---|
| `episode` | First-person, specific item, lived | v0.1's original core |
| `anticipated` | Not yet bought; the worry is about what happens *after* buying | Return-policy worry before a first order; slow delivery given as the reason not to order |
| `pattern` | Hesitation described across their saved items generally, no single garment named | "Myntra raises the price of whatever is in your wishlist"; "been stalling it for months" |
| `seeking` | Actively asking others for reassurance before committing | "Have you ordered from them? Is the quality good?" |
| `reported` | Someone else's hesitation, narrated by the writer | Replies noting an item someone wanted is out of stock |
| `advice` | General guidance that reveals the doubt, not a lived episode | "Their sizes run small, order one up" |

**`episode` is the conservative core.** If every other basis is later rejected, the project still has a defensible count — it is v0.1's answer, recoverable without re-running anything. That is the point of the column.

---

## 4. The four resolutions that change what counts

### 4.1 Anticipated post-purchase risk now counts — `anticipated`

v0.1 excludes returns, refunds and delivery on the stated grounds that they *happen after the decision to buy*. Two rejected items show that reasoning failing: neither person had bought anything. Their worry about returns and delivery is **why** they hadn't.

**New wording:** returns, refunds and delivery are excluded when the text describes an experience of them. They **count** when the text shows someone weighing them *before* deciding, and no purchase has happened.

- *"Delivery took 2 weeks so I cancelled"* → still does not count. It happened.
- *"Not ordering, their delivery takes forever"* → **counts**, `anticipated`. It hasn't.

**Why this is the most consequential change in the file.** If "will it fit, can I send it back, will it arrive in time" is a major reason wishlisted items don't convert, v0.1 deletes that driver before it can be counted — and it would never surface as an error. It would surface as an absence, which nobody can spot in a finished table.

### 4.2 A pattern of hesitation counts without a named garment — `pattern`

v0.1 requires a specific item to exclude vague grumbling about the app. It also excludes someone describing how they behave across their whole wishlist — which is the project's subject, reported at a higher level.

**New wording:** the item requirement is met by *either* a specific item *or* an explicit reference to saved/wishlisted/cart items as a group. "Clothes" in general, the app, and the retailer still fail.

### 4.3 Order placed, then reversed — resolved explicitly

v0.1 does not distinguish these, and two batches happened to handle them consistently by luck.

- **Buyer cancelled it themselves** (changed their mind, price, doubt) → **counts**, `episode`. A reversed decision is a decision.
- **Platform cancelled it** (seller stock, fraud flag) → **does not count.** Nothing about the buyer's hesitation.

### 4.4 A one-off bad experience still does not count

A garment arriving badly made, with no stated repetition, no hedging and no workaround, stays **out**. Rule B's bar — *does this tell us something about the moment before buying?* — is what keeps B from becoming "things people dislike about Myntra", and one bad delivery does not clear it.

**Recorded as a deliberate rejection, not an oversight.** It is the one gap in `rule-gaps.md` this proposal declines to admit.

---

## 5. Scope: fashion only

An electronics item surfaced and was counted. The case study is Myntra fashion, and the corpus draws on general shopping subreddits, so this will recur.

**New line:** the item must be fashion — clothing, footwear, accessories, bags, jewellery. Beauty counts only when the hesitation is about the product itself. Electronics, appliances, groceries and home goods **do not count**, however good the hesitation. Mark `no` and name the category in the reason.

---

## 6. Not a rule problem — logged so the rule doesn't take the blame

Two rejections happened because a reply's item lived in a **parent comment that was never collected**. The hesitation language was explicit; the item was unrecoverable.

No wording fixes this. Collecting Reddit replies together with their parent comments does. It belongs in the collection design, and it is the second reason — after yield — to pull Reddit again.

---

## 7. Output required per item — five columns

| Column | Values |
|---|---|
| `item_id` | copied exactly from the input |
| `strict` | `yes` / `no` — Rule A |
| `inclusive` | `yes` / `no` — Rule B. Anything `yes` under A is automatically `yes` here |
| `basis` | one of `episode` `anticipated` `pattern` `seeking` `reported` `advice` — or `none` when both verdicts are `no` |
| `reason` | 15 words maximum, plain English, why |

No other columns. No commentary, no summary of the batch, no reordering of rows.

---

## 8. What adopting this costs

**Everything already filtered has to be re-run.** 679 items — all 529 Reddit and the 150 app-store — were judged against v0.1. Mixing v0.1 and v0.2 verdicts in one table would make the batches non-comparable, which is the thing the blank-context design exists to prevent.

**Both sets of counts get published.** The v0.1 count and the v0.2 count, side by side. The difference between them is not an embarrassment to be smoothed over — it is a statement of how much the answer depended on where the line was drawn, which is exactly what a reader should want to know and rarely gets told.

**Cost to re-run:** 14 batches, the same work already done once.
