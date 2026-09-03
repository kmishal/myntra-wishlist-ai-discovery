# Solution space — Part 5 rationale

**ROADMAP Stage 6. Started 3 September 2026.**

> **Status: step 6.1 is NOT complete.** This file currently holds the *inputs* to the option
> set — the job, the constraints, the market scan and the two levers. The 3–4 options
> themselves, and the pick with its rationale, are still to be written. ROADMAP 6.1 and 6.2
> stay unticked until they are.

**The three rules this file inherits** (`ROADMAP.md`): the business metric is user-level, not
item-level · the three evidence tiers never share a table or a sentence · no percentage is
ever computed on the survey.

---

## 1. The job to be done

**JTBD** (jobs to be done) states what someone is trying to get done in their own terms, so
that the solution is not smuggled into the wording of the problem. Definition in
`docs/glossary.md`.

> **When I've saved something I already want but the listing won't tell me how it will sit on
> a body like mine, I want to see it worn by someone my size who will say whether it ran
> true — so I can commit now, instead of gambling on a return or going to a shop.**

Every clause is carried by a count. **Base: 19 qualifying respondents**, except the two rows
marked *savers*, which are out of **17**. The two bases are never mixed in one sentence.

| Clause | What holds it up | Question |
|---|---|---|
| *"something I already want"* | 9 of 19 say a save sends them looking for reviews, photos or what other people said | Q8 |
| *"won't tell me how it will sit on a body like mine"* | 12 of 19 ticked *wasn't sure it would fit* or *wasn't sure how it would look on me*, counted once per person; 8 of 19 named one of the two as the blocker that mattered most | Q10, Q11 |
| *"worn by someone my size"* | **14 of 19** hunt photographs from real buyers rather than the brand's — the single most-ticked behaviour in the entire form | Q15 |
| *"who will say whether it ran true"* | 13 of 19 perform at least one fit-evidence workaround; 19 of 19 perform at least one evidence-assembly workaround. Not one decides on the listing alone | Q15 |
| *"instead of gambling on a return"* | 10 of 19 read the return policy *before* deciding to buy — it is what makes an uncertain purchase attemptable | Q13 |
| *"or going to a shop"* | 5 of 17 **savers** finished the purchase in a physical shop | Q7 |

### 1a. The related jobs, already performed by hand

Not separate problems — the same job, done manually. Each is close to a free specification,
and all three are in `analysis/workaround-themes.md` with quotes.

- **Keep a private per-brand size map** — *in this brand I am an L, in that one an M*
- **Order two sizes and use the bedroom as a fitting room**
- **Try the brand in a shop once, then buy online afterwards**

### 1b. What this job is *not*

Written down so Stage 6.1 does not drift into solving a different one.

- ❌ **"Help me find something to buy."** That is discovery. The save already happened, and
  `docs/research-programme.md` §1 rules the pre-desire question out of scope.
- ❌ **"Make it cheaper."** Gate B removes it — the brief forecloses monetary incentives.
- ❌ **"Make returns easier."** 10 of 19 already use the returns policy as a decision aid.
  It is working rather than failing; trading it away would swap one blocker for a worse one.

---

## 2. The constraints every option must clear

Four are inherited and non-negotiable. They come from the brief, from the selection, and
from `docs/open-decisions.md`.

| Constraint | Where it comes from | What it rules out |
|---|---|---|
| **No monetary incentive** | The brief's second hard constraint; Gate B in `problem-selection.md` §2 | Discounts, coupons, cashback. A **price alert is allowed** — decision C7 holds that telling someone *when* the price moved is not changing *what they pay* |
| **Resolve it inside one session** | `metric-decomposition.md` §6c; 5 of 17 savers left for a changing room | Anything whose answer arrives days later. A fix that lands after the 30-day window has already been scored a failure |
| **Do not weaken the return safety net** | `problem-selection.md` §7.10; 10 of 19 read the policy before deciding | Any option that trades return generosity for fit confidence |
| **Do not promise a returns reduction** | Decision F2 — one 496,365-item study found size-finder users returned **more** | Claiming fewer returns as a benefit. Stage 8 must instrument it, not assume it |

---

## 3. The two levers

The shopper's own account of what happens is that a save *starts* something. That gives two
places to intervene, and they are not the same lever.

### Lever 1 — do not let the hunt leave

The save is the moment intent is highest and the shopper is still on the screen. The
intervention is to make the save itself begin the answer, rather than record the item and go
quiet. This is the lever the one-session constraint points at: once someone is standing in a
changing room, the platform cannot follow them there — which is exactly why `new-1` lost on
actionability in `problem-selection.md` §7.5.

### Lever 2 — earn the return, if they have already gone

A notification that says *"you saved this"* carries no new information and is a nag. **The
trigger has to be the arrival of the thing they left to find.** Three candidates, ranked:

