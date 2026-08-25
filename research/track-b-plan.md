# Track B — Desk research search plan

**Status:** draft, not yet run · **Written:** 20 Aug 2026 · **Phase:** B (runs parallel to Phases 1–5)

Reads alongside: `docs/architecture.md` §3 (which question goes to which track) and §7 (the method and the recording format). This file is the *plan*; findings go in `research/track-b-findings.md`.

---

## 1. Why this file exists before any searching happens

Track B is not background reading. It is the engine's **only** answer to three of the ten questions the project is graded on, and a partial answer to three more. `architecture.md` §3 puts it plainly: because desk research is answering that much of the spec, *"it needs a deliberate search plan, not opportunistic reading. It gets one before it runs."*

The practical reason: opportunistic reading finds what agrees with you. Writing the questions and the search terms down first means the searches that come back empty are visible as gaps rather than quietly skipped.

---

## 2. What Track B owns

| Question | Track | What Track B has to produce |
|---|---|---|
| **Q1** — Why users add to wishlist | **B alone** | The full answer. Nobody narrates this in raw comments. |
| **Q5** — How users compare shortlisted products | **B alone** | The full answer. Rarely described out loud. |
| **Q8** — Wishlist: real intent or bookmarking? | **B primary**, A supports | The primary answer. Track A contributes signals where they exist. One of the spec's three heavyweights. |
| **Q2** — What prevents wishlisted items being bought | A + B | The wishlist-specific half. Track A has the blockers; it can't reach "at the saved-item stage" — "wishlist" appears in 0.38% of probe items. |
| **Q4** — What causes postponement | A + B | Everything beyond "waiting for the sale," which Track A sees clearly. |
| **Q9** — How behaviours differ across segments | A + B | Published segmentation of online fashion shoppers, to sit alongside our behavioural segments. |

> **Discrepancy to resolve:** `implementation.md` describes Phase B as *"cited answers to Q1, Q5, Q8 — and support for Q4 and Q9,"* omitting Q2 and treating Q9 as support only. `architecture.md` §3 assigns Q9 as **A + B** and Q2's wishlist half to B. Architecture wins — `implementation.md` says so itself. This plan follows architecture. Flagging so the two docs get reconciled rather than silently diverging.

---

## 3. What counts as a source

Straight from `architecture.md` §7. This bar is the whole value of Track B — a cited answer is only stronger than a guess if the citation holds up.

**Qualifies**

- Published UX or e-commerce research **with a stated method and sample size**
- Industry reports from a **named** organisation
- Academic work
- Substantial first-person accounts where author and date are identifiable

**Does not qualify**

- Undated listicles ("7 reasons shoppers abandon carts")
- Vendor marketing dressed as research — a conversion-tool company's blog citing its own unnamed data
- Blog posts quoting a statistic with no traceable original
- Anything where the sample and method can't be established

**The test when unsure:** can I state this source's sample size and how they got it? If no, it doesn't go in the findings file. It may still be useful as a *pointer* to the original study — chase the citation upstream and cite that instead.

---

## 4. Where to search

Ordered by expected yield. Not a checklist to exhaust — a starting map.

| Tier | Sources | Notes |
|---|---|---|
| **UX research houses** | Baymard Institute, Nielsen Norman Group | Baymard publishes large-sample e-commerce usability studies with stated methods. Most likely single source for Q1 and Q5. |
| **Academic** | Google Scholar, Semantic Scholar, SSRN, ResearchGate; *Journal of Retailing and Consumer Services*, *Journal of Business Research* | Where "wishlist," "consideration set" and "purchase deferral" are studied formally. Slower to read, strongest to cite. |
| **India-specific industry** | Redseer, Bain & Co (India consumer reports), Kearney, RAI (Retailers Association of India) | Critical for the transfer note — most other research is Western. |
| **Global fashion industry** | McKinsey *State of Fashion*, Business of Fashion | Named organisation, usually stated methodology. Good for Q9 segmentation. |
| **Platform / analytics** | Statista, SimilarWeb, app-analytics reports | Use with care — often aggregators. Chase to the original before citing. |

---

## 5. Search terms, by question

Run each set, record what came back **including the empty ones**. An empty search is a finding about the literature, and it's the evidence for widening later.

### Q1 — Why users add to wishlist

```
wishlist behaviour online shopping research
"save for later" motivation e-commerce study
Baymard wishlist "save for later"
"wishlist" AND "purchase intention" apparel
consumer motivation saving products online retail
```

### Q5 — How users compare shortlisted products

```
product comparison behaviour online shopping study
"consideration set" formation e-commerce
comparison shopping apparel online research
cross-site price comparison behaviour fashion
Nielsen Norman comparison shopping usability
```

### Q8 — Wishlist as intent vs. bookmarking *(heavyweight — search hardest here)*

```
wishlist conversion rate e-commerce study
"save for later" conversion rate research
wishlist abandonment vs cart abandonment
"wishlist" purchase intent measurement retail
do wishlists predict purchase e-commerce
```

### Q2 — What prevents wishlisted items being bought (wishlist-specific half)

```
why saved items are never purchased e-commerce
wishlist abandonment reasons study
out of stock saved items online retail
```

### Q4 — What causes postponement

```
purchase postponement online shopping research
purchase deferral consumer behaviour study
"waiting for a sale" discount timing behaviour
```

### Q9 — Segments

```
online fashion shopper segmentation India
apparel e-commerce consumer segments research
Indian online shopper behaviour report Redseer
```

---

## 6. How each finding gets recorded

Six fields, no exceptions. From `architecture.md` §7.

| Field | Content |
|---|---|
| **Claim** | The finding in one sentence |
| **Source + URL** | Traceable, clickable |
| **Their sample size and method** | Verbatim from the source. If it can't be established, the source doesn't qualify. |
| **Date** | Wishlist research from 2014 describes a different world |
| **Transfer note** | How far it plausibly applies to Indian fashion e-commerce — stated honestly, **including "unclear"** |
| **Answers** | Q1 / Q2 / Q4 / Q5 / Q8 / Q9 — this is the engine's answer to that question, not background |

---

## 7. The hard rule

**No Track B finding contributes a number to the ranked table. Ever.**

If a source says *"42% of shoppers use wishlists as bookmarks,"* that is reported as **their** finding with **their** n attached. It never gets averaged into our counts, never fills an empty cell, never gets restated as something this project measured.

`implementation.md` lists the violation as failure mode #5: *"One blended sentence and every denominator in the deck becomes indefensible."* On the published page the tiers never share a table — Quantified (Track A, with our denominator), Cited (Track B, with their citation), Qualitative (interviews, as counts out of the sample).

---

## 8. When to stop

Stop on a question when **either**:

- Two or more qualifying sources agree, and at least one is dated 2020 or later; **or**
- The search terms above are exhausted across all five source tiers and nothing qualifying has come back.

**If Q1, Q5 or Q8 comes back empty, that is serious** — not a shrug. `implementation.md`'s Phase B gate is explicit: widen the search (academic databases, adjacent categories, non-fashion e-commerce) *before* accepting it. If it is still empty after widening, write **"we could not establish this from available research"** explicitly and loudly in the findings file and on the published page.

An honest, visible gap beats a fabricated answer. A quiet gap is the worst of the three.

---

## 9. Effort

1–2 days `[assumed]`, spread across Phases 1–5 rather than blocked out. It shares no files and no dependencies with Track A, so it never has to wait for anything.
