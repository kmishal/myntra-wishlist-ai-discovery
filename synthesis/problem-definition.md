# Defining the problem — Part 4

**ROADMAP steps 5.1, 5.2 and 5.3. Written 3 September 2026.**

The problem was chosen at Stage 4 and the working is in `synthesis/problem-selection.md` §7,
including a written reason each runner-up lost. This file does the next job: state the
problem in the six terms the brief asks for, each one evidenced rather than asserted, and
show the chain of thinking that arrived at it.

**The three rules this file inherits** (`ROADMAP.md`): the business metric is user-level, not
item-level · the three evidence tiers never share a table or a sentence · no percentage is
ever computed on the survey.

---

## 0. The problem, stated once

> **The shopper wants the item. What stops them buying it now is that the listing cannot tell
> them how it will fit, or how it will look on a body like theirs. So they save it — not as a
> wish, but as a way of holding the item open — and go and assemble that evidence themselves:
> from other buyers' photographs, from a friend, from a per-brand size map they keep in their
> head, or from a changing room. The save waits until they find it, or dies while they are
> looking.**

Against the candidate list: **drivers 1 and 2 — size & fit uncertainty and appearance-on-me
uncertainty**, sitting at **U4 · 4a and 4b-ii** of the metric decomposition.

**One of three, and the only one being built.** `docs/open-decisions.md` **F1** requires the
problem section to present three problems and then narrow to one — *will it fit and look right
on me* · *is this worth the money* · *can I risk it here, or should I check elsewhere*. The
statement above is that one. The other two are carried into Stage 6 as a secondary benefit of
its fix and as two design constraints, not as further things to build. The grouping, and the
criterion each of the other two lost on, are in `synthesis/problem-selection.md` §7.6a.

### The direction of the arrow

The statement above leads with the **cause** — the doubt is what stops the purchase, and the
save is the holding action it produces. It was reworded to do so on 3 September 2026; it
previously opened *"After saving a fashion item they already want…"*, which gave only the
sequence. Part 1 of the brief asks for both, in three of its ten questions:

- **Q1 — *"Why do users add fashion products to their wishlist?"*** → the cause.
- **Q3 — *"What uncertainties remain after users have identified a product they like?"*** → the
  residual doubt.
- **Q4 — *"What causes users to postpone a purchase?"*** → the cause again, from the other side.

Stated as a cause:

> **The shopper wants the item. The doubt is what stops them buying it now. Saving is what
> they do instead — a way of holding the item open while they go and get the evidence the
> listing did not give them.**

**The survey asks this head-on, and both of its key questions are about the moment of *not*
buying** — not about browsing, and not about wishlists in general. Q5 is the open box: *"So —
why didn't you buy it?"* Q10 is the prompted list: *"Thinking of times you saved something and
didn't buy it — which of these were true?"* Against Q10, **12 of 19** ticked *wasn't sure it
would fit* or *wasn't sure how it would look on me*, counted once per person. Against Q11 —
*of the ones you ticked, which one mattered most?* — **8 of 19** named one of the two.

**What stops this being a settled fact, stated plainly:**

- It is **self-report, prompted from a list, on 19 self-selected respondents** — not observed
  behaviour.
- **U1, intent presence, is unmeasured.** Nothing in telemetry separates *"I want this"* from
  *"remember this"*, and no observed data ties a particular save to a particular doubt.
- **The engine cannot help here, by construction.** Only 5 of 191 fashion mentions come from
  items that name a wishlist at all. `docs/architecture.md` routes Q1 — *why users add to
  wishlist* — to Track B for exactly this reason: almost nobody narrates why they saved
  something.

**One published finding sits beside this, in its own tier and not merged with ours.** GWI's
*Zeitgeist: Online Purchase Decisions* (UK; 2,549 respondents on this question; November 2023)
reports the top stated reason for using a wish list as *considering an item for a future
purchase* (39%), then *tracking it for a price drop* (22%). Fit doubt is not named.

> **This is not a contradiction and must not be reported as one.** GWI asks why people use the
> *feature* in general. Our survey asks why one *specific saved item* went unbought. Different
> questions, different populations, different evidence tiers. Both are recorded; neither is
> merged into the other, and the UK figures are not transferred to India.

