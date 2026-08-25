# Extraction rule — v1.0 (Phase 2, step 9)

**Status:** operative. Every extraction batch is done against this file and nothing else.

**This file is self-contained on purpose.** An extraction run reads it with no memory of any other batch and no knowledge of the project's history, so it has to be a complete instruction rather than a list of changes. Written before anything runs; published in full at the end.

**What this step is for.** The 333 items that passed the relevance filter are *comments*. What gets counted downstream is *blockers* — distinct reasons a purchase stalled. One comment can carry three of them, and if it stays as one row, two of them vanish from every count that follows.

---

## 1. What you are extracting

**A blocker is one distinct reason the person hesitated, delayed, checked elsewhere, bought something else, or didn't buy.**

Extract it in the person's own terms. Record the exact words it came from.

## 2. The rule that decides one blocker from two

**Would resolving one of them leave the other still standing?**

- *"It's overpriced and I've stopped trusting their size chart."* → **two.** Cut the price and the sizing doubt is untouched.
- *"It's expensive, like ridiculously expensive for what it is."* → **one.** Said twice, not two reasons.
- *"The fabric looked synthetic in the reviews and the photos are always misleading anyway."* → **two.** Different doubts, different fixes.
- *"Waiting for the sale because I can't justify ₹4,000 right now."* → **one.** Waiting for the sale *is* the price reason.

When you genuinely cannot separate them, extract **one** and say so in the note. An over-split invents a blocker the person never had; an under-split loses one they did. Of the two, inventing is worse — a fabricated row inflates a driver's count and nothing downstream can detect it.

## 3. Do not name a category

**Never label a blocker `size`, `price`, `quality`, `authenticity`, `trust`, or any other bucket.** Restate what the person said, in their words, and stop.

This is not a style preference. The driver list is supposed to emerge in Phase 3 from reading the text. If extraction hands Phase 3 a pre-labelled list, the codebook only ratifies whatever this step invented, and the project can no longer claim its drivers came from the data.

Right: `couldn't tell if the fabric was cotton or synthetic`
Wrong: `quality concern` · `fabric doubt (quality)` · `QUALITY`

## 4. What is not a blocker

| Not a blocker | Why |
|---|---|
| The item itself ("a black kurta") | That's what they wanted, not what stopped them |
| The retailer, the app, the price *level* alone | A blocker is a reason, not a subject |
| What happened after they bought | Post-decision experience. The pre-purchase doubt it reveals **is** extractable — the delivery delay is not |
| General annoyance with no reason attached ("this app is useless now") | No reason stated, nothing to count |
| The outcome ("so I didn't buy it") | That's the result of the blocker, not the blocker |

An item can legitimately yield **zero** blockers — it passed the filter on a hesitation the writer never explained. Record it with `blocker_count = 0` and a one-line note. Do not manufacture one.

## 5. Whose blocker is it

**The person hesitating does not have to be the writer.** This is the single most common way this step goes wrong. A comment giving advice, or reporting someone else's doubt, carries a real blocker and is extracted like any other — tagged `other`.

*"You might get it on a better discount at Myntra sale, keep an eye out"* is a price blocker. *"In case you don't know your shade, they do have minis"* is a shade-uncertainty blocker. Neither writer is describing their own hesitation, and both count.

Asking *"does the writer state their own hesitation?"* is the wrong test and will empty out roughly a third of the batch.

Some items report someone else's hesitation, or give advice that reveals a shopper's doubt. Both are in scope. Mark the `whose` column:

- `self` — the writer's own hesitation
- `other` — someone else's, reported or being advised

Advice example: *"Ordering from Myntra/Ajio only if they have a return policy"* → blocker `can't tell if the seller is genuine`, whose = `other`.

## 5b. The `context` column

Some rows carry a `context` column holding the parent comment or post title from the same thread. **Use it only to work out what "this", "it" or "them" refers to.** The blockers you extract must come from the item's own text. If a blocker exists only in the context and not in the item, it is someone else's and you do not extract it here.

Never take the `span` from the context. The span is always verbatim from the item's own `text`.

## 6. Cap: maximum 4 blockers per item

A 2,000-word Reddit rant can plausibly yield eight. Four is the ceiling. Take the most clearly stated ones — those where the person's own words name the reason. If you hit the cap, set `cap_hit = yes` so the count of capped items can be reported.

## 7. Output — exactly seven columns

Write one row per blocker to the path named in the request.

| Column | Values |
|---|---|
| `mention_id` | `<item_id>-m1`, `-m2`, … in the order they appear in the text |
| `item_id` | Copied exactly from the input |
| `span` | The **verbatim words** the blocker came from. Copy-paste, never paraphrase. This is what makes the published audit trail clickable |
| `restatement` | The blocker in plain English, 15 words max, the person's own terms, no category |
| `whose` | `self` / `other` |
| `cap_hit` | `yes` on every row of an item that hit the four-blocker cap, otherwise `no` |
| `note` | Only when something needed a judgement call, or when an item yielded zero blockers. Blank otherwise |

For a zero-blocker item, write **one** row: `mention_id` = `<item_id>-m0`, `span` and `restatement` blank, `note` explaining what the item had instead.

Rows stay in input item order. No extra columns, no summary row, no commentary in the file.

## 8. Hard rules

- **Never invent an `item_id`.** Every `item_id` in the input appears in the output at least once.
- **Never edit the `span`.** No tidying, no spelling correction, no translation. Hinglish stays Hinglish.
- **One blocker, one row.** Do not pack two reasons into one restatement with "and".
- **Do not read any other project file.** Not the architecture doc, not another batch's output. This rule and the batch are the whole input — anything else makes this batch non-comparable to the others.
- **Do not re-judge relevance.** These items already passed a filter. If one looks irrelevant to you, extract what blockers it has, or record zero, and note it. Do not drop the row.

## 9. Report when done

Row count in, blocker rows out, how many items yielded zero, how many hit the cap, and the `self` / `other` split. Nothing else.
