# ROADMAP — every step from here to submission

**This is the execution order.** Work the next unticked step. Tick it when its *Done when* check passes. If you are a new session, read this file and `docs/research-programme.md` and nothing else is needed to start.

**Submission deadline: 4 September 2026** (`docs/open-decisions.md` A1).

---

## The three rules every step inherits

Written once here so no step has to restate them.

1. **The business metric is user-level, not item-level.** The brief's goal is *"% of **users** who purchase at least one item from their wishlist within 30 days of adding it."* A change that nudges conversion slightly on every saved item is worth less than one that gets each user over the line on their single most-likely item inside the window. This decides which problem is worth solving, so it is not a footnote.

2. **Three evidence tiers, never mixed.** Quantified (ours — always with a denominator), cited (published research — always with *their* n), qualitative (the survey — always as a count against a named base: **20 submissions · 19 qualifying · 17 savers**). No table holds two tiers. No sentence blends two.

3. **Never move or rename anything under `analysis/`, `data/` or `docs/publish/`.** The live published page embeds 10 method files verbatim and cites ~37 by exact path; `scripts/sync_publish.py` verifies them. Run that script before any republish.

---

## Where the project stands

| | State |
|---|---|
| **Part 1** — AI discovery engine | **Done.** 58,453-item corpus → 435 mentions from 237 people → **191 fashion mentions**. Ranked driver table, ten spec questions answered, four rival explanations, eight workarounds |
| **Desk research** | **Done.** 13 qualifying findings, all non-Indian |
| **Part 3** — Primary research | **Coded.** 20 submissions → 19 qualifying → 17 savers, in `research/survey/responses.csv`; findings in `research/survey/findings.md` |
| **Part 2** — Metric decomposition | **Done, user-level.** Six-term chain U1–U6 in `synthesis/metric-decomposition.md`; all 14 drivers tagged, 148 of 191 fashion mentions land on U4 doubt resolution |
| **Stage 2** — Selection rule | **Done, pre-survey.** Two gates, five criteria, tiered scoring in `synthesis/problem-selection.md`; 12 of 14 drivers carried forward |
| **Stage 4** — the choice | **Done.** `synthesis/problem-selection.md` §7. Fourteen candidates scored (twelve drivers + two the free text raised). Chosen: **fit and appearance-on-me confidence** — the shopper cannot tell from the listing how it will fit or look on a body like theirs. Decided at C3, buildability. Every runner-up has a written losing criterion |
| **Stage 5** — the problem defined *(Part 4)* | **Done.** `synthesis/problem-definition.md`. All six required elements evidenced, the segment settled as a **behaviour** (savers who verify) with the reason no demographic is named, and the five-stage evolution-of-thinking chain |
| **Stage 10** — the deck *(Deliverable 2)* | **All ten slides written in two versions.** `deck/deck.html` is the submission deck; `deck/deck-playful.html` is the warmer live version. Slides 7–10 now carry the solution RICE, the live MVP journey, success measures, and risks plus rollout. The palette remains swappable through `deck/palettes.css`; `deck/deck-plan.md` is the self-contained build spec |
| **Parts 5–7** | **Done.** Three solution options scored; WhatsApp Fit Watch chosen and deployed; success measures and risks written. Live MVP: <https://myntra-wishlist-q4em.vercel.app/> |

**The finding the whole roadmap has to resolve:** the top four fashion blockers — return safety net unreliable (14.7%), quality & durability doubt (14.7%), size & fit uncertainty (14.1%), fulfilment track record (12.6%) — are **statistically inseparable at n=191**, and severity was dropped, so nothing in the engine breaks the tie. Choosing one is a judgement call the rest of this roadmap has to make defensible. Price is 3.1% of fashion mentions; the expected story was price, and it is not price.

**Locked decisions — do not reopen:**

| Decision | Date |
|---|---|
| No live interviews. The survey responses (19 qualifying) are the primary-research source of truth | 31 Aug 2026 |
| A price-drop alert counts as a nudge, not a monetary incentive — allowed in solution space | 31 Aug 2026 |
| MVP shape decided at Stage 7, not before | 31 Aug 2026 |
| Deck tool is the assistant's call | 31 Aug 2026 |

---

## Stage 0 — Set up the programme *(this pass)*

- [x] **0.1 — Create `synthesis/` and `research/survey/`**
  - *Why:* the programme-level thinking had nowhere to live except inside one instrument's workings.
  - *Output:* both folders.
  - *Done when:* both exist and `analysis/`, `data/`, `docs/publish/` are untouched.

