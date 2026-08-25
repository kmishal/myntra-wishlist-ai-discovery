# Codebook — DRAFT (not frozen)

Derived by open-coding the 150-mention stratified sample in `analysis/coding-sample.md`,
drawn from `analysis/mentions.csv` (n=435). No driver list was assumed before reading.

**Status: draft. Do not classify against this file.** It needs human review, then it gets
frozen as `analysis/codebook.md`. Nothing in Phase 4 runs until that happens.

Reads alongside: `docs/open-decisions.md` C1 (the severity ladder, fixed and not
re-definable here) and `analysis/extraction-rule.md` (what a mention is).

---

## The severity ladder — fixed, restated here for reference

Set in `docs/open-decisions.md` C1. **This codebook does not redefine it.** What each
driver entry adds is what the three levels look like *for that driver*.

| Level | What happened to the purchase |
|---|---|
| **Delayed** | Still wants it. Postponed, not abandoned. |
| **Diverted** | Bought it, but somewhere else. |
| **Dropped** | The purchase died. |
| **`not_stated`** | The text does not say what happened next. |

**The `not_stated` rule, restated verbatim in every entry below: no outcome in the
text means no severity.** Inferring an outcome from tone is the failure this bucket
exists to prevent. A furious review is not evidence of Dropped.

Two things that are **not** severity levels:

- **Off-platform checking is a workaround, not a diversion.** "Went to the shop to try
  the size, then ordered on Myntra" is a sale that happened after a detour — flag
  `is_workaround`, leave severity on what the text says about the purchase. Only
  "bought it on Ajio instead" is Diverted.
- **Being annoyed is not an outcome.** See `not_stated`.

---

## Fields every coded mention carries

| Field | Values |
|---|---|
| `driver` | One of the 14 below, or `other` |
| `severity` | `delayed` / `diverted` / `dropped` / `not_stated` |
| `confidence` | `high` / `medium` / `low` |
| `category` | `fashion` / `beauty` / `both` / `unclear` — **new**, see note below |
| `is_workaround` | `yes` / `no` — did they describe a way around the problem |
| `constraint_flag` | Inherited from the driver, not judged per mention |

**On `category`:** the corpus is 38% beauty-only against 34% fashion-only, and the
brief asks about fashion products. Tagging the category on every mention lets Phase 5
publish a fashion-only headline with the full-corpus count alongside it, rather than
forcing the choice now. Judge it off what the mention is about, not the retailer.

---

## The drivers

Fourteen. That is more than a 435-mention corpus can comfortably support, and it is
deliberate — the review step below is where the list gets cut, and cutting on evidence
beats guessing narrow. Counts are my tally from the 150-mention sample and are
`[approximate]` — they indicate weight, not measurement.

---

### 1. Size & fit uncertainty

**Definition:** cannot tell whether the item will fit their body before it arrives.

**What counts:** not knowing which size to order; size charts that don't match reality
or don't match shop sizes; the same nominal size fitting differently across brands or
across items; fit being wrong in a specific way (tight on hips, wrong length).

**What doesn't count:**
- The right size being sold out → **Availability gap (5)**.
- The wrong size being *sent* when the right one was ordered → **Fulfilment track record (11)**.
- Not knowing what shade or colour suits them → **Appearance-on-me uncertainty (2)**.

**Examples (real):**
- `apple-13780902250-m1` — *"size chart is not the same as what is available in Brick and Mortar shops"*
- `reddit-oxw9dc1-m1` — *"sizing was always so random for me. One top would fit perfectly and another in the same size would be completely off"*

**Constraint flag:** in-bounds. Solvable by reducing uncertainty — better measurements,
fit feedback, per-brand sizing — with no discounting involved.

