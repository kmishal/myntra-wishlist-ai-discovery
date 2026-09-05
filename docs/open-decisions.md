# Open Decisions — everything that needs a yes before the engine runs

Working list. Every item is something I can't decide for you, or something I'm genuinely unsure about.

**How to use this:** go top to bottom. Each item has a recommendation. Say *"agree"* or say what you want instead, and I'll write the answer into the `Decision:` line and update the doc it belongs in. Nothing here is settled until that line is filled.

Items are grouped by **what they block**. Anything in Block A stops work starting at all; anything in Block D can wait weeks.

Status key: `OPEN` · `LOCKED` · `PARKED` (deliberately deferred)

---

## Block E — Locked 31 August 2026, when the project moved past the engine

*Block F rows (3 September 2026) are appended to the same table below.*

These five were decided together when the work was reframed as a research programme with the engine as one instrument inside it. The execution order they feed is [`ROADMAP.md`](../ROADMAP.md).

| # | Decision | LOCKED |
|---|---|---|
| **E1** | **No live interviews.** The survey responses in `research/survey/responses.csv` (20 submissions, 19 qualifying, 17 savers) are the primary-research source of truth. Supersedes A2. The downgrade from the brief's "5–6 interviews" is declared as a stated limitation, never disguised — `research/survey/form-spec.md` §1 already sets out which hypotheses a form can and cannot reach | 31 Aug 2026 |
| **E2** | **A price-drop alert counts as a nudge, not a monetary incentive** — allowed in solution space. It changes *when* the user is told something, not *what they pay*. Related to C7. The final wording in the deck should make that distinction explicitly, since a reader may not grant it | 31 Aug 2026 |
| **E3** | **MVP shape decided at ROADMAP Stage 7**, once the problem is chosen — not before. Unparks D2 to a scheduled step rather than an open question | 31 Aug 2026 |
| **E4** | **Deck tool is the assistant's call.** Closes D3. Constraints unchanged: ≤10 slides, font 14, no name, message-style titles, colour-blind-safe, every link openable logged out | 31 Aug 2026 |
| **E5** | **C3 unparked.** The metric decomposition is now ROADMAP Stage 1 and blocks the problem choice, because without it no driver can be tied to the product outcome it blocks | 31 Aug 2026 |
| **F1** | **The deck shows the top three problems, then narrows to one.** Part 4 submits a single problem (fit and appearance-on-me confidence); the deck's problem section presents three — *will it fit / look right on me* · *is this worth the money* · *can I risk it here or check elsewhere* — and then shows why one was carried into the MVP. The three-problem view is presentation, not scope: the MVP addresses one. **Implemented** in `synthesis/problem-selection.md` §7.6a (the three, each mapped to the candidate it comes from and the criterion it lost on), `synthesis/problem-definition.md` §0, and `ROADMAP.md` steps 4.1 and 10.2 | 3 Sep 2026 |
| **F2** | **Track B was extended to cover fit**, which was never in its original six questions. `research/track-b-findings.md` §Q-fit carries two qualifying sources and four leads. The diagnosis is corroborated externally; the fix is not — one 496,365-item study found size-finder users returned *more*. Stage 6 must not promise a returns reduction, and Stage 8 must instrument it | 3 Sep 2026 |
| **F3** | **Brief question 1 (why users add to wishlist) is answered by the survey's Q8 as a declared proxy**, alongside two non-Indian published sources — see `analysis/hypothesis.md` §Q1. The survey never asked it directly; that is recorded as a scoping miss inherited from the engine handoff, with the one question that would close it written down | 3 Sep 2026 |
| **F4** | **RICE is run as a cross-check, never as the method.** `synthesis/problem-selection.md` §7A scores the three problems on Reach × Impact ÷ Effort × Confidence, with the thresholds declared before the scores and labelled `[assumed]`. The ordering is unchanged — problem 1 leads on all four factors — so the §7.6 choice is shown not to be an artefact of the criteria order. **C2 still stands:** no combined score goes into the engine's ranked table. Where the two methods disagree (RICE puts the availability gap a fraction above *worth the money*), §7.6 wins and the disagreement is printed | 3 Sep 2026 |
| **G1** | **The deck's structure was set against four decks graded top of the cohort** (the Blinkit version of the same brief — same seven parts, same three deliverables). Seven devices are adopted because all or most of them use them: market context and a *why now* · a six-box **problem-framing canvas** · an **engine-versus-primary-research verdict table** (Confirmed / Refined / Challenged / Not reachable) · a **behavioural persona card**, since our segment is deliberately a behaviour not a demographic · **opportunity sizing**, labelled `[assumed]` · a **phased rollout folded into the risks slide** rather than taking a slide · a section nav strip. Two devices are deliberately **not** copied: a monetisation slide (no room at ten, and our brief bans monetary incentives to users), and bundling the completion certificate as page 1 — two of the four do that, and it puts the fellow's name in the deck, which rule 1 forbids | 4 Sep 2026 |
| **G2** | **Font 14 is the body-text floor, not the only size.** No text anywhere is below 14pt; slide titles and stat callouts sit above it. All four top-graded decks read the rule this way. The risk of a literal reading is recorded rather than hidden. Mechanically enforced by `deck/check-deck.py`, which resolves the CSS tokens and fails on any declaration below 18.67px — 14pt at the 13.333in × 7.5in page | 4 Sep 2026 |
| **G3** | **The deck is authored as HTML and printed to PDF** (`deck/deck.html` → `deck/deck.pdf`). Closes E4. Chosen because the rules a marker checks — slide count, type size, palette — become verifiable by reading the file. **Cost:** no in-browser commenting, and sharing is a PDF rather than a live link | 4 Sep 2026 |
| **G4** | **Market context was added as cited desk research, not as our own numbers.** `research/track-b-findings.md` § Market context carries four findings in the same six-field format as the rest of Track B, each with its method gap stated. The Indian fashion return-rate figures recorded there are **context for why fit doubt is real, never evidence that our solution lowers returns** — F2 still stands | 4 Sep 2026 |
| **G5** | **The deck's palette is a contract, not a brand.** Five named roles with a contrast bar each — `--ink`, `--muted` and `--accent` must clear **4.5** against the page and every tint; `--brand` and `--alt` must clear **3.0**; and **`--accent` and `--alt` must stay ≥ 0.30 apart under simulated deuteranopia and protanopia**, so the two hues stay tellable apart. Any palette clearing it is allowed; `deck/check-deck.py` reads the `:root` block out of each deck and proves it. Four measured palettes live in `deck/palettes.css` and `deck/make-samples.py` renders one sample page of each. **Default is Editorial neutral** (teal and bronze on warm white), which scores best on the colour-blind test because teal against bronze sits on the blue–yellow axis. **Myntra's brand palette is kept as one of the four so the decision is reversible, but is no longer the default** — it is the only one whose `--brand` cannot carry body-size text, and its two accents are the closest together of the four. One correction worth recording: in the cool palette the obvious second accent was teal, and indigo-against-teal scores only **0.17** under deuteranopia — worse than the Myntra pair; bronze takes it to 0.50 | 5 Sep 2026 |
| **G6** | **Two decks, both in plain English.** `deck/deck.html` is the submission version; `deck/deck-playful.html` is a warmer, conversational version of the same ten slides, the same numbers and the same claims, for a live walk-through. Both obey every rule and both are checked by the same script. **Cost:** two files to update when Stages 6–9 land — the copy is kept parallel slide-for-slide so that is a copy pass, not a rebuild | 5 Sep 2026 |
| **G7** | **Personas are a behaviour plus a first name, with no invented demographics.** Three: *Priya — the photo hunter* (14 of 19), *Aditya — the size-map keeper* (8 of 19), *Neha — the two-sizes orderer* (5 of 19). Each carries a real count out of the 19 who answered and a real verbatim quote (R17, R13, R19). **No age, city, job or income is invented** — the survey never collected any, and the segment is deliberately a behaviour. The slide says outright that the first names are ours and the behaviour, count and words are theirs. The reference cohort deck invents full profiles; we do not. Avatars are inline SVG, never photographs of real people. **The three personas also discharge the brief's "existing user workarounds" requirement**, which is why that box left the framing canvas | 5 Sep 2026 |
| **G8** | **Two claims corrected after review.** (a) The deck no longer says price was *our* expectation — no dated prior exists. It now says price is the *obvious guess* and reports 3.1%, which is a claim about the obvious guess, not about us. (b) The fashion-versus-beauty comparison is cut from the slide and reduced to one footnote clause, since the brief is fashion-only; the clause stays so no reader thinks the 191 denominator was cherry-picked | 5 Sep 2026 |
| **G9** | **`deck/deck-plan.md` is the deck's self-contained build spec**, written so the work can continue in a different tool or with no access to this repo. It repeats the numbers, quotes and rules rather than pointing at files, marks which slides are written and which are shells, and carries the palette contract, the plain-English swap table, the three personas with their raw and edited quotes, and every figure with its base. Provenance paths are listed last, deliberately, because the file must stand without them | 5 Sep 2026 |

