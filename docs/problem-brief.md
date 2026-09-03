# The problem brief — self-contained handoff

**For a session, worktree or model picking this up cold.**
Last true as of 3 September 2026, end of Stage 5.

> **This file is complete on its own.** You do not need to read the rest of the repository to
> work on the solution. Every fact, count, base, constraint and caveat you need is written out
> below. Pointers to source files appear only in §12, and they are optional — for checking, not
> for context.

---

## 0. What you are picking up

A NextLeap PM graduation project: a case study on **Myntra**, an Indian fashion
e-commerce platform. The brief sets one business goal, and forbids solving it with money.

The problem has already been researched and chosen. **Your job is the solution, not the
problem.** Sections 1–7 tell you what was decided and what holds it up. Sections 8–10 are the
rules you must work inside. Section 11 is what comes next.

**Kaustubh is a Product Manager, not an engineer.** Write to him in plain English. Gloss any
technical term the first time you use it. State trade-offs as *"if we do X we get A but lose
B"* rather than giving a bare recommendation.

**The mental model, before anything else.** Get this the right way round or everything
downstream is wrong:

```
wants it  →  can't answer "will it fit / suit me?" from the listing
          →  saves it INSTEAD of buying — the save is a holding action
          →  goes off and assembles the evidence by hand
          →  buys here  ·  buys elsewhere  ·  or forgets
```

**The save is not the start of the story. It is the symptom.** These are not browsers filing
things away for someday; they are buyers who were stopped.

---

## 1. The problem

> **The shopper wants the item. What stops them buying it now is that the listing cannot tell
> them how it will fit, or how it will look on a body like theirs. So they save it — not as a
> wish, but as a way of holding the item open — and go and assemble that evidence themselves:
> from other buyers' photographs, from a friend, from a per-brand size map they keep in their
> head, or from a changing room. The save waits until they find it, or dies while they are
> looking.**

**Read the save as a holding action, not as vague interest.** A solution that treats it as
vague interest will try to *re-interest* the shopper — a reminder, a nudge, a "you saved
this". That is the wrong product: the shopper never lost interest. They lost certainty.

**It is two doubts, carried as one.** *Will it fit* and *will it look right on me* are joined
because shoppers answer both with the same act — finding a body like theirs. A size chart
answers only the first. **A solution that fixes one and not the other has fixed half the
problem.**

### What holds the direction up

**Both of the survey's key questions ask about the moment of *not* buying** — not about
browsing, and not about wishlists in general:

- **Q5, open box:** *"So — why didn't you buy it?"*
- **Q10, prompted list:** *"Thinking of times you saved something and didn't buy it — which of
  these were true?"*

Against Q10, **12 of 19** ticked *wasn't sure it would fit* or *wasn't sure how it would look
on me*; against Q11, **8 of 19** named one of the two as what mattered most. That is people
saying, about the specific item they did not buy, that the fit-or-appearance doubt held them.

The brief requires this stated. Of its ten Part 1 questions, **Q1** *"Why do users add fashion
products to their wishlist?"* and **Q4** *"What causes users to postpone a purchase?"* are the
cause; **Q3** *"What uncertainties remain after users have identified a product they like?"* is
the residual doubt.

> **Two limits, both load-bearing.** First, this is self-report, prompted from a list, on 19
> self-selected people — **supported by what people say, unconfirmed by what we can watch.**
> Second, GWI's *Zeitgeist: Online Purchase Decisions* (UK; 2,549 respondents on this
> question; November 2023) puts the top wish-list reason as *considering an item for a future
> purchase* (39%), then *tracking a price drop* (22%), with fit doubt unnamed. **That is not a
> contradiction:** GWI asks why people use the *feature* in general, our survey asks why one
> *specific saved item* went unbought. Different questions, different populations, different
> evidence tiers — never merged, and the UK figures never transferred to India.

---

## 2. The job to be done

A **job to be done** states what someone is trying to achieve in their own terms, so that the
solution is not smuggled into the wording of the problem.

