# Implementation Plan — AI Discovery Engine

Build order. Turns `docs/architecture.md` (what we're building and why) into a sequence of phases with entry conditions, outputs and go/no-go gates.

Reads alongside: `docs/context.md` (why the project exists), `docs/discovery-engine-spec.md` (what "done" means), `docs/architecture.md` (the design decisions this plan executes).

**Nothing here re-decides anything.** If this plan and the architecture doc disagree, the architecture doc wins and this file is out of date.

---

## How to read this

Every phase has the same five parts:

| Part | Means |
|---|---|
| **Goal** | The one thing this phase exists to produce |
| **Entry** | What must already be true before starting — don't start without it |
| **Steps** | The work, in order |
| **Outputs** | Files on disk when the phase is done |
| **Gate** | A stop-and-check. Pass it or fix the phase — never carry a failed gate forward |

Time estimates are `[assumed]` throughout — my expectation, not measured. They exist to show relative weight, not to be a schedule.

---

## Phase map

| # | Phase | Covers | Blocks | Effort `[assumed]` |
|---|---|---|---|---|
| 0 | Probe | Arch stage 0 | Everything | 2–3 hrs |
| 1 | Collect & clean | Arch stages 1–2 | Phases 2–5 | 1–2 days |
| 2 | Filter & extract | Arch stages 3–4 | Phases 3–5 | 1 day |
| 3 | Codebook & sealed labels | Arch stages 5–6 + decision 4 | Phase 4 | 1 day |
| 4 | Classify & segment | Arch stages 7–8 | Phase 5 | 1–2 days |
| 5 | Validate & aggregate | Arch stages 9–10 | Phases 6, 7 | half day |
| B | Desk research (parallel) | Arch §7 | Phase 7 | 1–2 days, spread |
| 6 | Hypothesis & handoff | Arch stage 11 + §8 | Phase 7 | half day |
| 7 | Publish | Arch §9 | — | 1 day |

**Phase B runs alongside 1–5, not after them.** It shares no files and no dependencies with Track A, and holding it to the end is the most likely way to run out of time on the three questions (Q1, Q5, Q8) that **only** it answers — and the three more (Q2, Q4, Q9) it co-answers. Six of the ten, per architecture §3.

---

## Phase 0 — Probe

**Goal:** find out whether the corpus this whole plan assumes actually exists.

**Entry:** nothing. This is the first thing that happens.

**Steps**

1. By hand, in a browser, collect 50–100 items across all four Track A sources — Reddit, Google Play reviews, Apple App Store reviews, YouTube comments.
2. Read them properly. Not skim.
3. For each of Q2, Q3, Q6, Q7, Q10, note whether the data actually speaks to it — with an example if it does.
4. Note roughly what share of items are about post-desire hesitation at all, versus delivery complaints, app bugs, general ranting. This is the first read on the Phase 2 pass rate.
5. **Measure the outcome-stated rate.** For each item that *is* about post-desire hesitation, mark whether it says what happened next — `delayed` / `diverted` / `dropped` — or leaves it unsaid. This is the feasibility test for severity (spec §3); it is cheap here and expensive to discover at Phase 5.
6. Write it up honestly, including what *isn't* there.

**Outputs:** `research/probe-notes.md`

**Gate**

- Do the confidence ratings in architecture §3 survive contact with real text? If not, **rewrite architecture §3 before writing any code** — that is what this phase is for.
- Is the post-desire hesitation share high enough that a corpus of a few thousand items yields hundreds of relevant ones? If it looks like single-digit percentages, the corpus target in Phase 1 has to go up, or a source has to change.
- **Is the outcome-stated rate above ~30%?** If not, severity is not viable — drop it, rank on volume alone, state it as a limitation, and tell C2 in `open-decisions.md` that its severity input is gone. Deciding this here costs an afternoon; deciding it at Phase 5 costs the run.

**Do not skip to Phase 1.** Writing collection code against an imagined corpus is the most expensive mistake available here.

---

## Phase 1 — Collect & clean

**Goal:** a single deduplicated corpus file with every item traceable to its URL.

**Entry:** Phase 0 gate passed. Open decisions closed: corpus size target, date range, exact search queries per source (architecture §10).

**Steps**

1. Close the open decisions above and record them in `data/collection-notes.md` — search terms verbatim, date range, per-source target. These get quoted in the deck's method section.
2. Write one small collection script per source, against each platform's official API (the sanctioned way to request a lot of data at once, instead of scraping pages).
3. Run each. Write raw output straight to `data/raw/<source>-<date>.csv` and never touch those files again.
4. Dedupe (same text, same author, cross-posts), normalise text, hash author IDs.
5. Report per-source counts, date coverage and how many rows deduping removed.

**Outputs:** `data/raw/*.csv`, `data/clean/corpus.csv`, `data/collection-notes.md`

**Gate**

- Every row has a working `source_url`. Traceability is a spec §3 requirement and it is only cheap to fix here.
- Per-source counts recorded — the deck needs to state the mix, and a corpus that turns out to be 90% one source is a limitation to declare, not to hide.
- If a source blocked or rate-limited us: drop it, note it in the limitations, **do not substitute scraping** (architecture §10).

---

## Phase 2 — Filter & extract

**Goal:** one row per distinct blocker, ready to be coded.

**Entry:** `data/clean/corpus.csv` exists and passed the Phase 1 gate.

**Steps**

1. **Write the relevance rule in plain language first**, in `analysis/relevance-rule.md`, before running anything. It defines what counts as post-desire, pre-purchase hesitation and what doesn't.
2. **Choose the model, on evidence.** Run a blind bake-off on ~200 items — same rule, two models, hand-read every pass. Judge on whether the reasons are item-specific, not on which model passed more items: a higher pass rate is usually false positives. Record it in `open-decisions.md` C0 and never change models mid-run.
3. **Run the topic screen across the whole corpus.** A local keyword pass (`scripts/filter_reddit.py`) that keeps items naming a retailer or the act of shopping online, and drops the rest. It costs nothing and it names the *domain*, never a blocker — screening on "size chart" or "fabric quality" would hand back the search list as a finding (architecture decision 2). Output `data/clean/screened.csv` and record the survival rate.
4. **Split the screened items into ~50-row batches** under `data/clean/filter-batches/` (`scripts/make_batches.py`).
5. Run the filter, one batch per subagent, blank context each time (same protocol as Phase 4). **Judge every item against both rules in the same pass** — a `strict` column and an `inclusive` column on every row. Merge to `data/clean/relevant.csv`.
6. Report **both** pass rates and both absolute counts.
7. **Now** choose strict or inclusive — on the real counts, not on the bake-off's projection. See the gate below.
8. Eyeball ~30 rejected items to confirm nothing important is being thrown away.
9. Extract mentions — one row per distinct blocker, so a comment carrying three complaints produces three rows (architecture decision 1).
10. Apply the per-author mention cap. Record the author count alongside the mention count.

**Outputs:** `analysis/relevance-rule.md`, `analysis/bakeoff/review.md`, `data/clean/screened.csv`, `data/clean/filter-batches/*.csv`, `data/clean/relevant.csv`, `analysis/mentions.csv`

**Gate — the highest-stakes gate in the plan.** The filter sets the denominator for every number downstream.

- Too loose → percentages diluted with irrelevant chatter, every driver looks smaller than it is.
- Too tight → we hand-picked the answer, and the "finding" is the filter reflected back.
- The rejected-sample eyeball is the check. If it's throwing away real hesitation, loosen the written rule and re-run — and report **both** pass rates.
- **The strict-vs-inclusive choice is made here, after the pass, never before it.** Judging both rules in one pass costs nothing extra and replaces a projection built on single-digit observations with a measured count. Whichever rule is chosen, the other's count is published alongside it — the ~2.5× gap between them is a property of the data and hiding it would misrepresent how much the answer depends on where the line was drawn.
- **A published number needs a real denominator.** If the chosen rule yields too few mentions to support the segment × driver breakdown, that is a Phase 5 limitation to state — not a reason to quietly loosen the rule after seeing the counts. Loosening is legitimate only on the rejected-sample evidence (real hesitation being thrown away), never on the volume being disappointing.

---

## Phase 3 — Codebook & sealed labels

**Goal:** a frozen codebook, a frozen classification procedure, and a sealed hand-labelled validation set.

**Entry:** `analysis/mentions.csv` exists and passed the Phase 2 gate.

**Steps**

1. Draw a **stratified** sample of ~150 mentions — proportional across every source and across the whole date range, not the first 150 rows.
2. Open-code it: let the driver list emerge from what's actually in the text. Do not hand a guessed list to the model and ask it to sort text into it (spec §1 — drivers "derived from the data rather than assumed").
3. Human review of the draft list, then freeze it as `analysis/codebook.md`. Every entry: definition, what counts, **what doesn't count** with where it belongs instead, two real examples, constraint flag, and **one worked severity example per level** — what Delayed, Diverted and Dropped each look like for this specific driver.
   - The severity ladder itself is fixed in spec §3 and is not open for redefinition during coding. What the codebook adds is how it lands on each driver.
   - The `not_stated` rule gets restated verbatim in every entry: no outcome in the text means no severity. Inferring one from tone is the failure this bucket exists to prevent.
4. Write `analysis/classify-prompt.md` — the procedure. Which files to read, exact output columns, how to record confidence, when to use "other", what to do with an ambiguous mention. Keep it separate from the codebook; they do different jobs.
5. **Hand-label ~100 mentions against the frozen codebook, before seeing any model output** — driver *and* severity on every one. Seal the file. Labelling after seeing the AI's answer is agreement, not validation.
6. Pick ~30 mentions for the repeat check and note their IDs.
7. Split mentions into ~50-row batches under `data/clean/batches/`. Scatter the 100 sealed mentions across every batch, unmarked, 3–4 per batch.

**Outputs:** `analysis/codebook-draft.md`, `analysis/codebook.md`, `analysis/classify-prompt.md`, `analysis/validation-set.csv` (sealed), `data/clean/batches/*.csv`

**Gate**

- Boundary test: pick the two most confusable drivers, pull five mentions of each. **If you can't tell them apart, neither can the model** — tighten the definitions now, not at checkpoint 1.
- Every codebook entry has a populated "doesn't count" section. Vague boundaries are the single biggest cause of low self-consistency.
- The validation labels are sealed before Phase 4 starts. Once Phase 4 output is visible, they can't be created honestly any more.

---

## Phase 4 — Classify & segment

**Goal:** every mention assigned a driver, a severity and a behavioural segment, by a model with no memory of previous batches.

**Entry:** codebook and classify-prompt frozen; validation set sealed and scattered; batches written.

**Steps** — per batch, identically:

1. Start blank — spawn a subagent (a separate Claude instance with no memory of earlier batches).
2. Single instruction: `Follow analysis/classify-prompt.md for data/clean/batches/batch-NN.csv`
3. The subagent reads the prompt file, the codebook and the batch; writes `analysis/coded/batch-NN.csv`; reports its "other" bucket count **and its `not_stated` severity rate**. Driver and severity are assigned in the same read — splitting them into two passes doubles the cost and loses the context that makes the outcome legible.
4. Segment-tag in the same pass or a second batched pass, writing `analysis/coded-segmented.csv` on merge.
5. Near the end of the run, slip the ~30 repeat-check mentions back in, unmarked.
6. **Every fifth batch: stop.** Human checkpoint before continuing.

**The checkpoint** (~20 minutes, seven checks, cheapest first):

| # | Check | Problem if | Points at |
|---|---|---|---|
| 1 | Spot-check 10 random rows | 4+ disagreements | Overlapping boundaries |
| 2 | "Other" bucket rate | Over ~10% | Missing or too-narrow driver |
| 3 | Distribution shape | One driver holds 50–70% | Driver defined too broadly |
| 4 | Empty drivers | Near-zero across 250 items | Phantom driver from the coding sample |
| 5 | Boundary test | You can't separate the two most-confusable drivers | Neither can the model |
| 6 | Confidence flags | Low confidence clustering on one driver | That definition is fuzzy |
| 7 | `not_stated` rate | Far below the Phase 0 figure | The model is inferring outcomes from tone instead of reading them |

**Gate**

- **A codebook fix means re-running every batch from the start, including the ones that looked fine.** A run split across two codebook versions has no single rule behind it and no defensible accuracy figure. This is why checkpoints are every 5 batches.
- Any batch classified without a blank context first is discarded and re-run. One contaminated batch undermines the self-consistency claim for the whole run.
- **Expect one codebook revision after checkpoint 1.** That's the normal shape of this work — the codebook is written from ~150 mentions and applied to ~1,500, and everything that goes wrong lives in that gap.

**Outputs:** `analysis/coded/batch-NN.csv` (all batches), `analysis/coded.csv`, `analysis/coded-segmented.csv`

---

## Phase 5 — Validate & aggregate

**Goal:** two published numbers and the ranked table.

**Entry:** Phase 4 complete under a single codebook version.

**Steps**

1. Unseal the validation labels. Compare against the engine's classifications. **Driver accuracy** = of ~100 hand-labelled mentions, how many the engine matched on driver. **Severity accuracy** = how many it matched on severity. Report the two separately and never average them.
2. Compare the two passes over the ~30 repeat mentions. **Self-consistency** = how often the engine agreed with itself at different points in the run.
3. Write both up in `analysis/validation.md`, plainly, whatever they say.
4. Aggregate: counts and shares per driver, then segment × driver. Every row carries example `mention_id`s alongside its count — an aggregate that loses its source IDs breaks traceability at the last step.
5. **Aggregate severity as a distribution per driver**, not an average — *"size uncertainty: 12% Delayed / 31% Diverted / 57% Dropped."* An average across an ordinal scale invents a precision the data doesn't have.
   - **Do not compute a combined score.** No `volume × severity`, no weighted index. The comparison is the three columns side by side (spec §3). This was decided and closed in `open-decisions.md` C2 — if it resurfaces, the answer is already no.
   - Rank by volume. Keep out-of-bounds drivers in the table, struck through.
   - Where two drivers are too close on volume to separate, mark them **comparable** rather than ordering them.
6. Format every driver share as *"X% of relevant extracted mentions (n=…), from a corpus of …"*. Never "X% of users."
7. **Format every severity share on its own denominator** — *"of N mentions that stated an outcome (from M relevant mentions)…"* — and state the `not_stated` count next to it, openly. Severity shares never use the full relevant-mention count as their base.

**Outputs:** `analysis/validation.md`, `analysis/ranked-table.csv`, `analysis/severity-distribution.csv`

**Gate**

- All three figures published even if mediocre — driver accuracy, severity accuracy, self-consistency. Spec §3 is explicit: a stated 71% beats an unstated 95%. A low driver-accuracy figure is diagnostic — it usually means two drivers overlap.
- Severity accuracy well below driver accuracy → report it, and check whether the gap is concentrated in `not_stated` calls. If the engine is guessing outcomes the text never gave, say so and consider reporting severity only at driver level.
- Low self-consistency → shrink batch size and re-run the affected batches; if it persists, tighten the codebook definitions rather than blaming the model. Report the figure either way.
- Segment cells at n=3 → report at driver level only and state plainly that segment cells were too small. A stated limitation beats a fabricated breakdown.
- Ranked table has exactly three columns plus traceability IDs. If a combined score has appeared, delete it — C2 is closed.
- Price at 60%+ of mentions is a **finding**, not a failure — lean on the `constraint_flag` split and report the in-bounds portion separately.

---

## Phase B — Desk research (runs parallel to 1–5)

**Goal:** proper, cited answers to six of the ten spec questions — three of which nothing else in the project answers.

**Which questions, and how much of each** — from architecture §3, which is authoritative if this table and that one ever drift:

| Question | Track | What Phase B owes |
|---|---|---|
| **Q1** — why users add to wishlist | **B alone** | The whole answer. Nobody narrates this in raw talk. |
| **Q5** — how users compare shortlisted products | **B alone** | The whole answer. Rarely described out loud. |
| **Q8** — wishlist as intent vs. bookmarking | **B primary** (+ A signals) | The primary answer. A spec heavyweight. |
| **Q2** — what prevents wishlisted products being bought | A + B | The wishlist-specific half. Track A has the blockers but can't reach the saved-item stage — "wishlist" is 0.38% of probe items. |
| **Q4** — what causes postponement | A + B | Everything past "waiting for the sale," which Track A sees clearly. |
| **Q9** — how behaviours differ across segments | A + B | Published segmentation, alongside our behavioural segments. |

**Entry:** Phase 0 done. Does not wait on Track A.

**Steps**

1. **Write the search plan first** — `research/track-b-plan.md`: which questions, which sources, which search terms, which databases. Architecture §3 raises the bar here deliberately: desk research is the sole answer to three of the spec's ten questions and part of the answer to three more, so it needs a plan, not opportunistic reading.
2. Search and read. Qualifies: published UX or e-commerce research with a stated method and sample size, named-organisation industry reports, academic work, substantial identifiable first-person accounts. Does not qualify: undated listicles, vendor marketing dressed as research, blogs citing untraceable statistics.
3. Record every finding with: claim, source + URL, **their** sample size and method, date, transfer note (how far it plausibly applies to Indian fashion e-commerce — including "unclear"), and which question it answers.

**Outputs:** `research/track-b-plan.md`, `research/track-b-findings.md`

**Gate**

- **The hard rule:** no Track B finding contributes a number to the ranked table. Their statistic stays theirs, with their n attached. The moment a cited figure gets averaged into our counts, no number in the deck has a defensible denominator.
- Nothing credible found on Q1 / Q5 / Q8 → **serious.** Widen the search (academic databases, adjacent categories, non-fashion e-commerce) before accepting it. If still empty, state *"we could not establish this from available research"* explicitly and loudly. An honest gap beats a fabricated answer.

---

## Phase 6 — Hypothesis & handoff

**Goal:** something Part 3 can try to disprove.

**Entry:** ranked table and validation figures exist; Track B findings recorded.

**Steps**

1. Assemble answers to all ten spec questions, each tagged with the track that produced it and how strong it is.
2. Pick the **two** segment × driver cells that go into interviews (spec §3 requires exactly two).
3. Write one falsifiable sentence: *"We believe [segment] abandons wishlisted items primarily because of [driver], and interviews will show X rather than Y."*
4. Pull the extracted user workarounds into a list to probe against (Part 4 asks for these directly).
5. Flag the weakest answers, so interview time goes where the engine is least sure.

**Outputs:** `analysis/hypothesis.md`, `analysis/handoff-to-part-3.md`

**Gate**

- **If the interviews can't come back with a "no," it isn't a hypothesis.** A theme to explore fails spec §4.
- Check spec §4's second condition: does the output tell you at least one thing you didn't believe on day one? If every finding matches the day-one assumptions, suspect the codebook was prompted into agreement.
- The engine hands over finished answers, not a to-do list. Interviews validate; they don't rescue.

---

## Phase 7 — Publish

**Goal:** a working link, testable logged out.

**Entry:** Phase 6 complete.

**Steps**

1. Build one self-contained page — **Package 2 (Auditable)**, per `open-decisions.md` D1. Five sections:
   1. **Pipeline diagram** — 11 stages, each linking to the artefact it produced. Doubles as the deck's "how it works" slide.
   2. **Findings** — ranked table (volume · outcome split · constraint flag), segment × driver breakdown, denominators on the page, all three measured figures stated, Track B findings in a clearly separate block.
   3. **Audit trail** — click a driver, get every mention behind it with source link, severity and confidence; filterable by source, segment, severity.
   4. **Blind-label game** — 20 held-out mentions; reviewer picks a driver, then sees the engine's answer and the human label side by side.
   5. **Method files** — relevance rule, codebook, classify prompt, validation write-up, collection notes, published in full.
   - The influence argument is carried by the three columns **shown together**. A slide or panel that drops the outcome split reduces the whole thing to a complaint count and fails the brief's bar — so the three never get separated for layout reasons.
   - No live classifier and no RAG. Package 3 is a later upgrade; D1a records why retrieval is not needed even then.
   - **Reserve 20 mentions before Phase 4 starts** for the blind-label game — they need the engine's answer *and* a human label, so they must come out of the sealed validation set rather than be picked afterwards.
2. Charts via the `dataviz` skill; page design via `artifact-design`.
3. Publish as an Artifact. Open the link logged out, in a fresh browser, and confirm it works.

**Outputs:** the public link, recorded in `docs/context.md`

**Gate — the three-tier rule.** The page carries three strengths of claim and a reader must tell them apart at a glance:

| Tier | Source | Looks like |
|---|---|---|
| Quantified | Track A | *"31% of relevant extracted mentions (n=240), from a corpus of 1,800"* |
| Cited | Track B | *"Baymard found X across 214 participants (2024)"* |
| Qualitative | Part 3 interviews | *"4 of 6 interviewees described checking sizes on another app first"* |

- The three tiers never share a table. No sentence blends two tiers. Every claim carries its marker — a denominator, a citation, or a sample count.
- Interview findings are reported as counts out of the sample, never as percentages. "67% of users" from four people out of six is the exact failure spec §3 warns against.

---

## Decisions that must be closed, and when

| Decision | Close by | Consequence of leaving it open |
|---|---|---|
| Corpus size target, date range | Start of Phase 1 | Collection code has no stopping condition |
| Exact search queries per source | Start of Phase 1 | The deck can't state its own method |
| Which model runs the filter and the classifier | Phase 2, step 2 | A run split across two models has no single rule behind it and no defensible accuracy figure — same failure as a mid-run codebook change. Locked as C0. |
| Strict or inclusive relevance rule | Phase 2, **after** the pass — not before | Deciding early means committing the project's size on a projection. Both columns are recorded in one pass, so the choice costs nothing to defer and everything to guess. |
| Number of behavioural segments (likely 4–6) | End of Phase 3 | Emerges from open coding — can't be set earlier |
| Which two segment × driver cells | Phase 6 | Part 3 has nothing to test |
| The business metric's exact wording | Before Phase 7 | The deck's headline claim has nothing to attach to. See `context.md` §8 — still unconfirmed against the original brief |

---

## What would make this plan fail

Ranked by how likely and how expensive:

1. **Skipping Phase 0.** Every estimate and confidence rating in this plan is a guess about text nobody has read.
2. **Discovering a codebook problem at batch 30 instead of batch 5.** The checkpoint cadence exists solely to cap this, and the whole run gets re-classified either way.
3. **Labelling the validation set after seeing model output.** Unrecoverable — the accuracy figure becomes unpublishable and there's no second chance at a blind label.
4. **Leaving Track B to the end.** Three of the ten questions go unanswered outright and three more are answered by half. It shows.
5. **A Track B number leaking into the ranked table.** One blended sentence and every denominator in the deck becomes indefensible.
