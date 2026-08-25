# Codebook — FROZEN 23 Aug 2026 (rev 2)

Derived by open-coding the 150-mention stratified sample in `analysis/coding-sample.md`,
drawn from `analysis/mentions.csv` (n=435). No driver list was assumed before reading.

**Status: frozen.** This is the file Phase 4 classifies against. Human review is complete
and the five open decisions are recorded at the bottom.

**Changing this file after Phase 4 begins means re-running every batch from the start,
including the ones that looked fine.** A run split across two codebook versions has no
single rule behind it and no defensible accuracy figure. That is why the checkpoints are
every five batches — to catch a needed change while re-running is still cheap.

The draft this was frozen from is kept at `analysis/codebook-draft.md`.

Reads alongside: `docs/open-decisions.md` C1 (the severity ladder, fixed and not
re-definable here) and `analysis/extraction-rule.md` (what a mention is).

**What the constraint flag is, and what it is not.** Every driver below carries one:
`in-bounds`, `partial`, or `out-of-bounds`. It records **whether the brief lets us act on
the driver**, which is a *solution-space* judgement. It says nothing about whether the
driver is real or how often it stops a purchase — that is *problem space*, and it is
measured, not judged.

So no driver is ever struck through, demoted or dropped from the ranked table for being
awkward to act on. Counting what stops people and deciding what we are permitted to build
are two separate steps, and collapsing them would let a constraint quietly edit the
evidence.

**The flag does not appear in the published ranked table at all** — `docs/open-decisions.md`
C8, 25 Aug 2026. Even unstruck, a constraint label sitting in a column beside a measurement
reads as a comment on the finding. It is kept here, in the method record, and applied once
in the solution phase where it belongs. *(See also C7 for driver 7.)*

---

## Severity was dropped — 23 Aug 2026

The codebook originally carried a three-level outcome ladder (Delayed / Diverted /
Dropped) so drivers could be compared on damage rather than only on how often they came
up. **It is gone.** Nothing in Phase 4 assigns a severity.

**Why.** A blind labelling pass over 100 mentions found that **92 of them never say what
happened to the purchase.** Diverted came back at zero — not one person in 100 said where
they bought instead. Allowing for the fact that the labeller saw only the extracted quote
and not the full review, the outcome-stated rate reaches at most ~18%.

The Phase 0 gate set the threshold at ~30% and pre-committed the response: below it, drop
severity and rank on volume alone. That threshold was written down before any of this was
inconvenient, which is the only reason it is worth anything now.

The alternative was letting the model infer outcomes from tone. That is inventing data.

**What this costs:** no claim that one driver is more damaging than another. Ranking is by
volume, with the constraint flag beside it. Recorded in `docs/open-decisions.md` C1.

---

## Fields every coded mention carries

| Field | Values |
|---|---|
| `driver` | One of the 14 below, or `other` |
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


---

### 2. Appearance-on-me uncertainty

**Definition:** cannot tell how the item will look *on them specifically* — their skin,
undertone, colouring, body — from what the listing shows.

**What counts:** shade or colour matching to skin/lips/undertone; whether a colour suits
them; needing to swatch or try on to know; "it looked different on me than in the photo."
**Also non-visual personal suitability** — whether a scent, a texture or a feel will suit
them. Blind labelling turned up a perfume mention with nowhere to go because this entry
read as visual-only. The test is *"will this suit me, and can I tell without having it?"*,
whatever sense that judgement runs on.

**What doesn't count:**
- The item not matching its own photo, for anyone → **Listing can't be trusted (3)**.
- Whether it will physically fit → **Size & fit uncertainty (1)**.
- Nothing in the range suiting their taste → **Assortment mismatch (13)**.

**Examples (real):**
- `reddit-miqicah-m1` — *"undertone matters alot, and it's not clear in pics and videos"*
- `reddit-lg67hiz-m2` — *"this is the second last shade, and it's a brightening concealer on me"*

**Constraint flag:** in-bounds. Virtual try-on, on-skin swatches and shade-finders all
reduce this without touching price.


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

**Tiebreaker against driver 10 — apply this mechanically.** Blind labelling found these
two drivers collide on quality *uncertainty*: *"Is the quality good?"*, *"idk bout
quality"*. The rule:

