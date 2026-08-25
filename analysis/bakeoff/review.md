# Phase 2 model bake-off — review

**Run:** 20 Aug 2026 · **Sample:** 200 items (120 random, 80 topic-screened), blind — models saw `item_id` and `text` only
**Rule applied:** `analysis/relevance-rule.md` v0.1, identical for both models
**Reviewer:** Opus, reading every passing item and 20 rejected screened items by hand

---

## 1. Verdict on the models — Sonnet, decisively

| | Haiku | Sonnet |
|---|---|---|
| Strict passes | 2 (1.0%) | 1 (0.5%) |
| Inclusive passes | 8 (4.0%) | 4 (2.0%) |
| Distinct reasons written across 200 items | **12** | **156** |

**Haiku's higher pass count is false positives, not better recall.** Reading its passes:

- It marked a **late-delivery complaint** as `strict` yes. The rule explicitly lists that as not counting.
- It passed **generic praise** about affordability (*"I thought it's too expensive… but the cost is affordable"*) with the reason "Price barrier, overcame".
- It passed a **positive brand-quality comparison** with the reason "Repeated problems".
- It passed an **app cart glitch** and a **return-delay complaint**, both with the same reason: "Repeated problems".

The reason column is the tell. Haiku used 12 distinct reason strings for 200 items — `"no item hesitation evident"` 146 times, `"repeated problems"` recycled across four unrelated items. It is sorting text by surface pattern (does this look like a complaint?) rather than applying the rule. Sonnet wrote 156 distinct reasons and rejected every logistics, refund and app item correctly.

Sonnet's two extra inclusive passes are both defensible under Rule B — a *"looked nothing like the advertised image"* item, and one carrying an explicit workaround (*"do check all the garment measurements before buying"*), which the rule names as qualifying evidence.

**Decision: Sonnet runs the Phase 2 filter.** One model for the whole pass, recorded in the method section.

## 2. The rule is not too tight — the corpus is thin

I read 20 items from the screened stratum that **both** models rejected. Not one contained pre-purchase hesitation. They were app praise, delivery complaints, refund disputes, customer-service rants and one Delhi market recommendation. Both models were right to reject all of them.

That matters: it rules out the obvious explanation. The low pass rate is not a rule drawn too tight, and loosening the rule would not recover real hesitation — it would only start admitting delivery complaints, which is the exact failure the Phase 2 gate exists to prevent.

## 3. What the corpus is actually likely to yield

The 120-item random stratum is an unbiased sample. Within it, **every** relevant item fell inside the 13.2% that passes the topic screen; the other 106 items produced nothing. So the yield can be estimated from the screened population.

Sonnet's pass rate across all 94 screened items in the sample:

| Rule | Sample rate | Corpus estimate | 95% confidence range |
|---|---|---|---|
| Inclusive | 4/94 = 4.3% | **~216 mentions** | 85 – 530 |
| Strict | 1/94 = 1.1% | **~54 mentions** | 10 – 294 |

**The plan needs ~300.** The central estimate falls short under both rules, and the ranges are wide because they rest on 4 and 1 observed passes respectively. These are order-of-magnitude figures, not measurements.

Phase 0 extrapolated 1.8% strict / 4.5% inclusive from a 60-item hand-read. The inclusive figure has held up; the strict figure has not.

## 4. Where the signal actually is

App-store reviews dominate the corpus by volume but produced almost nothing usable. Of the four defensible passes, the strongest two came from Reddit — including the only unambiguous strict pass in the whole sample:

> *"Couldn't find the design i was looking for and savana is known for it long delivery times.. I dont have that much time"*

Wanted a specific item, could not find it, weighed delivery time, did not buy. Both models passed it.

Reddit is 69.9% of the corpus and appears to carry a disproportionate share of the signal. App-store reviews are written *after* purchase, to rate an app — structurally the wrong place to find someone hesitating before buying.

## 5. Open — needs a decision before the full pass

1. **Strict or inclusive.** Inclusive gives ~4× the volume and is defensible, but every driver it adds rests on post-purchase text.
2. **Whether ~216 mentions is enough.** It supports driver-level findings. It does not support a segment × driver breakdown — the Phase 5 gate already anticipates cells at n=3.
3. **Whether to widen collection** — more subreddits, a longer Reddit window, or other retailers' app reviews — to raise the absolute count before Phase 3.
