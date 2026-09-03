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

## 7. The scoring *(Stage 4 — ROADMAP step 4.1)*

**Written 3 September 2026**, after `research/survey/findings.md` existed and had been read.
Nothing above this line has been edited. Where an assumption in §1–§6 turned out to be wrong,
§7.1 records it as a dated note and the original stays visible.

### 7.0 The data underneath this scoring

The live sheet was pulled again immediately before scoring (`scripts/fetch_sheet.py`, per
`docs/sheets-setup.md`). It returned **20 submissions, byte-identical** to
`research/survey/responses.csv`, most recent dated 28 August 2026. **No responses have
arrived since Stage 3 coded them.** The bases are unchanged, and every survey count below
reads against them: **20 submissions · 19 qualifying · 17 savers.**

### 7.1 What the rule flagged in advance, and whether it fired

Three things were written into §1–§6 before the survey was opened. Recording what each one
did is the whole point of having written them first.

| Flagged in advance | What actually happened |
|---|---|
| §4 — *anything Q5's free text raises that the engine did not find enters this list as a full candidate* | **Fired.** Two new candidates entered and are gated in §7.2 |
| §4 — *if Stage 3 supports H4, return safety net and fulfilment track record move from U4 to U5* | **Did not fire.** H4 came back **not reachable by this method** (`findings.md` §3). The 52 fashion mentions stay at U4. Both candidates lose anyway, for reasons that do not depend on which branch they sit on |
| §3 C3 — *the two account-scoped blockers C1 is most likely to favour are exactly the two most likely to fail C3* | **Anticipated a clash that never arose.** Both failed **C1** first, on the survey's evidence. The rule expected a fight between size-of-problem and buildability; the evidence settled it one criterion earlier |

> **Dated note, 3 September 2026 — one assumption in §3 was wrong.** C2's counting rule
> assumed each instrument would either speak to a candidate or stay silent on it. On value
> doubt the survey does **both**: it is the loudest answer when people write freely (6 of 17
> savers) and nearly the quietest when the same people are made to rank (1 of 19 qualifying).
> That is one instrument contradicting *itself*, which §3 has no band for. It is scored as a
> Moderate with the split written out rather than forced. No criterion is rewritten.

### 7.2 The candidate list at Stage 4 — fourteen, not twelve

§4 left the list locked against removal and open to addition, and required that anything the
unprompted free text raised without a home in the codebook enter as a **full candidate**,
with its absence from the engine recorded as an instrument failure rather than as evidence
it is rare. Two codes cleared `form-spec.md` §8's three-mention threshold. Both are gated
here on exactly the terms §2 sets out.

| New candidate | Survey base | Gate A — post-desire | Gate B — movable without money | Carried? |
|---|---|---|---|---|
| **`new-1` — the saved item lost to a better option found elsewhere** | 5 of 17 savers named it unprompted; 8 of 17 completed the purchase somewhere else (Q7) | **Pass.** Desire was intact — they bought the thing, elsewhere | **Partial.** Two of the five described a better *deal* (out of bounds); three described a better *option*, better quality, or more variety (in bounds) | **Yes**, on the non-price half only — the same split Gate B already forces between drivers 7 and 8 |
| **`new-2` — the occasion or need has not arrived yet** | 3 of 17 savers | **Pass**, and this is the distinction that matters: it is **not** driver 14. The wanting is intact and correctly parked; driver 14 is desire that has gone | **Pass.** The lever is a trigger at the right moment, not a discount | **Yes** |

**Fourteen candidates go into the scoring.** Twelve from §4, plus these two.

### 7.3 Step one — C1, leverage on the user-level 30-day metric

§6 says compare on C1 first and drop to C2 only where candidates are genuinely level.

