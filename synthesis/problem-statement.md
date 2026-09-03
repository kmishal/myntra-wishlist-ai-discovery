# The problem we are building for — locked

**The single page to read if you read nothing else in `synthesis/`.**
Written 3 September 2026, at the close of Stage 5 and the opening of Stage 6.

This file does not decide anything. Every decision in it was made and shown elsewhere —
`problem-selection.md` is the picking, `problem-definition.md` is the full six-term
definition. **This is the settled statement, consolidated, so that Stage 6 onwards has one
place to point at and nothing gets quietly re-litigated.**

**The three rules this file inherits** (`ROADMAP.md`): the business metric is user-level, not
item-level · the three evidence tiers never share a table or a sentence · no percentage is
ever computed on the survey.

---

## 1. The problem, stated once

> **The shopper wants the item. What stops them buying it now is that the listing cannot tell
> them how it will fit, or how it will look on a body like theirs. So they save it — not as a
> wish, but as a way of holding the item open — and go and assemble that evidence themselves:
> from other buyers' photographs, from a friend, from a per-brand size map they keep in their
> head, or from a changing room. The save waits until they find it, or dies while they are
> looking.**

**It is two doubts, not one.** *Will it fit* and *will it look right on me* are carried
together because shoppers answer them with the same act — finding a body like theirs. A size
chart answers only the first. Anything that solves one and not the other has solved half the
problem.

**The direction is in the statement itself.** The doubt is what stops the purchase; the save
is the holding action it produces. The survey asks this head-on. Both of its key questions are about the moment of *not* buying —
Q5, *"So — why didn't you buy it?"*, and Q10, *"Thinking of times you saved something and
didn't buy it — which of these were true?"* Against Q10, 12 of 19 ticked fit or
appearance-on-me; against Q11, 8 of 19 named one of the two as what mattered most.
**Supported by what people say, unconfirmed by what we can watch** — see §10.

Three of the brief's ten Part 1 questions require this stated: Q1 *why users add to wishlist*
and Q4 *what causes users to postpone a purchase* are the cause; Q3 *what uncertainties remain*
is the residual doubt. The full working, including the published UK finding that sits beside
ours without being merged into it, is `synthesis/problem-definition.md` §0.

---

## 2. The job to be done

> **When I've saved something I already want but the listing won't tell me how it will sit on
> a body like mine, I want to see it worn by someone my size who will say whether it ran
> true — so I can commit now, instead of gambling on a return or going to a shop.**

Every clause is carried by a count in `solution-options.md` §1. Stated as a job rather than a
feature so that Stage 6 is not handed its answer inside the wording of its question.

---

## 3. Who has it

> **Savers who verify.** A user who saves a fashion item and then goes looking for evidence
> about it before deciding — rather than buying, or forgetting.

**A behaviour, not a demographic — and that is a finding, not a dodge.** Half the discovery
engine's fashion mentions carry no segment at all, and two models agreed on the segment tag
only 60% of the time. At 19 qualifying survey respondents there may be no cut to make.

**Proposed observable definition, so it can be built against rather than argued about:**
within a 30-day window, saved at least one fashion item *and* performed at least one
verification action on it — opened the size chart, opened the review photographs, left the
item for search, or ordered two sizes of the same item.

> **This definition is a proposal, not a measurement.** We have no access to Myntra's
> telemetry, so nobody has counted this group and nothing here claims a size for it.

---

## 4. The root cause

The listing describes **the garment**. The shopper needs to know about **the garment on a
body like theirs**. Nothing on the page carries the second thing — so they leave and go find
another body: in a review photograph, in a friend, or in a changing room.

That gap is the root cause. Every workaround in §6 is a shopper closing it by hand.

---

## 5. Where it sits on the metric tree

The business goal, verbatim from the brief:

> *"Increase the percentage of **users** who purchase **at least one** item from their
> wishlist **within 30 days** of adding it."*

Broken into six conditional rates that **multiply**, each read as *"for at least one saved
item"*:

```
% of users who buy ≥1 saved item within 30 days
      =  U1 × U2 × U3 × U4 × U5 × U6
                        ▲
                        └── U4  Doubt resolution
                              ├── 4a     Fit confidence            ← ours, all of it
                              └── 4b-ii  Customer-photo coverage   ← ours, this leaf only
```

**The five leaves a solution would actually touch,** with the build-speed band from
`metric-decomposition.md` §3:

| Leaf | What it is | Speed |
|---|---|---|
| 4a-i | Size-chart completeness — real garment measurements per item | Fast |
| 4a-ii | Per-brand size consistency — brand-level size audits | Slow |
| 4a-iii | Fit-feedback coverage — one-tap *ran small / true / ran large* after delivery | Fast |
| 4a-iv | Size-recommendation accuracy — trained on kept-versus-returned, accuracy published | Medium |
| 4b-ii | Customer-photo coverage — buyer photographs surfaced above product photographs | Fast |