> **When I've saved something I already want but the listing won't tell me how it will sit on
> a body like mine, I want to see it worn by someone my size who will say whether it ran
> true — so I can commit now, instead of gambling on a return or going to a shop.**

**Solve this. You are not required to solve it the way the sentence describes.**

---

## 3. Who has it

> **Savers who verify.** Someone who saves a fashion item and then goes looking for evidence
> about it before deciding — rather than buying, or forgetting.

**Not browsers, and not bookmarkers** — see §0. Someone who saves for inspiration with no
intention of buying is a different user on a different problem, and is out of scope.

**A behaviour, not a demographic**, and that is a finding rather than an evasion. Half the
research corpus's fashion mentions carry no segment information at all; two models agreed on
the segment tag only 60% of the time; and the survey has 19 qualifying respondents, which may
be too few to cut at all.

**Proposed observable definition** — offered so it can be built against rather than argued
about: *within a 30-day window, saved at least one fashion item and performed at least one
verification action on it — opened the size chart, opened the review photographs, left the
item for search, or ordered two sizes of the same item.*

> **This is a proposal, not a measurement.** There is no access to Myntra's telemetry. Nobody
> has counted this group. **Do not state a size for it.**

---

## 4. The root cause

The listing describes **the garment**.
The shopper needs to know about **the garment on a body like theirs**.
Nothing on the page carries the second thing.

So they leave and go find another body — in a review photograph, in a friend, or in a changing
room. Every workaround in §7 is a shopper closing that gap by hand.

---

## 5. The business metric, and where the problem sits in it

### The goal, verbatim from the brief

> *"Increase the percentage of **users** who purchase **at least one** item from their wishlist
> **within 30 days** of adding it."*

Three words do all the work:

- **users** — the unit is a person, not a saved item. A user with 40 saves and 1 purchase is a
  **success**, not a 2.5% conversion. **Never write this as a per-item conversion rate.**
- **at least one** — the user only has to get over the line once. Items 2–40 are spare
  attempts, not failures. A wishlist is a portfolio: 40 saves are 40 chances at one outcome.
- **within 30 days** — the clock starts at the **save**, not at the visit.

### The decomposition

Six rates, each measured only on whoever survived the one before it — so they **multiply**,
they do not add. Every term reads *"for at least one saved item"*, never *"for every item"*.

```
% of users who buy ≥1 saved item within 30 days of saving it
      =  U1 × U2 × U3 × U4 × U5 × U6

  U1  Intent presence      Was any save actually "I want this", not "remember this"?
  U2  Return               Did they come back to a saved item inside the 30 days?
  U3  Viable candidate     Was ≥1 saved item still buyable — listed, in stock, their size?
  U4  Doubt resolution     Did they settle their remaining doubt on ≥1 of those?
  U5  Chosen here          Did they buy it on Myntra rather than elsewhere or offline?
  U6  Checkout completion  Did payment, address and delivery actually go through?
```

### Where the chosen problem lives

```
U4  Doubt resolution
 ├── 4a  Fit confidence  ....................................  OURS, all of it
 │    ├── 4a-i    Size-chart completeness              [Fast]
 │    ├── 4a-ii   Per-brand size consistency           [Slow]
 │    ├── 4a-iii  Fit-feedback coverage                [Fast]
 │    └── 4a-iv   Size-recommendation accuracy         [Medium]
 ├── 4b  Product-truth confidence
 │    └── 4b-ii   Customer-photo coverage    [Fast]  ....... OURS, this leaf only
 ├── 4c  Evidence sufficiency        (not ours)
 ├── 4d  Service confidence          (not ours — and contested, see §9)
 └── 4e  Value confidence            (not ours)
```

*Fast* = within a quarter · *Medium* = 1–2 quarters · *Slow* = 2+ quarters, usually because it
is an operations problem rather than a product one.

### Two structural facts that can cancel any solution