**Carry the direction as: supported by what people say, unconfirmed by what we can watch.**

---

Everything below is one of the brief's six required elements, in its order.

---

## 1. The target user segment *(step 5.2 — the honest answer)*

**This is a behaviour, not a demographic, and that is a finding rather than a dodge.**

### The segment

> **Savers who verify.** A user who saves a fashion item and then goes looking for evidence
> about it before deciding — rather than buying, or forgetting.

Proposed as an observable definition, so it can be built against rather than argued about:
*within a 30-day window, saved at least one fashion item and performed at least one
verification action on it — opened the size chart, opened the review photographs, left the
item for search, or ordered two sizes of the same item.* **This definition is a proposal, not
a measurement.** We have no access to Myntra's telemetry (`docs/context.md` §4), so nobody
has counted this group and this file does not claim a size for it.

### What supports it

Two instruments, reported separately and never pooled.

**Track A — the discovery engine.** Of 435 coded mentions, 124 describe a workaround and
**47 of those are fashion** (`analysis/workaround-themes.md`). Five of the eight themes are
the same underlying act: the shopper assembling evidence the listing did not provide.

**The survey — counts against 19 qualifying respondents, from a self-selected personal
network.**

| Verification behaviour performed (Q15) | Count |
|---|---|
| Looked for photographs from real buyers instead of the brand's | **14 of 19** |
| Kept track of their size across different brands | 8 of 19 |
| Ordered two sizes, planning to return one | 5 of 19 |
| Asked a friend or someone at home before buying | 5 of 19 |
| Tried something on in a shop, then ordered it online | 2 of 19 |

**13 of 19 perform at least one fit-evidence behaviour. 19 of 19 perform at least one
evidence-assembly behaviour of some kind.** Not one respondent decides on the listing alone.

### Why no demographic is named

Three separate reasons, each of which alone would be enough:

1. **The engine's segment field is its weakest output and is not used here.** 50.8% of fashion
   mentions carry no segment at all, and two models agreed on the segment only 60% of the
   time (`analysis/hypothesis.md`). Selecting a demographic on that would mean choosing the
   most consequential thing in this file using the least reliable data in the project.
2. **The survey cannot cut.** `research/survey/form-spec.md` §6 sets the floor at 15
   respondents for any breakdown; at 19 qualifying, one-way counts are permissible and
   cross-tabulations are not. So "women aged 24–34 in metros" is not a finding we could make
   — it is a sentence we could type.
3. **The demographic would not help.** Nothing in either instrument suggests fit uncertainty
   is concentrated in an age or a city. It is concentrated in a *situation*: an unfamiliar
   brand. Workaround theme 1 says so directly — *"U just have to pick ur favourite brands
   over few trials and errors to know the sizes and the quality better"* — and every new
   brand resets that map to zero, whoever you are.

**One adjacent signal, kept separate because it is a different measurement.** Asked to
describe themselves (Q8), 9 of 19 chose *researcher*. That is self-report; Track A's segment
was inferred from described behaviour. They are not corroboration of each other and are not
added together.

**What this costs us, stated plainly.** A behavioural segment cannot be sized from outside
the company, so this file cannot say how many users it contains. What it can say is that the
behaviour is *observable in telemetry any commerce platform already collects*, which is what
makes it targetable despite being unsized. A demographic would have been easier to present
and impossible to defend.

---

## 2. The product outcome to influence

**Business metric** (the brief, verbatim): *"% of users who purchase at least one item from
their wishlist within 30 days of adding it."*

**The product outcome this problem sits on:**

> **U4 — doubt resolution.** The share of users who settle their remaining doubt on **at
> least one** viable saved item — and settle it **inside one session**.

