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
| **Base** | 58,453 corpus items → 5,854 screened, 5,754 judged → 435 mentions from 237 people | 13 qualifying sources across Q1, Q4, Q5, Q8 |
| **Headline denominator** | **191 fashion mentions** (beauty 205, unclear 39 reported separately) | Each source keeps its own sample size |
| **Sources** | Reddit 76.9%, Google Play 15.6%, Apple App Store 7.5% of corpus | UX research bodies, academic papers, named industry surveys |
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
58,453 items**:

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

## Q1 — why people save things in the first place

*Why do users add fashion products to their wishlist?*

Three instruments reach this question, and each reaches it differently. They are reported
separately below and never pooled.

**Track A is silent, and that silence is structural.** People post about what went wrong.
Nobody narrates the moment they saved something. Wishlist is named in 47 of 12,215 probe
items (0.38%), and of the 435 coded mentions only 5 fashion mentions come from an item that
mentions a wishlist at all. There is no honest Track A answer here.

**The survey reaches it indirectly, and this is the only Indian evidence the project has on
Q1.** The form never asks why an item was saved. That is a scoping decision inherited from
`analysis/handoff-to-part-3.md`, whose four rival explanations are all about what *blocks* a
purchase — so the form was built to adjudicate those, and Q1 was never on its list.
`research/survey/form-spec.md` §4 goes straight from *"What was it?"* (Q4) to *"why didn't
you buy it?"* (Q5) with nothing in between. One extra question would have covered it.

Q8 is the closest the form gets. It asks what a save *leads to*, which is a usable proxy for
what a save is *for*. **Base: 19 qualifying respondents.**

| What they say usually happens after they save something | Of 19 |
|---|---|
| I go looking for reviews, photos, or what other people said | **9** |
| I wait for it to go on sale | 5 |
| None of these | 2 |
| I try to see it in a shop first | 1 |
| I've had a bad experience before, so I take my time | 1 |
| I just stop wanting it | 1 |

Two further respondents answered Q3 with *"No — if I save it, I buy it"*. They are the
control group and never saw the open box.

**Read as an answer to Q1: a save is a deferral with a task attached.** Nine of nineteen save
in order to go and check something. Five save to wait on a price. Exactly one describes the
wanting evaporating — which is worth noting against driver 14 (*desire faded*), the driver
this instrument was most likely to inflate.

**Three caveats travel with that table and none can be removed.** It is self-reported, where
Track A's segments were inferred from described behaviour — the two are different
measurements and must not be pooled. It is prompted: the five options are ours, taken from
`analysis/segments.md`. And it asks what people *usually* do, not why they saved one
particular thing. It is a proxy, and it is labelled as one wherever it is used.

**Track B, two qualifying sources, neither Indian:**

| Finding | Sample | Source |
|---|---|---|
| Top stated reason is "consider it for a future purchase" (39%), then "track it for a price drop" (22%) | 2,549 UK respondents, Nov 2023 | GWI *Zeitgeist*, via We Are ROAST |
| Shoppers avoid the wishlist and use the cart instead — a wishlist implies *"I definitely want this"*, a cart only *"I might"* | Usability testing across 49 e-commerce sites, participant count not stated, 2018 | Nielsen Norman Group |

Read together: the dedicated wishlist is used by the people who have already committed
emotionally, which would make a wishlist add a *stronger* signal than a cart add — not a
weaker one. That is a testable claim, and nothing in this project tests it.

**The two instruments that can speak do not contradict each other.** The survey's *save to go
and check* (9 of 19) and *save to wait on a price* (5 of 19) point the same way as the UK
survey's *considering for a future purchase* (39%) and *tracking a price drop* (22%).
Different instruments, different bases, no shared table — but the direction agrees, and that
agreement is worth more than either alone.

**What this does not support.** Any *cited* statement about why Indian shoppers save: Track B
has no Indian source. The survey's respondents are Indian, but they are a self-selected
personal network of 19, and Q8 is a proxy — it says what a save leads to, not why it was
made. The one directly on-topic study found — a grounded-theory piece on wish-list
motivations where an emergent "psychological safety" factor (return policy, delivery
reliability) outscored utilitarian, hedonic and social value — could not be cited: authors,
journal, year and country were all unobtainable behind two blocked repositories. It is logged
as a lead in `research/track-b-findings.md`, not counted as a finding.

**What would close this properly.** One direct question, asked of the same population:
*"Think of the last thing you saved and didn't buy straight away — why did you save it
instead of buying it then?"* That is a single field on the existing form and would convert
the proxy above into a direct answer. Recorded here as a known gap rather than presented as
solved.

---

## Q4 — what causes postponement

*What causes users to postpone a purchase?*

**Track A's contribution is a negative result, and it is the sharpest thing in this file.**
Waiting for a sale is **5 of 191 fashion mentions (2.6%)**. The whole price cluster — waiting
for a sale, can't afford it now, value doubt — is 8.9%. Postponement in our data is not a
pricing behaviour.

`Desire faded / wrong moment` — the one driver that is postponement by definition — is
**2 of 191 fashion mentions (1.0%)**, and it is the only out-of-bounds driver in the
codebook.

**Track B, five sources, none Indian:**