**Severity, worked for this driver:**
- **Delayed** — `reddit-jaha9do-m2`, *"I'm planning to lose weight this summer and this will be my prize"* — the purchase waits on the body, not on the item
- **Diverted** — `reddit-mbam4g6-m1`, *"I buy online only but try in store"* — buys elsewhere in practice
- **Dropped** — `play-2166e117-38b3-4c78-8940-558dc569a8b3-m2`, *"I cancelled the order because of a size issue."*
- **`not_stated`** — no outcome in the text means no severity. `apple-13792064489-m1`, *"the fit wasn't exactly right for me"*, says nothing about what happened next.

---

### 2. Appearance-on-me uncertainty

**Definition:** cannot tell how the item will look *on them specifically* — their skin,
undertone, colouring, body — from what the listing shows.

**What counts:** shade or colour matching to skin/lips/undertone; whether a colour suits
them; needing to swatch or try on to know; "it looked different on me than in the photo."

**What doesn't count:**
- The item not matching its own photo, for anyone → **Listing can't be trusted (3)**.
- Whether it will physically fit → **Size & fit uncertainty (1)**.
- Nothing in the range suiting their taste → **Assortment mismatch (13)**.

**Examples (real):**
- `reddit-miqicah-m1` — *"undertone matters alot, and it's not clear in pics and videos"*
- `reddit-lg67hiz-m2` — *"this is the second last shade, and it's a brightening concealer on me"*

**Constraint flag:** in-bounds. Virtual try-on, on-skin swatches and shade-finders all
reduce this without touching price.

**Severity, worked for this driver:**
- **Delayed** — `reddit-jml5cz7-m2`, *"I just need to figure out the shade suitable for me"* — still intends to buy
- **Diverted** — **no real example in all 435 mentions.** Would need the text to say the buyer bought this item somewhere else because they could judge the colour there. Store shade-matching followed by an online order is a **workaround**, not a diversion (C1). None does. Do not assign this level on inference.
- **Dropped** — `reddit-lg67hiz-m3`, *"I used to avoid blush because it was \"too sweet\""* — avoided the category for years over how it landed on her
- **`not_stated`** — no outcome in the text means no severity. `reddit-midqic2-m1`, *"Could you provide swatch if you own them?"*, is a question with no aftermath.

---

### 3. Listing can't be trusted

**Definition:** the photos, swatches or description don't represent the actual item —
so the listing itself is not reliable evidence for anyone.

**What counts:** "different from the picture"; misleading swatches; descriptions that
don't match what arrives; photos that flatter the product.

**What doesn't count:**
- The listing being accurate but the item not suiting *them* → **Appearance-on-me (2)**.
- The item being fake rather than merely misrepresented → **Authenticity doubt (4)**.
- The item being poorly made → **Quality & durability doubt (6)**.

**Examples (real):**
- `reddit-oy2m2m6-m1` — *"ordered 5 things and 3 were totally different from the pics"*
- `reddit-j2ihc03-m1` — *"The swatches on Nykaa are misleading so be careful"*

**Constraint flag:** in-bounds. Photo standards, user photos and accurate swatches are
information fixes.

**Severity, worked for this driver:**
- **Delayed** — `reddit-mavwu42-m1`, *"the brand swatches are not good, check on YouTube and their insta as well"* — the buy waits on evidence from outside the listing. Also flag `is_workaround`
- **Diverted** — **no real example in all 435 mentions.** Would need the text to say the buyer bought elsewhere because this listing could not be trusted. None does. Do not assign this level on inference.
- **Dropped** — **no real example in all 435 mentions.** Would need the text to say the buyer abandoned the purchase because the listing misrepresented the item. None does. Do not assign this level on inference.
- **`not_stated`** — no outcome in the text means no severity. `play-95e64e5f-0b59-479f-836c-8b5455fdd163-m2`, *"dresses are also different from picture"*, records a pattern with no stated consequence.

---

### 4. Authenticity doubt

**Definition:** suspects the item is fake, a replica, or not the brand it claims to be.

