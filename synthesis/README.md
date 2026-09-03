# synthesis/ — where the instruments meet

This folder holds **the thinking**, not the workings. The four instruments each produce evidence somewhere else; this is where that evidence gets combined into a decision.

| File | What it is | Brief part | ROADMAP stage |
|---|---|---|---|
| `problem-statement.md` | **Read this first.** The locked problem, consolidated onto one page — statement · job · segment · root cause · the branch it sits on · the evidence in three separated tiers · what is scope and what is carried · the four constraints · what is assumed rather than proven. Decides nothing; every decision in it was made and shown in the two files below | Parts 2 + 4 | 5 |
| `metric-decomposition.md` | The tree from *"% of users who buy ≥1 saved item in 30 days"* down to product outcomes and behaviours, with every ranked driver tagged to the branch it blocks | Part 2 | 1 |
| `metric-tree.mmd` | The same tree as a Mermaid diagram — every level-2 node, plus level 3 on the two branches the chosen problem sits on (4a and 4b-ii). Paste into any Mermaid renderer; not a second source of truth, `metric-decomposition.md` is | Part 2 | 1 |
| `problem-selection.md` | The selection rule (written *before* the survey is read), the scores, the top three problems narrowed to the chosen one (§7.6a), why each runner-up lost, and a RICE cross-check that re-runs the choice as a score (§7A) | — | 2, 4 |
| `problem-definition.md` | Target segment · product outcome · root cause · existing workarounds · user value · business value, plus the evolution-of-thinking chain | Part 4 | 5 |
| `solution-options.md` | 3–4 genuinely different options, scored, and the one chosen with its rationale | Part 5 | 6 |
| `success-metrics.md` | Leading and guardrail metrics, each with a definition *and* a reason it was chosen | Part 6 | 8 |
| `risks.md` | Risks specific to the chosen solution, each paired with a mitigation | Part 7 | 9 |

**Why this is separate from `analysis/`.** `analysis/` is the discovery engine's machinery — codebooks, batch outputs, extraction rules, validation sets. A reader should be able to open this folder and find the reasoning without wading through one instrument's workings. The engine is an instrument; the conclusion is not its property.

**The three rules every file here inherits** (full text at the top of [`ROADMAP.md`](../ROADMAP.md)): the business metric is user-level, not item-level · the three evidence tiers never mix · the selection rule is written before the survey is read.
