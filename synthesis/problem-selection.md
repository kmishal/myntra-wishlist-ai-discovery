# Choosing one problem — the selection rule

**Part 4 groundwork. ROADMAP step 2.1.**

> **Written 2 September 2026, before the survey was read.** No response in
> `research/survey/responses.csv` had been opened, coded or summarised when this rule was
> committed. That ordering is the point of the file — see §1. The scoring itself happens at
> Stage 4, in §7 of this same file, once Stage 3 has coded the responses.

---

## 1. Why a rule has to exist, and why it has to exist *now*

The discovery engine did its job and then refused to answer the question. Its four largest
fashion blockers are:

| Blocker | Fashion mentions (of 191) |
|---|---|
| Quality & durability doubt | 28 |
| Return safety net unreliable | 28 |
| Size & fit uncertainty | 27 |
| Fulfilment track record | 24 |

These four are **statistically inseparable at 191 fashion mentions** — the gaps between them
are smaller than the sampling noise. Severity was deliberately dropped from the codebook, so
there is no "how badly does it hurt" column to fall back on either. Volume cannot pick a
winner, and pretending otherwise is the single easiest way to lose a reader's trust.

So something other than volume has to decide. That something is this rule.

**And it has to be written before Stage 3 reads the survey.** If the criteria were written
afterwards, every one of them could be read as reverse-engineered from whatever the
responses happened to say. Writing them first means the survey can genuinely *surprise* us —
and a reader can check that it was allowed to.

**What this file is not.** It is not the choice. It names the gates, the criteria, the
priority order, the scoring bands and what would count as a candidate losing. §7 is
deliberately left empty until Stage 4.

---

## 2. Two gates, applied before anything is scored

A gate is pass/fail and needs no evidence beyond the brief's own boundaries. A candidate
that fails a gate is **named in §4 with its reason**, not silently dropped.

**Gate A — post-desire.** The blocker must operate *after* the person already wants the
item. The wishlist save is proof desire exists (`docs/context.md` §2). A driver explaining
why someone never wanted the thing answers a different question.

**Gate B — movable without money.** The brief excludes discounts, coupons and cashback
(`docs/context.md` §4). A blocker whose only lever is a lower price is out of bounds. Note
the split this forces, which is itself a finding rather than a dodge: *"it costs too much"*
is out; *"I can't tell whether it's worth the money"* is an evidence problem and stays in.

Gates are structural, not evidential. They can be re-checked at Stage 4 but they should not
move, because nothing Stage 3 finds can change what the brief permits.

---

## 3. The five criteria, in priority order

Each criterion states **what it asks**, **which instruments can speak to it**, and **what
would make a candidate lose on it**. That last column is the pre-registered disconfirmation
the roadmap asks for.

### C1 — Leverage on the user-level 30-day metric *(highest priority)*

**Asks:** if this blocker vanished tomorrow, how many *users* would get over the line on
*at least one* saved item inside 30 days?

**Judged on:** which link of the U1–U6 chain it sits on
(`synthesis/metric-decomposition.md` §4); whether that link is a hard gate; **and its scope
— whether it blocks one saved item or the whole wishlist at once** (§5 below).

**Speaks to it:** the metric decomposition. Mention counts inform it but do not decide it.

**A candidate loses C1 if:** it sits on a link nothing downstream depends on; or it is
item-scoped in a way that leaves the user plenty of other saved items to succeed on; or
clearing it takes longer than the 30-day window (`metric-decomposition.md` §6c — a slow fix
produces the purchase *after* the metric has already scored it a failure).

**Why first:** every other criterion is a way of asking "can we, and should we". This is the
only one that asks "would it actually move the number the brief names".

### C2 — Triangulation strength across the four instruments

**Asks:** do independent instruments corroborate it, and does the *pattern* of agreement
mean what it looks like?

**Judged on:** the roadmap's own reading key — engine-large **and** survey-corroborated
**and** on a high-traffic branch is strong; engine-large but survey-silent may be a
complaint artefact; engine-silent but survey-vocal means our instrument failed and the
finding belongs to the instrument, not the blocker.

**Speaks to it:** all four — metric decomposition, engine (`analysis/ranked-table.csv`),
desk research (`research/track-b-findings.md`), survey (`research/survey/findings.md`).

**A candidate loses C2 if:** it rests on one instrument alone; or two instruments actively
contradict each other on it and nothing resolves the contradiction; or it is large in the
engine and absent from the free-text answers of people asked directly.

**The counting rule that stops this becoming a vote:** instruments are not tallied.
Four-out-of-four is not automatically better than three-out-of-four — a silence has to be
read for *why* it is silent. The engine is near-blind to U2 (Return) by construction, so its
silence there is a property of the method, not evidence of absence.

**The tier rule holds absolutely.** Engine counts, desk-research figures and survey answers
never appear in the same table or the same sentence. Survey findings are written as "N of
the usable responses" — the usable count was re-established at Stage 3 and is **not 14**.
The sheet holds **20 submissions**, of which **19 qualify** (one had not bought clothes
online in six months) and **17 are savers** with a free-text story. The open box is reported
out of 17, the checklist out of 19.