**What counts:** "fake", "duplicate", "replica", "first copy"; doubting a seller is
genuine; a discount so large it reads as suspicious.

**What doesn't count:**
- A genuine item that is simply badly made → **Quality & durability doubt (6)**.
- A genuine item that doesn't match its photo → **Listing can't be trusted (3)**.
- Doubting the *retailer's* service rather than the product → **Fulfilment track record (11)**.

**Examples (real):**
- `apple-11320199248-m1` — *"In the name of branded products they sell fake products"*
- `reddit-k36il2v-m1` — *"No wonders myntra is giving such huge discounts on it"*

**Constraint flag:** in-bounds. Seller verification and authenticity guarantees are
trust fixes, not price fixes.

**Severity, worked for this driver:**
- **Delayed** — `reddit-nfelye8-m3`, *"wait for it to come to a legit website like tira or Nykaa before wasting money"*
- **Diverted** — `reddit-jmh4d3h-m1`, *"if you don't find it genuine, i would suggest ordering from Myntra/Ajio only"* — routes the purchase to a retailer they trust
- **Dropped** — **no real example in all 435 mentions.** Would need the text to say the buyer abandoned the purchase over the doubt. `reddit-k36il2v-m1` comes closest and still stops at the hesitation. None does. Do not assign this level on inference.
- **`not_stated`** — no outcome in the text means no severity.

---

### 5. Availability gap

**Definition:** the item, or the specific size or shade they want, is out of stock,
delisted, discontinued, or not findable at all.

**What counts:** out of stock; "can't find it"; discontinued; never restocked; the
exchange size unavailable; not launched in India; wishlist items that went out of stock.

**What doesn't count:**
- Being unsure which size to order when sizes are available → **Size & fit (1)**.
- The range containing nothing they like, though items are in stock → **Assortment mismatch (13)**.

**Examples (real):**
- `reddit-j2oor35-m1` — *"Just checking if some out of products on my wishlist come back in stock!"*
- `reddit-ovtgvwi-m1` — *"ever since I finished it I have never seen the product in stock ever esp this shade"*

**Constraint flag:** in-bounds. Restock alerts, better inventory signalling and
substitute suggestions are all non-monetary.

**Severity, worked for this driver:**
- **Delayed** — `reddit-j2oor35-m1` — explicitly waiting for a restock
- **Diverted** — `reddit-maduf3i-m1`, *"again OOS but this is a similar one"* — moves to an alternative
- **Dropped** — `reddit-l6nby6d-m1`, *"I have still not found a good and affordable replacement for this shade"*
- **`not_stated`** — no outcome in the text means no severity. `reddit-o3hn6d1-m1`, *"it's out of stock unfortunately"*, reports a fact only.

---

### 6. Quality & durability doubt

**Definition:** doubts the item is well made or will last — fabric, finish, formula,
construction.

**What counts:** poor fabric or material; fading, shedding, thinning; formula
performance; a brand's quality being inconsistent or having declined; items arriving
visibly used or untagged, where that is read as a quality signal.

**What doesn't count:**
- The item being counterfeit → **Authenticity doubt (4)**.
- The item not matching its listing photo → **Listing can't be trusted (3)**.
- Quality being fine but the price feeling too high → **Value doubt (8)**.

**Examples (real):**
- `reddit-n6fmujx-m3` — *"Almost all of the trousers and pants are flat jersey which is very thin and gives your panty shape"*
- `reddit-j2whj50-m1` — *"i recently bought a Black Jean from US Polo and it kinda faded quickly"*

**Constraint flag:** in-bounds. Fabric detail, quality standards and durability
information are all non-monetary.

