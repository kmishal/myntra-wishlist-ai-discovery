# Phase 4 — checkpoint 1 (after batches 01–05, 220 of 435 mentions)

Codebook rev 2, Claude Sonnet 5 (C0), blank context per batch. Severity dropped (C1), so
six checks rather than seven — the `not_stated` check is gone and check 7 is repurposed to
read *what is in* the `other` bucket rather than only how big it is.

**Verdict: pass on all six. No codebook change. Batches 06–10 may run under rev 2.**

| # | Check | Result | |
|---|---|---|---|
| 1 | Spot-check 10 random rows | Agreed with 9–10 of 10; every reason item-specific | pass |
| 2 | `other` rate | 7.3% (16/220), under the ~10% line | pass |
| 3 | Distribution shape | Top driver 11.4%; the 50–70% failure mode is nowhere near | pass |
| 4 | Empty drivers | None. All 14 used across 220 items | pass |
| 5 | Boundary tiebreakers | 6-vs-10 and 7-vs-8 both resolved mechanically; agents reported no friction | pass |
| 6 | Confidence flags | 70% high / 24% medium / 6% low, spread across drivers not clustered on one | pass |

**Quality signal:** 220 distinct `driver_reason` values across 220 rows. No recycling —
the clearest sign a classifier is still reading rather than pattern-matching.

## The distribution is flat, and that is the finding

| Driver | n | % |
|---|---|---|
| 2 Appearance-on-me | 25 | 11.4% |
| 10 Not enough info | 24 | 10.9% |
| 6 Quality & durability | 24 | 10.9% |
| 12 Return safety net | 22 | 10.0% |
| 7 Waiting for a better price | 19 | 8.6% |
| 5 Availability gap | 19 | 8.6% |
| 1 Size & fit | 18 | 8.2% |
| `other` | 16 | 7.3% |
| 11 Fulfilment track record | 13 | 5.9% |
| 8 Value doubt | 11 | 5.0% |
| 4 Authenticity | 10 | 4.5% |
| 3 Listing can't be trusted | 7 | 3.2% |
| 13 Assortment mismatch | 6 | 2.7% |
| 9 Affordability | 3 | 1.4% |
| 14 Desire faded | 3 | 1.4% |

Nothing dominates. Seven drivers sit between 8% and 12%, and the top four are separated by
1.4 points across 220 items — well inside the range where they should be reported as
**comparable** rather than ranked against each other.

This is a result, not a disappointment. The expected shape was price swamping everything;
architecture §403 has a contingency written for exactly that. It did not happen. What the
data says instead is that wishlist hesitation has **no single cause** — it is four or five
different uncertainties of similar size, which is a harder story to tell and a more useful
one to act on.

## Check 7 — the composition of `other`

Reading the 16 rows rather than counting them:

| What it is | n | Call |
|---|---|---|
| Offline / in-store experiences | 6 | Correctly excluded. Codebook rev 2 rules these out by name |
| Ethical objections to a brand | 3 | Already a documented `other` case |
| No reason stated at all | 2 | Correct. Silence is not a driver |
| Account access (deactivated, no explanation) | 1 | **Genuine gap.** Sits a step earlier than any driver — you cannot reach a purchase decision |
| Checkout / payment (cash-on-delivery leaves no record) | 1 | **Genuine gap.** No driver covers it |
| Weak or thin spans from extraction | 3 | Not a codebook problem; the span was too thin to be a blocker |

Neither gap justifies a driver at n=1. **Both stay on watch for checkpoint 2** — if either
passes ~10 rows in the full run, raise it. This is exactly why the check reads the bucket's
contents: a 7.3% rate would never have surfaced either one.

## Two corrections to what the validation pass predicted

**Segments are not dead.** The blind labelling pass returned 90% `unclear` and I reported
the segment breakdown as probably unreachable. With the full review text available, the
classifier assigns a segment to **54%** of rows (102 of 220 `unclear`). The blind pass saw
only the extracted quote — median 61 characters against 374 — so its 90% was an artefact of
how I built that file, not a property of the corpus. Burned buyer (42) and Researcher (34)
lead. The segment × driver breakdown is worth revisiting at Phase 5.

**The category mix is closer to even than feared.** 107 fashion / 95 beauty / 18 unclear.
The corpus-level figure was 34% fashion; on classified rows it is 49%. The fashion-only
denominator will be larger than the earlier estimate suggested.

**Workarounds are a rich seam:** 52 of 220 rows (24%) describe one. Part 4 of the brief asks
for these directly and they are being captured rather than reconstructed later.