| | |
|---|---|
| **Where it sits** | `synthesis/metric-decomposition.md` §3, branch U4, leaves **4a-i** (size-chart completeness), **4a-iii** (one-tap fit feedback after delivery) and **4b-ii** (customer-photo coverage). All three are rated **Fast** |
| **Why this branch** | 148 of 191 fashion mentions map to U4 — where the engine's findings concentrate. That is a map of where the talk is, not a measurement of traffic, and it is used as a map |
| **Why "at least one"** | The metric is per user. A shopper with forty saves has forty attempts at one outcome, so the aim is to get them over the line on their **most winnable** saved item — not to raise the average across all forty |
| **Why "one session"** | `metric-decomposition.md` §6c makes speed structural. A fix that resolves the doubt in three weeks produces the purchase after the 30-day clock has already scored it a failure |

**What is deliberately *not* the outcome:** item-level conversion on the saved item (the wrong
unit, and Rule 1 of the roadmap forbids it); and return rate, which is a **guardrail** for
Stage 8 rather than a target — a solution that cut returns by making people buy less would
be a failure wearing a success's clothes.

---

## 3. The root cause preventing the desired behaviour

The desired behaviour is: *open a saved item, resolve the remaining doubt, buy it.* Here is
what stops it, one layer at a time.

**The listing describes the garment. The shopper needs to know about the garment on a body
like theirs. Nothing on the page carries that, so they have to go and find another body.**

Three specific failures sit underneath that sentence:

| What the page offers | Why it does not settle the doubt |
|---|---|
| **A size chart** — garment measurements | It answers *how big is this*, not *will this fit me*. It requires the shopper to already know their own measurements and to trust that this brand measures the way the last one did |
| **Product photography** — a model chosen to sell the garment | Shoppers treat it as marketing rather than as evidence, and say so: *"look at customer review photos before ordering — that's usually a much better indicator than the product pictures"*; *"Sometimes the actual item is better than the picture, sometimes way worse"* (`analysis/workaround-themes.md`, theme 2) |
| **A size recommendation** | Its accuracy is asserted rather than published (`metric-decomposition.md` §3, leaf 4a-iv). A shopper who has been wrong once has no reason to trust it the second time |

**The asymmetry that makes this a root cause rather than a complaint.** The evidence that
would settle the question is being produced constantly, by the shoppers themselves, and is
not given back to them. Every returned garment carries the reason it came back. Every buyer
who kept one is a data point about who that size fits. Shoppers rebuild this by hand, one
brand at a time, and it resets whenever they try a brand they have not bought before.

> **Flagged as inference, not fact.** That a platform of this kind holds kept-versus-returned
> outcomes as a by-product of its own returns process is an inference about how e-commerce
> works. We have no access to Myntra's internal data and make no claim about its systems.

**Two respondents describe the whole chain themselves.** R16, unprompted: the item was not
bought because *"Didn't think it would fit right"*; what would have changed it was *"Maybe if
I tried that brand in the store once"*; they bought it in a shop. R19 asked, unprompted, for
*"more product images of other people wearing it and sharing in the reviews"* — a request for
exactly the artefact that does not exist on the page.

**What this root cause explicitly does not claim.** That fit doubt is larger than quality
doubt, return-safety doubt or fulfilment doubt. The engine cannot separate those four at 191
fashion mentions and this file does not try. The claim is narrower and better supported: of
the people who were made to choose one, fit and appearance-on-me were chosen most often.

---

## 4. Existing user workarounds

The brief asks for these by name. They were collected during analysis rather than
reconstructed afterwards, and the two instruments are reported in separate tables because
they are separate evidence tiers.

**Track A — from 47 fashion workaround mentions inside 435 coded mentions.**

| # | The workaround | What it costs the shopper |
|---|---|---|
| 1 | **Build a private per-brand fit map by trial and error** — *"pick ur favourite brands over few trials and errors to know the sizes"* | Money and time on every wrong guess, and the map resets on each new brand |
| 2 | **Trust customer photographs over product photographs** | Reading the review section as an archive, item by item, hoping someone posted |
| 4 | **Order two sizes and use the return as a fitting room** — *"bought a product with XL. Exchanged it for XXL as fitting was tight. XXL was too loose."* | Capital tied up, two deliveries, a return trip. Only rational while returns are trusted |
| 5 | **Go to a physical shop to resolve what the screen cannot** — *"I buy online only but try in store"* | A journey. Note the purchase often still happens online afterwards — a workaround, not automatically a lost sale |
| 7 | **Use established brands as a proxy for what the listing won't tell them** | Narrows the shopper to what they have already bought; new brands never get a first chance |

