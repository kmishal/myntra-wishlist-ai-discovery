# Breaking down the business metric — user-level

**Part 2 of the assignment. ROADMAP steps 1.1 and 1.2.**

This file turns the business goal into a chain of user behaviours, then hangs every driver
the discovery engine found onto the link in that chain it breaks.

It is built **user-level**, on the brief's own wording. That choice is not cosmetic — §6
sets out what it changes, and it changes more than the arithmetic.

---

## 1. The metric, stated precisely

The brief's goal, verbatim:

> *"Increase the percentage of **users** who purchase **at least one** item from their
> wishlist **within 30 days** of adding it."*

Three words in that sentence do all the work, and each forces a definition.

| Word | The definition it forces | Why it matters |
|---|---|---|
| **users** | The unit is a person, not a saved item. Denominator = users who saved ≥1 item in the period | A user with 40 saves and 1 purchase is a **success**, not a 2.5% conversion |
| **at least one** | The user needs to get over the line **once**. Items 2–40 are spare attempts, not failures | Turns the wishlist into a portfolio: many chances at one outcome |
| **within 30 days** | The clock starts at the *save*, not at the visit | A save made for a festive sale six weeks out is scored a failure. Read seasonality against the calendar, not the number |

**Stated formally:**

> Of all users who saved at least one item in the period, the share who bought at least one
> of those saved items on Myntra within 30 days of that item's save.

**Two boundary calls, both arguable, both stated rather than hidden:**

- **Same item, same platform.** Buying something *else* on Myntra is a different success and
  is not counted here. Buying the same item on Ajio is a loss — and the most commercially
  interesting kind, which is why it gets its own term at U5 rather than being ignored.
- **Attribution = the most recent save**, if an item was saved more than once. Simplest
  defensible rule; it undercounts long-considered items.

---

## 2. The decomposition

Six terms, each a rate **over users**, each conditional on the one before it. They multiply
because each is defined on the survivors of the previous term.

```
% of users who buy ≥1 saved item within 30 days of saving it
        │
        │   =  U1 × U2 × U3 × U4 × U5 × U6
        │
  U1 ── Intent presence       Was any save actually "I want this", not "remember this"?
  U2 ── Return                Did they come back to a saved item inside the 30 days?
  U3 ── Viable candidate      Was ≥1 saved item still buyable — listed, in stock, their size?
  U4 ── Doubt resolution      Did they settle their remaining doubt on ≥1 of those?
  U5 ── Chosen here           Did they buy it on Myntra rather than elsewhere or offline?
  U6 ── Checkout completion   Did payment, address and delivery actually go through?
```

**The user-level property that makes this different from an item-level funnel:** every term
reads *"for at least one item"*, never *"for every item"*. A user does not have to clear
U3 and U4 on all forty saves. They have to clear them once, on one item. That single word
— *one* — is what §6 is about.

Section 3 takes each of these six links two levels further down, to the 36 leaves a product
change would actually touch.

### What each link means, and what would have to change

| # | Term | The user behaviour underneath it | What would have to change for it to rise |
|---|---|---|---|
| **U1** | Intent presence | Whether the person saved *to buy* or saved *to remember* — "I like this, someday" | Capture the reason at save time so the two can be told apart, or give bookmarking its own home. Mostly a **measurement** fix, not a product one |
| **U2** | Return | The person comes back to the wishlist, or to a saved item, inside the window | A reason and a moment to return that is not a discount — restocked, a new review landed, the size is back. The trigger, not the price cut |
| **U3** | Viable candidate | At least one saved item is still listed, in stock, in their size, deliverable to them | Hold, notify or substitute. This is the only **hard gate** in the chain: nothing downstream can rescue a user whose whole wishlist is dead |
| **U4** | Doubt resolution | The person settles what they are still unsure about — fit, quality, what will actually arrive, whether returning it will work | Hand the shopper the evidence they currently go and assemble themselves. **This is where the engine's findings concentrate** |
| **U5** | Chosen here | Having decided to buy, they buy it on Myntra rather than at a competitor or in a shop | Platform trust, and closing off the reasons to go and verify somewhere else before committing |
| **U6** | Checkout completion | Payment, address and delivery complete | Ordinary checkout-funnel work. Nothing in the engine's evidence touches it |