- **U3 is the only hard gate in the chain.** A **hard gate** is a step nothing downstream can
  compensate for. If none of a user's saved items is still listed, in stock, in their size and
  deliverable to them, every improvement below is multiplied by zero — however good the fit
  evidence has become.
- **The 30-day clock starts at the save.** Anything that resolves the doubt slowly — waiting
  for a friend's reply, a restock, or a trip to a shop — pushes the user past day 30 even when
  it eventually produces a purchase. **A solution that resolves doubt in one session is worth
  more than a better one that takes three weeks.**

---

## 6. The evidence

**There are three evidence tiers and they are never mixed.** No table and no sentence below
combines two of them. **Preserve this separation in anything you write.**

### Tier 1 — our own counts, from an AI discovery engine run over public shopper text

**Base: 191 fashion mentions, out of 435 coded mentions.** Always cite the denominator.

| What | Count |
|---|---|
| Mentions mapping to U4, doubt resolution | 148 of 191 · 77.5% |
| Branch 4a, fit confidence | 27 of 191 · 14.1% |
| Appearance-on-me uncertainty, one leaf inside 4b | 5 of 191 · 2.6% |
| **Everything the chosen problem covers** (27 + 5) | **32 of 191 · 16.8%** |
| Price — the expected answer, for contrast | 6 of 191 · 3.1% |

**The engine refused to pick a winner, and you must not pretend otherwise.** Its top four
fashion blockers — quality & durability doubt (28), return safety net unreliable (28), size &
fit uncertainty (27), fulfilment track record (24) — are **statistically inseparable at
n=191**. The gaps between them are smaller than the sampling noise, and severity was
deliberately left out of the codebook, so there is no "how badly does it hurt" column either.
**The 32 above is not a claim to have beaten the other branches.** The problem was chosen on a
written selection rule, not on volume.

### Tier 2 — the survey

**Base: 19 qualifying respondents**, except rows marked *savers*, which are out of **17**.
**Never compute a percentage on these.** Counts against a named base only.

| What | Count |
|---|---|
| Ticked *wasn't sure it would fit* **or** *wasn't sure how it would look on me*, counted once per person | 12 of 19 |
| Named one of those two as the blocker that **mattered most** — 4 fit, 4 look-on-me | **8 of 19** |
| Hunt photographs from real buyers rather than the brand's — the most-ticked behaviour in the whole form | **14 of 19** |
| Perform at least one evidence-assembly behaviour. **Not one decides on the listing alone** | **19 of 19** |
| Perform at least one fit-evidence behaviour specifically | 13 of 19 |
| Keep track of their size across different brands | 8 of 19 |
| Order two sizes, planning to return one | 5 of 19 |
| Ask a friend or someone at home before buying | 5 of 19 |
| Read the return policy *before* deciding to buy | 10 of 19 |
| **Savers** who completed the purchase somewhere else — 5 in a physical shop, 3 on a different app | **8 of 17** |
| Waited and never bought that item at all | 8 of 19 |

**The survey disagrees with itself, and the disagreement is its most valuable result.**

| | Unprompted, open box *(17 savers)* | Ranked list, "mattered most" *(19 qualifying)* |
|---|---|---|
| Money — worth it, waiting for a sale, can't afford | **9** | 2 |
| Fit and appearance-on-me | 2 | **8** |
| Quality & fabric | 2 | 2 |
| Return safety net | 0 | 1 |

Given an open box, people say money. Given a list, money collapses to 2 and fit-and-appearance
rises to 8. **This exact reversal was written down as the most interesting possible outcome
before the form ran**, and the form was ordered to make it visible.

**Why the ranked answer is trusted over the unprompted one:** behaviour agrees with it, and
behaviour is harder to flatter yourself with. Nobody keeps a per-brand size map in their head,
or orders two sizes planning to return one, over a price.

> **Say this out loud in any deliverable:** 8 of 19 is not a majority, and 19 self-selected
> respondents is a small base. This is a directional instrument and must be reported as one.