**The survey — counts against 19 qualifying respondents, or 17 savers where the question was
the open box.** The full table is in §1 above. The two that cost the most:

- **5 of 19 order two sizes intending to return one.** A deliberate, rational plan that the
  business pays for in reverse logistics.
- **5 of 17 savers bought the item in an actual shop**, and 3 more bought it on a different
  app — **8 of 17 completed the purchase somewhere else**.

**Every one of these is the same act.** The shopper is doing unpaid research to compensate for
an absent artefact. Read as a specification, they say what to build with unusual precision:
*show me this garment on people whose bodies and sizes are stated, and tell me what happened
when they wore it.*

---

## 5. Why solving it creates meaningful user value

- **It removes work people are currently doing for free, every single time.** 19 of 19
  qualifying respondents perform at least one evidence-assembly behaviour. This is not a
  minority inconvenience; it is the default experience of buying clothes online.
- **The cost falls hardest on the shopper with the least information.** Someone who already
  knows a brand can skip all of it. Someone meeting a brand for the first time must gamble,
  travel, or walk away — which is also why the workaround never stops being necessary.
- **It shortens the decision instead of postponing it.** Three fixes are Fast and land inside
  a session. The alternatives people currently use — waiting for a friend to reply, waiting
  for a shop trip, ordering two sizes and waiting for both — all take days.
- **Fewer wrong-size purchases means fewer returns to live through.** 16 of 19 have had an
  online clothes order go wrong at least once, and 13 of 19 have had one arrive looking
  nothing like the photographs. That question asks about lifetime experience rather than one
  saved item, so it cannot be used as a blocker count — it is quoted here only as evidence
  that the failure is familiar. **The reduction itself is a mechanism, not a measured
  effect**, and Stage 8 has to instrument it rather than assume it.

---

## 6. Why solving it makes business sense

- **It moves the metric the brief names, on the term with the most leverage.** Of 19
  qualifying respondents, 8 named fit or appearance-on-me as the blocker that mattered most —
  more than double the next answer. H2 (the blockers are independent, with no shared
  hierarchy) was supported, which means the right target is the blocker that is most often
  *someone's* top one rather than the loudest in aggregate. Because the metric is per user
  and needs only one item, clearing the most frequently decisive doubt is the cheapest route
  over the line.
- **It attacks the leak directly.** 8 of 17 savers completed the purchase somewhere else — 5
  of them in a physical shop. That is demand which converted and which Myntra did not
  capture. A changing room wins on exactly one axis, and it is this one.
- **It works on the cost side too, plausibly.** 5 of 19 order two sizes planning to return
  one. Better fit evidence before the order is the only lever that reduces that behaviour
  without punishing the shopper for it — the alternative levers are all restrictions, and
  restricting returns would break the thing 10 of 19 use to make an uncertain purchase
  attemptable. **Stated as a mechanism to be tested at Stage 8, not as a promised saving.**
- **The asset compounds.** Every fit report and buyer photograph collected makes the next
  shopper's decision cheaper, on the same listing, for free. A discount has to be paid again
  on every order; an evidence base is paid for once and keeps working. It also improves
  fastest on the items that sell most, which is where it is worth the most.
- **It is inside the brief's constraint.** No discount, no coupon, no cashback
  (`docs/context.md` §4).
- **It partly answers the loudest thing people said, without touching price.** The most
  common unprompted answer was money — 6 of 17 savers phrased it as *worth*, not
  affordability (*"It's costs 6000, not sure if it's worth it"*). "Is this worth the money" is
  an evidence question. The same artefact answers part of it.

---

## 7. The evolution of thinking *(step 5.3)*

The brief asks for this chain explicitly: **Business Metric → Product Outcomes → AI Discovery
→ Primary Research → Problem Definition.** Each stage below names the file that produced it
and what it *changed* — a stage that changed nothing would not be worth showing.