---

## 3. The tree — three levels down, 36 leaves

Level 1 is the six links above. Level 2 splits each link into the *kinds* of thing that
break it. Level 3 is the leaf: the specific thing a product change would touch.

**Every node inherits "for at least one item".** U3 is not *"are their saves in stock"* — it
is *"is **any one** of their saves still buyable". That propagates all the way to the leaves,
and §6 is what it does to the strategy.

**Team ownership is deliberately not assigned.** We have no visibility into how Myntra's
organisation is actually divided, and inventing an org chart would put 36 fabricated facts
into a deliverable. Speed is estimated: **Fast** (within a quarter) · **Medium** (1–2
quarters) · **Slow** (2+ quarters, usually because it is operations rather than product).

```
% of users who buy ≥1 saved item within 30 days of saving it
│
├── U1  INTENT PRESENCE ................ ≥1 save was meant to become a purchase
│    ├── 1a  Save-motive legibility
│    │    ├── 1a-i   Motive captured at save time
│    │    └── 1a-ii  Buy-intent saves per user
│    ├── 1b  Inspiration-only users ..... never convertible on this metric
│    └── 1c  Gift savers ................ a different clock entirely
│
├── U2  RETURN ........................ comes back to ≥1 saved item in-window
│    ├── 2a  Self-initiated
│    │    ├── 2a-i   Wishlist open rate per user
│    │    └── 2a-ii  In-list findability .......... degrades as the list grows
│    ├── 2b  Notified
│    │    ├── 2b-i   Non-price trigger coverage ... share of users with any live trigger
│    │    └── 2b-ii  Notification → saved item
│    └── 2c  Organic re-encounter ....... meets a saved item again in browse or search
│
├── U3  VIABLE CANDIDATE .............. ≥1 saved item still buyable   ⟵ HARD GATE
│    ├── 3a  ≥1 saved item still listed
│    ├── 3b  ≥1 in their size or variant
│    └── 3c  ≥1 deliverable to their pincode
│
├── U4  DOUBT RESOLUTION .............. settles doubt on ≥1 viable item
│    ├── 4a  Fit confidence ................ [item-scoped]   27 · 14.1%
│    │    ├── 4a-i    Size-chart completeness
│    │    ├── 4a-ii   Per-brand size consistency
│    │    ├── 4a-iii  Fit-feedback coverage
│    │    └── 4a-iv   Size-recommendation accuracy
│    ├── 4b  Product-truth confidence ...... [item-scoped]   42 · 22.0%
│    │    ├── 4b-i    Photo fidelity
│    │    ├── 4b-ii   Customer-photo coverage
│    │    └── 4b-iii  Material / spec completeness
│    ├── 4c  Evidence sufficiency .......... [item-scoped]    7 ·  3.7%
│    │    ├── 4c-i    Review coverage
│    │    └── 4c-ii   Review trustworthiness
│    ├── 4d  Service confidence ............ [ACCOUNT-SCOPED] 61 · 31.9%  ⟵ contested, may sit at U5
│    │    ├── 4d-i    Return-policy clarity at the moment of doubt
│    │    ├── 4d-ii   Refund cycle time
│    │    ├── 4d-iii  Refund failure rate
│    │    ├── 4d-iv   Delivery accuracy
│    │    └── 4d-v    Authenticity assurance
│    └── 4e  Value confidence .............. [item-scoped]   11 ·  5.8%
│         ├── 4e-i    Price-vs-quality evidence
│         └── 4e-ii   Comparable-item context, on Myntra
│
├── U5  CHOSEN HERE ................... buys it, and buys it here
│    ├── 5a  Off-platform verification leak
│    │    ├── 5a-i    Competitor price-check
│    │    ├── 5a-ii   Offline try-on
│    │    └── 5a-iii  Return-after-leaving ........ decides whether 5a is a leak or a detour
│    ├── 5b  Substitute capture ............ 12 · 6.3%
│    └── 5c  Price competitiveness .......... OUT OF BOUNDS — cannot move without money
│
└── U6  CHECKOUT COMPLETION ........... payment and delivery details go through
     ├── 6a  Cart → payment start
     ├── 6b  Payment success rate
     └── 6c  Address / serviceability pass
```