**Two things can cancel the whole effect, and both are structural:**

- **U3 is the only hard gate.** If nothing in the wishlist is still listed, in stock, in their
  size and deliverable, every leaf downstream is multiplied by zero — however good the fit
  evidence has become.
- **The 30-day clock starts at the save**, not at the visit. Anything that resolves doubt
  slowly — a friend's reply, a restock, a trip to a shop — pushes the user past day 30 even
  when it eventually produces a purchase.

The diagram of this tree is `synthesis/metric-tree.mmd`; the full 36-leaf version and the
driver tagging are `synthesis/metric-decomposition.md` §3–§4.

---

## 6. The evidence — three tiers, kept apart

**No table and no sentence below mixes two tiers.** That separation is the point.

### Tier 1 — our counts (the discovery engine)

**Base: 191 fashion mentions, of 435 coded mentions.**

| What | Count |
|---|---|
| Mentions mapping to U4, doubt resolution | 148 of 191 · 77.5% |
| Branch 4a, fit confidence | 27 of 191 · 14.1% |
| Appearance-on-me uncertainty, one leaf inside 4b | 5 of 191 · 2.6% |
| **Everything the chosen problem covers** (27 + 5, computed here) | **32 of 191 · 16.8%** |
| Price — the expected answer, for contrast | 6 of 191 · 3.1% |

**The engine refused to choose, and that must not be papered over.** Its top four fashion
blockers — quality & durability doubt (28), return safety net unreliable (28), size & fit
uncertainty (27), fulfilment track record (24) — are **inseparable at n=191**. The gaps
between them are smaller than the sampling noise, and severity was deliberately dropped from
the codebook. **The 32 above is not a claim to have beaten the other branches.** The problem
was chosen on the written selection rule, not on volume.

### Tier 2 — the survey

**Base: 19 qualifying respondents, except the rows marked *savers*, which are out of 17.**

| What | Count | Question |
|---|---|---|
| Ticked *wasn't sure it would fit* or *wasn't sure how it would look on me*, counted once per person | 12 of 19 | Q10 |
| Named one of those two as the blocker that **mattered most** — 4 fit, 4 look-on-me | **8 of 19** | Q11 |
| Hunt photographs from real buyers rather than the brand's — the most-ticked behaviour in the form | **14 of 19** | Q15 |
| Perform at least one evidence-assembly behaviour. **Not one decides on the listing alone** | **19 of 19** | Q15 |
| **Savers** who completed the purchase somewhere else — 5 in a physical shop, 3 on a different app | **8 of 17** | Q7 |

**The survey does not agree with itself, and the disagreement is the most useful thing in
it.** Asked in an open box, the answer is money — **9 of 17 savers** gave a money reason
unprompted, against **2 of 17** who named fit or appearance. Asked to rank a list, money
falls to 2 of 19 and fit-and-appearance rises to 8 of 19.

`research/survey/form-spec.md` §2 wrote down *before the form ran* that this exact reversal
would be the most interesting possible outcome, and the form was ordered to make it visible.
The ranked answer is trusted over the unprompted one because **behaviour agrees with it** —
nobody keeps a per-brand size map in their head, or orders two sizes planning to return one,
over a price.

> **The honest caveat, to be said out loud to any reader:** 8 of 19 is not a majority, and 19
> respondents is a small self-selected base. This is a directional instrument, and it is
> reported as one.

### Tier 3 — cited research

| Finding | Their n | What it constrains |
|---|---|---|
| Size-finder users returned **more**, not fewer | 496,365 items | **No option may promise a returns reduction.** Decision F2 |

---

## 7. What shoppers already do instead

Five of the eight recorded workaround themes are the same underlying act: **the shopper
assembling evidence the listing did not provide.** Of 124 workaround mentions in the engine,
47 are fashion.

Three of them are close to a free specification for Stage 6, because each is a job somebody is
already doing by hand:

- **Keeping a private per-brand size map** — *in this brand I am an L, in that one an M*
- **Ordering two sizes and using the bedroom as a fitting room**
- **Trying the brand in a shop once, then buying online afterwards**

---

## 8. Scope — one problem built, two carried

`docs/open-decisions.md` **F1** requires the deliverable to present three problems and then
narrow to one. It does. The other two are **not** further things to build.

| The three problems | Status |
|---|---|
| **Will it fit and look right on me** | **The one being built** |
| **Is this worth the money** | Carried as a **secondary benefit** of the same fix — a photograph of worn cloth is evidence about cloth |
| **Can I risk it here, or should I check elsewhere** | Carried as **two constraints** — resolve the doubt inside one session, and do not weaken the return safety net |

Each runner-up's losing criterion is written out in `problem-selection.md` §7.6a. The closest
rival — the saved item lost to a better option found elsewhere — lost because its most common
escape route is a physical changing room: the slowest fix in the tree, and partly a symptom of
the same fit doubt.

