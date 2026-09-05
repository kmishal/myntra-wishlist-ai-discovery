# Myntra — Wishlist AI Discovery Engine

A NextLeap Product Management graduation project. Case study on **Myntra**, India's largest fashion e-commerce platform.

> **Start here:** [`ROADMAP.md`](ROADMAP.md) is the execution order — every step from here to submission, in sequence. [`docs/research-programme.md`](docs/research-programme.md) says what this project is: a research programme with four instruments, of which the AI discovery engine is one.

---

## The problem

People add fashion products to their Myntra wishlist — and then never buy them.

That's a specific, narrow failure, and the narrowness is the point. The wishlist add is *proof that desire already exists*. The user found the product, liked it enough to save it, and still stopped. So the question isn't "why didn't they want it" — it's:

> **After a user has found something they like, what are they still unsure about?**

Everything in this repo is aimed at that one gap in the funnel:

| Funnel stage | In scope? |
|---|---|
| User doesn't discover the product | No |
| User discovers it but doesn't want it | No |
| **User wants it, saved it, and still doesn't buy** | **Yes — this is the whole project** |
| User buys and returns it | Not directly |

### Why it's hard to answer honestly

- **No internal data.** There is no access to Myntra's wishlist telemetry (the behavioural record of what users clicked and saved). Everything has to be inferred from public conversation.
- **The obvious answer is probably the wrong one.** "It was too expensive" is the socially easy thing to say. Fit anxiety is the embarrassing thing. Self-reported reasons and real reasons are not the same.
- **The easy solution is off the table.** Discounts, coupons and cashback are excluded by the brief as solutions. So price ranking high isn't an answer — it's a problem that has to be split into "can't act on this" and "can reduce the user's uncertainty about whether it's worth the money."
- **Summarising reviews isn't enough.** The brief explicitly rules out stopping at summarisation or sentiment analysis. The output has to **identify, quantify and compare** opportunity areas.

---

## How this repo solves it

An **AI discovery engine** — a repeatable pipeline that turns thousands of public comments about Myntra into a *ranked, quantified table* of what stops a wishlisted item from being bought, broken down by user segment, with every number traceable back to the comment that produced it.

### Two research tracks, deliberately kept apart

People post about what annoyed them. They don't post about why they saved something to a wishlist. Pointing one pipeline at every question would produce confident-looking answers where the data actually says nothing — so the work splits in two:

| | **Track A — Systematic** | **Track B — Desk research** |
|---|---|---|
| **What it is** | Bulk collection through official APIs (the sanctioned way to request a lot of data at once, rather than scraping web pages) | Targeted reading of published studies and industry research |
| **Sources** | Reddit, Google Play reviews, Apple App Store reviews, YouTube comments | UX research bodies, e-commerce reports, individual threads |
| **Produces** | The ranked driver table — real counts, real shares | Named findings, each with its citation |
| **Evidence rule** | We compute the denominator and state it | We cite *their* sample size — and never merge it with ours |

**The hard rule between them:** a Track B finding never contributes a number to the ranked table. The moment a borrowed industry statistic gets averaged into our own counts, no figure in the deck has a defensible denominator any more. The cost is that the final output carries two visibly different strengths of claim instead of one tidy table — accepted, because a reader who can see which claims are ours will trust the ones that are.

### The pipeline, in plain terms

1. **Probe by hand first.** 50–100 items read manually before a line of code is written, to find out whether the data actually contains what this plan assumes. Writing collection code against an imagined corpus is the most expensive mistake available here.
2. **Collect and clean** the public conversation.
3. **Filter for relevance** — keep only post-desire, pre-purchase hesitation. This step sets the denominator for every percentage downstream, so its rule is written down in plain language *before* it runs, and its pass rate gets published.
4. **Extract mentions, not posts.** One comment saying *"it's overpriced, I never know my size there, and returns take forever"* is three blockers, not one.
5. **Let the categories emerge.** A sample is read openly and the list of drivers comes out of what's actually there — rather than handing the AI a list of guesses and asking it to sort text into them, which would only ever find what it was told to look for.
6. **Classify everything** against that frozen codebook, in small batches, each run by a fresh AI instance with no memory of the last one — so the rule applied to comment 900 is the same rule applied to comment 40.
7. **Validate against hand labels** made *before* any AI output was seen.
8. **Aggregate** into the ranked segment × driver table.
9. **Frame one falsifiable hypothesis** to carry into user interviews.