**What killed the waits was not price.** Of the 8 who waited and never bought, the reasons in
their own words were *"I forgot about it!"* and *"Wanted to buy later but it got out of
stock"* — forgetting and stock, not cost.

### Tier 3 — published research

Always cite with the study's own sample size.

| Finding | Their n | What it constrains |
|---|---|---|
| Users of a size-finder tool returned **more** items, not fewer | 496,365 items | **No solution may promise a returns reduction.** It has to be instrumented and measured, never assumed |

---

## 7. What shoppers already do instead

The research recorded eight workaround themes. **Five of the eight are the same underlying
act: the shopper assembling evidence the listing did not provide.** Of 124 workaround mentions
in the corpus, 47 are fashion.

Three of them are close to a free specification, because each is a job somebody is already
doing by hand:

- **Keeping a private per-brand size map** — *in this brand I am an L, in that one an M*
- **Ordering two sizes and using the bedroom as a fitting room**
- **Trying the brand in a shop once, then buying online afterwards**

---

## 8. Scope, and the constraints you must work inside

### Scope — one problem is built, two are carried

The deliverable presents three problems and narrows to one. The other two are **not** further
things to build.

| The three problems | Status |
|---|---|
| **Will it fit and look right on me** | **The one being built** |
| **Is this worth the money** | Carried as a **secondary benefit** of the same fix — a photograph of worn cloth is evidence about cloth |
| **Can I risk it here, or should I check elsewhere** | Carried as **two constraints** — resolve the doubt in one session, and do not weaken the return safety net |

### Constraints — four, non-negotiable, any option must clear all four

| Constraint | Why | What it rules out |
|---|---|---|
| **No monetary incentive** | A hard constraint in the original brief | Discounts, coupons, cashback. A **price alert is allowed** — telling someone *when* the price moved is not changing *what they pay* |
| **Resolve it inside one session** | The 30-day clock starts at the save | Anything whose answer arrives days later — a friend's reply, a restock, a trip to a shop |
| **Do not weaken the return safety net** | 10 of 19 read the return policy *before* deciding to buy. It is working as a decision aid, not failing | Trading return generosity for fit confidence |
| **Do not promise a returns reduction** | The 496,365-item study in §6 found the opposite | Claiming fewer returns as a benefit. Instrument it; do not assume it |

### Also out of bounds

- **"Help me find something to buy."** That is discovery. The save has already happened; the
  pre-desire question is explicitly out of scope for this project.
- **Price competitiveness.** Cannot move without money, which the brief forecloses.

---

## 9. What is assumed rather than proven

Name these yourself before a reader finds them. A reader who finds them unaided stops trusting
everything else.

- **The causal direction is self-reported, not observed.** §1 has the evidence and it points
  the right way. What is missing is confirmation from behaviour: U1, intent presence, is
  unmeasured, so nothing in telemetry separates *"I want this"* from *"remember this"*, and no
  observed data ties a particular save to a particular doubt. **Supported by what people say,
  unconfirmed by what we can watch — not unsupported.**
- **The research corpus is nearly blind on wishlists by construction.** Only **5 of 191**
  fashion mentions come from items that name a wishlist at all. Nobody narrates coming back to
  a saved item. This is reachable by telemetry or by asking people, not by reading public text.
- **We do not know *where* the hunting happens.** The survey establishes that a save sends
  people looking for reviews and photographs; it never asks whether they look on Myntra, on
  Google, on Instagram, or in a shop. **This gap is not closed by assumption anywhere, and you
  must not close it either.**
- **A contested placement, unresolved.** Return safety net (28) and fulfilment track record
  (24) sit at U4 but may belong at U5 — *distrust of the platform* rather than *doubt about
  this order*. That is 52 of 191 mentions, carried as an open rival explanation.
- **Three of the six metric terms cannot be measured at all today** — U1, U4 and U5. The tree
  is a frame, not a funnel reading. No term in it has a measured value.

---

## 10. Rules for anything you write

**Evidence**

1. **Never mix the three tiers** in one table or one sentence — our counts, published
   research, survey answers. Each has its own base and they are not comparable.