- [x] **0.2 — Group the survey as one instrument**
  - *Output:* `research/survey/form-spec.md` (moved), `research/survey/responses.csv` (copied; the original stays at `data/survey-responses.csv`).
  - *Done when:* `python3 scripts/sync_publish.py` still reports no drift.

- [x] **0.3 — Write `docs/research-programme.md`**
  - *Why:* the reframe only holds if it is written down — the engine is one instrument, not the project.
  - *Output:* `docs/research-programme.md`.
  - *Done when:* it names all four instruments, what each alone can do, and where each is blind.

- [x] **0.4 — Update the entry points**
  - *Inputs:* `README.md`, `docs/context.md`, `CLAUDE.md`, `AGENTS.md`, `docs/open-decisions.md`.
  - *Done when:* README points here; `CLAUDE.md` and `AGENTS.md` carry the same rules; the four locked decisions are recorded in `open-decisions.md`.

---

## Stage 1 — Build the analytical frame *(Part 2)*

- [x] **1.1 — Decompose the business metric**
  - *Why:* without it, no driver can be tied to the product outcome it blocks, and "14.7% of mentions" never becomes "this is where the leverage is." It is also deck slide 1.
  - *Inputs:* `docs/assignment_brief.md` §1, `analysis/hypothesis.md`.
  - *Output:* `synthesis/metric-decomposition.md`.
  - *Done when:* the tree runs from *"% of users who buy ≥1 saved item in 30 days"* down to named user behaviours, every branch is user-level not item-level, and each branch says what would have to change for it to move.

- [x] **1.2 — Tag every ranked driver to the branch it blocks**
  - *Why:* this is the join between the engine's counts and the funnel. It tells us how much traffic each blocker actually touches.
  - *Inputs:* `analysis/ranked-table.csv`, step 1.1's output.
  - *Output:* a table inside `synthesis/metric-decomposition.md`.
  - *Done when:* all 14 drivers are tagged, and any driver that fits no branch is named as such rather than forced into one.

---

## Stage 2 — Write the selection rule *(before the survey is read)*

- [x] **2.1 — Write the rule for choosing one problem**
  - *Why:* the programme's credibility rests on saying in advance what would count as disconfirmation. Reading the responses and *then* setting the criteria is post-hoc, and a sharp reader sees it.
  - *Inputs:* step 1.1's output, `docs/context.md` §3.
  - *Output:* the rule section of `synthesis/problem-selection.md`.
  - *Done when:* the criteria and their priority order are written, and the file is committed **before** Stage 3 starts. Proposed criteria: triangulation strength across instruments · leverage on the user-level 30-day metric · actionability by a product change · solution-space crowding · segment reachability.

---

## Stage 3 — Code the primary research *(Part 3)*

- [x] **3.1 — Code the responses**
  - *Why:* it is the only instrument that asked real people directly, and it has never been read.
  - *Inputs:* `research/survey/responses.csv`, `research/survey/form-spec.md` (the coding rules are already fixed there).
  - *Refreshing the data:* the live sheet is <https://docs.google.com/spreadsheets/d/1e6UKDGZV2g3t2K7Z7Isqvxsr5JFM9He9w_ju5XdQkJw/edit> — pull it with `scripts/fetch_sheet.py` per `docs/sheets-setup.md` § Using it, then copy into `research/survey/`. Re-check the counts after every pull.
  - *Output:* `research/survey/findings.md`.
  - *Done when:* the free-text answer (Q5, *"why didn't you buy it?"* — the only unprompted evidence) is coded **separately** from the driver checklist (Q10/Q11, which showed people our own answers); every figure names its base (17 savers for the open box, 19 qualifying for the checklist); no percentage appears anywhere.

- [x] **3.2 — Verdict on the four rival explanations**
  - *Why:* the engine deliberately refused to choose between them. This is the only instrument that can move them.
  - *Inputs:* step 3.1's output, `analysis/hypothesis.md` §Four rival explanations, `research/survey/form-spec.md` §1.
  - *Output:* a section in `research/survey/findings.md`.
  - *Done when:* each of H1 (returns underwrite everything), H2 (the blockers are independent), H3 (it is an information problem) and H4 (it is platform trust, not product doubt) is marked supported / contradicted / **not reachable by this method** — form-spec.md §1 already concedes H1 and H3 are weakly testable and H4 barely at all, so expect a partial verdict and say so.

