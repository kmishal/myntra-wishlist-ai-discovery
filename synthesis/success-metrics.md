# Success measures for WhatsApp Fit Watch

**ROADMAP Stage 8. Completed 5 September 2026.**

> **Decision:** one business outcome decides whether Fit Watch worked. Everything else either
> explains the path or catches harm. No target is set before the baseline and experiment power are
> known.

The business metric is user-level: **the percentage of eligible users who purchase at least one
saved item within 30 days of saving it.** A person with forty saves and one qualifying purchase
counts once as a success.

---

## 1. The experiment is layered

The Evidence Drawer and the later alert answer different questions, so they are tested separately.

| Phase | Comparison | Decision it supports |
|---|---|---|
| **1 · Same-session evidence** | Current save experience versus size-specific verified evidence at save and revisit | Does relevant evidence help users resolve doubt? |
| **2 · Fit Watch alert** | No evidence alert versus one requested alert when qualifying new evidence arrives | Does new evidence restore a postponed decision? |

The unit is the **user**, not the saved item. Each eligible user enters one group and stays in that
group even if they do not follow, receive an alert or open it. This prevents engagement from being
mistaken for impact.

Price and stock stay out of both tests. Otherwise a purchase change could come from money or
urgency rather than evidence.

---

## 2. The one number

### User-level 30-day saved-item purchase rate

**Definition**

> Number of assigned eligible users who purchase at least one item they saved during the defined
> entry event, within 30 days of that save ÷ all assigned eligible users.

**Why this is the decision metric**

- It is the business goal stated in the brief.
- It rewards getting each person over the line on one saved item rather than nudging every item.
- It counts non-followers and users who never receive a qualifying review, so sparse coverage
  cannot disappear from the result.

**How it is read**

- Compare treatment with a concurrent control group.
- Report the absolute difference and the uncertainty around it.
- Report purchase of the watched item as a diagnostic only; it never replaces the user-level goal.

**What is missing today**

`synthesis/metric-decomposition.md` records that intent presence, doubt resolution and chosen-here
cannot be measured directly. The experiment therefore needs assignment, save, evidence exposure,
purchase and suppression events joined at user level before a target can be set.

---

## 3. Early signs

These move before the 30-day outcome and explain whether the feature had a fair chance to work.
They are diagnostics, not success claims.

| Measure | Definition | Why it matters |
|---|---|---|
| **Usable evidence coverage** | Eligible users whose saved product-size pair has at least one verified, approved, meaningful fit signal ÷ eligible users | Tests whether the Evidence Drawer can reach enough people to matter |
| **Qualifying new-evidence incidence** | Following users whose exact product-size pair receives meaningful new evidence inside the remaining 30-day window ÷ following users | Tests the largest unsupported Fit Watch assumption: whether the alert opportunity exists |
| **Follow acceptance** | Users who deliberately start a watch ÷ users shown the Follow choice | Confirms explicit demand for the later update without treating acceptance as purchase impact |
| **Evidence destination success** | Alert clicks that open the exact product, size and new evidence ÷ alert clicks | A message that returns the shopper to another hunt has failed even if it was opened |

The first two should be produced by a 30-day historical replay before a real alert pilot. If exact
product-size events are too sparse, narrow the pilot to high-review-velocity categories or stop the
alert layer.

---

## 4. Later proof

The first result can be novelty. Later proof asks whether the outcome survives repetition.

| Measure | Definition | Why it matters |
|---|---|---|
| **30-day purchase effect by entry cohort** | Treatment-control difference in the one number for each successive group of users entering the experiment | Shows whether the result persists after the first launch cohort |
| **Effect among savers who verify** | The same user-level treatment-control comparison among the behaviour group defined before assignment | Tests whether the selected segment benefits without redefining the audience after seeing results |
| **External-verification need** | Short post-exposure response on whether the shopper still had to search elsewhere | Checks the proposed mechanism; it explains a purchase result but cannot replace it |

No cohort count or persistence threshold is set here. The data team must calculate how many users
are needed to detect a decision-relevant change before launch.

---

## 5. What must not get worse

| Guardrail | Definition | Why it can veto a purchase lift |
|---|---|---|
| **Purchase quality** | Cancellations, multi-size ordering, return initiation and fit-related return reasons by experiment group after the outcomes mature | More purchases are not a clean win if the feature creates rushed or lower-quality decisions |
| **Messaging trust** | WhatsApp opt-outs, blocks, reports and messages sent after consent withdrawal | Fit Watch borrows a sensitive communication channel; damage can outlast the test |
| **Evidence integrity** | Incorrect product, variant or size links; unverified or unapproved evidence shown as qualified | One false personal claim can destroy the mechanism the feature depends on |
| **Journey reliability** | Failed deep links, unavailable variants at open and stale destination states | The alert spends attention once; a broken landing wastes it |

Two rules are absolute for launch: **zero sends without valid consent or after withdrawal**, and
**no known incorrect product-variant-size linkage**. Statistical thresholds for the monitored
guardrails require baseline rates and are deliberately not invented.

Returns remain a guardrail, never a promised benefit. The published 496,365-item study found that
users of a size tool returned more, so any claim of a reduction would outrun the evidence.

---

## 6. Decision rules

- **Continue:** the user-level 30-day outcome improves against control, the change is large enough
  to matter, and no trust or purchase-quality guardrail deteriorates materially.
- **Revise:** users find the evidence useful but coverage or new-review incidence is too sparse.
  Narrow the eligible catalogue, improve structured fit capture, or test Size Memory.
- **Stop:** opens rise without purchase, incorrect matching appears, consent failures occur, or
  opt-outs, complaints, cancellations, multi-size ordering or returns worsen enough to erase the
  business value.
- **Reconsider the problem:** both the same-session evidence test and a well-covered alert test fail
  while relevance and delivery quality are demonstrably high.

---

## 7. Sources

- `docs/assignment_brief.md` — the user-level 30-day business metric
- `synthesis/metric-decomposition.md` — six-term chain and the three terms unmeasurable today
- `synthesis/problem-definition.md` — chosen problem, behaviour segment and one-session constraint
- `synthesis/solution-options.md` — layered solution, RICE assumptions and coverage uncertainty
- `prototype/fit-watch/architecture.md` — state, events, qualification and suppression design
- `prototype/fit-watch/edgecases.md` — trust, integrity and journey failure states
- User-supplied `Fit_Solutions_RICE_Deck_Content.md`, 5 September 2026 — experiment sequence and provisional RICE inputs
