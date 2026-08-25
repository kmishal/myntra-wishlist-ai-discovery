# What the engine found, and what it is worth

Phase 6 output. Assembles Track A (our own counts) and Track B (other people's published
research) into answers to the ten questions in `docs/discovery-engine-spec.md` §2, then
states the rival explanations those answers support.

**No interviews have happened.** Nothing in this file has been checked against a human
being. Everything here is what public conversation and published research say — the third
evidence tier (interviews) is empty by design at this stage and gets filled in Part 3.
`analysis/handoff-to-part-3.md` says what to test.

---

## The evidence base, with its denominators

| | Track A — our counts | Track B — cited research |
|---|---|---|
| **Base** | 44,273 corpus items → 5,754 screened → 435 mentions from 237 people | 13 qualifying sources across Q1, Q4, Q5, Q8 |
| **Headline denominator** | **191 fashion mentions** (beauty 205, unclear 39 reported separately) | Each source keeps its own sample size |
| **Sources** | Reddit 69.9%, Google Play 20.3%, Apple App Store 9.8% of corpus | UX research bodies, academic papers, named industry surveys |
| **Quality measured** | Self-consistency 87% (26/30). Inter-model agreement 94% — *not* accuracy, no human labelled the set | Qualification bar: stated method + stated sample size |

**The hard rule, unbroken:** no Track B number appears in any Track A count. Their
statistics stay theirs, with their n attached.

**Severity was dropped.** 92 of 100 mentions state no outcome, against a pre-committed
viability threshold of ~30%. Ranking is by volume alone. No driver in this file is claimed
to be more damaging than another — only more frequently mentioned.

---

## The ten questions, answered

Strength ratings are mine, and they are deliberately unflattering.

| # | Question | Track | Strength | One-line answer |
|---|---|---|---|---|
| Q1 | Why add to wishlist | B alone | **Weak** | Consider for later (39%) and watch for a price drop (22%) — UK survey, no India data |
| Q2 | What prevents wishlisted items being bought | A + B | **Weak–Moderate** | The blockers are known; the link to the *saved item* is not |
| Q3 | Residual uncertainty after finding a product | A | **Strong** | Four inseparable blockers, all one thing: you cannot tell what will arrive |
| Q4 | What causes postponement | A + B | **Moderate** | Not price. Baymard's "just browsing" catch-all dominates in their data |
| Q5 | How users compare shortlisted products | B alone | **Weak–Moderate** | Answered at mechanism level only; nothing on shortlist mechanics |
| Q6 | Information sought outside the app | A | **Moderate–Strong** | 47 of 191 fashion mentions describe a workaround; eight distinct patterns |
| Q7 | Role of fit, size, styling, price, reviews, occasion, social validation | A | **Strong (with two absences)** | Fit, quality and reviews carry it. Occasion and social validation are **absent** |
| Q8 | Wishlist: intent or bookmarking | B primary | **Moderate** | Both, and it depends on the feature — cart is the real save-for-later tool |
| Q9 | How behaviours differ across segments | A + B | **Weakest in the set** | Barely answerable. Half the mentions carry no readable segment |
| Q10 | Unmet needs across conversations | A | **Moderate** | Shoppers are building the evidence the platform should be giving them |

---

## Q3 — the core question, and the strongest answer

*What uncertainties remain after a user has identified a product they like?*

The top four fashion blockers, each as a share of **191 fashion mentions, from a corpus of
44,273 items**:

| Driver | Share | Mentions | Bounds |
|---|---|---|---|
| Return safety net unreliable | 14.7% | 28 | in |
| Quality & durability doubt | 14.7% | 28 | in |
| Size & fit uncertainty | 14.1% | 27 | in |
| Fulfilment track record | 12.6% | 24 | in |

**They account for 56% between them, and they are statistically inseparable at n=191.**
The engine cannot rank them against each other and does not pretend to. Severity would have
broken the tie; severity is gone.

Read together, the four are one problem stated four ways: *you cannot tell what will
actually arrive, and the safety net for being wrong does not hold.*

> *"I recieved wrong product three times in a row now"* — Apple IN
> *"Their sizes run a little small in my experience"* — Reddit
> *"Return shipping is the buyer's responsibility"* — Reddit
> *"out of them only 2 products were found good and the rest were bad"* — Google Play

**All in-bounds.** None of the four is fixed with a discount, so the no-monetary-incentives
constraint does not foreclose any of them.

---

## Q7 — what each factor actually carries

Share of 191 fashion mentions:

| Factor | Driver(s) | Share | Read |
|---|---|---|---|
| **Size / fit** | Size & fit uncertainty | 14.1% | Third-largest. The assumption everyone starts with, and it *is* real — just not dominant |
| **Reviews / information** | Not enough trustworthy information, Listing can't be trusted | 8.4% | Understated as a count — it reappears as a *workaround* in 5 of 8 themes |
| **Price** | Waiting for a better price, Affordability, Value doubt | 8.9% | **Far smaller than expected.** Waiting for a sale alone is 2.6% (5 mentions) |
| **Styling / appearance** | Appearance-on-me uncertainty | 2.6% | Near-absent in fashion — but 26.3% in beauty. Different problem, different category |
| **Occasion** | — | **1 mention** | Effectively absent |
| **Social validation** | — | **0 mentions** | Absent |

**The two absences are a real result, with a real caveat.** Nobody in 191 fashion mentions
asked for a friend's opinion or named an event deadline. That may be true of shoppers, or
it may be that public review text is the wrong instrument for detecting it — people write to
complain, not to narrate consulting a friend. Interviews are the right tool to separate
those two explanations, and this is flagged in the handoff.