| Finding | Sample | Source |
|---|---|---|
| The most-reported cart-abandonment reason is an open-ended *"just browsing / not ready"* — 42% | US survey, part of a programme of nine studies, 11,777 participants | Baymard, 2026 |
| More than two recommended options sharply cut purchase odds — 64% of the drop came from people not clicking into *any* option | Field experiment, 1.6m consumers, 2020 | Long et al., *M&SOM* 2024 |
| More options does **not** reliably cause choice overload; average effect near zero | Meta-analysis, 63 conditions, N=5,036 | Scheibehenne et al., *JCR* 2010 |
| Switching costs and attractive alternatives both raised postponement odds | 352 respondents, hotel booking | Xue & Jo, 2023 |
| Being told a decision *can* be deferred changes the decision itself — more so when information feels incomplete | 175 valid responses, lab, China | Wei et al., *Frontiers* 2021 |

The two that matter most contradict each other on mechanism — Baymard's 42% says deferral is
a soft catch-all that cannot be broken down, while Long et al. says deferral is produced by
option volume causing people not to engage at all. Neither is fashion, neither is India.

**What this does not support.** Any claim that our 2.6% price figure and Baymard's 42% are
measuring the same population, or that they can be added, averaged or compared. They cannot.

---

## Q5 — how people compare shortlisted products

*How do users compare multiple shortlisted products?*

**Track A cannot see comparison at all.** The unit of analysis is a mention describing a
blocker on one item. Nothing in the pipeline records a person holding two items side by side,
and no driver in the frozen codebook is about comparison. One workaround theme touches it —
price-checking a competitor before committing (theme 8) — but that is comparing *retailers*,
not comparing shortlisted products.

**Track B, four sources, none Indian, none fashion, none about shortlist mechanics:**

| Finding | Sample | Source |
|---|---|---|
| Where a comparison tool exists most people use it — 67% of participants on spec-driven sites; 17% of top sites offer none | Baymard usability programme, exact n for the 67% not stated, 2022 | Baymard |
| More options makes people stop comparing rather than compare harder | Field experiment, 1.6m consumers | Long et al., 2024 |
| Choice overload is not a reliable general effect | Meta-analysis, N=5,036 | Scheibehenne et al., 2010 |
| A comparison tool cut the number of comparisons and the time taken — but left shoppers *less* confident in the final choice | 124 US undergraduates, television purchase, 2001 | Vijayasarathy & Jones |

**What this does not support.** Anything about how a Myntra shopper works through a saved
list. "Spec-driven" in Baymard's sense means quantifiable specs — electronics, appliances.
Fashion has no exact equivalent, though size, fit, fabric and material may function similarly.
That is a guess, and it is labelled as one. The most fashion-relevant lead found —
Röding & Schramm-Klein on apparel size-selection decision aids, two experiments at N=138 and
N=131 — is paywalled and uncited.

---

## Q9 — how behaviours differ across segments

*How do these behaviours differ across user segments?*

**This is the weakest answer in the project, and the number that says so is 50.8%.**

Segment distribution across the 191 fashion mentions:

| Segment | Fashion mentions | Share |
|---|---|---|
| **unclear — no readable behaviour** | **97** | **50.8%** |
| Burned buyer | 65 | 34.0% |
| Researcher | 14 | 7.3% |
| Price-watcher | 9 | 4.7% |
| Offline-verifier | 5 | 2.6% |
| Cooling browser | 1 | 0.5% |

Half the mentions carry no segment, and the two models agreed on segment only **60%** of the
time — against 94% on driver. Only one segment has usable volume, and it is the one most
likely to be over-represented by the instrument: public conversation is where people go to
describe a bad experience, which is the definition of a burned buyer.

**The one cell that is genuinely readable.** Within those 65 Burned-buyer fashion mentions the
drivers are fulfilment track record (21), return safety net (14), quality doubt (11),
authenticity doubt (8), size & fit (4) — a person whose caution is governed by a specific
past failure worries about *delivery and redress*, not about fit. That is a coherent
behavioural picture and it is the only one the data draws.

**What this does not support.** Any segment × driver comparison. Ranking segments against
each other. Any statement about the four segments below 8%, all of which sit in single or low
double digits before fashion filtering. The full cross-tab in `analysis/segment-driver.csv`
carries a `reportable` column for exactly this reason, and it marks most cells "too small".

---

## Q10 — the unmet need

*What unmet needs emerge consistently across user conversations?*

One need, and it is visible in the *behaviour* rather than in anything anyone asks for:

> **Shoppers are assembling their own evidence, by hand, because the platform's evidence does
> not settle the decision — and the platform already holds the data to do it for them.**

**47 of 191 fashion mentions (24.6%) describe a workaround.** Eight distinct patterns, read
out of all 47 rather than keyword-matched — keywords caught barely a third of them.
**Five of the eight are the same underlying behaviour:**

| Workaround theme | What the shopper is substituting for |
|---|---|
| 1 — Build a private per-brand sizing map by trial and error | A size chart that works across brands |
| 2 — Trust customer photos over product photos | Product imagery treated as marketing, not evidence |
| 3 — Check the return policy *before* buying | A guarantee that being wrong is survivable |
| 4 — Order-and-return as a fitting room | A fitting room |
| 7 — Treat established brands as a quality proxy | A quality signal on the listing itself |

The remaining three — go to a store then buy online (5), accept a substitute when the item is
gone (6), price-check a competitor (8) — are the same shortfall resolved off-platform.

Theme 1 is the expensive one: people are maintaining a per-brand sizing map in their heads,
and every new brand resets it to zero. Theme 3 is the strategically interesting one, because
it inverts what returns are for — one shopper describes *cancelling an order already placed*
purely out of doubt about getting their money back.

**What this does not support.** A feature specification. This says what the gap is, not what
closes it, and the ranked table cannot say which of the four top blockers closing it would
help most — they are inseparable at n=191. It also cannot rule out that the need is an
artefact of who posts: someone who found the listing sufficient had no reason to write
anything down.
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