**Two structural notes.**

- **U3 is the only hard gate.** If nothing in the wishlist is still buyable, every leaf
  downstream is multiplied by zero, however good the fit evidence is.
- **Within U4 the sub-branches are additive over mentions but multiplicative over a person.**
  One shopper needs fit confidence *and* service confidence on the same item. Reading 4a–4e
  as five independent fixes is the mistake this tree exists to prevent.

### How to read the counts on level 2

The figures beside 4a–4e and 5b are the **same 191 fashion mentions, regrouped** — not new
evidence. 27 + 42 + 7 + 61 + 11 = 148, which is U4's total. The grouping is a judgement:
4b bundles quality doubt (28), listing can't be trusted (9) and appearance-on-me (5); 4d
bundles return safety net (28), fulfilment track record (24) and authenticity doubt (9).

**This regrouping must not be used to rank the top four blockers against each other.** They
are inseparable at n=191. A larger level-2 bucket means more drivers were grouped into it,
not that any one of them beats any other.

### U1 — Intent presence

| Leaf | Speed | What moves it |
|---|---|---|
| 1a-i Motive captured at save time | Medium | A one-tap "why" at the moment of saving. **Nothing else on this branch can move until this exists** |
| 1a-ii Buy-intent saves per user | Medium | Same instrumentation. Once visible, the four motives become four separate funnels rather than one blurred pool |
| 1b Inspiration-only users | Medium | Give browsing its own surface — a board, a collection — so it stops diluting the buy-intent denominator |
| 1c Gift savers | Medium | A separate list type. A 30-day window is the wrong clock for gifting and scores those users as failures |

> **U1 is a measurement problem before it is a product problem.** Every figure further down
> this tree sits on a denominator that mixes four different intentions.

### U2 — Return

| Leaf | Speed | What moves it |
|---|---|---|
| 2a-i Wishlist open rate | Fast | Entry-point prominence, and a reason to open the list that is not a sale |
| 2a-ii In-list findability | Fast | Sort, filter, folders, search-within-list. Matters more the longer the list gets — and long lists are exactly where the user-level metric has the most spare attempts |
| 2b-i Non-price trigger coverage | Fast | Back-in-stock · size restocked · low stock · a new review or customer photo on a saved item. **All in bounds** — none is a discount |
| 2b-ii Notification → saved item | Fast | Say what changed about *that item*, not that a sale exists. Frequency caps |
| 2c Organic re-encounter | Medium | Resurface saved items in browse and search, marked as already saved |

> **The engine is nearly blind here by construction.** Only 5 of 191 fashion mentions come
> from items that name a wishlist at all. Nobody narrates coming back to a saved item. U2 is
> reachable by telemetry or by asking people — not by reading public text.

### U3 — Viable candidate *(hard gate)*

| Leaf | Speed | What moves it |
|---|---|---|
| 3a ≥1 saved item still listed | Medium | Delisting rules that account for how many people saved the item; keep a page alive with a near-match rather than a dead end |
| 3b ≥1 in their size or variant | Slow | Size-curve depth on heavily-saved items; restock lead time. **Use save counts as a demand signal to buying** |
| 3c ≥1 deliverable to their pincode | Slow | Serviceability expansion. Mostly outside product's control |