### What makes the output credible

This is the part the project is actually betting on.

- **Every percentage states its denominator.** Format: *"X% of relevant extracted mentions (n=…), from a corpus of …"* — never "X% of users," because the data cannot support that claim.
- **Every claim traces to a source row with a URL.** Raw data is never overwritten; each stage writes a new file, so any number in the final deck can be walked backwards to the specific comments behind it.
- **Accuracy is published, not hidden.** The engine's classifications get checked against ~100 mentions labelled by hand and sealed beforehand. A stated 71% agreement beats an unstated 95%.
- **Self-consistency is measured too.** ~30 mentions are classified twice at different points in the run to answer the obvious follow-up — *how do you know it treated the last comment the same way as the first?* — before anyone asks it.
- **Segments are behavioural, not demographic.** You cannot read a Reddit poster's age or income. You can read *"chronically size-unsure"* or *"cross-checks elsewhere before buying"* — and a product fix targets a behaviour anyway, not an age bracket.
- **Limitations are stated up front**, not buried: public conversation over-represents complaints; silent abandoners are invisible; forums skew differently from Myntra's real user base; and this is talk, not observed behaviour.

### Definition of done

The engine has worked if it hands the interview phase **a specific hypothesis to falsify** — not a theme to explore — tells us **at least one thing we did not believe on day one**, survives the question *"what's the denominator?"*, and is publicly testable through a working link with no login.

---

## What's in this repo