> **One scoring decision declared before the table, because it would otherwise look like a
> convenience.** Drivers 1 (size & fit uncertainty) and 2 (appearance-on-me uncertainty) are
> scored **jointly**. They pass the gates individually and the engine counts them separately
> (27 and 5 fashion mentions of 191). They are scored together because a single artefact —
> photographs and fit reports from real buyers whose own measurements are stated — answers
> both questions at once, and because 14 of 19 qualifying respondents already go hunting for
> exactly that artefact. **This is not a volume claim and the two counts are never added to
> outrank anything.** Adding 27 and 5 to beat quality's 28 would be precisely the ranking §8
> forbids, and it is not done anywhere below.

| Candidate | Branch | C1 | Why, in one sentence | Source |
|---|---|---|---|---|
| **Size & fit + appearance-on-me** | U4 · 4a, 4b-ii | **Strong** | The single most often *decisive* blocker for the people who were made to choose — 8 of 19 qualifying picked one of the two as the one that mattered most, against 3 for the next option — and its fixes resolve doubt inside one session, which the 30-day clock rewards | `findings.md` §2 (Q11); `metric-decomposition.md` §3 U4, §6c |
| **`new-1` — lost to a better option elsewhere** | U5 · 5a, 5b | **Strong** | It is the business metric failing by definition: 8 of 17 savers completed the purchase somewhere else, so the demand converted and Myntra did not capture it | `findings.md` §1, §8.2 |
| Quality & durability doubt | U4 · 4b | Moderate | Present almost everywhere and decisive almost nowhere — 10 of 19 ticked it, 2 of 19 named it the one that mattered most; a doubt that is widely carried but rarely the thing that stops the purchase moves fewer users over the line | `findings.md` §2 (Q10, Q11) |
| Availability gap | U3 · 3a–3c *(hard gate)* | Moderate | Structurally the strongest position in the tree — nothing downstream can rescue a user whose whole wishlist is dead — and real in the responses (8 of 19 ticked sold-out, 3 of 19 decisive, 3 of the 8 who waited lost the item to stock), but the leaves that would move it are size-curve depth and restock lead time, which are supply, not doubt | `metric-decomposition.md` §3 U3; `findings.md` §2, §5 |
| Value doubt | U4 · 4e | Moderate | The loudest unprompted answer in the form (6 of 17 savers) and nearly the quietest when the same people rank (1 of 19) — see the dated note in §7.1; the in-bounds half is real but the instrument contradicts itself on how much it decides | `findings.md` §1, §2 |
| Listing can't be trusted | U4 · 4b-i | Weak | 6 of 19 ticked that the photos didn't feel trustworthy and 0 of 19 made it their top blocker; it describes the same evidence gap as the leading candidate rather than a separate one to solve | `findings.md` §2 |
| Not enough trustworthy information | U4 · 4c | Weak | It is the *mechanism* the other U4 drivers share, not a distinct blocker — H3 is only partly supported and does not absorb the money answers, so promoting it would be choosing a category rather than a problem | `findings.md` §3 (H3) |
| Return safety net unreliable | U4 · 4d | Weak | 0 of 17 savers named it unprompted and 1 of 19 made it their top blocker; on this sample the underwriting is *working*, which makes it the thing that lets people buy despite doubt rather than the doubt to fix | `findings.md` §2, §3 (H1) |
| Fulfilment track record | U4 · 4d | Weak | 0 of 17 unprompted and no clean checklist proxy — Q9's 16 of 19 is a lifetime-experience question and cannot be tied to a specific non-purchase, so no instrument can attach it to a lost sale | `findings.md` §2, §7 |
| Assortment mismatch | U5 · 5b | Weak | Only the post-save half is in scope at all, and that half is the same leak `new-1` describes with better evidence behind it | `metric-decomposition.md` §4 |
| Authenticity doubt | U4 · 4d-v | Weak | 2 of 19 ticked it, 0 of 19 decisive, 0 of 17 unprompted — the smallest signal any instrument gives it | `findings.md` §2 |
| **`new-2` — occasion / need not arrived** | U2 · 2b | Weak | 3 of 17 savers, and the save is *correctly* parked — the purchase is deferred, not lost, so the 30-day window scores it a failure by construction and a product change can bring the moment forward but cannot create the occasion | `findings.md` §4; `metric-decomposition.md` §6c |
| Price — waiting for a sale / can't afford | — | *Gated out at §4* | Fails Gate B | §4 |
| Desire faded / wrong moment | — | *Gated out at §4* | Fails Gate A | §4 |