---

## 9. The constraints any solution must clear

Four, inherited and non-negotiable.

| Constraint | Where it comes from | What it rules out |
|---|---|---|
| **No monetary incentive** | The brief's second hard constraint | Discounts, coupons, cashback. A **price alert is allowed** — decision C7 holds that saying *when* the price moved is not changing *what they pay* |
| **Resolve it inside one session** | The 30-day clock starts at the save | Anything whose answer arrives days later — a friend's reply, a restock, a trip to a shop |
| **Do not weaken the return safety net** | 10 of 19 read the return policy *before* deciding to buy | Trading return generosity for fit confidence. The policy is working, not failing |
| **Do not promise a returns reduction** | Decision F2, and the 496,365-item study in §6 | Claiming fewer returns as a benefit. Stage 8 must instrument it, not assume it |

---

## 10. What is assumed, and not proven

Named here rather than buried, because a reader who finds these unaided stops trusting the
rest of the file.

- **The causal direction is self-reported, not observed.** The survey asks it directly — Q5
  and Q10 both ask why the item was *not* bought — and 12 of 19 answered with fit or
  appearance-on-me, 8 of 19 naming one as what mattered most. That is real evidence pointing
  the right way. What is missing is confirmation from behaviour: U1, intent presence, is
  unmeasured, so nothing in telemetry separates *"I want this"* from *"remember this"*, and no
  observed data ties a particular save to a particular doubt.
- **The engine is nearly blind on wishlists by construction.** Only **5 of 191** fashion
  mentions come from items that name a wishlist at all. Nobody narrates coming back to a
  saved item, so this is reachable by telemetry or by asking people — not by reading public
  text.
- **We do not know *where* the hunting happens.** The survey establishes that a save sends
  people looking; it never asks whether they look on Myntra, on Google, on Instagram, or in a
  shop. That gap decides which of Stage 6's two levers pays more, and it is not closed by
  assumption anywhere.
- **A contested placement, unresolved.** Return safety net (28) and fulfilment track record
  (24) sit at U4 but may belong at U5 — *distrust of the platform* rather than *doubt about
  this order*. That is 52 of 191 mentions, carried as rival explanation H4 in
  `analysis/hypothesis.md`.
- **Three of the six metric terms cannot be measured at all today** — U1, U4 and U5. The tree
  is a frame, not a funnel reading.

---

## 11. What this file locks

From here to Stage 9, these are settled and are not reopened without a written reason:

1. **The problem** — §1.
2. **The segment** — savers who verify, §3, as a behaviour.
3. **The branch** — U4 · 4a and 4b-ii, §5.
4. **The scope** — one built, two carried, §8.
5. **The four constraints** — §9.

**What is deliberately *not* locked:** the solution. Stage 6 is free to answer the §2 job any
way it likes, including in ways nothing in this file anticipates, provided it clears §9.

---

## 12. What must not be claimed from this file

- ❌ **Any percentage of users.** Every engine figure here is a share of *mentions*. The
  engine measured conversation, not people.
- ❌ **Any ranking within the top four fashion blockers.** They are inseparable at n=191.
- ❌ **That 77.5% of lost conversions sit at U4.** It means 77.5% of what shoppers *talked
  about* maps to U4.
- ❌ **That the survey's 8 of 19 is a majority finding.** It is directional, on a small
  self-selected base.
- ❌ **Any percentage computed on the survey.** Counts against a named base only.
- ❌ **That the job statement in §2 is a user quote.** It is a synthesis; each clause names
  the question its count comes from.
- ❌ **Any vendor conversion or returns figure.** None appears here, and none qualifies as
  Track B evidence.

---

## 13. Sources

| What | Where |
|---|---|
| The picking — rule, scores, runners-up, RICE cross-check | `synthesis/problem-selection.md` §1–§3, §7, §7.6a, §7A |
| The full six-term definition and the evolution-of-thinking chain | `synthesis/problem-definition.md` |
| The metric tree, all 36 leaves, driver tagging, the user-level argument | `synthesis/metric-decomposition.md` §2–§4, §6 |
| The tree as a diagram | `synthesis/metric-tree.mmd` |
| Survey results — Q5, Q7, Q8, Q10, Q11, Q13, Q15 | `research/survey/findings.md` |
| The predicted-in-advance box-versus-list reversal | `research/survey/form-spec.md` §2 |
| The eight workarounds, with quotes | `analysis/workaround-themes.md` |
| Driver counts, fashion-only, all 14 | `analysis/ranked-table.csv` |
| Rival explanation H4, and the ten spec questions | `analysis/hypothesis.md` |
| Decisions C7, F1, F2, F4 | `docs/open-decisions.md` |
| The job, constraints, levers and market scan for Stage 6 | `synthesis/solution-options.md` §1–§4 |