| Path | What it is |
|---|---|
| [`docs/context.md`](docs/context.md) | **Start here.** What the project is, what's decided, what's still open |
| [`docs/problem-brief.md`](docs/problem-brief.md) | **The chosen problem, self-contained.** Hand this to a fresh session, worktree or model and it needs nothing else — statement, job, segment, root cause, the metric branch, all three evidence tiers with their bases, scope, the four constraints, what is assumed rather than proven, and the rules for writing about it |
| [`docs/discovery-engine-spec.md`](docs/discovery-engine-spec.md) | The outcome spec — what must be true when the engine is done |
| [`docs/architecture.md`](docs/architecture.md) | The build doc — tracks, pipeline stages, data model, failure modes |
| [`docs/assignment_brief.md`](docs/assignment_brief.md) | The original fellowship brief — all 7 parts, 3 deliverables, compliance checklist |
| [`docs/implementation.md`](docs/implementation.md) | The build order — 8 phases, entry conditions, outputs, go/no-go gates |
| [`docs/open-decisions.md`](docs/open-decisions.md) | **Every open question, gap and doubt** — what needs a yes before the engine runs |
| [`docs/glossary.md`](docs/glossary.md) | Plain-English definitions of every technical term used |
| [`docs/sheets-setup.md`](docs/sheets-setup.md) | How to connect the survey-responses Google Sheet — one-time, ~10 minutes, service account, with the errors and their fixes |
| [`AGENTS.md`](AGENTS.md) | **Codex starts here.** Working rules, project context and method safeguards |
| [`CLAUDE.md`](CLAUDE.md) | **Claude Code starts here.** Parallel working rules for the same project |
| [`research/probe-notes.md`](research/probe-notes.md) | Phase 0 — what 60 hand-read items actually said, and what it changed |
| [`data/collection-notes.md`](data/collection-notes.md) | Phase 1 — how the corpus was collected and cleaned, verbatim method |
| [`analysis/relevance-rule.md`](analysis/relevance-rule.md) | Phase 2 — what counts as a relevant item, written before anything ran |
| [`analysis/bakeoff/review.md`](analysis/bakeoff/review.md) | Phase 2 — the model bake-off that chose Sonnet 5 over Haiku 4.5 |
| [`analysis/bakeoff/codex-terra-test/review.md`](analysis/bakeoff/codex-terra-test/review.md) | Internal workflow-portability review — Sonnet 5 vs. Terra medium on 100 selected rows |
| [`analysis/rule-gaps.md`](analysis/rule-gaps.md) | Phase 2 — eight ways the relevance rule rejects the phenomenon, with evidence |
| [`docs/blog/same-rules-same-rows-different-judgment.md`](docs/blog/same-rules-same-rows-different-judgment.md) | Public, anonymized case study — why equal model totals did not mean equal evidence |
| [`docs/blog/same-rules-same-rows-linkedin.md`](docs/blog/same-rules-same-rows-linkedin.md) | LinkedIn adaptation of the model-comparison case study |
| [`research/track-b-findings.md`](research/track-b-findings.md) | Phase B — desk-research findings, each with its own sample size |
| [`research/track-b-plan.md`](research/track-b-plan.md) | Phase B — the desk-research search plan, written before searching |
| [`research/survey/form-spec.md`](research/survey/form-spec.md) | Part 3 — the Google Form spec: every question, its type, and what the form cannot test |
| [`research/interview-guide.md`](research/interview-guide.md) | Part 3 — the interview guide the form was derived from. Superseded on time, kept for if time opens up |
| `.claude/agents/` | Approved Claude Sonnet 5 agents that produce the project evidence |
| `.codex/agents/` | Codex counterparts for inspection, dry runs and workflow checks; evidence use stays gated |
| `scripts/topic_terms.py` | The screen vocabulary, in one place — domain words only, never blocker words |
| `scripts/screen_corpus.py` | Runs the topic screen across the corpus → `data/clean/screened.csv` |
| `scripts/sync_publish.py` | Checks whether the published page's embedded method files have drifted from the repo, and re-copies them (`--write`) |
| `scripts/make_batches.py` | Splits screened items into blind ~50-row batches, one per subagent |
| `data/clean/dropped-boilerplate.csv` | Every bot/moderator row removed from the denominator — kept for audit |
| [`analysis/ranked-table.csv`](analysis/ranked-table.csv) | Phase 5 — the ranked driver table, with fashion-only columns |
| [`analysis/validation.md`](analysis/validation.md) | Phase 5 — what was measured, and why 94% is not an accuracy figure |
| [`analysis/workaround-themes.md`](analysis/workaround-themes.md) | Phase 5 — the eight things shoppers already do instead |
| [`analysis/hypothesis.md`](analysis/hypothesis.md) | **Phase 6 — all ten spec questions answered, and four rival explanations** |
| [`analysis/handoff-to-part-3.md`](analysis/handoff-to-part-3.md) | Phase 6 — what the interviews must try to disprove |
| [`docs/publish/saved-not-bought-v2.html`](docs/publish/saved-not-bought-v2.html) | **Phase 7 — the current published results page.** Adds the ten-questions section. Republish this path to update the live link |
| [`docs/publish/saved-not-bought.html`](docs/publish/saved-not-bought.html) | Phase 7 — **v1, frozen as the reference version.** Never republish or re-sync this one; it deliberately holds the older text |
| [`prototype/fit-watch/`](prototype/fit-watch/) | **Part 5 — the MVP, built and deployed.** **WhatsApp Fit Watch** first shows verified evidence for the size being considered, then lets the shopper request one WhatsApp alert if meaningful new evidence for that exact product-size pair arrives within 30 days. Four docs record the context, architecture, build order and edge cases. **Built 5 Sep 2026.** `prototype/fit-watch/app/` is the source; `prototype/fit-watch/dist/index.html` is the single-file bundle. Eleven screens, real trigger logic (**47 of 47 assertions pass**), a demo strip for non-trigger and suppression cases, and an event log. Product data, verification flags and delivery are explicitly mocked. **Live and checked logged out:** <https://myntra-wishlist-q4em.vercel.app/> |

---

## Status

**Part 2 — the metric decomposition — is done, and it is user-level.** `synthesis/metric-decomposition.md` breaks *"% of users who buy at least one saved item within 30 days"* into six conditional user rates — intent presence, return, viable candidate, doubt resolution, chosen here, checkout — and tags all 14 engine drivers onto them. **148 of 191 fashion mentions land on doubt resolution (77.5%); checkout carries none.** Two assignments are flagged as contested and only Stage 3 can settle them: returns (28) and fulfilment (24) sit at doubt resolution but may belong at *chosen here* if the platform-trust explanation holds. Three of the six terms cannot be measured at all today, which is itself a finding for the success-metrics work. `ROADMAP.md` is the execution order from here.

