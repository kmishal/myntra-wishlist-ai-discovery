# Relevance rule — v0.1 (DRAFT, for the model bake-off)

**Status:** draft. Not frozen. This version exists so two models can be compared against an identical rule; the strict-vs-inclusive decision is still open and the bake-off is what informs it.

**What this file is for.** It defines what counts as an item worth coding, and what doesn't. It is written before anything runs, in plain English, and it gets published in full at the end. If we filtered first and wrote the rule afterwards, the rule would just be a description of whatever we happened to keep.

---

## 1. What we are looking for

**A person wanted a specific item, and something got in the way of buying it.**

Three things have to be true:

1. **A specific item** — a dress, a pair of shoes, a jacket. Not "clothes" in general, not the app, not the retailer.
2. **They wanted it** — they liked it, saved it, put it in the cart, kept going back to it, or were about to buy.
3. **Something interfered** — they hesitated, delayed, checked elsewhere, bought a different one, or dropped it.

The blocker itself is **not named in this rule on purpose.** We do not list "size", "price", "quality" or any other driver here. Deciding in advance which blockers count would mean the drivers we report are the ones we searched for, not the ones the data has.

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
| Delivery, shipping, courier, late orders, packaging | It happens after the decision to buy |
| Returns, refunds, exchange process, money not received | Same — post-decision |
| App crashes, login problems, payment failures, slow loading | An obstacle to *using the app*, not to *choosing an item* |
| Customer service, call centre, escalation experiences | Not about the item |
| Generic praise or generic ranting with no item | *"Great app"*, *"worst experience ever"* |
| Coupon hunting, sale-date questions, referral codes | Deal-seeking, not hesitation over a chosen item |
| Selling, reselling, thrift, or business questions | Not a shopper deciding |

**Borderline calls, resolved:**

- *"Waiting for the sale to buy it"* → **counts.** They chose an item and delayed. Price is a driver we will discover, not a rule we wrote.
- *"Item was out of stock in my size"* → **counts.** They wanted a specific item and could not buy it.
- *"Delivery took 2 weeks so I cancelled"* → **does not count.** The interference is logistics, after the purchase decision.
- *"Cheaper on Ajio so I bought there"* → **counts.** Diverted to another retailer — that is an outcome the severity ladder names.
- Hinglish and mixed-script text is judged on the same rules. Language is never a reason to reject.

---

## 4. When you genuinely cannot tell

Mark it **no** and say why in one line. A rejected borderline item is recoverable — we read 30 rejects at the gate and loosen the rule if real hesitation is being lost. An item waved through on a guess is not recoverable: it silently inflates the denominator every published percentage divides by.

---

## 5. Output required per item

| Column | Values |
|---|---|
| `item_id` | copied exactly from the input |
| `strict` | `yes` / `no` — Rule A |
| `inclusive` | `yes` / `no` — Rule B. Anything `yes` under A is automatically `yes` here |
| `reason` | 15 words maximum, plain English, why |

No other columns. No commentary, no summary of the batch, no reordering of rows.
