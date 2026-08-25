# Architecture — AI Discovery Engine

Build doc. Internal working reference, not a panel artefact.

Reads alongside: `docs/context.md` (why the project exists) and `docs/discovery-engine-spec.md` (what must be true when it's done).

---

## 1. What this doc decides — and what it doesn't

**Decides:** the two research tracks, which question goes to which, the pipeline stages, tools, the shape of the data at each stage, how accuracy gets measured, and how the public link gets made.

**Doesn't decide:**

| Question | Lives in |
|---|---|
| Why this project exists, what's in scope | `docs/context.md` |
| What "done" looks like, required outputs | `docs/discovery-engine-spec.md` |
| What we actually found | `analysis/` (not yet created) |
| Corpus size, date range, exact search queries | Open — see §10 |

Nothing here is settled by taste. Every choice below either follows from a constraint in the spec or is a trade-off with a stated cost.

---

## 2. Two tracks, not one pipeline

The ten questions in `discovery-engine-spec.md` §2 are not equally answerable from public conversation. People post about what annoyed them; they don't post about why they saved something to a wishlist, or how they mentally compared two shirts.

Building one pipeline and pointing it at all ten questions would produce confident-looking answers to four questions where the data says nothing. So: two tracks, different methods, different evidence standards, neither pretending to be the other.

| | **Track A — Systematic** | **Track B — Desk research** |
|---|---|---|
| **What it is** | Bulk collection from sources that offer an official API (a sanctioned way to request lots of data at once, instead of scraping pages) | Targeted reading — published studies, industry reports, articles, individual threads found by search |
| **Sources** | Reddit, Google Play reviews, Apple App Store reviews, YouTube comments | UX research bodies (Baymard and similar), e-commerce industry reports, Quora, blogs, news, one-off forum threads |
| **Volume** | Hundreds to low thousands of items | Tens of sources, read properly |
| **Output** | The ranked driver table — counts, shares, segment breakdown | Named findings, each with a citation. No percentages of our own. |
| **Evidence rule** | We compute the denominator and state it | We cite *their* sample size and method — and never merge their number with ours |
| **Answers** | Q3, Q6, Q7, Q10 — and the measurable half of Q2 | Q1, Q5, Q8, Q9 — supports Q4 and the wishlist-specific half of Q2 |
| **Known weakness** | Skewed to complainers; silent abandoners invisible | Mostly about e-commerce and wishlists in general, not Myntra specifically |

### The hard rule between them

**A Track B finding never contributes to a number in the ranked table.** It appears as a separately labelled claim with its source attached.

*Why:* `discovery-engine-spec.md` §4 makes "survives the question *what's the denominator?*" a pass/fail condition. The moment a cited industry statistic gets averaged into our own counts, no number in the deck has a defensible denominator any more.

*What we lose:* the deck carries two visibly different strengths of claim instead of one tidy uniform table. Accepted — spec §5 already treats stating limitations as a strength, and a reader who can see which claims are ours will trust the ones that are.

---

## 3. Question → track map

The reason this doc exists. Confidence ratings are **my assessment, not measured** — Stage 0 (§5) is what turns them into facts.

| # | Question | Track | Confidence |
|---|---|---|---|
| Q2 | What prevents wishlisted products from being purchased | **A + B** | **Moderate** — *revised 20 Aug 2026 after Phase 0.* Users express the blockers freely but almost never attach them to a saved item: "wishlist" appears in 47 of 12,215 probe items (0.38%). Track A answers what the blockers are, with our denominators; the step from "blocker expressed" to "blocker operating at the saved-item stage" is an interpretation, and it is a documented one, not a silent one — same treatment as Q3. Track B covers the wishlist-specific part the corpus can't reach. |
| Q3 | What uncertainties remain after finding a product they like | A | **Strong** — arrives as complaints ("sizing is a joke"), not as stated uncertainty. Needs interpretation, and that interpretation is a documented step, not a silent one. |
| Q6 | What information users seek outside the app | A | **Moderate** — *revised 20 Aug 2026 after Phase 0.* Holds where people write at length (Reddit: store visits, review-checking, asking friends, all unprompted). Thin in app-store reviews, which are written after purchase and rarely narrate pre-purchase research. Rating depends on Reddit and YouTube carrying their weight — and both are currently under-collected. |
| Q7 | Role of fit, size, styling, price, reviews, occasion, social validation | A | **Strong** — this *is* the ranked table |
| Q10 | Unmet needs recurring across conversations | A | **Moderate** — emerges across mentions rather than being stated in any one |
| Q4 | What causes users to postpone | A + B | **Moderate** — "waiting for the sale" is highly visible; other postponement reasons aren't |
| Q1 | Why users add to wishlist | **B** | **Weak in raw talk** — almost nobody narrates why they saved something. Answered from published UX research, labelled as such. |
| Q5 | How users compare shortlisted products | **B** | **Weak in raw talk** — rarely described out loud. Answered from published UX and shopping-behaviour research. |
| Q8 | Wishlist as intent vs. bookmarking | **B** (+ A signals where they exist) | **Weak, but less weak than assumed** — *revised 20 Aug 2026 after Phase 0.* People still don't post "I was only bookmarking," so Track B remains the primary answer. But the probe found usable Track A signal: users describing the wishlist as a buying queue (*"sometimes I only open wishlist products, do quick search and order"*), and describing it decaying into out-of-stock items. Collect those signals rather than assuming they don't exist. |
| Q9 | How behaviours differ across segments | A (behavioural only) + B | **Weak.** Segments must be inferred from text — see decision 3 in §4 |

### The engine answers all ten. Full stop.

`discovery-engine-spec.md` §2 sets ten questions and the engine is obliged to answer every one of them **from its own research**. Track A and Track B are both the engine's research — one is data we collected, the other is research we read. Neither is a placeholder for something a later phase will do.

**The interviews do not fill gaps left by the engine.** The Part 3 brief is titled *"Validate the Opportunity Through User Research"* and opens with *"AI-generated insights are only a starting point."* That is a validation phase, not a rescue phase. It tests what the engine concluded; it needs something to test.

**No spec question ever gets reworded to fit the data.** *Added 20 Aug 2026.* When Phase 0 shows the corpus can't reach a question, the response is to **change which track answers it** — never to rewrite the question into one the corpus happens to fit. The ten questions come from `discovery-engine-spec.md` §2, which defines what "done" means; this doc assigns tracks and may not edit the spec. Track B is a full answer with a citation attached, not a lesser one, and a question moved there is answered rather than quietly narrowed. Q2 was reassigned on exactly these terms.

So for Q1, Q5, Q8 and the wishlist-specific half of Q2 — the questions the corpus is weakest on — the obligation is to **answer them properly from secondary research**, not to shrug and pass them along:

- The answer is stated, with its source, its sample size and its method (§7).
- The weakness is stated alongside it — *"this comes from published research on e-commerce wishlists generally, not from Myntra users specifically."*
- **Then** the interviews test whether it holds for this segment. If they contradict it, that's a finding, and a good one.

**This raises the bar on Track B, not lowers it.** If desk research is answering three of the spec's ten questions — including Q8, one of the named heavyweights — it needs a deliberate search plan, not opportunistic reading. It gets one before it runs.

Q3 and Q6, the other two heavyweights, are Track A strong. So of the three questions the spec weights most, two are answered from our own corpus with real denominators and one from cited research — a position worth stating plainly rather than letting a reader discover it.

---

## 4. Five decisions everything else follows from

### 1. The unit of analysis is a *mention*, not a post

One comment can carry three separate blockers: *"it's overpriced, I never know my size there, and returns take forever."* That's three mentions, not one post.

**Why:** counting posts undercounts drivers and makes the denominator meaningless. Every percentage in the output becomes *"X% of relevant extracted mentions (n=…)"* — exactly the format spec §3 demands.

**What we lose:** one talkative user can contribute several mentions and pull the ranking. *Mitigation:* cap mentions per author, and report the author count alongside the mention count so a reader can see the spread.

### 2. Coding happens in two passes, not one

**Pass 1 — open coding.** Read a **stratified** sample (~150 items) and let the driver list emerge from what's actually there.
**Pass 2 — classification.** Freeze that list into a codebook and classify everything against it.

*Stratified means drawn proportionally across every source and across the whole date range — not the first 150 rows.* A sample that is 150 Reddit comments produces a codebook with no home for the complaints that dominate app-store reviews, and that only surfaces at the first checkpoint, after five wasted batches. This costs nothing to get right and is the cheapest insurance in the pipeline.

**Why:** spec §1 requires drivers "derived from the data rather than assumed." Handing the AI a list of drivers I guessed at, then asking it to sort text into them, fails that outright — it would find exactly what it was told to look for. This is also the direct defence against spec §4's second condition ("tells you at least one thing you did not believe on day one").

**What we lose:** real time, and a frozen codebook can't absorb something interesting spotted late. *Mitigation:* an explicit "other / unclassified" bucket. If it exceeds ~10% of mentions, the codebook was wrong and Pass 1 gets redone rather than patched.

### 3. Segments are behavioural, not demographic

You cannot know a Reddit poster's age, income or city. You *can* read behaviour off the text: occasion-driven buyer, chronically size-unsure, cross-checks elsewhere before buying, price-anchored, brand-loyal.

**Why:** spec §3 requires a segment × driver breakdown. Behavioural segments are the only kind this data can honestly support — and they're more actionable anyway, because a product fix targets a behaviour, not an age bracket.

**What we lose:** a panel might expect demographic segments. The deck states why they're unavailable. Any segment tag is still an inference from text and gets flagged as one, with a confidence attached.

### 4. The validation set is hand-labelled *before* the model's output is seen

~100 mentions, labelled by Kaustubh, sealed, then compared against the engine's classifications.

**Why:** labelling after seeing the AI's answer isn't validation, it's agreement — you'd unconsciously ratify what's already on screen. Spec §3 makes a stated accuracy figure a required output; it's only worth stating if it was produced honestly.

**What we lose:** an evening of tedious work, with no substitute.

### 5. Every stage writes a new file; raw data is never overwritten

Required by `.claude/rules/data-analysis.md`, and it's what makes traceability real rather than aspirational — any number in the deck can be walked backwards to the source row that produced it.

**What we lose:** file clutter. Negligible.

---

## 5. Track A pipeline

| # | Stage | In | Out | Tool | File |
|---|---|---|---|---|---|
| **0** | **Probe** | Nothing | A read of what's actually out there | Hand, browser | `research/probe-notes.md` |
| 1 | Collect | Search terms, date range | Raw items | Python + official APIs | `data/raw/<source>-<date>.csv` |
| 2 | Dedupe & clean | Raw | Deduplicated, normalised text | Python | `data/clean/corpus.csv` |
| 3 | Relevance filter | Clean corpus | Items about post-desire hesitation | Claude Code, batched + written rule | `data/clean/relevant.csv` |
| 4 | Mention extraction | Relevant items | One row per distinct blocker | Claude Code, batched | `analysis/mentions.csv` |
| 5 | Open coding | Random ~150 mentions | Draft driver list | Claude + human review | `analysis/codebook-draft.md` |
| 6 | Codebook freeze | Draft | Final driver definitions | Human decision | `analysis/codebook.md` |
| 7 | Classify | All mentions + codebook | Driver **and severity** per mention | Claude Code, batched | `analysis/coded.csv` |
| 8 | Segment tag | Coded mentions | Behavioural segment per mention | Claude Code, batched | `analysis/coded-segmented.csv` |
| 9 | Validate | Sealed hand labels vs. output | Accuracy figure | Python | `analysis/validation.md` |
| 10 | Aggregate | Coded + segmented | Ranked table (volume · outcome split · constraint flag), segment × driver | Python | `analysis/ranked-table.csv` |
| 11 | Frame the hypothesis | Ranked table | Two named cells + one falsifiable claim | Human decision | `analysis/hypothesis.md` |

Every row of `ranked-table.csv` carries example `mention_id`s alongside its count, so a cell in the final deck can always be walked back to the specific comments behind it. An aggregate that loses its source IDs breaks traceability at the last step.

**The ranked table carries three columns and no fourth.** Volume (counted), outcome split across Delayed/Diverted/Dropped (counted, own denominator), constraint flag (judgement, labelled). Ranking is by **volume**; out-of-bounds drivers stay visible and struck through rather than silently demoted. There is deliberately **no combined score** — see spec §3, *How drivers get compared*. Drivers too close on volume to separate meaningfully are reported as *comparable*, with the outcome split describing the difference in prose.

### Stage 11 is not optional

Spec §4 requires the engine hand Phase 03 **a specific hypothesis to falsify — not a theme to explore.** A ranked table on its own doesn't do that; it's a description, and someone still has to turn it into a claim that could be proved wrong.

The output of stage 11 is one sentence of the form: *"We believe [segment] abandons wishlisted items primarily because of [driver], and interviews will show X rather than Y."* If the interviews can't come back with a "no," it isn't a hypothesis and stage 11 isn't finished.

### Stage 0 comes before any code

Everything in this document is currently a guess about data nobody has read. Stage 0 is 50–100 items collected by hand, read properly, and written up. It costs an hour or two and no API keys, and it either confirms the confidence ratings in §3 or tells us they're wrong while changing course is still cheap.

**Do not skip to Stage 1.** Writing collection code against an imagined corpus is the most expensive mistake available here.

### Stage 3 is the highest-stakes step in the pipeline

The relevance filter sets the denominator for everything downstream.

- Too loose → percentages diluted with irrelevant chatter, and every driver looks smaller than it is.
- Too tight → we've hand-picked the answer and the "finding" is just the filter reflected back.

**Therefore:** the filter's rule is written down in plain language before it runs, its pass rate is reported in the output, and a sample of rejected items gets eyeballed to confirm nothing important is being thrown away.

### Decision: Claude Code throughout, with a reset-per-batch protocol

**No API key, no separate billing.** All AI stages run in Claude Code. The consistency problem the API would have solved is solved instead by discipline — described below, and it costs manual effort rather than money.

**The problem being solved.** A conversation accumulates context. By mention 900 the judgement calls made at mention 40 are still sitting in the model's memory, quietly shaping how later items get read. The rule applied at the end isn't quite the rule applied at the start. That undermines §8's accuracy figure: hand-label 100 mentions the engine classified early, and the figure describes the run's best stretch rather than the whole run — flattering and wrong, the exact failure spec §3 names.

**The fix: a blank context for every batch.** Two ways to get one, and they produce the same result:

| | How | Who drives it |
|---|---|---|
| `/clear` | Wipes the conversation; the next batch starts with a Claude that has seen nothing | **Kaustubh**, manually, once per batch |
| **Subagent** | A separate Claude instance, blank by definition, spawned per batch | Claude, automatically |

**Chosen: subagents, with a human checkpoint every fifth batch.** Same fresh-context guarantee, without thirty manual cycles. Kaustubh reviews the output of batches 5, 10, 15… before the run continues, so a codebook problem surfaces after five batches rather than after thirty.

*Known limitation:* subagent reports accumulate in the orchestrating conversation. That doesn't touch the classifications themselves — each subagent judged its batch blind — but the orchestrator isn't a neutral reader by the end of the run. Acceptable, because its remaining job is aggregation (stage 10), which is arithmetic.

**What makes either method work — the instructions must be a file, not a typed message.** A blank Claude has forgotten the codebook and the task. Both live on disk and get re-read each time. Re-typing the instructions per batch reintroduces variance from the *human* side; a fixed pointer to a fixed file does not.

**Per-batch procedure** (identical whether a subagent or a manual `/clear` runs it):

1. Start blank — spawn a subagent, or `/clear`
2. Single instruction: `Follow analysis/classify-prompt.md for data/clean/batches/batch-NN.csv`
3. Read `classify-prompt.md` + `codebook.md` + the batch; write `analysis/coded/batch-NN.csv`; report the "other" bucket count
4. Every fifth batch: stop and get human review before continuing

**Batch size ~50 mentions.** Small enough that within-batch drift is negligible, large enough to keep the number of batches sane. A 1,500-mention corpus is 30 batches. Adjust after the first checkpoint shows how much drift is actually occurring.

### The two files that drive classification

Everything above depends on two frozen files. They do different jobs and shouldn't be merged.

| File | Holds | Written at |
|---|---|---|
| `analysis/codebook.md` | **The categories.** One entry per driver: definition, what counts, what doesn't, two real examples, constraint flag. | Stage 6, then frozen |
| `analysis/classify-prompt.md` | **The procedure.** Which files to read, the exact output columns, how to record confidence, when to use the "other" bucket, what to do with an ambiguous mention. | Before stage 7, then frozen |

**The codebook is what survives the reset.** After `/clear` or in a fresh subagent, it is the entire memory of the task — without it, batch 2 has no idea what batch 1 decided. It is also what Kaustubh uses to hand-label the validation set, so both sides are answering the same question; different definitions would make the accuracy figure meaningless.

**Each codebook entry's "doesn't count" section carries most of the weight.** Vague boundaries between two adjacent drivers are the single biggest cause of low self-consistency — the same mention lands in one driver on Tuesday and its neighbour on Thursday. Every entry names at least one thing it excludes and where that belongs instead.

Illustrative shape `[the real drivers emerge from stage 5 open coding, not from assumption]`:

```markdown
## D3 — Size uncertainty

**Definition:** The user can't tell whether the item will fit them.

**Counts:** inconsistent sizing across brands; not knowing which size to
pick; wanting real measurements; size charts wrong or missing.

**Doesn't count:**
- Item arrived in the wrong size → fulfilment, post-purchase, out of scope
- "Will this look good on me" → D5, styling uncertainty

**Examples:**
- "every brand on there sizes differently, I never know what to order"
- "wish they gave actual measurements instead of just S/M/L"

**Constraint flag:** in-bounds — solvable without discounting.
```

**Stages 0, 5, 6 and 11 need no special handling.** The probe, open coding, the codebook decision and framing the hypothesis are judgement work done once, in one sitting. Accumulated context helps there rather than hurting.

### What happens at a checkpoint

A checkpoint is a **stop**, not a formality. Subagents run unattended, so without one a systematic error keeps producing wrong output until the run ends — and then all of it gets thrown away. Reviewing every five batches caps the damage at five.

Roughly twenty minutes, six checks, cheapest signal first:

| # | Check | Looking for | Points at |
|---|---|---|---|
| 1 | Spot-check 10 random rows | Read the mention, read its driver. Do you agree? 1–2 disagreements is normal; 4+ is a problem | Overlapping boundaries |
| 2 | "Other" bucket rate | Over ~10% | A missing driver, or one defined too narrowly |
| 3 | Distribution shape | One driver holding 50–70% of everything | A driver defined too broadly |
| 4 | Empty drivers | Any driver at near-zero across 250 items | A phantom driver — noise in the open-coding sample |
| 5 | Boundary test | Pull 5 mentions from each of the two most-confusable drivers. Can *you* tell them apart? | If you can't, neither can the model |
| 6 | Confidence flags | Low-confidence classifications clustering on one driver | That definition is fuzzy |

Then either continue, or stop and fix.

**Expect one revision.** A codebook needing rework after the first checkpoint is the normal shape of this work, not a failure — it is written from ~150 mentions and applied to ~1,500, and everything that goes wrong lives in that gap. What *would* be a failure is discovering it at batch 30.

**Overlapping boundaries is the failure to watch for**, because it is the only one that hides. A missing driver shows up as a big "other" pile; an over-broad driver shows up in the distribution. But when two drivers overlap, every mention still gets a plausible-looking label — nothing appears broken until the repeat check reports low self-consistency. Checks 1, 5 and 6 exist specifically to catch it earlier than that.

### Two consistency checks — required, not optional

The reset protocol reduces drift but doesn't prove it's gone. These two checks measure what's left, and both produce a number for the deck.

**1. Scatter the validation set.** The ~100 hand-labelled mentions (decision 4 in §4) are **not** classified as one block. Three or four are mixed, unmarked, into every batch. The accuracy figure then samples the whole run — early batches and late — instead of describing one stretch of it. Without this, the reset protocol is unverified and the accuracy figure is not trustworthy.

**2. The repeat check.** ~30 mentions are classified in an early batch and slipped back in, unmarked, near the end of the run. Comparing the two passes gives a self-consistency figure:

- High agreement → the reset protocol worked, and there's a number to prove it.
- Low agreement → drift is real, it has been measured rather than hidden, and it gets reported.

Either outcome is publishable: *"On 30 mentions classified twice at different points in the run, the engine agreed with itself N times."* Most case studies don't measure their own consistency at all.

---

## 6. Track A data model

Plain field lists. The mention record is the important one — it's what makes "every claim links back to a source row with a URL" (spec §3) true rather than aspirational.

**Mention record** — one row per distinct blocker:

| Field | What it holds |
|---|---|
| `mention_id` | Unique ID |
| `source` | reddit / play_store / app_store / youtube |
| `source_url` | Direct link to the original |
| `date` | When it was posted |
| `author_hash` | Pseudonymised author ID — enables the per-author cap without storing usernames |
| `raw_text` | The original item, unedited |
| `mention_text` | The specific span expressing this blocker |
| `driver` | Assigned code from `codebook.md` |
| `driver_confidence` | How sure the classification is |
| `severity` | What happened to the purchase: `delayed` / `diverted` / `dropped` / `not_stated` (spec §3) |
| `severity_confidence` | How sure that rating is — tracked separately, because severity is a judgement and driver is a category match |
| `segment` | Behavioural segment tag |
| `segment_confidence` | How sure that tag is |
| `constraint_flag` | in-bounds / out-of-bounds / partial, against the no-monetary-incentives rule |
| `is_workaround` | Whether it describes a user workaround (spec §3 requires these collected during analysis, not reconstructed later) |

**Codebook entry** — one per driver: name, one-line definition, what counts, what doesn't, two example mentions, constraint flag with reasoning, and one worked severity example per level showing how the ladder applies to *this* driver.

The `constraint_flag` field is where price gets handled. Spec §3 calls for separating "can't discount" from "can reduce uncertainty about value" — so price complaints split across `out-of-bounds` (wants a lower price) and `in-bounds` (can't tell if it's worth the price). That split is a finding in itself, not bookkeeping.

---

## 7. Track B method

**Qualifies as a citable source:** published UX or e-commerce research with a stated method and sample size; industry reports from named organisations; academic work; substantial first-person accounts where the author and date are identifiable.

**Does not qualify:** undated listicles, vendor marketing dressed as research, blog posts citing statistics with no traceable original, anything where the sample and method can't be established.

**Every Track B finding is recorded as:**

| Field | Why it's there |
|---|---|
| Claim | The finding in one sentence |
| Source + URL | Traceability |
| Their sample size and method | The reader judges the strength, not us |
| Date | Wishlist behaviour research from 2014 is a different world |
| Transfer note | How far it plausibly applies to Indian fashion e-commerce — stated honestly, including "unclear" |
| Which question it answers | Q1 / Q5 / Q8 / Q9 — this is the engine's answer to that question, not background reading |

**Standing rule:** Track B produces no percentage of ours. If a source says "42% of shoppers use wishlists as bookmarks," that is reported as *their* finding with *their* n attached — never restated as if it were something this project measured.

---

## 8. Validation, and how the tracks combine

### Three figures, not one

Because classification runs in Claude Code rather than through an API (§5), the output carries **three** measured numbers rather than one.

**1. Driver accuracy — does the engine pick the same topic as a human?**
Of the ~100 mentions hand-labelled before seeing any output, how many did the engine classify the same way? Reported plainly: *"of 100 mentions labelled by hand, the engine agreed on N."* Those 100 are scattered across every batch (§5), so the figure describes the whole run.

Realistically this lands somewhere in the 65–85% range `[assumed — my expectation, not a measured result]`. Spec §3 is explicit that a mediocre published figure beats an unstated flattering one, so it goes in the deck whatever it says. A low figure is also diagnostic: it usually means the codebook has two drivers that overlap, which is fixable.

**2. Severity accuracy — does the engine read the outcome the same way as a human?**
The same 100 sealed mentions carry a hand-assigned severity (`delayed` / `diverted` / `dropped` / `not_stated`). This is reported **separately from driver accuracy and never averaged with it** — a driver is a category match, severity is a judgement about what a person did next, and blending the two hides which half is weak.

Expect this figure to land below driver accuracy `[assumed]`. Publish it anyway. The most common failure is the engine inferring `dropped` from an angry tone when the comment never says what happened — which is exactly what the `not_stated` bucket exists to prevent, and what this figure catches if it doesn't.

**3. Self-consistency — does the engine agree with itself?**
Of the ~30 mentions classified twice at different points in the run, how many got the same driver both times? This is what proves the reset protocol worked. A high figure retires the drift concern with evidence rather than assertion; a low one gets reported as a limitation.

Publishing both is stronger than publishing accuracy alone: it answers the obvious follow-up question — *"how do you know it treated the last comment the same way as the first?"* — before anyone asks it.

### Three tiers of evidence, kept visibly apart

The finished case study carries three kinds of claim, and they are not equally strong. A reader must be able to tell which is which at a glance.

| Tier | Source | Looks like | Never does |
|---|---|---|---|
| **Quantified** | Track A | *"31% of relevant extracted mentions (n=240), from a corpus of 1,800"* | — |
| **Cited** | Track B | *"Baymard found X across 214 participants (2024)"* | Get restated as our own finding |
| **Qualitative** | Part 3 interviews | *"4 of 6 interviewees described checking sizes on another app first"* | Get converted into a percentage |

**The interview tier needs the same discipline as the others.** Five or six interviews cannot support a percentage — "67% of users" from four people out of six is the exact failure `discovery-engine-spec.md` §3 warns against. Report interview findings as counts out of the sample ("4 of 6"), or as patterns, never as shares of a population.

Practical rules for the output page:

- The three tiers never appear in the same table.
- No sentence blends two tiers.
- Every claim carries the marker of its tier — a denominator, a citation, or a sample count.

If a reader can't tell at a glance which tier a claim belongs to, the presentation has failed regardless of how good the analysis was.

### Handoff to Part 3

The interviews are out of scope for this doc — separate method, separate evidence standard, separate plan. What belongs here is the contract between the two.

**The engine hands over a finished set of answers, not a to-do list.** All ten questions are answered before Part 3 begins. Specifically:

- Answers to all ten spec questions, each tagged with which track produced it and how strong it is
- Two named segment × driver cells (spec §3), chosen at stage 11
- One falsifiable hypothesis, in the sentence form given in §5
- The extracted user workarounds, to probe against
- The weakest answers flagged — so interview time goes where the engine is least sure, not where it's already solid

**The interviews then try to break it.** They are allowed — encouraged — to contradict the engine. `discovery-engine-spec.md` §5 says plainly that self-reported reasons aren't real reasons, and Part 3's own brief opens with *"AI-generated insights are only a starting point."* If six interviews confirm every engine finding exactly, the suspicion should fall on the interview questions, not land as reassurance.

---

## 9. Publishing

Spec §4 requires the engine be **publicly testable via a working link, logged out.**

**Approach:** one self-contained page published as an Artifact — ranked table, segment × driver breakdown, denominators visible on the page, sample quotes with source links, the accuracy figure stated, and Track B findings in a clearly separate block.

Charts via the `dataviz` skill; page design via `artifact-design`; both per the existing rules files.

**Rejected alternative — a hosted interactive query app.** Stronger "publicly testable" story on paper. In practice it multiplies the ways this breaks, costs days rather than hours, and the panel will click it twice. Not worth it.

---

## 10. Failure modes and open decisions

### Failure modes, with a planned response

| If this happens | Then |
|---|---|
| Corpus too thin — segment × driver cells have n=3 | Report at driver level only, state plainly that segment cells were too small to stand up. A stated limitation beats a fabricated breakdown. |
| Price swamps everything, 60%+ of mentions | That's a finding, not a failure. Lean on the constraint_flag split (§6) and report the in-bounds portion separately. |
| Relevance filter rejects too much | Eyeball rejected samples, loosen the written rule, re-run. Report both pass rates. |
| An API blocks or rate-limits us | Depends which kind of block — see **Data access rule** below. The original blanket "never scrape" was replaced on 20 Aug 2026, after it turned out to rule out the source that best represents Myntra's actual user base. |
| Codebook drifts mid-classification | The "other" bucket catches it. Over ~10% → redo open coding. |
| Repeat check shows low self-consistency | Shrink the batch size and re-run the affected batches. If it persists, the codebook has ambiguous boundaries — tighten the definitions rather than blaming the model. Report the figure either way. |
| A batch gets classified without a blank context first | Discard that batch's output and re-run it. Don't keep it — one contaminated batch undermines the self-consistency claim for the whole run. |
| A checkpoint review finds the codebook is wrong | Stop the run. Fix the codebook, then re-classify **every** batch from the start — including the ones that looked fine. A run split across two codebook versions has no single rule behind it and no defensible accuracy figure. This is why checkpoints are every 5 batches, not every 20. |
| Track B finds nothing credible on Q1 / Q5 / Q8 | **Serious** — those questions then go unanswered, and the engine has under-delivered against spec §2. Widen the search (academic databases, adjacent categories, non-fashion e-commerce) before accepting it. If it still comes up empty, state "we could not establish this from available research" explicitly — an honest gap, flagged loudly, beats a fabricated answer. |
| Stage 0 shows the confidence ratings in §3 are wrong | Rewrite §3 before writing any code. That's what stage 0 is for. |

### Data access rule — amended 20 Aug 2026

The original rule was *"don't substitute scraping."* It was written before we knew which doors were open, and it applied one test to two situations that aren't alike. Replaced with the line drawn where it actually sits:

| Situation | Rule | Why |
|---|---|---|
| A sanctioned route exists and we qualify | **Use it.** | Official API, published archive, public feed. No argument to have. |
| A sanctioned route exists and refuses us | **Drop the source**, declare the absence. | Evading authentication, an approval process or an active block is the thing that discredits a method section. Reddit's live API sits here — approval required since Nov 2025 — so we use the open Arctic Shift archive instead, never a proxy service. |
| **No sanctioned route exists at all** | **Public unauthenticated endpoints are fair reading**, declared in full in the method. | Google offers third parties no review API. There is no door to knock on and no "no" to evade. Reading a public page's own data endpoint is ordinary web reading, and is routine in published app-review research. |

**What this is not.** Not permission to route around a block with proxies, to authenticate as someone we are not, or to collect anything non-public. Those stay out.

**What it costs.** The method section must state which endpoints were used and that no official alternative existed. That is one paragraph, and a reader who disagrees can see exactly what we did — which is the point.

**Why it was worth changing.** Android is roughly 95% of Indian smartphones. Excluding Google Play doesn't merely shrink the corpus, it restricts it to iOS users — metro, more affluent, English-first — hard-coding the exact skew §7 lists as a limitation. The old rule bought a cleaner sentence at the price of a less representative sample. Wrong trade for this project.

### Open decisions

- **Corpus size target** and date range
- **Exact search queries** per source
- **How many behavioural segments** — likely 4–6, but that emerges from open coding rather than being set now
- **Which two segment × driver cells** go forward into interviews (spec §3 requires exactly two)
- **The business metric's exact wording** — still unconfirmed, see `context.md` §8
