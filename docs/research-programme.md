# The research programme

**Read this before `docs/context.md`.** It says what the project *is*. The execution order lives in [`ROADMAP.md`](../ROADMAP.md).

---

## 1. One question

> **After a user has found and saved a fashion item they like — what are they still unsure about, and which of those uncertainties is worth solving?**

Everything here answers that. The wishlist add is proof desire already exists, so a finding only counts if it explains a **post-desire, pre-purchase** blocker. Anything explaining why someone didn't want the item is answering a different question.

## 2. The engine is an instrument, not the project

The AI discovery engine is the part of this work that gives us **scale and numbers**. It is one of four instruments, and it is not the headline. Treating it as the project costs two things:

- It puts a *method* on stage where a *finding* belongs. A panel does not buy a pipeline; it buys a decision.
- It leaves the engine's blind spots uncorrected, because nothing else is looking. The engine cannot see anything people don't post about — and people don't post about saving things, or about asking a friend.

## 3. The four instruments

Each answers something the others cannot. Each is blind where another can see. That is the entire reason there are four.

| Instrument | What it is | What only it can do | Where it is blind | State |
|---|---|---|---|---|
| **The analytical frame** — metric decomposition | The tree from *"% of users who buy ≥1 saved item in 30 days"* down to product outcomes and behaviours | Says *where in the funnel* a blocker sits, and therefore how much traffic it touches | Holds no evidence at all — it is structure, not data | Not started (Stage 1) |
| **Track A** — the AI discovery engine | 58,453 cleaned public items → 435 mentions from 237 people → **191 fashion mentions**, coded against a frozen codebook | Counts. Comparison. Ranking. The only instrument that can say *"this is bigger than that"* | People post to complain. Nobody narrates saving something, or asking a friend before buying | Done |
| **Track B** — desk research | 13 qualifying published findings | External validity — is this true beyond our corpus? Answers questions public talk is silent on | Every finding is non-Indian. Never contributes a number to our table | Done |
| **Primary research** — the survey | 20 submissions → 19 qualifying → 17 savers, fielded Aug 2026 | Asks real people directly, including about things Track A cannot reach | 19 self-selected people from a personal network. Never carries a percentage | Coded — `research/survey/findings.md` |

**Why the survey and not interviews.** The brief asked for 5–6 interviews. A self-completed form replaced them on a time constraint. That is a real downgrade, declared rather than disguised: a form has no follow-up question, so it gets first answers, and first answers are the socially easy ones. `research/survey/form-spec.md` §1 sets out exactly which hypotheses survive the change of method.

## 4. The rule that holds the programme together

**Three evidence tiers, visibly separate:**

| Tier | Form it takes | Example |
|---|---|---|
| **Quantified** — ours | Always with a denominator | *"14.7% of 191 fashion mentions"* |
| **Cited** — theirs | Always with *their* sample size | *"UK study, n=1,200"* |
| **Qualitative** — the survey | Always as a count against a named base | *"9 of 17 savers"* · *"11 of 19 qualifying"* |

No table holds two tiers. No sentence blends two. The moment a borrowed industry statistic is averaged into our counts, no figure in the project has a defensible denominator any more. The cost is that the output carries two visibly different strengths of claim instead of one tidy table — accepted, because a reader who can see which claims are ours will trust the ones that are.

## 5. How the programme picks one problem

Four instruments do not vote. They corroborate, contradict, or stay silent — and each outcome means something different:

| Pattern | What it means | What to do |
|---|---|---|
| Track A large **and** survey corroborates **and** on a high-traffic branch of the decomposition | The strongest thing this programme can produce | Strong candidate |
| Track A large, survey silent | Possibly a complaint artefact — written about because it is annoying, not because it stopped a purchase | Discount it |
| Track A near-silent, survey vocal | **Instrument failure, not a fact about shoppers.** Two candidates are named already: occasion (1 mention in 191) and social validation (0 in 191) | Treat as a live finding; say the engine was measuring wrong |
| All agree, but it is not fixable by a product change | Real problem, someone else's to fix — fulfilment reliability is the likely case | Name it, set it aside with a reason |

**The disagreements are the most valuable output.** A blocker Track A ranks joint-first that 14 humans never mention is telling us something about our instrument, and that belongs in the write-up rather than being smoothed over.

## 6. Why this matters right now

The engine's honest conclusion is that the top four fashion blockers — return safety net unreliable (14.7%), quality & durability doubt (14.7%), size & fit uncertainty (14.1%), fulfilment track record (12.6%) — are **statistically inseparable at n=191**. Severity was dropped, so there is no damage measure to break the tie.

That is a good scientific result and a useless product one: you cannot build against four problems. No single instrument can break the tie. Only the programme can, by asking which candidate survives every instrument that looks at it. **That is why the choosing is the deliverable, and why the programme — not the engine — is the project.**

## 7. Where things live

| Folder | What it holds |
|---|---|
| `ROADMAP.md` | The execution order. Start here |
| `synthesis/` | The thinking — metric decomposition, problem choice, problem definition, solution, metrics, risks |
| `research/` | The evidence-gathering instruments — `survey/`, desk research, the original probe |
| `analysis/` | Track A's workings — codebook, coded mentions, ranked table, validation, hypotheses |
| `data/` | Raw and cleaned corpus |
| `docs/` | This file, the brief, context, glossary, open decisions, and `publish/` (Deliverable 1) |
| `prototype/` | The MVP (Stage 7) |
| `scripts/` | Collection, cleaning, batching and publish-sync tooling |

Plain-English definitions of any unfamiliar term: [`docs/glossary.md`](glossary.md).
