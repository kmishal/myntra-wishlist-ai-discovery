# Phase 0 — Probe notes

**Run:** 20 Aug 2026 · **Corpus read:** 12,215 items collected, 60 read line by line
**Purpose:** find out whether the corpus this whole plan assumes actually exists — before any collection code is written against an imagined one.

**Verdict in one line:** the corpus exists and is bigger than expected, but **it is not about wishlists** — it is about the uncertainties that make a saved item hard to buy. No spec question changes; **Q2 moves to Track A + B** and its confidence drops from Strong to Moderate.

---

## 1. What was collected

| Source | Items | Median length | Date span | How |
|---|---|---|---|---|
| Google Play | 7,411 | 144 chars | Nov 2014 – Aug 2026 | Public review endpoint, `relevant` + `rating` sorts, `en` + `hi` |
| Apple App Store | 4,062 | 66 chars | Nov 2014 – Aug 2026 | Public RSS feed, `mostHelpful` + `mostRecent`, 7 country stores |
| Reddit | 742 | 109 chars | Jan – Aug 2026 | Arctic Shift open archive, 3 subreddits |
| **Total after dedupe** | **12,215** | | **12 years** | |

**YouTube is missing.** It needs a free API key that only Kaustubh can create. It remains the one planned source with no data behind it.

**Reddit is under-sampled.** 742 items is a probe, not a corpus. The archive throttled us mid-collection after too many rapid queries — self-inflicted, recoverable, and it means Reddit's true yield is still unmeasured.

---

## 2. The single most important thing learned

**Sort order decides everything.** Both app stores were nearly written off on a sample that turned out to be an artefact of how it was requested.

| | Apple `mostRecent` | Apple `mostHelpful` | Play `newest` | Play `rating` |
|---|---|---|---|---|
| Median length | 24 chars | **1,050 chars** | 14 chars | **204 chars** |
| Mentions size/fit | 4% | **26.8%** | 0.8% | **9.9%** |
| Date span | 2 days | 8 years | days | 12 years |

Recency-sorted app store reviews are drive-by ratings — *"Good app"*, *"Nice"*. Helpfulness-sorted reviews are essays. **Anyone probing these sources on a recency sample would conclude, wrongly, that they are worthless.** This was very nearly the conclusion here.

**Consequence for Phase 1:** every collection script states its sort order, and no source is judged on a recency sample.

---

## 3. Does post-desire hesitation exist in the data?

Two-stage read: an automated screen for plausibly relevant text, then 60 items read by hand.

| Stage | Result |
|---|---|
| Automated candidate screen | **1,316 of 12,215 = 10.8%** |
| Of 60 candidates read by hand — genuine pre-purchase hesitation | **~10 (17%)** |
| Of 60 — post-purchase failure that *evidences* the uncertainty | **~15 (25%)** |
| Of 60 — noise (delivery, refunds, app bugs, generic praise, off-topic) | **~35 (58%)** |

**So the true relevant yield depends entirely on where the relevance rule is drawn** — and the gap is large enough to change the project:

- **Strict** (pre-purchase hesitation only): 10.8% × 17% ≈ **1.8% → roughly 220 mentions**
- **Inclusive** (+ post-purchase failures read as evidence of pre-purchase doubt): ≈ **4.5% → roughly 550 mentions**

The plan needs ~300. **The strict rule lands below target; the inclusive rule lands above it.** This is exactly the Phase 2 gate risk written down in advance — too tight and we hand-picked the answer, too loose and every driver looks smaller than it is. It now has real numbers attached instead of a warning.

`[assumed]` — both figures extrapolate a 60-item hand-read to 12,215. Treat as order-of-magnitude, not measurement.

---

## 4. The wishlist finding — Kaustubh's doubt (A3), answered

**He was right, and it doesn't matter the way he expected.**

**Wishlist is mentioned in 47 of 12,215 items — 0.38%.** People do not narrate saving things. An engine built to find "why didn't you buy your wishlisted item" would return almost nothing.