- [x] **3.3 — The instrument-failure check**
  - *Why:* Track A found **1** mention of occasion and **0** of social validation across 191 fashion mentions — two factors the brief asks about by name. If humans raise them unprompted, our instrument was wrong, and that is a finding rather than an embarrassment.
  - *Inputs:* the free-text columns of `research/survey/responses.csv`.
  - *Output:* a section in `research/survey/findings.md`.
  - *Done when:* both factors are checked against the free text and the result is stated either way.

---

## Stage 4 — Converge on one problem

- [x] **4.1 — Triangulate and choose**
  - *Why:* four instruments do not vote — they corroborate, contradict or stay silent, and each means something different. This is where the four-way tie gets broken.
  - *Inputs:* `analysis/ranked-table.csv`, `research/track-b-findings.md`, `research/survey/findings.md`, `synthesis/metric-decomposition.md`, the rule from step 2.1.
  - *Output:* `synthesis/problem-selection.md`.
  - *Done when:* every candidate is scored against the rule, one is chosen, and **each runner-up has a written reason it lost**. A reader asking *"why not size & fit?"* finds an answer, not a shrug.
  - *Also done when:* the **top three problems are presented and then narrowed to one**, as `docs/open-decisions.md` **F1** requires — the table is `synthesis/problem-selection.md` §7.6a. The three-problem view is presentation, not scope: one problem is built, and the other two are carried as a secondary benefit and as design constraints.
  - *Cross-check (F4):* the same three are re-scored with **RICE** in §7A, thresholds declared before the scores and labelled `[assumed]`. It is run after the decision to test whether the ordering survives a different method — it does. C2's ban on a combined score inside the engine's ranked table is untouched.
  - *Reading the patterns:* engine-large **and** survey-corroborated **and** on a high-traffic branch → strong candidate. Engine-large, survey-silent → possibly a complaint artefact, discount it. Engine-silent, survey-vocal → our instrument failed. Everything agrees but it is not fixable by a product change → name it and set it aside with a reason (fulfilment reliability is the likely case).

---

## Stage 5 — Define the problem *(Part 4)*

- [x] **5.1 — Write the problem definition**
  - *Inputs:* `synthesis/problem-selection.md`, `analysis/workaround-themes.md` (the eight workarounds are already evidenced with quotes — the brief asks for them by name).
  - *Output:* `synthesis/problem-definition.md`.
  - *Done when:* all six required elements are present and each is evidenced rather than asserted — target user segment · the product outcome to influence · the root cause · existing user workarounds · why solving it creates user value · why it makes business sense.

- [x] **5.2 — Settle the segment question honestly**
  - *Why:* the brief demands a named segment, and the segment field is the weakest thing the engine produced — 50.8% of fashion mentions carry no segment, and two models agreed on it only 60% of the time.
  - *Output:* a section in `synthesis/problem-definition.md`.
  - *Done when:* either a segment is named with what supports it, or it is stated plainly that this is a behaviour rather than a demographic, with the reason. Not left vague.

- [x] **5.3 — Write the evolution-of-thinking chain**
  - *Why:* the brief asks for it explicitly: Business Metric → Product Outcomes → AI Discovery → Primary Research → Problem Definition.
  - *Done when:* all five stages appear in order, each pointing at the file that produced it. It should fall out of Stages 1–5 rather than being reconstructed.

---

## Stage 6 — Solution space *(Part 5 rationale)*

- [x] **6.1 — Generate 3–4 genuinely different options**
  - *Why:* the eight workaround themes are the cheapest source — each is a job the user is already doing by hand, which is close to a free specification.
  - *Inputs:* `synthesis/problem-definition.md`, `analysis/workaround-themes.md`.
  - *Output:* `synthesis/solution-options.md`.
  - *Done when:* the options differ in mechanism, not just in wording, and none relies on a discount, coupon or cashback.
  - **Done 5 Sep 2026.** Three mechanisms: WhatsApp Fit Watch · Wishlist Fit-Evidence Drawer · Kept-Purchase Size Memory. Every RICE input is labelled `[assumed]`; the alert-coverage sensitivity is printed rather than hidden.

- [x] **6.2 — Pick one, with the rationale shown**
  - *Done when:* the chosen option is scored against the same criteria as the rejected ones, and each rejection has a stated reason. Options rejected *on the constraint* are worth showing rather than hiding.
  - **Done 5 Sep 2026.** Fit Watch is the chosen proposition; the Evidence Drawer is its same-session foundation and first experiment; Size Memory is the fallback if new-review arrival is too sparse.

---

## Stage 7 — Build and deploy the MVP *(Part 5)*

