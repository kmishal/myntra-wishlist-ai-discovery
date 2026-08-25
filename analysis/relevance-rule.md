# Relevance rule — v0.2.1 (ADOPTED 21 Aug 2026, amended 22 Aug 2026)

**Status:** operative. Every batch from this date forward is judged against this file and nothing else.

**Amendment log.** v0.2.1 fixes two things found in the first wave of 250 items, both places where the rule was silent and two independent runs answered differently. Neither loosens or tightens what the project is looking for — they state what was already implied by the `basis` table but never written in the test itself.

**This file is self-contained on purpose.** A filter run reads it with no memory of any other batch and no knowledge of the project's history, so it must be a complete rule rather than a list of changes. The reasoning behind the differences from v0.1 lives in `relevance-rule-v0.2.md`; the previous rule is archived at `relevance-rule-v0.1.md` and is still cited by `bakeoff/review.md` and by 679 verdicts made under it.

**What this file is for.** It defines what counts as an item worth coding, and what doesn't. It is written before anything runs, in plain English, and it gets published in full at the end. If we filtered first and wrote the rule afterwards, the rule would just be a description of whatever we happened to keep.

---

## 1. What we are looking for

**A person wanted a specific item, and something got in the way of buying it.**

Three things have to be true:

1. **A specific item** — a dress, a pair of shoes, a jacket. **Or** an explicit reference to their saved, wishlisted or cart items *as a group*. Not "clothes" in general, not the app, not the retailer.
2. **They wanted it** — they liked it, saved it, put it in the cart, kept going back to it, or were about to buy.
3. **Something interfered** — they hesitated, delayed, checked elsewhere, asked someone else's opinion, bought a different one, or dropped it.

**The person who wanted the item need not be the writer.** A comment reporting someone else's hesitation, or giving advice that reveals the doubt a shopper faces, counts — recorded as `reported` or `advice` so it can be separated from first-hand accounts later. Without this line the test above reads as first-person only, which contradicts the `basis` table further down; two runs in the first wave split on exactly that, one passing *"wait for the sale"* advice and one rejecting it.

The blocker itself is **not named in this rule on purpose.** We do not list "size", "price", "quality", "authenticity" or any other driver here. Deciding in advance which blockers count would mean the drivers we report are the ones we searched for, not the ones the data has.

---

## 2. Two rules, not one

Phase 0 measured that where this line is drawn changes the project's size by roughly 2.5×. So every item gets judged twice, on two separate questions.

### Rule A — Strict: pre-purchase hesitation

**Counts if:** the text describes the hesitation itself, before or instead of buying.

- *"Been eyeing this jacket for weeks, can't decide if it'll fit."*
- *"Had it in my cart, closed the app, still haven't bought it."*
- *"Wanted it but went to the store to try it on first."*
- *"Almost ordered but the reviews scared me off."*

### Rule B — Inclusive: strict, plus post-purchase evidence of pre-purchase doubt

**Also counts if:** the person bought it, it went wrong, and the text shows the uncertainty that a buyer *would have faced beforehand*.

- *"Ordered 3 sizes because you can never tell with their sizing."* — the hedging behaviour is the evidence.
- *"Looked nothing like the photo, third time this has happened."* — establishes a known, repeated uncertainty.
- *"Now I always check the reviews for fit before ordering."* — a stated workaround.

**Why B is defensible:** a post-purchase failure is direct evidence of the uncertainty a shopper carries into the decision. **Why B is risky:** taken loosely it becomes "things people dislike about Myntra", which is a different project. The test for B is always — *does this tell us something about the moment before buying?* If it is only a complaint about what happened after, it fails.

---

## 3. What does not count, under either rule

| Not relevant | Even though it looks close |
|---|---|
| Delivery, shipping, courier, late orders, packaging — **as an experience of them** | It happened, after the decision to buy |
| Returns, refunds, exchange process, money not received — **as an experience of them** | Same — post-decision |
| App crashes, login problems, payment failures, slow loading | An obstacle to *using the app*, not to *choosing an item* |
| Customer service, call centre, escalation experiences | Not about the item |
| Generic praise or generic ranting with no item | *"Great app"*, *"worst experience ever"* |
| Coupon hunting, sale-date questions, referral codes | Deal-seeking with no item they already wanted |
| Selling, reselling, thrift, or business questions | Not a shopper deciding |
| A one-off bad item, with no repetition, hedging or workaround stated | *"This shirt arrived badly stitched"* alone does not tell us about the moment before buying |
| **Non-fashion items** — electronics, appliances, groceries, home goods | However good the hesitation. Mark `no` and name the category in the reason |

Fashion means clothing, footwear, accessories, bags and jewellery. **Beauty, haircare and personal care count** when the hesitation is about the product itself — shampoo, skincare, makeup and hair tools are all in. They are tagged `beauty_sub` at collection and can be removed from any count later, so admitting them costs nothing and rejecting them would lose the data permanently.

**Borderline calls, resolved:**

- *"Waiting for the sale to buy it"* → **counts.** They chose an item and delayed. Price is a driver we will discover, not a rule we wrote.
- *"Item was out of stock in my size"* → **counts.** They wanted a specific item and could not buy it.
- *"Delivery took 2 weeks so I cancelled"* → **does not count.** It happened; the interference is logistics, after the purchase decision.
- *"Not ordering, their delivery takes forever"* → **counts.** No purchase happened. The *anticipation* is what stopped them.
- *"About to order but what's the deal with their return policy?"* → **counts.** Same reason — the worry precedes the decision.
- *"Cheaper on Ajio so I bought there"* → **counts.** Diverted to another retailer — that is an outcome the severity ladder names.
- **Buyer cancelled their own order** (changed their mind, price, doubt) → **counts.** A reversed decision is still a decision.
- **The platform cancelled the order** (seller stock, fraud flag) → **does not count.** Nothing about the buyer's hesitation.
- Hinglish and mixed-script text is judged on the same rules. Language is never a reason to reject.

---

## 4. The `context` column, when present

Some items arrive with a `context` column holding the parent comment or the post title from the same thread.

**Read it only to work out what "this", "it" or "them" refers to.** The verdict is about the item's own text. Context is never the evidence — if the hesitation lives entirely in the context and not in the item, that is the *other* person's hesitation, and this item does not pass on its own account.

---

## 5. When you genuinely cannot tell

Mark it **no** and say why in one line. A rejected borderline item is recoverable — we read 30 rejects at the gate and loosen the rule if real hesitation is being lost. An item waved through on a guess is not recoverable: it silently inflates the denominator every published percentage divides by.

---

## 6. Output required per item

| Column | Values |
|---|---|
| `item_id` | copied exactly from the input |
| `strict` | `yes` / `no` — Rule A |
| `inclusive` | `yes` / `no` — Rule B. Anything `yes` under A is automatically `yes` here |
| `basis` | why it counted — see the table below. `none` when both verdicts are `no` |
| `reason` | 15 words maximum, plain English, why |

### The `basis` values

Take the **first** row that matches.

| `basis` | Means |
|---|---|
| `episode` | First-person, specific item, lived |
| `anticipated` | Not yet bought; the worry is about what happens *after* buying |
| `pattern` | Hesitation across their saved items generally, no single garment named |
| `seeking` | Actively asking others for reassurance before committing |
| `reported` | Someone else's hesitation, narrated by the writer |
| `advice` | General guidance that reveals the doubt, not a lived episode |

`episode` is the conservative core — on its own it reproduces the old v0.1 answer. Recording the others separately is what lets the final table be reported narrowly *and* broadly, with both published.

No other columns. No commentary, no summary of the batch, no reordering of rows.