**Two candidates come out Strong.** Everything else is Moderate or Weak on the criterion the
rule ranks first, so §6 requires the comparison to continue between those two alone.

### 7.4 Step two — C2, triangulation strength

Both survivors go to C2. The counting rule from §3 applies: instruments are not tallied, and
a silence is read for *why* it is silent.

| | **Size & fit + appearance-on-me** | **`new-1` — lost to a better option elsewhere** |
|---|---|---|
| **Metric decomposition** | Speaks. Sits at 4a and 4b-ii, inside the branch that carries 148 of 191 fashion mentions | Speaks. Sits at 5a/5b, and §6a argues the user-level metric makes capturing *one* item matter more than improving all of them |
| **Track A — the engine** | Speaks. 27 and 5 fashion mentions of 191, reported separately | **Near-silent.** The nearest code, assortment mismatch, is 12 of 191 and is not the same thing — the codebook has no code for losing the sale to a rival listing. §4's clause makes this an instrument gap, not evidence of absence |
| **Track B — desk research** | **Silent, and the silence is about our scoping.** The plan's six questions (Q1, Q2, Q4, Q5, Q8, Q9) never asked about fit; the one on-topic paper found, Hong & Pavlou (2014) on product fit uncertainty, was logged as an unverified lead because its stated effects are post-purchase | **Speaks, weakly.** Four qualifying Q5 findings on how shoppers compare alternatives, and a Q4 finding that more attractive alternatives raise the odds of postponing. None is India-specific or fashion-specific |
| **The survey** | Speaks loudest. 8 of 19 decisive; 13 of 19 perform at least one fit-evidence workaround by hand; **19 of 19 perform at least one evidence-assembly workaround** | Speaks. 5 of 17 unprompted; 8 of 17 bought elsewhere |
| **The hole, stated** | Nearly absent unprompted (2 of 17), and the ranked result is **primed** — Q10/Q11 showed people eleven of our own drivers, so it measures recognition, not salience | Rests on one instrument for its size. Two of its five unprompted mentions are price, which Gate B removes |
| **Band** | **Strong** | **Strong** |

**Still level.** Track B cannot separate them — it has no finding tying postponement to any
of the specific blockers this project identified, so its near-silence is neutral across the
whole candidate set rather than evidence against either. §6 requires the drop to C3.

### 7.5 Step three — C3, actionability by a product change *(the criterion that decides)*

| | **Size & fit + appearance-on-me** | **`new-1` — lost to a better option elsewhere** |
|---|---|---|
| **Leaves that move it** | 4a-i size-chart completeness (**Fast**), 4a-iii one-tap fit feedback after delivery (**Fast**), 4b-ii customer-photo coverage (**Fast**) | 5a-i competitor price-check (Medium, and the price half is out on Gate B), 5a-ii offline try-on (**Slow**), 5b substitute capture (Medium) |
| **What people already do by hand** | Three of the eight recorded workarounds: building a private per-brand fit map, ordering two sizes as a fitting room, going to a shop to try on. A workaround performed by hand is close to a free specification | One of the eight: price-checking a competitor — and the strongest lever against it is closing the reason to leave, which is the other candidate's fix |
| **Where the 8 who bought elsewhere went** | — | **5 went to a physical shop, 3 to another app.** The shop route is 5a-ii, the slowest leaf in the tree, and R16's own chain reads *"Didn't think it would fit right"* → *"Maybe if I tried that brand in the store once"* → bought in a shop |
| **Band** | **Strong** | **Weak** |

**The choice is made at C3.** `new-1` describes a real and under-measured loss, and the
honest reading of its own evidence is that a large part of it is the *consequence* of
unresolved fit doubt rather than an independent problem: the most common escape route is a
changing room. Naming it as the problem would mean building against a symptom.