**One consequence worth carrying:** the business metric is **user-level** — *"% of users who purchase at least one item from their wishlist within 30 days"* — not per-item conversion. A fix that nudges every saved item is worth less than one that gets each user over the line on their single most-likely item inside the window. That distinction decides which problem is worth solving.

---

## Block A — Blocks everything

### A0. What is actually in scope right now?
**Status:** LOCKED — 18 Aug 2026. **Superseded by Block E, 31 Aug 2026.**
**Decision:** **The discovery engine, and nothing else.** Part 1 only. The metric decomposition, interviews, problem definition, MVP, success metrics, risks and the deck are all deferred — likely to a later pass over this same repo.
**What this means in practice:**
- The engine is built to be *complete on its own terms* — spec §4's definition of done still applies in full, including the public link and the falsifiable hypothesis handoff.
- Stage 11 (frame the hypothesis) stays in. It's the engine's output, not the interview phase's input, and it's what makes the engine a finding rather than a table.
- Anything in this file marked Block D is parked unless it affects how the engine is built.
**Consequence to keep in view:** the fellowship submission needs all seven parts and the deck. Descoping to Part 1 is a decision about *what we build now*, not about what the assignment requires. Nothing here removes those obligations; it just means they're not this pass's work.
**Decision:** LOCKED — engine only

---

### A1. When is this due?
**Status:** OPEN
**Why it matters:** No date exists anywhere in the repo. The implementation plan estimates 6–9 days for the discovery engine alone, and that's one of seven parts. If the deadline is three weeks out, the plan is fine. If it's one week, the plan needs cutting *now*, not at Phase 4.
**I need:** the submission date, and roughly how many hours a week you can put in.
**Decision:** 4th September 2026. Hours per week deliberately not tracked — no schedule is being managed against this date. Recorded here as a fact, not a plan. Given A0, the date applies to the full submission, not to the engine.

---

### A2. Can we actually get 5–6 interviewees?
**Status:** LOCKED — 18 Aug 2026. **Superseded by Block E, 31 Aug 2026.**
**Why it matters:** Part 3 requires 5–6 real interviews with real people in one segment. This is the only part of the project that depends on other humans' calendars, so it has the longest lead time — and the plan currently sequences it *after* the engine finishes. If recruiting takes two weeks, it has to start now, in parallel.
**Options:**
- **(a)** Start recruiting now against a provisional segment, confirm the segment later. Cost: you may recruit slightly the wrong people.
- **(b)** Wait for the engine's output. Cost: two weeks of dead time at the end, when there's least slack.
**My recommendation:** (a). Wrong-ish interviewees still answer most of the interview objectives; a missing interview answers none.
**I need:** where you'd recruit from (friends/colleagues, WhatsApp groups, LinkedIn, a panel?) and whether you have 5–6 people who shop fashion online reachable this month.
**Decision — LOCKED: (b).** Recruiting waits until the engine names the segment.

Your reading of the brief is right: Part 3 says *"choose a target user segment and opportunity area based on the initial analysis,"* so the segment genuinely comes out of the analysis, not before it.

I'd flagged that *finding* people and *screening* people are separable, and that starting the search early costs nothing. That stands as a note, not an objection — and under A0 it's moot anyway, since interviews aren't in this pass's scope. Revisit when Part 3 starts.
---

### A3. Does the corpus we're assuming actually exist? — *my biggest doubt*
**Status:** OPEN — Phase 0 exists to answer this
**Why it matters:** The entire Track A plan assumes people publicly discuss *hesitating over a saved item*. My real worry: people post about delivery delays, refunds, fake products and app crashes. They may almost never post about wishlists. If post-desire hesitation is 2% of the corpus instead of 20%, the ranked table has no denominator worth stating and the method has to change.
**This is not a decision — it's a test.** Phase 0 (read 50–100 items by hand) answers it in 2–3 hours.
**What I'd do if it fails:** widen from "Myntra wishlist" to "saved item / cart abandonment in Indian fashion e-commerce", and lean harder on Track B. Both cost credibility, so it's better to know in hour three than on day five.
**Decision (proceed to Phase 0 now, yes/no):** I am not sure, My assumption is people are obviously not going to talk about wishlist. But let go ahead and atleast see if we can get the data. else we need to rely on track b.

---

## Block B — Must close before collection starts (Phase 1)