**Stage 2 — the selection rule — is written, and it was written before the survey was read.** `synthesis/problem-selection.md` sets two pass/fail gates (post-desire · movable without money), five criteria in a stated priority order (leverage on the user-level metric · triangulation across the four instruments · actionability by a product change · solution-space crowding · segment reachability), and what would count as a candidate *losing* on each. Twelve of the fourteen drivers survive the gates. Scoring is deliberately left empty until Stage 4, after the responses are coded.

**Stage 3 — the survey — is coded.** `research/survey/findings.md`. The count was wrong everywhere and is now fixed: the sheet holds **20 submissions**, of which **19 qualify** and **17 are savers** with a free-text story — not the "14 usable" that older docs carried. Three results the rest of the project has to absorb. **(1) Unprompted, it is a money answer; ranked, it is a fit answer.** 9 of 17 savers gave a price reason in the open box, where Track A puts price at 3.1% of 191 fashion mentions; shown a checklist, only 2 of 19 picked a money reason as the one that mattered most, against 8 of 19 for fit and appearance-on-me. The form was ordered to make exactly that gap visible, and the gap is the finding. **(2) A blocker neither instrument had a code for.** 5 of 17 savers lost the item to a better option found elsewhere, and 8 of 17 bought it somewhere else — that is the *chosen here* branch, which the engine put at 12 of 191 mentions. **(3) Occasion was under-counted by the engine** — 3 of 17 savers named seasonal or event timing unprompted, against 1 mention in 191, because a correctly-timed wait produces no complaint for a complaint corpus to find. On the four rival explanations: H2 (no shared hierarchy) is supported, H1 and H3 come back split, H4 is untestable by a form and is left where the engine left it.

**Stage 4 — the problem is chosen.** `synthesis/problem-selection.md` §7 scores all fourteen candidates against the rule that was written *before* the survey was read — the twelve surviving drivers, plus the two blockers the unprompted free text raised that the codebook had no code for. **The chosen problem: the shopper wants the item, but the listing cannot tell them how it will fit or how it will look on a body like theirs — so they save it instead of buying, and either assemble that evidence themselves, off the platform, or the save just sits there.** It wins on leverage (8 of 19 qualifying respondents named fit or appearance-on-me as the blocker that mattered most, more than double the next answer; three of its fixes are fast enough to land inside the 30-day window) and decisively on buildability. The closest rival — the saved item lost to a better option found elsewhere, where 8 of 17 savers bought it somewhere else — loses because its most common escape route is a physical changing room: the slowest fix in the tree, and partly a symptom of the same fit doubt. Return safety net and fulfilment track record lose on leverage rather than volume: the survey moves returns from blocker to *decision aid* (10 of 19 read the policy before deciding to buy), and no instrument can tie fulfilment to a specific lost sale. Every runner-up carries a written reason it lost, and nothing here claims one of the four tied drivers is bigger than another. **The problem section presents three problems and then narrows to one** (decision F1 in `docs/open-decisions.md`; the table is `synthesis/problem-selection.md` §7.6a): *will it fit and look right on me* — the one being built · *is this worth the money* — carried as a secondary benefit of the same fix, because a photograph of worn cloth is evidence about cloth · *can I risk it here, or should I check elsewhere* — carried as two constraints, resolve the doubt inside one session and do not weaken the return safety net. Three problems are shown; one is built. **The choice was then cross-checked with RICE** (`synthesis/problem-selection.md` §7A) — the scoring model that ranks work by Reach × Impact × Confidence ÷ Effort. It was run *after* the decision, not instead of it, with every threshold declared in advance and labelled `[assumed]`, and it does not move the answer: fit and appearance-on-me leads on all four factors at once, so no set of weights reverses it. The one disagreement is printed rather than smoothed — RICE puts the availability gap a fraction above *is this worth the money*, which is the same thing §7.8 says in words when it calls a back-in-stock alert the cheapest adjacent win. **Stage 5 — the problem is defined.** `synthesis/problem-definition.md` states it in the six terms the brief asks for, each evidenced rather than asserted. **The segment is settled as a behaviour, not a demographic** — *savers who verify*, the people who save a fashion item and then go and assemble the missing evidence themselves. 13 of 19 qualifying respondents perform at least one fit-evidence behaviour and 19 of 19 perform at least one evidence-assembly behaviour; not one decides on the listing alone. No demographic is named, and the file says why: half the engine's fashion mentions carry no segment at all and two models agreed on it only 60% of the time, and at 19 qualifying respondents the survey may not be cut at all. **The direction of the arrow is stated as well as the sequence,** because the brief asks for both — Q1 *why users add to wishlist* and Q4 *what causes users to postpone a purchase* are the cause, Q3 *what uncertainties remain* is the residual doubt. Stated as a cause: the shopper wants the item, the doubt is what stops them buying it now, and saving is what they do instead. Both survey questions that carry it ask about the moment of *not* buying — 12 of 19 ticked fit or appearance-on-me at Q10, 8 of 19 named one of the two at Q11 — and it is carried as **supported by what people say, unconfirmed by what we can watch**, since intent presence is unmeasured and only 5 of 191 fashion mentions name a wishlist at all. GWI's UK wish-list motivation figures are recorded beside it in their own tier and never merged. **The root cause:** the listing describes the garment, the shopper needs to know about the garment on a body like theirs, and nothing on the page carries that — so they go and find another body, in a review photograph, a friend, or a changing room. The five-stage evolution-of-thinking chain is in §7, including the two places where the survey contradicted the engine.