> **The cheapest fix in this tree lives here.** Saved items going out of stock and staying
> there — the wishlist decaying into a graveyard — is small by volume (13 of 191) and a hard
> gate by structure. A restock alert costs little and is not a discount.

### U4 — Doubt resolution

| Leaf | Scope | Speed | What moves it |
|---|---|---|---|
| 4a-i Size-chart completeness | item | Fast | Require real garment measurements per item; block listings without them |
| 4a-ii Per-brand size consistency | item | Slow | Brand-level size audits. Shoppers already build this map by hand — it is one of the eight recorded workarounds |
| 4a-iii Fit-feedback coverage | item | **Fast** | A one-tap runs-small / true / runs-large prompt after delivery. Cheap, and it produces exactly the signal shoppers go hunting for |
| 4a-iv Size-recommendation accuracy | item | Medium | Train on kept-versus-returned outcomes, and **publish the accuracy** rather than asserting confidence |
| 4b-i Photo fidelity | item | Medium | Photo standards: consistent lighting, on-model plus flat-lay, no colour post-processing |
| 4b-ii Customer-photo coverage | item | **Fast** | Prompt for a photo at review time; surface buyer photos above product photos. Shoppers are already doing this manually |
| 4b-iii Material / spec completeness | item | Fast | Required fabric, weight, lining, stretch, opacity fields. Quality doubt is 28 of 191 — joint-largest |
| 4c-i Review coverage | item | Medium | Post-delivery review prompts; seed coverage on new listings |
| 4c-ii Review trustworthiness | item | Medium | Verified-purchase labelling, incentivised-review detection |
| 4d-i Return-policy clarity | **account** | **Fast** | State the return terms **on the listing, at the moment of doubt** — a recorded workaround shows people checking the policy to decide whether to buy at all |
| 4d-ii Refund cycle time | **account** | Slow | Actual operational speed. Product can only show it honestly |
| 4d-iii Refund failure rate | **account** | Slow | Dispute handling, quality-check rejections |
| 4d-iv Delivery accuracy | **account** | Slow | Right item, right size, undamaged |
| 4d-v Authenticity assurance | **account** | Medium | Seller verification, and the guarantee shown on the listing |
| 4e-i Price-vs-quality evidence | item | Fast | What justifies this number — fabric, construction, brand standard. **In bounds: an evidence fix, not a price fix** |
| 4e-ii Comparable-item context | item | Medium | Show what else this money buys **on Myntra**, so the comparison happens here rather than at a competitor |

### U5 — Chosen here

| Leaf | Speed | What moves it |
|---|---|---|
| 5a-i Competitor price-check | Medium | Unreachable from public text — it is a behaviour, not a complaint. The workaround themes show it happening |
| 5a-ii Offline try-on | Slow | Note that the purchase often still happens online afterwards. A workaround, not automatically a lost sale |
| 5a-iii Return-after-leaving | Medium | The number that decides whether 5a is a leak or a detour. Currently unknown |
| 5b Substitute capture | Medium | When the saved item is gone, offer the near-match *here*. Shoppers do accept substitutes — sometimes elsewhere |
| 5c Price competitiveness | — | **Out of bounds.** Cannot be moved without money, which the brief excludes |

### U6 — Checkout completion

| Leaf | Speed | What moves it |
|---|---|---|
| 6a Cart → payment start | Fast | Ordinary funnel work |
| 6b Payment success rate | Medium | Gateway retries, method coverage, UPI reliability |
| 6c Address / serviceability pass | Medium | Address quality, cash-on-delivery availability |

> **U6's zero is the instrument, not the truth.** The engine's relevance filter screens for
> *pre-purchase hesitation*, so a checkout failure could not have surfaced even if it were
> rampant. U6 is **unmeasured, not healthy.** Anyone with funnel access should fill it in
> before trusting this tree.

---

## 4. Where each driver sits *(step 1.2)*

