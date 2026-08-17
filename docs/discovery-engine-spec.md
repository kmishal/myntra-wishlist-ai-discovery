# AI Discovery Engine — What It Must Achieve

Outcome spec. Architecture and stack are out of scope here.

---

## 1. The bar

The brief sets it explicitly:

> "Your workflow should go beyond summarizing reviews or performing sentiment analysis. It should enable you to **identify, quantify where possible, and compare** potential opportunity areas that could influence the stated business metric."

Three verbs, three separate obligations:

| Verb | Obligation |
|---|---|
| **Identify** | A closed set of abandonment drivers, derived from the data rather than assumed |
| **Quantify** | A count and a share for each, with the denominator stated |
| **Compare** | Drivers ranked against each other on the same axes |

Summarisation and sentiment analysis are named as *not sufficient*. If the final output is prose, the bar hasn't been cleared. **The output is a ranked table.**

---

## 2. Questions it must answer

1. Why do users add fashion products to their wishlist?
2. What prevents wishlisted products from being purchased?
3. What uncertainties remain *after* a user has identified a product they like?
4. What causes users to postpone a purchase?
5. How do users compare multiple shortlisted products?
6. What information do users seek outside the app before purchasing?
7. What role do fit, size, styling, price, reviews, occasion and social validation each play?
8. When is the wishlist genuine purchase intent versus simply a bookmarking mechanism?
9. How do these behaviours differ across user segments?
10. What unmet needs emerge consistently across conversations?

### The three that carry the most weight

- **Q3 — residual uncertainty.** This is the actual research question. The funnel stage in play is post-desire, pre-purchase; anything explaining why users don't *want* the item is answering a different question.
- **Q6 — outside-the-app information seeking.** The only question that reveals off-platform behaviour, which is where the solution space is least crowded and where a non-monetary intervention is most likely to be defensible.
- **Q8 — intent vs. bookmarking.** Determines whether a wishlist item is convertible at all. If a large share of saves are bookmarks rather than intent, that reframes the business metric itself — surface it loudly rather than burying it.

---

## 3. Required outputs

- **Segmented breakdown.** Volume, share and severity per segment × driver. Not one global ranking — the brief anticipates that different segments are constrained by different things.
- **Explicit denominators on every quantified claim.** Format: *"X% of relevant extracted mentions (n=…), from a corpus of …"*. Never "X% of users."
- **Constraint flag per driver** — in-bounds or out-of-bounds against the no-monetary-incentives rule. Price will likely rank high on volume and is partly foreclosed; separating "can't discount" from "can reduce uncertainty about value" turns that from a dead end into a finding.
- **Documented user workarounds.** Part 4 asks for these directly. Extract them during analysis rather than reconstructing from memory later.
- **A stated accuracy figure** against a hand-labelled validation set. Publish it even if it's mediocre — a stated 71% agreement is more credible than an unstated 95%.
- **Traceable evidence.** Every claim in the deck links back to a source row with a URL. Quotes stay short and attributed.
- **Two named cells** (segment × driver) carried forward into the interviews.

---

## 4. Definition of done

The engine has worked if it:

1. Hands Phase 03 a **specific hypothesis to falsify** — not a theme to explore.
2. Tells you **at least one thing you did not believe on day one.** An engine whose output matches every starting assumption is one that was prompted into agreement.
3. Produces claims that survive the question *"what's the denominator?"*
4. Is **publicly testable** via a working link, logged out.

---

## 5. Limitations to state up front

Stating these is a strength, not a hedge:

- Public conversation over-represents complaints and extremes; satisfied silent abandoners are invisible.
- Self-reported reasons ≠ actual reasons. Price is the socially easy answer; fit anxiety is the embarrassing one. Correcting this is precisely what the Part 3 interviews are for.
- Platform skew — community forums skew male, English-speaking, metro, tech-forward relative to the real user base.
- No wishlist telemetry. Everything is inference from talk, not observed behaviour.