**Severity, worked for this driver:**
- **Delayed** — **no real example in all 435 mentions.** Would need the text to say the buyer postponed while waiting for evidence the item would last. None does. Do not assign this level on inference.
- **Diverted** — `reddit-j765l1l-m1`, *"You wont get levi's quality from urbanic"* — steers the purchase to another brand
- **Dropped** — `play-60408f0b-b785-46d9-b264-d3a2f026fdac-m1`, *"out of them only 2 products were found good and the rest were bad"*
- **`not_stated`** — no outcome in the text means no severity. `play-8f6fcd69-7d7d-46d4-9daa-28fb551be2dc-m1`, *"Product quality is pathetic"*, is a verdict with no stated next step.

---

### 7. Waiting for a better price

**Definition:** wants the item, and is deliberately holding the purchase until a sale,
discount, coupon or price drop.

**What counts:** waiting for a named sale; wishlisting *in order to* catch a discount;
"buy when it goes on sale"; leaving it in the cart hoping the price falls.

**What doesn't count:**
- Thinking it is overpriced full stop, with no waiting described → **Value doubt (8)**.
- Not having the money at all → **Affordability (9)**.
- The price rising between wishlist and cart → **Value doubt (8)**, as a trust problem.

**Examples (real):**
- `reddit-jijn3td-m1` — *"their June-July sale is the biggest along with Pink Friday. If so I want to wait until then"*
- `reddit-ml0lx7b-m1` — *"make a wishlist and buy when that brand you want goes on sale"*

**Constraint flag:** **out-of-bounds.** The stated ask is a lower price, and the brief
forecloses monetary incentives. It stays in the ranked table, struck through, because
its volume is itself a finding.

**Severity, worked for this driver:**
- **Delayed** — the default shape of this driver. `reddit-jaqxh7t-m1`, *"Sure, I'll buy during the offers"*
- **Diverted** — `reddit-lr2elz8-m1`, *"you can get much cheaper from Amazon"*
- **Dropped** — **no real example in all 435 mentions.** Would need the text to say the wait ended in abandonment. Nobody narrates this — the driver is a delay by definition, and a Dropped here should be treated as suspicious. None does. Do not assign this level on inference.
- **`not_stated`** — no outcome in the text means no severity.

---

### 8. Value doubt

**Definition:** cannot tell whether the item is worth its price — not that they can't
afford it, and not that they are waiting for a sale.

**What counts:** "overpriced"; cheaper elsewhere for the same thing; unsure whether the
premium version justifies the gap; steep shipping tipping the total; a price that rises
between wishlist and cart, which is a value *and* trust problem.

**What doesn't count:**
- Deliberately waiting for a discount → **Waiting for a better price (7)**.
- No money available right now → **Affordability (9)**.
- Doubting the item is genuine → **Authenticity doubt (4)**.

**Tiebreaker against driver 7 — apply this mechanically.** The boundary test found that
7 and 8 share almost all their vocabulary: *expensive*, *worth it*, *price*, *sale*.
The rule is not a judgement call:

> **If the text mentions waiting, a sale, a discount, a coupon or a price drop in any
> form, the driver is 7 — even if it also calls the item overpriced.** Driver 8 applies
> only when a price verdict is given and **no wait of any kind is described.**

*"CT is not worth the price"* (`reddit-lbi7l65-m1`) → 8, no wait mentioned.
*"if it's not on discount currently just wait for a week or two"* (`reddit-jyu8r8a-m1`)
→ 7, despite being a statement about value.

**Examples (real):**
- `apple-13131785063-m1` — *"the price was clearly showing as ₹5,499. But the moment I tried adding them to my cart, the price jumped to ₹6,999"*
- `reddit-jugrbm0-m3` — *"the expiry date shown on the website was 2023 September or something. What's the use of paying a full price then"*

**Constraint flag:** **in-bounds.** This is the split spec §3 asks for: "can't discount"
is out of bounds, but "can't tell if it's worth the price" is an information problem.
Keeping 7 and 8 apart is the whole point of separating them.