**Stage 10 — the submission deck is finished, rendered and inspected.** `deck/deck.html` is the submission deck; `deck/deck-plan.md` remains the self-contained build spec and now matches it. Slides 1–6 carry the goal, engine, findings, primary research, chosen problem and framing. Slides 7–10 carry the three-option RICE comparison, the live Fit Watch journey, the user-level success framework, and the solution-specific risks plus gated rollout. **Slide 1 now draws the metric decomposition as a horizontal equation** — the boxed goal, `=`, then the six terms joined by `×`, each named, asked as a plain question, and tagged measured or not measured — rather than as an arrow funnel. **Three edits made the deck reader-facing rather than internal:** no first person anywhere (no *we*, *our*, *us*), the repo's `[assumed]` tag replaced on slide 7 by what it means ("product judgement, used to rank the three options — none of them a measured Myntra result"), and the *we predicted this in advance* framing on slide 4 replaced by the behavioural argument that actually carries the claim. `deck/check-deck.py` enforces the ten-slide, type, identity, wording and palette rules and passes; `deck/render.sh` renders the PDF and writes the submission copy `deck/NL Myntra.pdf` (644 KB, ten pages, every page inspected). Slide eyebrows name the subject only — the assignment's "Part N" numbering is gone, since it is the marker's map and not the reader's. Slide 4 links the survey responses sheet, the artefact the brief asks to be hyperlinked. Slide 7 now says what the RICE rows are to each other: the Fit-Evidence Drawer is **layer 1 of Fit Watch scored alone**, not a rival option, so the table asks whether to build the full proposition or only the half that works in one session. The default palette is Editorial neutral. Three behaviour personas carry real counts and quotes without invented demographics. **`deck/deck-playful.html` is deliberately behind** — the warmer live version still carries the old slide 1, the first-person voice and the `[assumed]` tag, and is not the submission file. Supporting files include the engine and metric diagrams, the illustrative opportunity sizing, the completed `synthesis/solution-options.md`, `synthesis/success-metrics.md` and `synthesis/risks.md`, and four captured prototype states under `deck/assets/prototype-journey/`.

**Next: Stage 11 — share the published results page and check it logged out, confirm the survey sheet linked on slide 4 opens for a signed-out reader, then walk the brief's compliance checklist.**

**The corpus exists, and it was re-collected once.** 60,820 cleaned items from Reddit (76.9%), Google Play (15.6%) and the Apple App Store (7.5%), every one traceable to a working source URL. After the Phase 2 gate found Reddit volume was the binding constraint, Reddit was re-pulled from additional subreddits and the cleaner re-run — the figures here are the post-re-collection ones, and the first run's numbers are kept in `data/collection-notes.md` §6. YouTube was dropped for want of an API key and is declared as a limitation.

**Two numbers matter downstream.** The corpus denominator is **58,453**, not 60,820 — 2,367 bot and moderator rows are excluded (see below). The analysis denominator is **435 mentions from 237 distinct people** — every driver percentage sits on that, never on 58,453.

**The headline denominator is 191 fashion mentions, not 435.** Tagging category on every mention turned out to matter more than expected: blending fashion and beauty was hiding the finding, not just diluting it. Split apart they are near-different problems — size & fit is 14.1% of fashion mentions and **0%** of beauty; appearance-on-me is 26.3% of beauty and 2.6% of fashion. The combined count of 435 is published beside every fashion figure, never in place of it.

