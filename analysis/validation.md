# Validation — what was measured, and what it is worth

**Read this first: no human labelled any part of this pipeline.** The engine spec asked
for stated accuracy figures against a hand-labelled set. That is not what this is. The
validation set was labelled by Claude Opus 5 and the engine is Claude Sonnet 5, so the
headline figure below is **inter-model agreement**, not accuracy. The decision to do it
this way is recorded in `docs/open-decisions.md` C6, along with what it costs.

The one figure here that means what it appears to mean is self-consistency.

---

## 1. Self-consistency — 87%

**The strongest number in this report, and the only one that needs no caveat.**

30 mentions were re-classified late in the run by a fresh agent with no memory of the
first pass. It agreed with the original classification on **26 of 30 (87%)**.

This measures something real: whether the engine applies the codebook the same way twice.
It does not depend on who wrote the answer key, because there is no answer key — the
engine is being compared against itself.

**The confidence flag predicts instability almost perfectly:**

| Original confidence | Agreed on re-run |
|---|---|
| high (17 rows) | **17/17 — 100%** |
| medium (6 rows) | 5/6 — 83% |
| low (7 rows) | 4/7 — 57% |

Every row the engine marked `high` came back identical. Every disagreement came from a row
it had already flagged as uncertain. The confidence column is not decoration — it is a
working map of where this data is soft, and it should be used that way when reading any
finding.

Secondary fields: category 93%, workaround flag 73%, segment 70%.

**All four disagreements, in full:**

| Original → re-run | Mention |
|---|---|
| other → 6 | *"tho not waterproof"* |
| other → 8 | *"look identical … being sold for less"* |
| 13 → 2 | *"Either everything is washing me out or too dark on me"* |
| 6 → 10 | *"current reformulation has an issue with 1-2(?) ingredient"* |

Three of the four involve the `other` boundary or a hedged, secondhand claim. None involve
the two pairs the codebook wrote mechanical tiebreakers for — those held.

---

## 2. Inter-model agreement — 94%

100 mentions were labelled by Claude Opus 5, blind, against the frozen codebook, before any
engine output existed. The engine matched on **94 of 100**.

**A high number here is not the good news it looks like.** Two Claude models applying the
same 14 written definitions to the same text *should* agree. What 94% measures is how
prescriptive the codebook is — the definitions are tight enough that two readers land in
the same place. It does not measure whether the drivers are the right drivers, or whether
a human shopper would recognise them.

Three further caveats, all of which cut against reading this as accuracy:

1. **The two sides saw different amounts of text.** The labeller was given only the
   extracted quote (median 61 characters); the engine also had the full original review
   (median 374). That is a flaw in how the validation file was built, not a property of
   the corpus, and it makes the comparison uneven in the engine's favour.
2. **The two sides read different codebook versions.** Labels were made against rev 1;
   the engine ran on rev 2. The rev-2 changes were small — a tiebreaker, a widened
   definition, severity removed — but they are not nothing.
3. **Shared failure modes.** Two models from the same family trained on overlapping data
   will misread the same things in the same way. Agreement cannot detect that.

Agreement by engine confidence: high 96%, medium 95%, low 71%.

Secondary fields: **category 73%, segment 60%.** Both well below the driver figure, and
both should be treated as soft. Segment especially — a 60% agreement rate on a field
already `unclear` for 47% of the corpus is not a foundation for a published breakdown.

---

## 3. What was dropped, and why

**Severity is gone.** Blind labelling found **92 of 100 mentions state no outcome**, and
zero stated a diversion. Allowing for the missing full text, the outcome-stated rate reaches
at most ~18% against a pre-committed threshold of ~30%. Recorded in C1. The consequence is
that no driver can be called more damaging than another — ranking is by volume alone.

This is worth stating in the deck rather than hiding: **people write about what annoyed
them, not about what they did next.** It is a real limit on what public review text can
tell anyone, and naming it is more credible than producing a severity column nobody could
defend.

---

## 4. Run integrity

- All **435 mentions** classified, every one traceable to a source URL.
- One codebook version across the entire run. No mid-run change, so a single rule stands
  behind every row.
- Blank context per batch — 10 batches plus one repeat batch, none carrying memory of another.
- **435 distinct `driver_reason` values across 435 rows.** Not one recycled phrase. This is
  the clearest available signal that the classifier was reading each row rather than
  pattern-matching, and it is the check that would have caught a lazy run.
- `other` rate 6.0%. Reading its contents rather than its size: 9 of 26 are offline
  in-store incidents the codebook excludes by name, 2 delivery-speed, 3 with no reason
  stated, 4 ethical objections. Genuinely without a home: **8 rows, 1.8%.**
- One data defect found and repaired: a row in batch 10 carried an unquoted comma, shifting
  its columns. Repaired against the original text.

## 5. How to state these figures

- ✅ *"The engine agreed with itself on 87% of re-classified mentions (26 of 30)."*
- ✅ *"Two Claude models applying the same codebook agreed on 94% of 100 mentions. No human labelled the set."*
- ❌ *"The engine is 94% accurate."* — there is no human baseline to be accurate against.
- ❌ Any severity or outcome claim whatsoever.