- [x] **7.1 — Decide the MVP's shape**
  - *Inputs:* `synthesis/solution-options.md`. The brief accepts a platform feature, an AI workflow, an agent, or a standalone experience.
  - *Done when:* the shape is recorded in `docs/open-decisions.md` D2, scoped to what is genuinely buildable in the time left.
  - **Done 5 Sep 2026.** D2 records the layered Fit Watch feature and its real-versus-mocked boundary.

- [x] **7.2 — Build it**
  - *Output:* `prototype/fit-watch/` — four spec docs plus `app/` (five files, no build step) and `dist/index.html` (the same thing bundled into one standalone page).
  - *Done when:* it does the thing end to end for at least one real path — the bar is *interactable*, not impressive.
  - **Done 5 Sep 2026.** **WhatsApp Fit Watch:** save a fashion item → get asked the size you're considering → see the verified evidence that already exists for *that size* → follow it for 30 days → one WhatsApp alert when a verified buyer of that size posts new fit feedback → land on the exact review. Eleven screens. The trigger logic is real, not staged: the evidence snapshot taken at Follow, the size-match rule, seven qualification checks and eight suppression checks all genuinely run, and **47 of 47 assertions pass** — every non-trigger fails with its correct named reason. A demo strip drives a simulated clock, injects seven kinds of review (four designed to be blocked) and forces seven world conditions, so a reviewer can *try to break the rules and watch them hold*. An event log shows the brief's instrumentation firing. Verified-purchase status and moderation are mocked flags; WhatsApp delivery is theatre and is labelled as such on screen.

- [x] **7.3 — Deploy it and verify logged out**
  - *Why:* the brief requires production deployment and public access. A private link fails the deliverable however good the build is.
  - *Done when:* the URL is opened in a private browser window with no account and works. **This is a human check — it cannot be done from the terminal.**
  - **Done 5 Sep 2026.** Kaustubh completed the journey logged out at <https://myntra-wishlist-q4em.vercel.app/>.

---

## Stage 8 — Define success *(Part 6)*

- [x] **8.1 — Write the metrics**
  - *Why:* the brief says the **definitions and rationale matter more than the list**.
  - *Output:* `synthesis/success-metrics.md`.
  - *Done when:* it starts at the business metric and works down through leading indicators to guardrails, and every single metric carries both a definition and a reason it was chosen.
  - **Done 5 Sep 2026.** One user-level outcome; early diagnostics; later proof; purchase-quality, trust, evidence-integrity and journey guardrails. No target invented without a baseline.

---

## Stage 9 — Risks and mitigation *(Part 7)*

- [x] **9.1 — Write risks specific to this solution**
  - *Output:* `synthesis/risks.md`.
  - *Done when:* each risk is paired with a mitigation, and the honest methodological ones are included — 19 self-selected respondents from a personal network (17 with a free-text story), no interviews, a segment field the engine itself rates as its weakest output, and a corpus where the topic screen kept proportionally less Reddit than app-store text.
  - **Done 5 Sep 2026.** Five product risks carry a cost, mitigation and warning signal; the rollout has four gates and explicit stop conditions; the research weaknesses remain visible.

---

## Stage 10 — The deck *(Deliverable 2)*

- [x] **10.1 — Draw the "how the engine works" diagram**
  - *Why:* Deliverable 1 requires one slide explaining the engine, and no diagram existed.
  - *Output:* `synthesis/engine-pipeline.mmd` — the eleven stages with the funnel on them, Mermaid, matching `synthesis/metric-tree.mmd`'s palette. Redrawn in HTML/CSS on deck slide 2 so it prints at exact type size.