**The C3 floor is satisfied.** §6.3 requires both outcomes to be written if the C1 winner
scores Weak on C3 — the winner scores Strong, so no bigger-but-unbuildable answer is being
suppressed. The one candidate that would have forced that write-up, fulfilment track record,
did not reach the floor: it failed C1 first.

### 7.6 The choice

> **The problem this project will solve:**
>
> **After saving a fashion item they already want, the shopper still cannot tell from the
> listing how it will fit or how it will look on a body like theirs — so they either
> assemble that evidence themselves, off the platform, or the save simply sits there.**

Named against the candidate list: **drivers 1 and 2 — size & fit uncertainty and
appearance-on-me uncertainty**, scored jointly on the terms declared in §7.3, sitting at
**U4 · 4a and 4b-ii** of the metric decomposition.

**The four things holding it up, each from a different instrument:**

1. **It is the most often decisive blocker.** Of 19 qualifying respondents, 8 chose fit or
   look-on-me as the one that mattered most — more than double the next option. H2 was
   supported, which means there is no shared hierarchy of blockers across people; the survey's
   own conclusion is that Stage 4 must therefore choose the blocker that is most often
   *someone's top one*, not the one with the largest total volume. This does.
2. **It is already being solved by hand, by everyone.** 13 of 19 perform at least one
   fit-evidence workaround, 14 of 19 hunt photographs from real buyers rather than the
   brand's — the single most-ticked behaviour in the entire form — and 19 of 19 do at least
   one evidence-assembly workaround. The engine's workaround themes 1, 4 and 5 are the same
   behaviour, written unprompted by different people.
3. **It resolves inside one session.** Three of its leaves are Fast, and
   `metric-decomposition.md` §6c makes speed a design constraint rather than a nicety: a fix
   that lands in three weeks produces the purchase after the 30-day window has already scored
   it a failure.
4. **It is where the off-platform leak goes.** 5 of 17 savers bought the item in a physical
   shop. Going to a changing room is the most expensive possible version of the workaround,
   and it is the only one the platform cannot follow them into.

### 7.6a The top three problems, and the one carried forward

`docs/open-decisions.md` **F1, locked 3 September 2026**, requires the problem section to
present **three** problems and then narrow to one. The three are grouped by the question the
shopper is left holding after the save. **This is a grouping, not a re-ranking.** The scoring
in §7.3–§7.5 is unchanged, and nothing that lost is promoted here.

| # | The question the shopper is left with | Against the candidate list | Where it stands |
|---|---|---|---|
| **1** | ***Will it fit, and will it look right on me?*** | Drivers 1 and 2 — size & fit uncertainty and appearance-on-me uncertainty, at U4 · 4a and 4b-ii | **Strong on C1 and Strong on C3 — the one carried into Stage 6 and the MVP.** 8 of 19 qualifying named one of the two as the blocker that mattered most; 13 of 19 already assemble fit evidence by hand |
| **2** | ***Is this worth the money?*** | Value doubt at U4 · 4e, read as an evidence question and grouped with quality & durability doubt at U4 · 4b — the reframing is recorded in §7.11 | Lost on **C2**: loudest answer when people write freely (6 of 17 savers), nearly the quietest when the same people are made to rank (1 of 19 qualifying). Carried as a **secondary benefit** of problem 1's fix — a photograph of worn cloth is evidence about cloth — not as a second thing to build |
| **3** | ***Can I risk it here, or should I check elsewhere?*** | The return safety net at U4 · 4d, and `new-1` — the saved item lost to a better option found elsewhere, at U5 · 5a and 5b | `new-1` lost on **C3**: 5 of the 8 savers who bought elsewhere went to a physical changing room, which makes most of it a *consequence* of problem 1 rather than a separate problem. The safety net is working rather than failing — 10 of 19 read the return policy before deciding to buy. Carried as two **constraints**: resolve the doubt inside one session, and do not weaken the return safety net |