### B1. Which sources are in?
**Status:** OPEN
**Why it matters:** The brief names eight source types. The architecture covers four systematically. Two named sources are in neither track:

| Brief's source | Currently |
|---|---|
| App Store · Play Store · Reddit · YouTube | In — counted |
| Fashion & shopping communities | Partly — Quora is cited, not counted |
| **Product reviews and Q&A** | **Not covered** |
| **Social media conversations** (X, Instagram) | **Not covered** |

Product-page reviews and Q&A are the notable miss. They're the only place people discuss *the specific item* they're unsure about — which is exactly the fit/size/true-colour question this project is about.
**Options:**
- **(a)** Add product reviews/Q&A to Track A. Gain: the richest source for the core question. Cost: harder to collect, and it's *post-purchase* talk being used to infer *pre-purchase* doubt — a stretch that has to be declared.
- **(b)** Add it as a small hand-read sample in Track B (cited, never counted). Cheaper, weaker.
- **(c)** Exclude both, and record why in the method section.
**My recommendation:** (b) for product reviews/Q&A, (c) for social media. X and Instagram cost real money for bulk access and skew heavily to complaints and brand-tagging, so the return is poor.
**Decision:** lets do b, but lets discusson this on what sign we might get were a user already who might have bought the product have added review about size not right or product quality not that great and thats making a buyer to wishlist it. Lets dicuss on it

---

### B2. Language — English only, or Hinglish too?
**Status:** OPEN — **not addressed anywhere in the repo, and it's a real hole**
**Why it matters:** A large share of Indian shopping talk is Hinglish (Hindi written in English letters — *"size thoda chota tha"*). If we filter to clean English, we quietly delete a chunk of the user base and the corpus skews further towards metro, English-first users — a skew the limitations section already admits to, made worse.
**Options:**
- **(a)** Include Hinglish. Gain: a corpus closer to the real user base. Cost: classification gets harder and accuracy will likely drop a few points.
- **(b)** English only. Cleaner numbers, narrower claim, must be stated as a limitation.
**My recommendation:** (a) include it, and report accuracy separately for English and Hinglish rows if the numbers differ. A stated split is more interesting to a panel than a clean number from a narrower corpus.
**Decision:** Let do a

---

### B3. Myntra only, or Indian fashion e-commerce generally?
**Status:** LOCKED — 20 Aug 2026, implemented in Phase 1
**Why it matters:** Restricting to Myntra keeps the case study tight but may starve the corpus. Widening gets volume but weakens every claim from "Myntra users say" to "online fashion shoppers say".
**My recommendation:** Myntra-first, with a clearly tagged secondary bucket for general fashion e-commerce, kept separate in the table. Decide the exact mix after Phase 0 tells us the Myntra-only volume.
**Decision:** Myntra-first, with a clearly tagged secondary bucket for general fashion e-commerce, kept separate in the table.
**How it is implemented:** every corpus row carries `myntra_flag` — `myntra_app` (14,025 app-store reviews), `myntra_mentioned` (186 Reddit comments naming Myntra), `general` (32,378 Reddit comments about fashion e-commerce without naming it). The exact mix reported is a Phase 5 call; the tag keeps every option open until then.
---

### B4. Corpus size, date range, exact search terms
**Status:** LOCKED — 20 Aug 2026
**Why it matters:** Collection code has no stopping condition without these, and the deck has to state its own method verbatim.
**My recommendation:** decide immediately after Phase 0, once we know the pass rate. Target roughly: enough raw items that ~300+ relevant mentions survive filtering.
**Decision:**
- **Corpus size:** 46,589 cleaned items — what the three sources returned, no target imposed. Phase 0's extrapolation puts the relevant yield at 1.8% (strict rule) to 4.5% (inclusive rule), so ~840–2,100 relevant mentions against a plan that needs ~300.
- **Date range:** no cut. App stores keep Aug 2014 – Aug 2026, Reddit is Jan 2023 – Aug 2026. Windows differ by source, so time trends are stated per source or not at all.
- **Search terms:** none. No keyword query was used on any source — Reddit was pulled whole months at a time per subreddit, the app stores were pulled in full by sort order. A driver keyword in the query would have returned the drivers we assumed and called it a finding.
- **YouTube:** dropped from this pass. It needs a Google API key that only Kaustubh can create; declared in the limitations rather than quietly omitted.
Full method, verbatim, in `data/collection-notes.md`.

---

### B5. Per-author cap
**Status:** LOCKED — 20 Aug 2026
**Why it matters:** One furious Redditor writing twelve comments shouldn't count as twelve people. The plan requires a cap but never sets the number.
**My recommendation:** max 3 mentions per author, and report the author count next to the mention count everywhere.
**Decision — REVERSED 20 Aug 2026: no cap.** An earlier draft of this line read *"max 3 mentions per author"*; Kaustubh dropped the cap at the start of Phase 1. Nothing is discarded for being the same author's second comment.
**What this costs:** a prolific poster can carry several mentions of the same driver, which inflates that driver. The guard is disclosure, not deletion — author counts are reported next to mention counts everywhere, and 21,818 distinct authors are identifiable in the corpus (Reddit and Apple only; Google Play exposes no author id).
**If it bites:** the cap can be applied at Phase 2 as a post-hoc filter and both numbers reported. It cannot be applied after Phase 5 without re-running the aggregation.
---