### C3 — Actionability by a product change

**Asks:** can a product change move it, or does it need a warehouse, a courier, a buying
team or a price cut?

**Judged on:** the Speed column and the "What moves it" column of the level-3 leaf tables in
`metric-decomposition.md` §3.

**Speaks to it:** the metric decomposition, plus the eight recorded workarounds in
`analysis/workaround-themes.md` — a workaround people already perform by hand is close to a
free specification for the feature that would replace it.

**A candidate loses C3 if:** every leaf under it is marked **Slow** and operational —
refund cycle time, delivery accuracy, serviceability. Those are real problems and may well
be the biggest ones; they are not problems a product deliverable can answer, and saying so
plainly beats proposing a feature that cannot touch the cause.

**Named risk, recorded now rather than discovered later:** the two account-scoped blockers
that C1 is most likely to favour — return safety net and fulfilment track record — are
exactly the two most likely to fail C3. If C1 and C3 pull in opposite directions, §6
governs, and the tension gets written up rather than smoothed over.

### C4 — Solution-space crowding

**Asks:** is this already solved, half-solved, or genuinely open?

**Judged on:** what Myntra and its competitors already ship, and what the desk research
records as tried. `docs/context.md` §3 names off-platform information seeking as the least
crowded space, and therefore the most defensible place to intervene.

**A candidate loses C4 if:** the obvious fix already exists on the platform and the blocker
persists anyway — which usually means we have misdiagnosed the cause, not that the fix needs
building again.

**Deliberately ranked fourth.** A crowded space is a reason to be *different*, not a reason
to walk away from the biggest problem. It breaks ties; it does not veto.

### C5 — Segment reachability

**Asks:** can we name who this affects specifically enough to build for them?

**Judged on:** the engine's segment field — and honestly. 50.8% of fashion mentions carry no
segment at all, and two models agreed on the segment only 60% of the time. This is the
weakest output the engine produced and it is scored as such.

**A candidate loses C5 if:** it cannot be attached to any nameable group — demographic *or*
behavioural. A behaviour ("people whose saved list has grown past ~20 items") counts as a
segment here. A demographic guess we cannot support does not.

**Ranked last, on purpose.** Given how weak the segment field is, letting C5 outrank anything
else would mean choosing our problem on the strength of our worst data.

---

## 4. The candidate set, locked now

All fourteen drivers from `analysis/ranked-table.csv`, listed before any evidence is read so
the list cannot be quietly shortened later. Gate calls below are made on the brief's
boundaries and the engine's own `constraint_flag`; they are re-checkable at Stage 4.

| Driver | Fashion mentions (of 191) | Branch | Gate A | Gate B | Carried to scoring? |
|---|---|---|---|---|---|
| Quality & durability doubt | 28 | U4 | Pass | Pass | **Yes** |
| Return safety net unreliable | 28 | U4 *(contested — may be U5)* | Pass | Pass | **Yes** |
| Size & fit uncertainty | 27 | U4 | Pass | Pass | **Yes** |
| Fulfilment track record | 24 | U4 *(contested — may be U5)* | Pass | Pass | **Yes** |
| Availability gap | 13 | U3 *(hard gate)* | Pass | Pass | **Yes** |
| Assortment mismatch | 12 | U5 | Partial — part of it is a reason never to save | Pass | Yes, on the post-save half only |
| Value doubt | 11 | U4 | Pass | Pass — as evidence, not as price | **Yes** |
| Authenticity doubt | 9 | U4 | Pass | Pass | **Yes** |
| Listing can't be trusted | 9 | U4 | Pass | Pass | **Yes** |
| Not enough trustworthy information | 7 | U4 | Pass | Pass | **Yes** |
| Price — waiting for a sale / can't afford it | 6 | U2 | Pass | **Fail** — the lever is a discount | No. Non-price return triggers stay live at U2 |
| Appearance-on-me uncertainty | 5 | U4 | Pass | Pass | **Yes** |
| Desire faded / wrong moment | 2 | U1 | **Fail** — desire is gone, so it is not post-desire | No |
| Other | 10 | — | n/a | n/a | No — the engine's residual bucket, not a blocker with a shape |

**Twelve candidates carried forward.** Two fail a gate; one is a residual bucket.

**The list is locked against removal, and open to addition.** Those are two different things
and only the first was protected above.

Every candidate here comes from one instrument — the discovery engine. That is the right
seed, because it is the widest net we have (191 fashion mentions written unprompted) and
because the survey's checklist questions (Q10/Q11) showed respondents *our own* driver list,
so they can corroborate or contradict a candidate but cannot generate one. Only Q5, the
free-text *"why didn't you buy it?"*, is unprompted.

So: **anything Q5's free text raises that the engine did not find enters this list as a
full candidate**, gated and scored exactly like the twelve above. Its absence from the
engine is recorded as an **instrument failure**, not as evidence the blocker is rare — a
driver our extraction never had a code for could not have been counted however often people
said it.