**But those 47 items are disproportionately valuable**, and they cluster into three patterns that no keyword search would have predicted:

### (a) Users believe wishlisting *raises* the price — 11 of 47

> *"I had added Adidas SL72 shoes (size 8) to my wishlist, where the price was clearly showing as ₹5,499. But the moment I tried adding them to my cart, the price jumped to ₹6,999."* — Apple IN, Sep 2025

> *"Every time I view a product or add it to my wishlist, the price refuses to drop… This consistent pattern is making me consider leaving the platform entirely."* — Play IN, May 2026

> *"shouldn't increase the price as soon someone wishlist it"* — Play IN, May 2020

**This is the strongest find in the probe.** It is a wishlist-specific reason not to convert, it is about **trust rather than price**, and it therefore sits *inside* the no-monetary-incentives constraint rather than outside it. A price-transparency fix costs no discount. Six years apart, unprompted, across both stores.

### (b) The wishlist decays into a graveyard

> *"It's been 3 months or more since I've been looking at my wishlist. Everything is out of stock."* — Apple AE
> *"notify us when a certain product we wishlist is out of stock"* — Apple US
> *"clear out wishlist items that are out of stock or no longer needed"* — Play IN

Out-of-stock on saved items is a direct, stated conversion killer — and one of the few places the data states an **outcome**.

### (c) For some users the wishlist *is* the buying queue — bears on Q8

> *"sometimes I only open wishlist products, do quick search and order."* — Play IN

Q8 (intent vs. bookmarking) was rated **Weak in raw talk** and assigned to Track B. There is at least some Track A signal after all. Worth revisiting.

---

## 5. Do architecture §3's confidence ratings survive?

| Q | Rated | Probe says | Action |
|---|---|---|---|
| Q3 — residual uncertainty | Strong | **Holds.** Size/fit 26.8%, photo-vs-reality 24.8%, fabric 25.2% on helpful-sorted reviews | Keep |
| Q7 — role of fit/size/price/reviews | Strong | **Holds.** This is most of what the corpus is about | Keep |
| Q6 — off-platform information seeking | Strong | **Holds, but thinner than expected in app stores.** Present in Reddit; app-store reviews rarely narrate pre-purchase research | Downgrade to Moderate for app stores; Reddit carries it |
| Q10 — unmet needs across conversations | Moderate | **Holds** — feature requests are unexpectedly rich (*"show reviews by my measurements"*) | Keep |
| **Q2 — what prevents wishlisted products being purchased** | **Strong** | **Overstated.** Blockers are expressed freely; almost nobody attaches one to a saved item (0.38%) | **Move to Track A + B, downgrade to Moderate — see §6.** Question unchanged |
| Q8 — intent vs bookmarking | Weak (Track B) | Some Track A signal exists | Upgrade to Weak-but-present |

**Architecture §3 needs one track reassignment (Q2) and two confidence adjustments (Q6, Q8). No question is reworded.** That is the Phase 0 gate doing its job — the gate says *"rewrite §3,"* and §3 holds track assignments and confidence ratings, not the questions themselves.

---

## 6. Q2 — a track change, not a reframe

**An earlier draft of these notes proposed rewording Q2. That was wrong and has been withdrawn.**

The question stays exactly as `discovery-engine-spec.md` §2 wrote it: *"What prevents wishlisted products from being purchased."* Spec questions define what "done" means. When the corpus can't reach one, the answer is to change **which track answers it** — never to edit the question into one the data happens to fit. Rewording a question to match the available evidence is how a project quietly answers something easier than what it was asked.

**Q2 moves from Track A to Track A + B**, on the precedent already in the doc:

- **Q1** — *"why users add to wishlist"* — is already Track B for this identical reason: *"almost nobody narrates why they saved something."* Q2 is the mirror image of Q1 and gets the same treatment.
- **Q4** is already assigned **A + B**, so a split assignment needs no new machinery.
- **Q3** already carries the interpretation pattern this needs: *"arrives as complaints, not as stated uncertainty. Needs interpretation, and that interpretation is a documented step, not a silent one."*