**What this framing is, and what it is not.** F1 states it plainly: *the three-problem view is
presentation, not scope*. It shows a reader the shape of post-save hesitation without
pretending three things are being built. Problems 2 and 3 are carried as one secondary benefit
and two design constraints — all three already listed in §7.10 — and neither is re-scored.

### 7.7 C4 and C5, recorded for completeness

The choice was decided at C3, so neither of these changed it. Both are stated because §6
scores every criterion and because C4's answer shapes Stage 6.

- **C4 — solution-space crowding: Moderate, and the useful half is the uncrowded half.**
  Size charts and size recommenders are thoroughly crowded; every large fashion platform
  ships them, and the blocker persists anyway, which by §3's own test means the diagnosis
  behind those features is incomplete. What 14 of 19 actually go looking for — other buyers'
  bodies, in photographs, with the size they took — is not what the platform surfaces first.
  `docs/context.md` §3 names off-platform information seeking as the least crowded space and
  therefore the most defensible place to intervene, and that is exactly this behaviour.
- **C5 — segment reachability: Moderate, as a behaviour rather than a demographic.** The
  reachable group is *people who save fashion items without buying and already assemble fit
  evidence by hand* — 13 of 19 qualifying respondents. The engine's segment field adds
  nothing here and is not used: 50.8% of fashion mentions carry no segment and two models
  agreed only 60% of the time. Q8's self-reported segments are a different measurement and
  are not pooled with it. Step 5.2 inherits this and must not upgrade it into a demographic.

### 7.8 Why each runner-up lost

Every candidate, with the criterion it lost on. A reader asking *"why not X"* finds a
sentence.

| Runner-up | Lost on | The reason |
|---|---|---|
| **`new-1` — lost to a better option elsewhere** | **C3** | The strongest rival, and the biggest thing both instruments nearly missed — but its most common escape route is a physical changing room (5 of the 8 who bought elsewhere), which is the slowest leaf in the tree, and the price half of it is out on Gate B. Carried into Stage 6 as a **design constraint**, not dropped: the fix has to resolve the doubt *here*, in one session, or the shopper leaves to resolve it |
| **Quality & durability doubt** | **C1** | Widely carried and rarely decisive — 10 of 19 ticked it, 2 of 19 chose it as the one that mattered most. It does **not** lose on buildability (4b-iii, required fabric and spec fields, is Fast). Carried into Stage 6 as the adjacent facet: `findings.md` §4 shows two respondents raising **fabric and feel** spontaneously where nothing asked them, and fabric is what "quality" means to them |
| **Return safety net unreliable** | **C1** | Joint-largest in the engine and it collapses as a blocker the moment humans are asked: 0 of 17 unprompted, 1 of 19 decisive. It survives as a **pre-purchase decision aid** — 10 of 19 read the return policy before deciding to buy — which is H1's mechanism working rather than failing. It would also have failed C3's floor on refund cycle time and refund failure rate, but C1 settled it first. **Stage 6 constraint: the chosen solution must not weaken it**, because it is what makes the fit gamble attemptable |
| **Fulfilment track record** | **C1** | Not reachable by any instrument that can tie it to a lost sale: 0 of 17 unprompted, no clean checklist proxy, and Q9's 16 of 19 measures lifetime experience rather than one non-purchase. Every leaf under it is Slow and operational — courier accuracy, refund speed. It is a real problem and it is someone else's to fix; `docs/research-programme.md` §5 predicted this candidate would end here |
| **Availability gap** | **C4**, after a Moderate on C1 | The only hard gate in the tree and genuinely present (8 of 19 ticked sold-out, 3 of 19 decisive, 3 of the 8 who waited lost the item to stock while waiting). It loses because its product half — a back-in-stock alert — is a standard shipped feature across the category, and the rest is size-curve depth and restock lead time, which is buying and supply. **Named as the cheapest adjacent win** rather than the problem: `metric-decomposition.md` §3 calls it the cheapest fix in the tree, and it costs nothing to state that separately |
| **Value doubt** | **C2** | The instrument contradicts itself — loudest unprompted (6 of 17), nearly quietest when ranked (1 of 19) — and §7.1's dated note refuses to resolve that in either direction. It is **not** dismissed: "I can't tell if it's worth ₹6,000" is answered by evidence, not by a discount, and the same buyer photographs and fit reports that answer the chosen problem answer part of this one too. R15's *"It's costs 6000, not sure if it's worth it"* is a worth-the-money question, not an affordability one |
| **Listing can't be trusted** | **C1** | 6 of 19 ticked untrustworthy photos, 0 of 19 chose it as decisive. It names the same evidence gap as the chosen problem from the platform's side rather than a separate blocker, and 4b-i (photo standards) is inside the chosen problem's fix |
| **Not enough trustworthy information** | **C1** | It is the mechanism the U4 drivers share, not a distinct problem. H3 came back only *partly* supported and does not absorb the money answers, so choosing it would be choosing a category and calling it a decision |
| **Assortment mismatch** | **C1** | Only its post-save half is in scope, and that half is the leak `new-1` describes with better evidence behind it |
| **Authenticity doubt** | **C1** | The smallest signal any instrument gives it: 2 of 19 ticked, 0 of 19 decisive, 0 of 17 unprompted |
| **`new-2` — occasion / need not arrived** | **C1** | A **confirmed instrument failure** (3 of 17 savers against 1 mention in 191) and it stays a finding about our method, but it is a poor problem to build against: the save is correctly parked, so the purchase is deferred rather than lost, and the 30-day window scores a rational wait as a failure. A trigger can bring the moment forward; it cannot create winter. Carried to Stage 8 as a **measurement** point — the metric penalises correct behaviour |
| **Price — waiting for a sale / can't afford** | **Gate B**, at §4 | The lever is a discount, which the brief excludes |
| **Desire faded / wrong moment** | **Gate A**, at §4 | Desire is gone, so it is not a post-desire blocker |