---

## Q6 — what people do instead

47 of 191 fashion mentions (24.6%) describe a workaround. Eight patterns, in
`analysis/workaround-themes.md`. Five of the eight are the same underlying behaviour:
**shoppers assemble their own evidence because the platform's evidence does not settle it.**

- Build a private per-brand sizing map through trial and error
- Trust other buyers' photos over the product photos
- Check the return policy *before* buying, as a decision aid
- Order-and-return as a fitting room
- Go to a physical store, then still buy online
- Accept a substitute when the exact item is gone
- Treat established brands as a quality proxy
- Price-check a competitor before committing

---

## Q2 and Q8 — the wishlist questions, honestly

**Track A cannot reach the saved-item stage.** Wishlist is named in 47 of 12,215 probe
items (0.38%). Of 435 coded mentions, 28 come from items that mention a wishlist at all —
and only **5 of those are fashion**. Any wishlist-specific claim from our own data rests on
single digits and must be labelled that way.

Two patterns did surface, both worth testing rather than publishing:

1. **Users believe wishlisting raises the price** — 11 of the 47 wishlist-naming probe
   items. Six years apart, across both app stores, unprompted. This is a *trust* problem
   rather than a price problem, which puts it inside the no-discounts constraint.
2. **The wishlist decays into a graveyard.** Availability gap is the most common driver
   among wishlist-naming mentions (4 of 28). Saved items go out of stock and stay there.

**Track B on Q8** (three sources, all non-Indian): a minority of shoppers use dedicated
wishlist features at all — most use the cart as the save-for-later tool, because a wishlist
implies "I definitely want this" while a cart implies "I might." But wishlists do carry
triggerable intent: 73% of surveyed shoppers say they buy a wishlisted item once it goes on
sale (Mastercard/Harris Poll 2025).

**No India-specific source exists on any of this.** That gap is stated, not filled.

---

## Four rival explanations

The data supports more than one reading, and the engine cannot choose between them. Stating
one and calling it the finding would overclaim. Each of these makes a prediction the others
do not, and each names the observation that kills it.

| # | Claim | Rests on | Dies if |
|---|---|---|---|
| **H1** | **Returns underwrite everything.** Fit, quality and fulfilment doubts are tolerable only while the return policy is trusted; when it isn't, ordinary uncertainty becomes a reason not to buy | Return safety net is joint-largest (14.7%); workaround theme 3 shows returns used as a *pre*-purchase decision aid, including someone cancelling an order purely over refund doubt | Shoppers with fit or quality doubts buy anyway while openly distrusting returns |
| **H2** | **The four blockers are independent.** No hierarchy, four separate fixes, and the shared 14% is coincidence of volume | The four are statistically inseparable at n=191 — the null explanation the data cannot rule out | Interviewees consistently describe one doubt gating the others |
| **H3** | **It is an information problem.** The listing cannot predict the physical product, and every blocker reduces to that gap | 5 of 8 workaround themes are evidence-assembly behaviours; customer photos trusted over product photos | Doubt persists when the information is complete — e.g. detailed reviews present and still no purchase |
| **H4** | **It is platform trust, not product doubt.** The hesitation is about Myntra, not the item | Fulfilment track record 12.6%, authenticity 4.7%, plus the wishlist price-jump belief — all about the seller, not the garment | The same doubts appear on retailers the shopper says they trust |

**H1 is the most interesting and the least proven.** It is a claim about *mechanism*, and
volume cannot confirm a mechanism — which is exactly what makes it worth an interview.

---

## What this says that we did not believe on day one

Spec §4 requires the engine to produce at least one such thing. Five:

1. **It is not price.** Waiting for a sale is 2.6% of fashion mentions (5 of 191). The
   day-one assumption — and the reason the brief bans discounts — was that price would
   dominate. In fashion it barely registers.
2. **Fashion and beauty are near-different problems.** Size & fit is 14.1% of fashion and
   **0%** of beauty; appearance-on-me is 26.3% of beauty and 2.6% of fashion. Reporting the
   combined 435 would have hidden the finding, not just diluted it.
3. **Returns are a pre-purchase decision aid, not an after-sales process.** People check the
   policy to decide whether to risk the purchase at all.
4. **Users believe wishlisting raises the price.** A trust failure, unprompted, six years
   apart — and one that costs nothing in discount to fix.
5. **Occasion and social validation are absent.** Two factors the spec asks about by name,
   with 1 and 0 mentions respectively.

---

## The weakest answers — where interview time should go

Ranked by how thin the evidence is:

1. **Q9 — segments.** 50.8% of fashion mentions carry no readable segment, and the two
   models agreed on segment only 60% of the time. Only Burned buyer (65 fashion mentions)
   has usable volume. Every segment × driver cell in this project rests on that.
2. **Q1 — why people save things.** One direct source, UK-only, and Track A is silent
   because people do not narrate saving.
3. **Q2 — the wishlist-specific link.** 5 fashion mentions. Not a finding.
4. **Q5 — comparison behaviour.** Four sources, none India, none fashion, none about
   shortlist mechanics.
5. **Q7's two absences.** Occasion and social validation — real result or wrong instrument?
   Only a human can tell us.

---

## What must not be said about any of this

- ❌ *"X% of users"* — every figure is a share of mentions, never of people
- ❌ *"The engine is 94% accurate"* — no human labelled the validation set
- ❌ Any severity, outcome or damage claim — severity was dropped
- ❌ Any ranking within the top four fashion blockers — they are inseparable at this n
- ❌ Any Track B number blended into a Track A count