All fourteen drivers from `analysis/ranked-table.csv`, tagged to the term they block.
Counts are **fashion mentions, out of 191** — the engine's fashion-only denominator.

| Term | Drivers sitting on it | Fashion mentions | Share of 191 |
|---|---|---|---|
| **U4 — Doubt resolution** | Quality & durability doubt (28) · Return safety net unreliable (28) · Size & fit uncertainty (27) · Fulfilment track record (24) · Value doubt (11) · Authenticity doubt (9) · Listing can't be trusted (9) · Not enough trustworthy information (7) · Appearance-on-me uncertainty (5) | **148** | **77.5%** |
| **U3 — Viable candidate** | Availability gap (13) | 13 | 6.8% |
| **U5 — Chosen here** | Assortment mismatch (12) | 12 | 6.3% |
| **U2 — Return** | Price — waiting for a sale, or can't afford it now (6) | 6 | 3.1% |
| **U1 — Intent presence** | Desire faded / wrong moment (2) | 2 | 1.0% |
| **U6 — Checkout completion** | — | **0** | 0% |
| *Fits no term* | Other (10) | 10 | 5.2% |
| | **Total** | **191** | **100%** |

**The driver that fits no term, named rather than forced:** `Other` (10 fashion mentions,
5.2%) is the engine's residual bucket. It is not a blocker with a shape; it is what did not
match one. It stays unallocated.

### Two assignments that are genuinely contested

Both matter, because between them they cover 52 of the 191 fashion mentions.

1. **Return safety net (28) and Fulfilment track record (24) are placed at U4, but they may
   belong at U5.** At U4 they read as *doubt about this order* — will it fit, will it
   arrive, can I send it back. At U5 they read as *distrust of the platform* — I'll buy this
   elsewhere. `analysis/hypothesis.md` carries this as an open rival explanation
   (H4: "it is platform trust, not product doubt"), unresolved. **Stage 3 — reading the
   survey — is the step that can move it.** If H4 is supported, 52 mentions shift from U4
   to U5 and the shape of this table changes materially.

2. **Assortment mismatch (12) is placed at U5, but part of it is upstream of the wishlist
   entirely** — "Myntra doesn't stock what I want" is a reason not to save, not a reason not
   to buy something saved. The tag is the defensible half; the rest is out of scope for this
   metric.

### The limit on reading this table

The counts are **shares of mentions, not of users and not of saved items**. They say where
the *talk* concentrates, not how much *traffic* each blocker touches. Those are different
claims and the engine cannot make the second one: only 28 of 435 coded mentions come from
items that mention a wishlist at all, and just **5 of those are fashion**
(`analysis/hypothesis.md` §Q2/Q8). Treat this table as *"here is what shoppers say is
unresolved, mapped to where it would bite"* — a map, not a measurement.

**Nothing in this table has a measured value.** U1 to U6 are all currently unmeasured; §5
lists what would have to be instrumented.

---

## 5. Measurement gaps — what would have to be instrumented

| Term | Measurable today? | What is missing |
|---|---|---|
| U1 Intent presence | **No** | No save-reason capture. Intent and bookmarking are one undifferentiated pool |
| U2 Return | Yes, in principle | Needs a wishlist-revisit event tied to the individual saved item, on a 30-day clock from the save |
| U3 Viable candidate | Yes, in principle | Needs stock, size and pincode serviceability resolved *per user per saved item* at revisit time, not at save time |
| U4 Doubt resolution | **No** | Doubt is not an event. Proxies only — PDP dwell, review-section opens, size-chart opens, exits to search |
| U5 Chosen here | **No** | Purchases elsewhere are invisible by definition. Reachable only by survey or panel data |
| U6 Checkout completion | Yes | Standard funnel instrumentation, already exists in any commerce stack |

Three of six terms cannot be measured at all today. That is a finding about the metric, and
it belongs in the success-metrics work at Stage 8 rather than being quietly skipped.

---

## 6. What choosing the *user* as the unit actually changes