| # | Stage | Where it lives | What it changed |
|---|---|---|---|
| **1** | **Business metric** | `synthesis/metric-decomposition.md` §1 | Read the brief's own words as **user-level**: *at least one* item, per **user**, within 30 days. A wishlist becomes a portfolio of attempts at a single outcome, so the goal is the most winnable item — not the average one. This decided what "leverage" means everywhere downstream |
| **2** | **Product outcomes** | `synthesis/metric-decomposition.md` §2–§4 | Six conditional terms, 36 leaves, all 14 drivers tagged. **148 of 191 fashion mentions land on U4, doubt resolution**; U3 is the only hard gate; U6 carries nothing — and that is the instrument's screen, not a healthy checkout. Three of the six terms cannot be measured at all today |
| **3** | **AI discovery** | `analysis/ranked-table.csv`, `analysis/hypothesis.md` | Two results, one expected and one not. The expected story was price: price is **6 of 191** fashion mentions. And the engine then **refused to choose** — its top four fashion blockers are inseparable at n=191, and severity had been dropped, so nothing inside the instrument could break the tie |
| **4** | **Primary research** | `research/survey/findings.md` | The stage that changed the most. Unprompted it is a money answer (9 of 17 savers); ranked it is a fit answer (8 of 19 qualifying) — and **the gap is the finding**. The return safety net collapsed as a blocker and survived as a decision aid. Two blockers surfaced that the codebook had no code for. Occasion was confirmed as an engine under-count |
| **5** | **Problem definition** | `synthesis/problem-selection.md` §7, then this file | Fourteen candidates scored against a rule written **before** the responses were read. Two came out Strong on leverage; triangulation could not separate them; **buildability decided it**. The chosen problem is fit and appearance-on-me confidence, and every runner-up carries a written losing criterion |

**The chain is not a straight line, and pretending otherwise would be the dishonest version.**
Stage 4 contradicted stage 3 twice — on what the top blocker is, and on whether returns block
anything at all — and stage 3 had already contradicted the assumption the project started
with. Those contradictions are the output of running four instruments instead of one. A
programme where every stage agreed with the last would only prove the first stage had been
copied forward.

---

## 8. What must not be claimed from this file

- ❌ **That size & fit is bigger, worse or more common than quality doubt, return-safety doubt
  or fulfilment doubt.** They are inseparable at 191 fashion mentions. The choice rests on a
  different measurement from a different instrument — which blocker people named as decisive
  when made to choose one.
- ❌ **Any percentage computed on the survey.** Every survey figure here is a count against a
  named base: 19 qualifying, or 17 savers for the open box.
- ❌ **A demographic segment.** §1 names a behaviour and says why. Step 5.2 is answered by
  that refusal, not in spite of it.
- ❌ **A size for the segment.** Nobody has counted it. The telemetry definition in §1 is a
  proposal for how it *would* be counted.
- ❌ **That solving this reduces returns.** §5 and §6 state a mechanism. Stage 8 has to
  measure it, and Stage 9 has to carry the risk that it does not hold.
- ❌ **That Myntra holds any particular internal data.** §3 marks that inference where it is
  made. We have no access.
- ❌ **That the ranked survey result is unprimed.** Q10 and Q11 showed respondents eleven of
  our own fourteen drivers, so they measure recognition rather than salience. The choice was
  made knowing that, and `problem-selection.md` §7.9 says so.

---

## 9. Sources

| What | Where |
|---|---|
| The chosen problem, the scoring, and why each runner-up lost | `synthesis/problem-selection.md` §7 |
| The user-level chain, the 36 leaves, speed ratings, and the 30-day constraint | `synthesis/metric-decomposition.md` §2–§4, §6c |
| Driver counts, fashion-only, all 14 | `analysis/ranked-table.csv` |
| The four inseparable blockers; the segment field's reliability | `analysis/hypothesis.md` |
| The eight workarounds, with quotes | `analysis/workaround-themes.md` |
| Every survey count, with its base | `research/survey/findings.md` |
| The 15-respondent floor for any breakdown | `research/survey/form-spec.md` §6 |
| Post-desire scope, the no-money constraint, no internal data | `docs/context.md` §2, §4 |
| The six required elements and the evolution chain | `docs/assignment_brief.md` §Part 4 |
