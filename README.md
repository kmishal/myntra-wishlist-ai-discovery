# Myntra — Wishlist AI Discovery Engine

A NextLeap Product Management graduation project. Case study on **Myntra**, India's largest fashion e-commerce platform.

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
| [`docs/discovery-engine-spec.md`](docs/discovery-engine-spec.md) | The outcome spec — what must be true when the engine is done |
| [`docs/architecture.md`](docs/architecture.md) | The build doc — tracks, pipeline stages, data model, failure modes |
| [`docs/glossary.md`](docs/glossary.md) | Plain-English definitions of every technical term used |
| [`CLAUDE.md`](CLAUDE.md) | Working rules for AI-assisted sessions on this project |
| `research/` · `data/` · `analysis/` · `prototype/` | Source material, corpus, coded output and the clickable prototype — **not yet created** |

---

## Status

**Planning complete, execution not started.** The repo currently holds the spec, the architecture and the working rules — the thinking that happens before any data is collected. The corpus, the analysis and the prototype come next, starting with the hand-read probe described above.

Open decisions are tracked in [`docs/context.md` §8](docs/context.md) and [`docs/architecture.md` §10](docs/architecture.md).

---

*Portfolio artefact for a hiring panel and mentor. Not affiliated with Myntra; built entirely on publicly available information.*