This is not hypothetical. Across 191 fashion mentions the engine found **1** mention of
occasion and **0** of social validation — two factors the brief names explicitly. ROADMAP
step 3.3 is the check; this clause is the door that check needs, and without it a late
addition would look like the list being reshaped to fit the answer.

**One reversal is possible and is flagged in advance.** `analysis/hypothesis.md` carries H4
("it is platform trust, not product doubt") unresolved. If Stage 3 supports H4, the return
safety net and fulfilment track record move from U4 to U5 — 52 fashion mentions change
branch, and their C1 score changes with it. That is a live outcome of the rule, not a
failure of it.

---

## 5. Scope is admitted — inside C1, not as a separate tie-breaker

`metric-decomposition.md` §6b hands Stage 2 an explicit decision, and this is the answer.

The goal is per-*user*: buy **at least one** saved item in 30 days. A shopper with twenty
saves has twenty attempts at one outcome. That makes two blockers behave differently even at
identical mention counts:

- **Item-scoped** — "I'm unsure this kurta will fit." Takes out one attempt of twenty. The
  user can succeed on a different saved item instead.
- **Account-scoped** — "I don't trust the refund will come." The policy is the same on every
  item, so it takes out all twenty at once. There is nothing to route around.

**Ruling: scope counts, as a component of C1 (leverage). It is not a standalone criterion and
it is not a tie-breaker of its own.**

**Why inside C1 rather than beside it.** Standing alone it would function as a covert ranking
of four blockers we have said in writing are inseparable — the exact claim §7 of the metric
decomposition forbids. Folded into leverage it does what it honestly is: a structural
property of the blocker that changes how much a fix would move a *user-level* number.

**The guardrail, in one line:** scope may be used to argue that a fix has broader reach. It
may **never** be used to say one of the top four is bigger, worse, or more common than
another. It is an argument about structure, not a measurement of magnitude.

---

## 6. How the criteria combine

**Not a weighted score.** Assigning invented weights to five criteria and summing them would
manufacture two-decimal precision on top of four blockers we cannot tell apart. The
arithmetic would look rigorous and would be theatre.

**Tiered instead.** Each candidate is scored **Strong / Moderate / Weak** on each criterion,
with one sentence of justification and a source. Then:

1. Compare on **C1**. If one candidate is clearly ahead, it wins.
2. Only if candidates are **level** on C1 — meaning the evidence genuinely cannot separate
   them, not that they scored the same word — move to **C2**. Then C3, C4, C5 in turn.
3. **C3 has a floor.** A candidate scoring Weak on C3 cannot be chosen however well it does
   on C1, because the deliverable is a product change. If the winner on C1 fails that floor,
   the rule requires **both** outcomes to be written: the problem that is biggest, and the
   problem that is biggest *and* buildable. Burying the first would be dishonest.
4. Every runner-up gets **a written reason it lost, naming the criterion it lost on**. A
   reader asking *"why not size & fit?"* must find a sentence, not a shrug.

**Three bands, not numbers.** Strong = multiple instruments or a structural argument that
holds. Moderate = supported but with a stated hole. Weak = one instrument, or contradicted,
or unreachable by our methods. Bands are honest about the resolution of the evidence; scores
out of ten would not be.

---

## 7. The scoring *(Stage 4 — deliberately empty)*

Filled in at ROADMAP step 4.1, after `research/survey/findings.md` exists. Nothing above
this line may be edited once Stage 3 begins; if a criterion turns out to be wrong, the fix is
to **add a dated note here saying so and why**, leaving the original visible.

---

## 8. What must not be claimed from this file

- ❌ That any of the top four fashion blockers outranks another. They are inseparable at 191
  fashion mentions, and §5's scope argument is a structural property, not a ranking.
- ❌ That a criterion score is a measurement. Strong / Moderate / Weak are judgements with
  sources attached, which is what the evidence supports and no more.
- ❌ Any percentage computed on the survey. Survey findings read "N of the usable responses"
  and nothing else.
- ❌ That the gates in §2 were derived from evidence. They come from the brief's boundaries.
- ❌ That twelve candidates surviving the gates means twelve viable problems. It means
  twelve were not excluded *on the brief's boundaries alone*.
- ❌ That the engine's silence on a blocker means the blocker is small. Where the survey's
  free text raises something the engine missed, that is a finding about the instrument.

---

## 9. Sources

| What | Where |
|---|---|
| The six-term user-level chain, the 36 leaves, and where every driver sits | `synthesis/metric-decomposition.md` §2–§4 |
| The scope decision handed to Stage 2 | `synthesis/metric-decomposition.md` §6b |
| The 30-day window as a design constraint | `synthesis/metric-decomposition.md` §6c |
| The fourteen drivers, counts and constraint flags | `analysis/ranked-table.csv` |
| The four inseparable blockers, and H4 (platform trust) unresolved | `analysis/hypothesis.md` §Q3, §"Four rival explanations" |
| The eight user workarounds | `analysis/workaround-themes.md` |
| Post-desire scope; the no-money constraint; least-crowded solution space | `docs/context.md` §2, §3, §4 |
| The reading key for triangulation patterns | `ROADMAP.md` step 4.1 |