**Severity, worked for this driver:**
- **Delayed** — **no real example in all 435 mentions.** Would need the text to say the buyer postponed specifically while weighing whether the price was justified. None does. Do not assign this level on inference.
- **Diverted** — `apple-12431488167-m1`, *"I got better deal on another website so I cancelled it from Myntra and ordered from elsewhere"*
- **Dropped** — `apple-11708513482-m4`, *"a flat sandal I ordered but I cancelled it cause I thought it was too overpriced"*
- **`not_stated`** — no outcome in the text means no severity. `reddit-mw9a1l6-m1`, *"the shipping is a bit hefty"*, names a cost, not a decision.

---

### 9. Affordability

**Definition:** wants it, and cannot spend the money right now. A personal-circumstance
constraint, not a judgement about the item.

**What counts:** explicit budget limits; money problems; "can't afford it this month".

**What doesn't count:**
- Thinking the item is poor value → **Value doubt (8)**.
- Waiting for a sale, where the item is affordable but they'd rather pay less → **Waiting for a better price (7)**.

**Examples (real):**
- `reddit-jeojpow-m1` — *"cork sandals are on my wishlist but can't buy now bc of budget"*
- `play-963300e6-e6d0-470b-96e5-c40515a41379-m1` — *"I am cancelling meny item form My health issues and money problem"*

**Constraint flag:** **out-of-bounds.** Nothing the product can do without discounting.
Reported for honesty about the denominator, struck through in the table.

**Severity, worked for this driver:**
- **Delayed** — `reddit-jeojpow-m1` — sits on the wishlist for later
- **Diverted** — **no real example in all 435 mentions.** Would need the text to say the buyer bought a cheaper equivalent elsewhere because of the budget. None does. Do not assign this level on inference.
- **Dropped** — `play-963300e6-e6d0-470b-96e5-c40515a41379-m1` — the order is cancelled
- **`not_stated`** — no outcome in the text means no severity.

---

### 10. Not enough trustworthy information

**Definition:** wants to decide and cannot, because the information available is thin,
absent, untrustworthy, or doesn't let them compare two options.

**What counts:** too few reviews; reviews that read as paid or sponsored; needing a
detail nobody states; a product reformulated with no note of what changed; being stuck
between two specific options; ingredient or spec questions with no answer on the page.

**What doesn't count:**
- Information that exists but is *wrong* → **Listing can't be trusted (3)**.
- Specifically not knowing how it will look on them → **Appearance-on-me (2)**.
- Specifically not knowing the fit → **Size & fit (1)**.

**Examples (real):**
- `reddit-jmgls97-m1` — *"I found some on myntra and ajio but they do not have enough reviews, so I'm really skeptical"*
- `reddit-n58t8p6-m1` — *"honestly, everything feels like an ad these days"*

**Constraint flag:** in-bounds. Review depth, verified reviews and comparison tools are
information fixes.

**Severity, worked for this driver:**
- **Delayed** — `reddit-llyxhqi-m1`, *"wanted to ask if I should go for MAC prime + fix or the MAC setting spray"* — the decision is open, not abandoned
- **Diverted** — `reddit-l6mjgbl-m1`, *"that's when it lost the effectiveness. This was before I could buy it so I purchased the 92 all in one cream"* — bought a different version instead
- **Dropped** — `play-92297938-cddc-4bba-9710-aba218131df8-m1`, *"I Just ordered one kurta set and cancelled because of poor ratings"*
- **`not_stated`** — no outcome in the text means no severity. `reddit-jq8o7bg-m1`, *"Does tge mattereific lipstick lasts more than nykaa and faces"*, is an unanswered question.

---

### 11. Fulfilment track record

**Definition:** past orders arriving wrong, used, incomplete or damaged has made
ordering feel like a gamble — so the doubt attaches to the *retailer*, not the item.

**What counts:** wrong item or wrong size sent; parts missing; visibly used or untagged
goods; repeated failures across orders; "it's a gamble what turns up".

