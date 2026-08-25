# Rule gaps — items the filter rejected that may be the phenomenon

**Status: evidence log, not a rule change.** Nothing here has altered `analysis/relevance-rule.md`. This file exists so the Phase 2 gate has the rejected-sample evidence in one place, rather than a decision being made on memory.

**Why this matters procedurally.** The Phase 2 gate says loosening the relevance rule is legitimate *only* on evidence from rejected items — never because the volume disappointed. Both conditions are currently true at once: the yield is low *and* the filter is flagging real hesitation it had to reject. Those must be kept apart, or the project becomes a case of moving the goalposts and calling it method.

Every case below was flagged by a filter agent that had no memory of any other batch and no knowledge of the project's yield problem. Fourteen independent runs, converging on the same handful of clauses — that convergence is the actual evidence, not any single case.

---

## Theme A — The "must name a specific item" clause

The rule's first requirement is that the text concerns a specific item ("a dress, a pair of shoes"). Three rejections turned on this alone.

| Item | What it said | Why rejected |
|---|---|---|
| `play-4180ded9` | Myntra raises the price of whatever sits in your wishlist or cart | No garment named |
| `reddit-jq510ob` | "Been stalling it for months now" before ordering | No garment named |
| `reddit-jmgls97` | Hesitation described clearly, item referred to as "this" | Item lives in a parent comment we did not collect |

**The tension.** A person describing a *pattern* of hesitation across their wishlist is arguably better evidence than one describing a single garment — it's the same behaviour, reported at a higher level. The clause was written to exclude vague grumbling about the app; it is also excluding generalised statements about wishlist behaviour, which is the project's subject.

**`reddit-jmgls97` is a different problem wearing the same clothes.** The hesitation language is explicit; the item is only recoverable from a parent comment that was never collected. That is a **data design** gap, not a rule gap — Reddit replies were pulled without their parents. Loosening the rule would not fix it; collecting parent context would. Worth noting before the rule takes the blame for it.

---

## Theme B — Categories excluded as "post-purchase" that appear *before* the decision

The rule excludes returns, refunds, exchanges and delivery on the stated grounds that they happen *after* the decision to buy. Two rejections show that reasoning failing.

| Item | What it said | Why rejected |
|---|---|---|
| `reddit-oy2vf95` | About to make their first Myntra purchase, only ordered cotton tops, asking what the problem is with the return policy | Returns are excluded as post-decision |
| `reddit-p10l1cm` | Did not order because of how long delivery would take | Delivery is excluded as post-decision |

**This is the most consequential gap in the file.** Neither person had bought. In both cases the *anticipation* of post-purchase risk is what stopped the purchase. The exclusion's justification — "it happens after the decision to buy" — is simply not true of these items.

If anticipated post-purchase risk (*will it fit, can I send it back, will it arrive in time*) is a major reason wishlisted items don't convert, the rule as written deletes that entire driver before it can be counted. That would not show up as an error anywhere downstream — it would show up as an absence, which is undetectable in the final table.

---

## Theme C — Third-person and reported hesitation

`reddit-kft4f4e`, `reddit-jak94j7`, `reddit-kft7an0` — a commenter describing *someone else's* stalled search, or answering "where can I find this?" with "it's out of stock."

The rule's examples are all first-person ("I've been eyeing…"). It never states whether reported hesitation counts. The filter passed one where unavailability was explicit and rejected two, correctly falling back to "when unsure, mark no" — but it flagged that this was its own judgement call, not something the rule decides.

**Needs a yes or no in the rule text, not an interpretation.** Left unresolved, different batches will resolve it differently, and self-consistency is something this project publishes.

---

## Theme D — Advice and general commentary vs. a described episode

`reddit-ljd409o`, `reddit-j2w4csd` — general advice about fit or quality risk ("always check the photo reviews before buying, sizing is a gamble") rather than a concrete episode the writer lived through.

Rejected. Arguably correct: advice is a *belief about* shopping, not an instance of hesitation. But the rule does not say so, and it is a large category in fashion subreddits.

**Note the risk in whichever way this goes.** Admitting advice would inflate counts with second-hand generalisation. Excluding it removes the clearest statements people make about what they fear — often better phrased than their own episodes.

---

## Theme E — Order placed, then reversed

| Item | What happened | How the filter handled it |
|---|---|---|
| `apple-8799815448` | Platform cancelled the order citing seller stock | `no` / `no` |
| `apple-11708513482` | Buyer placed then cancelled it themselves over price | `yes` / `yes` |