| Trigger | What it tells them | Which blocker it serves |
|---|---|---|
| **New fit evidence** — someone their size posted photographs or a fit report | The open question now has an answer | **The chosen problem.** The only trigger where the notification *is* the answer |
| **Stock risk** — the size is running out | A real deadline, with no discount in it | The availability gap. 3 of the 8 respondents who waited lost the item to stock while waiting |
| **Price drop** — it reached a price they set | The wait is over | The timing task. 5 of 19 say a save leads them to wait for a sale. Allowed under C7, and Myntra has no price-watch feature as of a check on 25 August 2026 |

**Both levers are the same mechanism used twice** — evidence from buyers at a stated size,
used once to prevent the exit and once to earn the return.

---

## 4. Market scan — what the category already ships

Read against C4 (solution-space crowding) from `problem-selection.md` §3. A mechanism that
every large platform already ships, where the blocker persists anyway, is by that criterion's
own test a fix built on an incomplete diagnosis.

| Mechanism | Serves the job? | Crowded? | Read |
|---|---|---|---|
| **Buyer photographs filterable by height and size worn** | Directly — it is the workaround 14 of 19 already perform by hand | **No.** `docs/context.md` §3 names off-platform information seeking as the least crowded space | Strongest candidate |
| **One-tap fit feedback after delivery** (*ran small · true · ran large*) | Indirectly — it is how the above gets its data without buying it | No | Pairs with the above. Already leaf 4a-iii, banded **Fast** |
| **Model specification and fit note above the imagery** (*model is 5'6", wears M, runs small*) | Partly — one body, and it is not the shopper's | Partly | Parity fix, not a differentiator |
| **Size recommender** (*what size do you take in another brand?*) | Partly | **Heavily.** Every large fashion platform ships one and the blocker persists | §7.8 already records this |
| **Virtual try-on / augmented reality** | Yes, in principle | No | Fails the one-session constraint on build time, not on use |
| **Back-in-stock and price-drop alerts** | A different job — availability and timing | Stock alerts yes; **price-watch no** | Adjacent wins, not the chosen problem |

> **A warning about the numbers in this space.** The headline figures published by fit-tech
> vendors — *"50–150% higher conversion"*, *"20.1% average return reduction"* — are vendor
> marketing. They carry no independent sample and do not clear the Track B qualification bar
> in `research/track-b-plan.md`. **They must not appear in the deck as evidence**, and none is
> counted anywhere in this project.

---

## 5. The evidence gap this file cannot close

**We do not know where the hunting happens.** Q8 establishes that 9 of 19 go looking for
reviews, photographs or other people's accounts after they save — it never asks whether they
look on Myntra, on Google, on Instagram, or in a shop. That distinction decides which of the
two levers pays more:

- If the hunt mostly happens **on-platform**, lever 1 is nearly the whole answer.
- If it mostly happens **off-platform**, lever 2 has to work hard, and the trigger matters as
  much as the artefact.

The one number pointing at "off-platform" is 5 of 17 savers finishing the purchase in a
physical shop, which is unambiguously off it. That is a floor, not a measure. **This is stated
as a limitation and is not resolved by assumption anywhere in Stage 6.**

---

## 6. What must not be claimed from this file

- ❌ **That the option set exists.** It does not yet. This file holds inputs; 6.1 is unwritten.
- ❌ **That the job statement is a user quote.** It is a synthesis, and each clause names the
  question and base the count comes from.
- ❌ **That vendor conversion or returns figures support anything here.** They are recorded in
  §4 as market context and explicitly excluded from the evidence.
- ❌ **That the survey says the hunt happens off-platform.** It does not ask. See §5.

---

## 7. Sources

- `research/survey/findings.md` — Q8, Q10, Q11, Q13, Q15; bases of 19 qualifying and 17 savers
- `research/survey/responses.csv` — the Q10 union counts, recomputed per person
- `synthesis/problem-selection.md` §7.5, §7.8, §7.10, §7A — actionability, runners-up, what Stage 5 inherits, the RICE cross-check
- `synthesis/problem-definition.md` — the problem in the brief's six terms
- `analysis/workaround-themes.md` — the eight workarounds, with quotes
- `docs/open-decisions.md` — C7 (price alerts allowed), F1 (three problems, one built), F2 (no returns promise), F4 (RICE as a cross-check)
- Market scan, September 2026: [Immerss](https://www.immerss.live/content/fashion-ecommerce-conversion-guide-fix-size-fit-issues/) · [ConvertCart](https://www.convertcart.com/blog/apparel-product-page-examples) · [Shopify](https://www.shopify.com/enterprise/blog/virtual-fitting-rooms) · [Zepic](https://blog.zepic.com/article/how-to-convert-wishlist-saves-into-revenue-complete-guide-for-ecommerce-brands) · [Flits](https://www.getflits.com/blog/7-ways-to-use-wishlists-for-retargeting-campaigns). **Trade press and vendor material, not qualifying Track B findings.**