**What the fashion data says:** the top four blockers — return safety net (14.7%), quality doubt (14.7%), size & fit (14.1%) and fulfilment reliability (12.6%) — account for 56% between them and are all one thing: *you cannot tell what will actually arrive, and the safety net for being wrong does not hold.* Price — waiting for a sale or not affording it now — is 3.1% (6 of 191 fashion mentions; 38 across all 435). The expected story was price. It is not price.

**What the engine cannot tell you:** which of those four matters most. They are statistically inseparable at this sample size, and severity was dropped (C1), so there is no damage measure to break the tie. Choosing which one goes into interviews is a judgement call, not a reading of the table.

**The denominator to quote is 58,453, not 60,820.** 2,367 of the collected rows are AutoModerator and moderator boilerplate — removal notices, verification prompts, account-age warnings. Not people, so not evidence, and they have no business sitting underneath a percentage. They are excluded at the screen stage and written out in full to `data/clean/dropped-boilerplate.csv` so the call is auditable. No finding changes: bot text names no retailer, so it never survived the screen anyway.

| Phase | State |
|---|---|
| 0 — Probe | Done. Gate passed with one architecture change: Q2 moves to Track A + B, confidence Strong → Moderate |
| 1 — Collect & clean | Done. Gate passed — `data/clean/corpus.csv` |
| 2 — Filter & extract | Done. Gate passed. 5,854 items survived the topic screen; 5,754 were batched and judged against both rules (the 100-item gap is stated as a limitation): 251 strict (4.4%), 333 inclusive (5.8%). **Rule B locked**, both counts published. Extraction gave 435 mentions from 293 items, 237 people |
| 3 — Codebook & sealed labels | Done. Codebook frozen at rev 2 — 14 drivers, open-coded from a 150-mention stratified sample. 5 behavioural segments. Validation set labelled by Claude Opus 5, not by hand — see C6 for what that costs |
| 4 — Classify & segment | Done. All 435 mentions classified, Sonnet 5, blank context per batch, one codebook version across the whole run. `other` 6.0%, 435 distinct reasons across 435 rows. Both checkpoints passed with no codebook change |
| 5 — Validate & aggregate | Done. **Self-consistency 87%** (100% on high-confidence rows). Inter-model agreement 94% — *not* accuracy, no human labelled the set. Severity dropped: 92 of 100 mentions state no outcome |
| B — Desk research | Done. **13 qualifying findings** across Q8 (intent vs. bookmarking), Q1 (why people save), Q5 (comparison) and Q4 (postponement). Every one non-Indian — **no India-specific source exists on any of the four** |
| 6 — Hypothesis & handoff | Done. All ten spec questions answered with a strength rating each. **Four rival explanations, not one** — the top four fashion blockers are inseparable at n=191, so the engine states the rivals and lets interviews adjudicate |
| 3 (Part) — Interviews | **Run as a self-completed form, not interviews** — a time constraint, and a declared downgrade. 18 questions, distributed by WhatsApp and personal sharing. One free-text question carries all the unprompted evidence; the driver checklist comes after it and is coded separately. Target N=30, self-selected, never reported as a percentage of users |
| 7 — Publish | Done. **[Saved, Not Bought — v2](https://claude.ai/code/artifact/98b675c1-9efd-4d50-96ff-fdefcbc899ad)** — Package 2 (Auditable): pipeline, findings, audit trail over all 435 mentions, blind-label game, every method file in full, plus **the ten questions answered with a strength rating each**. [v1](https://claude.ai/code/artifact/6562a304-830b-483d-8051-67721319eda6) is kept live, unchanged, as the reference version. Both still private; need sharing + a logged-out check |

**All ten spec questions are now answered on the page, not just in the repo.** A check of `analysis/hypothesis.md` against `docs/discovery-engine-spec.md` §2 found all ten answered — but five of them (Q1 why people save, Q4 postponement, Q5 comparison, Q9 segments, Q10 unmet needs) had only a one-line summary with no working shown, and the page never mentioned the ten questions at all. All five now have their own section, and v2 of the page carries a ten-questions table with each answer's strength rating and a pointer to where its evidence lives.

**The engine now stands on its own two tracks.** Q1 (*why people save*) used to carry the project's own survey as a third instrument inside `analysis/hypothesis.md` — a proxy table of what 19 respondents say a save leads to. That has been removed: the survey is a separate instrument with a separate base, reported with the primary research rather than folded into the discovery engine, and the engine's answer to Q1 is now Track A (silent, and structurally so) plus Track B (two non-Indian sources) only. The ten-questions table already rated Q1 as **B alone / Weak**, so no rating moves. Cited research is untouched — other people's surveys remain in their own tier. `python3 scripts/sync_publish.py` re-embedded the file and reports in sync; **the live artefact needs republishing to pick this up.**

**Two sections were then cut from the published page for the same reason.** *Fashion vs beauty* — the split chart and its 191-vs-205 comparison — is gone: the brief is fashion-only, so the category comparison was answering a question nobody asked. The findings lede now carries the denominator on its own (*share of 191 fashion mentions; 435 coded in total across every category, shown beside each figure rather than in place of it*), so nothing about the base is lost. *Interviews — Tier 3* is gone too, along with the Tier 3 card in **How to read this**, both nav links, and the two prose lines elsewhere that leaned on interviews. The page now says it carries **two** strengths of claim, Tier 1 (our counts) and Tier 2 (cited research), which is what it actually has.

**What deliberately stayed.** The ten embedded method files are untouched — they are the audit record, and the codebook really did tag category on every mention, so editing them would make the record disagree with how the run worked. For the same reason the audit trail still publishes all 435 mentions and still offers *Beauty (205)* and *Unclear (39)* in its category filter. `scripts/shot_publish.sh` and `scripts/dom_publish.sh` render the page headless so the removals can be checked; every section after the cut still builds.

**One stale number was found and corrected.** `analysis/hypothesis.md` was quoting the pre-re-collection corpus figure — 44,273 items, and the old source mix — where the current denominator is 58,453. **No finding changes:** the 435 / 191 counts and every driver percentage were computed after the re-collection and are unaffected. v1 of the published page still carries the old text on purpose, as the frozen reference version.

**The topic screen shifts the source mix, and this has to be declared.** It is far harsher on Reddit than on app-store reviews — the corpus is 76.9% Reddit, the screened set only 21.2% (1,239 of 5,854). App-store reviews skew towards app complaints and post-purchase anger; Reddit is where pre-purchase hesitation actually gets discussed, and the screen keeps proportionally less of it. Read every Phase 2 percentage with that in mind.

**Reddit is 6.5× richer than app-store reviews, and this is now measured rather than assumed.** Same rule, same model, same blind protocol; only the source changed:

| Source | Items filtered | Relevant (inclusive) | Rate |
|---|---|---|---|
| App-store-heavy sample | 150 | 2 | 1.3% *(95% range 0.4–4.7%)* |
| **Reddit — all of it** | **529** | **46** | **8.7%** *(6.6–11.4%)* |

Reddit volume was the binding constraint at that point — only 546 Reddit items had survived the topic screen, projecting to roughly 107 relevant mentions against a plan wanting ~300. **That is what triggered the Reddit re-collection**; after it, 1,239 Reddit items survived the screen and the run finished with 435 mentions.

**Track A is finished, and it does not converge on one answer.** The top four fashion blockers — return safety net (14.7%), quality doubt (14.7%), size & fit (14.1%) and fulfilment reliability (12.6%) — are statistically inseparable at n=191, and severity was dropped, so there is no damage measure to break the tie. Rather than pick one and overclaim, [`analysis/hypothesis.md`](analysis/hypothesis.md) states **four rival explanations**, each with the observation that would kill it. Interviews (Part 3, not yet conducted) are what adjudicate between them.

**The weakest thing the engine produced is the segment field.** 50.8% of fashion mentions carry no readable segment and the two models agreed on segment only 60% of the time — so every segment × driver cell in this project, including the two carried into interviews, rests on soft ground. Stated, not hidden.

Open decisions are tracked in [`docs/open-decisions.md`](docs/open-decisions.md); Block B (collection) is closed, and C0 (which model runs the engine) is now locked to Sonnet 5.

---

*Portfolio artefact for a hiring panel and mentor. Not affiliated with Myntra; built entirely on publicly available information.*