2. **Every count carries its denominator.** 191 fashion mentions · 19 qualifying respondents ·
   17 savers · the study's own n.
3. **Never compute a percentage on the survey.** Counts against a named base only.
4. **Never invent a number, a quote, or a user.** Real numbers get a source; illustrative
   numbers get labelled `[assumed]`.
5. **The business metric is user-level** — *% of users who buy at least one saved item within
   30 days* — never a per-item conversion rate.

**Claims that are specifically forbidden**

- ❌ Any percentage **of users** from the engine. Every engine figure is a share of *mentions*;
  it measured conversation, not people.
- ❌ Any ranking within the top four fashion blockers. They are inseparable at n=191.
- ❌ That 77.5% of lost conversions sit at U4. It means 77.5% of what shoppers *talked about*
  maps to U4.
- ❌ That a bigger branch beats a smaller one. A branch is bigger because more drivers were
  grouped into it.
- ❌ That checkout (U6) is healthy because it carries zero mentions. The engine screened for
  pre-purchase hesitation, so a checkout failure could not have surfaced. **Unmeasured, not
  fine.**
- ❌ That the survey's 8 of 19 is a majority finding.
- ❌ Any vendor conversion or returns figure — *"50–150% higher conversion"*, *"20.1% return
  reduction"* and similar are fit-tech marketing with no independent sample. They do not
  qualify as evidence here and must not appear in any deliverable.

---

## 11. What happens next

**Stage 6 — the solution space.** Two steps, neither done:

- **6.1 — Generate 3–4 genuinely different options.** They must differ in **mechanism**, not
  in wording. None may rely on a discount, coupon or cashback.
- **6.2 — Pick one, with the rationale shown.** The chosen option is scored against the same
  criteria as the rejected ones, and every rejection carries a stated reason. **Options
  rejected on a constraint are worth showing rather than hiding** — they demonstrate the
  constraint was real.

Then: Stage 7 builds an MVP (the brief accepts a platform feature, an AI workflow, an agent, or
a standalone experience) · Stage 8 defines success metrics, leading and guardrail · Stage 9
lists risks with mitigations.

**Two useful angles for 6.1:**

- **Do not let the hunt leave.** The save is the moment intent is highest and the shopper is
  still on the screen. Make the save itself begin the answer instead of filing the item and
  going quiet.
- **Earn the return, if they have already gone.** A notification saying *"you saved this"*
  carries no new information and is a nag. The trigger has to be **the arrival of the thing
  they left to find** — someone their size posted a photograph or a fit report.

**One market-scan finding worth carrying:** size recommenders (*"what size do you take in
another brand?"*) are shipped by every large fashion platform and the blocker persists anyway.
Buyer photographs filterable by height and size worn are **not** crowded, and off-platform
information seeking is the least crowded space in the category.

---

## 12. Optional — where the underlying work lives

**Not required reading.** Everything above is self-contained. These are for checking a figure
or seeing the workings.

| What | File |
|---|---|
| How the problem was chosen — the rule, the scores, why each runner-up lost | `synthesis/problem-selection.md` |
| The problem in the brief's six required terms, plus the evolution of thinking | `synthesis/problem-definition.md` |
| The locked statement, consolidated | `synthesis/problem-statement.md` |
| The full metric tree, all 36 leaves, all 14 drivers tagged | `synthesis/metric-decomposition.md` |
| The tree as a diagram | `synthesis/metric-tree.mmd` |
| Survey results, question by question | `research/survey/findings.md` |
| The eight workarounds, with quotes | `analysis/workaround-themes.md` |
| Driver counts, fashion-only, all 14 | `analysis/ranked-table.csv` |
| Open rival explanations and the ten spec questions | `analysis/hypothesis.md` |
| The job, constraints, levers and market scan for Stage 6 | `synthesis/solution-options.md` |
| Plain-English definitions of every technical term | `docs/glossary.md` |
| Execution order — work the next unticked step | `ROADMAP.md` |