### 7.9 What this section does not claim

Inherits §8 in full, and adds three.

- ❌ **That size & fit is bigger than quality, returns or fulfilment.** The engine cannot
  separate the top four at 191 fashion mentions and nothing here says otherwise. The choice
  rests on a *different measurement from a different instrument* — which blocker 19 people
  named as decisive when made to choose one — and on the branch of the tree each sits on.
- ❌ **That the 8 of 19 ranked result is unprimed.** Q10 and Q11 showed respondents eleven of
  our own fourteen drivers. It measures recognition, and the choice is made knowing that.
  The unprimed evidence points at money; §7.8 keeps the in-bounds half of it live rather
  than burying it.
- ❌ **That the survey's counts generalise.** 19 self-selected people from one personal
  network. No percentage is computed on them anywhere in this file.

### 7.10 What Stage 5 inherits

| Carried forward | Why |
|---|---|
| The problem statement in §7.6, and its four supports | Step 5.1's root cause and target outcome |
| **Behaviour, not demographic** — savers who already assemble fit evidence by hand (13 of 19) | Step 5.2 must state this plainly rather than upgrading it into a demographic |
| Workaround themes 1, 2, 4, 5 and 7 | Step 5.1 asks for existing workarounds by name, and these five are the same behaviour |
| **Constraint — do not weaken the return safety net** | 10 of 19 use it as the thing that makes an uncertain purchase attemptable. Breaking it to solve fit would trade one blocker for a worse one |
| **Constraint — resolve it in one session** | 5 of 17 left the platform for a changing room; `metric-decomposition.md` §6c makes speed structural, not cosmetic |
| **Adjacent facet — fabric and feel** | If the solution can carry a second signal cheaply, this is the one the responses ask for unprompted |
| **Cheapest adjacent win — a back-in-stock alert** | Not the chosen problem, and worth naming separately so it is not lost |

---

### 7.11 Dated note, 3 September 2026 — value doubt, revisited