> **A verdict about quality is 6. A question about quality is 10.** If the writer is
> telling you the item is (or isn't) well made, that is 6 — however hedged. If they are
> asking, or saying they don't know, the blocker is the missing information, so it is 10.

*"None of the cotton clothes from Myntra are of good quality"* → 6, a verdict.
*"I haven't used Nykaa nailpaints so idk bout quality"* → 10, an admission of not knowing.

**Examples (real):**
- `reddit-n6fmujx-m3` — *"Almost all of the trousers and pants are flat jersey which is very thin and gives your panty shape"*
- `reddit-j2whj50-m1` — *"i recently bought a Black Jean from US Polo and it kinda faded quickly"*

**Constraint flag:** in-bounds. Fabric detail, quality standards and durability
information are all non-monetary.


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

**Constraint flag:** **partial** — reclassified 25 Aug 2026, see `docs/open-decisions.md`
C7. The stated ask is a lower price, which stays foreclosed. But alerting a shopper when a
saved item drops, and letting them set the target themselves, spends no margin and is in
bounds. Myntra has no such feature as of 25 Aug 2026 (verified in the live app). Reported at
full weight in the ranked table.

**Report the split every time:** 33 mentions overall, but only **5 in fashion (2.6% of 191
fashion mentions)**. Price-watching is largely a beauty-products pattern in this corpus.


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

**Reported inside driver 7 from 25 Aug 2026** — `docs/open-decisions.md` C9, the post-count
merge open decision 4 below planned for. This driver is *not* deleted and mentions keep this
label; it is the aggregate row that combines. 5 mentions, 1 of them fashion.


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
both foreclosed. It stays in the table at full weight, because its size is the
finding: if the wanting reliably evaporates, that reframes what a wishlist is for.


---

### `other`

Use when no driver above fits. **Do not stretch a definition to avoid `other`** — the
`other` rate is checkpoint 2 in Phase 4 and it is diagnostic. A rate above ~10% means a
driver is missing or defined too narrowly, and that is worth knowing.

Known cases that belong in `other`, seen in the sample:

- **Ethical objection to the brand.** `reddit-ljd409o-m2` on SHEIN.
- **Offline store experiences.** Staff behaviour, in-store treatment, dried-up testers.
  Real complaints, but this project is about online wishlist abandonment and they cannot
  bear on it. Excluded for the same reason as delivery speed. Two turned up in 100.
- **Checkout and payment friction.** One mention about cash-on-delivery leaving no payment
  record. No driver covers it. At n=1 it does not justify a driver; if it grows past ~10
  rows in the full run, raise it at a checkpoint.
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

3. **The price family stays split three ways** — 7 waiting for a sale (partial — see C7),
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

## Revision 2 — what changed and why, 23 Aug 2026

Rev 1 was frozen, then a blind labelling pass over 100 mentions was run against it before
any classification started. Three changes came out of that. The run had not begun, so all
three were free.

| Change | Evidence |
|---|---|
| **Severity removed entirely** | 92 of 100 mentions state no outcome; Diverted came back at zero. Fails the Phase 0 threshold of ~30% on any reading. See the section at the top. |
| **6-vs-10 tiebreaker added** | Quality *questions* and quality *verdicts* both had a claim on the same rows. Three of 100 were explicitly flagged as torn. Small, but it grows with volume. |
| **Driver 2 widened past the visual** | A perfume mention had nowhere to go because the entry read as colour-and-fit only. |

**Two claims from that pass were checked and not acted on**, recorded here so they are not
re-raised as new:

- *"Drivers 6 and 10 leave a quarter of the corpus unlabellable."* Checked row by row.
  27 rows sit in those two drivers; only 3 were genuinely ambiguous. The verdict/question
  split holds for the rest. A tiebreaker was warranted; a rewrite was not.
- *"A retailer-service driver is missing, hidden in `other`."* Checked. The seven `other`
  rows are seven different things — two offline-store incidents (out of scope), one
  payment-record complaint, one scent, one monopoly objection, one delivery-speed, one
  too vague to place. No cluster. The two genuine gaps were handled above.

**A note on `other`:** its rate is a monitored signal, but rate alone would not have caught
either gap. At each Phase 4 checkpoint, read what is *in* the `other` bucket, not just how
big it is.

---

## What the outcome data told us — kept as the record

The finding that removed severity, preserved because it is a result in its own right and
belongs in the deck's limitations.

Of 100 mentions labelled blind: **92 stated no outcome. Zero stated a diversion.** People
write about what annoyed them, not about what they did next. A review is a complaint, not
a narration of a shopping trip.

This is worth saying out loud rather than burying: it is a real constraint on what any
text-mining engine can learn from public review data, and stating it is more credible than
quietly producing a severity column nobody could defend.
