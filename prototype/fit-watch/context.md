# Context — WhatsApp Fit Watch prototype

**Folder:** `prototype/fit-watch/`. Created 5 September 2026.
**Reads alongside:** `docs/context.md` (why the whole project exists) · `synthesis/problem-definition.md` (the problem this fixes) · `ROADMAP.md` Stage 7 (where this sits in the order of work).

This file says **why this build exists and where its edges are**. It decides nothing about how it is built — that is `architecture.md`. It decides nothing about the order of work — that is `implementation-plan.md`.

---

## 1. The one-line version

A clickable, fake-data walkthrough of a feature called **WhatsApp Fit Watch**: after a shopper saves a fashion item, they can ask to be told once, on WhatsApp, if a verified buyer of *their* size posts new fit evidence in the next 30 days.

## 2. The problem it inherits

From `synthesis/problem-definition.md` §0, unchanged:

> The shopper wants the item. What stops them buying it now is that the listing cannot tell them how it will fit, or how it will look on a body like theirs. So they save it — not as a wish, but as a way of holding the item open — and go and assemble that evidence themselves.

The save is a **holding action**, not a wish. The purchase waits on evidence the listing does not carry. Fit Watch tries to deliver that evidence to the shopper instead of making them go and find it.

## 3. The business metric this is judged against

**% of users who purchase at least one saved item within 30 days of saving it.**

User-level, not item-level (`docs/glossary.md`). A person with forty saves and one purchase counts as a full success. This matters here because it rules out a design that nudges every saved item slightly, and rules in one that gets each person over the line on their single most-likely item.

**Not** the measure of success: WhatsApp messages delivered, opened or clicked. Those are diagnostics.

## 4. What the prototype is

| | |
|---|---|
| **Form** | A clickable web walkthrough of the Myntra mobile app, built as plain HTML/CSS/JavaScript with no build step (nothing to compile — the files *are* the site) |
| **Fidelity** | Screen-accurate to the two Myntra screenshots supplied on 5 Sep 2026: a product listing grid and a product detail page |
| **Data** | Entirely invented and hardcoded. One product, one shopper, a handful of reviews |
| **Clock** | Simulated. A visible "advance time" control fires the 30-day trigger so the whole story runs in about sixty seconds |
| **Bar to clear** | ROADMAP 7.2 — "it does the thing end to end for at least one real path; the bar is *interactable*, not impressive" |

## 5. What the prototype is not

- **Not connected to WhatsApp.** The alert is drawn as a WhatsApp-looking screen inside the prototype. No message is sent, no phone number is used, no Meta template is submitted.
- **Not connected to Myntra.** No Myntra API, no real catalogue, no real reviews, no login.
- **Not a size recommender.** It never predicts a size and never says an item will fit. It shows what verified buyers of a stated size reported. That distinction is the ethical spine of the feature and the prototype must not blur it.
- **Not proof the problem is real.** The prototype demonstrates the proposed fix. The evidence that the problem exists lives in `analysis/`, `research/` and `synthesis/`, and is separate.
- **Not the experiment.** The randomised test that would decide whether to build this for real is designed in the source brief §12 and will be specified in `synthesis/success-metrics.md` (ROADMAP Stage 8, not yet written).

## 6. Where the source brief lives

The full product brief — 15 sections covering consent, evidence-quality rules, suppression, instrumentation, metrics, experiment design, risks and a pre-launch checklist — is the input to this folder. It describes a **production** feature. This folder describes a **prototype of it**. Wherever the two differ, the difference is stated explicitly in `architecture.md` §7 rather than quietly dropped.

## 7. Three things that are open, and honest about being open

### 7.1 The rejected alternatives are not yet written

ROADMAP Stage 6 asks for three or four genuinely different solution options, scored, with a written reason each loser lost. `synthesis/solution-options.md` currently holds the inputs — the job statement, the constraints, the two levers, the market scan — but **not the options themselves**. The brief arrives at Fit Watch without that working shown.

**What this means:** a reviewer can reasonably ask *"why this and not a size recommender, a returns guarantee, or a buyer-photo gallery?"* The raw material for an answer sits in the brief's exclusion list, but it has not been written as a comparison. **Stage 6 is a separate piece of work and is deliberately not backfilled here.**

### 7.2 The wishlist Collections view has not been seen

Two Myntra screenshots were supplied: a product listing grid and a product detail page. The **Collections** view — Myntra's wishlist organised into named folders — was described but not shown. `architecture.md` §3.3 marks that screen as *reconstructed* rather than *observed*. It is the one screen a reviewer who uses Myntra daily might spot as wrong.

### 7.3 The size-capture gap is real, not hypothetical

On the supplied product detail page, the wishlist heart sits in a row of three buttons directly beneath the product image — **above** the size selector. A shopper can save without ever choosing a size.

The brief requires every watch to carry an explicit shopper-selected size. So for a large share of saves there will be **no size to watch**, and the prototype must treat the neutral fallback prompt — *"Which size are you considering?"* — as a first-class screen, not an error state. Handled in `edgecases.md` §2.

## 8. The four rules this folder inherits

From `CLAUDE.md` and `ROADMAP.md`, restated so no file below has to:

1. **The business metric is user-level.** Never quote an item-level conversion rate as the outcome.
2. **Three evidence tiers, never mixed.** Our counts (always with a denominator) · published research (always with *their* n) · survey answers (always against a named base — 20 submissions · 19 qualifying · 17 savers). No table and no sentence holds two.
3. **Never invent a number, quote or persona detail.** Prototype data is invented by design, but it must be *labelled* as invented wherever it appears in a document or on screen.
4. **No discounts, coupons or cashback anywhere in the solution.** The brief bars them from the message too, and mixing price into a fit test would make the experiment unreadable.

## 9. Reading order

| Read | For |
|---|---|
| `context.md` (this file) | Why it exists, what it is and is not |
| `architecture.md` | Screens, data shape, the watch state machine, what is faked |
| `implementation-plan.md` | Build order, with a go/no-go check at each phase |
| `edgecases.md` | Every state the happy path does not cover |
