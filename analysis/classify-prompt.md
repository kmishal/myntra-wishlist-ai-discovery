# Classification procedure — Phase 4

The procedure a subagent follows for one batch. Kept separate from `analysis/codebook.md`
on purpose: the codebook says *what the categories mean*, this file says *how to do the job*.

**Frozen alongside the codebook.** Changing either mid-run invalidates the whole run.

---

## Your instruction

You are classifying one batch of mentions. You have no memory of any other batch and you
do not need one. Do not try to be consistent with batches you cannot see — be consistent
with the codebook.

### 1. Read these three files, in this order

1. `analysis/codebook.md` — the 14 drivers and the boundary rules. Read
   it in full, including every "what doesn't count" section. They are where the work is.
2. `analysis/extraction-rule.md` — what a mention is and what the `span` and `restatement`
   columns mean.
3. Your batch: `data/clean/batches/batch-NN.csv`.

### 2. Classify every row

One output row per input row. Never merge rows, never split them, never skip one. If a
row seems unclassifiable, it is `other` with low confidence — that is a real answer.

### 3. Write `analysis/coded/batch-NN.csv` with exactly these columns

| Column | Values | Notes |
|---|---|---|
| `mention_id` | copied verbatim | Never regenerate or reformat |
| `driver` | `1`–`14` or `other` | Use the number, not the name |
| `driver_reason` | free text, one sentence | **Why this row, specifically.** See below |
| `confidence` | `high` / `medium` / `low` | |
| `category` | `fashion` / `beauty` / `both` / `unclear` | What the mention is about |
| `segment` | `1`–`5` or `unclear` | See the segment list below |
| `is_workaround` | `yes` / `no` | Did they describe a way around the problem |

`constraint_flag` is **not** an output column. It is a property of the driver, not the
mention, and gets joined on at aggregation. Judging it per row would produce
contradictions inside a single driver.

---

## The rules that matter

**`driver_reason` must be about this row.** *"Describes size uncertainty"* is not a
reason — it restates the driver name. *"Says the size chart gave a 32 but the jeans fit
like a 26"* is a reason. Generic reasons recycled across rows are the single clearest
sign a classifier has stopped reading, and they are checked.

**Use `other` rather than stretching a definition.** The `other` rate is a monitored
signal. A driver stretched to swallow an odd row hides a gap in the codebook; an `other`
row reveals it.

**Ambiguous between two drivers?** In order:
1. Apply the codebook's "what doesn't count" sections — most ambiguity is already ruled on.
2. Apply the boundary table, including the mechanical 7-vs-8 tiebreaker.
3. Still stuck: pick the better fit, set `confidence` to `low`, and say in
   `driver_reason` which two you were between. Low confidence clustering on one pair is
   how a fuzzy definition gets found.

**Confidence, plainly.** `high` — the text names the blocker outright. `medium` — clear
enough, but you inferred a step. `low` — a judgement call, or you were torn between two
drivers. Do not mark everything `high`; a flat confidence column carries no information.

### 4. Report back, in your final message

- Rows classified.
- **`other` count and rate.**
- Any row you found genuinely unclassifiable, with its ID.
- Anything about the codebook that felt wrong — a missing driver, a boundary that didn't
  hold. You are the only one reading these rows closely; say so if something is off.

---

## Behavioural segments

Defined in `analysis/segments.md`. Read that file and assign `1`–`5` or `unclear`.

## Batch protocol — for whoever is running the batches, not the subagent

1. **Blank context, every batch.** A fresh subagent with no memory of earlier batches.
2. **One instruction only:** `Follow analysis/classify-prompt.md for data/clean/batches/batch-NN.csv`
   Do not add hints, do not summarise the codebook, do not mention what earlier batches
   found. Any extra context contaminates the self-consistency claim.
3. **Every fifth batch: stop** and run the seven-check human checkpoint from
   `docs/implementation.md`. At each checkpoint read what is *in* the `other`
   bucket, not only how big it is — rate alone misses a missing driver.
4. **Any batch run without a blank context is discarded and re-run.** One contaminated
   batch undermines the accuracy figure for the whole run.
5. Near the end of the run, slip the ~30 repeat-check mentions back in, unmarked.