- [~] **10.2 — Build the 10 slides** *(submission deck done, rendered and inspected page by page; `deck/deck-playful.html` deliberately left behind)*
  - *Inputs:* every `synthesis/` file plus `analysis/ranked-table.csv`, `research/survey/findings.md`, and the market-context findings added to `research/track-b-findings.md`.
  - *Output:* `deck/deck.html` and `deck/deck-playful.html`, each printed to PDF (13.333in × 7.5in, ten pages). Checker: `deck/check-deck.py` — with no argument it checks both and proves the palette contract.
  - **`deck/deck-plan.md` is the build spec** — self-contained, so the deck can be continued in another tool or with no access to this repo. Read it before touching either deck.
  - *The palette is swappable.* `deck/palettes.css` holds four measured palettes and the contract any palette must clear; `deck/make-samples.py` renders a sample page of each. Default is **Editorial neutral**; Myntra's is kept as one option among four (decision G5).
  - *Allocation as built:* 1 the opportunity and the metric decomposed · 2 how the engine works · 3 what it found, and that it is not price · 4 where the survey confirmed the engine and where it broke it · 5 the problem and who has it · 6 the problem-framing canvas, three problems narrowed to one · 7 solution rationale · 8 the live MVP journey · 9 success metrics · 10 risks and rollout. The evolution-of-thinking chain runs across slides 1→6.
  - *Structure decisions taken from four top-graded cohort decks:* market context and a "why now" · a six-box problem-framing canvas · an engine-versus-primary-research verdict table · behavioural personas with illustrated avatars · opportunity sizing labelled `[assumed]` · a phased rollout folded into the risks slide · a section nav strip. Recorded as decisions **G1–G8** in `docs/open-decisions.md`.
  - *Written for a reader who is not in the research.* Method words are replaced with what they mean — "we locked the list of reasons before counting" rather than "the codebook was frozen"; "too close to call" rather than "statistically inseparable at n=191". The rigour moves to a footnote line, it is never dropped.
  - *The three personas* — Priya the photo hunter (14 of 19), Aditya the size-map keeper (8 of 19), Neha the two-sizes orderer (5 of 19) — carry real counts and real quotes, with **no invented age, city or income** (decision G7). They also discharge the brief's "existing user workarounds" requirement.
  - *Slide 1 is a horizontal equation, not a funnel.* The boxed goal, `=`, then the six terms joined by `×` — each named, asked as a plain question, and tagged measured or not measured. The three unmeasurable terms are tagged on the cells rather than given a card.
  - *The deck reads outward, not inward.* No first person anywhere; the repo's `[assumed]` tag never appears on a slide (slide 7 says "product judgement… none of them a measured Myntra result" instead); and slide 4 argues from behaviour rather than from a claim that the result was predicted in advance.
  - *Render with* `bash deck/render.sh` — it writes `deck/deck.pdf` and the submission copy `deck/NL Myntra.pdf` (the brief's "NL <Company>" filename), 643 KB, well under the 40 MB cap.
  - *Done when:* ≤10 slides · no text below 14pt · no name anywhere · every title states the slide's key message · palette checked for colour-blind readers · the submission PDF rendered and every page inspected. **Met for `deck/deck.html`.**

---

## Stage 11 — Compliance and links

- [ ] **11.1 — Share the published results page and verify it logged out**
  - *Why:* the page is **still private**, and the brief requires a link that works for a reader who is not logged in. **Unblocked — do this early, not at the deadline.**
  - *Done when:* opened in a private browser window with no account and it loads. Human check.

- [ ] **11.2 — Walk the brief's own compliance checklist**
  - *Inputs:* `docs/assignment_brief.md` §5.
  - *Done when:* every box ticks, or has a written reason it does not.

- [ ] **11.3 — Check the banned phrasings**
  - *Inputs:* `analysis/hypothesis.md` §"What must not be said".
  - *Done when:* the deck and every new file are clear of: *"X% of users"* · any accuracy claim (no human labelled the validation set) · any severity or damage claim (severity was dropped) · any ranking inside the top four fashion blockers (inseparable at n=191) · any Track B number blended into a Track A count · any percentage at all computed on the survey responses.

- [ ] **11.4 — Final housekeeping**
  - *Done when:* `README.md` status is true, `docs/open-decisions.md` has no stale OPEN entries, and `python3 scripts/sync_publish.py` reports no drift.

---

## Known debts

Small, deliberate, recorded so they are not mistaken for oversights.

| Debt | Why it stands | When to fix |
|---|---|---|
| `analysis/handoff-to-part-3.md` names `research/form-spec.md`, which has moved to `research/survey/form-spec.md` | That file is embedded verbatim in the live published page; editing it makes `sync_publish.py` report drift and forces a republish of Deliverable 1 | Next time the page is republished for another reason |
| `analysis/` is engine-only but is not named as such on disk | Renaming would break ~37 path citations in the live page and ~15 script paths, days before the deadline | After submission, if at all |
| `research/interview-guide.md` describes interviews that will not happen | It documents what the survey replaced, which is worth keeping | Never — keep as provenance |
| An **item-level** metric decomposition exists on the unmerged branch `worktree-metric-decomposition` (`analysis/metric-decomposition.md`, `analysis/metric-tree.md`, `docs/publish/metric-tree.html`) | It was built before this ROADMAP and uses the opposite unit — *"unit = the saved item, not the user"* — which contradicts Rule 1. Step 1.1 was re-run fresh at user-level instead of merging it | Leave unmerged. Its leaf-level detail may be worth mining for Stage 8 success metrics |