**§7.8 recorded value doubt as losing on C2, and that stands.** This note does not overturn
it; it records a reframing that came out of presenting the findings, and says what changed
and what did not.

**What changed.** Read as *"I can't afford it"*, value doubt is a price problem and Gate B
removes it. Read as *"I can't tell whether this cloth is worth this price"*, it is an
**evidence** problem, and it is the same question the engine's largest code — quality &
durability doubt (28 of 191) — asks from the other end. Grouped that way, it is one of the
three problems the Stage 4–5 review report presents to a reader, under the heading *is this
worth the money*.

**What did not change.** The instrument still contradicts itself: loudest unprompted (6 of 17
savers phrased it as *worth*), nearly quietest when the same people rank (1 of 19). That is
why it lost C2 and why it is not the chosen problem. Nothing here promotes it.

**The practical consequence, and it is small.** The chosen problem's fix — buyer photographs
with the wearer's size stated, plus required fabric and spec fields — already answers part of
this one, because a photograph of worn cloth is evidence about cloth. So value doubt is
carried into Stage 6 as a **secondary benefit of the chosen solution**, not as a second
problem to build against. `synthesis/problem-definition.md` §6 already says this; this note
makes the link explicit from the selection side.

**What must not be read into this note:** that value doubt was re-scored, that C2 was
re-applied, or that the choice at §7.6 is any less settled. The ranking above is unchanged.

---

## 7A. RICE, applied afterwards as a cross-check *(added 3 September 2026)*

**Why this exists.** The choice at §7.6 was made by applying five criteria in a stated priority
order and stopping at the first one that separated the candidates — not by scoring. A reader
who prioritises with **RICE** (Reach × Impact × Confidence ÷ Effort, the scoring model Intercom
published and ProductPlan documents) will want to know whether that ordering is a property of
the evidence or an artefact of our method. This section answers that by running RICE over the
same candidates and reporting what it says, including where it disagrees.

**It does not replace anything.** `docs/open-decisions.md` **C2** rejected a weighted score
inside the engine's ranked table, and that stands — this is a separate artefact, computed
after the decision, on the selection candidates rather than on the driver table. If the two
ever conflict, §7.6 wins and the conflict gets written down.

### 7A.1 The point system, declared before any score is given

Every input below is either a count from the survey (base stated) or a judgement mapped to a
stated threshold. **The thresholds are ours and are labelled `[assumed]`.** RICE's own
documentation is explicit that all four inputs are estimates; the thresholds exist so that a
reader can check we applied them consistently rather than tuned them to a result.

| Factor | RICE asks | What we substitute, and why | Scale |
|---|---|---|---|
| **Reach** | How many people, in a period | We have no Myntra traffic figure, so the proxy is **how many of the 19 qualifying respondents said the blocker was true of them** (Q10, tick-all-that-apply). Counted **per person** — someone who ticked both *fit* and *look on me* counts once, never twice | The count itself, 0–19 |
| **Impact** | How much it matters to each | Q11 asked which single ticked blocker **mattered most** (base 19 qualifying). RICE's own five-point scale, anchored to that count `[assumed]`: **3** = 8 or more · **2** = 4–7 · **1** = 2–3 · **0.5** = 1 · **0.25** = 0 | 3 / 2 / 1 / 0.5 / 0.25 |
| **Confidence** | How sure we are | RICE's three bands, anchored to how many of the four instruments speak `[assumed]`: **100%** = three or more speak and agree · **80%** = two speak · **50%** = one speaks. **Then one band is deducted** where the evidence is primed or an instrument contradicts itself | 100% / 80% / 50% |
| **Effort** | Person-months | We cannot estimate Myntra's engineering, so the proxy is the **speed band already assigned to each leaf** in `metric-decomposition.md` §6c `[assumed]`: **Fast = 1** · **Medium = 3** · **Slow = 9**. The leaf used is the one that actually resolves the doubt, not the cheapest one available | 1 / 3 / 9 |

Two rules held throughout, both inherited from §8 and from `ROADMAP.md`:

- **No percentage is computed on the survey.** Reach is a count against a named base, never a rate.
- **Counts from different instruments are never added.** The engine's mention counts appear
  nowhere in this scoring. Every Reach and Impact figure below comes from the survey alone,
  on one base — 19 qualifying respondents.

### 7A.2 The scores

Reach and Impact are counted from `research/survey/responses.csv`; the union figures were
recomputed from the file rather than read off a table, because Q10's options overlap.

| Problem | Reach *(of 19 qualifying)* | Impact *(Q11 decisive)* | Confidence | Effort | **RICE** |
|---|---|---|---|---|---|
| **1 — Will it fit, and look right on me?** | **12** ticked *fit* or *look on me*, counted once each | 8 chose one of the two → **3** | 3 instruments speak, **less one band for priming** → **80%** | Three **Fast** leaves — size-chart completeness, buyer-photo coverage, one-tap fit feedback → **1** | **28.8** |
| **2 — Is this worth the money?** | **12** ticked *worth the price* or *quality and fabric*, counted once each | 3 chose one of the two → **1** | The survey contradicts itself — loudest written freely, near-quietest when ranked → **50%** | 4b-iii, required fabric and spec fields, **Fast** → **1** | **6.0** |
| *Availability gap — scored for comparison, not one of the three* | **8** ticked *my size or colour was sold out* | 3 chose it → **1** | 3 instruments speak, less one band for priming → **80%** | Back-in-stock alert, **Fast** → **1** | **6.4** |
| **3 — Can I risk it here, or check elsewhere?** | **3** ticked *couldn't return it without a hassle* | 1 chose it → **0.5** | Consistent but thin, and the engine has no code for losing a sale to a rival listing → **50%** | 5a-ii, going to a shop to try on, **Slow** → **9** | **0.08** |

`new-1` — the saved item lost to a better option found elsewhere — **cannot be scored on this
base and is not given an invented one.** Q10 never offered it as an option, so there is no
Reach figure out of 19 for it. That absence is the instrument gap §7.2 already recorded, not
evidence the problem is small: 8 of 17 savers completed the purchase somewhere else. Scoring it
against a different base would put two denominators in one table, which the project's rules
forbid.

### 7A.3 What the cross-check says

- **The ordering does not change.** Problem 1 scores **28.8**, roughly **4.5×** the next
  candidate. It leads on *every one of the four factors at once* — most people affected,
  most often decisive, best-evidenced, and cheapest to build. When one option wins every
  factor, no set of weights can reverse it, which is the useful result here: the §7.6 choice
  is not an artefact of having applied criteria in a particular order.
- **One disagreement, and it is small.** RICE puts the availability gap (**6.4**) marginally
  above problem 2 (**6.0**), because a back-in-stock alert is cheap and 3 people named
  sold-out as decisive against 3 for worth-and-quality. §7.8 reached the same place in words —
  it calls availability *"the cheapest adjacent win"* — so the two methods agree on substance
  and differ only on which gets printed second. **§7.6 is unchanged and problem 2 keeps its
  place**, because F1's three are grouped by the question the shopper is left holding, and
  "my size was gone" is not a doubt to resolve — it is a gate that has already closed.
- **The gap between 28.8 and 6.4 is not a measurement.** It is the product of one real count
  and three judgements on scales we set. It supports *"clearly first"*. It does not support
  *"4.5 times better"*, and that phrasing appears nowhere.

### 7A.4 What must not be claimed from this section

- ❌ **That the project prioritised with RICE.** It did not. The decision was made at §7.6 by
  the rule written before the survey was read; this was computed afterwards and changes nothing.
- ❌ **That these scores are measurements.** Reach is a real count. Impact, Confidence and
  Effort are judgements mapped to thresholds we invented and labelled.
- ❌ **That a higher score means a better solution.** RICE ranks *problems* here, and the
  Effort proxy describes the speed of a leaf in the decomposition, not a build estimate for
  anything in Stage 6.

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