**What doesn't count:**
- The item being as described but poorly made → **Quality & durability doubt (6)**.
- Problems getting money back afterwards → **Return safety net unreliable (12)**.
- Slow delivery on its own — **not a driver at all.** Delivery speed is a
  post-purchase service complaint and was excluded by the relevance rule; mark `other`.

**Examples (real):**
- `apple-8214734432-m1` — *"I recieved wrong product three times in a row now"*
- `play-a2246238-b7af-47bd-8edc-2a30436c5388-m3` — *"used has well, the tag was off"*

**Constraint flag:** in-bounds. Operational, not monetary.

**Severity, worked for this driver:**
- **Delayed** — **no real example in all 435 mentions.** Would need the text to say the buyer paused ordering pending an improvement in service. None does. Do not assign this level on inference.
- **Diverted** — **no real example in all 435 mentions.** Would need the text to say the buyer moved their orders to another retailer. `reddit-l6l5suy-m2`, *"I have stopped buying Shoes from Ajio just for this"*, stops short of saying where they buy now. None does. Do not assign this level on inference.
- **Dropped** — `apple-6742051858-m2`, *"i have requested 3 times for the same but receive the sleeveless jacket always"*
- **`not_stated`** — no outcome in the text means no severity.

---

### 12. Return safety net unreliable

**Definition:** the thing that makes an uncertain purchase safe — being able to send it
back — cannot be relied on, so the uncertainty becomes a blocker instead.

**What counts:** return windows too short; returns refused or hard to raise; customer
care unreachable to start one; refunds not arriving or "subject to approval"; proof
requirements like unboxing videos; returning judged not worth the hassle; checking the
return policy *before* buying because they are unsure.

**What doesn't count:**
- The wrong item arriving in the first place → **Fulfilment track record (11)**.
- Return needed because the size was wrong — code the **reason they hesitated**
  (Size & fit, 1) unless the text is about the return process itself.

**Examples (real):**
- `apple-12668955996-m3` — *"They close the return window in just 2-3 days, making it nearly impossible for customers to raise a return request"*
- `reddit-lxpmt5k-m2` — *"not really worth the hassle of shipping them back"*

**Constraint flag:** in-bounds. Policy and process, no discounting required.

**Severity, worked for this driver:**
- **Delayed** — `apple-7896466385-m1`, *"even checked if return/exchange was available as I was not sure of the size"* — the check gates the purchase
- **Diverted** — `reddit-jmh4d3h-m1`, *"i would suggest ordering from Myntra/Ajio only if they have a return policy"* — routes to a retailer with a safety net
- **Dropped** — `reddit-lxpmt5k-m2` — the hassle kills the transaction
- **`not_stated`** — no outcome in the text means no severity.

---

### 13. Assortment mismatch

**Definition:** items are in stock and the listings are fine — nothing in the range is
what they actually want.

**What counts:** "nothing suits me"; searched several retailers and found nothing right;
close-but-not-exact matches; a category thinly stocked for their taste.

**What doesn't count:**
- A specific wanted item being sold out → **Availability gap (5)**.
- Finding it, but doubting its quality → **Quality & durability doubt (6)**.

**Examples (real):**
- `reddit-jargehb-m1` — *"when browsing online stores such as GIVA, AJIO, I really don't find something that suits my personality 100%"*
- `reddit-o80h457-m1` — *"I couldn't find any good lehenga in libas, koski and kalki"*

**Constraint flag:** in-bounds. Merchandising and discovery, not price.

**Severity, worked for this driver:**
- **Delayed** — `reddit-jik78u1-m1`, *"Most of the ones I saw weren't exactly what I wanted, and I'm really glad I held out"*
- **Diverted** — `reddit-m5h2nkx-m1`, *"I had to give up on singles and look for palettes now"*
- **Dropped** — `reddit-o80h457-m1` — the search ends with nothing bought
- **`not_stated`** — no outcome in the text means no severity.

---