**How the two halves divide:**

| Track | Answers |
|---|---|
| **A** | What the blockers are, with our own denominators. The step from *"blocker expressed"* to *"blocker operating at the saved-item stage"* is an inference — written down as a documented step, exactly as Q3 does |
| **B** | The wishlist-specific part the corpus cannot reach — published save-for-later and cart-abandonment research, where the literature is abundant and properly sampled |

**What still changes:** the confidence rating drops from **Strong** to **Moderate**. That is the measured result of the probe, not a reframing, and recording it is what the gate exists for.

**What doesn't change:** the funnel stage (`context.md` §2), the business metric, and the 47 wishlist mentions — which stay in as their own high-value cluster.

---

## 7. Severity — the outcome-stated rate

Spec §3 and open-decision C1 require severity, and set the kill threshold at **~30% outcome-stated**. Below that, severity is dropped and ranking goes to volume alone.

**Measured on the hand-read relevant items: roughly 3–4 of 10 stated an outcome. ~30–40%.**

**This is a pass, but only just — and the estimate rests on a 10-item base, which is too small to lean on.**

What outcomes look like when stated:
- **Dropped** — *"everything is out of stock"* after 3 months of looking
- **Diverted** — *"making me consider leaving the platform entirely"*, *"better purchase from local vendors"*
- **Delayed** — rare and usually implied rather than stated

**Recommendation:** keep severity, but re-measure it on the first real batch in Phase 4 and be prepared to drop it. C1's fallback stays live rather than closed.

---

## 8. What isn't there

Stated plainly, because the gate asks for it.

- **Almost no wishlist narration.** 0.38%.
- **Very little pre-purchase deliberation in app stores.** People review after buying. Pre-purchase doubt appears in hindsight (*"I ordered this with a doubt"*) or as a feature request, not as live hesitation.
- **Off-platform research is under-represented** in app stores relative to the Strong rating. Reddit is where that lives, and Reddit is our thinnest source.
- **Almost no demographic signal.** Behavioural segmentation only, as architecture decision 3 assumed.
- **AI-generated reviews are contaminating the corpus.** One begins: *"Absolutely! Here's a detailed positive feedback you can post for Myntra:"* — pasted chatbot output. Phase 1 needs a filter and the limitations section needs a line.

---

## 9. Gate decisions

| Gate | Result |
|---|---|
| Do §3 confidence ratings survive? | **Mostly — Q2 moves to A + B and drops to Moderate; Q6 and Q8 adjusted. No spec question reworded.** §5–6 above |
| Is hesitation share high enough for hundreds of relevant mentions? | **Yes on the inclusive rule (~550), marginal on the strict rule (~220).** The relevance rule is now the highest-stakes decision in the project |
| Is the outcome-stated rate above ~30%? | **Marginal pass, ~30–40%, on a 10-item base.** Keep severity; re-measure at Phase 4; keep C1's fallback live |

**Phase 1 is not clear to start.** Three things first:

1. ~~Rewrite architecture §3's Q2 row and adjust Q6 and Q8.~~ **Done, 20 Aug 2026** — Q2 → A + B (Moderate), Q6 → Moderate, Q8 → Weak-but-present, plus a standing rule in §3 that spec questions are never reworded to fit the data.
2. **Get the YouTube API key** — the only untested source, and now load-bearing: Q6 was downgraded precisely because app-store reviews don't carry off-platform research talk, which leaves Reddit and YouTube to hold it up.
3. **Re-collect Reddit properly.** 742 items is a probe. Q6 and Q8 both now lean on it, and the archive throttling means its real yield is still unknown.
4. **Draft the relevance rule** (`analysis/relevance-rule.md`) **with the strict/inclusive split made explicit**, and decide deliberately which one we are running. Both pass rates get reported either way.
5. **Add Q2's wishlist half to the Track B search plan** (`research/track-b-plan.md`) alongside Q1, Q5 and Q8 — save-for-later and cart-abandonment research.