### B6. Quoting real people
**Status:** OPEN
**Why it matters:** The plan hashes usernames but publishes source URLs — so a determined reader can still reach the original account. That's normal practice for public-web research, but it's your name on the deck.
**My recommendation:** keep URLs (traceability is the project's main credibility claim), keep quotes short, never quote anything about a named individual's body or personal circumstances.
**Decision:**
As per your recommendations
---

### B7. Do we widen the Reddit pull — and if so, can it also feed Track B?

**Status: PROBED AND ANSWERED — widening Reddit does not work. 21 Aug 2026.**

Three separate ways of getting more Reddit were tested. All three failed, and the evidence is worth keeping so nobody re-proposes them:

| Lever tested | Result | Why it fails |
|---|---|---|
| **14 candidate subreddits** (`scripts/probe_subs.py`) | r/Flipkart highest at 13.7% on-topic | Zero of its 27 on-topic hits mention a garment — it is customer-support rage, UPI payment schemes, TVs and air conditioners |
| | 6 candidates returned nothing | Absent, private, or too quiet to sample |
| | r/IndianStreetwear 0.0%, r/femalefashionadvice 1.7%, r/malefashionadvice 0.7%, r/findfashion 0.3% | At or below the Phase 0 cut line, and the last three are the wrong geography |
| **Reddit posts** (never collected — only comments were) | 1.0% on-topic | Posts in fashion subs are outfit photos: "Casual fit for a coffee date" |
| **A hesitation-word screen** on the existing corpus | +123 items | Mostly noise — "worth it" catches B-school loans, shampoo and headphones |

**A calibration caveat on the probe.** It re-measured three already-collected subreddits against their known rates: r/OnlineShopping 10.2% against a known 8.9% (close), but r/Indiashopping 2.7% against 5.9% and r/IndianFashionAddicts 0.9% against 2.3% — both roughly half. So the probe reads low, and candidate figures should be treated as lower bounds with wide error. It does not change the conclusion: doubling r/IndianStreetwear's 0.0% is still 0.0%, and doubling r/findfashion's 0.3% still leaves it under the cut line.

**A near-miss worth recording.** Reddit posts include titles like *"Wanted a glamorous dress for an upcoming event — is this nice?"* — desire, a specific item, unresolved, asking others. That is the phenomenon exactly. It fails the topic screen because it never names a retailer. Fixing that would mean screening on hesitation vocabulary instead of shop names, which was tested above and returns mostly noise at this corpus size.

**What remains available**, neither of which reaches the ~300 target:

- Re-pull the existing paying subreddits **with parent comments**. Fixes the two known rejections where a reply's item lived in an uncollected parent. Improves quality, not volume.
- Extend the window from 2023 back to 2019 on r/Indiashopping and r/OnlineShopping. Order of ~1,000 more comments, perhaps 10 more mentions.

---

**Original framing, kept for the record:**

The topic screen keeps 34.6% of Google Play reviews and 29.3% of Apple reviews, but only 1.8% of Reddit comments. So the corpus is 69.9% Reddit while the screened set is 89.4% app-store reviews — and app reviews are strongest on delivery, refunds and app bugs, weakest on the one thing this project is about, a person sitting on a saved item unable to decide.

Widening is not simply "pull harder". The deep collector already targets the four subreddits Phase 0 measured as paying, and the two shopping subs are **exhausted at source** — r/OnlineShopping's busiest month returned 36 comments against a 500-row cap. Widening therefore means *new subreddits* and a *longer time window*, probed for yield first, which is a fresh collection run rather than a bigger version of the last one.

**Deliberately excluded from any widening:** deal and discount subreddits. They are dense with shopping talk and soaked in price. Pulling them would load the corpus toward "too expensive" before a single item is judged — and price ranking high would then be something we manufactured rather than found.

**The Track B question inside this one.** If we do widen, can Reddit help the desk research too? Only in one direction, and the distinction matters:

- **Legitimate** — Reddit threads used as *pointers*: someone citing a report, naming a study, linking industry research we then chase to its original source and qualify normally.
- **Not legitimate** — a Reddit count, rate or quote presented as a Track B finding. Track B's whole value is that it carries someone else's stated sample size. A number we computed from our own corpus is Track A, and belongs in the ranked table under our own denominator or nowhere.

Blurring those two would cost the project the one property the two-track split exists to protect.

## Block C — Must close before the codebook freezes (Phase 3)

### C0. Which model runs the engine?
**Status:** LOCKED — 20 Aug 2026
**Why it matters:** Phase 2's filter sets the denominator for every number downstream, and Phase 4's classifier assigns every driver and severity. A model that sorts text by surface pattern rather than applying the written rule poisons both, invisibly.
**What was tested:** 200 items (120 random, 80 topic-screened), blind, identical rule, Haiku 4.5 vs Sonnet 5 — `analysis/bakeoff/review.md`.
**Result:** Haiku passed *more* items but the extras were false positives — a late-delivery complaint marked as pre-purchase hesitation, generic price praise, an app cart glitch. It used 12 distinct reason strings across 200 items, recycling "repeated problems" across four unrelated ones. Sonnet wrote 156 distinct reasons and rejected every logistics, refund and app item correctly.
**Decision — LOCKED: Claude Sonnet 5 (`sonnet`) for Phase 2 and Phase 4, one model for the whole pass.** Recorded in the method section. Haiku is not used anywhere the output feeds a published number.
**Also decided:** Sonnet 5 for the Track B researcher agent. Lower confidence — this was not bake-off tested, and judging source credibility is a different task from applying a filter rule. Revisit if Track B findings come back weak.
**Cost note:** we are running through Claude Code on a subscription, not the API. The API-only levers (Batch 50% discount, prompt-caching control, `effort` setting) do not apply. The lever that does is batch size per call plus `/clear` between batches — conversation length is what consumes usage here, not model tier.
**Consequence to keep in view:** a mid-run model change is the same failure as a mid-run codebook change — a run split across two models has no single rule behind it and no defensible accuracy figure. If Sonnet 5 has to change, every batch re-runs.

---

### C1. What does "severity" mean?

> **SUPERSEDED 23 Aug 2026 — severity is dropped. C1's own fallback was taken.**
> A blind labelling pass over 100 mentions found 92 stating no outcome and zero stating a
> diversion; at best ~18% allowing for the labeller seeing only the extracted quote. The
> Phase 0 gate set the threshold at ~30% and pre-committed the response. Ranking is now by
> volume, with the constraint flag beside it. The reasoning below is kept as the record of
> what was tried.

**Status:** LOCKED — 18 Aug 2026
**Why it matters:** The engine spec requires *"volume, share and severity per segment × driver"*. Severity appears nowhere else in the repo — not in the fields we collect, not in the classification steps, not in the aggregation. Right now it's an empty column in the deliverable.
**Options:**
- **(a)** Classifier assigns severity per mention on a 1–3 scale — *delays the purchase* / *sends them elsewhere* / *kills it dead*. Gain: it's measured. Cost: it's a judgement call by a model, and accuracy on it needs reporting separately.
- **(b)** Derive it from language cues (e.g. "never buying", "gave up") — narrower but more objective.
- **(c)** Drop severity, rank on volume alone, and say so.
**My recommendation:** (a), with severity accuracy reported separately from driver accuracy. It's also the input to C2, so dropping it costs twice.

**Decision — LOCKED.** Option (a), refined. Severity records *what happened to the purchase*, on a three-point ladder read directly off the business metric:

| Level | Name | What happened | Effect on the metric |
|---|---|---|---|
| 1 | **Delayed** | Still wants it, hasn't bought yet | May still convert inside the 30-day window |
| 2 | **Diverted** | Bought it somewhere else | Lost to a competitor |
| 3 | **Dropped** | Gave up on the item entirely | Lost outright |

Three supporting rules, locked with it:

1. **"Not stated" is a real fourth bucket.** Many comments name a complaint without saying what happened next. Severity is therefore reported on its **own denominator** — *"of 140 mentions that stated an outcome (from 300 relevant mentions), 38% were Dropped"* — never as a share of all mentions. Estimated 40–60% will be "not stated" `[assumed]`; Phase 0 measures the real rate.
2. **Off-platform checking is a workaround, not a severity level.** *"Went to the mall to try the size, then ordered on Myntra"* is a sale that happened after a detour — it goes in `is_workaround`, not in severity. Only *"bought it on Ajio instead"* is Diverted. This stops one behaviour being counted twice as two findings.
3. **Severity accuracy is published separately from driver accuracy.** Severity is a judgement, not a count, and is expected to score lower. Both figures go in the deck regardless.

**Why three levels, not two or five:** two loses the competitor signal, which is the most commercially interesting outcome. Five gives cells too small to report at ~300 mentions. Three maps one-to-one onto the ways the 30-day metric can fail, which is what makes the scale defensible rather than invented.

**Severity sits on the mention, not the driver.** So each driver gets a *spread* (e.g. *size uncertainty: 12% Delayed / 31% Diverted / 57% Dropped*), not a single score. The spread is the input C2 needs.

**Fallback:** if Phase 0 shows the outcome-stated rate is under ~30%, severity isn't viable — revert to volume-only ranking and state it as a limitation.

---

### C2. How do drivers get ranked by *influence on the business metric*?

> **INPUT LOST 23 Aug 2026.** C2 was closed as "no combined score — the comparison is the
> three columns side by side." One of those columns was the outcome split, and it no
> longer exists (C1). The ranked table is now **two** columns plus traceability IDs:
> volume, and constraint flag. C2's core ruling stands and hardens — with severity gone
> there is even less to build a combined score out of. If a weighted index resurfaces, the
> answer is still no.

**Status:** LOCKED — 18 Aug 2026
**Why it matters:** The brief's explicit bar is to compare opportunity areas *"in terms of their influence on the stated business metric."* Our table currently ranks by how often something is mentioned. Those are different: a driver mentioned by 8% of people that stops the purchase dead may matter more than one mentioned by 31% that just delays it by a week.
**Options:**
- **(a)** A stated scoring formula — e.g. `reach × severity × addressability-without-discounts` — with the weights written down and labelled `[assumed]`. Gain: clears the brief's bar explicitly. Cost: adds a subjective layer on top of measured counts; must be visibly separated from the counts.
- **(b)** Rank on volume, and discuss influence in prose. Cost: the brief specifically rules out prose as sufficient.
**My recommendation:** (a). Show the formula on the slide, show both rankings (by volume, by influence) side by side, and let the difference between them *be* the insight.

**Decision — LOCKED. Neither (a) nor (b) as originally written.** No weighted score, no invented multipliers. The comparison is made by putting three measured things side by side and letting the reader see the difference:

| Column | Where it comes from | Status |
|---|---|---|
| **Volume** — share of relevant mentions | Counted | Measured |
| **Outcome split** — % Delayed / Diverted / Dropped | Counted, from C1 | Measured, own denominator |
| **Constraint flag** — in / partial / out of bounds | Our judgement | Judgement, labelled as such |

The table is **ranked by volume**, with out-of-bounds drivers visibly struck through rather than silently demoted.

**Why not a combined score:** an earlier draft proposed `reach × severity × addressability`. Rejected. Reach and severity are counts; addressability is a judgement; multiplying them buries the judgement inside a number that looks calculated and can't be argued with. A weighted score would also have required assuming what share of Delayed purchases eventually convert — an invented figure the whole ranking would then rest on.

**How this still clears the brief's bar.** The brief asks us to compare opportunity areas *"in terms of their influence on the business metric."* The outcome split is that comparison, and it's measured rather than modelled:

> *Price complaints mostly end in "still waiting." Size complaints mostly end in "gave up."*

Same metric, two different failure modes, both counted. Price is a **timing** problem; size is a **trust** problem — and that distinction, not a score, is what tells you which product to build. A frequency count alone could not produce that sentence.

**Tie rule — set now so it isn't improvised later.** When two drivers are close enough on volume that the order isn't meaningful, they are reported as **comparable**, not ranked. The outcome split then describes the difference between them in words. We do not manufacture an ordering by inventing a weight, which is the exact thing this decision rejects.

**What we give up:** when two drivers sit at similar volume with similar outcome splits, nothing tells us which is bigger. Accepted — that's a genuine limit in the data, and stating it beats papering over it with arithmetic.

**Consequence for the deck:** the "influence" claim is carried by the three columns shown together, not by a single number. The slide has to present all three, or the argument doesn't land.

---

### C3. Part 2's metric decomposition needs to exist first
**Status:** PARKED — 18 Aug 2026. **Unparked by E5, 31 Aug 2026 — now ROADMAP Stage 1.**
**Why it matters:** The brief says to use the decomposition *alongside* engine output. If the drivers freeze before the decomposition exists, no driver can be tagged to the product outcome it blocks — and that tag is what makes C2 work at all.
**Also worth noting:** the metric is **user-level** — *"% of users who purchase at least one item from their wishlist within 30 days of adding it."* Not per-item conversion. So the decomposition is about moving *users* over a threshold within a *window*, which is a different tree than "raise the conversion rate on saved items".
**My recommendation:** I draft the decomposition next, before Phase 0 if possible. It needs no data and it sharpens what the probe looks for.

**Decision — PARKED.** Deferred with the rest of Part 2 under A0.

**Correction to my earlier argument.** I originally said the decomposition was needed *before* the codebook froze, because it was what made C2 work. That was true of C2's **original** design — a weighted score needed each driver mapped to the product outcome it blocked. C2 is now locked as three measured columns with no score, so that dependency is gone. Deferring this is safe.

What we lose is a nice-to-have: drivers tagged with which product outcome they sit behind, which would sharpen the handoff. Not a blocker for the engine.

---

### C4. How many behavioural segments?
**Why it matters:** Too few and every finding is mush; too many and the cells are too small to report. Plan expected 4–6.
**What emerged:** Open coding the 150-mention sample surfaced five recurring *behaviours* — not demographics, which the corpus does not reliably carry. Price-watcher, Researcher, Offline-verifier, Burned buyer, Cooling browser. Definitions and one real example each are in `analysis/classify-prompt.md`.
**Decision — LOCKED: five, 23 Aug 2026.** Inside the expected 4–6.
**Consequence to keep in view:** five segments across 435 mentions and 14 drivers gives a 70-cell cross-tab. Most cells will be empty or n=1. Phase 5's gate already covers this — report at driver level and state the limitation rather than fabricate the breakdown. `unclear` is an allowed segment value and is expected to be common; segment is never to be inferred from driver, or the cross-tab becomes circular.

---

### C5. Strict or inclusive relevance rule?
**Status:** LOCKED — 23 Aug 2026, after the pass
**Why it matters:** This sets the denominator every published percentage divides by. Deciding it before the pass would have committed the project's size to a projection built on single-digit observations.
**What was measured:** all 5,754 screened items judged against both rules in the same pass, 116 batches, Claude Sonnet 5, blank context each. Rule A (strict) — the text describes the hesitation itself, before or instead of buying. Rule B (inclusive) — Rule A plus post-purchase text that reveals the uncertainty the buyer would have faced beforehand.

| Rule | Items | Distinct people | Reddit / Play / Apple |
|---|---|---|---|
| A — strict | 251 (4.4%) | 201 | 223 / 19 / 9 |
| B — inclusive | 333 (5.8%) | 272 | 264 / 41 / 28 |

**Decision — LOCKED: Rule B, inclusive.** Three reasons. The 82 extra items bring 71 additional people, so the rule widens the sample rather than letting the same voices talk more. It takes the corpus from 89% Reddit to 79% Reddit with a real app-store presence — under Rule A this is close to a Reddit study. And the gap between the rules is 1.33×, not the ~2.5× the plan projected, so the dilution risk that argued for strict is much smaller than expected.

**What we accept by choosing B:** the extra items are hindsight. Someone writing *"the kurta arrived two sizes off, I nearly didn't order it for that reason"* is real evidence of a pre-purchase worry, but they did buy, so the hesitation is read backwards. Rule A items are hesitation observed as it happens.

**Both counts are published.** Every share reads *"X% of 333 relevant mentions (strict rule: Y of 251)"*. The gap is a property of the data and hiding it would misrepresent how much the answer depends on where the line was drawn. Full gate record: `analysis/phase2-gate.md`.

---

## Block D — Deliverable shape (can wait, but not until the end)

### D1. Is Deliverable 1 a results page or a runnable workflow?
**Status:** LOCKED — 18 Aug 2026
**Why it matters:** The brief asks for *"a link where the workflow can be tested."* The current plan publishes a page showing the findings. A panel clicking that link sees answers, not something they can run — which may or may not be read as compliant.
**Options:**
- **(a)** Findings page only. Cheapest. Reading risk.
- **(b)** Findings page **plus** a small live demo — paste in a comment, watch it get classified against our real codebook, see the driver come back. Removes the ambiguity entirely and demonstrates the method rather than describing it.
**My recommendation:** (b). It's a modest amount of extra work on top of a page we're building anyway, and it's the single clearest way to show the engine is a system rather than a report.

**Decision — LOCKED: Package 2 (Auditable).** Package 3 (live classifier) is a later upgrade if time allows, not a commitment.

**The design principle.** *"A link where the workflow can be tested"* is really four unspoken reviewer doubts. The page is built to answer each:

| Reviewer's doubt | What answers it |
|---|---|
| *"Did you really collect data, or write plausible findings?"* | Per-source counts, date range, collection notes, the corpus itself |
| *"Did an AI do this, or did you eyeball 40 comments?"* | The written rules published in full — relevance rule, codebook, classification instructions — plus per-batch counts |
| *"Are these numbers real?"* | Every number clicks through to the original comment's URL |
| *"Would I have coded it the same way?"* | Published codebook + the blind-label game below |

Only the last needs interactivity. The first three are answered by **publishing the machinery**, not by building a demo.

**Package 2 contents:**

1. **Pipeline diagram** — the 11 stages, each linking to the real artefact it produced. Doubles as Deliverable 1's required "one slide explaining how it works": build once, use twice.
2. **Findings** — the ranked table (volume · outcome split · constraint flag, per C2), denominators on the page, all three measured figures stated.
3. **Audit trail** — click any driver, get every mention behind it with its source link, severity and confidence; filter by source, segment, severity. Turns *"every number traces to a comment"* from a claim into something a reviewer can attack and fail to break.
4. **Blind-label game** — 20 held-out comments. The reviewer reads one, picks the driver themselves, then reveals what the engine said *and* what the human labeller said. They perform our validation with their own hands instead of reading a percentage.
5. **Method files** — relevance rule, codebook, classify prompt, validation write-up, collection notes, all readable on the page.

**Why not the live classifier first.** Items 3 and 4 are proof about **our actual run**; a live demo is proof about one comment the reviewer typed. And the live version is the only option that can misfire in front of them — a bad classification on a weird input becomes their lasting impression, whereas an audit trail can only ever look rigorous.

**Bonus:** everything a reviewer needs lives on this page, so the repo never gets linked — which closes D4 as a side effect and keeps the Fellow's name off every surface.

**The presentation problem, recorded.** The brief names n8n and Zapier, so a reviewer's mental picture of "AI workflow" is a canvas of connected boxes. Ours is Claude Code, batches, a frozen codebook and a reset protocol — methodologically stronger (n8n cannot hand-label a sealed validation set) but **visually invisible**. The pipeline diagram exists to make it visible, and items 3–5 exist to out-argue the pretty canvas on inspectability.

**Open sub-question:** is the raw corpus downloadable from the page? Strongest answer to doubt #1, but publishes a few thousand collected public comments as one file rather than linking each individually. Not yet decided.

**RAG is not required — for Package 2 or Package 3.** See the note under D1a.

---

### D1a. Does Package 3 need RAG?
**Status:** LOCKED — 18 Aug 2026
**Decision:** No.

**RAG** (retrieval-augmented generation) means: before answering, search a document store for the relevant passages and paste those into the prompt. It exists to solve one problem — *the knowledge base is too big to fit in the prompt.*

We don't have that problem. Package 3 classifies **one pasted comment** against **one small codebook** — roughly two or three pages. The whole codebook fits in the prompt with room to spare, so there is nothing to retrieve. What it needs is:

1. The page able to call a model at runtime (a capability to confirm before promising it)
2. The frozen codebook embedded in the page
3. The classification instructions embedded
4. Nothing else — no vector database, no embeddings, no retrieval step

**Where RAG *would* apply — and why we're not doing it.** If we wanted the reviewer to ask open questions of the whole corpus (*"what did people say about size?"*), that's search across thousands of comments and would need retrieval. Rejected: a chatbot over the corpus produces on-the-fly summaries, which is precisely what the brief names as **not sufficient** (spec §1). It would be a step backwards from the ranked table, not an upgrade. The audit trail (item 3) gives a reviewer the same access with none of the hand-waving.
**Decision:** LOCKED — no RAG
---

### D2. What form does the MVP take, and where does it get deployed?
**Status:** DECIDED — 5 September 2026, at ROADMAP Stage 7.
**Why it matters:** Part 5 requires a *functional, production-deployed* MVP — a second build roughly the size of the engine, currently with zero planning against it. It also feeds backwards: if the MVP is going to be, say, a fit-confidence assistant, the engine should be extracting the raw material for it while it runs, not after.
**Decision — LOCKED:** **WhatsApp Fit Watch**, a clickable Myntra feature prototype. On save or
revisit it first shows verified evidence for the size being considered. After an explicit Follow,
it watches that exact product-size pair for 30 days and sends at most one WhatsApp alert if
meaningful new evidence qualifies. The alert opens the exact review. It never predicts fit,
weakens returns or uses a monetary incentive.

The MVP is deployed at <https://myntra-wishlist-q4em.vercel.app/>. Kaustubh completed the journey
in a private browser on 5 September 2026. `prototype/fit-watch/` records what is real logic, mocked
data or delivery theatre. `synthesis/solution-options.md` records the three-option RICE cross-check
and the layered test order: Evidence Drawer first, then the alert.
---

### D3. Deck tool, and the "how the engine works" slide

**Superseded by E3/E4 — see Block E, 31 Aug 2026.**
**Status:** OPEN
**Why it matters:** Font 14, max 10 slides, message-style titles, colour-blind-safe. Font 14 across ten slides is tight — it forces roughly one idea per slide. Also, Deliverable 1 requires one slide explaining how the engine works, and no diagram for it exists yet.
**I need:** Google Slides, PowerPoint, or Figma? (Google Slides is easiest for the "reader must have access" rule on linked artefacts.)
**Decision:**

---

### D4. Your name must not appear in the deck — what about the linked artefacts?
**Status:** OPEN
**Why it matters:** The rule covers the deck. But the deck links out to supporting artefacts, and if those live in a GitHub repo, your name is in every commit. Not a rule violation as written — worth a deliberate call rather than an accident.
**My recommendation:** link to the published findings page and the MVP, not the repo. Keeps the surface clean.
**Decision — LOCKED as a consequence of D1.** Package 2 puts everything a reviewer needs on the published page, so the repo is never linked and the name never surfaces. Nothing further to decide.

---

## My open doubts — things no decision fixes

Listed separately because these aren't yours to answer. They're where I think this could go wrong.

1. **Wishlist talk may barely exist.** (See A3.) Everything else is downstream of this.
2. **App store reviews will have a brutal pass rate.** Play Store and App Store reviews are overwhelmingly about crashes, delivery and refunds. I'd guess under 5% survive the relevance filter — which means they cost real collection effort for few mentions. Phase 0 tells us; if it's that low, dropping them and saying why is better than padding the corpus.
3. **Segment × driver cells may be too small to report.** With ~300 relevant mentions across 5 segments and 8 drivers, the average cell holds under 8 mentions. The plan already says report at driver level if cells are thin — I think that's the likely outcome, not the fallback.
4. **Self-reported reasons aren't real reasons, and we can't fix that here.** Price will over-index because it's the socially easy answer. The interviews are the correction, which makes Part 3 load-bearing rather than confirmatory.
5. **I can't verify Myntra's user base skew.** The claim that fashion shopping skews female on Myntra is marked `[assumed]` in `context.md` and I have no source for it. Either we find one or the limitation stays vaguer than I'd like.

---

## What I need from you, shortest version

Answer these five and Phase 0 can start today:

1. **A1** — deadline?
2. **A2** — can you reach 5–6 interviewees this month?
3. **A3** — go ahead and run the hand-read probe?
4. **C3** — want me to draft the metric decomposition first?
5. **D2** — any instinct yet on what the MVP looks like?

The rest can be locked as we hit them.

---

### C6. Who hand-labels the validation set?

**Why it matters:** The validation set is the answer key the engine's accuracy figure is measured against. Its independence is the entire basis for the claim *"the engine matched the human label on N of 100."*

**The options and what each costs:**
- **(a)** Kaustubh labels 100 by hand, ~2–3 hours. Gives a genuine human baseline and an accuracy figure that survives a panel's follow-up question.
- **(b)** Kaustubh labels a smaller set, ~40. Weaker figure (roughly ±15 points), stated as a limitation, still a human baseline.
- **(c)** A Claude Opus 5 pass labels the 100 instead. No human time. **But the resulting number is not accuracy — it is model-vs-model agreement**, and the classifier is Claude Sonnet 5 (C0), so both sides share training and failure modes.

**My recommendation was (a), or (b) as the split fallback. Kaustubh chose (c) — recorded as his call, made with the trade-off stated.**

**Decision — LOCKED: (c), 23 Aug 2026. Claude Opus 5 labels the validation set, blank context, codebook only.**

**What this obliges us to do — non-negotiable, or the decision becomes a misrepresentation:**

1. **The figure is never called "accuracy" anywhere.** It is **inter-model agreement**. The deck, the artefact and `analysis/validation.md` all use that phrase, and all state that no human labelled the set.
2. **The labelling agent runs blank.** A fresh Opus subagent that has not seen the coding sample, the driver reasoning, or this conversation — it gets `analysis/codebook.md` and the 100 mentions, nothing else. Labelling from the session that *wrote* the codebook would correlate the two sides completely and is worthless.
3. **A high agreement figure is not good news.** Two Claude models applying the same codebook should agree. If agreement comes back at 90%+, that measures how prescriptive the codebook is, not how right the engine is — say so plainly rather than banking it.
4. **The Phase 7 blind-label game becomes the real human check.** 20 held-out mentions where a reviewer picks a driver and then sees the engine's answer. Under (c) that game is the only human judgement in the whole pipeline, which raises its importance considerably — it is no longer a nice interactive extra.
5. **Spec §3 requires stated accuracy figures.** This does not satisfy that requirement; it substitutes a weaker one. `analysis/validation.md` must say so in its first paragraph.

**Reversible until Phase 4 output exists.** If Kaustubh wants to hand-label after all, the sealed file is still blank and nothing is lost. Once engine output is visible, option (a) is gone permanently.

---

### C7. Is "waiting for a better price" really out of bounds?

**Reopens a frozen judgement.** `analysis/codebook.md` flagged driver 7 (*Waiting for a
better price*, 33 mentions, 7.6%) **out-of-bounds** on the reasoning that *"the stated ask
is a lower price, and the brief forecloses monetary incentives."*

**Why that was too tight.** The flag judged the *complaint*, not the *solution space*.
There are two different things here:

| | In or out |
|---|---|
| We change the price — discount, coupon, cashback | **Out.** Costs margin, foreclosed by the brief |
| We change what the shopper *knows* about the price — an alert when a saved item drops | **In.** Spends nothing; the sale was happening anyway |

**The verified gap.** Kaustubh checked the Myntra app on **25 Aug 2026**: there is no
price-watch feature. Marketing mail may mention a sale, but the shopper cannot set a target
price or choose when to be told. *Source: Kaustubh's own check of the live app, 25 Aug 2026.*
So the missing thing is not notification — it is **control**.

**Why this matters beyond one driver.** A wishlist with a user-set price target stops being a
passive list and becomes a watchlist. That speaks directly to the intent-vs-bookmarking
question in `docs/context.md` §3: if people set targets, the save was intent.

**The number that limits how far this goes.** Driver 7 is 33 mentions overall but only
**5 in fashion (2.6% of 191 fashion mentions)**. In our corpus price-watching is largely a
beauty-products pattern. It does not carry a fashion recruiting profile on that evidence.

**Decision — LOCKED, 25 Aug 2026.**

1. Driver 7's constraint flag moves **out-of-bounds → partial**: a lower price is out;
   alerting and threshold-setting are in. It is no longer struck through in the ranked table.
2. Drivers **9 (Affordability)** and **14 (Desire faded / wrong moment)** stay out-of-bounds.
   Nothing changes for them.
3. Anywhere driver 7 is reported, the **5-in-fashion figure is reported next to the 33**, so
   nobody reads a beauty pattern as a fashion finding.
4. In Part 3, price-watching is a **probe put to every interviewee**, not a recruiting
   profile. If it comes back rich in conversation, the corpus under-counted it — and that
   gap is the finding, not a correction to be made quietly.
5. Open counter-hypothesis to test in interviews: driver 14 says wanting evaporates while
   people wait. If so, a price alert fires at someone who has stopped caring, and the
   feature is worthless. The interviews decide this; the scraped data cannot.

---

### C8. Does the constraint flag belong in the ranked table at all?

**Amends C2 and supersedes part of C7.** C2 locked the ranked table's columns, one of which
was **Constraint flag — in / partial / out of bounds**, our judgement, labelled as such. C7
then moved driver 7 from *out-of-bounds* to *partial* and removed the strike-through.

**Kaustubh's objection, 25 Aug 2026, and it is correct.** Removing the strike-through fixed
the demotion but left the tagging. The ranked table is a **problem-space** artefact: it
reports what people said stopped them. Whether a discount is permitted is a **solution-space**
question that belongs to the phase where we decide what to build. Putting the two in one table
means a constraint is standing next to a measurement, and the reader cannot help reading the
label as a comment on the finding.

The styling made it worse, not better: the *out of bounds* pill was filled amber against a
muted grey for *in bounds*, and out-of-bounds rows also got an amber progress bar. The eye
landed hardest on exactly the drivers we had decided not to act on.

**Decision — LOCKED, 25 Aug 2026.**

1. **The constraint column is removed from the published ranked table.** So are the
   row-level styles that went with it. The table now carries rank, driver, share bar, fashion
   n, fashion %, and the all-435 count. Nothing else.
2. **No driver is tagged, demoted, greyed or struck through anywhere in the findings.**
3. **The brief's price requirement is met in prose instead, as a finding rather than a label.**
   `docs/context.md` §4 requires price to be split into what we cannot act on versus what is
   really an uncertainty problem. The findings section now states it directly: *waiting for a
   sale* (33, 5 fashion) is timing, *affordability* (5) is a wallet, and *value doubt* (27) is
   not about price at all — it is not knowing whether what arrives is worth the money. That
   split is the finding. A tag was never what the brief asked for.
4. **The judgement is not deleted from the record.** `analysis/codebook.md` keeps its
   per-driver constraint reasoning and `analysis/ranked-table.csv` keeps its
   `constraint_flag` column. Both are method artefacts and both are published in full on the
   results page. Deleting a judgement we actually made would damage the audit trail; the
   fix was to stop it sitting inside the finding, not to pretend we never made it.
5. **When the solution phase starts, the flag is where it belongs** — as the filter on what we
   are allowed to build, applied once, visibly, after the evidence has been read.

**What this costs.** C2's stated aim was to clear the brief's bar on comparing drivers "in
terms of their influence on the business metric" without inventing a weighted score. Dropping
the column removes one of the three things C2 put side by side. The outcome split — the
strongest of the three — was already dropped after measurement (92 of 100 mentions state no
outcome). So the comparison now rests on volume plus the fashion/beauty split, and the deck
should say so rather than implying a richer comparison than exists.

---

### C9. Merge Affordability into Waiting for a better price?

**This is the post-count merge the codebook planned for**, not a reversal of it. Open decision
4 in `analysis/codebook.md` reads: *"Fourteen drivers stand through Phase 4 checkpoint 1, then
merge on real counts. Average is ~31 mentions each and the smallest will be single digits.
Merging after the first 250 classified items decides on evidence; merging now would be a
guess."* The counts now exist, and the smallest driver is exactly the single-digit case that
line anticipated.

**Kaustubh's argument, 25 Aug 2026:** someone who cannot afford something waits for a sale.
The two are the same behaviour.

**What the counts say:**

| | All 435 | Fashion (n=191) | Distinct people |
|---|---|---|---|
| 7 — Waiting for a better price | 33 | 5 | 25 |
| 9 — Affordability | 5 | 1 | 5 |
| **Merged** | **38 (8.7%)** | **6 (3.1%)** | **30** — verified against `author_hash`, no overlap |

**Decision — LOCKED, 25 Aug 2026.** Merge, under the name **"Price — waiting for a sale, or
can't afford it now"**.

1. **Aggregate views merge; individual labels do not.** The ranked table and the fashion/beauty
   split report one row. `analysis/coded.csv` and `analysis/mentions.csv` are untouched, every
   mention keeps the driver it was actually assigned, and the audit trail on the results page
   still filters to *Affordability* on its own. Nothing is overwritten to make the merge work.
2. **No re-run.** Merging two existing codes at the reporting layer is summing two rows. It is
   not a codebook change and does not invalidate the classification run — which is precisely
   why the codebook deferred merging until after the counts existed.
3. **Both sub-counts are printed under the table.** A merge that cannot be undone by the reader
   is a merge that hides something.
4. **Ranking barely moves,** which is part of why this is safe: fashion 13th → 12th, and 5th
   across all 435 either way.

**What it costs.** *Waiting for a sale* is wanting a better deal; *affordability* is not having
the money. Those are genuinely different states, and the merged row can no longer tell them
apart. Accepted because affordability is 1 fashion mention — too few to support any finding on
its own, and small enough that a reader could otherwise mistake its separate listing for a
result.

**Where the line was held.** *Value doubt* (8) was **not** merged in, though the same argument
was made for it: someone who thinks a price is not worth it might also wait for a sale. Value
doubt is 27 mentions and means *"I can't tell whether what arrives is worth the money"* — an
uncertainty problem, and the same uncertainty as the top four wearing a different word. Folding
it into price would bury a solvable information problem inside an unsolvable price one, and
`docs/context.md` §4 requires exactly that split to be reported as a finding.