### 14. Desire faded / wrong moment

**Definition:** they wanted it, and then stopped wanting it — or the moment for buying
it never arrived. Nothing about the item changed.

**What counts:** realising after a wait that they didn't need it; already owning
something close enough; the occasion passing; being too busy at the moment of decision;
buying it "for later" and later not coming.

**What doesn't count:**
- Waiting for the price to fall — the desire is intact → **Waiting for a better price (7)**.
- Not having the money → **Affordability (9)**.
- Nothing in the range being right in the first place → **Assortment mismatch (13)**.
- **The reason simply not being stated.** Silence is not faded desire. Use `other`.

**Examples (real):**
- `reddit-op2abaz-m1` — *"Many times you wait a day or two and realize you didn't even need that product"*
- `reddit-kt97442-m1` — *"i dont need another blush"*

**Constraint flag:** **out-of-bounds.** A wishlist that cools off is a property of how
people shop, not a defect the product can remove without pushing discounts or urgency —
both foreclosed. It stays visible in the table, struck through, because its size is the
finding: if the wanting reliably evaporates, that reframes what a wishlist is for.

**Severity, worked for this driver:**
- **Delayed** — **no real example in all 435 mentions.** Would need the desire to have faded *and* the purchase still be alive. Rare by definition; treat a Delayed here as suspicious.
- **Diverted** — **no real example in all 435 mentions.** Faded desire and a purchase elsewhere are close to contradictory. Do not assign.
- **Dropped** — `play-ed5a41ba-5b82-4cdf-81c9-8842c4e5d991-m1`, *"I didn't order it because at that moment I was a bit busy with my work"*
- **`not_stated`** — no outcome in the text means no severity.

---

### `other`

Use when no driver above fits. **Do not stretch a definition to avoid `other`** — the
`other` rate is checkpoint 2 in Phase 4 and it is diagnostic. A rate above ~10% means a
driver is missing or defined too narrowly, and that is worth knowing.

Known cases that belong in `other`, seen in the sample:

- **Ethical objection to the brand.** `reddit-ljd409o-m2` on SHEIN.
- **Unexplained.** `reddit-jikt5g6-m1`, *"I could not finalise buy as I wait till midnight
  to order"* — the reason is not stated and must not be invented.

---

## Boundary test — the confusable pairs

Run this before freezing, and again at every Phase 4 checkpoint.

| Pair | The line between them |
|---|---|
| **1 Size & fit** vs **2 Appearance-on-me** | Will it *fit* vs will it *suit*. Both are "how will this land on my body" — the split is physical dimensions vs colour and look. |
| **2 Appearance-on-me** vs **3 Listing can't be trusted** | Would anyone be misled (3), or only this person because of their own colouring (2)? |
| **7 Waiting for price** vs **8 Value doubt** | Is a *wait* described (7), or a verdict on worth (8)? No wait stated → 8. |
| **8 Value doubt** vs **9 Affordability** | Is the item too expensive (8), or is the wallet empty (9)? |
| **5 Availability gap** vs **13 Assortment mismatch** | Sold out (5), or in stock and wrong (13)? |
| **4 Authenticity** vs **6 Quality** | Not the real brand (4), or the real brand made badly (6)? |
| **7 Waiting for price** vs **14 Desire faded** | Do they still want it (7), or has the wanting gone (14)? |
| **10 Not enough info** vs **14 Desire faded** | Stuck choosing between options (10), or realising they need neither (14)? `reddit-n3kvyeg-m1`, *"tempted to get both but fear they are too similar"*, sits exactly on this line — it is **10**, because the purchase is still wanted. |

**Pairs 1/2 and 7/8 are the two most confusable.** They are the ones to pull five
mentions each for at the gate.

**Test run, 23 Aug 2026 — five mentions per driver, seed 7.**

- **1 vs 2: passed cleanly.** Every size mention was about physical dimensions, every
  appearance mention about colour or how it landed on the person. No item in the ten was
  genuinely ambiguous between the two.