This is the section that earns the file its place, and it is an argument, not a measurement.

Under an **item-level** metric, every saved item is a separate contest and the goal is to
raise the average. Under the brief's **user-level** metric, the goal is to get each person
over the line **once**, on their single most winnable item. Three consequences follow.

**a) A wishlist is a portfolio, and more saves means more chances.** A user with forty saves
has forty attempts at one outcome. Improving the *average* item is worth much less than
identifying and clearing the *best* item. This argues for a solution that finds the one item
a person is closest to buying, rather than one that improves every product page equally.

**b) Blockers differ in scope, and scope matters more here than it does item-level.** Some
blockers attach to a single item; others attach to the whole account at once:

| Driver | Scope | Can the user route around it by picking a different saved item? |
|---|---|---|
| Size & fit uncertainty | **Item-scoped** — this garment, this brand's sizing | Yes — a different saved item may be a familiar brand |
| Quality & durability doubt | **Mostly item-scoped** — this fabric, this seller | Largely yes |
| Return safety net unreliable | **Account-scoped** — the policy is the same for everything | **No** — it blocks all forty items simultaneously |
| Fulfilment track record | **Account-scoped** — the same courier, the same address | **No** — same |

An account-scoped blocker takes out the entire portfolio in one move. An item-scoped one
takes out a single attempt out of forty. Under a *user-level* metric these are structurally
different, even at identical mention counts.

**This is offered to Stage 4 as a candidate tie-breaker, not applied here.** It is a
structural property of each driver, not an evidence ranking, and it must not be used to
claim one of the top four is bigger or worse than another — they remain inseparable at
n=191. Whether scope is admitted as a criterion is Stage 2's decision (the selection rule),
and applying it is Stage 4's job.

**c) The 30-day clock is a design constraint, not just a definition.** Anything that
resolves doubt *slowly* — waiting for a restock, waiting for a sale, waiting for a friend's
opinion — pushes the user past the window even when it eventually produces a purchase. A
solution that resolves doubt in one session is worth more than a better one that resolves it
in three weeks.

---

## 7. What must not be claimed from this file

- ❌ **Any percentage of users.** Every figure here is a share of *mentions*. The engine
  measured conversation, not people.
- ❌ **Any value for U1–U6.** No term in this chain has been measured. The tree is a frame.
- ❌ **Any severity or damage claim.** Severity was dropped from the engine's codebook —
  ranking is by volume of mentions alone.
- ❌ **Any ranking within the top four fashion blockers** — return safety net (28), quality
  & durability (28), size & fit (27), fulfilment track record (24). They are inseparable at
  n=191. §6b describes a structural *property*, which is not a ranking.
- ❌ **Any Track B (published research) number mixed into these counts.** Nothing in this
  file comes from Track B.
- ❌ **That a larger level-2 bucket in §3 beats a smaller one.** A bucket is large because
  more drivers were grouped into it, not because any one of them outranks any other.
- ❌ **That U6's zero means checkout is healthy.** The engine's filter screens for
  pre-purchase hesitation, so a checkout failure could not have surfaced. Unmeasured, not fine.
- ❌ **That U4's 77.5% means 77.5% of lost conversions sit at U4.** It means 77.5% of what
  shoppers talked about maps to U4.

---

## 8. Sources

| What | Where |
|---|---|
| The business goal, verbatim | `docs/assignment_brief.md` §1 |
| Driver counts, fashion-only, all 14 | `analysis/ranked-table.csv` columns `fashion_only_mentions`, `fashion_only_share_pct` |
| The four inseparable blockers, and Q2/Q8 on wishlist reach | `analysis/hypothesis.md` §Q3, §"Q2 and Q8 — the wishlist questions, honestly" |
| H4, the platform-trust rival explanation | `analysis/hypothesis.md` §"Four rival explanations" |
| The banned claims this file's §7 inherits | `analysis/hypothesis.md` §"What must not be said about any of this" |
