# Part 3 — What the survey found

**Instrument:** the Google Form specified in `research/survey/form-spec.md`.
**Fielded:** August 2026. **Data pulled fresh 2 September 2026** from the live sheet; identical
to the copy in `research/survey/responses.csv`, so no responses arrived after the last pull.

**Recruitment, stated once and inherited by every number below:** a self-completed form
distributed through the researcher's personal network, not recruited interviews. Respondents
self-selected. Findings are counts out of N respondents and are **not** generalisable to
Myntra's user base.

---

## 0. The four denominators — read this before any number

The project's older files say "14 usable responses". That figure is wrong and is corrected
here. Rows, submissions and usable answers are four different numbers, and mixing them is the
easiest way to misread everything that follows.

| Base | N | What it is |
|---|---|---|
| Submissions | **20** | Every non-blank row in the sheet |
| **Qualifying** | **19** | Answered *Yes* to Q1 (bought clothes online in the last 6 months). One respondent answered *No*, which ends the form |
| **Savers** | **17** | Of the qualifying, those who save without buying. **The only base with a Q5 free-text story** |
| Control | **2** | Answered *"No — if I save it, I buy it"*. Routed past the open box by design |

**Which base applies where:**

- **Q5, Q6, Q7 (the open box) → out of 17 savers.** The control group never saw these questions.
- **Q9–Q15 (the checklist and behaviour questions) → out of 19 qualifying**, control group included.
- No percentages appear anywhere in this file. Not one.

---

## 1. The unprompted evidence — Q5, coded blind

**Q5 — *"So, why didn't you buy it?"* — is the only question answered before the respondent saw
any of our categories.** It was coded before `analysis/ranked-table.csv` was opened in the
session that produced this file, as `form-spec.md` §8 requires.

