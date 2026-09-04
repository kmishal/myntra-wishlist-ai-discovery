# Sizing the opportunity — and why the range is this wide

*Written 4 September 2026, for the deck. Read the health warning before the number.*

---

## 0. The health warning, first

**This is an illustrative sizing, not a forecast.** Two of its four inputs are guesses, and it is
stated that way on the slide as well as here. It exists because a hiring panel reasonably asks
*"how big is this?"*, and refusing to answer is worse than answering with the working shown.

Three rules it obeys:

1. **Every input is labelled** — `[sourced]` with its citation, or `[assumed]` with the reasoning.
2. **The three evidence tiers are never blended.** Where our own count and the survey both bear on
   the same input, they are used as the **two ends of a band**, never averaged into one number.
   Averaging them would silently merge a count over 191 mentions with a count over 19 people.
3. **Nothing here is evidence that the problem is real.** That argument is made in
   `synthesis/problem-statement.md` §6, on the actual instruments. This file only asks what the
   prize is *if* it is real.

---

## 1. The chain

Four multipliers on one sourced base.

| # | Input | Value used | Basis |
|---|---|---|---|
| **Base** | Myntra monthly active app users | **90 million** | `[sourced]` Sensor Tower, *State of eCommerce 2026*, March 2026 figure. Panel estimate; method not disclosed. See `research/track-b-findings.md` § Market context |
| **1** | Share who save at least one fashion item in a month | **20% – 35%**, central 25% | `[assumed]`, anchored low. Baymard's cited quantitative study puts dedicated "save" feature use at 21% of 1,193 shoppers (`track-b-findings.md` Q8), and the brief's own framing says users accumulate "dozens or hundreds." Band brackets that, centre sits just above Baymard |
| **2** | Share of those savers whose blocker is fit or appearance-on-me | **17% – 42%** | **The band *is* the two instruments, kept apart.** Low end: our own count — 32 of 191 fashion mentions (16.8%) map to the chosen problem. High end: the survey — 8 of 19 qualifying respondents named fit or appearance-on-me as the blocker that mattered most (~42%). Neither is averaged into the other |
| **3** | Share of those the fix moves over the line inside 30 days | **3% – 8%**, central 5% | `[assumed]`, and **this is the weakest input in the file.** There is no baseline: `metric-decomposition.md` §5 records that three of the six U-terms cannot be measured today at all. Nothing anchors this except judgement |
| **4** | Average order value | **₹1,400 – ₹1,800** | `[assumed]`. The only Myntra AOV figure found in the desk research was ~₹1,400, reported December 2023 and not from a disclosed method, so it is treated as a floor rather than a fact. Upper end allows for two years of reported premiumisation |

---

## 2. The result

| Scenario | Users converted per month | Incremental monthly GMV | Annualised |
|---|---|---|---|
| **Low** — every input at its pessimistic end | ~92,000 | **≈ ₹13 Cr** | ≈ ₹154 Cr |
| **Central** | ~332,000 | **≈ ₹53 Cr** | ≈ ₹637 Cr |
| **High** — every input at its optimistic end | ~1.06 million | **≈ ₹191 Cr** | ≈ ₹2,286 Cr |

**The honest headline for the deck:** *an illustrative ₹13–191 Cr of incremental monthly GMV,
central case ≈ ₹53 Cr — a fifteen-fold spread, because the input that matters most is the one
nobody has measured.*

---

## 3. What the spread is actually telling us

The range is wide on purpose, and the reason is the most useful thing in this file.

- **Input 3 alone swings the answer 2.7×.** It is the conversion lift, and it is a pure guess.
- **That is not a gap in the sizing. It is the first thing Stage 8 has to instrument.** The
  success-metrics work does not get to assume this number; it has to define how it would be
  measured, on which cohort, against what baseline.
- **Input 2's band is a feature, not sloppiness.** Our engine and our survey genuinely disagree
  about how many savers this problem touches, by a factor of about two and a half. Collapsing
  that into one figure would hide a real disagreement between two instruments. It is shown.

## 4. What must not be claimed from this file

- **Not a forecast, a target, or a business case.** Nobody should plan against ₹53 Cr.
- **No returns saving appears anywhere in it**, and none may be added. Decision F2 stands on a
  496,365-item study finding size-finder users returned *more*, not fewer.
- **The 90 million base is a panel estimate**, not a company-reported figure. It carries whatever
  error Sensor Tower's method carries, which is not disclosed.
- **No sentence may pair a figure from this file with a figure from the survey** as though they
  sat on the same base. They do not.

## 5. Sources

- `research/track-b-findings.md` § Market context — the 90M base and the Baymard save-rate anchor
- `analysis/ranked-table.csv` — 32 of 191 fashion mentions (drivers 1 and 2, fashion column)
- `research/survey/findings.md` §2 — 8 of 19 qualifying respondents at Q11
- `synthesis/metric-decomposition.md` §5 — the three unmeasurable U-terms
- `docs/open-decisions.md` F2 — the no-returns-reduction constraint