- **7 vs 8: failed on first pass.** Two mentions that are plainly driver 7 —
  `reddit-j6wyk3g-m1` and `reddit-jyu8r8a-m1` — read as value complaints, because the two
  drivers use the same words. The definitions alone did not separate them.
  **Fixed by adding the mechanical tiebreaker in driver 8** rather than by rewording.
  Re-check this pair at every Phase 4 checkpoint; if it slips again, merging 7 and 8 is
  the honest response.

---

## Decisions taken at review — 23 Aug 2026

All five open questions were resolved by Kaustubh. Recorded here so the reasoning
survives into the deck's method section.

1. **Beauty is kept and tagged, not cut.** The corpus is 38% beauty-only against 34%
   fashion-only, and the brief asks about fashion products. Every mention carries a
   `category` value, and Phase 5 publishes a fashion-only headline with the full-corpus
   count beside it. Same logic Phase 2 used for the strict-vs-inclusive rule: measure
   both, choose on real counts. **Consequence to hold in view:** if the fashion-only
   subset lands under ~200 mentions, the segment × driver breakdown will not carry
   percentages and Phase 5's gate applies.

2. **"Desire faded / wrong moment" is driver 14**, flagged out-of-bounds. It answers the
   brief's question on what causes postponement directly, and a wishlist whose wanting
   evaporates is the kind of finding that changes what the feature is for.

3. **The price family stays split three ways** — 7 waiting for a sale (out-of-bounds),
   8 value doubt (in-bounds), 9 affordability (out-of-bounds). Collapsing them would
   turn price into one undifferentiated dead end and lose exactly the separation spec §3
   asks for.

4. **Fourteen drivers stand through Phase 4 checkpoint 1**, then merge on real counts.
   Average is ~31 mentions each and the smallest will be single digits. Merging after
   the first 250 classified items decides on evidence; merging now would be a guess.

5. **Every severity example is real or explicitly absent.** No constructed examples
   remain. Where the corpus contains no mention stating that outcome for that driver,
   the entry says so and tells the classifier not to assign the level on inference.

---

## What the severity gaps are telling us — read this before Phase 4

Each driver needs three worked severity levels (`not_stated` is generic), so 14 drivers
means 42 slots. Filling them from real text left **12 of the 42 empty** — not thinly
evidenced, empty, across all 435 mentions.

| Driver | Levels with no real example anywhere |
|---|---|
| 2 Appearance-on-me | Diverted |
| 3 Listing can't be trusted | Diverted, Dropped |
| 4 Authenticity doubt | Dropped |
| 6 Quality & durability | Delayed |
| 7 Waiting for a better price | Dropped |
| 8 Value doubt | Delayed |
| 9 Affordability | Diverted |
| 11 Fulfilment track record | Delayed, Diverted |
| 14 Desire faded | Delayed, Diverted |

Three things follow.

**Diverted is the weakest level in the whole scheme.** Five of the twelve gaps are
Diverted, against four Delayed and three Dropped. People say what stopped them; they rarely say where they went instead. Expect
Diverted to come back thin, and do not read that as "diversion is rare" — read it as
"diversion is rarely narrated."

**This is the `not_stated` problem arriving early.** Phase 0 measured the outcome-stated
rate at a marginal 30–40% on a 10-item base and recommended re-measuring in Phase 4.
This is the second reading and it points the same way. Checkpoint 7 — the `not_stated`
rate per batch — is now the most important of the seven checks, not the last one.

**The fallback stays live.** `docs/open-decisions.md` C1 keeps the option of dropping
severity and ranking on volume alone. Nothing here triggers it yet, but if Phase 4's
first two checkpoints show severity being assigned confidently on drivers whose ladder
is empty here, the engine is inferring outcomes from tone and C1's fallback should be
taken rather than argued with.