One row per distinct blocker, so 16 codable answers produced 26 mentions. One answer (*"I liked
it"*) is a non-answer and is recorded as uncodable rather than forced into a code.

| Code | Q5 mentions | Respondents |
|---|---|---|
| **8 — Value doubt** ("too costly", "not sure it's worth it") | 6 | R02, R10, R12, R13, R15, R18 |
| **`new-1` — Lost to a better option found elsewhere** | 5 | R04, R05, R08, R13, R17 |
| **7 — Price: waiting for a sale** | 3 | R09, R12, R17 |
| **`new-2` — Occasion / need hasn't arrived yet** | 3 | R06, R18, R20 |
| **6 — Quality & durability doubt** | 2 | R13, R17 |
| **5 — Availability gap** (sold out) | 2 | R09, R17 |
| **1 — Size & fit uncertainty** | 2 | R16, R19 |
| **9 — Affordability** (no money, not "not worth it") | 1 | R11 |
| **2 — Appearance-on-me uncertainty** | 1 | R19 |
| **14 — Desire faded** | 1 | R17 |
| *Uncodable* | 1 | R14 |
| **12 — Return safety net unreliable** | **0** | — |
| **11 — Fulfilment track record** | **0** | — |
| 3, 4, 10, 13 | 0 | — |

Verbatim, so the coding can be checked:

> *"It's costs 6000, not sure if it's worth it"* — R15
> *"Nice jacket but for a warm weather like Pune. It will just sit in my closet. And it was expensive"* — R18
> *"Because I got better quality on another Shopping apps and expensive price"* — R13
> *"Got to know about the clothing piece quality through reviews, price fluctuations, out of stock, found something else, forget about the product all together."* — R17

### Two `new` codes, both above the threshold

`form-spec.md` §8 sets the rule: a `new` code appearing three or more times is a finding in its
own right. Both clear it.

**`new-1` — the saved item lost to a better option found elsewhere. 5 of 17 savers.** The
codebook has no home for this. Every one of its 14 drivers describes a doubt about the *item*;
none describes losing the sale to a *rival listing*. Q7 corroborates it independently: of 17
savers, **3** bought it from a different app or website and **5** bought it in an actual shop —
**8 of 17 completed the purchase somewhere else.** Only 6 of 17 bought nothing like it. This is
not lost demand. It is demand that went elsewhere, and it lands on the **U5 "Chosen here"**
branch of `synthesis/metric-decomposition.md`, which the engine put at 12 mentions of 191.

**`new-2` — the occasion or need hasn't arrived yet. 3 of 17 savers.** Not "I stopped wanting
it" (driver 14) — the wanting is intact and correctly parked. Two of the three are weather:
*"Weather was not so cold that I'd need a jacket"* (R20), *"warm weather like Pune"* (R18). One
is an event: *"Wait till Occasion"* (R06). See §4 — this is the instrument-failure finding.

### The headline: unprompted, this is a money answer

Grouping drivers 7, 8 and 9 — waiting for a sale, worth-the-price and can't-afford-it —
**9 of 17 savers gave a money reason unprompted.** Add the two who described a better *deal*
elsewhere (R05, R08) and money is somewhere in **11 of 17**.

**Track A predicted the opposite.** In `analysis/ranked-table.csv`, price is 3.1% of the 191
fashion mentions, ranked 5th of 14, and value doubt is 5.8%. Return safety net and fulfilment
track record are joint-largest and third-largest — and both draw **zero** unprompted mentions
here. `form-spec.md` §7 requires this be recorded loudly rather than reconciled, so it is
recorded: **on unprompted evidence, the two instruments disagree about what the top blocker is.**

§2 below is where that disagreement gets interesting, because the same 19 people contradict
themselves the moment they are shown a list.

---

## 2. The prompted evidence — Q10 and Q11, reported separately

Everything from here is prompted: we showed people our own categories and they ticked. It never
shares a table with §1 and the two are never added together.

**Q10 — which of these were true? Tick all that apply. Base: 19 qualifying. Mean 3.4 ticks each.**

| Option | Ticks |
|---|---|
| I wasn't sure how it would look on me | 11 |
| I wasn't sure about the quality or the fabric | 10 |
| My size or the colour I wanted was sold out | 8 |
| I couldn't tell if it was worth the price | 7 |
| I was waiting for a sale · I wasn't sure it would fit · The photos didn't feel trustworthy | 6 each |
| I wasn't sure I could return it without a hassle · I just stopped wanting it | 3 each |
| I thought it might be a fake · Something had gone wrong with an order or a refund before | 2 each |
| None of these | 1 |

**Q11 — of the ones you ticked, which one mattered most? Base: 19 qualifying.**

| Option | Chose it |
|---|---|
| I wasn't sure how it would look on me | 4 |
| I wasn't sure it would fit | 4 |
| Honestly, all of them | 3 |
| My size or the colour I wanted was sold out | 3 |
| I wasn't sure about the quality or the fabric | 2 |
| Worth the price · Waiting for a sale · Return hassle | 1 each |

### The gap between the box and the list — the most useful result in the form

`form-spec.md` §2 wrote down in advance what would be the most interesting outcome: *"people
write 'too expensive' in the box but tick 'wasn't sure it would fit' on the list."* That is
exactly what happened, and it happened in a form that was ordered specifically to make it
visible.

| | Unprompted (Q5, of 17 savers) | Prompted (Q11 "mattered most", of 19 qualifying) |
|---|---|---|
| Money (worth it / sale / afford) | 9 gave a money reason | 2 chose a money reason |
| Fit and appearance-on-me | 2 gave one | **8 chose one** |
| Quality & fabric | 2 gave one | 2 chose one |
| Return safety net | **0** | 1 |

Read carefully, because it can be read two ways and only one of them is supported:

- **What it does say:** price is the *first* answer people reach for and the *last* one they
  pick when a real alternative is put in front of them. Money is the socially easy,
  self-flattering explanation — nobody is embarrassed to be thrifty. `form-spec.md` §1 predicted
  this in advance: *"First answers are the socially easy ones."*
- **What it does not say:** that price is fake. Q12 shows waiting for a sale is real behaviour
  with real conversion (§3). Price is genuinely present; the claim here is only that it is
  **over-reported relative to what people choose when asked to rank**.
- **The honest confound:** Q10 and Q11 handed people eleven of our own fourteen drivers.
  Priming is the point of that section, and it means the fit-and-appearance result is evidence
  of *recognition*, not of *salience*. Neither reading is free.

**Where this leaves the four-way tie.** The tie the engine could not break was between return
safety net (14.7%), quality & durability (14.7%), size & fit (14.1%) and fulfilment track
record (12.6%). This instrument moves three of those four:

- **Size & fit / appearance-on-me — strengthened.** Silent unprompted, dominant when ranked
  (8 of 19), and the single largest workaround in Q15 is fit evidence-gathering.
- **Quality & fabric — held.** Second on the checklist (10 of 19), present unprompted (2 of 17),
  and raised spontaneously in the closing free text by two respondents who were not asked:
  *"Fabric material of the clothing item. People mostly return items when they feel the fabric
  isn't skin friendly"* (R17), *"the Material because we pay for that and we don't get better
  quality"* (R13).
- **Return safety net — weakened as a blocker, kept as a behaviour.** Zero unprompted, 3 of 19
  on the checklist, 1 of 19 as "mattered most". But 10 of 19 read the return policy *before*
  deciding to buy. See H1 in §3: returns are a decision aid people use, not a doubt they name.
- **Fulfilment track record — not reachable.** Zero unprompted and no clean checklist proxy.
  Q9 shows 16 of 19 have had an order go wrong, but Q9 asks about lifetime experience, not about
  the saved item, so it cannot be tied to a specific non-purchase.

---

## 3. Verdict on the four rival explanations

`analysis/hypothesis.md` names four explanations the engine deliberately refused to choose
between. `form-spec.md` §1 conceded in advance that a form reaches H2 properly, H1 and H3 only
weakly, and H4 barely at all. That concession held. Two partial verdicts and one non-verdict is
the honest return, and it is stated as such.

### H1 — Returns underwrite everything → **split verdict**

*The claim: fit, quality and fulfilment doubts are tolerable only while the return policy is
trusted.*

| Evidence | Direction |
|---|---|
| **10 of 19** read the return policy *before* deciding to buy (Q15) | **Supports** the mechanism's premise — returns are a pre-purchase decision aid, not an after-sales process |
| **5 of 19** ordered two sizes planning to return one (Q15) | **Supports** — that behaviour is only rational if returns are trusted |
| **0 of 17** named returns unprompted (Q5) | **Contradicts** returns as a *blocker* |
| **3 of 19** ticked return hassle, **1 of 19** ranked it top (Q10/Q11) | **Contradicts** |

**Verdict: the pre-purchase half is supported, the blocking half is not.** For this sample,
returns are the thing that lets people buy despite doubt — the underwriting is *working*, so it
never surfaces as a complaint. That is consistent with H1's mechanism and inconsistent with
returns being the problem to solve. It is also the one place where the survey and the corpus can
be reconciled without either being wrong: app-store reviews are written by people whose returns
went badly, which is a population this form did not reach.

**Caveat that cannot be removed:** H1 is a claim about mechanism, and a form cannot observe a
mechanism. This is a plausibility check, not a test.

### H2 — The blockers are independent, with no hierarchy → **supported, with the strongest evidence in the form**

*The claim: no blocker gates the others; four separate fixes.*

- Q10 mean is **3.4 ticks per respondent** (range 1 to 9) — people carry several doubts at once.
- Forced to name one in Q11, only **3 of 19** took the "honestly, all of them" escape hatch,
  which was written to be a legitimate answer. **16 of 19 could name a single top blocker.**
- Those 16 answers spread across **six different options**, with the largest at 4.

**Verdict: supported.** Each person has a personal top blocker, but there is no shared hierarchy
across people. That is precisely H2's prediction, and it is the opposite of H1's. The two cannot
both be fully true, and the form leans towards H2.

**What that costs the project:** if the blockers really are independent, a solution that fixes
one helps roughly the subset it applies to, and the user-level 30-day metric moves only for that
subset. It raises the bar for Stage 4 — the chosen problem now has to be the one that is *most
common as a top blocker*, not merely the loudest overall.

### H3 — It is an information problem → **partly supported**

*The claim: every blocker reduces to the listing being unable to predict the physical product.*

Coding Q6, *"what would have made you actually buy it?"*, out of 17 savers:

- **8 of 17** described information that was missing — reviews, real-buyer photos, proof of
  quality, or trying the brand on once. *"More product images of other people wearing it and
  sharing in the reviews"* (R19). *"Quality & reviews (mostly reviews)"* (R06).
- **9 of 17** described money — a discount, a lower price, or having more of it. *"If it were
  cheaper, would have risked buying it"* (R18).
- Q15 corroborates the information half strongly: **14 of 19** look for real-buyer photos rather
  than the brand's — the single most-ticked behaviour in the entire form.

**Verdict: partly supported, and it splits about evenly against price.** Information is what
half of them are missing and what nearly all of them go and assemble by hand. But it does not
absorb the money answers, so H3 is not the whole story.

### H4 — It is platform trust, not product doubt → **not reachable by this method**

Stated in advance in `form-spec.md` §1 and confirmed. The test needs "same item, different app"
probing, which a form cannot do.

The one adjacent observation, offered as context and not as a verdict: of 17 savers, **5** bought
the item in an actual shop and **3** on a different app. Going to a physical shop is not a
platform-trust substitution within e-commerce, so it neither supports nor kills H4. **This
hypothesis leaves Part 3 exactly where the engine left it.**

---

## 4. The instrument-failure check

Track A found **1 mention** of buying for a specific occasion and **0 mentions** of asking
someone else's opinion, across 191 fashion mentions. The brief asks about both by name. If
humans raise them unprompted here, the corpus under-counted them, and that is a finding about our
instrument rather than an embarrassment.

### Occasion — **our instrument under-counted it. Confirmed.**

**3 of 17 savers named occasion or seasonal need as the unprompted reason (Q5)** — against 1
mention in 191 from the corpus.

> *"Wait till Occasion"* — R06 (whose saved item was, verbatim, *"Occasional specific"*)
> *"Nice jacket but for a warm weather like Pune. It will just sit in my closet."* — R18
> *"Weather was not so cold that I'd need a jacket"* — R20, whose Q6 answer is *"Chiller weather
> or a trip to colder places"*

**Why the corpus missed it, and it is not a coding error.** Nobody writes a Reddit post or an
app-store review to say *"I have parked a jacket until winter."* There is no grievance in it.
The corpus is a complaint corpus, and a correctly-timed wait produces no complaint. Track A can
only see blockers that make someone want to tell a stranger.

**What it changes.** This is not a doubt at all — it is a **timing** problem, and it sits on the
**U2 "Return"** branch of the metric decomposition (a reason and a moment to come back), not on
U4 doubt resolution where the engine put 148 of 191 mentions. It also has a clean product
implication that the doubt-resolution framing does not reach: for these three, the right
intervention is a trigger at the right moment, not more evidence.

### Social validation — **the absence holds as a blocker; it exists as a behaviour**

**0 of 17 savers named asking anyone as the unprompted reason (Q5).** That matches Track A's
zero and is the rarer, more useful outcome: two instruments agreeing on an absence.

But prompted, **5 of 19 have asked a friend or someone at home before buying (Q15)** — so the
behaviour is real and reasonably common. The honest reading is that asking someone is a
**workaround people perform, never a reason they give.** Nobody says *"I didn't buy it because I
couldn't ask my sister"*; they ask her, and then buy or don't.

**Verdict: no instrument failure here, but a scope note.** Track A's zero is correct as a count
of blockers and would be wrong if quoted as a count of behaviours. One adjacent signal is worth
carrying to Stage 6: R19 asked, unprompted, for *"more product images of other people wearing it
and sharing in the reviews"*, and 14 of 19 already hunt for real-buyer photos. That is social
proof sought from strangers rather than from friends, and neither instrument had a code for it.

### A third absence, found while checking the first two

Two respondents raised **fabric and material** spontaneously in the closing free text, where
nothing asked them to:

> *"Fabric material of the clothing item. People mostly return items when they feel the fabric
> isn't skin friendly."* — R17, Q17
> *"About the size issue and also the Material because we pay for that and we don't get better
> quality then it's normal worth it for us."* — R13, Q17

The codebook folds fabric into driver 6 (quality & durability). These two treat it as its own
thing, and R17 ties it directly to returns. Not a failure — driver 6 does catch it — but if
Stage 4 selects quality, **fabric-and-feel is the specific facet to build for**, not durability.

---

## 5. Price-watching, and why Q14 is not evidence on its own

`form-spec.md` §4 quarantines Q14 — it asks people to predict their own behaviour about a
feature that does not exist — and forbids reporting it without Q12 beside it. Both are below.

| Q12 — have you ever waited for a sale on something you'd saved? (of 19) | |
|---|---|
| Yes — and I bought it when the sale came | **10** |
| Yes — but I never got around to buying it | 5 |
| Yes — but by then I'd bought something else | 3 |
| No, I don't really wait for sales | 1 |

| Q14 — would you use a price-drop alert? (of 19) | |
|---|---|
| Yes | 11 |
| Maybe | 5 |
| I already use something like this | 1 |
| No | 1 |

**Read together:** the stated appetite (11 of 19 yes) is unusually well backed by behaviour —
**10 of 19 have actually completed a purchase after waiting for a sale.** That is the "option 1"
outcome `form-spec.md` §4 said would keep the price-alert idea alive: waiting is real intent, not
evaporation.

**The counter-finding, which is equally real:** **8 of 19 waited and did not buy that item** — 5
never got around to it, 3 bought something else. An alert fired at those 8 arrives after the
decision has already gone elsewhere. And Q13 says why, in their own words:

> *"I forgot about it!"* — R10 · *"I forgot about it and later it went out of stock"* — R19
> *"I totally forget about it. The price didn't justify the product"* — R17
> *"Wanted to buy later but it got out of stock"* — R13

**Forgetting and going out of stock, not price, are what killed the waits.** Three of the eight
lost the item to stock while waiting. That points at U3 (viable candidate) and U2 (a reason to
return), and it is a materially different feature from a price alert: a *back-in-stock and
still-here* nudge beats a *cheaper-now* nudge for this group.

---

## 6. Who these 19 people are

Reported as context, not as a segmentation. `form-spec.md` §6 sets the floor at 15 for any
breakdown at all; at 19, one-way counts are permissible and cross-tabs are not, so none appear.

| | |
|---|---|
| **Platforms used** (Q2, of 19) | Amazon 14 · **Myntra 13** · Flipkart 7 · Meesho 6 · Nykaa Fashion 5 · brand's own 5 · Ajio 5 |
| **Self-reported behaviour** (Q8, of 19) | Researcher 9 · price-watcher 5 · none of these 2 · offline-verifier 1 · burned-buyer 1 · cooling-browser 1 |
| **Order gone wrong, ever** (Q9, of 19) | 16 have had at least one go wrong. Looked nothing like the photos **13** · came damaged 6 · wrong item 5 · felt fake 5 · refund slow or never came 2 · never had a problem 3 |
| **Workarounds performed** (Q15, of 19) | Real-buyer photos **14** · read return policy before deciding **10** · checked price on another app 9 · tracked size across brands 8 · ordered two sizes 5 · bought an alternative when sold out 5 · asked a friend 5 · tried in shop then ordered 2 |

Two notes that matter more than they look:

- **Q8's segment is self-reported; Track A's was inferred from described behaviour.** Different
  measurements. They must not be pooled, and `synthesis/problem-definition.md` step 5.2 should
  treat this as one weak signal, not as corroboration.
- **13 of 19 "looked nothing like the photos" is the largest single number in the form**, and it
  is a lifetime-experience question, not a reason for a specific non-purchase. It cannot be used
  as a blocker count. It is, however, the most direct support in the form for H3.

### The control group — 2 people, reported so it is not silently dropped

Both said *"if I save it, I buy it"*. Both have had an order go wrong; both waited for a sale and
bought when it came. One ticked a single doubt (*"wasn't sure how it would look on me"*), the
other ticked *"none of these"* but then answered *"honestly, all of them"* on the follow-up — an
internal contradiction worth noting rather than cleaning up.

**At N=2, this group can carry no weight.** It is recorded because the form-spec designed it in,
and because a control group that turns out to be 2 people is itself a note for the limitations
section.

---

## 7. What this instrument cannot do, restated at the end

| Limit | Consequence for Stage 4 |
|---|---|
| 19 qualifying, self-selected, from one personal network | No breakdown, no segment claim, no percentage. Counts only |
| No follow-ups | Every answer is a first answer, and first answers are the socially easy ones. §2's price-versus-fit gap is the visible cost of this |
| Q10/Q11 showed people eleven of our own drivers | The prompted results measure recognition, not salience, and cannot be pooled with Q5 |
| Google Forms allows Back | Nothing proves a respondent didn't read the checklist and rewrite Q5. Section ordering makes it unlikely, not impossible |
| H4 untested, H1 and H3 only partly | Two of the four rival explanations leave Part 3 roughly where the engine left them |
| Q9 asks about lifetime experience, not the saved item | Its 13-of-19 headline cannot be used as a blocker count |

---

## 8. The five things Stage 4 has to carry forward

1. **Unprompted, this is a money answer (9 of 17); ranked, it is a fit-and-appearance answer
   (8 of 19).** The gap is the finding, not an error to resolve.
2. **`new-1`: 5 of 17 lost the saved item to a better option elsewhere, and 8 of 17 bought it
   somewhere else.** The codebook has no code for this and the engine put only 12 of 191 mentions
   on the U5 branch it belongs to. This is the largest thing both instruments nearly missed.
3. **Return safety net collapses as a blocker (0 unprompted, 1 of 19 ranked top) but survives as
   a pre-purchase decision aid (10 of 19).** Of the four tied drivers, this is the one this
   instrument moves furthest — downward, as a problem to solve.
4. **Occasion is a real under-count (3 of 17 versus 1 of 191), and it is a timing problem on U2,
   not a doubt on U4.** Social validation is not an under-count: absent as a reason in both
   instruments, present as a behaviour in 5 of 19.
5. **H2 is supported: no shared hierarchy.** 16 of 19 named a single top blocker and they spread
   across six options. Stage 4 must therefore choose the blocker that is most often *someone's
   top one*, not the one with the largest total volume.