Both were treated as genuine judgement calls by the agents, and the two verdicts are defensible — buyer-cancelled is a change of heart, platform-cancelled is not. **But the rule does not distinguish them**, so the consistency here is luck rather than design.

---

## Theme F — Authenticity and counterfeit doubt

Appeared three times, and the rule has no home for it.

| Item | What it said | Verdict |
|---|---|---|
| `reddit-j75lfx7` | Bought several pairs of Levi's, now anxious about checking they are genuine | `no` |
| `reddit-oym6vx1` | Suspiciously cheap product, possible shadow marketing | `no` |
| `reddit-lpq7hlk` | Returned a product suspected fake, later re-verified before trusting the source | inclusive `yes` |

**Two separate problems are tangled here.**

The first is a **missing driver**. The rule's driver list names fit, price and quality. "Is this genuine?" is not on it. On Indian marketplaces that is a plausible reason a branded item sits unbought — and this matters more than a filter technicality, because Phase 3 is supposed to let categories *emerge* from the data rather than being handed a list of guesses. A driver the filter cannot see never reaches the stage designed to discover it.

The second is a **scope question the rule does not answer**: `reddit-lpq7hlk` concerns an electronics item, not a garment. The project is about fashion, but the corpus includes general shopping subreddits, so non-fashion items will keep surfacing. Nothing currently says whether they count.

---

## Theme G — Reassurance-seeking

Someone with desire, unresolved doubt, and an active hunt for evidence before committing.

| Item | What it said | Verdict |
|---|---|---|
| `reddit-jaio8z3` | "Have you ordered from them? Is the quality good?" with a custom order unresolved | `no` |
| `reddit-jubig09` | "Planning to buy this — did you consider this one?" | `yes` |

This may be the purest expression of the phenomenon the project exists to measure: not merely hesitating, but *acting* on the hesitation by going to find external evidence. The rule's interference list (hesitate / delay / check elsewhere / bought different / dropped) does not name asking another person, so both agents had to infer — and they inferred differently.

---

## Theme H — Single-incident quality or counterfeit complaints

`reddit-j70jhxn` — a garment arrived with a tag glued on from a different item, poor quality. One incident, no stated repetition, no stated workaround.

This falls between two stools: the returns/refunds exclusion on one side, and Rule B's inclusion criteria on the other, which lean on hedging language, an established repeated pattern, or a stated workaround. A one-off "the thing I got was bad" is neither. Marked `no`.

**Worth deciding deliberately rather than by omission.** A single bad experience is exactly what creates the doubt a shopper carries into the next purchase — which is what Rule B is for.

---

## The strongest evidence: the same clause judged differently across batches

Each batch was judged by an agent with no memory of any other batch. That is the design — it is what makes the run reproducible. It also means that when two batches resolve the same ambiguity differently, the rule is the cause, not the model.

| Clause the rule is silent on | Judged `yes` in | Judged `no` in |
|---|---|---|
| Third-person / reported hesitation | reddit batch 009 | reddit batch 001 |
| Third-party advice about an item | reddit batch 006 | reddit batches 003, 005 |
| Reassurance-seeking before buying | reddit batch 004 | reddit batch 011 |
| Authenticity / counterfeit doubt | reddit batch 010 | reddit batch 008 |

**Every one of these agents flagged its own uncertainty rather than hiding it**, which is the behaviour the filter instructions ask for. None of them made a mistake. The rule simply does not decide these cases, so each batch decided for itself.

**Why this is the argument that should carry the gate.** This project publishes a self-consistency figure — the same items re-judged at different points in the run, to answer "how do you know comment 900 got the same treatment as comment 40?" Four unresolved clauses are precisely what drives that figure down. Resolving them is not loosening the rule to get a bigger number; it is removing the thing that would make the published number look worse than the engine deserves.

It also means part of the batch-to-batch spread in pass rates is not sampling noise. It is the same ambiguity resolved differently — which inflates apparent variation in the rate estimate.

---

## What this file is not

It is not a proposal. Deciding which of these eight themes to admit, and with what wording, is the Phase 2 gate's job and requires a human. Amending the rule mid-run would make already-filtered batches non-comparable with later ones — every batch in a run must be judged against identical text.

**If the rule is amended, the batches already filtered must be re-run under the amended rule**, and both sets of counts published. The size of the difference between them is itself a finding worth reporting: it says how much the answer depended on where the line was drawn.
