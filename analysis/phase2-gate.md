# Phase 2 gate — record

The filter sets the denominator for every number downstream, so what was checked and what it showed is recorded here rather than reconstructed later for the deck.

**Run:** 116 batches, 5,754 items, Claude Sonnet 5 (locked as C0), blank context per batch, every item judged against both rules in the same pass.

## Pass rates — both published

| Rule | Items | Distinct people | Reddit / Play / Apple |
|---|---|---|---|
| **A — strict** (hesitation described as it happens) | 251 (4.4%) | 201 | 223 / 19 / 9 |
| **B — inclusive** (A, plus post-purchase text revealing the uncertainty faced beforehand) | 333 (5.8%) | 272 | 264 / 41 / 28 |

The gap is **1.33×**, well below the ~2.5× the implementation plan projected from the bake-off's single-digit observations. Both counts are published whichever rule is chosen.

Basis breakdown of the 333: episode 126, advice 103, seeking 55, pattern 36, reported 7, anticipated 6.

## Reject check — passed

30 rejected items drawn at random (seed 2026) from the 5,421, in proportion to source: 18 Google Play, 7 Apple, 5 Reddit. Median length 228 characters — paragraphs, not one-word reviews. Sample retained at `analysis/reject-sample.md` and `analysis/reject-sample.csv`.

**Human review, 23 Aug 2026: no wrongly rejected items found.** The rule is not throwing away real hesitation, so it is not loosened. Rejects are overwhelmingly delivery, refund and customer-service complaints, generic app praise, and non-fashion categories — all excluded by the written rule.

Two judgement calls the filter flagged for human attention, both left as rejects:
- Out-of-stock frustration about a product *line* ("no holiday collections in India") rather than a named item — the rule's out-of-stock case assumes a specific item.
- Refund-timing questions, read as post-decision process complaints rather than anticipatory worry.

## Decision — Rule B (inclusive), locked 23 Aug 2026

**333 items, 272 distinct people, is the working set.** Reasoning and the trade-off accepted are recorded in `docs/open-decisions.md` C5. Rule A's 251 is published alongside every share, never replaced by it.

Written to `data/clean/relevant.csv` (333 rows, `strict` column marks the 251 subset). Full judgement record including all 5,421 rejects: `data/clean/filter-merged.csv`.

## Known limitation carried forward

Even the inclusive count is 333 items. After extraction into one row per distinct blocker, some segment × driver cells will be too small to carry a percentage. Phase 5's gate covers this: report those at driver level and state the limitation, never fabricate the breakdown.
